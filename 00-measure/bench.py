"""Sections "TL;DR", "Pinning the thread count", "Thinking off": the benchmark behind the numbers in the post.

One fixed prompt against the Ollama API, per configuration: stock tag vs
pinned threads, 4b vs 9b, thinking off vs on. Prints one JSON line per run.
"cold" includes loading the model; "warm" reuses it.

    python3 bench.py
"""
import json, time, urllib.request

URL = "http://192.168.1.20:11434/api/chat"
PROMPT = "Explain in three sentences what a reverse proxy does."

RUNS = [
    # (label, model, think, num_predict)
    ("stock qwen3.5:4b, think off", "qwen3.5:4b", False, 32),
    ("qwen-local:4b, think off", "qwen-local:4b", False, 256),
    ("qwen-local:9b, think off", "qwen-local:9b", False, 256),
    ("qwen-local:4b, think on", "qwen-local:4b", True, 2048),
]


def call(model, think, num_predict):
    body = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": PROMPT}],
        "stream": False,
        "think": think,
        "options": {"num_predict": num_predict, "seed": 7},
    }).encode()
    req = urllib.request.Request(URL, body, {"Content-Type": "application/json"})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=900) as r:
        d = json.load(r)
    wall = time.time() - t0
    msg = d.get("message", {})
    return {
        "wall_s": round(wall, 1),
        "load_s": round(d.get("load_duration", 0) / 1e9, 1),
        "prompt_tokens": d.get("prompt_eval_count"),
        "prompt_tok_s": round(d.get("prompt_eval_count", 0) / (d.get("prompt_eval_duration", 1) / 1e9), 1),
        "gen_tokens": d.get("eval_count"),
        "gen_tok_s": round(d.get("eval_count", 0) / (d.get("eval_duration", 1) / 1e9), 2),
        "thinking_chars": len(msg.get("thinking") or ""),
        "answer_chars": len(msg.get("content") or ""),
        "done_reason": d.get("done_reason"),
    }


for label, model, think, n in RUNS:
    for attempt in ("cold", "warm"):
        if attempt == "warm" and (model == "qwen3.5:4b" or think):
            continue
        r = call(model, think, n)
        print(json.dumps({"run": label, "attempt": attempt, **r}), flush=True)
