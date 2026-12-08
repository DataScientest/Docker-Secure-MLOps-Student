# Chapter 2 Instructions: Daemonless Builds with Kaniko and BuildKit Rootless

## Objectives

1. Prepare an output directory for portable image tarballs (`/tmp/out`) and inspect available Seccomp/AppArmor profiles.
2. Build `lab-api` without a host Docker daemon using `moby/buildkit:v0.35.1-rootless` (`buildctl-daemonless.sh`) and targeted security profiles.
3. Build the exact same `Dockerfile` using Kaniko in userspace.
4. Load both archives into your local runtime and verify identical image configuration.

## Tasks

### Exercise 2.0: Prepare Output Directory and Check Profiles

1. Verify `Dockerfile` is present in the repository root.
2. Create `/tmp/out`.
3. Check `profiles/buildkit-rootless-seccomp.json` (or `/etc/docker/seccomp/buildkit-rootless.json` if pre-installed by your admin) and AppArmor status on your host.

### Exercise 2.1: Build with BuildKit Rootless

1. Run `moby/buildkit:v0.35.1-rootless` with `--entrypoint buildctl-daemonless.sh` and `BUILDKITD_FLAGS="--oci-worker-no-process-sandbox"`.
2. Mount the repository context read-only (`ro`) at `/work` and `/tmp/out` at `/out`.
3. Apply the Seccomp profile (`profiles/buildkit-rootless-seccomp.json`) and, on AppArmor-enabled Ubuntu hosts (skip when `/sys/module/apparmor/parameters/enabled` is `N`), the admin AppArmor profile (`buildkit-rootless`).
4. Export the image archive to `/tmp/out/lab-buildkit.tar`.

### Exercise 2.2: Build with Kaniko

1. Run Kaniko (using your enterprise fork mirror of `chainguard-forks/kaniko`, or `gcr.io/kaniko-project/executor:v1.24.0` for observation on the training VM) with `/workspace` mounted read-only (`ro`) and `/tmp/out` mounted at `/out`.
2. Pass `--no-push` and `--tar-path /out/lab-kaniko.tar`.

### Exercise 2.3: Load and Compare Both Image Archives

1. Load both `/tmp/out/lab-buildkit.tar` and `/tmp/out/lab-kaniko.tar` into your local container runtime.
2. Inspect `Config.User` and `Config.Entrypoint` for both images to confirm functional equivalence.
