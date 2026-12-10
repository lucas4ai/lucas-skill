# revision-playbook — Revision Execution and Delivery

## 1. AI-fixable vs must-be-human (the boundary)

### AI-fixable (executed by AI, changes reported one by one)

- **Remove external links (body only)**: convert every URL / markdown link in the body to a text attribution (document name · version/section); in the body's references section keep the entries and drop the URLs; leave frontmatter `sources` untouched (kept as the URL ledger); report every replacement with a before/after mapping
- **Delete images**: remove all images and captions, and repoint the surrounding references to text descriptions; re-express architecture / flow content with text hierarchy + tables
- **Make the wording rigorous**: rewrite colloquialisms / metaphors / jokes / absolutes as declarative statements one by one (note: this is still AI rewriting and **does not change** the draft's overall AI-generated nature — never present it as a way to "remove AI traces")
- **Add hands-on operations**: based on existing content in the article, add code blocks, executable commands, and step-by-step operations (limited to well-grounded content; newly written commands / code get marked `(uncertain)` and a hands-on todo)
- **Add real application**: append an application-scenario section at the close (scenario, parameters, effect); mark parts beyond the verified scope `(uncertain)`
- **Title / abstract / tags**: offer 2–3 title candidates for the user to choose from; abstract ≤200 chars; 2–5 tags
- Technical code fixes: fix wrong APIs / commands, report one by one; source completion (text attributions, sources only grow, never shrink)

### Must be human (listed as a todo list handed to the user; AI does not do it for them)

- **Hands-on verification**: run every command / code block in a Kunpeng environment; verify or delete each `(uncertain)` claim; measured data (performance figures, command output) is pasted in **as text** by the author
- **Key passages rewritten in the author's own voice**: for drafts with medium / high trace density, the author rewrites the body in their own expression (AI may assist with a per-paragraph point outline, never ghostwrite)
- **Authorization confirmation**: permission and attribution for quoted content / translations; reposting declarations
- **Byline and originality declaration**: author byline; tick the platform's originality declaration only after confirming the feature

## 2. Deliverable formats

### Review report (`<original-filename>.audit.md`)

```markdown
# Compliance review report: <draft name>
- Review date / draft origin (AI-generated / human-written / mixed) / trace-density grade
## Five-requirement check table
| Requirement | Verdict | Location / Notes |
|-------------|---------|------------------|
## Issue list
| # | Dimension | Location | Problem | Severity | Owner |
|---|-----------|----------|---------|----------|-------|
## Items already fixed by AI (recorded after the revised draft is written back)
## Human todo list (checkable)
- [ ] ...
## Publication-risk conclusion
One sentence: publishable / publishable after revision / publishable only after human rewriting
```

### Revised draft

- By default written back in place; the report's "items already fixed by AI" section is traceable one by one
- Report and revised draft are delivered **together**; at the publication-risk conclusion, quote the trace-density grade honestly

## 3. Boundaries and response wording

- When the user asks "how to pass AI detection / how to lower the detection rate": state honestly that this skill does not do detection evasion; the platform's rules target "obvious AI traces, incoherent sentences, wrong code, unverified content" — once the content is made real (hands-on verification + your own data + rewriting in your own words), "passing detection" is an outcome, not a goal
- When the user asks to fabricate measured data / fake run results: refuse, explaining that this is a takedown red line and violates this skill's factual red line
- High trace density + the user has no hands-on environment: honestly advise "hold off on submitting" and list the minimal viable path (which passages must be tested by the author, which figures must be collected from real runs)
