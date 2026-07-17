There is an access log located at /app/access.log. Analyze the traffic and summarize the findings in a JSON report. Save your output to exactly /app/report.json.

Success Criteria:
1. The output is a valid JSON file saved at /app/report.json.
2. The JSON contains a "total_requests" key with the integer value of total requests found in the log.
3. The JSON contains a "unique_ips" key with the integer value of unique IP addresses found in the log.
4. The JSON contains a "top_path" key with the string value of the most frequently requested path.