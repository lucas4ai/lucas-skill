---
name: lucas-kunpeng-publish
description: Audits and improves technical drafts against the Kunpeng community publishing requirements — five hard requirements (no external links, no images, professionally rigorous wording, includes hands-on operations with code + commands + steps, tutorials show real application) plus the AI-trace and originality red lines; produces a review report + improved draft + human todo list. The improvement path is "make it real" (hands-on verification, real data, human rewriting), never disguise. Use when the user mentions kunpeng publish, submitting to the Kunpeng community, pre-submission compliance check, audit my article before publishing.
metadata:
  version: "1.1.1"
  author: lucas
  command_hint: "[draft file path / pasted draft text / directory of a draft series]"
---

# lucas-kunpeng-publish — Kunpeng Community Submission Compliance Audit and Improvement

Take one technical draft (or a series of drafts) as input → run a six-dimension audit against the Kunpeng community publishing requirements → deliver a review report and an improved draft. The number-one reason articles get taken down is AI traces, and the correct fix for AI traces is to make the content real: hands-on verification, real data, human rewriting — never disguise.

## Red-line principles

- **No detection evasion**: do not help the user "lower the AI detection rate" or "bypass platform review"; only make changes that leave the content authentic, credible, and publishable under the author's own name. When the user asks "how do I pass AI detection", answer honestly: the only legitimate path is hands-on verification + your own data and screenshots + rewriting in your own words
- **Never touch the facts**: never fabricate measured data, run results, or version numbers; mark unverified technical claims `(uncertain)` and list them in the human todo list
- **Traceable changes**: the revised draft preserves the original meaning and information structure; reference sources only grow, never shrink; technical fixes (wrong commands, wrong APIs) must be reported one by one
- **The official wording is authoritative**: the Kunpeng community Content Publishing Guidelines page (see `references/publish-requirements.md`) is JS-rendered, so AI cannot fetch its body text — before every audit, remind the user to manually verify the latest wording; the requirement summary in this skill serves only as a baseline

## Main workflow

1. **Read and locate the draft**: what the input is (single article / series), the genre (tutorial / hands-on practice / case study / contest submission), the target column (community blog / case zone / campaign); establish the draft's origin (AI-generated / human-written / mixed) by asking honestly or inferring from the evidence
2. **Six-dimension audit** (→ `references/audit-checklist.md`): external links (requirement: zero), images (requirement: zero), professionally rigorous wording, hands-on completeness (code + commands + steps), real application, and AI traces and originality — the first five dimensions map to the five Kunpeng publishing requirements, the sixth is the ecosystem takedown red line
3. **Review report**: an issue-list table (dimension / location / problem / severity / owner), each issue assigned to "AI can fix" or "must be human"
4. **Execute the AI-fixable items** (→ `references/revision-playbook.md`): de-template the wording, title / abstract / tags, structure and hierarchy, strengthen the Kunpeng connection, technical code fixes; **before writing the revised draft back, lay the "must be human" list in front of the user for confirmation**
5. **Deliver**: review report + revised draft + human todo list (hands-on verification, real screenshots, passages to be rewritten in the author's own voice)

## Outputs and where they land

- Review report: `<original-dir>/<original-filename>.audit.md` (single article), or one consolidated report for a series
- Revised draft: by default **written back in place** (consistent with the lucas-tech-writing series convention); when the user asks to keep the original, write `<original-filename>.revised.md` instead
- The human todo list is merged into the final section of the review report, one checkable item per line

## Reference file index

| File | When to Read |
|------|--------------|
| `references/publish-requirements.md` | Before auditing any draft: the authoritative wording of the five Kunpeng publishing requirements, the Huawei Cloud ecosystem takedown red lines, and the case-submission channel |
| `references/audit-checklist.md` | While running the audit: the six-dimension checklist, the AI-trace signal list, and the trace-density grading scale |
| `references/revision-playbook.md` | While writing the report and revising the draft: the AI-fixable vs must-be-human boundary, the deliverable templates, and the response to use when the user asks about "passing detection" |
