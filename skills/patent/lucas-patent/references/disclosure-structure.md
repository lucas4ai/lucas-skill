# Disclosure Section Structure

Aligned with `assets/default-disclosure-template.md`; the user's template takes precedence.

```
1. Notes
2. I. Background and Prior Art
   - 1.1 Prior art (classification + URL + digested summary)
   - 1.2 Shortcomings of the prior art
3. II. Technical Problem to Be Solved by This Invention
4. III. Detailed Description of the Technical Solution
   - 3.1 Background
   - 3.2 System block diagram (mermaid)
   - 3.3 Module function description
   - 3.4 System flow (mermaid)
   - 3.4.1 Symbols and formulas (as needed)
   - 3.5 Key technical parameter table
5. IV. Advantages over the Prior Art
6. V. Technical Key Points and Points to Be Protected
7. VI. Others (embodiments, effects, related applications)
```

## 1.1 hard requirements

- Classify by **technical direction**, not a pile of citations
- Each entry: identifier, key points, scenario, limitations, a **verifiable URL**
- When the CNIPA `abstract` is non-empty, the digested summary must be consistent with it (rewritten after digestion)

## Language

- Objective statements: "为……，本方案……" ("to achieve …, this solution …"), "其中，……表示……" ("where … denotes …")
- Avoid: "并不只是……而是……" ("not merely … but rather …"), paper style, thesis-defense style
- Keep terminology consistent throughout; on first occurrence of an English term, write `中文（English Name, Abbr）` (Chinese term followed by the English name and abbreviation in parentheses)

## Formulas

- Introducing sentence → formula → "其中，……表示……" ("where … denotes …")
- The "symbol" column of the 3.5 parameter table uses the same forms as 3.4.1

## Document header

```markdown
# 技术交底书
**案件名称**：……
**技术联系人**：……
**专利类型**：发明
```

(# Technical Disclosure; Case name; Technical contact; Patent type: invention)

## Naming and delivery

Full rules are in **`references/delivery-naming.md`**: `{case-name}_{YYYYMMDDHHmmss}.md` / `.docx`; every delivery is dual-format and timestamped, and default overwriting is forbidden.
