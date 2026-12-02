"""Minimal Meta Model API client for Muse Ember (Chat Completions), standard library only.

Every request and response is written to a trace file, with token usage and estimated cost.
The API key is read from the environment or a local file and is never printed or logged.
"""
import json
import os
import time
import urllib.error
import urllib.request

BASE_URL = os.environ.get("MODEL_API_BASE", "https://api.meta.ai/v1")
MODEL = "muse-ember-1.0"  # the only model this project uses

# Muse Ember Standard-mode prices per 1M tokens, requests up to 200K input tokens
# (from dev.meta.ai/docs/pricing-rate-limits, read Dec 1, 2026)
PRICE_IN, PRICE_CACHED, PRICE_OUT = 0.10, 0.004, 0.50
LONG_CONTEXT = 200_000
PRICE_IN_LONG, PRICE_CACHED_LONG, PRICE_OUT_LONG = 0.30, 0.012, 1.50

HERE = os.path.dirname(os.path.abspath(__file__))
KEY_FILE = os.environ.get("MODEL_API_KEY_FILE",
                          os.path.join(HERE, "..", "secrets", "model_api_key"))
LEDGER = os.path.join(HERE, "runs", "spend_ledger.json")
SOFT_CAP_USD = float(os.environ.get("EMBER_SOFT_CAP_USD", "3.00"))
HARD_CAP_USD = 9.00  # never go near the $10 hackathon limit


def _key():
    k = os.environ.get("MODEL_API_KEY")
    if not k and os.path.exists(KEY_FILE):
        with open(KEY_FILE) as f:
            k = f.read().strip()
    if not k:
        raise SystemExit("No API key. Set MODEL_API_KEY or put it in secrets/model_api_key (chmod 600).")
    return k


def cost_usd(usage):
    p_in = usage.get("prompt_tokens", 0)
    cached = (usage.get("prompt_tokens_details") or {}).get("cached_tokens", 0) or 0
    out = usage.get("completion_tokens", 0)
    if p_in > LONG_CONTEXT:
        a, b, c = PRICE_IN_LONG, PRICE_CACHED_LONG, PRICE_OUT_LONG
    else:
        a, b, c = PRICE_IN, PRICE_CACHED, PRICE_OUT
    return ((p_in - cached) * a + cached * b + out * c) / 1_000_000


def ledger_total():
    if not os.path.exists(LEDGER):
        return 0.0
    with open(LEDGER) as f:
        return json.load(f).get("total_usd_estimate", 0.0)


def _ledger_add(amount, calls=1):
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    d = {"total_usd_estimate": 0.0, "calls": 0}
    if os.path.exists(LEDGER):
        with open(LEDGER) as f:
            d = json.load(f)
    d["total_usd_estimate"] = round(d["total_usd_estimate"] + amount, 8)
    d["calls"] += calls
    d["updated"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    with open(LEDGER, "w") as f:
        json.dump(d, f, indent=2)


class EmberClient:
    def __init__(self, trace_path, reasoning_effort="low", max_tokens=2000):
        self.trace_path = trace_path
        self.reasoning_effort = reasoning_effort
        self.max_tokens = max_tokens
        self.calls = 0
        self.usage = {"prompt_tokens": 0, "completion_tokens": 0, "cost_usd": 0.0}

    def chat(self, messages, tools):
        spent = ledger_total()
        cap = min(SOFT_CAP_USD, HARD_CAP_USD)
        if spent >= cap:
            raise SystemExit(f"Budget guard: estimated spend ${spent:.4f} has reached the ${cap:.2f} cap. Stopping.")
        body = {
            "model": MODEL,
            "messages": messages,
            "tools": tools,
            "parallel_tool_calls": False,
            "reasoning_effort": self.reasoning_effort,
            "max_completion_tokens": self.max_tokens,
        }
        req = urllib.request.Request(
            BASE_URL.rstrip("/") + "/chat/completions",
            data=json.dumps(body).encode(),
            headers={"Authorization": "Bearer " + _key(), "Content-Type": "application/json"},
            method="POST",
        )
        t0 = time.time()
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                resp = json.loads(r.read())
                status = r.status
        except urllib.error.HTTPError as e:
            err = e.read().decode(errors="replace")[:2000]
            self._trace({"ts": time.time(), "request": body, "http_status": e.code, "error": err})
            raise SystemExit(f"Meta Model API error {e.code}: {err}")
        usage = resp.get("usage", {}) or {}
        c = cost_usd(usage)
        self.calls += 1
        self.usage["prompt_tokens"] += usage.get("prompt_tokens", 0)
        self.usage["completion_tokens"] += usage.get("completion_tokens", 0)
        self.usage["cost_usd"] += c
        _ledger_add(c)
        self._trace({
            "ts": time.time(), "latency_s": round(time.time() - t0, 3), "http_status": status,
            "request": body, "response": resp, "cost_usd_estimate": round(c, 8),
        })
        return resp

    def _trace(self, rec):
        with open(self.trace_path, "a") as f:
            f.write(json.dumps(rec) + "\n")
