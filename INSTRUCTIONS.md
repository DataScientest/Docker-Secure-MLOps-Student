# Chapter 4 Instructions: Rootless Orchestration with Docker Compose and Podman Compose

## Objectives

1. Verify Compose tooling availability across Docker and Podman on your host.
2. Write a portable `compose.yaml` with `.env`, `healthcheck`, `depends_on: condition: service_healthy`, and file-based `secrets:`.
3. Deploy and verify the exact same `compose.yaml` with `docker compose` and with `podman-compose` / `podman compose`.

## Tasks

### Exercise 4.0: Verify Compose Tooling and Canonical Image Tags

1. Check `docker compose version` and `podman-compose --version` (or `podman compose version`).
2. Tag your local image as `localhost/lab-api:1.0.0` in both Docker and Podman so a single `compose.yaml` works across both engines.

### Exercise 4.1: Create `.env`, `secrets/api_token.txt`, and `compose.yaml`

1. Create an isolated `secrets/` directory (`mkdir -p secrets && chmod 700 secrets`) and place `api_token.txt` inside it with `chmod 644 secrets/api_token.txt` so both `docker compose` and `podman-compose` (where internal `appuser` UID `1000` maps to a subordinate UID without `--userns=keep-id`) can read `/run/secrets/api_token`.
2. Copy `.env.example` to `.env`.
3. Author `compose.yaml` with:
   - a `backend` service using `docker.io/library/redis:7-alpine`, named volume `backend-data:/data`, and a `healthcheck` running `redis-cli ping`;
   - an `api` service using `localhost/lab-api:1.0.0`, port `${API_PORT}:8000`, `BACKEND_URL=${BACKEND_URL}`, `secrets: [api_token]`, and `depends_on` waiting on `backend` with `condition: service_healthy`.

### Exercise 4.2: Deploy and Verify with Docker Compose

1. Start the stack with `docker compose up -d` and check `docker compose ps`.
2. Query `/health` and `/info` (`secret_mounted` must be `true`).
3. Inspect `Config.Env` to confirm the secret value is absent from environment variables, and verify `/run/secrets/api_token` inside the `api` container.
4. Tear down the stack with `docker compose down`.

### Exercise 4.3: Deploy the Exact Same `compose.yaml` with Podman Compose

1. Without editing `compose.yaml`, start the stack with `podman-compose up -d` (or `podman compose up -d`). Note: Podman 3.x logs that the `service_healthy` condition is skipped; Podman 4+ waits for the healthcheck.
2. Verify `/health`, `/info`, and `/run/secrets/api_token`.
3. Tear down the stack with `podman-compose down` (or `podman compose down`).
