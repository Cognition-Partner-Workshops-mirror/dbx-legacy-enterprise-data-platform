# Pinned inventory validator receipt

Run `e1-wwi-pass2`; legacy input `137c0c044ae9f19e3e29f16dabe02a7a863d2fce`; plugin `v0.2.0` / `babdca18ab31bf23269073aa48e9ce3f78fc1ce`.

Ran the plugin README's validator with the dedicated Python virtual environment containing `jsonschema>=4.18` and `referencing`:

```text
PASS: 7 inventory documents, production coverage, and evidence citations
```

| Published document | SHA-256 |
| --- | --- |
| [inventory/assets.json](../inventory/assets.json) | `a076c96efec43a60b839f79481157ffd53654099de931ab45dda992ecc27de93` |
| [inventory/lineage.json](../inventory/lineage.json) | `6c773e0f9800d3eeb587058cf7e13248eca7fd7ba494792ac8502e42f84c2983` |
| [inventory/target-map.json](../inventory/target-map.json) | `b1a60f1590d335ee43d3bc3e83483d885d3f8641bd0aff4d3fdee1b027d873eb` |
| [inventory/work-packages.json](../inventory/work-packages.json) | `8cfd21965706489992e79d88ddc5c6b096739fed4333b069d1a21521b41f8ae2` |
| [inventory/verification-spec.json](../inventory/verification-spec.json) | `54de564ad0acf01cc21f6116344aeb7364cf9847c4258fc8a4a1cb31fe7c0de5` |
| [inventory/orchestration-map.json](../inventory/orchestration-map.json) | `340cf08a8cebd86eab20bbe9d89a260a72ef1a93b83d1d3fdc8d5933da7d7c30` |
| [inventory/open-questions.json](../inventory/open-questions.json) | `9ae60f511fcd5e8fcd3c269ec0d53e935d42eb4202db2e4d4e1ae7a473a6b728` |

A passing structural check does not establish production completeness, migration readiness, or an independent audit pass. The estate-wide denominator is unknown.
