#!/usr/bin/env bash
# Serve the Making Software recreation on http://127.0.0.1:8931/
set -euo pipefail
cd "$(dirname "$0")"
PORT="${1:-8931}"
echo "Serving Making Software recreation at http://127.0.0.1:${PORT}/"
exec python3 -m http.server "$PORT" --bind 127.0.0.1
