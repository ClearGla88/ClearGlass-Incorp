# ClearShield

Local, defensive monitoring for Linux hosts you own. ClearShield checks file integrity, new TCP listeners and SSH authentication failures against an approved baseline, and records every result in an HMAC-chained audit log you can verify off the host. It detects and records. It never blocks, quarantines or uploads anything.

**Status:** `1.0.0.dev1`, unreleased, evaluation stage. Read [What it does not do](#what-it-does-not-do) before relying on it. The full operating guide (permissions, real output, every command) is [OPERATIONS.md](OPERATIONS.md).

| | |
|---|---|
| Runtime | Python 3.10 or newer, standard library only, no third-party dependencies |
| Platforms | Linux with `/proc` |
| Tests | 204 passed, 2 skipped; 89% line coverage of `clearshield_core` (Python 3.13, run 2026-11-30) |
| CI | Python 3.10 to 3.13, line-coverage floor 87%, Linux smoke run as an unprivileged user, ruff, zizmor |
| Licence | [INPUT NEEDED: licence decision; see Licence] |

## The problem

Small security teams need to know when a critical file changes, when a new port starts listening, or when SSH failures spike, and they need to prove later that the record was not edited. Most agents that do this ship data off the host, need a vendor console, or claim protections they cannot show. ClearShield does a narrow job on the host, and every claim in this README is tied to a test or to a stated limit.

## Architecture

```mermaid
flowchart LR
    CLI["cli.py<br/>init, baseline, scan, verify,<br/>checkpoint, rotate, purge"] --> CFG["config.py<br/>watch list, limits"]
    CLI --> ST["state.py<br/>HMAC-authenticated baseline"]
    subgraph Collectors
        INT["integrity.py<br/>SHA-256, mode, owner, inode"]
        LST["listeners.py<br/>/proc/net/tcp and tcp6"]
        AUTH["authlog.py<br/>auth.log, secure, journal"]
        WAV["wavfile.py / audio_live.py<br/>dBFS levels, opt-in mic"]
    end
    CLI --> INT & LST & AUTH & WAV
    INT & LST & AUTH & WAV --> RPT["report.py<br/>findings by severity"]
    RPT --> AUD["audit.py<br/>HMAC-SHA256 chained segments"]
    AUD --> CHK["checkpoint<br/>chain head stored off-host"]
    ST --> AUD
```

## Quick start (under 5 minutes)

Verified 2026-11-30 in a Linux container with Python 3.13: the whole sequence below ran in 0.39 seconds.

```bash
git clone https://github.com/[INPUT NEEDED: GitHub owner]/clearshield.git
cd clearshield
echo "demo" > /tmp/watched.txt

python3 clearshield.py --state-dir /tmp/cs-state init --watch /tmp/watched.txt
python3 clearshield.py --state-dir /tmp/cs-state baseline
echo "tampered" >> /tmp/watched.txt
python3 clearshield.py --state-dir /tmp/cs-state scan      # reports integrity/content_changed, exit status 1
python3 clearshield.py --state-dir /tmp/cs-state verify    # verifies the audit chain
```

Install as a command (pulls in no dependencies):

```bash
python3 -m pip install .
clearshield --help
```

Run the tests:

```bash
python3 -m pip install pytest
python3 -m pytest -q
```

## What it checks

| Layer | Checks | Does not |
|---|---|---|
| File integrity | SHA-256, type, mode, owner, group and inode of each watched path against the baseline | Detect malware in general, watch whole directories, or see a change made and reverted between two scans |
| TCP listeners | New `LISTEN` sockets from `/proc/net/tcp` and `tcp6`, classified by bind scope, with the owning process where permissions allow; an approved port now held by a different executable | Inspect packets, cover UDP, or prove internet reachability |
| SSH authentication | `Failed`, `Invalid user` and `Accepted` lines from OpenSSH, counted per source address in a sliding window; follows log rotation | Confirm an intrusion, cover sudo/su/console, or block an address |
| Audio (optional) | Peak and RMS in dBFS and clipping in WAV files; live microphone input is off by default and needs two opt-in steps | Measure sound-pressure level (dB SPL) or identify a source |
| Audit integrity | HMAC-SHA256 chained log, authenticated state file, exportable checkpoints | Make records tamper-proof against anyone holding the key |

## Security model

Full threat model: [SECURITY.md](SECURITY.md). Data handling: [PRIVACY.md](PRIVACY.md).

- **Tamper-evident, not tamper-proof.** Modification, reordering, insertion and replay in the audit log are detectable without the key. Truncation and rollback are detectable only against a checkpoint you stored off the host. Anyone holding the key (the monitoring user, or root) can rewrite history.
- **Untrusted input is bounded.** Auth-log lines and WAV headers are treated as attacker-controlled: anchored address parsing, escaped output, byte and duration caps.
- **Fails closed on its own state.** The state directory must be 0700, the key 0600, owned by the monitoring user and not symlinks; otherwise every command refuses to run.
- **Least privilege.** Never needs setuid. Files it cannot read are reported as `unreadable`, never as changed.
- **No egress.** ClearShield opens no outbound connection.

The 2026-11-19 review that found and fixed a key-rotation flaw was performed by an AI coding assistant. It is not an independent audit. See [AUDIT-2026-11-19.md](AUDIT-2026-11-19.md) and [CHANGELOG.md](CHANGELOG.md).

## What it does not do

- It does not prevent anything. Pair it with your existing controls.
- It has not been verified against real `sshd` output on each distribution, a populated systemd journal, a big-endian host, or live microphone hardware. Status of each item: [RELEASE_CHECKLIST.md](RELEASE_CHECKLIST.md).
- A rootkit that controls `/proc` can hide sockets and files from it.

## Benchmarks

No performance results are published yet. Numbers will be added only with this method, so anyone can reproduce them:

1. Hardware and OS recorded exactly (CPU model, cores, RAM, disk type, kernel, Python version).
2. Watched-set sizes of 10, 100 and 1,000 files at 4 KiB, 1 MiB and 100 MiB each, generated by a committed script with a fixed seed.
3. `scan` timed with `hyperfine --warmup 3 --runs 20`; peak RSS from `/usr/bin/time -v`.
4. Raw results committed as CSV beside the script; the table here links to the commit that produced it.

## Roadmap

| Item | Evidence needed to close |
|---|---|
| Real OpenSSH lines, including `sshd-session` on newer releases | Parsed log samples from at least Ubuntu 24.04 and one RHEL-family release |
| Populated systemd journal read as an unprivileged member of `systemd-journal` | CI or lab run record |
| Python 3.14 in the CI matrix | Green CI run |
| First tagged release `v1.0.0rc1` with SBOM and build provenance | Release page with attached `*.cdx.json` and attestation |
| Independent review | Named reviewer, scope and report |

## Licence

[INPUT NEEDED: licence decision by the copyright holder, after counsel review] The source this was extracted from is under a proprietary ClearGlass Inc. licence. Publishing it as open source needs the copyright holder's decision. Apache-2.0 is recommended for security tooling because it includes an explicit patent grant that enterprise legal teams know.

## Work with ClearGlass

ClearGlass reviews host-monitoring and audit-log designs for teams that need evidence they can defend. Book a call: [INPUT NEEDED: booking link]. Security reports go to the channel in [SECURITY.md](SECURITY.md), never to public issues.

CLEARGLASS: See Through Everything.
