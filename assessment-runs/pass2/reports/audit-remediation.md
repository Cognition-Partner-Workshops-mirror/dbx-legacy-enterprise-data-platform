# E1 independent audit remediation

Original [independent findings](audit-findings.md) are verbatim. Reviewer `devin-42fe12c5634146e9af526076f6aeed66` audited `9a5d5ae656a5903d9257ebf1b1868d3f15c2edb5` at 05:42:19–05:51:39 UTC on 2026-12-07. That candidate **did not pass** (2 High, 4 Medium, 6 Low, 3 Info). This is the assessment operator's closure register, not a new independent verdict.

Fix commit: [`d6b359c4f97f6a05282424be184052a0ce61f158`](https://github.com/Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform/commit/d6b359c4f97f6a05282424be184052a0ce61f158).

| Finding | Status | Fix commit | Evidence or remaining action |
| --- | --- | --- | --- |
| F-01 | Fixed | `d6b359c` | 81 resolved function-call pairs with pinned line citations; all 17 CleanString callers recovered. Recomputed fan, scores, reach and waves. |
| F-02 | Fixed | `d6b359c` | Classified 301 local/cursor references, 218 parser tokens/built-ins and 849 system/utility references separately; 1,336 unresolved migration records remain. |
| F-03 | Fixed | `d6b359c` | Refreshed metered snapshots total 27.60 ACUs, audit and recheck counted once. The assessment snapshot timestamp is stale. Five additional pinned high-reach definitions were reviewed. |
| F-04 | Fixed | `d6b359c` | Exact plugin SHA in the brief and validator receipt. The original audit file was not edited. |
| F-05 | Open; recorded, no change | — | Gate 1 intake changes were not re-approved at that checkpoint; Gate 2 later covered the corrected intake. |
| F-06 | Fixed disclosure; deployed comparison blocked | `d6b359c` | Overview says inline-vs-inline. S-01 deployed execution got error 229 under the approved reader. S-04 view cannot accept equivalent VALUES without changing its underlying relations. |
| F-07 | Fixed | `d6b359c` | Included 344 resolved inferred edges in wave ordering. Checked 5,194 noncontainment dependencies: prerequisite is earlier or both are in the same shared cutover. |
| F-08 | Fixed | `d6b359c` | Prior rounds and errors recorded; earliest two rounds' statement IDs not retained. Verification targets are explicitly query-local, not objects. |
| F-09 | Open | — | Owner has not decided SSIS retirement or shutdown; Q-010 records the decision needed and retains R6 meanwhile. |
| F-10 | Fixed | `d6b359c` | Published first-pass coverage criteria for catalog-only kinds; denominator still unknown. |
| F-11 | Fixed by explicit qualification | `d6b359c` | Permitted schema enum retained; package risks and plan explicitly say that tier defaults were not applied and P50/P90 are uncalibrated. |
| F-12 | Fixed comparison; sample failed | `d6b359c` | Removed cent rounding and unused tolerance. Exact six-decimal rolling-average aggregate and keyed hash differ; package retains a verification risk. |
| F-13 | Open; recorded, no change | — | Public-only role evidence is not a role/security completeness claim. |
| F-14 | Open; recorded, no change | — | Manifest claim stays verbatim; row comparison reports 827 of 829 catalog objects match. |
| F-15 | Open; accepted known issue, no change | — | Legacy static check unchanged. Final run before closure metadata reported 20 forbidden-content failures and 8 SQL header warnings. |

The same independent reviewer returned **PASS (conditional)** on the [bounded recheck](audit-recheck.md) of `badc3c3` (06:03:04–06:05:08 UTC). All High and Medium findings were verified fixed or, for F-06, disclosed with a blocker. No regressions were found. F-05, F-09 and F-13–F-15 remain open as recorded above. This was not a full re-audit, and S-04 remains a failed sample. No further production or migration workload was run.
