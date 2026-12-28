# Flenoq Docs

Documentación pública bilingüe con Zensical. English is served at `/`;
Spanish is served at `/es/`. Each build has its own theme language and search
index. Both share the Flenoq brand assets.

## Desarrollo / Development

Requisitos / Requirements: Bun, Python 3.12 o 3.13, uv.

```sh
bun install
bun run setup
bun run dev
```

Open http://localhost:8000 for the combined static preview. For live editing,
use `bun run dev:es` or `bun run dev:en` separately. The language switcher
requires the combined build to navigate between languages.

## Build and checks

```sh
bun run check
bun run build
```

The build first writes English to `site/`, then Spanish to `site/es/`. Publish
the combined directory only after both builds succeed. The check verifies
local links and matching pages across both languages. For subpath hosting, adjust the absolute
language links in both configurations and the link checker.

## Estructura / Structure

- `docs/`: Spanish pages; configuration in `zensical.es.toml`.
- `docs-en/`: English pages; default configuration in `zensical.toml`.
- `product/`: canonical concepts, resource relationships and constraints.
- `guides/`: shared workflows describing **what** to do, independent of the interface.
- `console/`: web app instructions describing **where and how** to act in the UI.
- `cli/`: commands, options and recipes for the terminal.
- API and MCP live under Developers; installation, security and operations under Self-hosting.
- Edit the navigation in both Zensical configs when adding a page.
- `assets/brand/`: copies of the approved-for-this-site assets from
  `internal-docs/branding/propuesta-01`. Update both copies together.

Link concepts to shared guides and both interfaces. Keep business rules in
concepts and shared steps in guides; put clicks and commands in their
respective interface sections. Preserve meaningful differences between clients
instead of promising unsupported parity.

Keep translated pages and navigation in sync. Document implemented behavior
against the CLI source and server OpenAPI; never include real secrets. The
generated `site/` directory is not versioned. To update Python dependencies,
run `uv lock --upgrade` and validate the build before committing the lockfile.

## GitHub Pages

The `Deploy documentation to GitHub Pages` workflow builds both languages
and deploys the combined site on pushes to `main`. In repository settings,
set Pages' source to **GitHub Actions**. The build adjusts root-relative
language links to the Pages base path; local preview remains at `/`.
