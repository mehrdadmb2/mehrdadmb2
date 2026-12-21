# Migration checklist — profile refresh v3

This release replaces the README layout and generated project visuals, strengthens the data pipeline and replaces the old custom snake renderer with the real `Platane/snk` contribution animation.

## Apply the package

Use the PowerShell overlay helper from the extracted package folder:

```powershell
.\APPLY-REFRESH.ps1 -RepoPath "C:\path\to\mehrdadmb2"
```

It backs up all files it replaces, copies the v3 package, removes `scripts/generate_snake.py` and `.github/workflows/blog-posts.yml`, then runs local validation/tests when Python is installed. It never commits or pushes.

## Workflow inventory

Keep exactly one active copy of each workflow:

```text
.github/workflows/
├── featured-movies.yml
├── live-profile-data.yml
├── metrics.yml
├── profile-health.yml
└── snake.yml
```

The README movie shelf and Atom activity feed are updated together by `featured-movies.yml`. The live-data, Metrics, Snake and README writers each use a resource-specific concurrency group; the publisher also fetches/rebases before pushing, so independent workflows can safely publish separate generated files without force-pushing.

## Generated assets

```text
assets/
├── banner.svg
├── cards/
│   ├── arzpulse.svg
│   ├── dual-ping-monitor.svg
│   ├── github-page-insights.svg
│   ├── imdb-showcase.svg
│   ├── nodeforge.svg
│   ├── omniroute-manager.svg
│   ├── pysmarthome-pc.svg
│   └── shiraz-atlas.svg
├── footer.svg
├── live-dashboard.svg
├── logo.svg
├── snake.svg
├── snake-dark.svg
├── stack.svg
├── status.svg
├── posters/             # Refreshed by Profile Content Refresh
└── qr/                  # Existing donation QR images
```

The Metrics SVGs remain at repository root. Existing `assets/project-*.svg` files are retained for compatibility but are no longer used by the new README cards.

## README markers — preserve exactly

```html
<!-- BLOG-POST-LIST:START -->
<!-- BLOG-POST-LIST:END -->

<!-- FEATURED-MOVIES:START -->
<!-- FEATURED-MOVIES:END -->
```

## Permissions and secrets

- Enable `contents: write` for GitHub Actions.
- Keep `METRICS_TOKEN` for Metrics only.
- Snake uses the automatically supplied `github.token`; no personal token is needed.
- Live market, IoT, README content and Snake workflows need no additional secret.

Read `SETUP.md` for schedules, freshness rules and troubleshooting.
