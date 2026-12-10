# Step 4: Record — Write the Reflex Archive

Execute after **Read**ing `references/template-guide.md` and `assets/reflex-template.md`.

## Goal

Write the intake + analyze results into `./outputs/lucas/` following the template — one document per session.

## Steps

1. **Determine the file**:
   - New session → copy `assets/reflex-template.md` to `./outputs/lucas/reflex_{YYYYMMDDHHmmss}_{slug}.md`
   - Appending within the same session → **edit** the existing reflex document: append to the problem list, update the summary and confirmation section
2. **Fill it in**: fill section by section per `template-guide.md`; set every improvement suggestion's status to "pending confirmation"
3. **Quality self-check** (against `template-guide.md` §Quality standards):
   - Does every problem land on skill + component + change?
   - Did any skill-unrelated problem slip in? (if so, delete it)
   - Does the confirmation section list every pending-confirmation item?
4. **No-overreach recheck**: confirm this run wrote only under `./outputs/lucas/**` and did **not** touch `skills/**` or `docs/**`

## Naming and paths

- Directory: `./outputs/lucas/` (gitignored, same level as the `lucas-paper-search` output)
- File: `reflex_{YYYYMMDDHHmmss}_{topic-slug}.md`
- Slug: lowercase, hyphens, keywords of the main problem, ≤6 words

## Delivery

Follow `lucas-paper-search`: write to disk + inline display, done in one pass.

1. **Write to disk**: write the reflex to `./outputs/lucas/reflex_{ts}_{slug}.md`
2. **Inline display**: return the complete reflex (problem list + summary + confirmation section) inline, uncollapsed and untruncated
3. **Declaration**: "No skill source was modified; the suggestions below need your confirmation, after which the matching skill's maintenance workflow executes the change in the `skills/<name>/` source."

## Prohibitions

- ❌ `Edit`/`Write` to `skills/**`
- ❌ Writing to `docs/**` (reflex is not committed; it lands in `./outputs/lucas/`)
- ❌ Presuming consent on the user's behalf inside the reflex document — status is always "pending confirmation"
- ❌ Writing skill-unrelated problems into the archive
