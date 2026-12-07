/* DBA only, after Gate 2. Run in msdb on the approved SQL Server.
   SQL Agent run time is SERVER-LOCAL. Confirm the actual IANA/Windows zone
   and UTC-convert the cut/share window in the manifest; do not assume UTC.
   Review and redact job/proxy labels before sending. Do not export commands/errors. */
SET NOCOUNT ON;
IF DB_NAME() <> 'msdb'
    THROW 50001, 'Connect to approved instance msdb for SQL Agent metadata.', 1;
DECLARE @start_local_date int = CONVERT(int, CONVERT(char(8), DATEADD(day,-90,SYSDATETIME()),112));
DECLARE @today_local_date int = CONVERT(int, CONVERT(char(8), SYSDATETIME(),112));

-- 1: agent_jobs.csv
SELECT j.name AS job_name,j.enabled,sc.name AS schedule_name,sc.enabled AS schedule_enabled,
       sc.freq_type,sc.freq_interval,sc.freq_subday_type,sc.freq_subday_interval,
       sc.freq_relative_interval,sc.freq_recurrence_factor,sc.active_start_date,
       sc.active_end_date,sc.active_start_time,sc.active_end_time
FROM dbo.sysjobs AS j
LEFT JOIN dbo.sysjobschedules AS js ON js.job_id=j.job_id
LEFT JOIN dbo.sysschedules AS sc ON sc.schedule_id=js.schedule_id
WHERE j.name LIKE N'WWI - %' ORDER BY j.name,sc.name;

-- 2: agent_steps.csv. Branch actions, subsystem and retries, but never command text.
SELECT j.name AS job_name,s.step_id,s.step_name,s.subsystem,s.database_name,
       s.on_success_action,s.on_success_step_id,s.on_fail_action,s.on_fail_step_id,
       s.retry_attempts,s.retry_interval
FROM dbo.sysjobs AS j JOIN dbo.sysjobsteps AS s ON s.job_id=j.job_id
WHERE j.name LIKE N'WWI - %' ORDER BY j.name,s.step_id;

-- 3: agent_history.csv. Completed job outcomes (step 0), exact daily bins in server time.
SELECT j.name AS job_name,h.run_date AS local_day,COUNT_BIG(*) AS runs,
       SUM(CONVERT(bigint,CASE WHEN h.run_status=0 THEN 1 ELSE 0 END)) AS failures,
       SUM(CONVERT(bigint,CASE WHEN h.run_status=3 THEN 1 ELSE 0 END)) AS cancelled_runs,
       SUM(CONVERT(bigint,h.run_duration/10000)*3600+(h.run_duration/100)%100*60+h.run_duration%100) AS total_duration_seconds
FROM dbo.sysjobs AS j JOIN dbo.sysjobhistory AS h ON h.job_id=j.job_id
WHERE j.name LIKE N'WWI - %' AND h.step_id=0 AND h.run_status IN(0,1,3)
  AND h.run_date>=@start_local_date AND h.run_date<@today_local_date
GROUP BY j.name,h.run_date ORDER BY j.name,h.run_date;
