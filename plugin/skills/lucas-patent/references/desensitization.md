# Desensitization Requirements for the Final Text

The disclosure body must be **desensitized**: easy to circulate externally and for the agent to draft from, while keeping the technology implementable. Check together with `references/disclosure-checklist.md` before finalizing.

## Desensitization mapping table

| Type | Desensitization method | Example |
|------|----------|------|
| Business/industry | Abstract into a generic description | "XX 质检" ("XX quality inspection") → "多标签分类场景" ("a multi-label classification scenario") |
| Specific classifications | Replace with letter classes | "类别 1、类别 2" ("class 1, class 2") → "分类 A、分类 B、分类 C" ("category A, category B, category C") |
| Specific values | Ranges or example statements | "每日 5000 人" ("5,000 users per day") → "每日一定规模" ("a certain daily scale") |
| Company/product | No concrete names | Delete or replace with "某系统" ("a certain system"), "某平台" ("a certain platform") |
| Customer/project codenames | Must not appear | Replace with "某应用场景" ("a certain application scenario") |
| Personal names/staff IDs | The header contact may hold a "to be filled" placeholder | No real identities in the body |

## Desensitization check table (before finalizing)

| Check item | Requirement |
|--------|------|
| Business/industry names | Abstracted into generic descriptions |
| Specific classification labels | Replaced with A/B/C etc. |
| Specific values | Replaced with ranges or "preset value" / "typical value" phrasing |
| Company/product names | Deleted or replaced with "a certain system" |
| Internal paths/repository names | Must not appear in the body |

## Relation to source fidelity

- **convert / draft**: preserve the technical logic when extracting the solution from the source material; desensitize the business-sensitive identifiers **before delivering the final text**
- **Never** delete key technical steps or parameter relationships for the sake of desensitization; where needed, keep implementability with "preset threshold" (预设阈值) or "typical value range" (典型取值范围) phrasing
- When the user explicitly asks to keep a real name, confirm the authorization in the conversation before keeping it

## Body-delivery taboos

- **Forbidden**: meta-footnotes at the end of the disclosure such as skill-repository paths, example paths, "teaching example", "carries no legal commitment"
- The fixed disclaimer appears only in the **conversational note**, not in the `.md`/`.docx` body (unless the user explicitly asks)

## Desensitization when citing material

When scanning project documents, design drafts, or slide decks: record the cited path for internal verification, but use desensitized phrasing in the disclosure ("see the module division in a certain design document", 参见某设计文档中的模块划分), never internal file names or repository paths.
