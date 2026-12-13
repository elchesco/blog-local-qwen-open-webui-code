#!/usr/bin/env bash
# Section "Pinning the thread count": build the pinned models inside the
# Ollama container. Any new base model needs the same treatment; the stock
# tag stays installed but is hidden from Open WebUI (04-open-webui/).
#
#   ./create-models.sh
set -euo pipefail
cd "$(dirname "$0")"

ollama pull qwen3.5:4b
ollama pull qwen3.5:latest

ollama create qwen-local:4b -f Modelfile.qwen-local-4b
ollama create qwen-local:9b -f Modelfile.qwen-local-9b

for m in qwen-local:4b qwen-local:9b; do
  echo "== $m"
  ollama show "$m" --modelfile | grep -E '^PARAMETER (num_thread|num_ctx)'
done
