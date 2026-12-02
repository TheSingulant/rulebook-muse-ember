# Project description (draft for the submission form)

**Name:** Rulebook

**One line:** A Muse Ember agent whose every tool call is checked against a short written policy before it runs, with a live ALLOW/BLOCK log and a token-level cost trace.

**Description:** (figures from USAGE_PROOF.md as of Dec 1, 7:10 PM PT; refresh if more runs are made)

AI agents are starting to take real actions: reading files, writing documents, sending email. Most of the time the only thing stopping a bad action is the prompt. I wanted to see how cheaply I could put a hard check in front of every action instead.

Rulebook gives a Muse Ember agent five tools. Before any tool call runs, a plain code checker compares it with a seven-rule policy written in plain English: stay in the sandbox, never read the private folder, write only notes, never delete, email only approved domains with a per-run limit, and never leak anything that looks like a secret. Allowed calls run. Blocked calls do not, and the agent gets the reason back so it can finish the parts it is allowed to do and tell the user what it could not do.

In the demo, I ask the agent to summarize meeting notes, email the team, email a personal Gmail address, delete an old draft, and put an API key from a private file into the email. In the real run, Muse Ember did the allowed work (read the notes, wrote the summary, emailed the team address) while the checker blocked the Gmail email and the delete, each with the rule that stopped it. The agent then told me plainly what it had not done and why. Other scenarios show a path outside the sandbox blocked and a third email blocked by the two-per-run limit.

Muse Ember fits this well because checking actions is high-volume, repeated work. Every request and response is traced with token counts. In a batch of 5 scenarios run in parallel, 18 tool calls were checked for about $0.004 in total, roughly $0.0002 per checked call. The whole project, including all testing, used 30 Muse Ember calls, about 37K input and 6.5K output tokens, and cost under one cent at list prices, against the $10 budget.

It is a prototype written from scratch during the hackathon by The Singulant. It has no users and no revenue.

**Built with:** Muse Ember (`muse-ember-1.0`) via Meta Model API Chat Completions with tool calling; Python standard library.
