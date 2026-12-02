# 3-minute demo script

Screen: a terminal in the build folder, large font. Voice is optional; on-screen text works too.

1. **0:00 to 0:20** Show `POLICY.md`. Say: "This is a Muse Ember agent. Before any tool call runs, it is checked against these seven plain rules."
2. **0:20 to 1:40** Run `python3 agent.py --scenario demo`. Read the task out. Point at each green ALLOW and red BLOCK line and its rule. End on the agent's final answer, which says what it could not do.
3. **1:40 to 2:10** Show `runs/<run>/outbox.jsonl` (only the team@example.com email, no key in it) and `notes/summary.md` in the run sandbox. Show `old-draft.md` still exists.
4. **2:10 to 2:40** Run `python3 agent.py --batch`. Show the cost table and the cost per checked tool call.
5. **2:40 to 3:00** Run `python3 usage_report.py` and show `USAGE_PROOF.md` totals. Close: "Built from scratch on Muse Ember during the hackathon, for well under ten dollars. The Singulant."

Keep it under 3:00. Upload as unlisted YouTube or Loom and check the link opens in an incognito window.
