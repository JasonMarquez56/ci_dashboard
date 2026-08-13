import requests
import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()
conn = psycopg2.connect(dbname="ci_dashboard")
cur = conn.cursor()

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
    cur.execute("""
      INSERT INTO builds (repo_id, github_run_id, status, commit_sha, branch, started_at, finished_at)
      VALUES (%s, %s, %s, %s, %s, %s, %s)
      ON CONFLICT (github_run_id) DO UPDATE SET
        status = EXCLUDED.status,
        finished_at = EXCLUDED.finished_at;
    """, (1, run["id"], status, commit_sha, branch, started_at, None))
    conn.commit()
    print(status, commit_sha, branch, started_at)

if __name__ == "__main__":
  poll_repo("octocat", "Hello-World")
  cur.close()
  conn.close()