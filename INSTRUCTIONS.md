# Chapter 5 Instructions: Preserving Kernel Protections (Scope, Seccomp, AppArmor)

## Objectives

1. Check host confinement status (AppArmor availability and baseline `alpine:3.20` image).
2. Inspect `/proc/self/status` and `/proc/self/attr/current` inside a hardened container (`--read-only`, `--tmpfs /tmp:rw,noexec,nosuid,size=32m`, `--user 1000:1000`, `--cap-drop=ALL`, `--security-opt=no-new-privileges`, `--network none`).
3. Verify experimentally that seven restricted operations behave as expected (six blocked, only volatile `/tmp` data writes allowed).

## Tasks

### Exercise 5.0: Check Host Confinement Environment

1. Verify you are in the `Docker-Secure-MLOps-Student` workspace.
2. Check `/sys/module/apparmor/parameters/enabled`.
3. Pull `docker.io/library/alpine:3.20`.

### Exercise 5.1: Audit Kernel Protections in `/proc/self/status`

1. Run a standard `alpine:3.20` container and display `Uid`, `CapEff`, `NoNewPrivs`, and `Seccomp` from `/proc/self/status`.
2. Run a hardened container with `--read-only`, `--tmpfs /tmp:rw,noexec,nosuid,size=32m`, `--user 1000:1000`, `--cap-drop=ALL`, `--security-opt=no-new-privileges` (Docker also accepts `:true`, while Podman requires omitting `:true`), and `--network none`, and verify `CapEff: 0000000000000000`, `NoNewPrivs: 1`, `Seccomp: 2`, and `/proc/self/attr/current`.

### Exercise 5.2: Verify Actions That Must Be Refused

Run a hardened container with only the repository directory mounted read-only (`ro`) at `/work` and verify:

1. Writing `/forbidden-root.txt` on `/` fails (`Read-only file system`).
2. Writing `/work/forbidden-write.txt` in the `:ro` mount fails (`Read-only file system`).
3. Reading `/etc/shadow` fails (`Permission denied`).
4. Accessing `/var/run/docker.sock` fails (absent inside container).
5. Making an outbound HTTP request fails (`--network none`).
6. Executing a script created under `/tmp` fails (`noexec` mount option).
7. Writing a non-executable temporary file `/tmp/data.txt` succeeds.
