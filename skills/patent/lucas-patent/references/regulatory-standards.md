# Patent Idea and Drafting Technical Standards (constraint baseline)

> This file is the skill's **hard constraint baseline**, derived from the Patent Law (2020 amendment), the Patent Examination Guidelines (2023 revision spirit), and CNIPA public business notices.  
> **Read this file before running review / draft / upgrade**; then verify the latest field requirements by **WebSearch** per `prompts/standards_lookup.md`.

---

## I. Patentability (idea-review constraints)

### 1.1 The statutory three requirements (Patent Law Article 22)

| Requirement | Constraint highlights | Source |
|------|----------|------|
| **Novelty (新颖性)** | Not prior art; no conflicting application | [Patent Law Article 22](https://www.cnipa.gov.cn/art/2020/11/23/art_97_155167.html) |
| **Inventive step (创造性)** | Invention: **prominent substantive features** + **notable progress** relative to the prior art | same; Examination Guidelines Part II Chapter 4 |
| **Practical applicability (实用性)** | Can be made or used, and produces a **positive effect** | same |

**Prior art (现有技术)**: technology **publicly available** before the filing date (or the priority date, if priority is claimed) (publications, public use, etc.).

**Inventive-step examination reference**: closest prior art → distinguishing features → the actually solved technical problem → whether obvious (the three-step method, 三步法).

### 1.2 Subject matter not patentable (Patent Law Article 25)

The following **must not** be advanced as patentable inventions for drafting (the review stage must flag them explicitly):

1. Scientific discoveries  
2. **Rules and methods of mental activities** (pure rules, pure algorithms, pure business methods without technical features)  
3. Methods of disease diagnosis and treatment  
4. Animal and plant varieties (production methods thereof excepted)  
5. Methods of nuclear transformation and substances obtained thereby  
6. Two-dimensional printed designs serving mainly as identification marks  

**Special rules for software/AI**: a claim whose features are, **apart from the subject-matter name, entirely** algorithmic or business-rule features → Article 25(2); if it **contains technical features as a whole** and solves a technical problem by technical means with a technical effect → it must not be excluded merely under Article 25, and is then examined for whether it is a technical solution (Examination Guidelines Part II Chapter 9).

### 1.3 Technical solution (Patent Law Article 2)

A technical solution is a collection of **technical means** applied to a **technical problem** that produces a **technical effect**. The idea review must verify:

- Whether concrete technical means exist (not pure mental rules)  
- Whether they solve a definable technical problem (not a purely commercial goal)  
- Whether a foreseeable technical effect results (verifiable, implementable)  

---

## II. Technical disclosure drafting constraints

The disclosure is an **internal technical description** supporting the agent's drafting of the application documents; its structure should let the agent understand and implement.

### 2.1 Recommended modules (matching the Guidelines' description structure)

| Module | Constraint |
|------|------|
| **Title** | Generic technical terms; concise yet comprehensive; **recommended ≤25 characters** |
| **Technical field** | The field of the invention and the specific field of direct application; broad first, then narrow |
| **Background** | Closest prior art + objective shortcomings; **centered on technical content**; cite sources / search leads |
| **Summary of the invention** | **Technical problem + technical solution + beneficial effects**, the three in one |
| **Brief description of drawings** | One sentence per figure when figures exist; utility models must have drawings |
| **Detailed embodiments** | Detailed enough to implement; embodiments and parameters where necessary |

### 2.2 CNIPA drafting reminders (2025)

- The core of the application documents is the **technical solution**; avoid irrelevant content (especially in the background and the drawings)  
- Background shortcomings must be **technical**; avoid political, economic, or cultural information not directly related to the technology  
- Description: **standard wording, clear sentences**; do not use "如权利要求……所述的……" ("the … described in claim …"); no commercial promotional language  

Source: CNIPA business reminder《进一步规范专利申请文件撰写要求》(Further Standardizing the Drafting Requirements of Patent Application Documents), 2025-04.

### 2.3 Additional red lines for this skill's disclosures

- Three-element loop: distinguishing point → technical problem → technical effect  
- 1.1 prior-art entries must carry **verifiable URLs** (after the novelty search)  
- Desensitize the final text: see `desensitization.md`  
- No paper tone; no fabricating technical features absent from the source material  

---

## III. Invention patent application drafting constraints

### 3.1 Description (Examination Guidelines Part II Chapter 2, 2.2)

**Components and order** (excluding the title):

1. Technical field  
2. Background (useful for understanding, searching, examination; background documents may be cited)  
3. Summary of the invention (technical problem, technical solution, beneficial effects)  
4. Brief description of drawings  
5. Detailed embodiments (preferred embodiments; described with reference to the drawings when present)

### 3.2 Claims (Examination Guidelines + association-standard summary)

**Form**:

- Sequential Arabic numbering; **never** prefix the number with "claim" (权利要求 / 权项)  
- **No drawings**; chemical and mathematical formulas are allowed; tables when necessary  
- **Each claim ends with exactly one period**; semicolons and commas in between  

**Substance**:

- Supported by the description; defining the protection scope clearly and briefly (Patent Law Article 26(4))  
- At least one independent claim  
- Independent claim: preamble + "**其特征在于**" ("characterized in that") + characterizing portion (method/system forms in `claims-rules.md`)

**Forbidden wording** (must not appear in claims unless the term has an unambiguous, field-accepted meaning):

`等` (and the like), `约` (about), `大约` (approximately), `可能` (may), `也许` (perhaps), `例如` (for example), `比如` (for instance), `优选` (preferred), `可以` (may), `不限于` (not limited to), `基本` (basically), `接近` (near), `左右` (or so), `必要时` (when necessary), `尤其是` (especially), `或类似物` (or the like), `某种程度上` (to some extent)

Plus: **trade names, trademarks, company names, product model numbers, commercial promotional language**

**Avoid absolutes**: `仅` (only), `所有` (all), `全部` (all), `必须` (must), `一定不` (definitely not), etc. (unless technically required)

Reference: T/CIPSA 0007-2024《专利申请文本撰写规范》5.3.1; where it conflicts with the Examination Guidelines, the Guidelines prevail.

### 3.3 Abstract of the description

- **No more than 300 characters**  
- The title is consistent with the request and the claims  
- Technical problem, key points of the solution, main effect  

---

## IV. Checklist for idea-review output

Before delivering the review mode, mark each item **compliant / risk / insufficient information**:

```
□ Does it fall into a Patent Law Article 25 excluded subject?
□ Does it possess the three technical-solution elements (means - problem - effect)?
□ Novelty: any obvious publication/product risk (combined with search)?
□ Inventive step: could the distinguishing features be seen as a routine combination or obvious?
□ Practical applicability: can it be made/used; any positive effect?
□ Sufficient disclosure: is the material enough to support the detailed embodiments?
□ Software/AI: does it contain the necessary technical features (not a pure algorithm/pure business rule)?
```

---

## V. Checklist for draft / upgrade output

```
□ Section structure complies with Section II / 3.1
□ The background contains no unrelated political or economic content
□ The summary of the invention is logically consistent with the claims (upgrade)
□ The claims have no banned words, punctuation, or reference-basis errors (upgrade)
□ The description contains no "如权利要求…所述" and no commercial promotion
□ The abstract is ≤300 characters (upgrade)
□ The title is identical throughout (upgrade)
```

---

## VI. Standards updates

The law and the Examination Guidelines are governed by CNIPA publications. In the following situations you **must** run the online verification per `prompts/standards_lookup.md`:

- New technical fields (AI, large models, gene editing, etc.)  
- The user asks about "the latest standards" / "the 2025 requirements"  
- The bundled standards conflict with a newly found CNIPA notice  

---

## Reference links

| Document | URL |
|------|-----|
| Patent Law (2020 amendment) | https://www.cnipa.gov.cn/art/2020/11/23/art_97_155167.html |
| Patent Examination Guidelines (description law) | https://www.kancloud.cn/veyip/patentguideline/1559980 |
| Patent Examination Guidelines (claims) | https://www.kancloud.cn/veyip/patentguideline/1559740 |
| CNIPA drafting-standards business reminder | https://cloud.tencent.com.cn/developer/news/2424724 (reprinted notice) |
| Computer-program invention examination | https://www.cypatent.com/cn/sczn2-9.htm |
| T/CIPSA 0007-2024 summary | https://ndls.org.cn/standard/detail/d23fd540bb321e9b05a45c0dddd652ee |
