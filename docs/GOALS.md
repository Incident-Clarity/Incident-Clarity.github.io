# Goals

Site improvements to work through. This file is intentionally committed to the repo
(NOT git-ignored) so it travels with the project.

## Up next

- [ ] **Cloudflare: "Always Use HTTPS" toggle** — SSL/TLS → Edge Certificates → enable
      (separate from the SSL mode dropdown). Without this, GitHub's Enforce HTTPS
      check stays greyed out because `http://` returns 200 with no redirect.
- [ ] **GitHub Pages "Enforce HTTPS"** — repo Settings → Pages → tick the checkbox
      (becomes available once Cloudflare redirects HTTP → HTTPS).
- [ ] **CI rebuild** — push any small commit after Enforce HTTPS is on so Hugo
      regenerates `sitemap.xml` with `https://` URLs (currently baking `http://`
      because `configure-pages` reads the Pages setting at build time).

## This month

- [ ] **Set up the GitHub organization overview** for Incident Clarity. Add the
      website link and a short description to the organization profile, create a
      public profile README in `Incident-Clarity/.github` at `profile/README.md`,
      and pin the website repository. Verify the overview while signed out.
- [ ] **Google Search Console** — add property for `incidentclarity.dpdns.org`
      (the existing `google3347f7a8f2635142.html` verification file covers it),
      then submit `https://incidentclarity.dpdns.org/sitemap.xml` after the CI rebuild.
- [ ] **Rework the 4 custom color schemes** against the new theme (Tailwind v4 era):
      cyber-night, cyber-night2, night, nightfall.
- [ ] **Compress hero images** — `assets/wall7.png`, `assets/wall.jpg` (one-time pass;
      Hugo optimization is on but can't fix a huge source file).
- [ ] **Use the `series` taxonomy** for multi-part writeups (auto-linked navigation
      between parts; already wired into related-content config).
- [ ] **Keep `content/changelog.md` current** — the footer menu links to it.
- [ ] **DPDPA policy templates** — draft a sample DPDPA compliance policy / data
      mapping template as a blog post or downloadable resource.
- [ ] **GRC tool concept** — outline an on-prem GRC tool for vendor risk assessments
      (containerized, could be a future project post).
- [ ] **ISO 27001 audit checklist** — practical checklist based on lead auditor
      experience, mapped to common BFSI audit observations.
- [ ] **TPRM case study** — anonymized walkthrough of a vendor due diligence process
      (150+ vendors, RBI/SEBI/IRDAI-regulated entities).
- [ ] **Regulatory compliance series** — RBI/SEBI/IRDAI-specific ITGC requirements
      (multi-part using the `series` taxonomy).
- [ ] **AI risk / ISO 42001** — content on AI management systems and AI-specific
      risk assessments (pursuing certification).

## Later / optional

- [ ] **Run tests in CI** — add `python3 tests/test_build.py` to
      `.github/workflows/hugo.yaml` between Build and Upload so a broken build can
      never deploy.
- [ ] **Next Theme upgrade** (≥ v2.105) — removes the harmless version-range build
      warning. Follow `docs/maintenance.md` (upgrade Hugo + theme together).
- [ ] **Re-add a theme lib if ever needed** (katex/chart/mermaid…) — see the strip
      list in `docs/maintenance.md`.
- [ ] **Build a GRC tool MVP** — on-prem, containerized, for vendor risk assessments
      and policy management (extends the GRC tool concept post).
- [ ] **DPDPA compliance toolkit** — downloadable templates (data inventory, DPIA,
      consent management) as a standalone resource.
- [ ] **Migrate to Cloudflare Pages** — if custom-domain DNS/SSL headaches recur;
      `pages.dev` has native Cloudflare integration, instant HTTPS, no GitHub
      verification dance.

## Done

- [x] **Hugo 0.164.0 + Blowfish v2.104.0 migration** (Jul 2026) — theme stripped
      77 MB → 2.8 MB, all customizations preserved, `tests/test_build.py` green.
- [x] **Sitemap automation** — Hugo regenerates `/sitemap.xml` on every build (local
      and CI); stale hand-made `static/sitemap2.xml` deleted.
- [x] **RSS feed** — auto-generated at `/index.xml` on every build, with
      autodiscovery `<link>` in every page's `<head>`.
- [x] **Clean `.gitignore`** — Hugo-only rules; `.hugo_build.lock` untracked.
- [x] **Cloudflare SSL/TLS hardening** (Jul 2026) — mode set to Full, HSTS enabled
      (1 year, `includeSubDomains` OFF for now), Minimum TLS Version → 1.2, `www`
      CNAME added (proxied).
- [x] **GSC security review submitted** — "Harmful downloads" false positive flagged;
      review requested after verifying no malicious content in repo.
