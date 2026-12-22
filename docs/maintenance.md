# Site Maintenance

Everything you need to keep this site healthy after the July 2026 migration.

## Version pins

| Component | Version | Where it's pinned |
|---|---|---|
| Hugo (local) | 0.164.0 extended | Arch `hugo` package (`pacman -Syu hugo`) |
| Hugo (CI) | 0.164.0 extended | `HUGO_VERSION` in `.github/workflows/hugo.yaml` |
| Blowfish theme | v2.104.0, stripped | `themes/blowfish/` (plain vendored copy) |

**Rule: Hugo and Blowfish are upgraded together, never one at a time.**
Hugo 0.146 introduced a new template system; Blowfish ≥ v2.85 requires it, and
current Blowfish requires Hugo ≥ 0.158. Mismatched pairs = missing nav bar / broken UI.

## Rollback point

Last known-good commit before the migration: **`ba6051a`** (main, Feb 2026).
To undo the migration: `git revert` the migration commits, or `git reset --hard ba6051a`
(local only — the live site only changes when you push to `main`).

## What is yours vs what is the theme's

Your stuff (never deleted on theme upgrades):

- `content/` — all posts, drafts (`content/pvt/`), pages
- `assets/css/custom.css` — your CSS tweaks (loaded last, wins over theme CSS)
- `assets/css/schemes/{cyber-night,cyber-night2,night,nightfall}.css` — your 4 custom
  color schemes (active: `cyber-night2`, set in `config/_default/params.toml`)
- `assets/*.jpg|png` — your images (wall.jpg, wall7.png, IC-logo.png, featured…)
- `layouts/shortcodes/audio.html` — used in `content/pvt/tmp.md`
- `layouts/shortcodes/luke.html` — currently unused anywhere; kept as a snippet
- `static/` — favicons, PGP keys, audio files, Google verification file
- `config/_default/` — all site configuration

Theme stuff (replaced wholesale on upgrades): everything under `themes/blowfish/`.

## Theme anatomy (what the stripped theme keeps)

```
themes/blowfish/
├── theme.toml        # theme metadata (required)
├── config.toml       # Hugo version compat check (min 0.158 / max 0.163.3)
├── config/_default/  # theme default config (all commented examples; safe)
├── layouts/          # templates, partials, shortcodes — the theme itself
├── assets/css/       # compiled Tailwind CSS + stock schemes + components
├── assets/icons/     # SVG icon set (menu `pre = "home"` etc. depend on it)
├── assets/img/       # theme images (default backgrounds/avatars)
├── assets/js/        # search, TOC, code-copy, appearance switch, zen-mode
├── assets/lib/       # fuse (search) + zoom (image zoom) — the only 3rd-party libs kept
├── i18n/en.yaml      # UI strings, English only
├── archetypes/       # 'hugo new' templates
└── data/             # sharing.json + repo-card color maps
```

Stripped on upgrade: `exampleSite/`, `static/` (theme default favicons — yours in
`static/` cover all of them), `images/`, `scripts/`, `.github/`, `.vscode/`,
`.watchfire/`, `release-versions/`, all `README*`, `LICENSE`*, `CODE_OF_CONDUCT`,
`CONTRIBUTING`, `FUNDING.yml`, `package*.json`, `tailwind.config.js`, `netlify.toml`,
`lighthouserc.js`, `gen*.js`, `findMissingTranslations.js`, `processUsers.js`,
`update-github-data.sh`, `go.mod`, `*.png` logos, all `i18n/*` except `en.yaml`,
and these `assets/lib/` folders (all verified unused in content):
`mermaid`, `katex`, `chart`, `typeit`, `packery`, `tw-elements`, `lite-youtube-embed`.

*Removed libs are safe: the theme loads each one only behind
`{{ if .Page.HasShortcode "…" }}`. To use one later (e.g. `{{\< katex >}}`),
copy that folder back from the release tarball.

*LICENSE was removed by owner request. Note: Blowfish is MIT-licensed; MIT asks
that the copyright notice travel with copies. `theme.toml` retains attribution.

## Upgrade procedure (next time)

1. Check the [Blowfish releases](https://github.com/nunocoracao/blowfish/releases)
   for the new version and its minimum/supported Hugo version.
2. `sudo pacman -Syu hugo` to the matching Hugo; set the same version in
   `.github/workflows/hugo.yaml` (`HUGO_VERSION`).
3. Download the release tarball, replace `themes/blowfish/` entirely.
4. Re-apply the strip list above.
5. `hugo server` → eyeball: nav bar, color scheme, dark/light switch, homepage
   background, search, a post (TOC, code copy, zen mode), tags/categories.
6. `hugo --gc --minify` must build with no errors.
7. Push to `main`. GitHub Actions deploys automatically.

## Known notes

- Build prints one harmless warning: `Module "blowfish" is not compatible with
  this Hugo version: 0.158.0/0.163.3` — the theme's declared max lags one Hugo
  release behind (0.164.0 released after v2.104.0). Builds fine; fixed upstream
  in the next theme release.
- `baseURL` is `https://incidentclarity.dpdns.org`; the workflow overrides it with
  the Pages URL at build time anyway.
- Excalidraw diagrams: export PNG/SVG and embed as normal images — no theme
  support needed (that's why mermaid was removed).
