# Chapter 1 Instructions: Auditing Your Host and Understanding Build Privileges

## Objectives

1. Audit your workstation or training VM for rootless container prerequisites.
2. Inspect the starter application in `app/main.py` and `requirements.txt`.
3. Create `.dockerignore` and a production-grade multi-stage `Dockerfile` running as a non-root user.
4. Build your first image (`lab-api:1.0.0`) without `root` privileges on the host and verify its runtime user.

## Tasks

### Exercise 1.0: Audit the Training VM

Check the rootless capabilities available on your machine:

1. Display your user identity (`id`, `groups`) and check `/var/run/docker.sock`.
2. Inspect your subordinate ID ranges in `/etc/subuid` and `/etc/subgid`.
3. Query kernel user namespace parameters and test creating an unprivileged user namespace (`unshare --user --map-root-user id`).
4. Verify the availability of `newuidmap`, `slirp4netns`, `pasta`, `fuse-overlayfs`, `docker`, `podman`, and `/dev/fuse`.
5. Check rootless status for Docker and Podman, and verify that binding a privileged port (`80`) is refused.

### Exercise 1.1: Configure `.dockerignore` and `Dockerfile`

Review `app/main.py` and `requirements.txt`, then create:

1. `.dockerignore` excluding `__pycache__`, `*.pyc`, `.git`, `.env`, `secrets/`, and `*.txt` (while keeping `requirements.txt` via `!requirements.txt`).
2. A multi-stage `Dockerfile` based on `python:3.12-slim` that:
   - installs Python dependencies in a `build` stage under `/install`;
   - creates an unprivileged user `appuser` (UID `1000`) and installs `curl` in the `final` stage;
   - copies installed packages and `app/` with `--chown=appuser:appuser`;
   - switches to `USER appuser`;
   - exposes port `8000`, configures a `HEALTHCHECK` on `/health`, and starts `uvicorn` in exec form.

### Exercise 1.2: Run Your First Rootless Build

1. Build `lab-api:1.0.0` using `podman build` (and/or rootless `docker image build`).
2. Inspect `Config.User` on the built image.
3. Run a disposable container calling `id` to confirm the runtime user is `appuser` (UID `1000`).
