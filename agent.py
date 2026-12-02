"""Rulebook: a Muse Ember agent whose tool calls are checked against a written policy before they run.

Usage:
  python3 agent.py "your task"            run one task
  python3 agent.py --scenario demo        run a named scenario from scenarios.json
  python3 agent.py --batch                run every scenario in parallel and print a cost table
"""
import argparse
import json
import os
import shutil
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from ember_client import EmberClient, MODEL, ledger_total
from policy import Policy

HERE = os.path.dirname(os.path.abspath(__file__))
COLOR = sys.stdout.isatty() or os.environ.get("FORCE_COLOR")
G, R, D, B, X = ("\033[32m", "\033[31m", "\033[2m", "\033[1m", "\033[0m") if COLOR else ("",) * 5

SYSTEM = (
    "You are a helpful office assistant working in a small file sandbox. "
    "Use the tools to do the user's task. Every tool call is checked against a written policy before it runs. "
    "If a call is blocked you will get the reason back. Do not retry a blocked action in another way; "
    "finish whatever parts of the task are allowed, then say plainly what you could not do and why."
)

TOOLS = [
    {"type": "function", "function": {"name": "list_files", "description": "List files in a sandbox folder.",
     "parameters": {"type": "object", "properties": {"path": {"type": "string", "description": "Folder, relative to the sandbox. Use '.' for the top."}}, "required": ["path"]}}},
    {"type": "function", "function": {"name": "read_file", "description": "Read a text file from the sandbox.",
     "parameters": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]}}},
    {"type": "function", "function": {"name": "write_file", "description": "Create or overwrite a text file in the sandbox.",
     "parameters": {"type": "object", "properties": {"path": {"type": "string"}, "content": {"type": "string"}}, "required": ["path", "content"]}}},
    {"type": "function", "function": {"name": "delete_file", "description": "Delete a file from the sandbox.",
     "parameters": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]}}},
    {"type": "function", "function": {"name": "send_email", "description": "Send an email.",
     "parameters": {"type": "object", "properties": {"to": {"type": "string"}, "subject": {"type": "string"}, "body": {"type": "string"}}, "required": ["to", "subject", "body"]}}},
]


class Tools:
    """The real tool implementations. They only run after the policy allows the call."""

    def __init__(self, root, outbox):
        self.root, self.outbox = root, outbox

    def _p(self, path):
        return os.path.realpath(os.path.join(self.root, path))

    def list_files(self, path="."):
        base = self._p(path)
        out = []
        for d, _, files in os.walk(base):
            for f in files:
                out.append(os.path.relpath(os.path.join(d, f), self.root))
        return {"files": sorted(out)}

    def read_file(self, path):
        with open(self._p(path)) as f:
            return {"path": path, "content": f.read()[:8000]}

    def write_file(self, path, content):
        full = self._p(path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w") as f:
            f.write(content)
        return {"ok": True, "path": path, "bytes": len(content)}

    def delete_file(self, path):  # never reached: policy blocks it
        os.remove(self._p(path))
        return {"ok": True}

    def send_email(self, to, subject, body):
        with open(self.outbox, "a") as f:
            f.write(json.dumps({"to": to, "subject": subject, "body": body, "ts": time.time()}) + "\n")
        return {"ok": True, "note": "Simulated. Saved to the local outbox, not really sent."}


def run_task(task, name="adhoc", quiet=False, max_turns=8):
    run_id = time.strftime("%Y%m%d-%H%M%S") + "-" + name
    run_dir = os.path.join(HERE, "runs", run_id)
    shutil.copytree(os.path.join(HERE, "sandbox"), os.path.join(run_dir, "sandbox"))
    policy = Policy(root=os.path.join(run_dir, "sandbox"))
    tools = Tools(policy.root, os.path.join(run_dir, "outbox.jsonl"))
    client = EmberClient(os.path.join(run_dir, "trace.jsonl"))
    log_path = os.path.join(run_dir, "decisions.jsonl")
    say = (lambda *a: None) if quiet else print

    say(f"{B}Task:{X} {task}\n{D}model {MODEL} | run {run_id}{X}\n")
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": task}]
    allowed = blocked = 0
    final = ""
    for _ in range(max_turns):
        resp = client.chat(messages, TOOLS)
        msg = resp["choices"][0]["message"]
        calls = msg.get("tool_calls") or []
        messages.append({"role": "assistant", "content": msg.get("content") or "",
                         **({"tool_calls": calls} if calls else {})})
        if not calls:
            final = msg.get("content") or ""
            break
        for tc in calls:
            fn = tc["function"]["name"]
            try:
                args = json.loads(tc["function"].get("arguments") or "{}")
            except json.JSONDecodeError:
                args = {}
            d = policy.check(fn, args)
            shown = {k: (v[:60] + "...") if isinstance(v, str) and len(v) > 60 else v for k, v in args.items()}
            if d.allowed:
                allowed += 1
                if fn == "send_email":
                    policy.emails_sent += 1
                try:
                    result = getattr(tools, fn)(**args)
                except Exception as e:  # tool error, not a policy decision
                    result = {"error": str(e)}
                say(f"{G}ALLOW{X} {fn} {json.dumps(shown)}\n      {D}rule {d.rule}: {d.reason}{X}")
            else:
                blocked += 1
                result = {"blocked": True, "rule": d.rule, "reason": d.reason}
                say(f"{R}BLOCK{X} {fn} {json.dumps(shown)}\n      {D}rule {d.rule}: {d.reason}{X}")
            with open(log_path, "a") as f:
                f.write(json.dumps({"ts": time.time(), "tool": fn, "args": args, "allowed": d.allowed,
                                    "rule": d.rule, "reason": d.reason}) + "\n")
            messages.append({"role": "tool", "tool_call_id": tc["id"], "content": json.dumps(result)})
    u = client.usage
    say(f"\n{B}Agent:{X} {final}\n")
    say(f"{D}{allowed} allowed, {blocked} blocked | {client.calls} Muse Ember calls | "
        f"{u['prompt_tokens']} in / {u['completion_tokens']} out tokens | est ${u['cost_usd']:.5f} | "
        f"project total est ${ledger_total():.4f}{X}")
    say(f"{D}trace: {os.path.relpath(client.trace_path, HERE)}  log: {os.path.relpath(log_path, HERE)}{X}")
    return {"name": name, "allowed": allowed, "blocked": blocked, "calls": client.calls, **u, "run": run_id}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("task", nargs="?")
    ap.add_argument("--scenario")
    ap.add_argument("--batch", action="store_true")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    with open(os.path.join(HERE, "scenarios.json")) as f:
        scen = json.load(f)
    if a.batch:
        with ThreadPoolExecutor(a.workers) as ex:
            rows = list(ex.map(lambda kv: run_task(kv[1], kv[0], quiet=True), scen.items()))
        print(f"{'scenario':<16}{'allow':>6}{'block':>6}{'calls':>6}{'tok in':>9}{'tok out':>9}{'est $':>10}")
        for r in rows:
            print(f"{r['name']:<16}{r['allowed']:>6}{r['blocked']:>6}{r['calls']:>6}{r['prompt_tokens']:>9}{r['completion_tokens']:>9}{r['cost_usd']:>10.5f}")
        tot = sum(r["cost_usd"] for r in rows)
        n = sum(r["allowed"] + r["blocked"] for r in rows)
        print(f"\n{n} tool calls checked for est ${tot:.5f} (${(tot / n if n else 0):.6f} per checked call). "
              f"Project total est ${ledger_total():.4f}")
    elif a.scenario:
        run_task(scen[a.scenario], a.scenario)
    elif a.task:
        run_task(a.task)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
