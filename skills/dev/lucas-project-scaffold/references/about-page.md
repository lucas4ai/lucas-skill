# About page

## Whether to build one: offer options first

- **A — Skip it**: a single-page tool, or a landing page that already carries the information → recommended, saves maintenance
- **B — Short self-description**: one section or a small standalone page
- **C — Customized from a reference page**: the user supplies a reference page (link / screenshot)

## Short-form information structure (option B)

Order the information hierarchy like this, and cut wherever possible:

1. A positioning paragraph: what this is and who it is for (2-3 sentences, consistent with the README's first screen)
2. Feature list: 3-5 items, each starting with a verb
3. Author/team: name + one line
4. Contact / repository link
5. Version and last-updated date

Page skeleton (put it in `about.html` or the `/about` route; all styles go through tokens):

```html
<section class="about">
  <h1>About <Project Name></h1>
  <p class="about-intro">It is a <what it is> for <who it is for>, helping <users> <solve which problem>.</p>

  <h2>What it does</h2>
  <ul class="about-features">
    <li><feature 1, starting with a verb></li>
    <li><feature 2, starting with a verb></li>
  </ul>

  <h2>Author</h2>
  <p><Name> — <one-line introduction></p>

  <p class="about-links">
    <a href="<repo>">Source repository</a> · <a href="mailto:<email>>Contact us</a>
  </p>
  <p class="about-version">v0.1.0 · Updated <date></p>
</section>
```

```css
/* Style example: every value references a semantic token; no color values or magic numbers */
.about { max-width: 40rem; margin: 0 auto; padding: var(--space-8) var(--space-4); }
.about h1 { font-size: var(--text-xl); line-height: var(--leading-tight); }
.about h2 { font-size: var(--text-lg); margin-top: var(--space-8); }
.about-intro { color: var(--color-text-muted); }
.about-links a { color: var(--color-primary); }
```

## Working from a reference page (option C)

1. **Extract** four things from the reference page into the table below — do **not** copy color code, image assets, or copy text:

| Extract | What the reference page does | Map onto this project |
|---------|------------------------------|-----------------------|
| Layout skeleton | Top banner + two columns (body left, sidebar right) | Single centered column (this project has few pages; two columns are too heavy) |
| Information hierarchy | Team story first, features second | Reorder to features first, team second (tool projects lead with features) |
| Interaction pattern | Team card flips on hover | Simplify to a shadow change on hover (`--shadow-sm → --shadow-md`) |
| Section order | Avatar wall → mission → contact form | Drop avatars → mission → email link (no form) |

2. **Map the extraction onto this project's tokens and existing components**: colors, radii, fonts, spacing all come from this project's tokens; reuse components already in `components/`
3. When the reference page's style diverges sharply from this project's (dark glassmorphism versus a light, clean look, say) → confirm with the user before starting
4. Copyright care: borrow structure and patterns only; do not lift copyrighted assets or paragraph-long copy

## Acceptance checklist

- [ ] About-page information matches the README positioning, with no contradictory statements
- [ ] All colors/spacing/fonts come from tokens, with no hardcoded values (run the design-tokens hardcoded-value audit to confirm)
- [ ] Readable on mobile (single column, collapsible)
- [ ] Links work (repository / contact details are real and valid)
- [ ] The version number matches the current CHANGELOG version
