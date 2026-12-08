# Chapter 3 Instructions: Running Rootless Containers with Docker and Podman

## Objectives

1. Verify rootless status and `lab-api:1.0.0` availability across Docker and Podman.
2. Run a two-container stack (`lab-api` + `redis:7-alpine`) with a dedicated network and named volume under Docker, then reproduce the exact workflow under Podman rootless.
3. Verify on the host that containerized processes run under your ordinary user rather than `root`.
4. Observe and resolve the rootless UID mapping pitfall on a writable bind mount using `--userns=keep-id`.

## Tasks

### Exercise 3.0: Verify Rootless Runtimes and Image Availability

1. Inspect `docker info` security options and `podman info` rootless status.
2. Confirm `lab-api:1.0.0` is available locally (or build/load it from Chapter 1/2).

### Exercise 3.1: Run, Inspect, and Connect with Docker

1. Create a custom network `lab-net` and a named volume `lab-data`.
2. Start `redis:7-alpine` named `lab-redis` on `lab-net` with `lab-data` mounted at `/data`.
3. Start `lab-api:1.0.0` named `lab-api` on `lab-net`, publishing port `8000:8000` and setting `BACKEND_URL=redis://lab-redis:6379`.
4. Inspect logs, verify internal DNS resolution of `lab-redis` via `docker exec`, query `/health` and `/info`, and inspect host process ownership with `ps -ef`.
5. Clean up containers, network, and volume.

### Exercise 3.2: Reproduce the Workflow with Podman Rootless

1. Repeat the exact network, volume, `lab-redis`, and `lab-api` lifecycle using `podman`. (On Ubuntu 22.04 with Podman 3.x/CNI, if `podman run` reports a CNI plugin version error after `podman network create`, run `sed -i 's/"1.0.0"/"0.4.0"/' ~/.config/cni/net.d/lab-net.conflist`; Podman 4+ with `netavark` does not require this step.)
2. Check logs, DNS/connectivity, `/health`, `/info`, and host `ps -ef` ownership (note that internal UID `1000` appears under a subordinate host UID such as `100999`).
3. Clean up containers, network, and volume.

### Exercise 3.3: Resolve Bind-Mount UID Mapping with `--userns=keep-id`

1. Create a local directory `~/lab-bind`.
2. Mount it as a bind mount at `/data` in a `podman run --rm` container based on `lab-api:1.0.0` (running as `appuser`, UID `1000`) without `--userns=keep-id`, and observe why creating `/data/test.txt` fails.
3. Re-run with `--userns=keep-id`, observe ownership and successful write, then remove `~/lab-bind`.
