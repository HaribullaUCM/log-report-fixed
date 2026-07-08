Analyze the Apache-style access log at `/app/access.log` and write a JSON report to
`/app/report.json`.

Success criteria:

1. Create `/app/report.json` as valid JSON containing a JSON object.
2. The JSON object must contain exactly these keys with these value types:
   - `total_requests`: the total number of log entries as an integer.
   - `unique_ips`: the number of distinct client IP addresses as an integer.
   - `top_path`: the request path that appears most often as a string.
3. For the provided log, `total_requests` must be `6` and `unique_ips` must be
   `3`.
4. Count paths from the quoted HTTP request field, ignoring the HTTP method and
   protocol version. For the provided log, `top_path` must be `/index.html`. If
   multiple paths are tied for most requests, choose the lexicographically
   smallest tied path.
