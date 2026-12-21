# Profile automation — setup and operations

This repository is the public profile source for `mehrdadmb2`. The README uses local SVG assets and reads published JSON snapshots from the linked projects. The profile workflows do not write to those source repositories.

## 1. Repository permissions

Open **Settings → Actions → General → Workflow permissions** and select **Read and write permissions**. The repository setting must permit the explicit `contents: write` permissions used by the workflows.

Each generated resource has its own concurrency lock. The movie shelf and GitHub activity feed are refreshed in one workflow because both edit `README.md`; the live dashboard, Metrics panels and contribution snake use separate locks. This avoids cancelling unrelated scheduled runs while still preventing two runs from rewriting the same output at once. The Python publisher stages only requested paths, rebases on the current remote branch and retries a bounded number of times. It never force-pushes.

## 2. Secrets

Only the Metrics workflow requires an additional secret:

- `METRICS_TOKEN`: a token that can read the profile owner's public user/repository information. Use the narrowest scopes accepted by the current Metrics action. Add it under **Settings → Secrets and variables → Actions**.

The live-data, movie-poster, blog-feed and contribution-snake workflows use the repository-provided `GITHUB_TOKEN` / `github.token`. The Snake action defaults to the action token and no longer depends on `METRICS_TOKEN`.

## 3. First run after upload

Open **Actions** and manually run the following workflows once:

1. **Live Profile Data** — reads the public ArzPulse and PySmartHome-PC JSON snapshots and refreshes `assets/live-dashboard.svg`.
2. **Profile Content Refresh** — selects up to four titles from IMDb Showcase, caches posters locally and refreshes the GitHub Atom activity feed in the same README update.
3. **Contribution Snake** — creates the animated light and dark contribution SVGs.
4. **Profile Metrics** — refreshes the GitHub account metrics panels; requires `METRICS_TOKEN`.

**Profile Health Check** runs for relevant pushes and pull requests. It validates local README references, required assets, SVG XML, the workflow contracts and Python unit tests.

## 4. Workflow schedules

All cron expressions use UTC. GitHub scheduled runs are best-effort and may start later than requested.

| Workflow | Output | Schedule | Secret |
|---|---|---|---|
| `live-profile-data.yml` | `assets/live-dashboard.svg` | Every 10 minutes | None |
| `featured-movies.yml` | README movie shelf, activity feed and `assets/posters/` | Twice daily at 05:23 and 17:23 UTC | None |
| `snake.yml` | `assets/snake.svg`, `assets/snake-dark.svg` | Daily at 04:17 UTC | None |
| `metrics.yml` | `metrics*.svg` panels | Daily at 03:00 UTC | `METRICS_TOKEN` |
| `profile-health.yml` | Validation only | Relevant pushes / PRs / manual | None |

The Snake workflow uses `Platane/snk` pinned to a full commit SHA. The generated SVG files are hosted in this repository, so the README does not depend on a third-party animation URL at render time.

## 5. Data feeds and freshness

| Display | Public source | What is shown |
|---|---|---|
| Bitcoin / BTC | `ArzPulse/docs/data/latest.json` | BTC/IRR quote, normalized from rial to toman |
| Ethereum / ETH | `ArzPulse/docs/data/latest.json` | ETH/IRR quote, normalized from rial to toman |
| 18K gold | `ArzPulse/docs/data/latest.json` | Derived 18K price per gram; freshness requires recent XAUT and USDT inputs |
| USDT | `ArzPulse/docs/data/latest.json` | USDT/IRR quote, normalized from rial to toman |
| Room 1 / Hub | `PySmartHome-PC/data/status.json` | Temperature, humidity, node state, latency and sample count |
| Room 2 / Sensor S3 | `PySmartHome-PC/data/status.json` | Temperature, humidity, node state, latency and sample count |
| Movie shelf | `imdb-showcase/docs/movies.json` and `docs/posters/` | Up to four titles selected using personal ratings, with local poster copies |

Market instruments are evaluated individually. A market quote older than 20 minutes is marked stale. The 18K gold value depends on both the XAUT and USDT source legs, so a stale dependency makes the derived value stale. Sensor readings older than 15 minutes are marked stale; an explicit offline flag remains offline. Missing or unreachable feeds are shown as unavailable rather than being replaced by invented values.

The profile refresh interval is a scheduled attempt, not a real-time guarantee. Source timestamps remain visible in the generated dashboard.

## 6. Universal Event Insights is a separate dashboard

The `github-page-insights` project collects events only from websites and applications that have explicitly integrated its SDK/API. Its dashboard is not a GitHub profile-view counter and does not directly instrument the rendered contents of this README. See the [project repository](https://github.com/mehrdadmb2/github-page-insights) for its Worker, D1, API and browser SDK setup.

## 7. Local validation and asset generation

Requirements: Python 3.10+ (the hosted workflows use Python 3.12). The profile scripts use only the Python standard library.

```bash
python scripts/check_profile.py
python -m unittest discover -s tests -v
python scripts/generate_visual_assets.py
```

Refresh the live snapshot and poster shelf together:

```bash
python scripts/generate_live_profile.py
```

Or run one part at a time:

```bash
python scripts/generate_live_profile.py --live-only
python scripts/generate_live_profile.py --movies-only
```

To publish generated assets from a local checkout, use the helper only after reviewing the changed files:

```bash
python scripts/commit_generated.py --message "chore(profile): refresh generated assets" --paths assets/live-dashboard.svg
```

The helper expects a GitHub Actions checkout or another clone with an `origin` remote and a resolvable target branch. It will not force-push.

## 8. README markers — do not remove

The `featured-movies.yml` workflow updates both marked sections in one checkout and one commit. Do not add a second workflow that edits `README.md` unless it is integrated into this pipeline.

```html
<!-- BLOG-POST-LIST:START -->
<!-- BLOG-POST-LIST:END -->

<!-- FEATURED-MOVIES:START -->
<!-- FEATURED-MOVIES:END -->
```

## 9. Troubleshooting

- **Live panel says unavailable:** open the public ArzPulse and PySmartHome JSON links. The source must be reachable and valid JSON.
- **BTC/ETH/USDT or gold says stale:** inspect the instrument's `fetchedAt` and `stale` properties in ArzPulse. For gold, also inspect the XAUT and USDT input records and `derivedStale.gold18K`.
- **A sensor says stale/offline:** inspect `generated_at`, `last_seen` and `online` in `PySmartHome-PC/data/status.json`.
- **Movie posters or the activity feed do not update:** run `Profile Content Refresh` manually and inspect the relevant step. The source collection must contain usable poster paths or URLs; if poster retrieval fails, the existing shelf is retained.
- **Snake did not refresh:** open the `Contribution Snake` run, inspect the Platane/snk action output and confirm `contents: write` is enabled. No personal token is required for this workflow.
- **Workflow cannot push:** confirm Actions are enabled, repository workflow permissions allow writes and the run is on the expected branch. Check the `commit_generated.py` log for fetch/rebase/push details.
- **Metrics images are blank:** check `METRICS_TOKEN`, its access scopes and the `Profile Metrics` job. That token is unrelated to live data and Snake.
- **Workflow appears delayed:** GitHub cron jobs are not guaranteed to begin at the exact minute. Check the run history and generated source timestamp rather than inferring freshness from the requested schedule.
