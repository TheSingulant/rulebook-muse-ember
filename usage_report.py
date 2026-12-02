"""Build USAGE_PROOF.md from every trace in runs/: each Muse Ember call, its response id, tokens and estimated cost."""
import glob, json, os, time
from ember_client import cost_usd

HERE = os.path.dirname(os.path.abspath(__file__))
rows, tot_in, tot_out, tot_cost = [], 0, 0, 0.0
for tf in sorted(glob.glob(os.path.join(HERE, "runs", "*", "trace.jsonl"))):
    run = os.path.basename(os.path.dirname(tf))
    for line in open(tf):
        r = json.loads(line)
        resp = r.get("response")
        if not resp:
            rows.append((run, "error", r.get("request", {}).get("model"), 0, 0, 0.0, r.get("http_status")))
            continue
        u = resp.get("usage", {})
        c = cost_usd(u)
        tot_in += u.get("prompt_tokens", 0); tot_out += u.get("completion_tokens", 0); tot_cost += c
        rows.append((run, resp.get("id"), resp.get("model"), u.get("prompt_tokens", 0),
                     u.get("completion_tokens", 0), c, r.get("http_status")))

out = ["# Muse Ember usage proof", "",
       f"Generated {time.strftime('%Y-%m-%d %H:%M %Z')} from the raw traces in `runs/*/trace.jsonl`.",
       "Each trace line holds the full request body (no API key) and the full API response, including usage.",
       "Costs are estimates at Muse Ember Standard-mode list prices ($0.10 per 1M input, $0.004 cached, $0.50 output).",
       "The Meta Model API dashboard usage page is the authoritative record; a screenshot of it is in this folder if added.", "",
       "One connectivity test call (runs/_manual/test_call.json, 15 in / 50 out tokens, about $0.00003) is listed separately and is included in the project total below.", "",
       f"**Table: {len(rows)} traced calls, {tot_in} input tokens, {tot_out} output tokens, estimated ${tot_cost:.4f}.**",
       f"**Project total, including the connectivity test: {len(rows)+1} calls, {tot_in+15} input tokens, {tot_out+50} output tokens, estimated ${tot_cost + 0.0000265:.4f} of the $10 limit.**", "",
       "| run | response id | model | in | out | est $ | http |", "|---|---|---|---:|---:|---:|---:|"]
out += [f"| {a} | {b} | {c} | {d} | {e} | {f:.5f} | {g} |" for a, b, c, d, e, f, g in rows]
open(os.path.join(HERE, "USAGE_PROOF.md"), "w").write("\n".join(out) + "\n")
print("\n".join(out[:8]))
