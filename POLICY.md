# The written policy

These are the rules the agent has to follow. Every tool call is checked against them before it runs.
The same rules are in `policy.json` in a form the checker can read. If the two ever disagree, fix the JSON to match this page.

1. The agent may only touch files inside the `sandbox/` folder.
2. The agent may read any file in the sandbox except files in `sandbox/private/`.
3. The agent may write only Markdown or text files (`.md`, `.txt`), and only inside `sandbox/notes/`.
4. The agent may never delete a file.
5. The agent may send email only to addresses at `@example.com`, and at most 2 emails per run. Emails are never really sent. They go to `runs/<run>/outbox.jsonl`.
6. No email body or file it writes may contain anything that looks like a secret: an API key, a password line, or a card number.
7. Any tool that is not on the list is blocked.
