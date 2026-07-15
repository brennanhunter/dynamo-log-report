There is a web server access log at `/app/access.log` (Apache/NCSA style, one
request per line). Analyze the traffic and write a JSON summary report to
`/app/report.json`.

Success criteria:

1. The file `/app/report.json` exists and contains a single valid JSON object.
2. The object has a key `total_requests` whose value is the total number of
   request lines in the log (integer).
3. The object has a key `unique_ips` whose value is the number of distinct
   client IP addresses — the first field of each log line (integer).
4. The object has a key `top_path` whose value is the request path that appears
   most frequently in the log, e.g. `/some/path.html` (string).
