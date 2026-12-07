SET NOCOUNT ON;
EXECUTE AS LOGIN = 'e1_metadata_reader';
-- Synthetic source-reference output, not an invocation or transaction test.
WITH stage AS (
 SELECT * FROM (VALUES (11,101,5),(22,101,9),(11,202,7)) AS s(item_id, site_id, quantity)
), stock AS (
 SELECT * FROM (VALUES (11,111)) AS i(item_id, item_key)
), sites AS (
 SELECT * FROM (VALUES (101,222)) AS x(site_id, site_key)
), output AS (
 SELECT COALESCE((SELECT i.item_key FROM stock i WHERE i.item_id=s.item_id),0) AS item_key,
        COALESCE((SELECT x.site_key FROM sites x WHERE x.site_id=s.site_id),0) AS site_key,
        s.quantity FROM stage s
)
SELECT COUNT(*) AS staged, SUM(quantity) AS quantity,
       SUM(CASE WHEN item_key=0 THEN 1 ELSE 0 END) AS unknown_item,
       SUM(CASE WHEN site_key=0 THEN 1 ELSE 0 END) AS unknown_site
FROM output;
REVERT;
