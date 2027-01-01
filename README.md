<div align="center">

<img src="docs/assets/banner.png" alt="Afterloom — an open-source AI game studio kit: four eras, four discs, and the one command that starts it" width="820">

<h1>Afterloom</h1>

**Co-op game across centuries · Open-source Unreal Engine 5 development kit**

Plant a seed at dawn. Three hundred years later, your friend could sell fruit in its shade.
Explore the rules, stories and production tools behind Afterloom, currently in pre-production.

[Four-era storyboard](docs/field-guide.md) · [Paper playtest](docs/field-guide.md#atelier) · [Development status](STUDIO_STATE.md)

[Illustrated story and character sheets (FR)](docs/livre/README.md) · [Interactive HUD and screenshots (FR)](docs/livre/interface.md)

[![Afterloom · Concept HUD · An 300](docs/livre/captures/300.jpg)](docs/livre/interface.md)

*HTML mockup over AI-generated concept art. Pre-production design preview, outside the engine.*

[![CI](https://github.com/aksilsmd/300-years-later/actions/workflows/ci.yml/badge.svg)](https://github.com/aksilsmd/300-years-later/actions/workflows/ci.yml)
[![Security](https://github.com/aksilsmd/300-years-later/actions/workflows/security.yml/badge.svg)](https://github.com/aksilsmd/300-years-later/actions/workflows/security.yml)
[![License: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey.svg)](LICENSE-CONTENT.md)
[![Works with Claude Code · Gemini · Codex · Kimi](https://img.shields.io/badge/works%20with-Claude%20Code%20·%20Gemini%20·%20Codex%20·%20Kimi-6b4c2a)](AGENTS.md)

[Quick start](#-quick-start) · [What it does alone](#-what-the-ai-does-alone-and-what-needs-you) · [Skills](#-the-eight-skills) · [Architecture](ARCHITECTURE.md) · [Docs](docs/) · [Roadmap](ROADMAP.md) · [🇫🇷 Français](README.fr.md)

</div>

---

## 🌱 The game in development

> Up to four friends, each stuck in a **different century of the same valley**.
> You plant a seed in year 0. Three hundred years later your friend finds an oak — right above their head.
> Everything you leave behind ages, in real time, in someone else's game.

A realistic 3D co-op game in **Unreal Engine 5.8**: deterministic event-sourced world, authoritative host, four eras, 35 ageing recipes, a museum that explains your nonsense 900 years later.

**No playable Unreal build yet.** The website and repository tools can be tested locally.

## ⚡ Quick start

```bash
git clone https://github.com/aksilsmd/300-years-later.git && cd 300-years-later
claude        # or: gemini · codex · kimi · cursor · aider
```

Paste this one message:

> Read AGENTS.md, then apply the game-studio skill. Work autonomously from A to Z following
> studio.config.yaml; only come to me at hard stops, batching your questions with your
> recommendation. Reply in English.

That is the whole setup. The agent reads its own instructions, diagnoses your machine, and starts.
Want it tuned? Everything lives in [`studio.config.yaml`](studio.config.yaml) — autonomy level, languages, budget,
art direction, and a free-form `extra_instructions` field for anything you want changed.

```yaml
autonomy:
  level: autonomous          # guided · autonomous · full
  max_questions_per_session: 3
extra_instructions: |
  English first. No voice chat. Steam Deck verified is a priority.
```

**Just want the eight skills, in your own project?** They install as a Claude Code plugin:

```
/plugin marketplace add aksilsmd/300-years-later
/plugin install 300-years-later@300-years-later
```

New here? → **[5-minute quick start](docs/guides/en/00_QUICK_START.md)** · **[A→Z guide](docs/guides/en/01_A_TO_Z.md)** · **[PDF guide](docs/guide/)**

## 🤖 What the AI does alone (and what needs you)

| ✅ The AI, on its own | 🙋 You, because it legally cannot |
|---|---|
| Diagnoses the machine, installs tools and plugins | Create accounts (Epic, Steamworks, GitHub) |
| Writes C++/Blueprints phase by phase, tests first | Install Unreal from the Epic launcher (login required) |
| Runs load, security, compliance and accessibility tests | Buy anything — assets, licences, services |
| Renders every visual **in-engine**, edits trailers | Approve each media file before it is published |
| Builds the cinematic landing page and the legal pack | Sign contracts, file the trademark, get legal review |
| Decides reversible things and logs them in [`DECISIONS.md`](DECISIONS.md) | Choose the public title and the price |
| Queues what it needs in [`QUESTIONS.md`](QUESTIONS.md) and keeps working | Press publish — GitHub, Steam, the website |

Three autonomy levels: `guided` asks before each step · `autonomous` *(default)* decides and reports ·
`full` installs without asking. **Hard stops hold at every level** — that is the safety contract, and no prompt overrides it.

## 🧠 The eight skills

Markdown procedures any agent can follow. Claude Code loads them natively; everything else reads [`AGENTS.md`](AGENTS.md).

| Skill | What it owns |
|---|---|
| 🎬 [`game-studio`](.claude/skills/game-studio/SKILL.md) | Studio director: A→Z pipeline, autonomy protocol, safety contract |
| 🔧 [`studio-setup`](.claude/skills/studio-setup/SKILL.md) | Unreal 5.8, Visual Studio, Epic's MCP plugin, the whole toolchain |
| ⌨️ [`game-build`](.claude/skills/game-build/SKILL.md) | C++/Blueprints, phases P0→P8, deterministic temporal core |
| 🏞️ [`game-assets`](.claude/skills/game-assets/SKILL.md) | Landscape, PCG, Nanite foliage, MetaHumans, ageing prefabs |
| 🧪 [`game-qa`](.claude/skills/game-qa/SKILL.md) | Automation, Gauntlet, load, fuzzing, Lighthouse, go/no-go reports |
| ⚖️ [`legal-compliance`](.claude/skills/legal-compliance/SKILL.md) | GDPR, DSA, minors, accessibility, Steam, 22 legal drafts |
| 🚀 [`marketing-launch`](.claude/skills/marketing-launch/SKILL.md) | In-engine renders, trailers, cinematic landing, Steam page |
| 🔒 [`privacy-guard`](.claude/skills/privacy-guard/SKILL.md) | Gate before every commit and every publication |

<img src="docs/diagrams/02_orchestration_skills.svg" alt="How the skills delegate to each other" width="100%">

## 📦 What is in the box

| | |
|---|---|
| 🎮 **Game design documents** | market study, story bible, FR/EN scripts, 16 contracts, 35 ageing recipes, numeric parameters, world, audio, UX, [technical design](docs/design/40_TECHNICAL_DESIGN.md) |
| ⚖️ **A publisher-grade legal pack** | 22 drafts: terms, privacy, DPIA, DSA, minors, virtual currencies, accessibility, creators, freelance contracts, AI transparency, tax |
| 🌐 **A cinematic landing page** | React · Vite · TypeScript · Framer Motion — video hero, scroll-driven four-era sequence ([spec](docs/design/34_LANDING_CINEMATIQUE.md)), zero trackers, plus a dependency-free reference build |
| 🎥 **A video pipeline** | shots specified in [`data/shotlist.json`](data/shotlist.json), rendered in Unreal, edited with Remotion |
| ✅ **Tests and CI** | Playwright, Robot Framework, k6, gitleaks, semgrep, OWASP ZAP, data validation, privacy scan, media-approval gate |
| 📘 **Guides in two languages** | quick start, A→Z, installation, [time and cost](docs/guides/en/03_TIME_AND_COST.md), security, customisation, other AIs, FAQ — and a generated PDF |

## 📖 Deeper in

| | |
|---|---|
| [**The prompt**](PROMPT.md) | the exact text to paste into your agent — short version, long version, and what to do at each hard stop |
| [**The founding novel**](docs/design/14_ROMAN_LIVRE_DES_TRACES.md) | five parts, forty chapters, braided points of view, and the table that turns every chapter into game content |
| [**Peoples and Figures**](docs/design/13_PEUPLES_DIEUX_ET_PHENOMENES.md) | civilisations that branch, gods made from the objects players abandon, weather, disasters, phenomena |
| [**Design system**](docs/design/35_DESIGN_SYSTEM.md) | the brand, the tokens in [`design-system/`](design-system/), and the rule that no game image exists outside the engine |
| [**Specification pack**](docs/specs/) | cahier des charges, 179 functional requirements, non-functional requirements, traceability matrix |

## 🧭 Honesty first

- **No game images anywhere in this repository**, on purpose. Every visual is specified in [`33_VISUAL_TARGETS.md`](docs/design/33_VISUAL_TARGETS.md) and must be rendered in Unreal, then approved by a human in [`media/APPROVALS.md`](media/APPROVALS.md). CI fails if an unapproved file is referenced. No AI-generated concept art pretending to be the game.
- **This is not GTA.** The honest target is a very high-quality realistic indie game. €40k–80k solo with AI, €500k+ with a small team; 18 to 48 months. All of it costed in [the time and cost guide](docs/guides/en/03_TIME_AND_COST.md).
- **It still needs humans**: playtesters, a creature artist, a composer, a lawyer. The kit tells you exactly when and what to ask them.

## 🔐 Privacy by construction

Nothing is read outside the repository. No data leaves the machine. No tracker, cookie or external CDN —
anywhere, including the landing page. A [local deny-list](docs/guides/en/04_SECURITY_AND_PRIVACY.md) keeps your name,
email and employer out of every commit, and `tools/privacy_scan.py` blocks the commit if one slips in.
The kit never buys, publishes or signs anything.

```bash
python3 tools/doctor.py            # what is installed, what is missing
python3 tools/repo_audit.py        # structure, links, actions pinned to SHAs, no floating versions
python3 tools/validate_skills.py   # the skills against the Agent Skills specification
python3 tools/validate_state.py    # every claim in STUDIO_STATE.md is backed by a file that exists
python3 tools/privacy_scan.py      # no personal data, no secret, no tracker
python3 tools/validate_data.py && python3 tools/license_audit.py && python3 tools/check_media_approvals.py
```

## 🗺️ Where things are
[`ARCHITECTURE.md`](ARCHITECTURE.md) is the map: what lives where, the invariants that hold everywhere, and
where a change belongs. It is the document that saves a newcomer the most time — read it before your first
contribution, and before asking an agent to touch anything structural.

## 🤝 Contributing

The single most useful contribution is a **[run report](https://github.com/aksilsmd/300-years-later/issues/new?template=01-run-report.yml)**:
which agent you used, how far it got, where it stopped. Also welcome: ageing recipes, Chronicle phrases,
translations, guide fixes. See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`ROADMAP.md`](ROADMAP.md).

If the idea is useful to you, **a star helps other people find it.** ⭐

## 📄 Licences

Code [MIT](LICENSE) · design, data, diagrams and guides [CC BY 4.0](LICENSE-CONTENT.md) — credit
"The 300 Years Later contributors" — the project's attribution name, which the rename to *Afterloom* left
alone on purpose. **Afterloom** is the public title, adopted in
[ADR 0021](docs/adr/0021-titre-public-afterloom.md); the trademark search is still to be done before any sale,
and `python3 tools/apply_public_title.py --to "Your Title"` renames it if you want your own. Unreal Engine, Fab, Megascans and MetaHuman stay under Epic's licences
([`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md)). Everything in `legal/` is a draft for a professional to review.
