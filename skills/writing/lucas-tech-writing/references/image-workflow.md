# image-workflow — image fetching, watermark grading, and credits

A blog must have images. Take most images from **the source documents** (architecture diagrams / flowcharts / result screenshots / UI captures); for the cover, use the sibling skill's fetch_cover.py (a stock image pool, so no watermark problem). Image handling has three gates: **download → inspect each one → watermark grading**.

## 1. Image candidate list

Record candidates while digesting (see `research-workflow.md`), noting for each:

- The image URL and the source document it sits in
- One line on the content ("overall architecture diagram", "sequence diagram for one module", "benchmark comparison bar chart")
- The knowledge block it might serve
- A first-pass watermark read (present / absent / to be checked)

## 2. Selection principles

- **Embed according to narrative need**: only embed when the image saves three lines of prose or lets a newcomer see it at a glance — not one image per source, and never padding
- Count: 2–6 in the body plus 1 cover; a body with zero images usually means the selection was lazy (architecture / flow topics always deserve a figure)
- If the source docs have no suitable image and the narrative genuinely needs one (a flow, say) → draw it yourself with mermaid; **do not** embed a watermarked image just to fill the hole

## 3. Download (the script is mandatory)

Write the candidate list as a manifest JSON:

```json
[
  {"url": "https://example.com/arch.png", "name": "01-arch", "source": "https://example.com/docs/architecture", "note": "overall architecture diagram"}
]
```

Run:

```bash
python3 "$IMGFETCH" --manifest imgs-manifest.json --output-dir outputs/lucas-tech-writing/<slug>/imgs
```

(`$IMGFETCH` = this skill's `scripts/fetch_images.py`, see the path conventions in SKILL.md.)

The script handles format sniffing (png/jpg/gif/webp/bmp/svg), size validation, content-hash de-duplication, and filename collision avoidance. Read `===RESULT===` for each image's saved path; report failed items honestly instead of skipping them silently.

## 4. Inspect each image

`Read` every downloaded image and confirm three things:

1. **Content match**: the image matches the knowledge block it will serve (wrong downloads and mismatched images are dropped)
2. **Legible**: drop thumbnails, blurry images, and images whose text is too small to read
3. **Watermark check**: look carefully at the four corners, the bottom, and any semi-transparent area in the centre

> SVG cannot be inspected with Read — its watermark cannot be checked, so drop it by default; if one is truly needed (say an official docs SVG diagram confirmed to have no watermark layer), say so in the delivery notes.

## 5. Watermark grading (the core rule)

| Case | Handling |
|------|------|
| No visible watermark | Use it as is, credit the source in the caption (see §6) |
| Watermarked, and a clean replacement exists | **Drop it and swap**: a clean image on the same subject from another source, or a mermaid drawing |
| Watermarked, but the image is scarce and genuinely necessary | Keep it as is + mark the source and watermark **prominently** in the caption |
| Stock-library watermarks (Shutterstock / Visual China Group style) | Never use — copyright risk; if no replacement exists, prefer no image |
| Screenshot with a QR code or promo strip at the bottom of a WeChat public-account post | Cropping the promo strip out is not acceptable (that is editing the image); drop the whole image or swap it |

**Red line: never crop, scrub, or cover a watermark.** A watermark is provenance and rights information; removing it falsifies the source. If you need the image, use it openly with the watermark and a credit — or do not use it.

Where watermarks concentrate: images from WeChat public-account articles (a "scan with WeChat" badge in the bottom-right corner, or the account name watermarked), CSDN / Juejin screenshots (a username watermark in a corner), and AI-generated images (a generator watermark in a corner).

## 6. Credit format

Every embedded image needs both alt text and a caption (**writing only a text path is strictly forbidden**):

```markdown
![XX overall architecture](imgs/01-arch.png)

> Figure: the overall architecture of XX; data flows top-down through three modules (source: [official docs · Architecture](URL))
```

- For a watermarked image kept as is, add one sentence to the caption: `(the original carries the source site's watermark; the source is noted here)`
- For a mermaid drawing, write `(drawn by the author)` in the caption; do not pass it off as a source image
- The cover (a stock image from fetch_cover.py) gets no caption; record `cover_source` in the frontmatter
