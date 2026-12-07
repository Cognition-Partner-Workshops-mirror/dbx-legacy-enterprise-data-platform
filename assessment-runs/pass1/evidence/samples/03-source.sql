SET NOCOUNT ON;
EXECUTE AS LOGIN = 'e1_metadata_reader';
-- Synthetic 100 ns ticks. No real customer attributes or procedure call.
WITH events AS (
  SELECT * FROM (VALUES (1,10,0),(1,11,0),(1,20,0),(1,21,0),(2,20,0),(2,12,1),(3,19,0))
    AS e(customer_id, change_tick, initial_load)
), snapshots AS (
  SELECT * FROM (VALUES (1,0,20,7),(1,20,100,8),(2,0,100,NULL))
    AS s(customer_id, from_tick, to_tick, group_id)
), eligible AS (
  SELECT e.customer_id, e.change_tick,
         (SELECT s.group_id FROM snapshots AS s
          WHERE s.customer_id=e.customer_id AND s.from_tick<=e.change_tick AND s.to_tick>e.change_tick) AS group_id
  FROM events AS e
  WHERE e.change_tick>10 AND e.change_tick<=20 AND e.initial_load=0
    AND EXISTS (SELECT 1 FROM snapshots s WHERE s.customer_id=e.customer_id
                AND s.from_tick<=e.change_tick AND s.to_tick>e.change_tick)
)
SELECT COUNT(*) AS retained, SUM(CASE WHEN group_id IS NULL THEN 1 ELSE 0 END) AS optional_group,
       SUM(CASE WHEN change_tick=20 AND group_id=8 THEN 1 ELSE 0 END) AS boundary_snapshot,
       SUM(CASE WHEN change_tick=20 THEN 1 ELSE 0 END) AS tied_changes
FROM eligible;
REVERT;
