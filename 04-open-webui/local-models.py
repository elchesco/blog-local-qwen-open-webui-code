"""Section "Per-model settings live in the database".

Open WebUI keeps per-model settings (params, capabilities, description) in
webui.db, not in env vars. This script is how they are versioned: it
rewrites the rows for the local models on every run.

  think: False            Qwen 3.5 reasons for minutes on CPU without it.
  function_calling legacy prompt-based tool use instead of native tool calls.
  builtin_tools: False    no memory / knowledge / web search exposed as tools.
                          With them, the 4b answered "see my previous
                          instructions" after calling one.

Run inside the container, then restart it (apply-local-models.sh).
"""

import json
import sqlite3
import time

MODELS = [
    ("qwen-local:4b", "Local: private, fast for short things"),
    ("qwen-local:9b", "Local: private, smarter and slower"),
]

db = sqlite3.connect("/app/backend/data/webui.db")
admin = db.execute(
    "select id from user where role = 'admin' order by created_at limit 1"
).fetchone()[0]
now = int(time.time())
caps = {
    "builtin_tools": False,
    "memory": False,
    "vision": False,
    "file_upload": True,
    "citations": True,
}
params = {"function_calling": "legacy", "think": False}

for model_id, description in MODELS:
    meta = {
        "profile_image_url": "/static/favicon.png",
        "description": description,
        "capabilities": caps,
    }
    db.execute("delete from model where id = ?", (model_id,))
    db.execute(
        "insert into model (id, user_id, base_model_id, name, params, meta,"
        " updated_at, created_at, is_active) values (?,?,?,?,?,?,?,?,1)",
        (model_id, admin, None, model_id, json.dumps(params), json.dumps(meta), now, now),
    )
db.commit()
print(db.execute("select id, json_extract(params, '$.think') from model").fetchall())
