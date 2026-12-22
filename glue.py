#!/usr/bin/env python3
"""Stripe payment -> client folder -> onboarding email -> signed authorization -> scan -> report email.
Commands: poll | authorize SLUG --by NAME --form PATH | monthly | send [--approve].
Every email is queued in outbox/ first; nothing is sent without `send --approve`."""
import argparse, datetime as dt, email, json, shutil, smtplib, sys
from email.message import EmailMessage
from pathlib import Path

from common import BRAND, ROOT, env, http, log
import scanner

CLIENTS, OUTBOX, STATE = ROOT / "clients", ROOT / "outbox", ROOT / "state.json"
for d in (CLIENTS, OUTBOX, ROOT / "sent"):
    d.mkdir(exist_ok=True)
TIERS = {env("STRIPE_LINK_AUDIT"): "audit", env("STRIPE_LINK_SHIELD"): "shield",
         env("STRIPE_LINK_AUTOMATE"): "shield_automate"}

def queue(to, subject, body, attach=None):
    msg = EmailMessage()
    msg["From"], msg["To"], msg["Subject"] = BRAND["email"], to, subject
    msg.set_content(body + f"\n\n{BRAND['company']}\n{BRAND['address']}\n")
    if attach:
        msg.add_attachment(Path(attach).read_bytes(), maintype="application", subtype="pdf", filename=Path(attach).name)
    p = OUTBOX / f"{dt.datetime.now():%Y%m%d-%H%M%S-%f}-{to.split('@')[0][:20]}.eml"
    p.write_bytes(bytes(msg)), log.info("queued %s -> %s", subject, p.name)

def stripe_events(etype, since):
    r = http("GET", "https://api.stripe.com/v1/events", params={"type": etype, "created[gt]": since, "limit": 100},
             auth=(env("STRIPE_SECRET_KEY"), ""), bucket="stripe", per_sec=5)
    if r is None or r.status_code != 200:
        sys.exit(f"Stripe events failed: {'no response' if r is None else r.status_code}")
    return r.json()["data"][::-1]  # oldest first

def poll():
    state = json.loads(STATE.read_text()) if STATE.exists() else {"since": 0}
    for ev in stripe_events("checkout.session.completed", state["since"]):
        s = ev["data"]["object"]
        email = (s.get("customer_details") or {}).get("email", "")
        fields = {f["key"]: (f.get("text") or {}).get("value") for f in s.get("custom_fields", [])}
        domain = (fields.get("domain") or email.split("@")[-1]).lower().strip()
        (folder := CLIENTS / domain).mkdir(parents=True, exist_ok=True)
        client = {"email": email, "domain": domain, "tier": TIERS.get(s.get("payment_link"), "unknown"),
                  "subscription": s.get("subscription"), "paid_at": ev["created"], "authorized": False,
                  "status": "active"}
        (folder / "client.json").write_text(json.dumps(client, indent=2))
        queue(email, f"Welcome to {BRAND['name']}: two quick forms",
              f"Thanks for signing up. Two steps before we start:\n1. Onboarding form: {env('ONBOARDING_FORM_URL')}\n"
              f"2. Authorization to scan (signed by someone who controls {domain}): {env('AUTH_FORM_URL')}\n"
              "We begin checks only after the signed authorization arrives.")
        state["since"] = max(state["since"], ev["created"])
    for ev in stripe_events("customer.subscription.deleted", state.get("since_cancel", 0)):
        for cj in CLIENTS.glob("*/client.json"):
            if (c := json.loads(cj.read_text())).get("subscription") == ev["data"]["object"]["id"]:
                cj.write_text(json.dumps({**c, "status": "cancelled"}, indent=2))
        state["since_cancel"] = max(state.get("since_cancel", 0), ev["created"])
    STATE.write_text(json.dumps(state))

def scan_and_queue(c, folder, subject):
    prev = sorted(folder.glob(f"{c['domain']}-*.json"))
    res = scanner.run(c["domain"], folder, prev=json.loads(prev[-1].read_text()) if prev else None, client=c["domain"])
    queue(c["email"], subject, f"Your report is attached. Score: {res['score']}/100. Book your review: {BRAND['booking']}",
          sorted(folder.glob(f"{c['domain']}-*.pdf"))[-1])

def authorize(slug, by, form):
    c = json.loads(((folder := CLIENTS / slug) / "client.json").read_text())
    shutil.copy(form, folder / f"authorization{Path(form).suffix}")
    c.update(authorized=True, authorized_by=by, authorized_on=dt.date.today().isoformat())
    (folder / "client.json").write_text(json.dumps(c, indent=2))
    scan_and_queue(c, folder, f"Your {BRAND['name']} security report")

def monthly():
    for cj in CLIENTS.glob("*/client.json"):
        c = json.loads(cj.read_text())
        if c["status"] == "active" and c["authorized"] and c["tier"] != "audit":
            try:
                scan_and_queue(c, cj.parent, f"{BRAND['name']}: monthly summary for {c['domain']}")
            except Exception as e:  # one client failing must not stop the run
                log.error("monthly scan %s failed: %s", c["domain"], e)

def send(approve):
    for p in sorted(OUTBOX.glob("*.eml")):
        msg = email.message_from_bytes(p.read_bytes())
        print(f"{p.name}: to {msg['To']} | {msg['Subject']}")
        if approve:
            with smtplib.SMTP_SSL(env("SMTP_HOST"), int(env("SMTP_PORT", "465")), timeout=30) as smtp:
                smtp.login(env("SMTP_USER"), env("SMTP_PASSWORD"))
                smtp.send_message(msg)
            p.rename(ROOT / "sent" / p.name)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="ClearGlass Shield automation glue")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("poll"), sub.add_parser("monthly")
    au = sub.add_parser("authorize")
    au.add_argument("slug"), au.add_argument("--by", required=True), au.add_argument("--form", required=True)
    sub.add_parser("send").add_argument("--approve", action="store_true")
    a = ap.parse_args()
    {"poll": poll, "monthly": monthly, "authorize": lambda: authorize(a.slug, a.by, a.form),
     "send": lambda: send(a.approve)}[a.cmd]()
