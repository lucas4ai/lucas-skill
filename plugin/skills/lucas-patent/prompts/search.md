# Novelty Search and Prior-Art Comparison (search)

## When it must run

Before the disclosure's **1.1 prior art** is finalized; also run it after the idea review when the user is concerned about duplication risk.

## Search channels (CNIPA first, then fall back)

### A. China Patent Publication and Announcement Gazette (preferred)

1. **Site**: http://epub.cnipa.gov.cn/ (only `epub.cnipa.gov.cn`)
2. **Tool**: `python3 ${SKILL_DIR}/scripts/cnipa_epub_search.py {term-block}`
3. **Search terms (mandatory before generating the command)**

   - Distill **2–8 relevant semantic blocks** from this case's solution (terms, noun phrases, noun-verb combinations)
   - **Never** pass a long Chinese sentence as the only argument
   - **One term block per Bash call**; 2–8 blocks correspond to 2–8 independent calls
   - The Agent merges `EPUB_HITS_JSON` by `pub_number` on its own

   Example:

   ```bash
   python3 ${SKILL_DIR}/scripts/cnipa_epub_search.py 知识库
   python3 ${SKILL_DIR}/scripts/cnipa_epub_search.py 检索增强
   python3 ${SKILL_DIR}/scripts/cnipa_epub_search.py 大语言模型
   ```

4. **Dependencies** (optional):

   ```bash
   pip install -r ${SKILL_DIR}/scripts/requirements-cnipa.txt
   python -m playwright install chromium
   ```

5. **Parsing**: stdout carries exactly one line `EPUB_HITS_JSON:` + a JSON array; deduplicate and merge by `pub_number`

6. **`abstract` must be used**: for every non-empty `abstract`, first understand it, then write a digested summary into the novelty notes and 1.1; never guess from the title alone; never paste long excerpts of the official abstract verbatim

7. **Fallback**: command failure, timeout, no Playwright, or an empty array → go to B

### B. WebSearch / Google Patents (fallback)

- Google Patents: `https://patents.google.com/patent/CN…/en`
- Google Scholar: supplementary academic sources
- Every record must carry a **verifiable URL**; fabrication is forbidden

## Analysis requirements

For each highly relevant prior-art item, record:

- Patent number / literature identifier
- Key points of the technical solution (consistent with the CNIPA abstract)
- Application scenario
- Limitations
- Public source URL

## Comparison with this case

Output a **《查新与区别分析》** (novelty and distinction analysis):

- The 1–3 closest prior-art items
- The distinguishing features of this case
- **Preliminary** duplication/novelty risk (high / medium / low + reasoning)
- The points recommended for writing into disclosure 1.1 / 1.2 / Chapter 4

## Writing into the disclosure

Novelty conclusions must be written into **Chapter 1, 1.1** (classification + URL + digested summary) and the **distinction discussion** (echoed in Chapters 4 and 5).
