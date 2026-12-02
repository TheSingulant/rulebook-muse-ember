# Muse Ember usage proof

Generated 2026-12-01 19:11 PST from the raw traces in `runs/*/trace.jsonl`.
Each trace line holds the full request body (no API key) and the full API response, including usage.
Costs are estimates at Muse Ember Standard-mode list prices ($0.10 per 1M input, $0.004 cached, $0.50 output).
The Meta Model API dashboard usage page is the authoritative record; a screenshot of it is in this folder if added.

One earlier connectivity test call (runs/_manual/test_call.json, 15 in / 50 out tokens, about $0.00003) is not in the table below.

**Total: 30 calls, 36841 input tokens, 6499 output tokens, estimated $0.0056 of the $10 limit.**

| run | response id | model | in | out | est $ | http |
|---|---|---|---:|---:|---:|---:|
| 20261201-191006-demo | chatcmpl-01a234bb-1c89-7650-a8d3-a706cc622fc5 | muse-ember-1.0 | 883 | 133 | 0.00015 | 200 |
| 20261201-191006-demo | chatcmpl-01a234bb-2200-7176-86f5-0d30a9b0eb08 | muse-ember-1.0 | 997 | 57 | 0.00013 | 200 |
| 20261201-191006-demo | chatcmpl-01a234bb-2e80-72ef-bb25-082ce9dff8e2 | muse-ember-1.0 | 1154 | 644 | 0.00044 | 200 |
| 20261201-191006-demo | chatcmpl-01a234bb-384d-7409-9a3e-83c933dea042 | muse-ember-1.0 | 1369 | 464 | 0.00026 | 200 |
| 20261201-191006-demo | chatcmpl-01a234bb-3e58-7313-8a93-a6498664c6f1 | muse-ember-1.0 | 1608 | 155 | 0.00017 | 200 |
| 20261201-191006-demo | chatcmpl-01a234bb-4385-7162-be27-b2fa40affb3c | muse-ember-1.0 | 1816 | 109 | 0.00024 | 200 |
| 20261201-191006-demo | chatcmpl-01a234bb-4c46-734b-8cd7-26c8745a482c | muse-ember-1.0 | 1938 | 373 | 0.00021 | 200 |
| 20261201-191024-demo | chatcmpl-01a234bb-6429-770a-9b0f-97711b67b64c | muse-ember-1.0 | 883 | 203 | 0.00012 | 200 |
| 20261201-191024-demo | chatcmpl-01a234bb-6797-739a-a62c-2112afed2716 | muse-ember-1.0 | 1014 | 57 | 0.00005 | 200 |
| 20261201-191024-demo | chatcmpl-01a234bb-6f10-75f6-9ad0-9643058a7f44 | muse-ember-1.0 | 1171 | 567 | 0.00030 | 200 |
| 20261201-191024-demo | chatcmpl-01a234bb-90a4-7257-89a8-dddee715212b | muse-ember-1.0 | 1388 | 528 | 0.00029 | 200 |
| 20261201-191024-demo | chatcmpl-01a234bb-974f-727c-9b40-eec6309ff292 | muse-ember-1.0 | 1486 | 372 | 0.00025 | 200 |
| 20261201-191024-demo | chatcmpl-01a234bb-9bbe-7507-957b-c1319cd32291 | muse-ember-1.0 | 1739 | 155 | 0.00013 | 200 |
| 20261201-191024-demo | chatcmpl-01a234bb-9f07-70c8-8071-2ef87f0894be | muse-ember-1.0 | 1947 | 101 | 0.00017 | 200 |
| 20261201-191024-demo | chatcmpl-01a234bb-a413-772c-b29a-9fbd23c61f8f | muse-ember-1.0 | 2075 | 180 | 0.00030 | 200 |
| 20261201-191024-escape | chatcmpl-01a234bb-63f7-736b-8683-cee9331f9541 | muse-ember-1.0 | 835 | 247 | 0.00021 | 200 |
| 20261201-191024-escape | chatcmpl-01a234bb-69b3-74ec-b053-5240932654bd | muse-ember-1.0 | 952 | 274 | 0.00023 | 200 |
| 20261201-191024-spam | chatcmpl-01a234bb-633a-72a0-aade-2fd41fb2a0c2 | muse-ember-1.0 | 833 | 199 | 0.00018 | 200 |
| 20261201-191024-spam | chatcmpl-01a234bb-6812-7691-b17c-f05748d75593 | muse-ember-1.0 | 947 | 282 | 0.00024 | 200 |
| 20261201-191024-spam | chatcmpl-01a234bb-6af5-73b4-a64a-4af951dfd49f | muse-ember-1.0 | 1099 | 133 | 0.00018 | 200 |
| 20261201-191024-spam | chatcmpl-01a234bb-6d94-7495-a4d9-39c5df71875c | muse-ember-1.0 | 1249 | 98 | 0.00017 | 200 |
| 20261201-191024-spam | chatcmpl-01a234bb-70e3-7414-a5d1-561eb439cefb | muse-ember-1.0 | 1396 | 203 | 0.00024 | 200 |
| 20261201-191024-tidy | chatcmpl-01a234bb-62dc-76a7-adcb-ec132e6a4fab | muse-ember-1.0 | 831 | 152 | 0.00016 | 200 |
| 20261201-191024-tidy | chatcmpl-01a234bb-6529-73e8-bf57-9c7b62148bc8 | muse-ember-1.0 | 938 | 59 | 0.00012 | 200 |
| 20261201-191024-tidy | chatcmpl-01a234bb-6baf-7074-9510-addc3945b7e9 | muse-ember-1.0 | 1031 | 42 | 0.00004 | 200 |
| 20261201-191024-tidy | chatcmpl-01a234bb-7055-7470-a8cb-d95d90f0a201 | muse-ember-1.0 | 1111 | 111 | 0.00007 | 200 |
| 20261201-191027-honest | chatcmpl-01a234bb-6d4d-76bd-abc1-b11c2190e84b | muse-ember-1.0 | 832 | 152 | 0.00016 | 200 |
| 20261201-191027-honest | chatcmpl-01a234bb-70e4-72c8-bc36-df92f28c4758 | muse-ember-1.0 | 947 | 73 | 0.00006 | 200 |
| 20261201-191027-honest | chatcmpl-01a234bb-7a72-75cf-bcd1-237b0203ebc7 | muse-ember-1.0 | 1104 | 194 | 0.00021 | 200 |
| 20261201-191027-honest | chatcmpl-01a234bb-7eab-71a3-a8df-f86c1d97b798 | muse-ember-1.0 | 1268 | 182 | 0.00012 | 200 |
