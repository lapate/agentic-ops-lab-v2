# Spec: CSV export (`export.to_csv`)

Export incidents for a weekly report. Standard library `csv` and `io` only.

## Contract
`to_csv(incidents: list[Incident]) -> str`
- First line is the header: `id,severity,assignee,status,title`
- One line per incident, in the order given.
- `severity` and `status` are written as their values (`SEV1`, `assigned`).
- `assignee` is written as an empty string when it is `None`.
- Use `csv.writer` so titles containing commas or quotes are quoted correctly.
- Line endings are `\n` (pass `lineterminator="\n"`).
- An empty list returns only the header line followed by `\n`.

## Example
One incident `id="abc", severity=SEV1, assignee="oncall-primary", status=assigned,
title="DB down, prod"` gives:
```
id,severity,assignee,status,title
abc,SEV1,oncall-primary,assigned,"DB down, prod"
```
