<div align="center">
  <a href="https://github.com/mehrdadmb2">
    <img src="assets/banner.svg" width="100%" alt="Mehrdad — Software engineering, IoT, automation and visual design">
  </a>
  <br><br>
  <a href="https://github.com/mehrdadmb2"><img src="https://img.shields.io/badge/GitHub-@mehrdadmb2-111827?style=for-the-badge&logo=github&logoColor=white" alt="GitHub profile"></a>
  <a href="https://mehrdadmb2.github.io/mehrdad-dev/"><img src="https://img.shields.io/badge/Portfolio-Explore-0F766E?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio"></a>
  <a href="https://mehrdadmb2.github.io/github-page-insights/"><img src="https://img.shields.io/badge/Analytics-Insights-0E7490?style=for-the-badge&logo=cloudflare&logoColor=white" alt="Analytics dashboard"></a>
  <a href="https://www.linkedin.com/in/mehrdad-mb-658520232"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="https://t.me/IIMehrdadII"><img src="https://img.shields.io/badge/Telegram-Message-229ED9?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a>
  <a href="mailto:game.developer.mb@gmail.com"><img src="https://img.shields.io/badge/Email-Contact-EA580C?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
  <br><br>
  <img src="assets/status.svg" width="100%" alt="Software engineering, embedded systems, data observability and visual design focus areas">
</div>

<details>
  <summary><b>⌘ Quick navigation</b></summary>
  <br>
  <a href="#about">About</a> ·
  <a href="#live-system">Live system</a> ·
  <a href="#observability">Observability</a> ·
  <a href="#featured-projects">Featured projects</a> ·
  <a href="#more-projects">More builds</a> ·
  <a href="#movie-shelf">Movie shelf</a> ·
  <a href="#toolkit">Toolkit</a> ·
  <a href="#github-analytics">GitHub analytics</a> ·
  <a href="#contributions">Contributions</a> ·
  <a href="#roadmap">Roadmap</a> ·
  <a href="#contact">Contact</a>
</details>

---

<a id="about"></a>
## `~/about $ whoami`

**Mehrdad** · `@mehrdadmb2` · Shiraz, Iran  
Computer Engineering — Software

I build practical software and connected systems across **automation, embedded IoT, backend services, data dashboards and visual engineering**. I enjoy taking a project from an early prototype to something that can be used, observed, tested and maintained.

My engineering priorities are reliability, clear interfaces, useful telemetry, maintainable code and graceful recovery when a device, API or network is unavailable. I prefer systems that explain their state instead of silently failing.

**Current focus:** Python and developer tooling · ESP32 and embedded systems · APIs and serverless automation · networking and Linux · data observability · Blender, Cinema 4D and SolidWorks.

> Learn continuously. Build practically. Ship reliably.

---

<a id="live-system"></a>
## `~/observability $ ./profile --live`

A compact snapshot of systems I build and operate. GitHub Actions refreshes this local SVG from public project feeds; the values are not simulated or hard-coded. Market quotes are normalized from rial to toman, while the IoT panel shows the latest published sensor snapshots.

<p align="center">
  <img src="assets/live-dashboard.svg" width="100%" alt="Cross-project dashboard with Bitcoin, Ethereum, gold, USDT and two ESP32 environmental sensor nodes">
</p>

<div align="center">
  <a href="https://github.com/mehrdadmb2/ArzPulse/blob/main/docs/data/latest.json"><img src="https://img.shields.io/badge/MARKET_FEED-ArzPulse-0F766E?style=flat-square&logo=github" alt="ArzPulse market feed"></a>
  <a href="https://github.com/mehrdadmb2/PySmartHome-PC/blob/main/data/status.json"><img src="https://img.shields.io/badge/DEVICE_FEED-PySmartHome-2563EB?style=flat-square&logo=espressif&logoColor=white" alt="PySmartHome status feed"></a>
  <a href="https://github.com/mehrdadmb2/imdb-showcase"><img src="https://img.shields.io/badge/COLLECTION-IMDb_Showcase-F59E0B?style=flat-square&logo=imdb&logoColor=white" alt="IMDb Showcase data"></a>
</div>

**Data integrity:** the panel reads ArzPulse's published market snapshot and PySmartHome-PC's published status file. Individual market instruments and sensor nodes are marked fresh, stale, offline or unavailable from their source timestamps and source flags. The profile refresh runs every 10 minutes on a best-effort GitHub Actions schedule; it does not guarantee real-time delivery. The IoT source also publishes its polling and publishing cadence when available.

**Open the systems:** [ArzPulse market terminal](https://mehrdadmb2.github.io/ArzPulse/) · [PySmartHome control center](https://mehrdadmb2.github.io/PySmartHome-PC/) · [IMDb Showcase](https://mehrdadmb2.github.io/imdb-showcase/)

---

<a id="observability"></a>
## `~/telemetry $ open --dashboard`

<a href="https://mehrdadmb2.github.io/github-page-insights/">
  <img src="assets/cards/github-page-insights.svg" width="100%" alt="GitHub Page Insights — universal website and application analytics dashboard">
</a>

**GitHub Page Insights / Universal Event Insights** is my event-driven analytics platform for connected websites, GitHub Pages projects, APIs and applications. Its dashboard brings together traffic trends, visitor and session activity, browser / OS / device breakdowns, country intelligence, page rankings, event history and API health checks.

- **Live dashboard:** [Open Analytics Command Center](https://mehrdadmb2.github.io/github-page-insights/)
- **Source code:** [mehrdadmb2/github-page-insights](https://github.com/mehrdadmb2/github-page-insights)
- **Architecture:** browser or application SDK → Cloudflare Worker → D1 storage and optional GitHub archive → GitHub Pages dashboard.

The collector is request-driven: a connected site sends a pageview or application event to the Worker. This profile README itself is not instrumented, so the dashboard reports only platforms that have explicitly integrated the SDK; it should not be interpreted as a counter for GitHub profile views.

---

<a id="featured-projects"></a>
## `~/projects $ tree --featured`

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/mehrdadmb2/ArzPulse"><img src="assets/cards/arzpulse.svg" width="100%" alt="ArzPulse project artwork"></a>
      <b><a href="https://github.com/mehrdadmb2/ArzPulse">ArzPulse</a></b><br>
      <sub>Market intelligence · crypto and gold quotes · historical data · React dashboard · Telegram automation on Cloudflare Workers</sub><br>
      <a href="https://mehrdadmb2.github.io/ArzPulse/"><img src="https://img.shields.io/badge/OPEN_TERMINAL-↗-0F766E?style=flat-square" alt="Open ArzPulse"></a>
      <a href="https://github.com/mehrdadmb2/ArzPulse/stargazers"><img src="https://img.shields.io/github/stars/mehrdadmb2/ArzPulse?style=flat-square&label=stars" alt="ArzPulse stars"></a>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/mehrdadmb2/PySmartHome-PC"><img src="assets/cards/pysmarthome-pc.svg" width="100%" alt="PySmartHome-PC project artwork"></a>
      <b><a href="https://github.com/mehrdadmb2/PySmartHome-PC">PySmartHome-PC</a></b><br>
      <sub>Local-first smart home · ESP32 sensors · Python server · CSV history · local and online dashboards · resilient GitHub sync</sub><br>
      <a href="https://mehrdadmb2.github.io/PySmartHome-PC/"><img src="https://img.shields.io/badge/OPEN_DASHBOARD-↗-2563EB?style=flat-square" alt="Open PySmartHome dashboard"></a>
      <a href="https://github.com/mehrdadmb2/PySmartHome-PC/stargazers"><img src="https://img.shields.io/github/stars/mehrdadmb2/PySmartHome-PC?style=flat-square&label=stars" alt="PySmartHome stars"></a>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/mehrdadmb2/NodeForge"><img src="assets/cards/nodeforge.svg" width="100%" alt="NodeForge project artwork"></a>
      <b><a href="https://github.com/mehrdadmb2/NodeForge">NodeForge</a></b><br>
      <sub>Protocol-aware V2Ray subscription parser · batch renaming · live protocol counters · export tooling · desktop and web workflows</sub><br>
      <a href="https://mehrdadmb2.github.io/NodeForge/"><img src="https://img.shields.io/badge/OPEN_TOOL-↗-7C3AED?style=flat-square" alt="Open NodeForge"></a>
      <a href="https://github.com/mehrdadmb2/NodeForge/stargazers"><img src="https://img.shields.io/github/stars/mehrdadmb2/NodeForge?style=flat-square&label=stars" alt="NodeForge stars"></a>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/mehrdadmb2/shiraz-atlas"><img src="assets/cards/shiraz-atlas.svg" width="100%" alt="Shiraz Atlas project artwork"></a>
      <b><a href="https://github.com/mehrdadmb2/shiraz-atlas">Shiraz Atlas</a></b><br>
      <sub>Map-first local discovery · saved places · route planning · trip journal · GitHub Pages dashboard and Telegram bot</sub><br>
      <a href="https://mehrdadmb2.github.io/shiraz-atlas/"><img src="https://img.shields.io/badge/EXPLORE_MAP-↗-EA580C?style=flat-square" alt="Open Shiraz Atlas"></a>
      <a href="https://github.com/mehrdadmb2/shiraz-atlas/stargazers"><img src="https://img.shields.io/github/stars/mehrdadmb2/shiraz-atlas?style=flat-square&label=stars" alt="Shiraz Atlas stars"></a>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/mehrdadmb2/omniroute-claude-code-manager"><img src="assets/cards/omniroute-manager.svg" width="100%" alt="OmniRoute Manager project artwork"></a>
      <b><a href="https://github.com/mehrdadmb2/omniroute-claude-code-manager">OmniRoute / Claude Code Manager</a></b><br>
      <sub>Windows PowerShell manager · component monitoring · WinGet-first installation · diagnostics · verified backup and restore</sub><br>
      <a href="https://github.com/mehrdadmb2/omniroute-claude-code-manager"><img src="https://img.shields.io/badge/VIEW_SOURCE-↗-2563EB?style=flat-square" alt="Open OmniRoute Manager source"></a>
      <a href="https://github.com/mehrdadmb2/omniroute-claude-code-manager/stargazers"><img src="https://img.shields.io/github/stars/mehrdadmb2/omniroute-claude-code-manager?style=flat-square&label=stars" alt="OmniRoute Manager stars"></a>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/mehrdadmb2/dual-ping-monitor"><img src="assets/cards/dual-ping-monitor.svg" width="100%" alt="Dual Ping Monitor project artwork"></a>
      <b><a href="https://github.com/mehrdadmb2/dual-ping-monitor">Dual Ping Monitor</a></b><br>
      <sub>Multi-provider uptime checks · latency history · GitHub Actions and Cloudflare Workers · analytics dashboard</sub><br>
      <a href="https://mehrdadmb2.github.io/dual-ping-monitor/"><img src="https://img.shields.io/badge/OPEN_MONITOR-↗-7C3AED?style=flat-square" alt="Open Dual Ping Monitor"></a>
      <a href="https://github.com/mehrdadmb2/dual-ping-monitor/stargazers"><img src="https://img.shields.io/github/stars/mehrdadmb2/dual-ping-monitor?style=flat-square&label=stars" alt="Dual Ping Monitor stars"></a>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/mehrdadmb2/github-page-insights"><img src="assets/cards/github-page-insights.svg" width="100%" alt="GitHub Page Insights project artwork"></a>
      <b><a href="https://github.com/mehrdadmb2/github-page-insights">GitHub Page Insights</a></b><br>
      <sub>Universal event collection · Cloudflare Worker · D1 analytics · optional GitHub archive · browser and device intelligence</sub><br>
      <a href="https://mehrdadmb2.github.io/github-page-insights/"><img src="https://img.shields.io/badge/OPEN_ANALYTICS-↗-0F766E?style=flat-square" alt="Open GitHub Page Insights"></a>
      <a href="https://github.com/mehrdadmb2/github-page-insights/stargazers"><img src="https://img.shields.io/github/stars/mehrdadmb2/github-page-insights?style=flat-square&label=stars" alt="GitHub Page Insights stars"></a>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/mehrdadmb2/imdb-showcase"><img src="assets/cards/imdb-showcase.svg" width="100%" alt="IMDb Showcase project artwork"></a>
      <b><a href="https://github.com/mehrdadmb2/imdb-showcase">IMDb Showcase</a></b><br>
      <sub>Personal film library · ratings · poster archive · collection analytics · Telegram notifications</sub><br>
      <a href="https://mehrdadmb2.github.io/imdb-showcase/"><img src="https://img.shields.io/badge/OPEN_LIBRARY-↗-D97706?style=flat-square" alt="Open IMDb Showcase"></a>
      <a href="https://github.com/mehrdadmb2/imdb-showcase/stargazers"><img src="https://img.shields.io/github/stars/mehrdadmb2/imdb-showcase?style=flat-square&label=stars" alt="IMDb Showcase stars"></a>
    </td>
  </tr>
</table>

<a id="more-projects"></a>
### More builds

| Project | Focus |
|---|---|
| [Mehrdad Dev](https://mehrdadmb2.github.io/mehrdad-dev/) | Interactive portfolio, project hub and developer profile. |
| [SmartHome Hybrid IoT](https://github.com/mehrdadmb2/SmartHome-Hybrid-IoT) | Multi-node ESP32 telemetry, Arduino RFID access, SD logging and offline-safe home automation. |
| [V2ray_Sub](https://github.com/mehrdadmb2/V2ray_Sub) | Subscription processing, automated publishing and Telegram / Cloudflare integrations. |
| [Peugeot 206 Garage](https://github.com/mehrdadmb2/peugeot-206-garage) | Vehicle maintenance, fuel records, expenses and a Telegram-connected dashboard. |
| [GitHub Profile Studio](https://github.com/mehrdadmb2/github-profile-studio) | Reusable profile visuals, dynamic components and README tooling. |
| [RepoForge](https://github.com/mehrdadmb2/repoforge) | Cloudflare-powered GitHub repository manager with Telegram controls, a live dashboard, ZIP uploads, change previews and automatic backups. |
| [Windows Network Repair](https://github.com/mehrdadmb2/Windows-Network-Repair) | PowerShell diagnostics and guided repair for Windows network discovery and SMB sharing, with backup and restore support. |

---

<a id="movie-shelf"></a>
## `~/cinema $ ./shelf --top-rated`

A rotating preview of my personal IMDb Showcase collection. Featured entries are selected from the latest published dataset using my personal ratings. Posters are cached inside this repository, so the profile does not rely on unstable third-party hotlinks.

<!-- FEATURED-MOVIES:START -->

<div align="center">
<table>
<tr>
<td align="center" width="25%"><a href="https://www.imdb.com/title/tt43749709/"><img src="assets/posters/featured-tt43749709.webp" width="126" alt="Grand Theft Auto VI: An Extended Look poster"></a><br><b><a href="https://www.imdb.com/title/tt43749709/">Grand Theft Auto VI: An Extended Look</a></b><br><sub>2026 · Personal ★ 10.0/10</sub></td>
<td align="center" width="25%"><a href="https://www.imdb.com/title/tt37536381/"><img src="assets/posters/featured-tt37536381.webp" width="126" alt="Takopi&#x27;s Original Sin: 2016-nen no kimitachi e poster"></a><br><b><a href="https://www.imdb.com/title/tt37536381/">Takopi&#x27;s Original Sin: 2016-nen no kimitachi e</a></b><br><sub>2025 · Personal ★ 10.0/10</sub></td>
<td align="center" width="25%"><a href="https://www.imdb.com/title/tt12650854/"><img src="assets/posters/featured-tt12650854.webp" width="126" alt="Cyberpunk: Edgerunners: My Moon My Man / Watashi no tsuki, watashi no koi poster"></a><br><b><a href="https://www.imdb.com/title/tt12650854/">Cyberpunk: Edgerunners: My Moon My Man / Watashi no tsuki, watashi no koi</a></b><br><sub>2022 · Personal ★ 10.0/10</sub></td>
<td align="center" width="25%"><a href="https://www.imdb.com/title/tt31804612/"><img src="assets/posters/featured-tt31804612.webp" width="126" alt="The Last of Us: Through the Valley poster"></a><br><b><a href="https://www.imdb.com/title/tt31804612/">The Last of Us: Through the Valley</a></b><br><sub>2025 · Personal ★ 10.0/10</sub></td>
</tr>
</table>
<sub>Selected from the latest published IMDb Showcase dataset · <a href="https://mehrdadmb2.github.io/imdb-showcase/">Open the full library ↗</a></sub>
</div>
<!-- FEATURED-MOVIES:END -->

---

<a id="toolkit"></a>
## `~/toolkit $ neofetch --engineering`

<div align="center">
  <img src="assets/stack.svg" width="100%" alt="Selected technology groups across languages, embedded systems, backend and creative engineering">
  <br><br>
  <img src="https://skillicons.dev/icons?i=python,cpp,cs,js,html,css,nodejs,dotnet,sqlite,mysql,git,github,docker,linux,powershell,vscode,visualstudio,blender,arduino&perline=10" alt="Python, C++, C sharp, JavaScript, HTML, CSS, Node.js, .NET, SQLite, MySQL, Git, GitHub, Docker, Linux, PowerShell, Visual Studio, Blender and Arduino">
</div>

<details>
  <summary><b>Detailed engineering map</b></summary>
  <br>

  | Area | Tools and technologies |
  |---|---|
  | **Languages & web** | Python · C · C++ · C# · JavaScript · HTML · CSS |
  | **Embedded & IoT** | ESP32 · ESP32-S3 · Arduino · Raspberry Pi · DHT22 · OLED · RFID · SPI · I²C |
  | **Backend & APIs** | .NET · Node.js · Flask · REST APIs · Cloudflare Workers |
  | **Data** | SQLite · MySQL · Microsoft SQL Server · JSON · CSV |
  | **Systems & DevOps** | Git · GitHub Actions · Docker · Linux · Bash · PowerShell · Windows · networking |
  | **3D & engineering** | Blender · Cinema 4D · SolidWorks · modeling · rendering · visual effects |

</details>

---

<a id="github-analytics"></a>
## `~/github $ ./metrics --overview`

<p align="center">
  <img src="metrics.svg" width="100%" alt="GitHub profile overview, repository activity and contribution metrics">
</p>

<details>
  <summary><b>Language fingerprint</b></summary>
  <p align="center"><img src="metrics.languages.svg" width="100%" alt="Programming language activity"></p>
</details>

<details>
  <summary><b>Contribution terrain</b></summary>
  <p align="center"><img src="metrics.isocalendar.svg" width="100%" alt="Isometric annual contribution calendar"></p>
  <p align="center"><img src="metrics.calendar.svg" width="100%" alt="Full contribution history"></p>
</details>

<details>
  <summary><b>Coding habits and recent activity</b></summary>
  <p align="center"><img src="metrics.habits.svg" width="100%" alt="Coding habits"></p>
  <p align="center"><img src="metrics.activity.svg" width="100%" alt="Recent GitHub activity"></p>
  <p align="center"><img src="metrics.lines.svg" width="100%" alt="Lines changed over time"></p>
</details>

<details>
  <summary><b>Repositories, notable work and achievements</b></summary>
  <p align="center"><img src="metrics.repositories.svg" width="100%" alt="Repository landscape"></p>
  <p align="center"><img src="metrics.notable.svg" width="100%" alt="Notable contributions"></p>
  <p align="center"><img src="metrics.achievements.svg" width="100%" alt="GitHub achievements"></p>
  <p align="center"><a href="https://github.com/mehrdadmb2?tab=achievements">Open GitHub achievements ↗</a></p>
</details>

<sub>GitHub Metrics is generated separately from the website analytics dashboard above. It summarizes GitHub account activity; Universal Event Insights measures only websites and apps that have integrated its event collector.</sub>

---

<a id="contributions"></a>
## `~/contributions $ ./snake --watch`

A real animated contribution-grid snake generated from GitHub's contribution calendar with **[Platane/snk](https://github.com/Platane/snk)**. Its path solver turns the contribution cells into a playable-style eating animation rather than a static line drawn over the calendar. The workflow creates two locally hosted SVGs with separate light and dark palettes, verifies both outputs, and publishes only changed files. It runs daily and can also be started manually from the Actions tab.

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/snake-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/snake.svg">
    <img src="assets/snake.svg" width="100%" alt="Animated GitHub contribution snake game">
  </picture>
</div>

---

<a id="roadmap"></a>
## `~/roadmap $ cat roadmap.yml`

| Current engineering focus | Next direction |
|---|---|
| Improve ESP32 communication, telemetry quality and offline recovery | Production-ready local-first IoT systems |
| Build reliable API integrations and observable data pipelines | Reusable services and data products |
| Strengthen Windows developer tooling, installers and recovery paths | Better cross-platform developer utilities |
| Expand route planning, dashboards and automation workflows | Connected products with clear operational visibility |
| Improve 3D modeling, rendering and visual storytelling | More advanced real-time and product visualization |

---

<a id="support"></a>
## `~/support $ ./donate --safe`

Support helps fund hardware experiments, software projects, open-source tooling and future prototypes.

<details>
  <summary><b>Donation networks and QR codes</b></summary>
  <br>

  > **Network safety:** verify the blockchain, network and asset before sending. Never send an asset through a different network because an address format looks similar.

  | Network | Asset | Address | QR |
  |:---:|:---:|---|:---:|
  | **TON** | TON / compatible token | `UQBQU9KnjwIsdSGwG08b3L43Vy_wPlCg_3FaK9m4N2Toj84k` | <img src="assets/qr/ton.svg" width="76" alt="TON QR code"> |
  | **TRON** | USDT / TRC20 | `TYbqxzEWrvYPnLvGtk6JY6Sbh8DMqfjcYq` | <img src="assets/qr/trc20-usdt.svg" width="76" alt="TRC20 USDT QR code"> |
  | **Ethereum** | ETH / ERC20 | `0x968C2fD883a2004276f5e627Fe38654137601c51` | <img src="assets/qr/ethereum.svg" width="76" alt="Ethereum QR code"> |
  | **Bitcoin** | BTC | `bc1q6knq0g4w9axt7t204y3e4hk4kz4zkh8vxj2e3a` | <img src="assets/qr/bitcoin.svg" width="76" alt="Bitcoin QR code"> |
  | **Solana** | SOL / SPL | `7otC7qwCWqmrzbVA3XykjsZHbuKgrqaP2hE25NnByRDP` | <img src="assets/qr/solana.svg" width="76" alt="Solana QR code"> |
  | **BNB Smart Chain** | BNB / BEP20 | `0x968C2fD883a2004276f5e627Fe38654137601c51` | <img src="assets/qr/bnb.svg" width="76" alt="BNB QR code"> |
  | **Polygon** | POL / compatible token | `0x968C2fD883a2004276f5e627Fe38654137601c51` | <img src="assets/qr/polygon.svg" width="76" alt="Polygon QR code"> |
  | **TRON** | TRX / TRC20 | `TGYN1zzeGUjuXipVPvS4gTUivQyAu7GNUm` | <img src="assets/qr/tron.svg" width="76" alt="TRON QR code"> |
</details>

<div align="center">
  <a href="https://github.com/sponsors/mehrdadmb2"><img src="https://img.shields.io/badge/GitHub_Sponsors-Support-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white" alt="GitHub Sponsors"></a>
  <a href="https://www.buymeacoffee.com/mehrdadmb2"><img src="https://img.shields.io/badge/Buy_Me_A_Coffee-Support-FFDD00?style=for-the-badge&logo=buy-me-a-coffee&logoColor=111318" alt="Buy Me a Coffee"></a>
</div>

---

<a id="contact"></a>
## `~/connect $ ./open-channel`

| Channel | Best for | Contact |
|---|---|---|
| **Email** | Private or detailed communication | [game.developer.mb@gmail.com](mailto:game.developer.mb@gmail.com) |
| **Telegram** | Quick messages and collaboration | [@IIMehrdadII](https://t.me/IIMehrdadII) |
| **GitHub** | Code, issues and pull requests | [@mehrdadmb2](https://github.com/mehrdadmb2) |
| **LinkedIn** | Professional networking | [Mehrdad MB](https://www.linkedin.com/in/mehrdad-mb-658520232) |
| **Instagram** | Visual and informal contact | [@_._.m._.b](https://instagram.com/_._.m._.b) |
| **X** | Public updates | [@__Mehrdad_](https://x.com/__Mehrdad_) |
| **Discord** | Community and real-time chat | [0mehrdad0](https://discord.gg/0mehrdad0) |

<details>
  <summary><b>Open the GitHub contact form</b></summary>

  For project ideas, technical questions, collaboration or open-source work, use the structured [Contact / Collaboration Form](https://github.com/mehrdadmb2/mehrdadmb2/issues/new?template=contact.yml).

  Do not include passwords, API keys, private tokens, authentication cookies, wallet seed phrases or other confidential information.
</details>

---

## `~/activity $ tail -n 6 latest.log`

<!-- BLOG-POST-LIST:START -->
- [mehrdadmb2 pushed github-page-insights](https://github.com/mehrdadmb2/github-page-insights/compare/441f2205ac...3cf663d987)
- [mehrdadmb2 pushed dual-ping-monitor](https://github.com/mehrdadmb2/dual-ping-monitor/compare/e7ceefc031...e7f171068b)
- [mehrdadmb2 pushed github-page-insights](https://github.com/mehrdadmb2/github-page-insights/compare/a519d3defd...91580328ae)
- [mehrdadmb2 pushed github-page-insights](https://github.com/mehrdadmb2/github-page-insights/compare/32af28f5dd...9582d4f047)
- [mehrdadmb2 pushed dual-ping-monitor](https://github.com/mehrdadmb2/dual-ping-monitor/compare/67f177081d...c29ab34a86)
- [mehrdadmb2 pushed dual-ping-monitor](https://github.com/mehrdadmb2/dual-ping-monitor/compare/8b521e420d...f182eefc2b)
<!-- BLOG-POST-LIST:END -->

<div align="center">
  <img src="assets/footer.svg" width="100%" alt="Build, measure, improve">
  <sub>Profile visuals and cross-project telemetry are generated from public repository data · source freshness is shown in the live panel.</sub>
</div>
