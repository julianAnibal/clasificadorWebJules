from fastapi import FastAPI, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
import os
from database import neo4j_handler
from scraper import scraper
from github_service import github_service

app = FastAPI(title="Graph-based URL Intelligence System API")

class URLIngest(BaseModel):
    url: str
    tags: Optional[List[str]] = []

async def process_ingestion(url: str, tags: List[str]):
    # 1. Scrape basic metadata
    metadata = scraper.scrape(url)

    # 2. GitHub Enrichment if applicable
    if "github.com" in url:
        gh_meta = github_service.get_repo_metadata(url)
        if gh_meta:
            metadata.update(gh_meta)
            metadata["content_type"] = "repository"

    # 3. Add user tags and timestamps
    metadata["tags"] = list(set((tags or []) + metadata.get("topics", []) + metadata.get("keywords", [])))
    metadata["last_updated"] = datetime.utcnow().isoformat()
    if "date_added" not in metadata:
        metadata["date_added"] = datetime.utcnow().isoformat()

    # 4. Save to Neo4j
    neo4j_handler.create_url_node(metadata)

    # 5. Simple Similarity Logic (Mocking Semantic Clustering)
    # In a real system, we would use embeddings here.
    # For this version, we link nodes that share more than 2 tags.
    try:
        with neo4j_handler.driver.session() as session:
            session.run("""
            MATCH (u:URL {url: $url})
            MATCH (other:URL)
            WHERE other.url <> $url AND any(tag IN other.tags WHERE tag IN $tags)
            WITH u, other, count(tag) as intersection
            WHERE intersection >= 1
            MERGE (u)-[r:RELATED_TO]->(other)
            SET r.score = intersection * 0.2
            """, url=url, tags=metadata["tags"])
    except Exception as e:
        print(f"Error creating relationships: {e}")

@app.get("/")
async def root():
    return {"message": "GUIS API is running"}

@app.get("/health")
async def health():
    try:
        with neo4j_handler.driver.session() as session:
            session.run("RETURN 1")
        return {"status": "ok", "db": "connected"}
    except Exception as e:
        return {"status": "unhealthy", "db": str(e)}

@app.post("/v1/ingest")
async def ingest_url(request: URLIngest, background_tasks: BackgroundTasks):
    # In a production environment with scaling, we would use:
    # ingest_url_task.delay(request.url, request.tags)
    # For this architectural demo, we use BackgroundTasks to ensure metadata is extracted.
    background_tasks.add_task(process_ingestion, request.url, request.tags)
    return {"status": "accepted", "url": request.url, "message": "Ingestion started in background"}

@app.get("/v1/graph/data")
async def get_graph():
    try:
        data = neo4j_handler.get_graph_data()
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
