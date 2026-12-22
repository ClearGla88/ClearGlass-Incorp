"""Shared config, logging, rate limiting, HTTP and DNS helpers for ClearGlass Shield."""
import logging, os, threading, time
from pathlib import Path

import dns.exception, dns.resolver, requests
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")
logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"),
                    format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("shield")
ADDRESS_PLACEHOLDER = "[SET BRAND_ADDRESS IN .env]"


def env(key, default=""):
    return os.getenv(key, default).strip()


BRAND = {k: env(f"BRAND_{k.upper()}", d) for k, d in {
    "name": "ClearGlass Shield", "company": "ClearGlass Inc.", "url": "https://example.com",
    "email": "hello@example.com", "address": ADDRESS_PLACEHOLDER,
    "booking": "https://calendly.com/REPLACE-ME/15min"}.items()}
UA = {"User-Agent": f"{BRAND['name'].replace(' ', '')}/1.0 (passive-checks)"}


class RateLimit:
    """Enforces a minimum gap between calls in the same bucket (thread-safe)."""
    def __init__(self):
        self.last, self.lock = {}, threading.Lock()

    def wait(self, bucket, per_sec):
        with self.lock:
            gap = 1.0 / per_sec - (time.monotonic() - self.last.get(bucket, 0.0))
            if gap > 0:
                time.sleep(gap)
            self.last[bucket] = time.monotonic()


LIMIT = RateLimit()


def http(method, url, bucket="http", per_sec=2.0, retries=2, **kw):
    """Rate-limited request with retries. Returns a Response, or None after the last failure."""
    kw.setdefault("timeout", 15)
    kw["headers"] = {**UA, **kw.get("headers", {})}
    for attempt in range(retries + 1):
        LIMIT.wait(bucket, per_sec)
        try:
            r = requests.request(method, url, **kw)
            if r.status_code == 429 or r.status_code >= 500:
                raise requests.HTTPError(f"HTTP {r.status_code}")
            return r
        except requests.RequestException as e:
            log.warning("%s %s failed (%s), attempt %d", method, url.split("?")[0], e, attempt + 1)
            time.sleep(2 ** attempt)
    return None


_resolver = dns.resolver.Resolver()
_resolver.lifetime = 8


def dns_query(name, rtype):
    """Rate-limited DNS lookup. Returns a list of strings, empty when nothing is found."""
    LIMIT.wait("dns", 10)
    try:
        ans = _resolver.resolve(name, rtype)
    except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer, dns.resolver.NoNameservers):
        return []
    except dns.exception.DNSException as e:
        log.warning("DNS %s %s failed: %s", rtype, name, e)
        return []
    if rtype == "TXT":
        return [b"".join(r.strings).decode(errors="replace") for r in ans]
    return [r.to_text() for r in ans]
