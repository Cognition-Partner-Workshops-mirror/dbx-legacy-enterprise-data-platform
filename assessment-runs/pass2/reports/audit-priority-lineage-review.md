# Audit follow-up: downstream-priority definition review

These are the next five not previously reviewed assets in the recomputed non-inferred downstream reach ordering, with canonical ID ties. Read all five pinned definitions; findings are design prerequisites, not recommendations to execute SQL.

| Asset ID | Reach at selection | Pinned source at `137c0c0` | Review |
| --- | ---: | --- | --- |
| wwi-oltp:sequence:sequences.personid | 881 | `wwi-ssdt/wwi-ssdt/Sequences/Sequences/PersonID.sql#L1-L4` | INT sequence starts at 3310 and increments by one; the application allocates IDs through the People default. Preserve key continuity, not merely the seed, and leave application writes in place pending the identity decision. |
| wwi-oltp:table:application.people_archive | 881 | `wwi-ssdt/wwi-ssdt/Application/Tables/People_Archive.sql#L1-L29` | History carries authentication and contact columns, with a compressed index on ValidTo/ValidFrom. Never treat it as an independent analytics copy; govern history and sensitive fields with the People projection. |
| wwi-oltp:procedure:webapi.insertcountriesfromjson | 837 | `wwi-ssdt/wwi-ssdt/WebApi/Stored Procedures/InsertCountriesFromJson.sql#L1-L17` | Owner-context API writes to Countries via typed OPENJSON, strict required paths and caller-provided editor ID; returns inserted CountryID. Preserve ownership, validation and return contract outside a read projection. |
| wwi-oltp:procedure:webapi.updatecountryfromjson | 837 | `wwi-ssdt/wwi-ssdt/WebApi/Stored Procedures/UpdateCountryFromJson.sql#L1-L26` | Owner-context API writes by CountryID with typed/strict JSON and editor attribution. Verify single-object payload and update semantics before proposing any replacement. |
| wwi-oltp:table:application.countries | 836 | `wwi-ssdt/wwi-ssdt/Application/Tables/Countries.sql#L1-L71` | Sequence default, temporal Countries_Archive, editor FK to People, two uniqueness constraints and geography are explicit. Keep typed geography and temporal reconstruction separate from projection parity. |
