# Seccomp and AppArmor Profiles for Rootless BuildKit

Running `moby/buildkit:v0.35.1-rootless` inside an unprivileged container requires creating nested user namespaces (`RootlessKit`) and mounting layers with `fuse-overlayfs`. Many online guides recommend passing `--security-opt seccomp=unconfined --security-opt apparmor=unconfined`, which disables two full kernel security layers.

In a hardened enterprise environment, administrators prepare targeted profiles on the host instead:

- **`buildkit-rootless-seccomp.json`**: Derived from Moby's default Seccomp profile, adding only the syscalls required by `RootlessKit` and nested `runc` inside a user namespace (`clone`, `clone3`, `unshare`, `setns`, `pivot_root`, `mount`, `umount`, `umount2`, `sethostname`, `setdomainname`) while keeping dangerous syscalls (`kexec_load`, `reboot`, `ptrace`, kernel module loading) blocked. Combined with `BUILDKITD_FLAGS="--oci-worker-no-process-sandbox"`, builds run with `Seccomp: 2` active.
- **`buildkit-rootless.apparmor`**: Reference AppArmor profile for Ubuntu 24.04+ systems where unprivileged user namespaces are restricted by default (`kernel.apparmor_restrict_unprivileged_userns = 1`). An administrator installs and loads this profile into `/etc/apparmor.d/buildkit-rootless` via `apparmor_parser`.

## Usage Notes

- On an Ubuntu 24.04+ training VM prepared by an administrator, use both the Seccomp file and `--security-opt apparmor=buildkit-rootless` (or the path/name provided by your admin).
- On environments where AppArmor is disabled in the kernel (for example WSL2 or kernels without AppArmor LSM), `--security-opt seccomp=profiles/buildkit-rootless-seccomp.json` still enforces Seccomp filtering (`Seccomp: 2`).
