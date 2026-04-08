#!/usr/bin/env python3
import argparse
import asyncio
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

try:
    import websockets
except Exception as exc:
    print(json.dumps({"error": f"websockets import failed: {exc}"}), file=sys.stderr)
    raise


def now_utc():
    return datetime.now(timezone.utc).isoformat()


def is_market_hours_et() -> bool:
    from zoneinfo import ZoneInfo
    now = datetime.now(ZoneInfo("America/New_York"))
    if now.weekday() >= 5:
        return False
    mins = now.hour * 60 + now.minute
    return 6 * 60 <= mins <= 18 * 60 + 30


class WakeLogger:
    def __init__(self, base: Path):
        self.base = base
        self.monitor = base / "trading" / "monitor"
        self.traces = base / "trading" / "traces"
        self.monitor.mkdir(parents=True, exist_ok=True)
        self.traces.mkdir(parents=True, exist_ok=True)

    def _day_dir(self) -> Path:
        from zoneinfo import ZoneInfo
        day = datetime.now(ZoneInfo("America/New_York")).strftime("%Y-%m-%d")
        d = self.traces / day
        d.mkdir(parents=True, exist_ok=True)
        return d

    def log(self, kind: str, payload: dict):
        rec = {"ts": now_utc(), "kind": kind, "payload": payload}
        with (self.monitor / "alpaca_stream.log").open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=True) + "\n")
        if kind.startswith("wake"):
            fn = self._day_dir() / f"{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}_{kind}.json"
            fn.write_text(json.dumps(rec, indent=2), encoding="utf-8")

    def wake(self, reason: str, symbol: str, detail: dict):
        wake = {
            "reason": reason,
            "symbol": symbol,
            "detail": detail,
            "ts": now_utc(),
            "instruction": "Run wakeup-review then evaluate stop/protection with stop-defense skill.",
        }
        with (self.monitor / "wake_queue.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps(wake) + "\n")
        self.log("wake_signal", wake)


def _trade_stream_url() -> str:
    base = os.getenv("APCA_API_BASE_URL", "https://paper-api.alpaca.markets").strip().rstrip("/")
    if base.startswith("https://"):
        host = base[len("https://"):]
    elif base.startswith("http://"):
        host = base[len("http://"):]
    else:
        host = base
    return f"wss://{host}/stream"


async def stream_trade_updates(key: str, secret: str, wl: WakeLogger):
    url = _trade_stream_url()
    backoff = 2
    while True:
        try:
            async with websockets.connect(url, ping_interval=20, ping_timeout=20, max_size=2**20) as ws:
                await ws.send(json.dumps({"action": "auth", "key": key, "secret": secret}))
                auth_raw = await ws.recv()
                if isinstance(auth_raw, (bytes, bytearray)):
                    auth_raw = auth_raw.decode("utf-8", errors="replace")
                wl.log("trade_auth", {"raw": auth_raw})
                await ws.send(json.dumps({"action": "listen", "data": {"streams": ["trade_updates"]}}))
                wl.log("trade_listen", {"streams": ["trade_updates"]})
                backoff = 2
                while True:
                    raw = await ws.recv()
                    if isinstance(raw, (bytes, bytearray)):
                        raw = raw.decode("utf-8", errors="replace")
                    msg = json.loads(raw)
                    wl.log("trade_event", msg)
                    stream = msg.get("stream")
                    data = msg.get("data", {})
                    if stream == "trade_updates":
                        ev = data.get("event")
                        order = data.get("order", {})
                        sym = order.get("symbol") or data.get("symbol") or "UNKNOWN"
                        if ev in {"fill", "partial_fill", "new", "replaced", "canceled"}:
                            wl.wake(f"trade_update_{ev}", sym, {"event": ev, "order_id": order.get("id"), "status": order.get("status")})
        except Exception as exc:
            wl.log("trade_stream_error", {"error": str(exc), "retry_sec": backoff})
            await asyncio.sleep(backoff)
            backoff = min(backoff * 2, 60)


async def poll_prices_and_wake(key: str, secret: str, symbols: list[str], wl: WakeLogger, threshold_pct: float):
    import urllib.request
    import urllib.parse
    base = "https://data.alpaca.markets/v2/stocks/snapshots"
    headers = {
        "APCA-API-KEY-ID": key,
        "APCA-API-SECRET-KEY": secret,
        "Accept": "application/json",
    }
    last_price: dict[str, float] = {}
    while True:
        try:
            if not is_market_hours_et():
                await asyncio.sleep(60)
                continue
            q = urllib.parse.urlencode({"symbols": ",".join(symbols)})
            req = urllib.request.Request(f"{base}?{q}", headers=headers)
            with urllib.request.urlopen(req, timeout=20) as resp:
                obj = json.loads(resp.read().decode("utf-8"))
            if isinstance(obj, dict):
                snaps = obj.get("snapshots") if "snapshots" in obj else obj
            else:
                snaps = {}
            if isinstance(obj, dict) and not snaps:
                msg = obj.get("message") or obj.get("code") or "no_snapshots"
                wl.log("price_poll_unexpected", {"message": msg})
            for sym, snap in snaps.items():
                trade = (snap or {}).get("latestTrade") or {}
                px = trade.get("p")
                if px is None:
                    continue
                px = float(px)
                prev = last_price.get(sym)
                last_price[sym] = px
                if prev and prev > 0:
                    move = ((px - prev) / prev) * 100.0
                    if abs(move) >= threshold_pct:
                        wl.wake("price_shock", sym, {"prev": prev, "price": px, "move_pct": round(move, 4), "threshold_pct": threshold_pct})
            wl.log("price_poll", {"symbols": symbols, "count": len(snaps)})
        except Exception as exc:
            wl.log("price_poll_error", {"error": str(exc)})
        await asyncio.sleep(20)


async def main_async(args):
    key = os.getenv("APCA_API_KEY_ID", "").strip()
    secret = os.getenv("APCA_API_SECRET_KEY", "").strip()
    if not key or not secret:
        raise RuntimeError("Missing APCA_API_KEY_ID/APCA_API_SECRET_KEY")
    wl = WakeLogger(Path(args.workspace))
    wl.log("startup", {"symbols": args.symbols, "threshold_pct": args.threshold_pct})
    syms = [s.strip().upper() for s in args.symbols.split(",") if s.strip()] or ["SPY", "QQQ", "IWM", "NVDA", "AAPL", "TSLA"]
    await asyncio.gather(
        stream_trade_updates(key, secret, wl),
        poll_prices_and_wake(key, secret, syms, wl, args.threshold_pct),
    )


def parse_args():
    p = argparse.ArgumentParser(description="Alpaca wake daemon: stream trade updates + poll prices to trigger wake signals.")
    p.add_argument("--workspace", default=os.getenv("OPENCLAW_WORKSPACE", str(Path.home() / ".openclaw" / "workspace")))
    p.add_argument("--symbols", default="SPY,QQQ,IWM,NVDA,AAPL,TSLA")
    p.add_argument("--threshold-pct", type=float, default=0.7)
    return p.parse_args()


if __name__ == "__main__":
    asyncio.run(main_async(parse_args()))
