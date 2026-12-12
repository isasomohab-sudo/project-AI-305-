#!/bin/sh
set -eu
docker build -t ai305-cars .
id=$(docker run -d -p 127.0.0.1:5001:5000 ai305-cars)
trap 'docker logs "$id" > Task4_Deployment/Container_Logs.txt 2>&1; cat Task4_Deployment/Container_Logs.txt; docker rm -f "$id"' EXIT
for attempt in $(seq 1 30); do
    if python smoke.py; then exit 0; fi
    sleep 1
done
exit 1
