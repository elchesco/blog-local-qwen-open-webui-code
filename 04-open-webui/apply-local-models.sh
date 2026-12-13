#!/usr/bin/env bash
# Section "Per-model settings live in the database": push local-models.py
# into the running container and restart it. The admin account must exist
# (create it in the UI first).
#
#   ./apply-local-models.sh
set -euo pipefail
cd "$(dirname "$0")"
C=homelab-open-webui-1

docker cp local-models.py "$C:/tmp/local-models.py"
docker exec "$C" python3 /tmp/local-models.py
docker exec "$C" rm -f /tmp/local-models.py
docker restart "$C" >/dev/null
echo "restarted $C"
