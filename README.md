# lab-restricted: Containers in Restricted Environments

Welcome to the starter repository for **lab-restricted**, the hands-on project accompanying the *Containers in Restricted Environments* module.

Unlike a standard Docker setup where `sudo`, `root`, or `/var/run/docker.sock` are freely available, this module simulates enterprise workstations and hardened CI runners where privileges are strictly limited. You will learn how to build, run, orchestrate, audit, scan, and publish container images using **BuildKit rootless**, **Kaniko**, **Docker rootless**, and **Podman rootless**.

## The Application

`lab-restricted` is a minimal FastAPI service (`lab-api`) designed to expose its actual runtime environment so you can verify permissions, secrets, and network connectivity experimentally:

| Endpoint | Role |
|---|---|
| `GET /health` | Returns `{"status": "ok"}` for container health checks |
| `GET /info` | Returns runtime `uid`, `user`, whether `/run/secrets/api_token` is mounted (`secret_mounted`), and `BACKEND_URL` |

## Prerequisites

- Linux workstation or training VM (with `uidmap`, `fuse-overlayfs`, `slirp4netns` or `pasta`)
- Rootless container runtime(s): Podman rootless and/or Docker rootless
- No `sudo` and no `/var/run/docker.sock` access required for builds or scans

## Getting Started

Fork or clone this repository, then check out the branch matching the chapter you are working on (`chapter-01` through `chapter-06`):

```shell
git clone https://github.com/DataScientest/Docker-Secure-MLOps-Student.git
cd Docker-Secure-MLOps-Student
git checkout chapter-01
```

Each chapter branch provides the exact starting state for that chapter along with an `INSTRUCTIONS.md` file listing the tasks to complete. Solutions are intentionally omitted from this repository.

## Project Structure

```text
.
├── app/
│   └── main.py                             FastAPI application (/health and /info)
├── profiles/
│   ├── README.md                           Admin-prepared Seccomp & AppArmor guidance
│   ├── buildkit-rootless-seccomp.json      Targeted Seccomp profile for BuildKit rootless
│   └── buildkit-rootless.apparmor          Reference AppArmor profile for Ubuntu 24.04+
├── .gitignore
├── requirements.txt                        Pinned Python dependencies
└── README.md
```

Dockerfiles, `.dockerignore`, Compose manifests, and build configurations are introduced progressively across branches `chapter-01` to `chapter-06`.
