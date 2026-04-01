# Graph-based URL Intelligence System (GUIS) - Architecture & Design

## 1. System Architecture
The system follows a modular, service-oriented architecture to ensure scalability and extensibility.

### Components:
- **Frontend (Next.js 15)**: Interactive dashboard, graph visualization (using `react-force-graph` or `cytoscape.js`), and management UI.
- **Backend API (FastAPI)**: RESTful API for ingestion, querying, and managing the knowledge graph.
- **Ingestion Worker (Celery/Python)**: Handles asynchronous scraping, metadata extraction, and enrichment.
- **Graph Database (Neo4j)**: Stores entities and their complex relationships.
- **Vector Database (ChromaDB)**: Stores embeddings for semantic search and similarity detection.
- **Message Broker (Redis)**: Task queue for the ingestion workers.
- **GitHub Integration Service**: Manages synchronization of nodes with GitHub repositories as JSON files.

## 2. Component Diagram
```mermaid
graph TD
    User((User)) -->|Browser| FE[Frontend - Next.js]
    FE -->|API Requests| BE[Backend - FastAPI]
    BE -->|Query| DB[(Neo4j)]
    BE -->|Semantic Search| VDB[(Vector DB)]
    BE -->|Enqueue Task| Redis((Redis))
    Redis --> Worker[Ingestion Worker]
    Worker -->|Scrape| Web[Web Content]
    Worker -->|Extract| LLM[LLM / NLP Service]
    Worker -->|Update| DB
    Worker -->|Embed| VDB
    Worker -->|Sync| GH[GitHub API]
```

## 3. Database Schema (Neo4j)
### Nodes
- `URL {id, url, title, description, content_type, date_added, last_updated}`
- `Author {name, profile_url}`
- `Technology {name, version}`
- `Category {name}`
- `Organization {name, website}`
- `Tag {name}`

### Relationships
- `(:URL)-[:CREATED_BY]->(:Author)`
- `(:URL)-[:USES_TECH]->(:Technology)`
- `(:URL)-[:BELONGS_TO]->(:Category)`
- `(:URL)-[:MANAGED_BY]->(:Organization)`
- `(:URL)-[:HAS_TAG]->(:Tag)`
- `(:URL)-[:SIMILAR_TO {score}]->(:URL)`
- `(:URL)-[:REFERENCES]->(:URL)`

## 4. API Design (Key Endpoints)
- `POST /v1/ingest`: Trigger ingestion for a URL.
- `GET /v1/graph/data`: Get full or partial graph for visualization.
- `GET /v1/nodes/{id}`: Get details for a specific node.
- `GET /v1/search?q=...`: Semantic and keyword search.
- `POST /v1/github/sync`: Manually trigger sync to GitHub.

## 5. Repository Structure
```text
/
├── apps/
│   ├── web/                # Next.js Frontend
│   └── api/                # FastAPI Backend
├── packages/
│   ├── scraper/            # Shared scraping logic
│   ├── nlp/                # NLP & Embedding utilities
│   └── database/           # DB schemas and connection logic
├── docker-compose.yml
└── README.md
```

## 6. Implementation Phases
### Phase 1: MVP (Foundation)
- Basic FastAPI setup with Neo4j.
- URL scraping (Title, Meta description).
- Simple D3.js/Cytoscape visualization.
- Manual URL input.

### Phase 2: Enrichment & Intelligence (v1)
- LLM-based metadata extraction (technologies, categories).
- Semantic embeddings and "Similar To" relations.
- GitHub API integration (stars, topics).
- Multi-label auto-tagging.

### Phase 3: Scaling & Advanced Features
- Incremental updates and background workers.
- Zoomable semantic visualization.
- Real-time updates via WebSockets.
- Trend detection and recommendation engine.
