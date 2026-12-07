# Pinned inventory validator receipt

Run `e1-wwi-pass2`; legacy input `137c0c044ae9f19e3e29f16dabe02a7a863d2fce`; plugin `v0.2.0` / `babdca18ab31bf23269073aa48ae9ce3f78fc1ce`.

Ran the plugin README's validator with the dedicated Python virtual environment containing `jsonschema>=4.18` and `referencing`:

```text
PASS: 7 inventory documents, production coverage, and evidence citations
```

| Published document | SHA-256 |
| --- | --- |
| [inventory/assets.json](../inventory/assets.json) | `7429446e7426b6a400e535902ecefc52f8f8a579b7459595ec54ecbf7d3d7f32` |
| [inventory/lineage.json](../inventory/lineage.json) | `b158ee2f53c7bbee2b4d05760594629e6863058029e3cfaf883ecbd394a066a7` |
| [inventory/target-map.json](../inventory/target-map.json) | `7e16c43e6363891bb40d88bc5868f0f18f29ba5f8c645168a636d8ddf7136096` |
| [inventory/work-packages.json](../inventory/work-packages.json) | `1bdd493505cff654dccd087a96573aa3c1b62345b972d633727703386ad51f23` |
| [inventory/verification-spec.json](../inventory/verification-spec.json) | `c0d976003cd03a830fef7e8c781ba95a18bfc3f080639263419d6693298a3d82` |
| [inventory/orchestration-map.json](../inventory/orchestration-map.json) | `7fc7efe8c22caed6327074a829657e5cc189ec5ef046006ffe6fe0895507a5c1` |
| [inventory/open-questions.json](../inventory/open-questions.json) | `07d27f71d0a937a6d808249711568ad2de4f31b2225fd1e8c461542a257bfa59` |

A passing structural check does not establish production completeness, migration readiness, or an independent audit pass. The estate-wide denominator is unknown.
