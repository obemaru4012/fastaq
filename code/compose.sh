#!/bin/bash
ENV=$1
ACTION=$2  # up | exec | down | restart | build
CONTAINER=$3

if [[ -z "$ENV" || -z "$ACTION" ]]; then
  echo "Usage: ./compose.sh [local|develop|production] [up|exec|down|restart|build] [container-name]"
  exit 1
fi

BASE_DIR="./docker/$ENV"

COMPOSE_FILE="$BASE_DIR/docker-compose.$ENV.yml"
ENV_FILE="$BASE_DIR/.env"

if [[ ! -f "$COMPOSE_FILE" ]]; then
  echo "Compose file not found: $COMPOSE_FILE"
  exit 1
fi

if [[ ! -f "$ENV_FILE" ]]; then
  echo "Env file not found: $ENV_FILE"
  exit 1
fi

case $ACTION in
  up)
    docker compose -f "$COMPOSE_FILE" --env-file "$ENV_FILE" up -d --build
    ;;
  exec)
    if [[ -z "$CONTAINER" ]]; then
      echo "Need container name for 'exec'"
      exit 1
    fi
    docker compose -f "$COMPOSE_FILE" --env-file "$ENV_FILE" exec "$CONTAINER" bash
    ;;
  down)
    docker compose -f "$COMPOSE_FILE" --env-file "$ENV_FILE" down
    ;;
  restart)
    docker compose -f "$COMPOSE_FILE" --env-file "$ENV_FILE" down
    docker compose -f "$COMPOSE_FILE" --env-file "$ENV_FILE" up -d --build
    ;;
  build)
    docker compose -f "$COMPOSE_FILE" --env-file "$ENV_FILE" build --no-cache
    ;;
  ps)
    docker compose -f "$COMPOSE_FILE" --env-file "$ENV_FILE" ps -a
    ;;
  logs)
    if [[ -z "$CONTAINER" ]]; then
      docker compose -f "$COMPOSE_FILE" --env-file "$ENV_FILE" logs -f
    else
      docker compose -f "$COMPOSE_FILE" --env-file "$ENV_FILE" logs -f "$CONTAINER"
    fi
    ;;
  *)
    echo "Invalid action. Choose up, exec, down, restart, build, ps, or logs."
    exit 1
    ;;
esac