import os

import psycopg2
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from psycopg2.extras import RealDictCursor

load_dotenv()

app = FastAPI()


def get_connection():
  return psycopg2.connect(dbname="ci_dashboard")


class RepoCreate(BaseModel):
  owner: str
  repo_name: str


@app.get("/repos")
def list_repos():
  conn = get_connection()
  cur = conn.cursor(cursor_factory=RealDictCursor)
  cur.execute("""
    SELECT * FROM repos
  """)
  rows = cur.fetchall()
  cur.close()
  conn.close()
  return rows


@app.get("/repos/{repo_id}/builds")
def get_repo_builds(repo_id: int):
  conn = get_connection()
  cur = conn.cursor(cursor_factory=RealDictCursor)
  cur.execute("""
    SELECT * FROM builds
    WHERE repo_id = %s
  """, (repo_id,))
  rows = cur.fetchall()
  cur.close()
  conn.close()
  return rows 


@app.post("/repos")
def create_repo(repo: RepoCreate):
  conn = get_connection()
  cur = conn.cursor(cursor_factory=RealDictCursor)
  cur.execute("""
    INSERT INTO repos (owner, repo_name, date_added) VALUES (%s, %s, NOW()) RETURNING *
  """, (repo.owner, repo.repo_name,))
  row = cur.fetchone()
  conn.commit()
  cur.close()
  conn.close()
  return row


@app.get("/builds/{build_id}")
def get_build(build_id: int):
  conn = get_connection()
  cur = conn.cursor(cursor_factory=RealDictCursor)
  cur.execute("""
    SELECT * FROM builds
    WHERE id = %s
  """, (build_id,))
  row = cur.fetchone()
  cur.close()
  conn.close()
  return row
