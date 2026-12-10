# GitHub Pages CI/CD

Sources: the official GitHub Pages + Actions deployment docs, the official Vite deployment guide, and the `actions/starter-workflows` official templates.

> For which parameters a deployment needs (domain, platform credentials, secrets) and where to obtain them, see `references/deploy-params.md`; this file covers "how to write the workflow and which traps to avoid".

## Applicability check

**Can go straight onto Pages**: pure static sites, documentation sites, backend-free SPAs (including Next/Astro static exports).

**Do not force Pages** (offer alternatives and proactively flag the cost): anything needing a server runtime (user login, database, scheduled jobs, private API proxy) → recommend Vercel / Netlify / a cloud server. Remind the user: Pages is free but has a 100GB/month bandwidth cap and a 1GB repository soft limit; commercial-scale traffic is a different conversation. Pages for private repositories requires a paid plan — free accounts cannot use it for private repos, so confirm repository visibility first.

## Official action chain (built into the template; keep this combination when editing)

| Action | Role |
|--------|------|
| `actions/checkout@v4` | Pull the code |
| `actions/setup-node@v4` | Node environment and dependency caching (can be dropped for no-build static sites) |
| `actions/configure-pages@v5` | Enable/configure Pages and collect deployment metadata (base path etc.) |
| `actions/upload-pages-artifact@v3` | Package the build output and upload it as the Pages artifact |
| `actions/deploy-pages@v5` | Actually publish to Pages |

## Artifact constraints (hard requirements of upload-pages-artifact)

- The artifact is **a single gzip-compressed tar**
- It decompresses to **≤ 10GB**
- **No symbolic links / hard links** (build tools rarely produce them, but hand-written packaging scripts must watch for this)
- **The entry file (index.html) sits at the artifact top level** — the `path` directory uploaded must be the site root itself

## Setup steps

1. Copy `assets/deploy-workflow.yml` to `.github/workflows/deploy.yml`
2. Adapt four spots for the project:

| Change | npm | pnpm | yarn |
|--------|-----|------|------|
| Install | `npm ci` | `pnpm install --frozen-lockfile` | `yarn --frozen-lockfile` |
| setup-node cache | `cache: npm` | `cache: pnpm` | `cache: yarn` |
| (pnpm also needs) | — | add a `pnpm/action-setup@v4` step (before setup-node) | — |

   Plus: trigger branch (default `main`), build command (`npm run build`), output directory (`path: dist`; CRA=build, Next export=out, Astro=dist)
3. In the repository, **Settings → Pages → set Source to "GitHub Actions"** — before this, the workflow gets a 403; this is the most common cause of "everything is configured correctly yet nothing deploys"
4. Write the live URL `https://<user>.github.io/<repo>/` and the deployment trigger (push to main) into the README

## Subpath base (the easiest trap to hit)

Project pages deploy at `https://<user>.github.io/<repo>/`, **not the root path**:

```ts
// vite.config.ts — when the repository is pages-demo:
export default defineConfig({
  base: "/pages-demo/",          // for a user homepage site (repo name=<user>.github.io) or a custom domain, use "/"
});
```

- For dynamically assembled asset/route URLs in code, use `import.meta.env.BASE_URL`; never hand-write `/assets/...`
- For a user homepage site (the `<user>.github.io` repository) or a bound custom domain → `base: "/"`

**SPA refresh-404 fix** (required for history routing; for simple projects, switching to HashRouter is the easier route):

```yaml
      - name: Build
        run: npm run build
      - name: SPA fallback (404.html)
        run: cp dist/index.html dist/404.html   # adjust the path to your output directory
```

- `configure-pages` injects the correct base path into the build environment; the template already calls it. If you write a custom build step, make sure to read it.

## Post-deployment verification (do it in the same session you write the workflow, or hand it to the user)

1. After pushing, open the repository's **Actions** page and confirm the latest run is green (both the build and deploy jobs)
2. Open `https://<user>.github.io/<repo>/` and confirm the page renders (not a 404 / blank / GitHub 404 page)
3. **Hard refresh** (Ctrl+Shift+R) to confirm you are not seeing stale cache
4. Open DevTools → Network: check whether js/css/images 404 (if so, it is almost certainly the base path)
5. For SPAs: navigate to a route from the home page, then **refresh that route URL directly** and confirm no 404
6. Open at a mobile viewport (DevTools device mode) and confirm the layout holds

## Troubleshooting table (symptom → cause → fix)

| Symptom | Cause | Fix |
|---------|-------|-----|
| deploy job 403 | Pages Source not set to GitHub Actions, or a private repo without a paid plan | Set Source in Settings→Pages; confirm repository visibility |
| Blank page, many 404s in the console (js/css) | base path not configured; asset requests hit the root | Set `base: '/<repo>/'` in Vite; use `import.meta.env.BASE_URL` for dynamic URLs |
| Home page works, refreshing a subroute 404s | no SPA fallback | Copy index.html to 404.html, or switch to HashRouter |
| Deploys succeed but the content is stale | index.html is strongly cached by browser/CDN | Confirm index.html carries no strong cache headers; verify with a hard refresh |
| build succeeds, deploy hangs | a concurrent deployment got cancelled by cancel-in-progress | `cancel-in-progress: false` (the official recommendation) |
| Artifact upload fails | a symlink inside the artifact, or `path` points at the wrong directory | Check the build config; confirm `path` targets the build output root |

## Other common traps (check proactively while configuring)

- **Caching strategy**: do not strongly cache `index.html` / `404.html` (users must get the newest version); hashed assets may cache long-term
- **Build secrets**: tokens needed at build time go into Actions secrets (`secrets.XXX`) — never into the repository
- **`.nojekyll`**: with upload-pages-artifact you do not need to think about Jekyll processing. Only the legacy "push static files straight to the gh-pages branch" approach needs `.nojekyll` at the output root (to keep Jekyll from swallowing `_`-prefixed files)
- **First-time enablement**: you can also add `enablement: true` to the `configure-pages` step to let the action enable Pages, but the triggering user needs repository admin rights; if it fails, enable it manually in Settings
- **Custom domain**: place the CNAME file at the output root, add the CNAME record in DNS, and enable "Enforce HTTPS"
