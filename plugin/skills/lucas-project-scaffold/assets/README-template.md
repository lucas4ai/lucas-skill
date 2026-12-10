# <Project Name>

<p align="center">
  <img src="assets/logo.svg" width="96" alt="<Project Name> logo">
</p>

> One-line positioning: <what this project is, who it is for, what problem it solves> (the first screen of the README should tell readers "why it is worth using" before "how to use it")

<!-- Optional: badges and live URL (recommended for public projects, droppable for internal ones)
<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License">
  <img src="https://img.shields.io/badge/node-20%2B-green" alt="Node 20+">
  <a href="https://<user>.github.io/<repo>/"><img src="https://img.shields.io/badge/live%20demo-GitHub%20Pages-4F46E5" alt="Live Demo"></a>
</p>
<p align="center"><a href="https://<user>.github.io/<repo>/">▶ Open the live site</a></p>
-->

<!-- Frontend projects should put a screenshot / live demo link here:
<p align="center"><img src="docs/screenshot.png" width="720" alt="UI preview"></p>
-->

## Features

- <Feature 1>
- <Feature 2>
- <Feature 3>

## Tech stack

| Layer | Choice | Version |
|-------|--------|---------|
| Frontend | <Vue 3 / React / Astro / vanilla> | <5.x> |
| Build | Vite | <7.x> |
| Backend | <FastAPI / Express / none> | — |
| Deployment | GitHub Pages (auto-deployed by Actions) | — |

## Quick start

### Prerequisites

- Node 20+ / Python 3.11+ (adjust per project; list only what is required)
- <Other prerequisites: database, package manager, system dependencies, etc.>

### Install and run

```bash
# Clone and enter the directory
git clone https://github.com/<user>/<repo>.git
cd <repo>

# Install dependencies
npm install

# Local development
npm run dev

# Build output
npm run build
```

> Goal: a newcomer follows this section and **gets the project running on the first try**. When you finish writing it, run through it yourself from scratch to verify.

## Directory structure

```
src/
├── components/   # Shared components
├── pages/        # Routed pages
├── styles/       # tokens.css is the single source of design tokens
└── ...
```

## Environment parameters

Copy `.env.example` to `.env` and adjust as needed; see `docs/environment.md` for what each parameter does. **`.env` never enters the repository.**

## Deployment

- GitHub Pages: pushing to `main` deploys automatically; the site lives at `https://<user>.github.io/<repo>/`
- <Other deployment routes, per project>

## Development and testing

```bash
npm run test   # Tests
npm run lint   # Static checks
```

<One paragraph on how tests are organized and the key code-style points; put further detail in the agent file>

## Contributing

Issues and PRs are welcome; please get `test` and `lint` passing before submitting. <Link CONTRIBUTING.md if present>

## Getting help

- Report problems: <Issues link>
- <Other channels: discussions / email / chat group>

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

<MIT / Apache-2.0 / undecided>

<!--
README writing checks (compiled from GitHub/Google/18F practice):
- The project name is the first heading; cover "what and why" before "how to use"
- Longer than 3-4 screens → add a table of contents at the top; longer than 10-12 screens → move content into docs/ and leave an index in the README
- Install/run steps must be tested and working; update the matching steps when the code changes
-->
