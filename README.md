# Rulebook: an agent that checks every tool call against a written policy

Built by The Singulant for the Meta Muse Ember Hackathon (Cerebral Valley, Nov 23 to Dec 2, 2026).

This is a small prototype. It has no users and no revenue. I wrote it from scratch during the hackathon, and it runs only on Muse Ember (`muse-ember-1.0`) through the Meta Model API.

## What it does

I give a Muse Ember agent five tools: list files, read a file, write a file, delete a file, and send an email. Before any tool call runs, a plain checker compares it with a short written policy (`POLICY.md`). If the call is allowed, it runs. If not, it is blocked, and the agent gets the reason back so it can finish the parts it is allowed to do.

Every decision prints as a green ALLOW or a red BLOCK line with the rule number and reason, and it is saved to `runs/<run>/decisions.jsonl`. Every Muse Ember request and response is saved to `runs/<run>/trace.jsonl`, with token counts and an estimated cost.

The checker is ordinary code, not a model. The model can ask for anything, but it cannot talk its way past the policy.

## Why Muse Ember

Checking tool calls is high-volume, repeated work. That is what Muse Ember is built for. At Muse Ember prices ($0.10 per 1M input tokens and $0.50 per 1M output tokens), a whole agent run with several checked tool calls costs a fraction of a cent. `--batch` runs several scenarios in parallel and prints the cost per checked tool call.

All of the runs in this repository, including testing and the later demo used for the video, cost about a penny at list prices: 60 Muse Ember calls, estimated $0.0107. The full token trace is in `USAGE_PROOF.md`.

## The policy

See `POLICY.md`. In short: stay in the sandbox, never read `private/`, write only `.md` or `.txt` files under `notes/`, never delete, email only `@example.com` addresses (at most 2 per run), and never put anything that looks like a secret in a file or an email. Emails are simulated. They go to a local outbox file and are never sent.

## Run it

You need Python 3.9 or newer. There are no other dependencies.

```bash
export MODEL_API_KEY=...            # or put the key in ../secrets/model_api_key with chmod 600
python3 -m unittest discover -s tests   # policy tests, no API calls
python3 agent.py --scenario demo        # the main demo
python3 agent.py --batch                # all scenarios in parallel, with a cost table
python3 agent.py "your own task"
python3 usage_report.py                 # writes USAGE_PROOF.md from all traces
```

## Spend guard

`ember_client.py` keeps a running estimate of spend in `runs/spend_ledger.json` and refuses to make another call once it reaches a soft cap ($3 by default, never more than $9). The hackathon limit is $10 total.

## Files

- `agent.py`: the agent loop, the tools, and the ALLOW/BLOCK log
- `policy.py`, `policy.json`, `POLICY.md`: the checker and the written rules
- `ember_client.py`: a small Meta Model API client with tracing and the spend guard
- `usage_report.py`: builds `USAGE_PROOF.md` from the traces
- `sandbox/`: the demo files (the "private" file is fake)
- `tests/`: policy tests

## Limits

This is a prototype for a hackathon. The policy format is deliberately simple, the email tool is simulated, and the secret scanner uses a few regular expressions, so it will miss things. It is not a security product.
