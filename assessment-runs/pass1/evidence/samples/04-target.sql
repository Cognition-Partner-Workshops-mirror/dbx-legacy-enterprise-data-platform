-- Stage/validate projection for a future atomic replacement (no persisted writes).
WITH stage(item_id, site_id, quantity) AS (
 VALUES (11,101,5),(22,101,9),(11,202,7)
), stock(item_id, item_key) AS (VALUES (11,111)),
sites(site_id, site_key) AS (VALUES (101,222)),
replacement AS (
 SELECT coalesce(i.item_key,0) AS item_key, coalesce(x.site_key,0) AS site_key, s.quantity
 FROM stage s LEFT JOIN stock i ON i.item_id=s.item_id LEFT JOIN sites x ON x.site_id=s.site_id
)
SELECT count(*) AS staged, sum(quantity) AS quantity,
       count_if(item_key=0) AS unknown_item, count_if(site_key=0) AS unknown_site
FROM replacement
