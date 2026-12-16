#!/bin/sh

#stops the script if a command does not pass
set -e

echo "Pulling configured image..."
docker compose pull web

echo "Deploying application..."
docker compose up -d --no-build --force-recreate web

echo "Waiting for application to become ready..."

attempt=1
max_attempts=15
#Helps allow application to become ready first
while [ "$attempt" -le "$max_attempts" ]; do
  if curl -fsS http://localhost:5000/ > /dev/null; then
    echo "Deployment successful!"
    echo ""
    echo "Deployed services and images:"
    docker compose ps
    exit 0
  fi

    echo "Attempt $attempt/$max_attempts failed. Retrying..."
    sleep 2
    attempt=$((attempt + 1))
done

echo "Deployment verification failed after $max_attempts attempts."
exit 1
