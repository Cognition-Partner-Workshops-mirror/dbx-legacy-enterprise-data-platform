# wwi-agent inventory appendix

Run: e1-wwi-pass2 · Legacy: 137c0c044ae9f19e3e29f16dabe02a7a863d2fce · Target context: 92f6e39d4fcefc6a6b02eaf8464949a89e1382c6 · Plugin: babdca18ab31bf23269073aa48ae9ce3f78fc1ce

82 published assets; 3 confirmed in DBA fixture scope;
94 outgoing lineage records, including 1 unresolved.
Links: [lineage](../../inventory/lineage.json), [open questions](../open-questions.md) and [work packages](../../inventory/work-packages.json).

| Asset ID | Depth | First evidence | Disposition | Package | Verification | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| wwi-agent:etl_job:wwi%20-%20calendar%20close%20verification | inventory | exports/prod-pack/agent_jobs.csv#L2 | Undecided | WP-039 | — | DBA / orchestration owner |
| wwi-agent:etl_job:wwi%20-%20control%20history%20purge | inventory | exports/source/declarations.jsonl#L1833 | Undecided | WP-039 | — | DBA / orchestration owner |
| wwi-agent:etl_job:wwi%20-%20customer%20master%20sync | inventory | exports/source/declarations.jsonl#L1786 | Undecided | WP-039 | — | DBA / orchestration owner |
| wwi-agent:etl_job:wwi%20-%20daily%20etl | inventory | exports/source/declarations.jsonl#L1767 | Undecided | WP-039 | — | DBA / orchestration owner |
| wwi-agent:etl_job:wwi%20-%20etl%20health%20check | inventory | exports/source/declarations.jsonl#L1839 | Undecided | WP-039 | — | DBA / orchestration owner |
| wwi-agent:etl_job:wwi%20-%20file%20ingestion | inventory | exports/source/declarations.jsonl#L1793 | Undecided | WP-039 | — | DBA / orchestration owner |
| wwi-agent:etl_job:wwi%20-%20finance%20close | inventory | exports/source/declarations.jsonl#L1819 | Undecided | WP-039 | — | DBA / orchestration owner |
| wwi-agent:etl_job:wwi%20-%20hourly%20incremental | inventory | exports/source/declarations.jsonl#L1775 | Undecided | WP-039 | — | DBA / orchestration owner |
| wwi-agent:etl_job:wwi%20-%20intraday%20inventory%20refresh | inventory | exports/source/declarations.jsonl#L1781 | Undecided | WP-039 | — | DBA / orchestration owner |
| wwi-agent:etl_job:wwi%20-%20month%20end | inventory | exports/source/declarations.jsonl#L1813 | Undecided | WP-039 | — | DBA / orchestration owner |
| wwi-agent:etl_job:wwi%20-%20reject%20reprocessing | inventory | exports/source/declarations.jsonl#L1826 | Undecided | WP-039 | — | DBA / orchestration owner |
| wwi-agent:etl_job:wwi%20-%20weekly%20maintenance | inventory | exports/source/declarations.jsonl#L1806 | Undecided | WP-039 | — | DBA / orchestration owner |
| wwi-agent:etl_job:wwi%20-%20weekly%20reference%20refresh | inventory | exports/source/declarations.jsonl#L1800 | Undecided | WP-039 | — | DBA / orchestration owner |
| wwi-agent:schedule:calendar%20close%20month%20end | inventory | exports/prod-pack/agent_jobs.csv#L2 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:schedule:wwi%20-%20every%2015%20minutes | inventory | exports/source/declarations.jsonl#L1799 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:schedule:wwi%20-%20every%2020%20minutes%200500-2200 | inventory | exports/source/declarations.jsonl#L1785 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:schedule:wwi%20-%20every%2030%20minutes | inventory | exports/source/declarations.jsonl#L1845 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:schedule:wwi%20-%20every%204%20hours%200010 | inventory | exports/source/declarations.jsonl#L1832 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:schedule:wwi%20-%20hourly%200500-2300 | inventory | exports/source/declarations.jsonl#L1780 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:schedule:wwi%20-%20monthly%20day1%200500 | inventory | exports/source/declarations.jsonl#L1825 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:schedule:wwi%20-%20nightly%200015 | inventory | exports/source/declarations.jsonl#L1792 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:schedule:wwi%20-%20nightly%200130 | inventory | exports/source/declarations.jsonl#L1774 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:schedule:wwi%20-%20nightly%200400%20calendar%20gated | inventory | exports/source/declarations.jsonl#L1818 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:schedule:wwi%20-%20weekly%20saturday%202200 | inventory | exports/source/declarations.jsonl#L1812 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:schedule:wwi%20-%20weekly%20sunday%200300 | inventory | exports/source/declarations.jsonl#L1805 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:schedule:wwi%20-%20weekly%20sunday%200500 | inventory | exports/source/declarations.jsonl#L1838 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20calendar%20close%20verification.calendar%20check | inventory | exports/prod-pack/agent_steps.csv#L2 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20control%20history%20purge.01%20-%20purge%20staging%20control%20history | inventory | exports/source/declarations.jsonl#L1834 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20control%20history%20purge.02%20-%20purge%20warehouse%20control%20history | inventory | exports/source/declarations.jsonl#L1835 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20control%20history%20purge.03%20-%20mnt_purge_controlhistory | inventory | exports/source/declarations.jsonl#L1836 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20control%20history%20purge.04%20-%20trim%20sql%20agent%20job%20history | inventory | exports/source/declarations.jsonl#L1837 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20customer%20master%20sync.01%20-%20master_customer_sync | inventory | exports/source/declarations.jsonl#L1787 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20customer%20master%20sync.02%20-%20eu%20consent%20and%20retention%20enforcement | inventory | exports/source/declarations.jsonl#L1788 | Undecided | WP-001 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20customer%20master%20sync.03%20-%20apac%20cross-border%20transfer%20flagging | inventory | exports/source/declarations.jsonl#L1789 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20customer%20master%20sync.04%20-%20na%20address%20standardisation | inventory | exports/source/declarations.jsonl#L1790 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20customer%20master%20sync.05%20-%20failure%20branch | inventory | exports/source/declarations.jsonl#L1791 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20daily%20etl.01%20-%20pre-flight%20checks | inventory | exports/source/declarations.jsonl#L1768 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20daily%20etl.02%20-%20master_daily_etl | inventory | exports/source/declarations.jsonl#L1769 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20daily%20etl.03%20-%20row%20count%20reconciliation | inventory | exports/source/declarations.jsonl#L1770 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20daily%20etl.04%20-%20post-load%20statistics%20refresh | inventory | exports/source/declarations.jsonl#L1771 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20daily%20etl.05%20-%20mark%20batch%20failed | inventory | exports/source/declarations.jsonl#L1772 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20daily%20etl.06%20-%20raise%20operator%20notification | inventory | exports/source/declarations.jsonl#L1773 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20etl%20health%20check.01%20-%20stuck%20batch%20and%20duration%20outliers | inventory | exports/source/declarations.jsonl#L1840 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20etl%20health%20check.02%20-%20error%20and%20reject%20rate%20thresholds | inventory | exports/source/declarations.jsonl#L1841 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20etl%20health%20check.03%20-%20watermark%20drift | inventory | exports/source/declarations.jsonl#L1842 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20etl%20health%20check.04%20-%20disk%20headroom%20and%20configuration | inventory | exports/source/declarations.jsonl#L1843 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20etl%20health%20check.05%20-%20configuration%20key%20assertion | inventory | exports/source/declarations.jsonl#L1844 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20file%20ingestion.01%20-%20poll%20landing%20zone | inventory | exports/source/declarations.jsonl#L1794 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20file%20ingestion.02%20-%20master_file_ingestion | inventory | exports/source/declarations.jsonl#L1795 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20file%20ingestion.03%20-%20archive%20processed%20files | inventory | exports/source/declarations.jsonl#L1796 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20file%20ingestion.04%20-%20quarantine%20unparsable%20files | inventory | exports/source/declarations.jsonl#L1797 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20file%20ingestion.05%20-%20quarantine%20threshold%20check | inventory | exports/source/declarations.jsonl#L1798 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20finance%20close.01%20-%20fx%20rate%20availability%20gate | inventory | exports/source/declarations.jsonl#L1820 | Undecided | WP-002 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20finance%20close.02%20-%20master_finance_close | inventory | exports/source/declarations.jsonl#L1821 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20finance%20close.03%20-%20regional%20tax%20reconciliation | inventory | exports/source/declarations.jsonl#L1822 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20finance%20close.04%20-%20rebuild%20finance%20aggregates | inventory | exports/source/declarations.jsonl#L1823 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20finance%20close.05%20-%20close%20failure%20branch | inventory | exports/source/declarations.jsonl#L1824 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20hourly%20incremental.01%20-%20nightly%20batch%20overlap%20gate | inventory | exports/source/declarations.jsonl#L1776 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20hourly%20incremental.02%20-%20advance%20intraday%20watermark%20floor | inventory | exports/source/declarations.jsonl#L1777 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20hourly%20incremental.03%20-%20master_hourly_incremental | inventory | exports/source/declarations.jsonl#L1778 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20hourly%20incremental.04%20-%20failure%20escalation | inventory | exports/source/declarations.jsonl#L1779 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20intraday%20inventory%20refresh.01%20-%20master_intraday_inventory | inventory | exports/source/declarations.jsonl#L1782 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20intraday%20inventory%20refresh.02%20-%20stale%20feed%20detection | inventory | exports/source/declarations.jsonl#L1783 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20intraday%20inventory%20refresh.03%20-%20record%20failure | inventory | exports/source/declarations.jsonl#L1784 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20month%20end.01%20-%20fiscal%20calendar%20gate | inventory | exports/source/declarations.jsonl#L1814 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20month%20end.02%20-%20master_month_end | inventory | exports/source/declarations.jsonl#L1815 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20month%20end.03%20-%20close%20balance%20assertion | inventory | exports/source/declarations.jsonl#L1816 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20month%20end.04%20-%20close%20failure%20branch | inventory | exports/source/declarations.jsonl#L1817 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20reject%20reprocessing.01%20-%20reject%20queue%20check | inventory | exports/source/declarations.jsonl#L1827 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20reject%20reprocessing.02%20-%20dq_reject_reprocess | inventory | exports/source/declarations.jsonl#L1828 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20reject%20reprocessing.03%20-%20retry%20transient%20extract%20failures | inventory | exports/source/declarations.jsonl#L1829 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20reject%20reprocessing.04%20-%20route%20exhausted%20rejects | inventory | exports/source/declarations.jsonl#L1830 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20reject%20reprocessing.05%20-%20failure%20branch | inventory | exports/source/declarations.jsonl#L1831 | Undecided | WP-003 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20weekly%20maintenance.01%20-%20master_weekly_maintenance | inventory | exports/source/declarations.jsonl#L1807 | Undecided | WP-004 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20weekly%20maintenance.02%20-%20dbcc%20checkdb%20%28warehouse%29 | inventory | exports/source/declarations.jsonl#L1808 | Undecided | WP-004 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20weekly%20maintenance.03%20-%20purge%20staging%20history | inventory | exports/source/declarations.jsonl#L1809 | Undecided | WP-004 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20weekly%20maintenance.04%20-%20rebuild%20indexes%20and%20columnstore | inventory | exports/source/declarations.jsonl#L1810 | Undecided | WP-004 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20weekly%20maintenance.05%20-%20maintenance%20window%20summary | inventory | exports/source/declarations.jsonl#L1811 | Undecided | WP-004 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20weekly%20reference%20refresh.01%20-%20master_weekly_reference_load | inventory | exports/source/declarations.jsonl#L1801 | Undecided | WP-004 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20weekly%20reference%20refresh.02%20-%20regional%20reference%20staleness%20gate | inventory | exports/source/declarations.jsonl#L1802 | Undecided | WP-004 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20weekly%20reference%20refresh.03%20-%20referential%20integrity%20screen | inventory | exports/source/declarations.jsonl#L1803 | Undecided | WP-004 | — | DBA / orchestration owner |
| wwi-agent:task:wwi%20-%20weekly%20reference%20refresh.04%20-%20failure%20branch | inventory | exports/source/declarations.jsonl#L1804 | Undecided | WP-004 | — | DBA / orchestration owner |
