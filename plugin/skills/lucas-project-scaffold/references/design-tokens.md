# Design tokens — unified specification

Goal: make "change one value = applies globally" real and **eliminate magic numbers**. Colors, fonts, spacing, radii, and shadows all converge into the single tokens file; components consume only semantic tokens and never hardcode values. Source: the MDN CSS Custom Properties standard usage.

## The single source file

- Pure static / no-build projects: `styles/tokens.css`
- Vite / framework projects: `src/styles/tokens.css`
- **Copy `assets/tokens-starter.css` directly as the starting point** (it already has the base palette → semantic tier, fonts, spacing scale, radii/shadows/z-index/motion, dark theme overrides, and a minimal reset), then just adapt the base palette to the brand
- Every component stylesheet pulls this file in via `@import` / build config; **no component file may introduce a new color, font-size, or spacing literal**

## The two tiers (why they are split this way)

- **Base palette tier** (`--indigo-600` etc.): the only place hex values may appear; rebranding only touches here
- **Semantic tier** (`--color-primary`, `--color-bg`, `--color-text-muted`…): components reference only this tier; names describe **purpose**, not color (use `--color-danger`, not `--color-red`) — so a brand-color change touches zero components
- Dark theme overrides only semantic variables (`[data-theme="dark"]`), and components never need to know — the most direct payoff of the split

## Usage in components

```css
.card {
  background: var(--color-surface);
  color: var(--color-text);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  padding: var(--space-4) var(--space-6);
  box-shadow: var(--shadow-sm);
  transition: box-shadow var(--transition-fast);
}

.card:hover { box-shadow: var(--shadow-md); }
```

A fallback value is allowed (rare; mainly to prevent bare styling inside third-party containers): `var(--color-bg, #fff)`.

## Coexisting with Tailwind (when the team insists on Tailwind)

Never maintain two color systems: CSS variables stay the single source, and Tailwind only references them.

```ts
// Tailwind v3: tailwind.config.ts
export default {
  theme: {
    extend: {
      colors: {
        primary: "var(--color-primary)",
        bg: "var(--color-bg)",
        surface: "var(--color-surface)",
      },
      borderRadius: { md: "var(--radius-md)" },
    },
  },
};
```

```css
/* Tailwind v4: map via @theme in the entry css */
@theme {
  --color-primary: var(--color-primary);
  --color-surface: var(--color-surface);
}
```

This way `class="bg-primary"` still resolves to the tokens, and dark-mode switching still only touches the semantic tier.

## Hardcoded-value audit (run after style changes, before committing)

```bash
# Hex colors inside components (tokens file itself excluded)
grep -rnE "#[0-9a-fA-F]{3,8}\b" src --include="*.vue" --include="*.tsx" --include="*.ts" --include="*.jsx" | grep -v tokens.css

# px font sizes inside components (font sizes should go through --text-*)
grep -rnE "font-size:\s*[0-9]+px" src --include="*.vue" --include="*.tsx" | grep -v tokens.css

# Spacing magic numbers (padding/margin with non-var px; anything off the 4px grid counts)
grep -rnE "(padding|margin)[^:]*:\s*[0-9]+px" src --include="*.vue" --include="*.tsx" | grep -v tokens.css
```

Any output → convert it to the matching token on the spot or alert the user; put these greps into the agent file's change checklist.

## Naming conventions

- `--color-<semantic>`: `--color-primary`, `--color-bg`, `--color-text-muted`
- `--text-<size>`, `--font-<family>`, `--space-<number>`, `--radius-<size>`, `--shadow-<level>`, `--z-<level>`, `--transition-<speed>`
- Before adding a token, check whether a semantically close one exists (e.g. wanting a "muted text color" when `--color-text-muted` is already there) — avoid synonym-token bloat

## Change rules (write into the agent file)

1. Changing visuals → first check whether the tokens file already has a matching variable; if not, add it to the tokens file, then reference it in the component.
2. Changing a token's value → grep the variable name globally to map its reference surface, assess the impact, and review it together (changing `--color-primary` affects every button/link/highlight).
3. Writing `#hex`, px font sizes, or magic spacing inside components is forbidden; fix it on sight.
4. Run the hardcoded-value audit above before committing; its output should be empty.
