# Idea Patentability Review (review)

## Before executing (mandatory)

1. **`Read`** `${SKILL_DIR}/references/regulatory-standards.md`
2. **`Read`** `${SKILL_DIR}/prompts/standards_lookup.md` and **WebSearch** (at minimum: Patent Law Article 25 + the user's technical field; for software/AI additionally the examination rules on computer programs)
3. **`Read`** `${SKILL_DIR}/references/patentability-criteria.md`

## Input

- The user's idea description, scheme summary, prototype notes, or paths to existing material
- Optional: target country/region (default: Chinese invention patent)

## Output structure

Deliver to the user a **Preliminary Patentability Assessment Report** (Markdown) containing:

### 1. Scheme summary

Restate the user's scheme in 3–5 sentences (add no technical detail the user did not state).

### 2. Subject-matter eligibility first pass

- Whether the idea falls into a category excluded by the Patent Law (scientific discoveries, rules of mental activities, methods of disease diagnosis/treatment as purely presented, etc.)
- Recommended protection form: method / system / apparatus / storage medium / combination

### 3. Three-element loop

| Dimension | Content |
|------|------|
| Distinguishing point | The differing steps or structure compared with conventional practice |
| Technical problem | The problem that difference targets |
| Technical effect | The foreseeable technical effect (avoid purely commercial effects) |

If any element cannot be distilled from the material, list it as **"pending user input"** with a concrete question.

### 4. Novelty / inventive step / sufficient disclosure, first pass

For each: **preliminary conclusion** (high / medium / low risk, or insufficient information) + **reasoning** + **recommended supplementary material**.

Do not issue legal conclusions; state explicitly that "a patent agent must confirm this against a search report" (需代理师结合检索报告确认).

### 6. Standards-basis summary

List the **authoritative source URLs** (1–5) adopted by this round of WebSearch plus a summary of the hard constraints relevant to this case.

### 7. Novelty-search suggestion

List 3–6 suggested search term blocks; if the user agrees, move to **`prompts/search.md`** to run the novelty search.

### 8. Overall recommendation

- **Recommend filing** / **recommend supplementing then reassessing** / **recommend not filing (state the reason)**
- Next step: proceed to convert / search / draft, etc.

## Prohibited

- Do not fabricate implementation details the user did not provide in order to "boost" patentability
- Do not output formal legal opinions or grant-probability percentages
