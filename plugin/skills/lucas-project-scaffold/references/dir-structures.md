# Directory structure templates

Pick the template that matches the project shape and **trim it**: do not create directories you will not use — fewer but accurate. Every directory must be able to state its responsibility; if you cannot say what it is for, do not create it.

## Common root files (required for every shape)

| File | Content requirement |
|------|---------------------|
| `README.md` | Use `assets/README-template.md`; the quick-start commands must be tested and actually run |
| `CLAUDE.md` or `AGENTS.md` | Use `assets/agent-file-template.md`; pick one and stay consistent across the repo |
| `.gitignore` | See the starter below |
| `LICENSE` | MIT / Apache-2.0, matching the README's License section (may be omitted for private internal projects) |
| `CHANGELOG.md` | Start recording from `## 0.1.0 — <date>` |

### .gitignore starter (adjust per language)

```gitignore
# Dependencies and build output
node_modules/
dist/
build/
out/

# Environment parameters (red line: .env never enters the repository)
.env
.env.local
.env.*.local

# Logs and system files
*.log
.DS_Store
Thumbs.db

# Editors
.idea/
.vscode/
```

Python projects add: `__pycache__/ *.pyc .venv/ venv/ .pytest_cache/ .mypy_cache/`
Go projects add: `*.exe *.test` (`go.sum` goes into the repository — do not ignore it)

## Static site / documentation site (can go straight onto GitHub Pages)

```
<project>/
├── index.html              # Entry page
├── 404.html                # SPA fallback or custom 404 (required when deploying with history routing)
├── assets/                 # Images, fonts, static assets
│   ├── logo.svg
│   └── favicon.svg
├── styles/
│   ├── tokens.css          # The single source of design tokens (copy assets/tokens-starter.css and adapt)
│   └── main.css            # Page styles, referencing only token variables
├── js/                     # Handwritten scripts for no-build projects (with a build, see the SPA template)
├── docs/                   # Additional pages for multi-page sites (optional for single-page sites)
├── .github/
│   └── workflows/deploy.yml
├── README.md
├── CLAUDE.md               # agent conventions (or AGENTS.md)
└── .gitignore
```

A minimal day-one runnable `index.html`:

```html
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title><Project Name> — <one-line positioning></title>
  <link rel="icon" type="image/svg+xml" href="assets/favicon.svg" />
  <link rel="stylesheet" href="styles/tokens.css" />
  <link rel="stylesheet" href="styles/main.css" />
</head>
<body>
  <main class="container">
    <h1><Project Name></h1>
    <p><one-line positioning></p>
  </main>
</body>
</html>
```

## Frontend SPA (Vite-style build)

**Setup commands (run after the user confirms the framework)**:

```bash
# Vue 3 + TS (for React use --template react-ts, for vanilla use --template vanilla-ts)
npm create vite@latest <project> -- --template vue-ts
cd <project> && npm install
```

**Three things you must do** after the scaffold generates: delete the default demo components and default styles → create `src/styles/tokens.css` (copy `assets/tokens-starter.css`) and import it in `main.ts` → fill in the directories per the tree below.

```
<project>/
├── public/                 # Static assets copied verbatim (favicon.svg etc.)
├── src/
│   ├── assets/             # Images and the like processed at build time
│   ├── components/         # Shared components (reused across pages; one component per file)
│   ├── pages/              # Routed pages (Vue may call this views/)
│   ├── router/             # Route definitions (omit when there is only one page; use conditional rendering)
│   ├── stores/             # State management (Pinia/Zustand; omit for simple projects)
│   ├── api/                # Backend API wrappers (omit without a backend)
│   ├── styles/
│   │   └── tokens.css      # The single source of design tokens
│   ├── App.vue / App.tsx   # Root component: layout and the router outlet only
│   └── main.ts             # Entry: createApp + tokens + router + pinia
├── index.html
├── vite.config.ts          # Set base when deploying to Pages (see the cicd reference)
├── package.json
├── README.md
└── CLAUDE.md
```

## Full-stack split (frontend/ + backend/)

```
<project>/
├── frontend/               # The whole SPA structure above goes in here
├── backend/
│   ├── src/                # Or app/
│   │   ├── api/            # Routes / controllers: parameter validation plus calls into services only
│   │   ├── models/         # Data models / ORM
│   │   ├── services/       # Business logic (no HTTP details; unit-testable)
│   │   ├── core/           # Config loading, authentication, dependency injection
│   │   └── tests/          # Sibling to src or a mirrored directory
│   ├── .env.example        # Full environment parameter set (no real secrets)
│   └── requirements.txt / package.json / go.mod
├── docs/
│   └── environment.md      # Master environment parameter table
├── README.md
└── CLAUDE.md
```

Example backend setup commands:

```bash
# FastAPI
pip install fastapi "uvicorn[standard]" pydantic-settings
# NestJS
npx @nestjs/cli new backend
# Gin
go mod init github.com/<user>/<project> && go get github.com/gin-gonic/gin
```

## API-only service (no frontend)

Same as the `backend/` part of the full-stack split, plus:

```
├── docs/
│   ├── environment.md
│   └── api.md              # API conventions: method/path/inputs/outputs/error codes (or a pointer to the OpenAPI docs)
```

## CLI / script library

```
<project>/
├── src/<pkg>/              # Source package (Python: src/<pkg>/; Node: src/ or lib/)
├── tests/                  # Names mirror the source: test_<module>.py / <module>.test.ts
├── examples/               # At least 1 copy-paste-runnable usage example
├── pyproject.toml / package.json
├── README.md
└── CLAUDE.md
```

## Landing the skeleton

- Show the directory tree in the reply for the user to confirm before creating anything (put `.gitkeep` in empty directories).
- Templates are a starting point, not the end: anything the requirements clearly exclude (no backend, say) gets its branch cut directly.
- Write a one-line responsibility for every directory into the README's "Directory structure" section so future maintainers understand at a glance.
- Day-one goal: **clone → install dependencies → one command runs it and you see the page / the API responds**. If that fails, the skeleton is missing files.
