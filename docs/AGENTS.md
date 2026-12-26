# Agent Guidelines for Incident-Clarity.github.io

## Change management for major changes

Major changes include theme replacements, site-wide redesigns, URL or content migrations, build or deployment changes, and changes to security or domain settings.

1. Before implementation, create a numbered change ticket in `docs/CHG-NNN.md`. Record the goal, scope, exclusions, dependencies, risks, acceptance tests, release plan and rollback steps.
2. Get Aayan’s explicit approval for the ticket and record the date and approved scope. Seek fresh approval for material scope changes. Follow any limits on delegation.
3. Preserve existing work, implement in isolation, and record test results, preview evidence, review findings and unresolved risks. Test with the CI Hugo version.
4. Obtain Aayan’s acceptance and explicit release authorization before pushing to `main`, merging into it or triggering the Pages workflow. These actions can publish the site. Keep unpublished drafts out of public repositories until approved.
5. Verify the live domain, affected pages and assets after deployment. Record the outcome and close the ticket, or follow the approved rollback plan and document the failure.

This document outlines the conventions and commands for agentic coding in this Hugo-based blog repository.

## 1. Build/Lint/Test Commands

- **Build Site:** `hugo --gc --minify`
  - This command compiles the Hugo site, garbage collects unused resources, and minifies output.
- **Local Server:** `hugo server --disableFastRender --ignoreCache --gc` (see `commands.md`).
- **Single Test:** For content, testing involves manual review for accuracy and formatting. For theme-related code (CSS/JS), specific linting/testing commands would be defined within the theme if applicable (none found currently).

## 2. Environment & Versions

- **Hugo:** `0.173.1` extended, required both locally and in CI (`.github/workflows/hugo.yaml` → `HUGO_VERSION`). Keep the two in sync.
- **Theme:** Tracepoint in `themes/tracepoint/`. Test Hugo upgrades with the production flags and run `python3 tests/test_build.py -v`.
- See [maintenance.md](maintenance.md) for Blood generation, palette selection and rollback.

## 3. Repository layout

Edit active templates, typography and interactions in `themes/tracepoint/`. The five custom schemes live under `assets/css/schemes/`. Keep generated artwork in `static/art/` in sync with `tools/art/`. Preserve font and Blowfish licenses. Rebuild Tracepoint Mono from `Workbench/Tracepoint-Mono/` when updating the fonts. Keep the old Blowfish theme and legacy custom CSS intact for rollback.

## 4. Code Style Guidelines

- **General:** Adhere strictly to existing project conventions and patterns.
- **Markdown Content:**
    - Use consistent heading levels (e.g., `#` for main title, `##` for sections).
    - Employ clear, concise, and grammatically correct language.
    - Use proper Markdown syntax for lists, links, images, and code blocks.
- **Hugo Templates (HTML):**
    - Ensure well-formed and semantic HTML.
    - Maintain consistent indentation (2 spaces).
    - Use Hugo's built-in functions and partials idiomatically.
- **File Naming:** Use `kebab-case` for all content and template filenames (e.g., `my-new-article.md`).
- **Error Handling:** For any custom scripts or theme modifications, implement robust error handling.
- **Imports/Types/Formatting:** Follow the established patterns within the `tracepoint` theme's CSS/JS files if making modifications.

## 5. Cursor/Copilot Rules

No specific Cursor or Copilot rules were found in this repository. Agents should follow the general guidelines above.
