#!/usr/bin/env bash
# Section "Thinking off, everywhere".
#
# Qwen 3.5 reasons before answering unless told not to. On CPU that turns a
# short answer into minutes. Every caller that is not Open WebUI (scripts,
# n8n, other apps) has to send "think": false itself.
#
#   ./api-think-false.sh "Summarize this in one line: ..."
set -euo pipefail
OLLAMA=${OLLAMA:-http://192.168.1.20:11434}

jq -n --arg p "${1:?prompt}" \
  '{model: "qwen-local:4b", stream: false, think: false,
    messages: [{role: "user", content: $p}]}' |
  curl -s "$OLLAMA/api/chat" -H 'Content-Type: application/json' -d @- |
  jq -r '.message.content'
