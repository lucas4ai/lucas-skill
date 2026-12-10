# scripts/ — tool usage notes

## cnipa_epub_search.py

Searches the CNIPA publication and announcement gazette (epub.cnipa.gov.cn); stdout emits `EPUB_HITS_JSON:`.

```bash
pip install -r requirements-cnipa.txt
python -m playwright install chromium
python3 cnipa_epub_search.py <search-term-block>
```

The Agent must pass **one term block per run**, call multiple times, and merge the results itself. Details in `prompts/search.md`.

## docx_to_md.py

Word → Markdown (with images extracted into `{name}_media/`).

```bash
pip install mammoth  # or pip install -r ../requirements.txt
python3 docx_to_md.py --input in.docx --output out/in.md
```

## md_to_docx.py

Markdown → Word (A4-friendly headings and paragraphs).

```bash
pip install python-docx
python3 md_to_docx.py --input in.md --output out.docx --base-dir .
```

Prefer calling it through `../scripts/render_disclosure_docx.py`.

## iteration_dialog_log.py

After each merger / correction delivery, appends `交底书修订对话记录.md` (the disclosure revision dialog log) in the case directory.

```bash
python3 iteration_dialog_log.py --case-dir outputs/<case> --kind merge \
  --user "<summary of the user's instructions>" \
  --summary "<merge summary excerpt>" \
  --artifacts "<case-name>_20260703180530.md,<case-name>_20260703180530.docx"
```

`--kind correct` is for correction iterations. See `prompts/iteration_context.md`.

## Source

`cnipa_*`, `md_to_docx`, `docx_to_md`, and `iteration_dialog_log.py` are adapted from [patent-disclosure-skill](https://github.com/handsomestWei/patent-disclosure-skill) (MIT).
