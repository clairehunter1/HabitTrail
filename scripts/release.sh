#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR=$(cd "$(dirname "$0")/.." && pwd)
echo "Packaging (dry) from ${ROOT_DIR}"
tar -czf habitrail-dist.tar.gz README.md pyproject.toml habitrail examples || true
echo "created habitrail-dist.tar.gz"

