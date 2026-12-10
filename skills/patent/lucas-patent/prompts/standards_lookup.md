# Online Standards Lookup (standards_lookup)

## Purpose

This skill's idea review and text drafting must treat **the current patent law and examination standards as hard constraints**. Besides reading `${SKILL_DIR}/references/regulatory-standards.md`, at the nodes below **WebSearch** to supplement/verify the latest requirements, and carry the findings into the subsequent output.

**Principle**: when standards conflict, **official law and CNIPA-published documents** outrank industry articles; when no authoritative source can be found, flag "standards basis insufficient" (规范依据不足) and act conservatively.

---

## Mandatory lookup nodes

| Mode | When to search | Minimum search action |
|------|----------|--------------|
| **review** | Before starting the assessment | Search "专利法 第二十五条 + 用户技术领域" (Patent Law Article 25 + user's technical field); for software/AI also "专利审查指南 计算机程序" (Examination Guidelines, computer programs) |
| **convert** | When the material involves algorithms, business methods, medical, or biological subject matter | Search the corresponding field's Examination Guidelines chapter |
| **draft** | Before first drafting the disclosure | Search "技术交底书 撰写规范" + "国知局 专利申请文件 撰写要求" (disclosure drafting standards + CNIPA application-document drafting requirements) |
| **upgrade** | Before generating claims/description | Search "权利要求书 撰写规范 专利审查指南" + "T/CIPSA 0007 权利要求" (claims drafting standards per the Examination Guidelines + the T/CIPSA 0007 claims standard) |
| **search** | When the novelty conclusion touches an inventive-step judgment | Optional: "创造性 三步法 专利审查指南" (inventive step, three-step method, Examination Guidelines) |

**No need to re-run everything every time**: if the same field was already searched this session and the user has not switched fields, cite the session's existing search summary.

---

## Recommended query templates

### Patentability / idea review

```
专利法 第二十二条 新颖性 创造性 实用性 site:cnipa.gov.cn OR site:gov.cn
专利法 第二十五条 不授予专利权 [技术领域关键词]
专利审查指南 涉及计算机程序 发明专利 [若含软件/AI]
```

### Disclosure drafting

```
技术交底书 撰写 背景技术 发明内容 实施例
国知局 规范 专利申请文件 撰写要求 2024 OR 2025
专利审查指南 说明书 撰写方式和顺序
```

### Claims / application

```
专利审查指南  makes 权利要求书 清楚 简要
权利要求 禁止 约 等 优选 其特征在于
专利申请文本撰写规范 T/CIPSA 0007 权利要求
```

### Field-specific (as needed)

| Field | Additional query |
|------|------------|
| Software/AI | `专利审查指南 计算机程序 技术特征 算法` (Examination Guidelines, computer programs, technical features, algorithms) |
| Medical | `专利法 第二十五条 诊断治疗方法` (Patent Law Article 25, diagnosis and treatment methods) |
| Biological | `专利审查指南 生物材料 序列表` (Examination Guidelines, biological material, sequence listing) |
| Business methods | `智力活动规则 商业方法 技术特征` (rules of mental activities, business methods, technical features) |

---

## Handling search results

1. **Record**: internal notes carry the source title, URL, and the 1–3 hard constraints relevant to this case
2. **Map**: write the constraints into the current task's checklist (review report / disclosure / claims)
3. **Conflicts**: official law > association standards > self-media; when it cannot be confirmed, do not relax the drafting red lines
4. **Delivery**: review/upgrade may attach a "standards-basis summary" (URL list) at the end of the report; the disclosure body carries no URLs

---

## Relation to the bundled references

| File | Role |
|------|------|
| `references/regulatory-standards.md` | Offline baseline constraints (law-text summaries + drafting red lines) |
| This prompt + WebSearch | Verify updates, field-specific items, new CNIPA business notices |

**Execution order**: `Read regulatory-standards.md` → WebSearch per the table above → then enter the review/convert/draft/upgrade main flow.

---

## Authoritative-source priority

1. [CNIPA (国家知识产权局)](https://www.cnipa.gov.cn/) — law, Examination Guidelines, business notices
2. Patent Law of the People's Republic of China (2020 amendment) and its Implementing Regulations
3. Patent Examination Guidelines (2023 revision and later published versions)
4. Association standards such as T/CIPSA 0007-2024《专利申请文本撰写规范》 (Patent Application Text Drafting Specification); where inconsistent with the Examination Guidelines, the Guidelines prevail
5. Public reprints of the Examination Guidelines (Kancloud, professional sites) — auxiliary reference only

---

## Prohibited

- Concluding "compliant with the Patent Law" without having searched or read the bundled standards
- Treating self-media opinions as statutory requirements
- Using search results to invent laws or examination standards that do not exist
