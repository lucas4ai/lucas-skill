---
name: lucas-domain
description: >-
  Checks domain availability and advises on purchase: given a core name (person, brand, or
  product), batch-checks whether domains are already registered (registry RDAP plus DNS double
  verification), automatically retries other TLDs when a name is taken, recommends better
  candidates when all are taken, and outputs a markdown table with a top pick and purchase
  channels; it also checks the expiry of registered domains and gives ICP-filing qualification
  guidance. Use when the user mentions domain check, is this domain taken, domain availability,
  pick a domain, buy a domain, which TLD, or domain expiry.
metadata:
  version: "1.0.1"
  author: lucas
  user-invocable: true
  command_hint: "[core name or domain list, e.g. lucas, or lucas.page lucas.com]"
allowed-tools: Read Write Bash WebSearch WebFetch
---

# lucas-domain — domain availability checks and purchase advice

**Core idea: "can I register it" follows the registry's authoritative record (RDAP), not the impression a registrar's lookup page gives; "how much will it cost" follows the checkout page, not the first-year promo price. Every uncertain conclusion ships with a status label — never hand over a fake "definitely buyable".**

## Main flow

```
Confirm requirements → Generate candidates → Run the script → Complete the table → (all taken → recommend a new round) → Deliver
```

### 1. Confirm requirements

Restate in one sentence: core name `<name>`, positioning `<personal IP / product / studio>`, budget `<order of magnitude>`, route `<China ICP filing / overseas>`.

- Ask only what changes the direction: China route → the TLD must be on the MIIT approved list; overseas route → no restriction. Anything the check itself can answer, do not ask.

### 2. Generate candidates

10–20 per round: core name × TLD list (the TLD selection table in `references/domain-notes.md`) + variant rules (the "Recommendation rules" section of the same file).

### 3. Run the script

```bash
powershell -ExecutionPolicy Bypass -File <this skill directory>/scripts/check-domain.ps1 lucas.page lucas.com lucasai.dev
```

- Four verdicts: `AVAILABLE` (RDAP 404 + DNS NXDOMAIN, both proofs) / `REGISTERED` / `REVIEW` (pending recheck) / `UNKNOWN` (cannot decide); the script prints a markdown table.
- ⚠️ Handling REVIEW: rate limited → rerun later; no RDAP record but DNS has NS → the typical signal of a reserved or premium name, handle it per domain-notes.md; the .cn family goes through authoritative CNNIC whois (restricted classes are judged REVIEW); the remaining ccTLDs (no RDAP) have only DNS corroboration → phrase the result as requiring checkout verification.

### 4. Complete the table

For ✅ rows add: first-year estimate, renewal estimate, ICP-filing eligibility, one-line comment (estimates and filing eligibility per `references/domain-notes.md`; mark `(uncertain)` when not listed); for ❌ rows append the expiry date (the script already parses it) — expiry matters for domain monitoring and acquisition evaluation.

### 5. All taken → recommend a new round

Generate a new round of candidates per "Recommendation rules" in domain-notes.md and check again; if 2–3 rounds leave nothing usable → say so plainly and suggest relaxing the core name, never force a pick.

### 6. Deliver

- Table delivery: `| Domain | Verdict | First-year est. | Renewal est. | ICP filing | Comment |`;
- Name 1–2 top picks with the selection logic (pragmatic line / brand line / filing line, see domain-notes.md);
- Three purchase reminders: the checkout price is the final price (premium names only reveal themselves at checkout); the renewal price is the real cost; domestic registrars require real-name verification (suited to filing-eligible TLDs), while Cloudflare/Porkbun abroad are the better buy for .ai/.page and similar (foreign-currency card required).

## Hard rules

- Verdicts come only from the script output; never overrule them by impression. No RDAP record ≠ definitely buyable — always phrase it as requiring checkout verification.
- Never invent estimates or filing eligibility: take them from domain-notes.md, mark unlisted TLDs `(uncertain)`, and point to `domain.miit.gov.cn` for verification.
- One check per round: do not run the script concurrently or repeatedly; on a 429 rate limit, wait and rerun.
- Table first: the final delivery must be a table; the comment column carries one short sentence per row.

## Reference file index

| File | When to Read |
|------|-----------|
| `references/domain-notes.md` | Mandatory before generating candidates (TLD selection + variant word list); read it again when filling the estimate and filing columns and when recommending a new round |
| `scripts/check-domain.ps1` | Run it every round; domain arguments may be space- or comma-separated, and `-SkipDns` skips the DNS cross-check |

## Follow-up handoffs

- Once the domain is chosen and registered: start a new project with `/lucas-project-scaffold`, which can set up GitHub Pages CI/CD together with this domain;
- For a product site: `/lucas-product-site` binds this domain when deploying;
- The positioning the domain carries can feed `/lucas-command-query` as background input for requirement research.
