import requests
from dotenv import load_dotenv
import os

load_dotenv()

def poll_repo(owner, repo_name):
  url = f'https://api.github.com/repos/{owner}/{repo_name}/actions/runs'
  headers = {"Authorization": f"Bearer {os.getenv('GITHUB_TOKEN')}"}
  response = requests.get(url, headers=headers)
  data = response.json()
  for run in data["workflow_runs"]:
    if run["status"] == "completed":
      if run["conclusion"] == "success":
        status = "success"
      else:
        status = "failure"
    else:
      status = run["status"]
    commit_sha = run["head_sha"]
    branch = run["head_branch"]
    started_at = run["run_started_at"]
    print(status, commit_sha, branch, started_at)

if __name__ == "__main__":
  poll_repo("octocat", "Hello-World")