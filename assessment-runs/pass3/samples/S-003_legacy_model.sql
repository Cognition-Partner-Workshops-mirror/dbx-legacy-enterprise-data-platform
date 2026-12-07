WITH ex (id, cat, bg, pc, zip, reg, vf, vt) AS (SELECT 1001,'Retail','BG-1','Alice','10001','NA',CAST('2025-01-01 00:00:00' AS DATETIME2(0)),CAST('9999-12-31 23:59:59' AS DATETIME2(0)) UNION ALL SELECT 1002,'Wholesale','BG-1','Bob','20002','EU',CAST('2025-01-01 00:00:00' AS DATETIME2(0)),CAST('9999-12-31 23:59:59' AS DATETIME2(0))),
st (id, cat, bg, pc, zip, reg) AS (SELECT 1001,'Enterprise','BG-1','Alice','10001','NA' UNION ALL SELECT 1002,'Wholesale','BG-1','Robert','20002','EU' UNION ALL SELECT 1003,'Retail','BG-2','Clara','30003','APAC'),
classified AS (
  SELECT s.id, s.cat, s.bg, s.pc, s.zip, s.reg, e.vf AS old_vf,
    CASE WHEN e.id IS NULL THEN 'NEW'
         WHEN e.cat <> s.cat OR e.bg <> s.bg OR e.zip <> s.zip THEN 'SCD2'
         WHEN e.pc <> s.pc THEN 'SCD1' ELSE 'UNCHANGED' END AS ct
  FROM st s LEFT JOIN ex e ON e.id = s.id AND e.vt = CAST('9999-12-31 23:59:59' AS DATETIME2(0))),
out_dim AS (
  SELECT e.id, e.reg, e.vf, CAST('2026-03-01 00:00:00' AS DATETIME2(0)) AS vt FROM ex e JOIN classified c ON c.id = e.id AND c.ct = 'SCD2'
  UNION ALL SELECT c.id, c.reg, c.old_vf, CAST('9999-12-31 23:59:59' AS DATETIME2(0)) FROM classified c WHERE c.ct = 'SCD1'
  UNION ALL SELECT c.id, c.reg, CAST('2026-03-01 00:00:00' AS DATETIME2(0)), CAST('9999-12-31 23:59:59' AS DATETIME2(0)) FROM classified c WHERE c.ct IN ('NEW', 'SCD2')
  UNION ALL SELECT e.id, e.reg, e.vf, e.vt FROM ex e JOIN classified c ON c.id = e.id AND c.ct = 'UNCHANGED')
SELECT COUNT(*), COUNT(DISTINCT id), SUM(CASE WHEN vt = CAST('9999-12-31 23:59:59' AS DATETIME2(0)) THEN 1 ELSE 0 END),
 SUM(CASE WHEN vt < CAST('9999-12-31 23:59:59' AS DATETIME2(0)) THEN 1 ELSE 0 END), SUM(CASE reg WHEN 'NA' THEN 7 WHEN 'EU' THEN 6 ELSE 5 END) FROM out_dim;
