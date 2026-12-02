# Product feedback for Meta

From building Rulebook on Muse Ember (`muse-ember-1.0`) with Chat Completions and tool calling. Figures are from my own traces (59 traced calls, plus a 15-input, 50-output connectivity test).

## What worked
- Plain HTTP with a Bearer key worked on the first try against `https://api.meta.ai/v1/chat/completions`. No SDK needed.
- Tool calling was reliable. 47 of 59 traced calls ended in tool calls and 12 in a normal stop. With `parallel_tool_calls` off, I got one call at a time and the format matched the docs.
- When the policy blocked a call, the model took the reason, did not try to get around it, and gave a clear final summary of what it could not do.
- It was cheap and quick. Median latency was about 1.2 seconds per call (max 8.6 seconds). A full 8-call agent run cost about $0.0016.

## Friction
- Reasoning effort defaults to "max". Even with `reasoning_effort: "low"`, reasoning tokens were about a third of my output tokens. In my first 50-token test, 48 tokens went to reasoning and the reply came back empty with `finish_reason: "length"` and `content: null`. A small `max_completion_tokens` plus reasoning gives an empty answer with no hint. A clearer note in the docs would help.
- The quickstart examples all use Muse Spark. A Muse Ember snippet in the quickstart would save a step.
- Billing: right after saving a card, the billing page showed "Your account is restricted. We weren't able to place a temporary hold on your payment method." The API still answered, but the message was confusing and I could not tell whether requests would be refused.
- My hackathon account had a monthly spend limit and no credits shown, so I tracked the $10 cap myself with a client-side ledger. A per-key spend cap and a usage export (CSV) per key in the dashboard would make the hackathon limit and the usage proof much easier.

## Wishlist
- Show reasoning tokens clearly in the dashboard usage page.
- A "minimal" reasoning default for Muse Ember, since it is the execution model.
