# Code companion: local Qwen 3.5 with Open WebUI on a mini PC CPU

Stand-alone files for the post *From 0.25 to 6.6 tokens/s: local Qwen 3.5 with Open WebUI on a mini PC CPU*.

Placeholders used everywhere: Ollama at `192.168.1.20:11434`, chat UI at `chat.home.example.com`, Compose project `homelab`, models `qwen-local:4b` / `qwen-local:9b`.

## Folders

| Folder | Post section | Contents |
|---|---|---|
| `00-measure/` | TL;DR; Pinning the thread count; Thinking off; Trap | `bench.py` (fixed prompt, one JSON line per run); `bench-results.jsonl` (the raw numbers quoted in the post); `swap-test.py` + `swap-results.jsonl` (4b, 9b, 4b with one loaded model) |
| `01-ollama-lxc/` | Ollama in an LXC container | `lxc-103.conf` (Proxmox container excerpt); `override.conf` (systemd env) |
| `02-modelfile/` | Pinning the thread count | Modelfiles with `num_thread 8` + `num_ctx 16384`; `create-models.sh` |
| `03-thinking-off/` | Thinking off, everywhere | `api-think-false.sh` (what every non-UI client must send) |
| `04-open-webui/` | Open WebUI; Gemini and SearXNG | `compose.yml`; `local-models.py` + `apply-local-models.sh` (per-model settings in `webui.db`); `searxng/settings.yml` |
| `final/` | Verifying it | `verify.sh` |

Files with a `(snippet: ...)` header are partial: paste them into an existing file. Everything else can be dropped in as-is.

`override.conf` sets `OLLAMA_MAX_LOADED_MODELS=1`. Raise it only if every model you load, at its real `num_ctx`, fits in the container's memory together.

## Suggested reading order

1. `00-measure/bench-results.jsonl`, to see the numbers.
2. `02-modelfile/`, the fix that matters most.
3. `04-open-webui/compose.yml`, then `local-models.py`.

## Versions used in the post

| Component | Version |
|---|---|
| Proxmox VE | 9.3 |
| Container OS | Debian 13 (trixie), unprivileged LXC |
| Ollama | 0.40.21 |
| Models | `qwen3.5:4b`, `qwen3.5:latest` (9b) |
| Open WebUI | 0.14.0 (`ghcr.io/open-webui/open-webui:main`) |
| SearXNG | `searxng/searxng:latest` |
| Hardware | Mini PC, Intel Core i3-1220P (10 cores, 12 threads), 32 GB |
