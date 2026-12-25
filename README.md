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
| [rea](https://github.com/morluto/rea) | `Claude` | `Automation` | 510,430 | rea-agents-7.2.0 | Reverse engineer anything, Reimagine everything. RE anything from app behavior down to native binaries.   Discord:                  https://discord.gg/reatools |
| [ponytail](https://github.com/DietrichGebert/ponytail) | `Claude` | `Token Optimization` | 219,554 | v5.4.0 | Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote. |
| [skills](https://github.com/anthropics/skills) | `Multi` | `Automation` | 212,143 | - | Public repository for Agent Skills |
| [ComfyUI](https://github.com/comfyanonymous/ComfyUI) | `Multi` | `Photo Editing`, `Video Editing`, `Fashion` | 152,975 | v0.50.0 | Node-based visual generation workflows for image/video creative pipelines. |
| [gstack](https://github.com/garrytan/gstack) | `Claude` | `Automation` | 145,748 | v1.114.1.0 | Ship agent-written code you can trust: review, QA, a destructive-command guard and PRs that carry their own evidence, for Claude Code and other coding agents. |
| [taste-skill](https://github.com/Leonxlnx/taste-skill) | `Claude` | `Photo Editing`, `Website Builder` | 133,449 | v2.6.0 | Agent skills that give coding agents taste: art direction, reference images and a browser check instead of generic AI pages |
| [impeccable](https://github.com/pbakaus/impeccable) | `Multi` | `Automation` | 130,797 | engine-v0.1.56 | The design vocabulary for your coding agent. Steer with polish and bolder, review with critique and audit, catch AI slop before it ships. |
| [agent-skills](https://github.com/addyosmani/agent-skills) | `Claude` | `Automation` | 126,698 | 0.6.21 | Production-grade engineering skills for AI coding agents. |
| [browser-use](https://github.com/browser-use/browser-use) | `Multi` | `Website Builder`, `Data` | 124,321 | 1.0.12 | Browser automation toolkit for web-native agent skills. |
| [paperclip](https://github.com/paperclipai/paperclip) | `Claude` | `Automation` | 124,296 | v2026.1221.0 | The open-source app everyone uses to manage agents at work |
| [archify](https://github.com/tt-a1i/archify) | `Claude` | `Video Editing` | 114,018 | v3.4.0 | Turn any idea, plan, or codebase into an interactive diagram or one-page answer: 10 diagram types, Architecture Diagnosis, Story video and PR walkthroughs. An Agent Skill for Claude Code, Codex, Cursor and more. |
| [hyperframes](https://github.com/heygen-com/hyperframes) | `Claude` | `Video Editing` | 113,655 | v0.10.71 | Open-source AI video editor: edit your footage, create and remake any video with Claude Code, Codex or HyperFrames Studio app. Write HTML, render MP4. By HeyGen. |
| [open-design](https://github.com/nexu-io/open-design) | `Claude` | `Video Editing`, `Photo Editing`, `Website Builder` | 113,503 | open-design-v0.27.4 | The 1st Collaborative AI Design Agent Workspace. Local-first and open source. Create motion, prototypes, websites, apps, dashboards, presentations, images, and videos with your team and AI agents. Share work, exchange feedback, and iterate together in one workspace. |
| [OpenHands](https://github.com/All-Hands-AI/OpenHands) | `Multi` | `Website Builder`, `Automation` | 96,343 | v1.60.0 | Software engineering agent platform for coding and task execution. |
| [Model Context Protocol Servers](https://github.com/modelcontextprotocol/servers) | `Multi` | `Data`, `Excel` | 93,171 | v2.9.0 | Reusable MCP servers that expand agent tool capabilities. |
| [career-ops](https://github.com/career-ops-hq/career-ops) | `Claude`, `Gemini` | `Automation` | 90,571 | career-ops-v2.0.0 | Open-source AI job search agent and job finder with a shared map of who's hiring: millions of job postings from tens of thousands of companies. Scores each job 1-5 against your CV, tailors an ATS-friendly resume and cover letter, preps interviews and tracks applications. You press Submit. Runs locally in Claude Code, Codex and other AI CLIs. |
| [last30days-skill](https://github.com/mvanhorn/last30days-skill) | `Claude` | `Data` | 87,500 | v5.1.2 | The #1 agentic social search engine. AI agent skill that researches any topic across Reddit, X, YouTube, TikTok, HN, Polymarket & 15+ sources. |
| [humanizer](https://github.com/blader/humanizer) | `Claude` | `Token Optimization` | 84,335 | v5.0.2 | Agent skill that removes signs of AI-generated writing from text |
| [diagram-design](https://github.com/cathrynlavery/diagram-design) | `Claude` | `Data` | 83,997 | - | Editorial diagram design for Claude Code, Codex, GitHub Copilot, Cursor, Factory Droid, Qoder, and Pi. 54 diagram types. Self-contained HTML + SVG. No shadows. No Mermaid slop. |
| [awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | `Claude`, `Gemini`, `OpenAI` | `Automation` | 82,223 | - | A curated list of awesome Claude Skills, resources, and tools for customizing Claude AI workflows |
| [OpenAI Cookbook](https://github.com/openai/openai-cookbook) | `OpenAI` | `Data`, `Token Optimization` | 78,714 | - | Practical patterns for OpenAI-powered agents and tools. |
| [marketingskills](https://github.com/coreyhaines31/marketingskills) | `Claude` | `Automation` | 68,396 | v2.14.65 | Marketing skills for Claude Code and AI agents. CRO, copywriting, SEO, analytics, and growth engineering. |
| [skills](https://github.com/emilkowalski/skills) | `Claude` | `Automation` | 68,074 | - | Skills for Designers and Engineers. |
| [crewAI](https://github.com/crewAIInc/crewAI) | `Multi` | `Automation`, `Website Builder` | 62,248 | 1.15.54 | Agent role-based orchestration for production automation tasks. |
| [AutoGen](https://github.com/microsoft/autogen) | `Multi` | `Automation`, `Data` | 62,036 | python-v0.7.5 | Multi-agent framework for orchestrating autonomous workflows. |
| [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | `Claude` | `Data` | 61,707 | v2.72.0 | Turn any AI agent into an AI Scientist. The #1 Agent Skills library for science, used by 250,000+ scientists worldwide. 177 ready-to-use validated skills plus 100+ scientific databases covering biology, chemistry, medicine, and drug discovery. Compatible with Cursor, Claude Code, Codex, Pi, Antigravity, and the open Agent Skills standard. |
| [open-code-review](https://github.com/alibaba/open-code-review) | `OpenAI` | `Token Optimization` | 61,108 | v1.15.1 | Secure, fast, efficient, battle-tested at Alibaba's scale. Hybrid architecture code review tool: deterministic pipelines + LLM Agent, precise line-level comments, built-in multi-language ruleset (NPE, thread-safety, XSS, SQL injection), OpenAI & Anthropic compatible. |
| [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | `Claude` | `Automation` | 60,722 | - | A hand-picked collection of the finest of resources for the most awesome of agents, Claude Code, the undisputed champion of coding companions, from the unstoppable team at Anthropic PBC (no affiliation). A delectable showcase of top tier skills, ambidextrous agents, scintillating status lines, top notch developer tooling, and also we have plugins |
| [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook) | `Claude` | `Token Optimization`, `Data` | 56,786 | - | Claude-focused skill patterns and implementation recipes. |
| [agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | `Claude`, `Gemini` | `Automation` | 55,010 | v23.3.0 | 3,946+ reusable AI agent skills for Claude Code, Codex, Cursor and Gemini CLI. AAS Core adds local catalog discovery, agent-owned selection and plan preview. CLI, MCP and plugins. |
| [cherry-studio](https://github.com/CherryHQ/cherry-studio) | `Multi` | `Website Builder` | 54,804 | v2.2.12 | Open-source AI workspace for multi-model chat and workflow automation. Build AI agents with Skills, MCP, and computer use. |
| [awesome-openclaw-skills](https://github.com/VoltAgent/awesome-openclaw-skills) | `Multi` | `Automation` | 54,442 | - | A collection of OpenClaw skills selected from 6,000+ entries in ClawHub, the official OpenClaw skills registry, and organized by category. 🦞 |
| [reactive-resume](https://github.com/reactive-resume/reactive-resume) | `Multi` | `Automation` | 46,958 | v6.1.3 | A one-of-a-kind resume builder that keeps your privacy in mind. Completely secure, customizable, portable, open-source and free forever. Try it out today! |
| [LangGraph](https://github.com/langchain-ai/langgraph) | `Multi` | `Data`, `Automation` | 46,786 | 1.3.6 | Stateful graph framework for reliable long-running agents. |
| [Google Generative AI Python](https://github.com/google-gemini/generative-ai-python) | `Gemini` | `Data`, `Automation` | 2,333 | v0.8.6 | Gemini SDK examples for building agentic workflows. |
<!-- SKILLS_TABLE_END -->

_Last updated: <!-- LAST_UPDATED -->2026-12-25<!-- LAST_UPDATED_END -->_

## Contributing

Contributions are welcome.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for contribution steps and entry format.

Please keep entries:
- Real and public
- Clearly tagged
- Relevant to agentic workflows

## License

[MIT](LICENSE)
