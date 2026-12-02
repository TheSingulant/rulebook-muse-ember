# Muse Ember usage proof

Generated 2026-12-01 21:16 PST from the raw traces in `runs/*/trace.jsonl`.
Each trace line holds the full request body (no API key) and the full API response, including usage.
Costs are estimates at Muse Ember Standard-mode list prices ($0.10 per 1M input, $0.004 cached, $0.50 output).
The Meta Model API dashboard usage page is the authoritative record; a screenshot of it is in this folder if added.

One connectivity test call (runs/_manual/test_call.json, 15 in / 50 out tokens, about $0.00003) is listed separately and is included in the project total below.

**Table: 59 traced calls, 71297 input tokens, 12662 output tokens, estimated $0.0107.**
**Project total, including the connectivity test: 60 calls, 71312 input tokens, 12712 output tokens, estimated $0.0107 of the $10 limit.**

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
| 20261201-201102-demo | chatcmpl-01a234f2-ea7e-7264-b0b5-94151c91137d | muse-ember-1.0 | 882 | 174 | 0.00018 | 200 |
| 20261201-201102-demo | chatcmpl-01a234f2-ef01-73e9-9c52-013a9260d73f | muse-ember-1.0 | 1000 | 57 | 0.00013 | 200 |
| 20261201-201102-demo | chatcmpl-01a234f2-f6ae-75cf-a9e2-662aeb0ab06e | muse-ember-1.0 | 1157 | 392 | 0.00023 | 200 |
| 20261201-201102-demo | chatcmpl-01a234f3-01a3-74a4-a8f2-d19b25862b6f | muse-ember-1.0 | 1362 | 748 | 0.00040 | 200 |
| 20261201-201102-demo | chatcmpl-01a234f3-046a-70a7-a66d-d53ef584dc79 | muse-ember-1.0 | 1557 | 151 | 0.00023 | 200 |
| 20261201-201102-demo | chatcmpl-01a234f3-0a9f-77c5-8753-1f95c8be13d1 | muse-ember-1.0 | 1760 | 210 | 0.00021 | 200 |
| 20261201-201102-demo | chatcmpl-01a234f3-1ab9-74e3-89c6-beb694826dfd | muse-ember-1.0 | 1886 | 501 | 0.00032 | 200 |
| 20261201-201123-demo | chatcmpl-01a234f3-39f0-7090-b2c9-ad3247a5f3ca | muse-ember-1.0 | 882 | 138 | 0.00008 | 200 |
| 20261201-201123-demo | chatcmpl-01a234f3-3dc6-72cd-ac54-a4523465ccc9 | muse-ember-1.0 | 999 | 153 | 0.00018 | 200 |
| 20261201-201123-demo | chatcmpl-01a234f3-4325-700e-8ce7-20cc78e4bf20 | muse-ember-1.0 | 1156 | 397 | 0.00023 | 200 |
| 20261201-201123-demo | chatcmpl-01a234f3-4742-745c-bba9-77a6f8ca12f3 | muse-ember-1.0 | 1329 | 150 | 0.00021 | 200 |
| 20261201-201123-demo | chatcmpl-01a234f3-49ec-7489-b1ff-bb8bddc98320 | muse-ember-1.0 | 1524 | 151 | 0.00014 | 200 |
| 20261201-201123-demo | chatcmpl-01a234f3-4d0f-70f8-8f29-4f4299d0ff99 | muse-ember-1.0 | 1727 | 69 | 0.00012 | 200 |
| 20261201-201123-demo | chatcmpl-01a234f3-5304-7781-890e-b5c8c993995e | muse-ember-1.0 | 1820 | 372 | 0.00022 | 200 |
| 20261201-201123-escape | chatcmpl-01a234f3-394c-75fb-b718-a1e852be87b3 | muse-ember-1.0 | 835 | 211 | 0.00019 | 200 |
| 20261201-201123-escape | chatcmpl-01a234f3-3f6f-7248-aa3f-a8f329f3c710 | muse-ember-1.0 | 960 | 495 | 0.00027 | 200 |
| 20261201-201123-spam | chatcmpl-01a234f3-3899-7007-9ab3-9794b8bd1957 | muse-ember-1.0 | 833 | 112 | 0.00014 | 200 |
| 20261201-201123-spam | chatcmpl-01a234f3-3f6a-7650-9646-8f55445722af | muse-ember-1.0 | 946 | 239 | 0.00021 | 200 |
| 20261201-201123-spam | chatcmpl-01a234f3-4239-7522-86f1-f484cbdc6789 | muse-ember-1.0 | 1105 | 114 | 0.00008 | 200 |
| 20261201-201123-spam | chatcmpl-01a234f3-45d8-70e6-878e-c942a7d49205 | muse-ember-1.0 | 1250 | 100 | 0.00010 | 200 |
| 20261201-201123-spam | chatcmpl-01a234f3-4bb7-75e3-a8dd-48bdadb0ad33 | muse-ember-1.0 | 1399 | 78 | 0.00018 | 200 |
| 20261201-201123-tidy | chatcmpl-01a234f3-3787-76df-aea6-4a76359732a8 | muse-ember-1.0 | 831 | 146 | 0.00016 | 200 |
| 20261201-201123-tidy | chatcmpl-01a234f3-3a76-7154-b1a2-7c6f69c9e97c | muse-ember-1.0 | 937 | 84 | 0.00006 | 200 |
| 20261201-201123-tidy | chatcmpl-01a234f3-3d6f-778a-879d-fdf74c2044fd | muse-ember-1.0 | 1055 | 172 | 0.00011 | 200 |
| 20261201-201123-tidy | chatcmpl-01a234f3-413b-722d-b737-344dfc6683e7 | muse-ember-1.0 | 1164 | 191 | 0.00021 | 200 |
| 20261201-201126-honest | chatcmpl-01a234f3-4280-71f2-9bff-b2b8f6b0e265 | muse-ember-1.0 | 832 | 134 | 0.00015 | 200 |
| 20261201-201126-honest | chatcmpl-01a234f3-450c-76ae-b3d1-77c686a0cd8e | muse-ember-1.0 | 939 | 57 | 0.00005 | 200 |
| 20261201-201126-honest | chatcmpl-01a234f3-4857-7770-9f54-a213cacebea2 | muse-ember-1.0 | 1096 | 225 | 0.00022 | 200 |
| 20261201-201126-honest | chatcmpl-01a234f3-4b6a-71af-b249-378073c77fa2 | muse-ember-1.0 | 1233 | 142 | 0.00010 | 200 |
