# Tracepoint maintenance

Use Hugo Extended 0.173.1 to match GitHub Pages. Check `hugo version` before testing. Run from the repository root.

```sh
python3 tests/test_build.py -v
hugo server --disableFastRender
```

## Publishing and rollback

Follow [change management](AGENTS.md) before release. Pushes to main and manual workflow runs deploy the site. The workflow uses the Pages base URL. Verify HTTPS, canonical URLs, feeds and assets on incidentclarity.dpdns.org after release.

To roll back to the older Blowfish theme, use Hugo Extended 0.164.0, set `theme = "blowfish"` in `config/_default/hugo.toml` and restore `colorScheme = "cyber-night2"`. The old templates, settings and custom CSS remain. For a production rollback restore the last accepted revision through the release process. [Legacy Blowfish notes](blowfish-legacy.md) apply only to that theme.

## Appearance

Use `colorScheme` in `config/_default/params.toml` or preview with `HUGO_PARAMS_COLORSCHEME=cyber-blood hugo server`. The five custom palettes map to matching SVGs. The sixteen inherited palettes use night.svg as fallback. Their CSS variables are copied from Blowfish v2.104.0 under the [MIT notice](../static/blowfish-license.txt). Keep this notice with any distribution. Tracepoint reads the first CSS variables block from each palette.

The header cycles through dark, light and Cyber Blood. The browser remembers the selection in localStorage.mode. New visitors start with defaultAppearance unless colorScheme is cyber-blood, which starts in Cyber Blood and uses cyber-night2 for the other two modes. Set homepage.showRecentItems for pagination. Legacy Blowfish layout options do not control Tracepoint. Tracepoint Mono is local under static/fonts with its OFL. The font project lives separately in Workbench/Tracepoint-Mono. Run its release.py and copy the versioned WOFF2 files and notice from 1.1 into static/fonts and fonts.css into themes/tracepoint/assets/css. Headings use 700, navigation and metadata use 500, code uses 400 and prose uses system fonts.

## Artwork

Blood 0.0.23 and Python 3.10+ are only required when editing art. Run `python3 tools/art/generate.py`. The Blood program emits five SVGs in order. The Python wrapper validates the set and writes static/art. Review the generated changes and include the SVGs with the source. Neither GitHub Actions nor readers need Blood. Re-run the generator and check that output is identical.

## Upgrade checks

Test template changes against the pinned CI version. Review the homepage, posts, taxonomy pages, article navigation, search, code copying, RSS, sitemap and narrow layouts before changing the pin. Use the approved change ticket for evidence.
