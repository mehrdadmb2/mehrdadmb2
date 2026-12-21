# Changelog

## 3.0.0 — Full profile and automation refresh

- Rebuilt the profile README with a stronger dark visual identity, a custom MB2 banner, technology artwork, eight illustrated project cards, structured navigation and clearer project descriptions.
- Added current project highlights for ArzPulse, PySmartHome-PC, NodeForge, Shiraz Atlas, GitHub Page Insights, OmniRoute / Claude Code Manager, Dual Ping Monitor, IMDb Showcase, RepoForge and Windows Network Repair.
- Expanded the live SVG dashboard to include BTC, ETH, 18K gold, USDT and two ESP32 sensor nodes with per-source freshness states.
- Improved market freshness logic so derived 18K gold is fresh only when both XAUT and USDT input feeds are fresh.
- Replaced the custom static contribution path with the real animated `Platane/snk` workflow and separately styled light/dark SVG outputs.
- Added a bounded generated-file publisher with remote fetch/rebase retries and no force-push behaviour.
- Consolidated the movie shelf and Atom activity feed into one README writer; resource-specific concurrency locks prevent duplicate runs while allowing independent SVG workflows to proceed.
- Added a first-party, standard-library Atom feed updater so README sections are committed together instead of relying on a second action that independently pushes the same file.
- Expanded profile health validation, generator tests, setup documentation and the PowerShell overlay installer.
- Removed the legacy contribution drawing script from the active workflow path. Snake no longer requires `METRICS_TOKEN`.
- Clarified that Universal Event Insights measures connected websites/apps, not GitHub profile README views.

## 2.0.0 — Profile redesign and cross-project data

- Rebuilt the profile README with local visual assets, live project data and an IMDb poster shelf.
- Added GitHub Actions workflows for live data and movie posters, generator tests and a PowerShell refresh helper.

## Previous versions

Earlier profile setup, visual assets and automation history are preserved in the repository's prior commit history.
