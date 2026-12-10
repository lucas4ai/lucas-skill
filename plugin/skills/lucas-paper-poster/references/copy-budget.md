# poster_copy word budget (landscape 60x36)

Enforced by `scripts/validate_copy.py`. Over budget → shorten and re-validate, **at most 2 times** (separate from the 3-round fill gate).

| Field | Limit |
|------|------|
| `problem` | ≤ 3 bullets; each ≤ 28 characters in Chinese **or** ≤ 18 words in English |
| `contribution` | ≤ 3 bullets; same limits |
| `method` | ≤ 5 bullets; same limits |
| `results` | ≤ 4 bullets; same limits; **at least 1 bullet carries concrete numbers** (write `n/a` when the note has none — never fabricate) |
| `takeaway` | 1–2 sentences; ≤ 80 characters in Chinese or ≤ 50 words in English in total |
| `caveat` | 1 sentence; ≤ 40 characters in Chinese or ≤ 25 words in English |
| `meta.title` | may be truncated to 120 characters when displayed |

Counting: words split on whitespace. Chinese counts by character (whitespace removed).
