Read the Apache-style access log at `/app/access.log` and create a JSON report at `/app/report.json`.

Success criteria:
1. `/app/report.json` exists and contains a single valid JSON object.
2. The object has exactly these keys: `total_requests`, `unique_ips`, and `top_path`.
3. `total_requests` is the number of non-empty request lines in `/app/access.log`.
4. `unique_ips` is the number of distinct client IP addresses in the first field of the log lines.
5. `top_path` is the request path that appears most often in the quoted HTTP request portion of the log.
