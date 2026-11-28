<!--
  Claude SEO Toolkit: SEO audit plugin for Claude Code, maintained by Ajay K. (itsme-akay).
  Based on claude-seo by Agrici Daniel (MIT licensed).
  Technical SEO, Core Web Vitals, E-E-A-T, Schema.org, AI search (GEO), local SEO, e-commerce and international SEO.
  29 sub-skills and 20 specialist agents. MIT licensed.
-->

<img src="assets/readme/v3/hero.svg" width="1200" height="420" alt="Claude SEO: rank in Google, get cited by AI. Three bots climb from #48 to #1 by fixing crawl, speed, schema, AI access and authority, then Google, ChatGPT, Perplexity, Gemini and Claude cite the site." />

<h1 align="center">Claude SEO Toolkit</h1>

<p align="center">
  <b>Free, open-source SEO audits inside <a href="https://claude.com/product/claude-code">Claude Code</a>.</b><br />
  Rank higher in Google and get cited by AI search.
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#whats-different-in-this-toolkit">What's different</a> ·
  <a href="#see-it-in-action">Demo</a> ·
  <a href="#meet-the-team">Team</a> ·
  <a href="#commands">Commands</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="#maintainer-and-credits">Credits</a>
</p>

<p align="center">
  <a href="https://claude.com/product/claude-code"><img src="https://img.shields.io/badge/Claude%20Code-Plugin-blue" alt="Claude Code plugin" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT" /></a>
  <a href="tests/"><img src="https://img.shields.io/badge/tests-4303%20passing-brightgreen" alt="Tests" /></a>
  <a href="https://github.com/itsme-akay/claude-seo-toolkit"><img src="https://img.shields.io/github/stars/itsme-akay/claude-seo-toolkit?style=flat" alt="GitHub stars" /></a>
</p>

**Claude SEO Toolkit is a free SEO plugin for Claude Code.** Give it any website and it runs a full SEO audit in 10 to 15 minutes, then hands you a clear action plan, sorted by what matters most.

It checks everything a good SEO consultant would:

- **Technical SEO.** Crawlability, indexing, sitemaps, robots.txt, redirects, page speed and Core Web Vitals.
- **Content quality.** E-E-A-T (experience, expertise, authority and trust), thin pages and topic coverage.
- **Structured data.** Finds, validates and writes Schema.org markup for rich results.
- **AI search (GEO).** How likely Google AI Overviews, AI Mode, ChatGPT, Perplexity and Gemini are to cite your pages.
- **Local and e-commerce SEO.** Google Business Profile, reviews, map pack, product pages and international sites.

It is built from 29 sub-skills and 20 specialist agents, and up to 17 agents work on your site at the same time. Every recommendation explains why it matters and how you will know it worked.

## What's different in this toolkit

This toolkit is maintained by [Ajay K.](https://github.com/itsme-akay) and builds on the open-source [claude-seo](https://github.com/AgriciDaniel/claude-seo) project. The SEO checks are the same. The changes are in how it installs on your machine:

- **Your own skills are safe.** The installer keeps a list of everything it installs. If you already have a skill or agent with the same name, it is moved to a dated backup folder instead of being overwritten.
- **Uninstall removes only what it installed.** Your own `seo-*` skills and agents are left alone.
- **Clear install errors.** If the download fails, you see the real reason and nothing in `~/.claude` is changed.
- **Installs from your checkout.** Running `install.sh` from a clone of this repository installs that clone, so the version you reviewed is the version you get.
- **Tests run from a zip.** The test suite no longer needs a git checkout.

## See it in action

Type `/seo` in Claude Code to see every command:

![Claude SEO /seo command demo in the Claude Code terminal](screenshots/seo-command-demo.gif)

Run a full audit and watch the agents fan out across the site:

![Claude SEO /seo audit demo: parallel agents producing a prioritized action plan](screenshots/seo-audit-demo.gif)

## Meet the team

<img src="assets/readme/v3/team.svg" width="1200" height="420" alt="The Claude SEO team: 19 of the 20 specialist agents on a website, each standing on the part it checks, shown one at a time with its role, model, ability and command." />

<details>
<summary><b>All 20 agents</b></summary>
<br />

| Agent | Role | Model | Command |
|---|---|---|---|
| `seo-technical` | Technical SEO Lead | Sonnet | `/seo technical` |
| `seo-content` | Content Editor | Opus | `/seo content` |
| `seo-schema` | Structured Data Engineer | Sonnet | `/seo schema` |
| `seo-sitemap` | Sitemap Architect | Sonnet | `/seo sitemap` |
| `seo-performance` | Performance Engineer | Sonnet | `/seo audit` |
| `seo-visual` | Visual QA | Sonnet | `/seo audit` |
| `seo-geo` | AI Search Analyst | Opus | `/seo geo` |
| `seo-agentic` | Agent Readiness Analyst | Sonnet | `/seo agentic` |
| `seo-local` | Local SEO Specialist | Sonnet | `/seo local` |
| `seo-maps` | Maps Analyst | Sonnet | `/seo maps` |
| `seo-google` | Google Data Analyst | Sonnet | `/seo google` |
| `seo-backlinks` | Link Analyst | Sonnet | `/seo backlinks` |
| Live data (extension) | Live Data Analyst | Sonnet | `/seo audit` |
| `seo-image-gen` | Image Producer (extension) | Sonnet | `/seo image-gen` |
| `seo-posthog` | PostHog Analyst (extension) | Sonnet | `/seo posthog` |
| `seo-cluster` | Topic Strategist | Opus | `/seo cluster` |
| `seo-sxo` | Search Experience Designer | Opus | `/seo sxo` |
| `seo-drift` | Change Monitor | Opus | `/seo drift` |
| `seo-ecommerce` | E-commerce Specialist | Sonnet | `/seo ecommerce` |
| `seo-flow` | FLOW Strategist | Sonnet | `/seo flow` |

</details>

**Built for:**

- **SEO agencies** that want weekly audits for every client instead of quarterly ones, with change monitoring to catch problems in between.
- **In-house SEO teams** at SaaS, publishing and e-commerce companies that want a second pair of eyes before every review, AI search included.
- **Freelance SEO consultants** who want to run an audit on the first call and show a real score and the top fixes before writing a proposal.

## Commands

<img src="assets/readme/v3/map.svg" width="1200" height="420" alt="The six groups of SEO commands on a map: audits, technical SEO, content, schema and AI search, local and commerce, and extensions. The crew walks the path and each of the 30 commands is ticked off." />

30 core and extension commands in six groups. Open one to see what is inside; a few more extension commands are in the [full command reference](docs/COMMANDS.md).

<details>
<summary><b>Audits and Planning</b> (5 commands)</summary>
<ul><li><code>/seo setup</code>: Create or refresh the isolated Python runtime and Chromium</li><li><code>/seo doctor</code>: Check runtime readiness without changing the system</li><li><code>/seo audit &lt;url&gt;</code>: Full website audit with parallel agents</li><li><code>/seo page &lt;url&gt;</code>: Deep single-page analysis</li><li><code>/seo plan &lt;type&gt;</code>: Strategic SEO planning (saas, local, ecommerce, publisher, agency)</li></ul>
</details>
<details>
<summary><b>Technical SEO</b> (7 commands)</summary>
<ul><li><code>/seo technical &lt;url&gt;</code>: Technical SEO audit across 9 categories</li><li><code>/seo sitemap &lt;url | generate&gt;</code>: Analyze or generate XML sitemaps</li><li><code>/seo images &lt;url&gt;</code>: Image optimization analysis</li><li><code>/seo hreflang &lt;url&gt;</code>: Hreflang and i18n SEO audit and generation</li><li><code>/seo programmatic &lt;url&gt;</code>: Programmatic SEO analysis and planning</li><li><code>/seo google [command]</code>: Google SEO APIs: GSC, PageSpeed, CrUX, Indexing, GA4, PDF reports</li><li><code>/seo drift baseline | compare | history &lt;url&gt;</code>: SEO drift monitoring with SQLite snapshots</li></ul>
</details>
<details>
<summary><b>Content and E-E-A-T</b> (6 commands)</summary>
<ul><li><code>/seo content &lt;url&gt;</code>: E-E-A-T and content quality analysis</li><li><code>/seo content-brief &lt;topic&gt;</code>: Content brief: target keywords, outline, internal links</li><li><code>/seo cluster &lt;keyword&gt;</code>: SERP-based semantic clustering</li><li><code>/seo sxo &lt;url&gt;</code>: Search Experience Optimization: page type, user stories, personas</li><li><code>/seo flow [stage]</code>: FLOW framework prompts (CC BY 4.0, evidence-led)</li><li><code>/seo competitor-pages &lt;url&gt;</code>: Competitor comparison page generation</li></ul>
</details>
<details>
<summary><b>Schema and AI Search</b> (3 commands)</summary>
<ul><li><code>/seo schema &lt;url&gt;</code>: Detect, validate and generate Schema.org markup</li><li><code>/seo geo &lt;url&gt;</code>: AI Overviews and Generative Engine Optimization</li><li><code>/seo agentic &lt;url&gt;</code>: Agent readiness: Lighthouse Agentic Browsing X/N, AI agent access, llms.txt, Markdown, WebMCP</li></ul>
</details>
<details>
<summary><b>Local, Links, Commerce</b> (4 commands)</summary>
<ul><li><code>/seo local &lt;url&gt;</code>: Local SEO: GBP, citations, reviews, map pack</li><li><code>/seo maps [command]</code>: Maps intelligence: geo-grid, GBP audit, reviews, competitors</li><li><code>/seo backlinks &lt;url&gt;</code>: Backlink profile analysis (Moz, Bing, Common Crawl)</li><li><code>/seo ecommerce &lt;url&gt;</code>: E-commerce SEO and marketplace intelligence</li></ul>
</details>
<details>
<summary><b>Extensions</b> (5 commands)</summary>
<ul><li><code>/seo image-gen [use-case]</code>: AI image generation for SEO assets</li><li><code>/seo seranking [command]</code>: AI Share-of-Voice across ChatGPT, Gemini, Perplexity, AI Overviews, AI Mode</li><li><code>/seo profound [command]</code>: LLM citation tracking with time-series data</li><li><code>/seo bing [command] &lt;url&gt;</code>: Bing Webmaster Tools + IndexNow URL submission</li><li><code>/seo unlighthouse &lt;url&gt;</code>: Multi-page Lighthouse runner, runs locally</li></ul>
</details>

## How an audit works

1. **It learns your site.** The toolkit detects the type of business (SaaS, local, e-commerce, publisher or agency) and adjusts its checks.
2. **The team fans out.** Up to 17 specialist agents audit the site in parallel: technical, content, schema, speed, AI search and more.
3. **You get a plan, not a pile of warnings.** Findings are scored and sorted into a prioritized action plan. Each recommendation says what it is based on, what it depends on and how you will know it worked.

Reports are saved as Markdown, and `/seo google report` turns them into a polished PDF.

<details>
<summary><b>Example report</b>: the start of a schema audit</summary>

```markdown
# Schema Markup Report: example.com/about

| Metric              | Value                                       |
|---------------------|---------------------------------------------|
| JSON-LD Blocks      | 3                                           |
| Schema Types        | Organization, WebSite, SoftwareApplication  |
| Critical Issues     | 2                                           |
| Warnings            | 5                                           |
| Passed Checks       | 18                                          |
| Overall Grade       | B+ (solid foundation, actionable gaps)      |

**Critical Issue:** The `founder` property lists only one founder.
The page also shows a co-founder who is missing from the schema.
This content-schema mismatch can confuse search engines.
```

</details>

Want the details? Read the [methodology](skills/seo/references/thinking-framework.md) and the [architecture](docs/ARCHITECTURE.md).

## Install

<img src="assets/readme/v3/install.svg" width="1200" height="420" alt="Installing Claude SEO: add the marketplace, install the plugin, 29 skills and 20 agents arrive, /seo setup readies the browser, then /seo audit starts the first level." />

You need [Claude Code](https://claude.com/product/claude-code) 1.0.33 or newer. Run these three commands inside it:

```bash
/plugin marketplace add itsme-akay/claude-seo-toolkit
/plugin install claude-seo@agricidaniel-claude-seo
/seo setup
```

The marketplace keeps its original name, `agricidaniel-claude-seo`, so the second command reads the same as upstream.

`/seo setup` prepares everything the toolkit needs (its own Python environment and a headless browser) without touching the rest of your system. Run `/seo doctor` any time to check it.

<details>
<summary><b>Manual install: macOS and Linux</b></summary>
<br />

<img src="assets/readme/v3/plat-unix.svg" width="1200" height="260" alt="Manual install: macOS and Linux: the install typed out in a terminal" />

```bash
git clone --depth 1 https://github.com/itsme-akay/claude-seo-toolkit.git
bash claude-seo-toolkit/install.sh
```

The installer uses the files in your clone, so you can read them before you run it. It keeps a list of what it installs in `~/.claude/skills/seo/.claude-seo-manifest`, and anything of yours with the same name goes to `~/.claude/claude-seo-backup-<date>/`.

</details>

<details>
<summary><b>Manual install: Windows (PowerShell)</b></summary>
<br />

<img src="assets/readme/v3/plat-win.svg" width="1200" height="260" alt="Manual install: Windows (PowerShell): the install typed out in a terminal" />

```powershell
git clone --depth 1 https://github.com/itsme-akay/claude-seo-toolkit.git
powershell -ExecutionPolicy Bypass -File claude-seo-toolkit\install.ps1
```

> **Why `git clone` instead of `irm | iex`?** Claude Code's own security guardrails flag `irm ... | iex` as a supply chain risk: downloading and executing remote code without verification. The `git clone` approach lets you inspect `install.ps1` before running it.
>
> The Windows installer has not had the backup and manifest changes yet. It still downloads the upstream release and overwrites same-named skills.

</details>

**Your first audit:**

```bash
claude                                   # start Claude Code

/seo audit https://example.com           # full site audit with a prioritized plan
/seo page https://example.com/pricing    # one page, in depth
/seo geo https://example.com             # how ready you are for AI search
/seo schema https://example.com          # check and generate structured data
/seo local https://example.com           # local SEO and Google Business Profile
```

## FAQ

<details>
<summary><b>What is Claude SEO Toolkit?</b></summary>
<br />

A free, open-source SEO audit tool that runs inside Claude Code. It checks technical SEO, Core Web Vitals, content quality, Schema.org structured data, AI search readiness, local SEO, e-commerce and international SEO, then gives you a prioritized action plan. It follows Google's own documentation, including the [AI Optimization Guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).

</details>

<details>
<summary><b>Is it really free?</b></summary>
<br />

Yes. It is MIT licensed, with no per-site pricing, no usage limits and no tracking. You only need Claude Code. A few optional extensions connect to paid services where you bring your own account, but everything works without them.

</details>

<details>
<summary><b>How is it related to claude-seo?</b></summary>
<br />

It started as a fork of [claude-seo](https://github.com/AgriciDaniel/claude-seo) by Agrici Daniel. The audit skills and agents come from that project. This toolkit adds the safer install and uninstall described above and is maintained separately.

</details>

<details>
<summary><b>Do I need API keys?</b></summary>
<br />

No. The toolkit works out of the box. If you want real field data, you can connect free Google APIs (PageSpeed Insights, Chrome UX Report, Search Console and Google Analytics 4) with `/seo google setup`. Your keys stay on your machine.

</details>

<details>
<summary><b>How does it help with AI search like Google AI Overviews and ChatGPT?</b></summary>
<br />

Google says optimizing for AI search is still SEO, so the toolkit starts with the basics that AI answers rely on: being indexed, fast and clear. Then `/seo geo` scores how easy your pages are to quote, checks that AI crawlers can reach them and looks at your brand's presence on Wikipedia, Reddit, YouTube and LinkedIn. `/seo agentic` checks how well AI agents can use your site.

</details>

<details>
<summary><b>Does it work on JavaScript sites like Next.js, React or Vue?</b></summary>
<br />

Yes. When a page needs JavaScript to show its content, the toolkit opens it in a headless browser automatically, so single-page apps are audited as visitors see them.

</details>

<details>
<summary><b>How is it different from Screaming Frog or other SEO tools?</b></summary>
<br />

Crawlers like Screaming Frog crawl faster and deeper, and big SEO suites have their own backlink databases. This toolkit does something else: it explains what it finds, sorts it by impact, covers AI search in depth and lets you ask follow-up questions in plain English. Many people use both.

</details>

<details>
<summary><b>Does my data leave my computer?</b></summary>
<br />

The toolkit runs inside Claude Code, so the pages and data it analyzes are sent to Claude, Anthropic's model, the same as anything else you work on in Claude Code. Reports are saved as files on your machine. No SEO service or other third party sees your data unless you connect an extension or API yourself. Besides the site you audit, some checks read public sources such as Wikipedia, Reddit and Common Crawl. See [PRIVACY.md](PRIVACY.md) for the full list.

</details>

<details>
<summary><b>Good to know: requirements, limits and uninstall</b></summary>
<br />

**Requirements.** Claude Code 1.0.33 or newer and Python 3.11 to 3.14. `/seo setup` installs the headless browser for you. PDF reports also need the Pango library (`brew install pango` on macOS).

**Cost of a full audit.** Five agents that need more judgment run on Opus and the rest on Sonnet, so a full `/seo audit` uses more of your Claude plan than a single-page check. You can change any agent's model in its file under [`agents/`](agents/).

**Limits.** Without Google API keys, Core Web Vitals are lab estimates and indexing is inferred from the page. Pages that load key content only after scrolling or clicking can give noisy results.

**Uninstall.** Installed as a plugin: `/plugin uninstall claude-seo@agricidaniel-claude-seo`. Installed manually:

```bash
bash claude-seo-toolkit/uninstall.sh
```

It removes only the skills and agents listed in the install manifest.

</details>

## Extensions

Optional add-ons that bring in more data. The toolkit works fully without them.

- **Banana:** AI images for SEO, from social previews to blog heroes
- **SE Ranking:** your share of voice in ChatGPT, Gemini, Perplexity and Google AI answers
- **Profound:** tracks when AI models cite your site
- **Bing Webmaster:** Bing data plus instant IndexNow submission
- **Unlighthouse:** Lighthouse scores for every page of your site
- **Shopify Crawler Access:** a complete, sitemap-driven crawl of a Shopify store you
  administer, signed with the store's own Crawler Access signature

Setup guides live in [`extensions/`](extensions/).

Integrations built and maintained by other people, in their own repositories, are listed in [Community integrations](docs/COMMUNITY-INTEGRATIONS.md). They are not part of this toolkit and are not audited by it.

**Docs:** [Installation](docs/INSTALLATION.md) · [Commands](docs/COMMANDS.md) · [Architecture](docs/ARCHITECTURE.md) · [Troubleshooting](docs/TROUBLESHOOTING.md) · [Extensions setup](docs/MCP-INTEGRATION.md) · [Security](SECURITY.md) · [Privacy](PRIVACY.md) · [Contributors](CONTRIBUTORS.md)

## License and contributing

MIT License, see [LICENSE](LICENSE). The original copyright notice is kept there, as the license requires. Contributions are welcome: open an issue or pull request on [this repository](https://github.com/itsme-akay/claude-seo-toolkit) and mention the checks you ran.

## Maintainer and credits

Maintained by **[Ajay K.](https://github.com/itsme-akay)**.

Built on [claude-seo](https://github.com/AgriciDaniel/claude-seo) by Agrici Daniel and its contributors. The SEO skills, agents, scripts and artwork come from that project under the MIT License.

<img src="assets/readme/v3/credits.svg" width="1200" height="420" alt="Thanks for playing: the three bots by a bonfire fed with search engine logos while the credits crawl into the stars." />
