CREATE TABLE repos (
  id SERIAL PRIMARY KEY,
  owner VARCHAR,
  repo_name VARCHAR,
  date_added TIMESTAMP
);

CREATE TABLE builds (
  id SERIAL PRIMARY KEY,
  repo_id INT REFERENCES repos(id),
  status VARCHAR CHECK(status IN ('queued','in_progress','success','failure')),
  github_run_id BIGINT UNIQUE,
  commit_sha VARCHAR,
  branch VARCHAR,
  started_at TIMESTAMP,
  finished_at TIMESTAMP
);

CREATE TABLE status_history (
  id SERIAL PRIMARY KEY,
  build_id INT REFERENCES builds(id),
  status VARCHAR CHECK(status IN ('queued','in_progress','success','failure')),
  timestamp TIMESTAMP
);