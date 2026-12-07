# Gate 1 Databricks evidence

All calls below exited 0. No writes, production calls or warehouse activation.

| UTC | Reproduction | Safe observation |
| --- | --- | --- |
| 2026-12-07T04:28:18Z | databricks current-user me -o json; locally hash the SCIM id as UTF-8 without newline | Active SCIM User; ID SHA-256 `39e51d024dd016373a6803cd8ca3ead6c0095cbe924bac5c4ddda03b85c34e3d`. Default profile auth_type=file-oidc. Probe did not identify a ServicePrincipal. |
| 2026-12-07T04:28:32Z | databricks catalogs get devin_dev -o json; databricks schemas list devin_dev -o json | Managed devin_dev; information_schema among 35 visible schemas; no other catalog probed. |
| 2026-12-07T04:28:32Z | databricks warehouses list -o json | One visible serverless SQL warehouse, STOPPED. No SELECT 1 attempted without activation approval or another approved route. |
| 2026-12-07T04:29:01Z | databricks grants get-effective catalog devin_dev --principal <observed SCIM userName> -o json | Effective ALL_PRIVILEGES for observed identity. No DDL verified; not evidence for a different principal. |

Usernames, warehouse identifiers and unrelated schema names are not persisted here.

## Owner-authorized constant, follow-up

The owner confirmed the observed CLI identity and authorized starting the already identified warehouse for one constant. No identity re-probe.

- 2026-12-07T04:34:15Z (execution host): `databricks statement-execution-v2 execute-statement <approved-warehouse-id> 'SELECT 1' --profile DEFAULT --catalog devin_dev --schema information_schema --disposition INLINE --row-limit 1 --wait-timeout 50s -o json` was rejected before execution: `Error: The warehouse type is not supported by this API.`
- 2026-12-07T04:34:31Z (execution host): `databricks experimental aitools tools query --profile DEFAULT --warehouse <approved-warehouse-id> --output json 'SELECT 1'` returned `[{"1":"1"}]` with empty stderr. The constant referenced no objects and did not write to a catalog. This route executed the only successful statement.
