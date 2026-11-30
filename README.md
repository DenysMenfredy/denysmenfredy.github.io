![Deployment status](https://github.com/DenysMenfredy/denysmenfredy.github.io/actions/workflows/nuxtjs.yml/badge.svg)

## Development

This site targets Node 26.13.1. The version is pinned in `.nvmrc` and `.node-version`, and CI reads it from `.nvmrc`.

```bash
nvm install
nvm use
npm ci
npm run lint
npm run dev
```

Build the static site with `npm run generate`.
