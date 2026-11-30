"""Public-DNS email authentication check (SPF and DMARC) for a list of domains.

Reads only public DNS TXT records, the same records every receiving mail
server reads. It sends no mail, scans no ports and touches no host owned by
the domain. Safe to run against prospects before contact.

Resolvers, in order: dnspython (system DNS) if installed, else Google Public
DNS over HTTPS (https://dns.google/resolve). Standard library otherwise.

Usage:
    python3 mail_auth.py example.com other.ca
    python3 mail_auth.py --leads ../leads/leads.csv --write
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

Resolver = Callable[[str], list[str]]


def unquote_txt(data: str) -> str:
    """DoH returns TXT data as one or more quoted chunks: '"v=spf1 a" " -all"'."""
    data = data.strip()
    if '"' not in data:
        return data
    parts, buf, inside = [], [], False
    i = 0
    while i < len(data):
        ch = data[i]
        if ch == "\\" and inside and i + 1 < len(data):
            buf.append(data[i + 1])
            i += 2
            continue
        if ch == '"':
            if inside:
                parts.append("".join(buf))
                buf = []
            inside = not inside
        elif inside:
            buf.append(ch)
        i += 1
    return "".join(parts)


def doh_resolver(name: str) -> list[str]:
    url = "https://dns.google/resolve?" + urllib.parse.urlencode({"name": name, "type": "TXT"})
    with urllib.request.urlopen(url, timeout=10) as resp:  # noqa: S310 (fixed https host)
        body = json.load(resp)
    if body.get("Status") not in (0, 3):  # 0 NOERROR, 3 NXDOMAIN
        raise RuntimeError(f"DNS status {body.get('Status')} for {name}")
    return [unquote_txt(a["data"]) for a in body.get("Answer", []) if a.get("type") == 16]


def dnspython_resolver(name: str) -> list[str]:
    import dns.resolver  # type: ignore

    try:
        answers = dns.resolver.resolve(name, "TXT", lifetime=10)
    except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer):
        return []
    return [b"".join(r.strings).decode("utf-8", "replace") for r in answers]


def default_resolver() -> Resolver:
    try:
        import dns.resolver  # type: ignore  # noqa: F401

        return dnspython_resolver
    except ImportError:
        return doh_resolver


def parse_spf(records: list[str]) -> dict:
    spf = [r for r in records if r.lower().startswith("v=spf1")]
    if not spf:
        return {"status": "NO_SPF", "record": ""}
    if len(spf) > 1:
        return {"status": "MULTIPLE_SPF", "record": " || ".join(spf)}
    rec = spf[0]
    terms = rec.lower().split()
    all_term = next((t for t in terms if t.lstrip("+-~?") == "all"), "")
    status = {
        "-all": "SPF_HARDFAIL", "~all": "SPF_SOFTFAIL", "?all": "SPF_NEUTRAL",
        "+all": "SPF_PASS_ALL", "all": "SPF_PASS_ALL", "": "SPF_NO_ALL",
    }[all_term]
    return {"status": status, "record": rec}


def parse_dmarc(records: list[str]) -> dict:
    dm = [r for r in records if r.replace(" ", "").lower().startswith("v=dmarc1")]
    if not dm:
        return {"status": "NO_DMARC", "policy": "", "pct": "", "rua": "", "record": ""}
    if len(dm) > 1:
        return {"status": "INVALID_MULTIPLE_DMARC", "policy": "", "pct": "", "rua": "",
                "record": " || ".join(dm)}
    tags = {}
    for part in dm[0].split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            tags[k.strip().lower()] = v.strip()
    policy = tags.get("p", "").lower()
    pct = tags.get("pct", "100")
    if policy == "none":
        status = "MONITOR_ONLY"
    elif policy in ("quarantine", "reject"):
        status = "ENFORCED" if pct == "100" else "PARTIAL_ENFORCEMENT"
    else:
        status = "INVALID_POLICY"
    return {"status": status, "policy": policy, "pct": pct, "rua": tags.get("rua", ""),
            "record": dm[0]}


FINDINGS = {
    "NO_DMARC": "has no DMARC record, so receiving mail servers get no instruction from "
                "the domain owner on what to do with mail that fails authentication",
    "MONITOR_ONLY": "has a DMARC record set to p=none, which reports on spoofed mail but "
                    "does not ask receivers to block it",
    "PARTIAL_ENFORCEMENT": "has DMARC enforcement applied to only part of failing mail (pct below 100)",
    "INVALID_MULTIPLE_DMARC": "publishes more than one DMARC record, which receivers treat as no policy",
    "INVALID_POLICY": "has a DMARC record with a missing or unrecognized policy",
    "ENFORCED": "has DMARC enforcement in place",
}


def check(domain: str, resolve: Resolver) -> dict:
    domain = domain.strip().lower().removeprefix("www.")
    spf = parse_spf(resolve(domain))
    dmarc = parse_dmarc(resolve(f"_dmarc.{domain}"))
    return {
        "domain": domain,
        "spf_status": spf["status"],
        "spf_record": spf["record"],
        "dmarc_status": dmarc["status"],
        "dmarc_policy": dmarc["policy"],
        "dmarc_record": dmarc["record"],
        "finding": f"{domain} {FINDINGS[dmarc['status']]}.",
        "checked_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }


CONTROL_NAME = "_dmarc.google.com"  # publicly known to carry a p=reject record


class ResolverNotTrusted(RuntimeError):
    pass


def self_test(resolve: Resolver) -> None:
    """Refuse to run on a resolver that hides records (a filtered or sinkholed DNS).

    Without this, a broken resolver makes every domain look like it has no DMARC,
    and that false claim would end up in outreach.
    """
    try:
        status = parse_dmarc(resolve(CONTROL_NAME))["status"]
    except Exception as exc:
        raise ResolverNotTrusted(f"control lookup failed: {exc}") from exc
    if status != "ENFORCED":
        raise ResolverNotTrusted(
            f"control lookup of {CONTROL_NAME} returned {status}; this resolver is not "
            "returning real records, so no results were written")


def update_leads(path: Path, resolve: Resolver) -> list[dict]:
    self_test(resolve)
    with open(path, newline="") as fh:
        reader = csv.DictReader(fh)
        fields = list(reader.fieldnames or [])
        rows = list(reader)
    for col in ("dmarc_status", "spf_status", "checked_at", "dmarc_finding"):
        if col not in fields:
            fields.append(col)
    for row in rows:
        try:
            res = check(row["domain"], resolve)
            row.update({"dmarc_status": res["dmarc_status"], "spf_status": res["spf_status"],
                        "checked_at": res["checked_at"], "dmarc_finding": res["finding"]})
        except Exception as exc:  # keep going; record the failure, never guess
            row.update({"dmarc_status": "UNKNOWN", "spf_status": "UNKNOWN",
                        "checked_at": "", "dmarc_finding": f"lookup failed: {exc}"})
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    return rows


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("domains", nargs="*")
    ap.add_argument("--leads", type=Path, help="leads CSV with a 'domain' column")
    ap.add_argument("--write", action="store_true", help="write results back into --leads")
    a = ap.parse_args(argv)
    resolve = default_resolver()
    try:
        self_test(resolve)
    except ResolverNotTrusted as exc:
        print(f"STOP: {exc}", file=sys.stderr)
        return 2
    if a.leads:
        if not a.write:
            ap.error("--leads needs --write (results are written into the file)")
        rows = update_leads(a.leads, resolve)
        counts: dict[str, int] = {}
        for r in rows:
            counts[r["dmarc_status"]] = counts.get(r["dmarc_status"], 0) + 1
        print(json.dumps(counts, indent=2))
        return 0
    if not a.domains:
        ap.error("give domains or --leads")
    w = csv.DictWriter(sys.stdout, extrasaction="ignore", fieldnames=[
        "domain", "spf_status", "dmarc_status", "dmarc_policy", "finding"])
    w.writeheader()
    for d in a.domains:
        w.writerow(check(d, resolve))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
