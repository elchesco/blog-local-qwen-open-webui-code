"""Section "The fix: one loaded model": load 4b, 9b, 4b in a row and print
what is resident after each call. With OLLAMA_MAX_LOADED_MODELS=1 only one
model should ever be listed, and load_s is the price of each switch.

    python3 swap-test.py
"""
import json, time, urllib.request
B = "http://192.168.1.20:11434"
def chat(m):
    body = json.dumps({"model": m, "stream": False, "think": False, "messages": [{"role": "user", "content": "Say hi in three words."}], "options": {"num_predict": 16}}).encode()
    t = time.time()
    with urllib.request.urlopen(urllib.request.Request(B + "/api/chat", body, {"Content-Type": "application/json"}), timeout=600) as r:
        d = json.load(r)
    with urllib.request.urlopen(B + "/api/ps") as r:
        ps = [(x["name"], round(x["size"] / 2**30, 2)) for x in json.load(r)["models"]]
    print(json.dumps({"model": m, "wall_s": round(time.time() - t, 1), "load_s": round(d["load_duration"] / 1e9, 1), "loaded": ps}), flush=True)
for m in ["qwen-local:4b", "qwen-local:9b", "qwen-local:4b"]:
    chat(m)
