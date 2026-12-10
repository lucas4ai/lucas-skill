# lucas-paper-poster

Generates a **60x36 in** editable poster (`poster.pptx`) from a `lucas-paper-read` reading note.

## Dependencies

```bash
pip install python-pptx qrcode pillow playwright
# slack / html2pptx reuse the paper2poster that is already linked
```

## Example

```text
> /lucas-paper-poster outputs/lucas-paper-read/ocean-ocr/
```

Dry run of the scripts (when `poster_copy.json` already exists):

```bash
OUT=outputs/lucas-paper-poster/ocean-ocr
NOTE=outputs/lucas-paper-read/ocean-ocr
python3 skills/lucas-paper-poster/scripts/validate_copy.py $OUT/poster_copy.json --note-dir $NOTE
python3 skills/lucas-paper-poster/scripts/copy_figures.py --copy $OUT/poster_copy.json --note-dir $NOTE --outdir $OUT
python3 skills/lucas-paper-poster/scripts/make_qr.py --copy $OUT/poster_copy.json --outdir $OUT
python3 skills/lucas-paper-poster/scripts/fill_html.py --copy $OUT/poster_copy.json --outdir $OUT
python3 skills/lucas-paper-poster/scripts/run_slack_gate.py $OUT/poster.html
python3 skills/lucas-paper-poster/scripts/export_pptx.py --html $OUT/poster.html --out $OUT/poster.pptx
```
