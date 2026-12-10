# Figure selection (note imgs/ only)

At most **2**: `figures.method`, `figures.result`. Paths are relative to the note's directory (e.g. `imgs/fig2_architecture.png`).

1. List `imgs/*` in the note directory and the body's `![](imgs/...)` references.
2. **method**: the file name contains `arch` / `architecture` / `method` / `pipeline` / `overview`, or it is the figure embedded in §2.1 of the note.
3. **result**: the file name contains `result` / `ablation` / `compare` / `benchmark`, or it is the main result figure in §3.1.
4. Still ambiguous: follow body reference order — method takes the first architecture figure, result takes the first experiment figure; if nothing qualifies, set the corresponding field to `null`.
5. **Never** call PDF figure extraction or paper2assets.
