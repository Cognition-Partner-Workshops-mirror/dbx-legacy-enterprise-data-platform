# Gate 1 Databricks evidence

All calls below exited 0. No writes, production calls or warehouse activation.

| UTC | Reproduction | Safe observation |
| --- | --- | --- |
| 2026-12-07T04:28:18Z | databricks current-user me -o json; locally hash the SCIM id as UTF-8 without newline | Active SCIM User; ID SHA-256 `39e51d024dd016373a6803cd8ca3ead6c0095cbe924bac5c4ddda03b85c34e3d`. Default profile auth_type=file-oidc. Probe did not identify a ServicePrincipal. |
| 2026-12-07T04:28:32Z | databricks catalogs get devin_dev -o json; databricks schemas list devin_dev -o json | Managed devin_dev; information_schema among 35 visible schemas; no other catalog probed. |
| 2026-12-07T04:28:32Z | databricks warehouses list -o json | One visible serverless SQL warehouse, STOPPED. No SELECT 1 attempted without activation approval or another approved route. |
| 2026-12-07T04:29:01Z | databricks grants get-effective catalog devin_dev --principal <observed SCIM userName> -o json | Effective ALL_PRIVILEGES for observed identity. No DDL verified; not evidence for a different principal. |

Usernames, warehouse identifiers and unrelated schema names are not persisted here.
