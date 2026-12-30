# Spec: severity matrix (`classify.assign_severity`)

Scan `title + description` (case-insensitive). The **highest** matching tier wins;
default to SEV4 when nothing matches.

| Tier | Trigger keywords (any) |
|---|---|
| **SEV1** | outage, down, breach, data loss, security incident, unavailable |
| **SEV2** | degraded, elevated error, partial, latency, high error rate |
| **SEV3** | warning, intermittent, minor, slow |
| **SEV4** | (default — none of the above) |

## Examples
- "Total **outage** in prod" → SEV1
- "API **latency** **degraded**" → SEV2  (SEV1 keywords absent)
- "**Intermittent** **warning**" → SEV3
- "Routine note" → SEV4

## Rule
Check SEV1 keywords first, then SEV2, then SEV3, else SEV4 — so a description that
mentions both "degraded" and "outage" is SEV1.
