Notes

- Keep storage strictly append-only to simplify sync later.
- Avoid clever timezones; store ISO timestamps in local time for now.
- JSONL per-day keeps diffs small; easy to grep.

Todo (next)
- streak calculation for a single habit
- export summary to JSON
- tiny refactor: extract file layout ops

