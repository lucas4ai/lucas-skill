# Reflex Document Filling Rules

A reflex document = the skill-problem archive of one session. This file sets the section-by-section filling rules and quality standards. The blank template lives in `assets/reflex-template.md`.

## Section-by-section rules

### Meta information (frontmatter / header)

- **date**: session date (YYYY-MM-DD)
- **session**: timestamp + topic slug (same as the filename)
- **skills**: list of skill names
- **scope**: which stretch of the session is being reflected on (e.g. "turns 3–7" or "the whole session")
- **status**: the document's overall status (open / confirmed / archived)

### Problem list (core)

One sub-block per problem, containing:

| Field | Requirement |
|-------|-------------|
| ID | `P1`, `P2`, … (so the confirmation section can reference them) |
| Symptom | one sentence saying what happened |
| Skill involved | the skill name |
| Linkage judgement | why it is relevant to this skill (which of the three steps it passed; see skill-linkage) |
| Six dimensions | Scenario / Root Cause / Impact / Ownership / Fix / Verify — one line of key points each |
| Suggestion | target skill file + change + type |
| Status | pending confirmation / confirmed / applied / rejected / not a skill defect |

**Hit the point**: keep the six dimensions to short sentences, not paragraphs; leave the detail to the maintainer reading the actual file.

### Summary

- **Common causes**: when multiple problems point at the same root cause, call that out as one item.
- **Priority ordering**: sort by Impact × Frequency; blocking + always-reproducing first.
- **Non-defects / observation items**: listed separately, never mixed into the improvement suggestions.

### Confirmation section (critical)

- List every improvement suggestion with "pending confirmation" status (table: ID / skill / file / suggestion / type).
- The user marks each row: ✅ approve the change / ❌ reject / 🔄 undecided.
- **Only after the user confirms** does the matching skill's maintenance workflow execute the change in the `skills/<name>/` source; lucas does not execute it.

## Quality standards (hit the point)

1. **Every problem is executable**: reading the suggestion is enough to start making the change, with no second round of analysis needed.
2. **No unrelated items**: problems unrelated to any skill are not mixed in (see skill-linkage).
3. **Honest status**: unconfirmed means "pending confirmation"; never presume consent.
4. **No overreach**: the document only contains suggestions — never phrasing like "already modified X".
5. **Traceable**: every suggestion can be traced back to a specific turn of the session (annotate the turn or quote it).

## Naming

`reflex_{YYYYMMDDHHmmss}_{topic-slug}.md`; the slug is lowercase hyphenated, ≤6 words.
