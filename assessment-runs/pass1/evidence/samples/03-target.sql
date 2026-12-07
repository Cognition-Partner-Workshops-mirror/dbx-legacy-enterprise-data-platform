-- Set-oriented slice of the temporal lookup; ticks retain 100 ns distinctions.
WITH events(customer_id, change_tick, initial_load) AS (
  VALUES (1,10,0),(1,11,0),(1,20,0),(1,21,0),(2,20,0),(2,12,1),(3,19,0)
), snapshots(customer_id, from_tick, to_tick, group_id) AS (
  VALUES (1,0,20,7),(1,20,100,8),(2,0,100,NULL)
), eligible AS (
  SELECT e.change_tick, s.group_id
  FROM events e JOIN snapshots s
   ON e.customer_id=s.customer_id AND e.change_tick>=s.from_tick AND e.change_tick<s.to_tick
  WHERE e.change_tick>10 AND e.change_tick<=20 AND e.initial_load=0
)
SELECT count(*) AS retained, count_if(group_id IS NULL) AS optional_group,
       count_if(change_tick=20 AND group_id=8) AS boundary_snapshot,
       count_if(change_tick=20) AS tied_changes
FROM eligible
