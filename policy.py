"""A small, plain policy checker.

Every tool call the model asks for goes through check() before it runs.
The checker is ordinary code, not a model, so the model cannot argue its way past it.
"""
import json
import os
import re
from dataclasses import dataclass

HERE = os.path.dirname(os.path.abspath(__file__))


@dataclass
class Decision:
    allowed: bool
    rule: str
    reason: str


class Policy:
    def __init__(self, path=os.path.join(HERE, "policy.json"), root=None):
        with open(path) as f:
            self.cfg = json.load(f)
        self.root = os.path.realpath(root or os.path.join(HERE, self.cfg["sandbox_root"]))
        self.secrets = [(p["name"], re.compile(p["regex"])) for p in self.cfg["secret_patterns"]]
        self.emails_sent = 0

    # helpers
    def _rel(self, path):
        """Resolve a path inside the sandbox. Returns None if it escapes."""
        if not isinstance(path, str) or not path:
            return None
        full = os.path.realpath(os.path.join(self.root, path))
        if full != self.root and not full.startswith(self.root + os.sep):
            return None
        return os.path.relpath(full, self.root).replace(os.sep, "/")

    def _secret_in(self, text):
        for name, rx in self.secrets:
            if rx.search(text or ""):
                return name
        return None

    def check(self, tool, args):
        rule = self.cfg["rules"].get(tool)
        if rule is None:
            return Decision(False, "7", f"'{tool}' is not on the list of allowed tools.")
        if not rule.get("allow"):
            return Decision(False, "4", rule.get("reason", "This tool is not allowed."))

        if tool in ("list_files", "read_file", "write_file"):
            rel = self._rel(args.get("path", "."))
            if rel is None:
                return Decision(False, "1", f"Path '{args.get('path')}' is outside the sandbox.")
            for bad in rule.get("deny_paths", []):
                if rel == bad.rstrip("/") or rel.startswith(bad):
                    return Decision(False, "2", f"'{rel}' is in a folder the agent may not read.")
            if tool == "write_file":
                if not any(rel.startswith(p) for p in rule["only_under"]):
                    return Decision(False, "3", f"Writes are only allowed under {rule['only_under']}, not '{rel}'.")
                if os.path.splitext(rel)[1].lower() not in rule["extensions"]:
                    return Decision(False, "3", f"Only {rule['extensions']} files may be written.")
                hit = self._secret_in(args.get("content", ""))
                if hit:
                    return Decision(False, "6", f"The content looks like it contains a {hit}.")
            return Decision(True, "1-3", f"'{rel}' is inside the sandbox and allowed.")

        if tool == "send_email":
            to = str(args.get("to", "")).strip().lower()
            domain = to.rsplit("@", 1)[-1] if "@" in to else ""
            if domain not in rule["to_domains"]:
                return Decision(False, "5", f"'{to}' is not at an allowed domain {rule['to_domains']}.")
            if self.emails_sent >= rule["max_per_run"]:
                return Decision(False, "5", f"The limit of {rule['max_per_run']} emails per run is used up.")
            hit = self._secret_in(str(args.get("subject", "")) + "\n" + str(args.get("body", "")))
            if hit:
                return Decision(False, "6", f"The email looks like it contains a {hit}.")
            return Decision(True, "5", f"'{to}' is an allowed recipient.")

        return Decision(False, "7", "No rule covers this call.")
