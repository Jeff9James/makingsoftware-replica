#!/usr/bin/env bash
# Start the local replica of makingsoftware.com
# usage: ./run.sh [port]   (default 8000)
set -e
cd "$(dirname "$0")"
exec python3 serve.py "${1:-8000}"
