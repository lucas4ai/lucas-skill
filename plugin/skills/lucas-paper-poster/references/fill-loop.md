# Fill gate (at most 3 rounds)

After `fill_html.py` has written `poster.html`:

1. Run `scripts/run_slack_gate.py <outdir>/poster.html` (it calls paper2poster's `check_poster.py slack --strict --with-polish --canvas 60x36in`).
2. **exit 0**: every section is `FULL` (fullRatio 0.90–1.00) and there is no polish hard failure → go on to `export_pptx.py`.
3. **Non-zero**: edit `poster.html` following the report's `EDIT TARGETS` / `needPx` (add or drop bullets, nudge font size and spacing, adjust figure `max-height`), then rerun the gate.
4. Total gate runs **≤ 3**. If the third run still fails → **export the pptx anyway**, and at delivery note that FULL was not reached together with the last verdict summary.

Do not restart a long staged-fill that exceeds 3 rounds; do not fabricate numbers to reach FULL.
