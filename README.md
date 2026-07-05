# dynamo-log-report-fixed

Fixed Harbor/TB2 `log-report` task for the Dynamo assessment.

The task asks an agent to parse `/app/access.log` and produce `/app/report.json`
with `total_requests`, `unique_ips`, and `top_path`. The verifier checks the
actual report values and writes `/logs/verifier/reward.txt` plus
`/logs/verifier/ctrf.json`.
