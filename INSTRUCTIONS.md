# Chapter 6 Instructions: Securing Build Secrets, Socketless Scanning, and Publishing

## Objectives

1. Start a local test registry (`registry:3`) on port `5000` and isolate build secrets and registry authentication outside the build context.
2. Update `Dockerfile` to consume a build secret via `RUN --mount=type=secret` and audit builder permissions (`id`, `Seccomp`, `NoNewPrivs`, `/root/.ssh`).
3. Build with `moby/buildkit:v0.35.1-rootless` using targeted security profiles, export a portable archive, and push `localhost:5000/lab-api:1.0.0`.
4. Scan the image archive with Trivy without mounting `/var/run/docker.sock`.
5. Run the published image and confirm zero secret leaks in container filesystem or image history.

## Tasks

### Exercise 6.0: Start the Test Registry and Isolate Secrets

1. Run `docker.io/library/registry:3` named `lab-registry` on port `5000:5000`.
2. Create `/tmp/out`, `/tmp/restricted-secrets`, and `/tmp/restricted-auth` outside the repository directory.
3. Create `/tmp/restricted-secrets/build_token.txt` (`chmod 600`) and `/tmp/restricted-auth/config.json`.

### Exercise 6.1: Update `Dockerfile` for `--mount=type=secret` and Builder Audit

Modify `Dockerfile` in the `build` stage so the `RUN` step:

1. Mounts `build_token` via `RUN --mount=type=secret,id=build_token,target=/run/secrets/build_token`.
2. Displays `id`, lists `/run/secrets/build_token`, checks `Seccomp` and `NoNewPrivs` in `/proc/self/status`, verifies `/root/.ssh` is absent, and installs dependencies with `pip install`.

### Exercise 6.2: Build with BuildKit Rootless and Push to Test Registry

1. Run `moby/buildkit:v0.35.1-rootless` (`buildctl-daemonless.sh`) with `profiles/buildkit-rootless-seccomp.json` (and `apparmor=buildkit-rootless` when `/sys/module/apparmor/parameters/enabled` is `Y`, omitting it if `N`), `--oci-worker-no-process-sandbox`, `--progress=plain`, `--secret id=build_token,src=/run/build_token.txt`, and `config.json` mounted read-only (`ro`), exporting `/tmp/out/lab-api-1.0.0.tar`.
2. Load the archive and push `localhost:5000/lab-api:1.0.0` to the local registry (on Podman 3.x, if `podman load` tags the loaded image as `localhost/1.0.0:latest`, run `podman tag localhost/1.0.0:latest localhost:5000/lab-api:1.0.0` before `podman push`).

### Exercise 6.3: Scan with Trivy Without Docker Socket

Run `aquasec/trivy:0.77.0` on `/tmp/out/lab-api-1.0.0.tar` (`--severity HIGH,CRITICAL`) without mounting `/var/run/docker.sock`.

### Exercise 6.4: Run Published Image and Verify Zero Secret Leaks

1. Run `localhost:5000/lab-api:1.0.0` on port `8080:8000`.
2. Verify `/health` and `/info` (`uid=1000`, `user="appuser"`, `secret_mounted=false`).
3. Confirm `/run/secrets/build_token` does not exist inside the final container and inspect image layer history.
4. Clean up `lab-final`, `lab-registry`, and `/tmp/out`, `/tmp/restricted-secrets`, `/tmp/restricted-auth`.
