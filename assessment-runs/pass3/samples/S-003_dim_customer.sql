CREATE OR REPLACE TABLE devin_dev.e1_pass3_samples.dim_customer AS
WITH ex AS (SELECT * FROM VALUES (1001,'Retail','BG-1','Alice','10001','NA',TIMESTAMP'2025-01-01 00:00:00',TIMESTAMP'9999-12-31 23:59:59'),(1002,'Wholesale','BG-1','Bob','20002','EU',TIMESTAMP'2025-01-01 00:00:00',TIMESTAMP'9999-12-31 23:59:59') AS t(id, cat, bg, pc, zip, reg, vf, vt)),
st AS (SELECT * FROM VALUES (1001,'Enterprise','BG-1','Alice','10001','NA'),(1002,'Wholesale','BG-1','Robert','20002','EU'),(1003,'Retail','BG-2','Clara','30003','APAC') AS t(id, cat, bg, pc, zip, reg)),
classified AS (
  SELECT s.id, s.cat, s.bg, s.pc, s.zip, s.reg, e.vf AS old_vf,
    CASE WHEN e.id IS NULL THEN 'NEW'
         WHEN e.cat <> s.cat OR e.bg <> s.bg OR e.zip <> s.zip THEN 'SCD2'
         WHEN e.pc <> s.pc THEN 'SCD1' ELSE 'UNCHANGED' END AS ct
  FROM st s LEFT JOIN ex e ON e.id = s.id AND e.vt = TIMESTAMP'9999-12-31 23:59:59'),
out_dim AS (
  SELECT e.id, e.reg, e.vf, TIMESTAMP'2026-03-01 00:00:00' AS vt FROM ex e JOIN classified c ON c.id = e.id AND c.ct = 'SCD2'
  UNION ALL SELECT c.id, c.reg, c.old_vf, TIMESTAMP'9999-12-31 23:59:59' FROM classified c WHERE c.ct = 'SCD1'
  UNION ALL SELECT c.id, c.reg, TIMESTAMP'2026-03-01 00:00:00', TIMESTAMP'9999-12-31 23:59:59' FROM classified c WHERE c.ct IN ('NEW', 'SCD2')
  UNION ALL SELECT e.id, e.reg, e.vf, e.vt FROM ex e JOIN classified c ON c.id = e.id AND c.ct = 'UNCHANGED')
SELECT * FROM out_dim;
