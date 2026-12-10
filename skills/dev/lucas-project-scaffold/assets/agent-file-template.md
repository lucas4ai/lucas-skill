# <Project Name> — Agent guide

> Lives at the repository root. Pick one filename: `AGENTS.md` (the cross-tool open standard — recognized by Codex / Cursor / Gemini CLI / Aider and also read by Claude Code) or `CLAUDE.md` (the Claude Code–specific entry point); whatever the team standardizes on, the content is the same.
> Write only "conventions and red lines": rules, commands, and prohibitions an agent cannot infer from the code. Target < 200 lines; rules must be concrete and verifiable:
>
> ❌ "Keep the code clean" → ✅ "Indent with 2 spaces; declare component Props types explicitly with an interface"
> ❌ "Watch performance" → ✅ "List renders must have keys; split any component over 300 lines"
> ❌ "Handle environment parameters properly" → ✅ "New parameters sync .env.example and docs/environment.md in the same change; a commit missing either is rejected"

## Project positioning

<One line: what this is, who it is for, current stage (MVP / iterating / maintained)>

## Tech stack

- Frontend: <framework + version + key libraries (router/state/UI library)>
- Backend: <framework + version + database>
- Deployment: <Pages / Vercel / server>

## Directory conventions

| Directory | Responsibility | Change notes |
|-----------|----------------|--------------|
| `src/components/` | Shared components | Check the reference surface globally before changing |
| `src/pages/` | Routed pages | Page-level logic does not sink into components |
| `src/styles/tokens.css` | Single source of design tokens | Editing here applies globally — assess holistically |
| `backend/src/api/` | Routes/controllers | Parameter validation and calls into services only |
| `backend/src/services/` | Business logic | No HTTP details |

## Common commands

```bash
npm run dev      # Local development
npm run build    # Build
npm run test     # Tests
npm run lint     # Static checks
```

## Testing and commit conventions

- `npm run test` and `npm run lint` must pass before committing; a red run means no commit
- Fixing a bug: first add a test that reproduces it, then fix
- Commit message format: `<type>(<scope>): <subject>`, where type is one of `feat` / `fix` / `docs` / `style` (formatting that does not affect code meaning) / `refactor` / `perf` / `test` / `chore`
- Examples: `feat(auth): add login rate limit`, `fix(api): handle empty page param`
- Branch naming: features `feat/<short-name>`, fixes `fix/<short-name>`; never push directly to main
- For large changes, open an Issue / confirm with maintainers before starting

## Environment parameters

- Location: `.env.example` (full set + examples) and `docs/environment.md` (the explanation table)
- **Red line: adding / renaming / removing any environment parameter requires updating both places in the same change**
- Real secrets live only in deployment platform secrets — never in the repository, the README, or code constants

## Design spec

- Colors, fonts, spacing, radii, and shadows **are referenced from `tokens.css` only**; hardcoded values inside components are forbidden (no new `#hex`, no magic px spacing)
- Assess global impact before style changes: editing a token affects every component referencing it; editing a shared component means checking its reference surface first
- New pages reuse existing components and tokens; do not start a parallel system

## Security notes

- Check for known vulnerabilities before dependency upgrades (`npm audit` / `pip-audit`)
- Always validate user input before use; error messages must not expose internals or stack traces
- Logs never print passwords, tokens, full ID numbers or phone numbers, or other sensitive values

## Change checklist

- [ ] Environment parameters synced to `.env.example` and `docs/environment.md`
- [ ] Style changes go only through tokens; no hardcoded values introduced
- [ ] Shared component changes had their reference surface confirmed
- [ ] New/modified behavior has corresponding tests
- [ ] README / docs match actual behavior
- [ ] `build` and `test` pass

<!-- Large monorepos: put nested AGENTS.md files in each sub-package; agents read the one nearest the file being changed -->
