#!/bin/bash
set -euo pipefail

# Configuration
readonly APP_ENV_FILE="./html/.env"
readonly COMPOSE_FILE="compose.yml"
readonly NETWORK_NAME="djangotutorial-network"
readonly PROJECT_NAME="djangotutorial"

if [[ ! -f "${APP_ENV_FILE}" ]]; then
  echo "Error: .env file not found. Please create one at ${APP_ENV_FILE}." >&2
  exit 1
fi

APPLICATION_GID=$(id -g)
APPLICATION_UID=$(id -u)
export APPLICATION_GID APPLICATION_UID

COMPOSE_CMD="docker compose --env-file ${APP_ENV_FILE} --file ${COMPOSE_FILE} --project-name ${PROJECT_NAME}"

case "${1:-start}" in
"stop")
  echo "Stopping $PROJECT_NAME..."
  ${COMPOSE_CMD} down --remove-orphans
  ;;
"start" | "")
  docker network create "$NETWORK_NAME" >/dev/null 2>&1 || true
  echo "Building $PROJECT_NAME..."
  ${COMPOSE_CMD} build --build-arg APPLICATION_GID="${APPLICATION_GID}" --build-arg APPLICATION_UID="${APPLICATION_UID}"

  echo "Starting Docker containers..."
  ${COMPOSE_CMD} up
  ;;
*)
  echo "Usage: $0 [start|stop]" >&2
  exit 1
  ;;
esac