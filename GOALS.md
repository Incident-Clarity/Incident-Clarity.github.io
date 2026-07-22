# Goals

Site improvements to work through. This file is intentionally committed to the repo
(NOT git-ignored) so it travels with the project.

## Up next

- [ ] **Cloudflare setup** for `incidentclarity.qzz.io` — TLS mode Full (strict),
      cache rules. _Planned: next week._
- [ ] **Enforce HTTPS** — repo Settings → Pages → "Enforce HTTPS" checkbox.

## This month

- [ ] **Google Search Console** — add property for `incidentclarity.qzz.io`
      (the existing `google3347f7a8f2635142.html` verification file covers the old
      github.io property), then submit `https://incidentclarity.qzz.io/sitemap.xml`.
- [ ] **Rework the 4 custom color schemes** against the new theme (Tailwind v4 era):
      cyber-night, cyber-night2, night, nightfall.
- [ ] **Compress hero images** — `assets/wall7.png`, `assets/wall.jpg` (one-time pass;
      Hugo optimization is on but can't fix a huge source file).
- [ ] **Use the `series` taxonomy** for multi-part writeups (auto-linked navigation
      between parts; already wired into related-content config).
- [ ] **Keep `content/changelog.md` current** — the footer menu links to it.

## Later / optional

- [ ] **Run tests in CI** — add `python3 tests/test_build.py` to
      `.github/workflows/hugo.yaml` between Build and Upload so a broken build can
      never deploy.
- [ ] **Next Blowfish upgrade** (≥ v2.105) — removes the harmless version-range build
      warning. Follow `docs/maintenance.md` (upgrade Hugo + theme together).
- [ ] **Re-add a theme lib if ever needed** (katex/chart/mermaid…) — see the strip
      list in `docs/maintenance.md`.

## Done

- [x] **Hugo 0.164.0 + Blowfish v2.104.0 migration** (Jul 2026) — theme stripped
      77 MB → 2.8 MB, all customizations preserved, `tests/test_build.py` green.
- [x] **Sitemap automation** — Hugo regenerates `/sitemap.xml` on every build (local
      and CI); stale hand-made `static/sitemap2.xml` deleted.
- [x] **RSS feed** — auto-generated at `/index.xml` on every build, with
      autodiscovery `<link>` in every page's `<head>`.
- [x] **Clean `.gitignore`** — Hugo-only rules; `.hugo_build.lock` untracked.
