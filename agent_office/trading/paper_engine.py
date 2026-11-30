"""Paper-trading engine for the Agent Office research track.

Long-only spot, no leverage, paper money only. It enforces SIR's hard rules:

* at most 1% of equity at risk per trade, fees and slippage included
* no new entries after a 3% realized loss in one UTC day
* no new entries after a 6% realized loss in one ISO week (UTC)
* no position larger than available cash (leverage = 1.0)

Standard library only. Nothing here can place a real order.
"""

from __future__ import annotations

import argparse
import csv
import random
import statistics
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEDGER_FIELDS = [
    "trade_id", "instrument", "opened_at", "entry", "stop", "target", "qty",
    "risk_amount", "equity_at_open", "thesis", "closed_at", "exit", "exit_reason",
    "fees", "pnl", "r_multiple",
]
SCAN_FIELDS = [
    "scanned_at", "instrument", "bar_closed_at", "close", "breakout_level",
    "trend_sma", "atr", "signal", "reason",
]


@dataclass(frozen=True)
class RiskRules:
    risk_per_trade: float = 0.01
    daily_loss_stop: float = 0.03
    weekly_loss_stop: float = 0.06
    # 0.50% per side is the highest entry-tier taker fee found on Crypto.com's
    # published schedule. Conservative on purpose; replace once verified.
    fee_rate: float = 0.005
    slippage: float = 0.0005
    max_leverage: float = 1.0


@dataclass(frozen=True)
class StrategyParams:
    breakout: int = 20      # bars of prior highs the close must clear
    trend: int = 40         # SMA length for the trend filter
    atr: int = 14           # ATR length (simple mean of true range)
    stop_atr: float = 2.0
    target_atr: float = 4.0
    max_bars: int = 30      # time stop: 30 x 4h = 5 days
    bar_hours: int = 4


@dataclass(frozen=True)
class Bar:
    ts: datetime
    open: float
    high: float
    low: float
    close: float


def parse_ts(text: str) -> datetime:
    return datetime.fromisoformat(text.replace("Z", "+00:00")).astimezone(timezone.utc)


def fmt_ts(ts: datetime) -> str:
    return ts.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_bars(path: Path) -> list[Bar]:
    with open(path, newline="") as fh:
        rows = list(csv.DictReader(fh))
    bars = [
        Bar(parse_ts(r["timestamp_utc"]), float(r["open"]), float(r["high"]),
            float(r["low"]), float(r["close"]))
        for r in rows
    ]
    return sorted(bars, key=lambda b: b.ts)


def completed_bars(bars: list[Bar], now: datetime, bar_hours: int = 4) -> list[Bar]:
    """Drop any bar that has not closed yet. A signal must never use a forming bar."""
    width = timedelta(hours=bar_hours)
    return [b for b in bars if b.ts + width <= now]


def sma(values: list[float]) -> float:
    return sum(values) / len(values)


def atr(bars: list[Bar], length: int) -> float:
    trs = []
    for prev, cur in zip(bars[-length - 1:-1], bars[-length:]):
        trs.append(max(cur.high - cur.low, abs(cur.high - prev.close), abs(cur.low - prev.close)))
    return sum(trs) / len(trs)


@dataclass(frozen=True)
class Scan:
    instrument: str
    bar_closed_at: datetime
    close: float
    breakout_level: float
    trend_sma: float
    atr: float
    signal: bool
    reason: str

    def stop(self, p: StrategyParams) -> float:
        return self.close - p.stop_atr * self.atr

    def target(self, p: StrategyParams) -> float:
        return self.close + p.target_atr * self.atr


def scan(instrument: str, bars: list[Bar], p: StrategyParams) -> Scan:
    """Breakout with trend filter, evaluated on the last completed bar only."""
    need = max(p.breakout, p.trend, p.atr + 1) + 1
    if len(bars) < need:
        raise ValueError(f"{instrument}: need {need} completed bars, have {len(bars)}")
    last = bars[-1]
    prior = bars[-p.breakout - 1:-1]
    level = max(b.high for b in prior)
    trend = sma([b.close for b in bars[-p.trend:]])
    vol = atr(bars, p.atr)
    above_trend = last.close > trend
    broke_out = last.close > level
    if broke_out and above_trend:
        reason = "close above prior 20-bar high and above 40-bar SMA"
    elif not above_trend:
        reason = "no trade: close below 40-bar SMA (downtrend filter)"
    else:
        reason = "no trade: close below prior 20-bar high"
    return Scan(instrument, last.ts + timedelta(hours=p.bar_hours), last.close,
                level, trend, vol, broke_out and above_trend, reason)


def position_size(equity: float, cash: float, entry: float, stop: float, rules: RiskRules) -> float:
    """Units to buy so the loss at the stop, fees and slippage included, is <= 1% of equity."""
    if stop >= entry:
        raise ValueError("long-only: stop must be below entry")
    cost = rules.fee_rate + rules.slippage
    per_unit_loss = (entry - stop) + entry * cost + stop * cost
    qty_risk = equity * rules.risk_per_trade / per_unit_loss
    qty_cash = cash * rules.max_leverage / (entry * (1 + cost))
    qty = min(qty_risk, qty_cash)
    return float(int(qty * 1e6) / 1e6)  # round down to 6 dp


def week_start(ts: datetime) -> datetime:
    day = ts.astimezone(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    return day - timedelta(days=day.weekday())


class PaperLedger:
    def __init__(self, path: Path, starting_equity: float, rules: RiskRules | None = None):
        self.path = Path(path)
        self.starting_equity = starting_equity
        self.rules = rules or RiskRules()
        self.rows: list[dict] = []
        if self.path.exists():
            with open(self.path, newline="") as fh:
                self.rows = list(csv.DictReader(fh))

    def save(self) -> None:
        with open(self.path, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=LEDGER_FIELDS)
            w.writeheader()
            w.writerows(self.rows)

    def closed(self) -> list[dict]:
        return [r for r in self.rows if r.get("closed_at")]

    def open_positions(self) -> list[dict]:
        return [r for r in self.rows if not r.get("closed_at")]

    def equity(self) -> float:
        return self.starting_equity + sum(float(r["pnl"]) for r in self.closed())

    def cash(self) -> float:
        committed = sum(float(r["entry"]) * float(r["qty"]) for r in self.open_positions())
        return self.equity() - committed

    def realized_since(self, since: datetime) -> float:
        return sum(float(r["pnl"]) for r in self.closed() if parse_ts(r["closed_at"]) >= since)

    def can_open(self, now: datetime, instrument: str) -> tuple[bool, str]:
        day0 = now.astimezone(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
        today = self.realized_since(day0)
        week = self.realized_since(week_start(now))
        eq_day_start = self.equity() - today
        eq_week_start = self.equity() - week
        if today <= -self.rules.daily_loss_stop * eq_day_start:
            return False, f"daily stop hit: {today:.2f} realized today"
        if week <= -self.rules.weekly_loss_stop * eq_week_start:
            return False, f"weekly stop hit: {week:.2f} realized this week"
        if any(r["instrument"] == instrument for r in self.open_positions()):
            return False, f"already holding {instrument}"
        return True, "ok"

    def open(self, instrument: str, entry: float, stop: float, target: float,
             now: datetime, thesis: str) -> dict:
        ok, why = self.can_open(now, instrument)
        if not ok:
            raise PermissionError(why)
        qty = position_size(self.equity(), self.cash(), entry, stop, self.rules)
        if qty <= 0:
            raise PermissionError("size rounds to zero")
        cost = self.rules.fee_rate + self.rules.slippage
        risk = qty * ((entry - stop) + entry * cost + stop * cost)
        row = {
            "trade_id": f"P{len(self.rows) + 1:04d}", "instrument": instrument,
            "opened_at": fmt_ts(now), "entry": f"{entry:.8g}", "stop": f"{stop:.8g}",
            "target": f"{target:.8g}", "qty": f"{qty:.6f}", "risk_amount": f"{risk:.4f}",
            "equity_at_open": f"{self.equity():.4f}", "thesis": thesis,
            "closed_at": "", "exit": "", "exit_reason": "", "fees": "", "pnl": "", "r_multiple": "",
        }
        self.rows.append(row)
        self.save()
        return row

    def close(self, trade_id: str, exit_price: float, now: datetime, reason: str) -> dict:
        row = next(r for r in self.rows if r["trade_id"] == trade_id)
        if row["closed_at"]:
            raise ValueError(f"{trade_id} already closed")
        qty, entry = float(row["qty"]), float(row["entry"])
        fill_in = entry * (1 + self.rules.slippage)
        fill_out = exit_price * (1 - self.rules.slippage)
        fees = (fill_in + fill_out) * qty * self.rules.fee_rate
        pnl = (fill_out - fill_in) * qty - fees
        row.update({
            "closed_at": fmt_ts(now), "exit": f"{exit_price:.8g}", "exit_reason": reason,
            "fees": f"{fees:.4f}", "pnl": f"{pnl:.4f}",
            "r_multiple": f"{pnl / float(row['risk_amount']):.4f}",
        })
        self.save()
        return row


def max_drawdown(starting_equity: float, pnls: list[float]) -> float:
    peak = equity = starting_equity
    worst = 0.0
    for p in pnls:
        equity += p
        peak = max(peak, equity)
        worst = max(worst, (peak - equity) / peak)
    return worst


def bootstrap_lower(values: list[float], n: int = 5000, seed: int = 7) -> float:
    """Lower bound of a 95% bootstrap interval for the mean (2.5th percentile)."""
    rng = random.Random(seed)
    means = sorted(statistics.fmean(rng.choices(values, k=len(values))) for _ in range(n))
    return means[int(0.025 * n)]


def report(ledger: PaperLedger, started_at: datetime, now: datetime) -> dict:
    closed = sorted(ledger.closed(), key=lambda r: r["closed_at"])
    rs = [float(r["r_multiple"]) for r in closed]
    pnls = [float(r["pnl"]) for r in closed]
    wins = [p for p in pnls if p > 0]
    losses = [-p for p in pnls if p < 0]
    breaches = [r["trade_id"] for r in ledger.rows
                if float(r["risk_amount"]) > ledger.rules.risk_per_trade * float(r["equity_at_open"]) * 1.0001]
    days = (now - started_at).total_seconds() / 86400
    out = {
        "days_in_paper": round(days, 1),
        "closed_trades": len(closed),
        "open_trades": len(ledger.open_positions()),
        "equity": round(ledger.equity(), 2),
        "net_pnl": round(sum(pnls), 2),
        "fees_paid": round(sum(float(r["fees"]) for r in closed), 2),
        "win_rate": round(len(wins) / len(closed), 3) if closed else None,
        "mean_r": round(statistics.fmean(rs), 3) if rs else None,
        "mean_r_95_lower": round(bootstrap_lower(rs), 3) if len(rs) >= 2 else None,
        "profit_factor": round(sum(wins) / sum(losses), 3) if losses else None,
        "max_drawdown": round(max_drawdown(ledger.starting_equity, pnls), 4),
        "rule_breaches": breaches,
    }
    checks = {
        "at least 30 days": days >= 30,
        "at least 30 closed trades": len(closed) >= 30,
        "mean R 95% lower bound > 0": (out["mean_r_95_lower"] or 0) > 0,
        "profit factor >= 1.2 after fees": (out["profit_factor"] or 0) >= 1.2,
        "max drawdown <= 10%": out["max_drawdown"] <= 0.10,
        "zero rule breaches": not breaches,
    }
    if not (checks["at least 30 days"] and checks["at least 30 closed trades"]):
        verdict = "NOT YET"
    elif all(checks.values()):
        verdict = "PASS (still needs SIR's written approval before any real money)"
    else:
        verdict = "FAIL"
    out["gate_checks"] = checks
    out["verdict"] = verdict
    return out


def append_scan(path: Path, s: Scan, now: datetime) -> None:
    new = not path.exists()
    with open(path, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=SCAN_FIELDS)
        if new:
            w.writeheader()
        w.writerow({
            "scanned_at": fmt_ts(now), "instrument": s.instrument,
            "bar_closed_at": fmt_ts(s.bar_closed_at), "close": f"{s.close:.8g}",
            "breakout_level": f"{s.breakout_level:.8g}", "trend_sma": f"{s.trend_sma:.8g}",
            "atr": f"{s.atr:.8g}", "signal": "YES" if s.signal else "NO", "reason": s.reason,
        })


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Agent Office paper-trading engine (paper only)")
    ap.add_argument("--ledger", type=Path, default=HERE / "paper_ledger.csv")
    ap.add_argument("--equity", type=float, default=1000.0,
                    help="paper starting equity in the instruments' quote currency (USD)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan")
    s.add_argument("--data", type=Path, default=HERE / "data")
    s.add_argument("--now", required=True, help="UTC time of the scan, ISO 8601")
    s.add_argument("--log", type=Path, default=HERE / "scan_log.csv")
    o = sub.add_parser("open")
    o.add_argument("--instrument", required=True)
    o.add_argument("--entry", type=float, required=True)
    o.add_argument("--stop", type=float, required=True)
    o.add_argument("--target", type=float, required=True)
    o.add_argument("--thesis", required=True)
    o.add_argument("--now", required=True)
    c = sub.add_parser("close")
    c.add_argument("--trade-id", required=True)
    c.add_argument("--exit", type=float, required=True)
    c.add_argument("--reason", required=True, choices=["stop", "target", "time", "manual"])
    c.add_argument("--now", required=True)
    r = sub.add_parser("report")
    r.add_argument("--started-at", required=True)
    r.add_argument("--now", required=True)
    a = ap.parse_args(argv)

    ledger = PaperLedger(a.ledger, a.equity)
    p = StrategyParams()
    if a.cmd == "scan":
        now = parse_ts(a.now)
        for f in sorted(a.data.glob("*_4h.csv")):
            inst = f.name.replace("_4h.csv", "")
            res = scan(inst, completed_bars(load_bars(f), now, p.bar_hours), p)
            append_scan(a.log, res, now)
            line = (f"{inst}: close {res.close:.2f} | 20-bar high {res.breakout_level:.2f} | "
                    f"40-bar SMA {res.trend_sma:.2f} | ATR {res.atr:.2f} | "
                    f"signal {'YES' if res.signal else 'NO'} ({res.reason})")
            if res.signal:
                qty = position_size(ledger.equity(), ledger.cash(), res.close, res.stop(p), ledger.rules)
                line += (f"\n  proposal: entry {res.close:.2f}, stop {res.stop(p):.2f}, "
                         f"target {res.target(p):.2f}, qty {qty}, max loss "
                         f"{ledger.rules.risk_per_trade * ledger.equity():.2f} USD (paper)")
            print(line)
    elif a.cmd == "open":
        row = ledger.open(a.instrument, a.entry, a.stop, a.target, parse_ts(a.now), a.thesis)
        print(row)
    elif a.cmd == "close":
        print(ledger.close(a.trade_id, a.exit, parse_ts(a.now), a.reason))
    elif a.cmd == "report":
        for k, v in report(ledger, parse_ts(a.started_at), parse_ts(a.now)).items():
            print(f"{k}: {v}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
