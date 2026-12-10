# Deployment parameter list and acquisition guide

Usage: once steps 4 / 6 have settled the deployment target and dependent services, walk the user through this list item by item to confirm **who applies, where to apply, and where the result goes**. Principle: public parameters go into the repository (`.env.example` / workflow env); **secret parameters go only into platform secrets or the user's local `.env`**.

## 0. Universal (whatever the deployment target)

| Parameter | Purpose | Where to obtain | Sensitivity | Put it in |
|-----------|---------|-----------------|-------------|-----------|
| Domain | The public address | Registrars: Aliyun/Tencent Cloud, Namecheap, Cloudflare Registrar (at-cost pricing, DNS included) | Public | README, DNS console |
| DNS records | Point the domain at the deployment platform | Add A / CNAME records in the domain's console (values per platform below) | Public | DNS console |
| Git repository | CI pulls the code | Create on github.com (or use the user's existing one) | Public | README, workflow |

## 1. GitHub Pages (pure frontend static) — nearly zero parameters

`GITHUB_TOKEN` is **injected automatically** by Actions; no need — and no legitimacy — to create it manually. The only manual steps:

1. Repository **Settings → Pages → set Source to "GitHub Actions"** (otherwise the deploy job gets a 403)
2. Build-time public parameters (e.g. `VITE_API_BASE`) → write them straight into the workflow's build step:
   ```yaml
   - name: Build
     run: npm run build
     env:
       VITE_API_BASE: https://api.example.com
   ```
3. Build-time secrets (rare, e.g. a token for pulling private packages) → repository **Settings → Secrets and variables → Actions → New repository secret**, referenced as `secrets.XXX` in the workflow
4. Custom domain: add a CNAME record pointing to `<user>.github.io`; put a `CNAME` file in the output root (contents = the domain); fill in the domain under Settings → Pages and enable **Enforce HTTPS**

## 2. Vercel (frontend / serverless full-stack)

Prefer "Git integration": once the GitHub repo is connected to Vercel, every push deploys automatically and **no token is needed**. The parameters below are only required when deploying manually via GitHub Actions:

| Parameter | Purpose | Where to obtain | Sensitivity |
|-----------|---------|-----------------|-------------|
| `VERCEL_TOKEN` | API deployment credential | vercel.com → top-right avatar → **Account Settings → Tokens → Add**; shown only once at creation | Secret |
| `VERCEL_ORG_ID` | Team/personal space ID | Project **Settings → General**; or check the generated `.vercel/project.json` after the first local `vercel` deploy | Internal |
| `VERCEL_PROJECT_ID` | Project ID | Same as above | Internal |
| Runtime env vars | Database / third-party keys etc. | Project **Settings → Environment Variables**, configured separately for Production / Preview / Development | Per item |

## 3. Netlify

| Parameter | Purpose | Where to obtain | Sensitivity |
|-----------|---------|-----------------|-------------|
| `NETLIFY_AUTH_TOKEN` | API deployment credential | app.netlify.com → **User settings → Applications → Personal access tokens** | Secret |
| `NETLIFY_SITE_ID` | Selects the site | Site **Site configuration → Site details → Site ID** | Internal |

## 4. Self-hosting on a cloud server (full-stack / backend only)

| Parameter | Purpose | Where to obtain / generate | Sensitivity |
|-----------|---------|----------------------------|-------------|
| Server IP + SSH port | Login and deployment target | Cloud console instance details (Aliyun ECS / Tencent Cloud CVM / AWS Lightsail) | Internal |
| `SSH_PRIVATE_KEY` | Passwordless CI login | Generate locally with `ssh-keygen -t ed25519 -C "deploy"`; append the **public key** to the server's `~/.ssh/authorized_keys`; the **private key** goes only into GitHub secrets — never into the repo or chat | Secret |
| SSH login user | — | Create a low-privilege `deploy` user instead of root | Internal |
| Domain filing (ICP) | **Required for servers in mainland China** | Submit via the cloud provider's ICP filing system; typically 1-3 weeks (warn the user early — it affects the launch date) | Public |
| HTTPS certificate | Encrypted access | Let's Encrypt, free: run `sudo certbot --nginx -d <domain>` on the server; auto-renews | — |
| Reverse proxy | 80/443 → app port | Nginx / Caddy config (Caddy auto-HTTPS — less hassle) | — |

Common CI deployment: use `appleboy/ssh-action` in GitHub Actions (secrets: `SSH_PRIVATE_KEY`, `SERVER_HOST`, `SERVER_USER`) to run pull/restart scripts.

## 5. Common backend dependency services: parameters and acquisition entry points

### Database

| Service | Parameters | Where to obtain |
|---------|------------|-----------------|
| Self-hosted PostgreSQL / MySQL | `DATABASE_URL` | Compose your own connection string: `postgres://user:password@host:5432/dbname` |
| Supabase | `SUPABASE_URL`, `SUPABASE_ANON_KEY` (public), `SUPABASE_SERVICE_ROLE_KEY` (**secret**) | supabase.com project → **Project Settings → API** |
| Neon / PlanetScale | `DATABASE_URL` | Console **Connection string** one-click copy |
| SQLite | `DATABASE_PATH` | A local file path is all it takes |

### Object storage (images / file uploads)

| Service | Parameters | Where to obtain |
|---------|------------|-----------------|
| Aliyun OSS | `OSS_ACCESS_KEY_ID`, `OSS_ACCESS_KEY_SECRET`, `OSS_BUCKET`, `OSS_REGION` | Create a Bucket in the OSS console; in the RAM console create a **sub-account + least-privilege** policy, then create the AccessKey (do not use the master account key) |
| Tencent Cloud COS | `COS_SECRET_ID`, `COS_SECRET_KEY`, `COS_BUCKET`, `COS_REGION` | Same idea: a CAM sub-account + COS Bucket |
| Cloudflare R2 | `R2_ACCOUNT_ID`, `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`, `R2_BUCKET` | Cloudflare Dashboard → R2 → **Manage R2 API Tokens** |
| AWS S3 | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `S3_BUCKET`, `AWS_REGION` | Create an IAM user + a least-privilege S3 policy |

### Email sending

| Service | Parameters | Where to obtain |
|---------|------------|-----------------|
| SMTP (QQ / 163 / hosted mailboxes) | `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS` | Enable SMTP in the mailbox settings; you get an **authorization code** (not the mailbox login password) |
| Resend | `RESEND_API_KEY` | resend.com → **API Keys** → Create |
| SendGrid | `SENDGRID_API_KEY` | app.sendgrid.com → **Settings → API Keys** |

### OAuth login

| Service | Parameters | Where to obtain |
|---------|------------|-----------------|
| GitHub | `GITHUB_CLIENT_ID`, `GITHUB_CLIENT_SECRET` | github.com → Settings → **Developer settings → OAuth Apps → New OAuth App** |
| Google | `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | console.cloud.google.com → **APIs & Services → Credentials → Create OAuth client**; set the callback URI to `https://<domain>/api/auth/callback/google` |
| WeChat Open Platform | `WECHAT_APP_ID`, `WECHAT_APP_SECRET` | Create a website app at open.weixin.qq.com (**requires business registration** — flag early if the user is an individual and cannot get one) |

### Payments

| Service | Parameters | Where to obtain |
|---------|------------|-----------------|
| Stripe | `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET` | dashboard.stripe.com → **Developers → API keys / Webhooks** (test-mode keys start with `sk_test_`) |
| Alipay / WeChat Pay | `APP_ID`, merchant private key, platform certificate | Apply via the merchant platform (**requires a business license**); the process is long — tell the user to start early |

### SMS

| Service | Parameters | Where to obtain |
|---------|------------|-----------------|
| Aliyun SMS | `ALIYUN_SMS_ACCESS_KEY_ID`, `ALIYUN_SMS_ACCESS_KEY_SECRET`, `SMS_SIGN_NAME`, `SMS_TEMPLATE_CODE` | Enable the SMS service in the console → **apply for a signature and template** (review required) → RAM AccessKey |

### AI APIs

| Service | Parameters | Where to obtain |
|---------|------------|-----------------|
| OpenAI | `OPENAI_API_KEY` | platform.openai.com → **API keys** |
| Anthropic | `ANTHROPIC_API_KEY` | console.anthropic.com → **API Keys** |
| DeepSeek / Moonshot / Qwen / Zhipu | `<vendor>_API_KEY` | Each vendor's open-platform console; the flow is similar |

## 6. Landing rules (wired into env-management.md)

1. The moment a dependent service is settled → immediately add its parameters to `.env.example` and `docs/environment.md` with the sensitivity level, and write "how to obtain: see deploy-params.md section X" in the remarks column.
2. Secret parameters: **guide the user to create them in the corresponding console themselves** and paste them into platform secrets or the local `.env`. Having the user paste real keys into chat is the last resort — if it has already happened, flag the leak risk and recommend rotating them afterwards.
3. Example values in `.env.example` use placeholders or the official documented example keys (e.g. `AKIAIOSFODNN7EXAMPLE`) — never a real key.
4. Pre-launch check: for every env parameter the code references, there must be a line in `.env.example`, a value in secrets/`.env`, and an entry in `docs/environment.md`. All three, no exceptions.
