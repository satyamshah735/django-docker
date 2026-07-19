#!/bin/bash
set -euo pipefail

readonly APP_ENV_FILE="./html/.env"
readonly COMPOSE_FILE="compose.yml"
readonly PROJECT_NAME="djangotutorial"
readonly APP_CONTAINER_NAME="api-server"

APPLICATION_UID=$(id -u)
export APPLICATION_UID

echo "Connecting to $PROJECT_NAME API..."
docker compose --env-file "${APP_ENV_FILE}" --file "${COMPOSE_FILE}" --project-name "${PROJECT_NAME}" exec --user "${APPLICATION_UID}" "${APP_CONTAINER_NAME}" bash