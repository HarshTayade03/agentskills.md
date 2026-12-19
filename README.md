# Agent Skills Library

A curated, community-driven list of **popular agentic skill repositories** across providers and use-cases.

This project is a catalog, not a mirror: it stores skill metadata and links to the original GitHub repositories. It does not clone or copy their source files.

Inspired by awesome-lists, this project tracks skills with consistent tags so users can quickly find the right repository by:
- **Provider/model** (Claude, Gemini, OpenAI, multi-provider, etc.)
- **Category** (video editing, photo editing, website building, excel, data, fashion, token minimization, and more)

## Repository Description

> Curated weekly-updated library of popular agentic skills repositories, tagged by provider and category.

## How this works

- Skills are stored in `data/skills.json`
- Each entry stores metadata, the repository link, and supported model providers; skills remain in their original repositories
- `scripts/update_skills_readme.py` discovers up to 25 new public GitHub repositories per run tagged `agent-skills` with at least 100 stars, using GitHub API metadata only
- The updater refreshes catalog metadata (stars + latest release), without downloading or cloning listed repositories
- GitHub Actions runs the refresh every 12 hours and weekly

## Tagging model

Each skill entry uses:
- `providers`: one or more tags like `Claude`, `Gemini`, `OpenAI`, `Multi`
- `categories`: one or more tags like `Video Editing`, `Photo Editing`, `Website Builder`, `Excel`, `Data`, `Fashion`, `Token Optimization`

## Skill List

<!-- SKILLS_TABLE_START -->
| Skill | Providers | Categories | Stars | Latest release | Description |
|---|---|---|---:|---|---|
| [rea](https://github.com/morluto/rea) | `Claude` | `Automation` | 504,065 | rea-agents-7.2.0 | Reverse engineer anything, Reimagine everything. RE anything from app behavior down to native binaries.   Discord:                  https://discord.gg/reatools |
| [ponytail](https://github.com/DietrichGebert/ponytail) | `Claude` | `Token Optimization` | 216,092 | v5.4.0 | Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote. |
| [skills](https://github.com/anthropics/skills) | `Multi` | `Automation` | 209,564 | - | Public repository for Agent Skills |
| [ComfyUI](https://github.com/comfyanonymous/ComfyUI) | `Multi` | `Photo Editing`, `Video Editing`, `Fashion` | 151,945 | v0.49.0 | Node-based visual generation workflows for image/video creative pipelines. |
| [gstack](https://github.com/garrytan/gstack) | `Claude` | `Automation` | 144,881 | v1.113.1.0 | Ship agent-written code you can trust: review, QA, a destructive-command guard and PRs that carry their own evidence, for Claude Code and other coding agents. |
| [taste-skill](https://github.com/Leonxlnx/taste-skill) | `Claude` | `Photo Editing`, `Website Builder` | 131,063 | v2.6.0 | Agent skills that give coding agents taste: art direction, reference images and a browser check instead of generic AI pages |
| [impeccable](https://github.com/pbakaus/impeccable) | `Multi` | `Automation` | 128,184 | ext-v1.5.6 | The design vocabulary for your coding agent. Steer with polish and bolder, review with critique and audit, catch AI slop before it ships. |
| [agent-skills](https://github.com/addyosmani/agent-skills) | `Claude` | `Automation` | 125,657 | 0.6.19 | Production-grade engineering skills for AI coding agents. |
| [browser-use](https://github.com/browser-use/browser-use) | `Multi` | `Website Builder`, `Data` | 123,862 | 1.0.12 | Browser automation toolkit for web-native agent skills. |
| [paperclip](https://github.com/paperclipai/paperclip) | `Claude` | `Automation` | 122,957 | v2026.1214.0 | The open-source app everyone uses to manage agents at work |
| [open-design](https://github.com/nexu-io/open-design) | `Claude` | `Video Editing`, `Photo Editing`, `Website Builder` | 112,739 | open-design-v0.27.4 | The 1st Collaborative AI Design Agent Workspace. Local-first and open source. Create motion, prototypes, websites, apps, dashboards, presentations, images, and videos with your team and AI agents. Share work, exchange feedback, and iterate together in one workspace. |
| [archify](https://github.com/tt-a1i/archify) | `Claude` | `Video Editing` | 112,186 | v3.4.0 | Turn any idea, plan, or codebase into an interactive diagram or one-page answer: 10 diagram types, Architecture Diagnosis, Story video and PR walkthroughs. An Agent Skill for Claude Code, Codex, Cursor and more. |
| [hyperframes](https://github.com/heygen-com/hyperframes) | `Claude` | `Video Editing` | 110,202 | v0.10.49 | Open-source AI video editor: edit your own footage, or create and remake any video with Claude Code, Codex or the free Studio app. Write HTML, render MP4. By HeyGen. |
| [OpenHands](https://github.com/All-Hands-AI/OpenHands) | `Multi` | `Website Builder`, `Automation` | 95,852 | v1.57.0 | Software engineering agent platform for coding and task execution. |
| [Model Context Protocol Servers](https://github.com/modelcontextprotocol/servers) | `Multi` | `Data`, `Excel` | 93,003 | v2.9.0 | Reusable MCP servers that expand agent tool capabilities. |
| [career-ops](https://github.com/career-ops-hq/career-ops) | `Claude`, `Gemini` | `Automation` | 89,390 | career-ops-v2.0.0 | Open-source AI job search agent and job finder with a shared map of who's hiring: millions of job postings from tens of thousands of companies. Scores each job 1-5 against your CV, tailors an ATS-friendly resume and cover letter, preps interviews and tracks applications. You press Submit. Runs locally in Claude Code, Codex and other AI CLIs. |
| [last30days-skill](https://github.com/mvanhorn/last30days-skill) | `Multi` | `Data` | 85,700 | v5.0.1 | The #1 agentic social search engine. AI agent skill that researches any topic across Reddit, X, YouTube, TikTok, HN, Polymarket & 15+ sources. |
| [diagram-design](https://github.com/cathrynlavery/diagram-design) | `Claude` | `Data` | 82,880 | - | Editorial diagram design for Claude Code, Codex, GitHub Copilot, Cursor, Factory Droid, Qoder, and Pi. 54 diagram types. Self-contained HTML + SVG. No shadows. No Mermaid slop. |
| [humanizer](https://github.com/blader/humanizer) | `Claude` | `Token Optimization` | 82,213 | v5.0.0 | Agent skill that removes signs of AI-generated writing from text |
| [awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | `Claude`, `Gemini`, `OpenAI` | `Automation` | 81,870 | - | A curated list of awesome Claude Skills, resources, and tools for customizing Claude AI workflows |
| [OpenAI Cookbook](https://github.com/openai/openai-cookbook) | `OpenAI` | `Data`, `Token Optimization` | 78,461 | - | Practical patterns for OpenAI-powered agents and tools. |
| [marketingskills](https://github.com/coreyhaines31/marketingskills) | `Claude` | `Automation` | 67,106 | v2.14.64 | Marketing skills for Claude Code and AI agents. CRO, copywriting, SEO, analytics, and growth engineering. |
| [skills](https://github.com/emilkowalski/skills) | `Claude` | `Automation` | 66,657 | - | Skills for Designers and Engineers. |
| [crewAI](https://github.com/crewAIInc/crewAI) | `Multi` | `Automation`, `Website Builder` | 62,029 | 1.15.54 | Agent role-based orchestration for production automation tasks. |
| [AutoGen](https://github.com/microsoft/autogen) | `Multi` | `Automation`, `Data` | 62,007 | python-v0.7.5 | Multi-agent framework for orchestrating autonomous workflows. |
| [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | `Claude` | `Data` | 60,941 | v2.72.0 | Turn any AI agent into an AI Scientist. The #1 Agent Skills library for science, used by 250,000+ scientists worldwide. 177 ready-to-use validated skills plus 100+ scientific databases covering biology, chemistry, medicine, and drug discovery. Compatible with Cursor, Claude Code, Codex, Pi, Antigravity, and the open Agent Skills standard. |
| [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | `Claude` | `Automation` | 60,322 | - | A hand-picked collection of the finest of resources for the most awesome of agents, Claude Code, the undisputed champion of coding companions, from the unstoppable team at Anthropic PBC (no affiliation). A delectable showcase of top tier skills, ambidextrous agents, scintillating status lines, top notch developer tooling, and also we have plugins |
| [open-code-review](https://github.com/alibaba/open-code-review) | `OpenAI` | `Token Optimization` | 59,641 | v1.14.15 | Secure, fast, efficient, battle-tested at Alibaba's scale. Hybrid architecture code review tool: deterministic pipelines + LLM Agent, precise line-level comments, built-in multi-language ruleset (NPE, thread-safety, XSS, SQL injection), OpenAI & Anthropic compatible. |
| [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook) | `Claude` | `Token Optimization`, `Data` | 56,483 | - | Claude-focused skill patterns and implementation recipes. |
| [cherry-studio](https://github.com/CherryHQ/cherry-studio) | `Multi` | `Automation` | 54,547 | v2.2.8 | Your AI workspace for models, agents, and productivity. |
| [awesome-openclaw-skills](https://github.com/VoltAgent/awesome-openclaw-skills) | `Multi` | `Automation` | 54,323 | - | The awesome collection of OpenClaw skills. 5,400+ skills filtered and categorized from the official OpenClaw Skills Registry.🦞 |
| [agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | `Claude`, `Gemini` | `Automation` | 51,761 | v22.7.0 | 3,823+ reusable AI agent skills for Claude Code, Codex, Cursor and Gemini CLI. AAS Core adds local catalog discovery, agent-owned selection and plan preview. CLI, MCP and plugins. |
| [reactive-resume](https://github.com/reactive-resume/reactive-resume) | `Multi` | `Automation` | 46,715 | v6.1.3 | A one-of-a-kind resume builder that keeps your privacy in mind. Completely secure, customizable, portable, open-source and free forever. Try it out today! |
| [LangGraph](https://github.com/langchain-ai/langgraph) | `Multi` | `Data`, `Automation` | 46,500 | 1.3.5 | Stateful graph framework for reliable long-running agents. |
| [Google Generative AI Python](https://github.com/google-gemini/generative-ai-python) | `Gemini` | `Data`, `Automation` | 2,335 | v0.8.6 | Gemini SDK examples for building agentic workflows. |
<!-- SKILLS_TABLE_END -->

_Last updated: <!-- LAST_UPDATED -->2026-12-19<!-- LAST_UPDATED_END -->_

## Contributing

Contributions are welcome.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for contribution steps and entry format.

Please keep entries:
- Real and public
- Clearly tagged
- Relevant to agentic workflows

## License

[MIT](LICENSE)
