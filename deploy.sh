#!/usr/bin/env bash
set -euo pipefail

docker load -i "${1:-image.tar}"
if docker container inspect health-api >/dev/null 2>&1; then
    docker rm -f health-api
fi
docker run -d --name health-api --restart unless-stopped -p 127.0.0.1:8000:8000 health-api:ci
curl --fail --retry 10 --retry-all-errors http://127.0.0.1:8000/health
