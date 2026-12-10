# MinerU Precision Parsing API reference

This skill calls the MinerU (https://mineru.net) precision parsing API v4 through `scripts/parse_pdf.py` to restore PDF / images / DOCX into structured Markdown.

## Token

- Environment variable **`MINERU_TOKEN`**; loaded automatically from the repo-root `.env` by `scripts/_env.py` (an already-exported shell value takes precedence)
- Apply: sign in at https://mineru.net → user center / API Token
- Request headers: `Authorization: Bearer <token>`, `Content-Type: application/json`

## Endpoints

| Purpose | Method + path |
|------|------------|
| Request batch upload URLs (local files) | `POST /api/v4/file-urls/batch` |
| Query batch task details (to get task_ids) | `GET /api/v4/extract/batch/{batch_id}` |
| Submit a URL parsing task | `POST /api/v4/extract/task` |
| Query a single task's state | `GET /api/v4/extract/task/{task_id}` |
| Download the result package | the task's `data.full_zip_url` (GET, streamed) |

## Two entry points

- **Local files**: `POST /file-urls/batch` (`{files:[{name,data_id}], model_version}`) to get signed URLs → upload with `PUT` (without Content-Type) → the system submits the parse automatically → `GET /extract/batch/{batch_id}` to collect each task_id → poll `wait_task` for each
- **URLs**: `POST /extract/task` (`{url, model_version}`) → take the task_id → poll `wait_task`

## model_version

- `vlm`: vision-language model (default). Better on complex layouts, formulas, tables, and scanned documents; slower and consumes more quota
- `auto`: classic pipeline. Faster; performs well on clean digital PDFs

## Task states

Poll `GET /extract/task/{task_id}` → `data.state`:

- `pending` / `running`: in progress (`extract_progress` reports `extracted_pages` / `total_pages`)
- `done`: finished; take `full_zip_url` and download the result zip
- `failed`: failed; inspect `err_msg`

## Result package structure

An unpacked zip typically contains:

- `*.md` — the main Markdown (layout restored, referencing `images/` by relative path)
- `images/` — extracted images (Figure / Table and so on)
- `layout_drawing.json` — layout coordinates
- `content_list.json` — ordered list of content blocks
- optionally `*.html` / `*.docx` / `*.tex`

`_find_files` in `parse_pdf.py` locates these artifacts automatically and writes them into `===RESULT===`.

## Limits and failure modes

- At most 50 local files per batch (`MAX_BATCH`)
- Default per-task polling timeout is 600s (adjustable with `--timeout`); large PDFs and scanned documents may take longer — raise it as needed
- `get_batch_task_ids` tolerates several field paths (`task_ids` / `task_id_list` / `task_list[].task_id`); if MinerU changes its response shape so nothing is found, it raises an error with a snippet of the raw response in the message — at that point update this section and the field paths in `wait_task`
- Common failures: expired token / exhausted quota (auth or quota errors), encrypted PDFs, unreachable URLs, and very messy layouts producing poor restoration quality
- Uploads use pre-signed URLs (`PUT`, without `Content-Type`); file names containing special characters can be renamed before uploading
