#!/usr/bin/env bash
# Section "Verifying it". Run from any machine on the LAN; the journal check
# needs a shell inside the Ollama container.
#
#   ./verify.sh
set -uo pipefail
OLLAMA=${OLLAMA:-http://192.168.1.20:11434}

echo "== pinned models (expect num_thread 8, num_ctx 16384)"
for m in qwen-local:4b qwen-local:9b; do
  echo "-- $m"
  curl -s "$OLLAMA/api/show" -d "{\"model\": \"$m\"}" | jq -r '.parameters' | grep -E 'num_thread|num_ctx'
done

echo "== loaded right now"
curl -s "$OLLAMA/api/ps" | jq '.models[] | {name, size_GiB: (.size / 1073741824 * 100 | round / 100), context_length}'

echo "== speed, think off (expect ~6-7 tok/s for the 4b on 8 threads)"
curl -s "$OLLAMA/api/chat" -d '{"model": "qwen-local:4b", "stream": false, "think": false,
  "messages": [{"role": "user", "content": "Explain in three sentences what a reverse proxy does."}]}' |
  jq '{gen_tokens: .eval_count, gen_tok_s: (.eval_count / (.eval_duration / 1e9))}'

echo "== OOM kills today (run inside the Ollama container)"
echo "   journalctl -u ollama --since today | grep -i oom"
