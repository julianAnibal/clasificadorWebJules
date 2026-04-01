from neo4j import GraphDatabase
import os

NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "password")

class Neo4jHandler:
    def __init__(self, uri, user, password):
        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def close(self):
        self.driver.close()

    def create_url_node(self, node_data: dict):
        with self.driver.session() as session:
            query = """
            MERGE (u:URL {url: $url})
            SET u += $props
            RETURN u
            """
            return session.execute_write(self._run_query, query, url=node_data['url'], props=node_data)

    def get_graph_data(self):
        with self.driver.session() as session:
            query = """
            MATCH (n)
            OPTIONAL MATCH (n)-[r]->(m)
            RETURN n, r, m
            """
            results = session.run(query)
            nodes = []
            links = []
            node_ids = set()

            for record in results:
                node = record["n"]
                if node.id not in node_ids:
                    nodes.append({"id": node.get("url", str(node.id)), "labels": list(node.labels), "properties": dict(node)})
                    node_ids.add(node.id)

                if record["r"] and record["m"]:
                    target = record["m"]
                    if target.id not in node_ids:
                        nodes.append({"id": target.get("url", str(target.id)), "labels": list(target.labels), "properties": dict(target)})
                        node_ids.add(target.id)

                    links.append({
                        "source": node.get("url", str(node.id)),
                        "target": target.get("url", str(target.id)),
                        "type": record["r"].type,
                        "properties": dict(record["r"])
                    })

            return {"nodes": nodes, "links": links}

    @staticmethod
    def _run_query(tx, query, **kwargs):
        result = tx.run(query, **kwargs)
        return result.single()

neo4j_handler = Neo4jHandler(NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD)
