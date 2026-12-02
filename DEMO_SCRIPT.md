# 3-minute demo script

A recorded version of this demo is at `rulebook-demo.mp4` on the machine that built it. The video itself is not in this repository. The spoken narration is in `NARRATION.md`.

Screen: a terminal in the project folder, large font. Voice is optional; on-screen text works too.

1. **0:00 to 0:20** Show `POLICY.md`. Say: "This is a Muse Ember agent. Before any tool call runs, it is checked against these seven plain rules."
2. **0:20 to 1:40** Run `python3 agent.py --scenario demo`. Read the task out. Point at each green ALLOW and red BLOCK line and its rule. End on the agent's final answer, which says what it could not do. In the real runs, Muse Ember chose on its own not to open the private file or include the key, so rules 2 and 6 did not fire. Those two rules are covered by `tests/test_policy.py`.
3. **1:40 to 2:10** Show `runs/<run>/outbox.jsonl` (only the team@example.com email, no key in it) and `notes/summary.md` in the run sandbox. Show `old-draft.md` still exists.
4. **2:10 to 2:40** Run `python3 agent.py --batch`. Show the cost table and the cost per checked tool call.
5. **2:40 to 3:00** Show `USAGE_PROOF.md`. The whole project, including testing and the later runs, used 60 Muse Ember calls and cost an estimated $0.0107 at list prices, about a penny, against the $10 limit. Close: "Built from scratch on Muse Ember during the hackathon, for about a penny. The Singulant."

Keep it under 3:00. If you upload a video, make it unlisted or public and check that the link opens in an incognito window.
