import httpx
import os
import json
from base64 import b64encode

class GitHubService:
    def __init__(self, token=None):
        self.token = token or os.getenv("GITHUB_TOKEN")
        self.headers = {"Authorization": f"token {self.token}"} if self.token else {}
        self.client = httpx.Client(headers=self.headers, timeout=10.0)

    def get_repo_metadata(self, url: str):
        # Extract owner/repo from URL
        parts = url.rstrip("/").split("/")
        if len(parts) < 5:
            return None
        owner, repo = parts[-2], parts[-1]

        api_url = f"https://api.github.com/repos/{owner}/{repo}"
        try:
            response = self.client.get(api_url)
            if response.status_code == 200:
                data = response.json()
                return {
                    "stars": data.get("stargazers_count"),
                    "forks": data.get("forks_count"),
                    "language": data.get("language"),
                    "topics": data.get("topics", []),
                    "description": data.get("description"),
                    "organization": data.get("organization", {}).get("login") if data.get("organization") else owner
                }
        except Exception as e:
            print(f"Error fetching GitHub metadata: {e}")
        return None

    def export_node_to_repo(self, node_data: dict, target_repo: str, path: str):
        if not self.token:
            return {"error": "No GitHub token provided for export"}

        # target_repo: "owner/repo"
        api_url = f"https://api.github.com/repos/{target_repo}/contents/{path}"
        content = json.dumps(node_data, indent=2)

        # Check if file exists to get SHA
        sha = None
        get_res = self.client.get(api_url)
        if get_res.status_code == 200:
            sha = get_res.json().get("sha")

        payload = {
            "message": f"Update knowledge graph node: {node_data.get('url')}",
            "content": b64encode(content.encode()).decode(),
        }
        if sha:
            payload["sha"] = sha

        try:
            res = self.client.put(api_url, json=payload)
            return res.json()
        except Exception as e:
            return {"error": str(e)}

github_service = GitHubService()
