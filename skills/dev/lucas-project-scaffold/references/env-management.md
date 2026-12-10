# Environment parameter management

Source: The Twelve-Factor App "Config" principle (strict separation of config from code; config stored in environment variables) plus its modern refinements (secrets handled separately from ordinary config).

## Deciding what counts as an "environment parameter"

Test: **anything whose value changes when the deployment environment changes (dev/test/prod)**.

- Is config: external service addresses and credentials (database/cache), third-party API keys, per-environment hostnames/ports/feature switches
- Is not config (it belongs in code): route tables, module wiring, internal settings that do not vary by deployment — even if it happens to live in a file named config
- Litmus test: **the repository could be open-sourced at any moment without leaking a single credential** — only then is config truly separated

Once the deployment target is settled, for the full list of deployment-related parameters (domain, platform credentials, database, object storage, email, OAuth, payments, AI APIs), where to obtain them, and where to put them, see `references/deploy-params.md`. This file covers "how parameters are managed"; that one covers "which ones exist and where to get them".

## File conventions

- `.env.example`: the **full** parameter set + inline comments + example values (never real secrets), **committed to the repository**
- `.env`: local real values, **never committed** (`.gitignore` must include `.env` — already in the dir-structures starter)
- `docs/environment.md`: the master parameter table, for humans and agents alike

## .env.example example (write yours in exactly this format)

```bash
# ===== Service =====
# Port the service listens on
PORT=8000
# Environment name: local | dev | prod (drives behavior switches like log level)
APP_ENV=local

# ===== Database =====
# PostgreSQL connection string (production is injected from platform secrets; local example only here)
DATABASE_URL=postgres://postgres:postgres@localhost:5432/app

# ===== Third-party services =====
# Object storage (public bucket)
S3_BUCKET=my-app-assets
# Object storage access keys (secret: anything locally, secrets in production)
S3_ACCESS_KEY_ID=AKIAIOSFODNN7EXAMPLE
S3_SECRET_ACCESS_KEY=wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY

# ===== Frontend-visible (the VITE_ prefix gets baked into the bundle; treat as public) =====
VITE_API_BASE=/api
```

## docs/environment.md table format

| Parameter | Purpose | Default | Example | Sensitivity | Remarks |
|-----------|---------|---------|---------|-------------|---------|
| `PORT` | Port the service listens on | `8000` | `8000` | Public | — |
| `DATABASE_URL` | Database connection string | none | `postgres://user:pass@host:5432/db` | **Secret** | Injected from platform secrets in production |
| `VITE_API_BASE` | Frontend API base URL | `/api` | `https://api.example.com` | Public | Visible to the frontend |

## Config module template (business code reads config only from here, never scatters env access)

TypeScript (zod):

```ts
// src/config.ts — business code only does import { config } from "./config"
import { z } from "zod";

const schema = z.object({
  PORT: z.coerce.number().default(8000),
  DATABASE_URL: z.string().url(),
  VITE_API_BASE: z.string().default("/api"),
});

export const config = schema.parse(process.env);
// Validated at startup: missing or invalid params fail fast, with the error listing every missing item
```

Python (pydantic-settings):

```python
# app/core/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    port: int = 8000
    database_url: str          # no default → startup fails immediately when unset
    app_env: str = "local"

    model_config = {"env_file": ".env"}

settings = Settings()
```

## Rules (also written into the agent file's change checklist)

1. A new environment parameter appears in code → sync `.env.example` and `docs/environment.md` **in the same change**; both or nothing
2. Renaming or removing a parameter → clean up all related env files and docs in the same commit
3. Validate centrally at startup (`zod` / `pydantic-settings` / `envalid`) and fail fast on missing params; business code never touches `process.env.X` / `os.environ["X"]` directly — everything comes from the config module
4. Sensitivity tiers: public / internal / secret; secrets go only into deployment platform secrets, never into any repository file
5. Frontend-visible parameters (`VITE_` / `NEXT_PUBLIC_` / `EXPO_PUBLIC_` prefixes) get baked into the bundle — **treat them as public**, never put secrets there

## Platform secrets in practice (GitHub Actions example)

1. Repository page → Settings → Secrets and variables → Actions → New repository secret; add them one by one (e.g. `DATABASE_URL`)
2. Inject into deploy/run steps in the workflow:

```yaml
      - name: Run migration
        run: npm run db:migrate
        env:
          DATABASE_URL: ${{ secrets.DATABASE_URL }}
```

3. Remind the user: secrets are not passed to forked PR workflows; when rotating a key, update both the repository secrets and the local `.env`

## Modern addendum on secrets (a known 12-factor limitation)

Environment variables suit **ordinary config** (addresses, ports, switches), but **true secrets** deserve more care — env vars leak through many paths: child-process inheritance, `/proc` reads, crash reports, `docker inspect`, startup logs. Therefore:

- Ordinary config → environment variables (this skill's default)
- True secrets → the deployment platform's secret management (GitHub Actions Secrets, cloud Secret Manager), preferring "mounted file" injection over env vars where the platform supports it
- Local development uses `.env` (gitignored); production never uses an `.env` file — values are injected by ops/platform

When you find a user's password or token written into `.env.example`, the README, code constants, or commit history, **flag it on the spot and offer a migration path** (rotate the key + switch to secrets injection).
