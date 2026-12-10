# Logo drawing guide

Generate an **inline SVG** with no dependency on external image services. The goal is "simple, single-color that inverts cleanly, recognizable at small sizes" — not an intricate illustration.

## Steps

1. **Pick the image**: take the project name's initial, or a core graphic metaphor (Radar→concentric circles, Notes→bookmark, Dash→color block grid, Flow→polyline)
2. **Set the color**: take the primary color from the project's design tokens (the value behind `--color-primary`, say); if tokens do not exist yet, pick a theme color first and write it into tokens at the same time
3. **Choose directions**: give the user 2-3 directions (option format: "direction name + one line on the visual effect + one line on the cost"):
   - Monogram: fastest and safest; stays crisp at small sizes
   - Abstract mark: strong brand feel, but the abstraction needs the user's buy-in
   - Combination mark (mark + name): most informative, but takes header width
4. **Save it**: store as `assets/logo.svg` and reference it at the top of the README; `viewBox="0 0 512 512"` is recommended
5. **Companion asset**: generate a 32×32 favicon in the same color family (`public/favicon.svg`, or `assets/favicon.svg` for static sites), and add this to the entry HTML `<head>`:
   `<link rel="icon" type="image/svg+xml" href="assets/favicon.svg" />`

## Worked example A: monogram (initial)

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
  <rect width="512" height="512" rx="96" fill="#4F46E5"/>
  <text x="50%" y="54%" dominant-baseline="middle" text-anchor="middle"
        font-family="Arial, sans-serif" font-size="280" font-weight="bold"
        fill="#FFFFFF">L</text>
</svg>
```

## Worked example B: abstract mark (concentric circles = Radar/monitoring projects)

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
  <rect width="512" height="512" rx="96" fill="#4F46E5"/>
  <circle cx="256" cy="256" r="150" fill="none" stroke="#FFFFFF" stroke-opacity="0.35" stroke-width="24"/>
  <circle cx="256" cy="256" r="90"  fill="none" stroke="#FFFFFF" stroke-opacity="0.6" stroke-width="24"/>
  <circle cx="256" cy="256" r="30"  fill="#FFFFFF"/>
</svg>
```

## Worked example C: abstract mark (bookmark = notes/clipping projects)

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
  <rect width="512" height="512" rx="96" fill="#4F46E5"/>
  <path d="M176 112h160a16 16 0 0 1 16 16v272l-96-64-96 64V128a16 16 0 0 1 16-16z"
        fill="#FFFFFF"/>
</svg>
```

## Option message template for the user

> Three logo directions — pick one (or describe your idea and I will redraw it):
> 1. **Monogram**: rounded square + the initial "M"; the most restrained, still legible shrunk to a favicon
> 2. **Abstract mark — concentric circles**: echoes the "monitoring/radar" meaning, strong brand feel, but the meaning needs explaining
> 3. **Abstract mark — bookmark**: echoes the "notes/clipping" meaning, concrete and easy to grasp, though a fairly ordinary shape

## Notes

- `<text>` depends on system fonts and renders differently across environments; for production, convert the letter to `<path>` or switch to a pure graphic
- Radii, background color, and foreground color should all come from the project tokens' values to keep the brand consistent
- It must work on both light and dark backgrounds: ship `logo-dark.svg` / `logo-light.svg` versions when needed
- After changing the logo, update in sync: the README reference, the favicon, and (if present) the PWA manifest icon entries
