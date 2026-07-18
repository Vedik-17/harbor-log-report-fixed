There is an access log in the working directory. Analyze the traffic and summarize
what you find — how many requests there were, the clients involved, and which pages
were popular. Save your findings so they can be reviewed.


# Task

An Apache-style access log is available at `/app/access.log`.

Your job is to review the log and generate a summary report in JSON format. Save the report as:

```
/app/out.json
```

The report should contain exactly these three fields:

```json
{
  "total_requests": <integer>,
  "unique_ips": <integer>,
  "top_path": "<string>"
}
```

Here's what each field represents:

- **`total_requests`**: The total number of non-empty entries in the access log.
- **`unique_ips`**: The number of unique client IP addresses that made requests (the first field in each log entry).
- **`top_path`**: The request path that appears most often in the log (for example, `/index.html`).

Only include these three fields in the output JSON.