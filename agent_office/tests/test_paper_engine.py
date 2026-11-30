"""Tests for the paper-trading engine: risk caps, loss stops, signal logic, gate."""

from __future__ import annotations

import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "trading"))

import paper_engine as pe  # noqa: E402

T0 = datetime(2026, 12, 1, 0, 0, tzinfo=timezone.utc)  # a Tuesday


def make_bars(closes: list[float], spread: float = 1.0) -> list[pe.Bar]:
    return [pe.Bar(T0 + timedelta(hours=4 * i), c, c + spread, c - spread, c)
            for i, c in enumerate(closes)]


def test_size_caps_loss_at_one_percent_including_costs():
    rules = pe.RiskRules()
    qty = pe.position_size(1000.0, 1000.0, entry=100.0, stop=95.0, rules=rules)
    cost = rules.fee_rate + rules.slippage
    loss = qty * ((100 - 95) + 100 * cost + 95 * cost)
    assert loss <= 10.0 + 1e-6
    assert loss > 9.9


def test_size_never_exceeds_cash_no_leverage():
    rules = pe.RiskRules()
    # Very tight stop would ask for a huge position; cash must cap it.
    qty = pe.position_size(1000.0, 1000.0, entry=100.0, stop=99.99, rules=rules)
    assert qty * 100.0 * (1 + rules.fee_rate + rules.slippage) <= 1000.0 + 1e-6


def test_short_or_bad_stop_rejected():
    with pytest.raises(ValueError):
        pe.position_size(1000.0, 1000.0, entry=100.0, stop=101.0, rules=pe.RiskRules())


def test_daily_stop_blocks_new_entries(tmp_path):
    led = pe.PaperLedger(tmp_path / "l.csv", 1000.0)
    t = led.open("BTC_USD", 100.0, 90.0, 120.0, T0, "test")
    led.close(t["trade_id"], 60.0, T0 + timedelta(hours=1), "manual")  # big loss today
    ok, why = led.can_open(T0 + timedelta(hours=2), "ETH_USD")
    assert not ok and "daily stop" in why
    # Next UTC day the daily stop resets (weekly may still allow it).
    ok_next, _ = led.can_open(T0 + timedelta(days=1, hours=1), "ETH_USD")
    assert ok_next


def test_weekly_stop_blocks_until_next_week(tmp_path):
    led = pe.PaperLedger(tmp_path / "l.csv", 1000.0)
    for day in range(3):  # three losing days inside one ISO week
        when = T0 + timedelta(days=day, hours=1)
        t = led.open("BTC_USD", 100.0, 90.0, 120.0, when, "test")
        led.close(t["trade_id"], 77.0, when + timedelta(minutes=30), "stop")
    later_same_week = T0 + timedelta(days=4, hours=1)  # Saturday
    ok, why = led.can_open(later_same_week, "ETH_USD")
    assert not ok and "weekly stop" in why
    next_monday = pe.week_start(T0) + timedelta(days=7, hours=1)
    assert led.can_open(next_monday, "ETH_USD")[0]


def test_one_position_per_instrument(tmp_path):
    led = pe.PaperLedger(tmp_path / "l.csv", 1000.0)
    led.open("BTC_USD", 100.0, 95.0, 110.0, T0, "test")
    with pytest.raises(PermissionError):
        led.open("BTC_USD", 101.0, 96.0, 111.0, T0 + timedelta(hours=4), "test")


def test_pnl_includes_fees_and_slippage(tmp_path):
    led = pe.PaperLedger(tmp_path / "l.csv", 1000.0)
    t = led.open("BTC_USD", 100.0, 95.0, 110.0, T0, "test")
    row = led.close(t["trade_id"], 100.0, T0 + timedelta(hours=8), "time")
    assert float(row["pnl"]) < 0  # flat price still loses the costs
    assert float(row["fees"]) > 0


def test_completed_bars_drops_forming_bar():
    bars = make_bars([100.0] * 3)
    now = bars[-1].ts + timedelta(hours=1)  # last bar still forming
    assert len(pe.completed_bars(bars, now)) == 2


def test_scan_detects_breakout_in_uptrend():
    closes = [100 + 0.2 * i for i in range(45)] + [120.0]
    s = pe.scan("X", make_bars(closes, spread=0.5), pe.StrategyParams())
    assert s.signal
    p = pe.StrategyParams()
    assert s.stop(p) < s.close < s.target(p)


def test_scan_rejects_below_trend():
    closes = [200 - i for i in range(45)] + [150.0]
    s = pe.scan("X", make_bars(closes), pe.StrategyParams())
    assert not s.signal and "SMA" in s.reason


def test_scan_needs_enough_bars():
    with pytest.raises(ValueError):
        pe.scan("X", make_bars([100.0] * 10), pe.StrategyParams())


def test_gate_not_yet_with_few_trades(tmp_path):
    led = pe.PaperLedger(tmp_path / "l.csv", 1000.0)
    t = led.open("BTC_USD", 100.0, 95.0, 110.0, T0, "test")
    led.close(t["trade_id"], 110.0, T0 + timedelta(hours=8), "target")
    rep = pe.report(led, T0, T0 + timedelta(days=40))
    assert rep["verdict"] == "NOT YET"
    assert rep["rule_breaches"] == []


def test_gate_fails_on_losing_record(tmp_path):
    led = pe.PaperLedger(tmp_path / "l.csv", 100000.0)
    when = T0
    for i in range(30):
        when = T0 + timedelta(days=i)
        t = led.open("BTC_USD", 100.0, 95.0, 110.0, when, "test")
        exit_price = 110.0 if i % 4 == 0 else 95.0  # 25% winners at 2R: negative expectancy
        led.close(t["trade_id"], exit_price, when + timedelta(hours=4), "stop")
    rep = pe.report(led, T0, T0 + timedelta(days=31))
    assert rep["verdict"] == "FAIL"
    assert rep["mean_r"] < 0


def test_max_drawdown():
    assert pe.max_drawdown(100.0, [10.0, -22.0, 5.0]) == pytest.approx(0.2)


def test_snapshot_data_loads_and_scans():
    data = Path(__file__).resolve().parents[1] / "trading" / "data"
    for f in data.glob("*_4h.csv"):
        bars = pe.load_bars(f)
        assert len(bars) == 50
        assert bars == sorted(bars, key=lambda b: b.ts)
        done = pe.completed_bars(bars, datetime(2026, 11, 30, 8, 17, tzinfo=timezone.utc))
        assert len(done) == 49
        pe.scan(f.name, done, pe.StrategyParams())
