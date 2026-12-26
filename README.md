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
| [rea](https://github.com/morluto/rea) | `Claude` | `Automation` | 510,941 | rea-agents-7.2.0 | Reverse engineer anything, Reimagine everything. RE anything from app behavior down to native binaries.   Discord:                  https://discord.gg/reatools |
| [ponytail](https://github.com/DietrichGebert/ponytail) | `Claude` | `Token Optimization` | 219,783 | v5.4.0 | Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote. |
| [skills](https://github.com/anthropics/skills) | `Multi` | `Automation` | 212,287 | - | Public repository for Agent Skills |
| [ComfyUI](https://github.com/comfyanonymous/ComfyUI) | `Multi` | `Photo Editing`, `Video Editing`, `Fashion` | 153,070 | v0.50.0 | Node-based visual generation workflows for image/video creative pipelines. |
| [gstack](https://github.com/garrytan/gstack) | `Claude` | `Automation` | 145,823 | v1.114.1.0 | Ship agent-written code you can trust: review, QA, a destructive-command guard and PRs that carry their own evidence, for Claude Code and other coding agents. |
| [taste-skill](https://github.com/Leonxlnx/taste-skill) | `Claude` | `Photo Editing`, `Website Builder` | 133,635 | v2.6.0 | Agent skills that give coding agents taste: art direction, reference images and a browser check instead of generic AI pages |
| [impeccable](https://github.com/pbakaus/impeccable) | `Multi` | `Automation` | 130,961 | skill-v4.13.21 | The design vocabulary for your coding agent. Steer with polish and bolder, review with critique and audit, catch AI slop before it ships. |
| [agent-skills](https://github.com/addyosmani/agent-skills) | `Claude` | `Automation` | 126,776 | 0.6.21 | Production-grade engineering skills for AI coding agents. |
| [paperclip](https://github.com/paperclipai/paperclip) | `Claude` | `Automation` | 124,416 | v2026.1221.0 | The open-source app everyone uses to manage agents at work |
| [browser-use](https://github.com/browser-use/browser-use) | `Multi` | `Website Builder`, `Data` | 124,364 | 1.0.12 | Browser automation toolkit for web-native agent skills. |
| [archify](https://github.com/tt-a1i/archify) | `Claude` | `Video Editing` | 114,134 | v3.4.0 | Turn any idea, plan, or codebase into an interactive diagram or one-page answer: 10 diagram types, Architecture Diagnosis, Story video and PR walkthroughs. An Agent Skill for Claude Code, Codex, Cursor and more. |
| [hyperframes](https://github.com/heygen-com/hyperframes) | `Claude` | `Video Editing` | 113,935 | v0.10.73 | Open-source AI video editor: edit your footage, create and remake any video with Claude Code, Codex or HyperFrames Studio app. Write HTML, render MP4. By HeyGen. |
| [open-design](https://github.com/nexu-io/open-design) | `Claude` | `Video Editing`, `Photo Editing`, `Website Builder` | 113,557 | open-design-v0.27.4 | The 1st Collaborative AI Design Agent Workspace. Local-first and open source. Create motion, prototypes, websites, apps, dashboards, presentations, images, and videos with your team and AI agents. Share work, exchange feedback, and iterate together in one workspace. |
| [OpenHands](https://github.com/All-Hands-AI/OpenHands) | `Multi` | `Website Builder`, `Automation` | 96,388 | v1.60.0 | Software engineering agent platform for coding and task execution. |
| [Model Context Protocol Servers](https://github.com/modelcontextprotocol/servers) | `Multi` | `Data`, `Excel` | 93,183 | v2.10.0 | Reusable MCP servers that expand agent tool capabilities. |
| [career-ops](https://github.com/career-ops-hq/career-ops) | `Claude`, `Gemini` | `Automation` | 90,672 | career-ops-v2.0.0 | Open-source AI job search agent and job finder with a shared map of who's hiring: millions of job postings from tens of thousands of companies. Scores each job 1-5 against your CV, tailors an ATS-friendly resume and cover letter, preps interviews and tracks applications. You press Submit. Runs locally in Claude Code, Codex and other AI CLIs. |
| [last30days-skill](https://github.com/mvanhorn/last30days-skill) | `Claude` | `Data` | 87,654 | v5.1.2 | The #1 agentic social search engine. AI agent skill that researches any topic across Reddit, X, YouTube, TikTok, HN, Polymarket & 15+ sources. |
| [humanizer](https://github.com/blader/humanizer) | `Claude` | `Token Optimization` | 84,470 | v5.0.2 | Agent skill that removes signs of AI-generated writing from text |
| [diagram-design](https://github.com/cathrynlavery/diagram-design) | `Claude` | `Data` | 84,063 | - | Editorial diagram design for Claude Code, Codex, GitHub Copilot, Cursor, Factory Droid, Qoder, and Pi. 54 diagram types. Self-contained HTML + SVG. No shadows. No Mermaid slop. |
| [awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | `Claude`, `Gemini`, `OpenAI` | `Automation` | 82,253 | - | A curated list of awesome Claude Skills, resources, and tools for customizing Claude AI workflows |
| [OpenAI Cookbook](https://github.com/openai/openai-cookbook) | `OpenAI` | `Data`, `Token Optimization` | 78,736 | - | Practical patterns for OpenAI-powered agents and tools. |
| [marketingskills](https://github.com/coreyhaines31/marketingskills) | `Claude` | `Automation` | 68,495 | v2.14.65 | Marketing skills for Claude Code and AI agents. CRO, copywriting, SEO, analytics, and growth engineering. |
| [skills](https://github.com/emilkowalski/skills) | `Claude` | `Automation` | 68,228 | - | Skills for Designers and Engineers. |
| [crewAI](https://github.com/crewAIInc/crewAI) | `Multi` | `Automation`, `Website Builder` | 62,259 | 1.15.54 | Agent role-based orchestration for production automation tasks. |
| [AutoGen](https://github.com/microsoft/autogen) | `Multi` | `Automation`, `Data` | 62,038 | python-v0.7.5 | Multi-agent framework for orchestrating autonomous workflows. |
| [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | `Claude` | `Data` | 61,747 | v2.72.0 | Turn any AI agent into an AI Scientist. The #1 Agent Skills library for science, used by 250,000+ scientists worldwide. 177 ready-to-use validated skills plus 100+ scientific databases covering biology, chemistry, medicine, and drug discovery. Compatible with Cursor, Claude Code, Codex, Pi, Antigravity, and the open Agent Skills standard. |
| [open-code-review](https://github.com/alibaba/open-code-review) | `OpenAI` | `Token Optimization` | 61,330 | v1.15.2 | Secure, fast, efficient, battle-tested at Alibaba's scale. Hybrid architecture code review tool: deterministic pipelines + LLM Agent, precise line-level comments, built-in multi-language ruleset (NPE, thread-safety, XSS, SQL injection), OpenAI & Anthropic compatible. |
| [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | `Claude` | `Automation` | 60,761 | - | A hand-picked collection of the finest of resources for the most awesome of agents, Claude Code, the undisputed champion of coding companions, from the unstoppable team at Anthropic PBC (no affiliation). A delectable showcase of top tier skills, ambidextrous agents, scintillating status lines, top notch developer tooling, and also we have plugins |
| [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook) | `Claude` | `Token Optimization`, `Data` | 56,818 | - | Claude-focused skill patterns and implementation recipes. |
| [agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | `Claude`, `Gemini` | `Automation` | 55,079 | v23.4.0 | 3,946+ reusable AI agent skills for Claude Code, Codex, Cursor and Gemini CLI. AAS Core adds local catalog discovery, agent-owned selection and plan preview. CLI, MCP and plugins. |
| [cherry-studio](https://github.com/CherryHQ/cherry-studio) | `Multi` | `Website Builder` | 54,820 | v2.2.12 | Open-source AI workspace for multi-model chat and workflow automation. Build AI agents with Skills, MCP, and computer use. |
| [awesome-openclaw-skills](https://github.com/VoltAgent/awesome-openclaw-skills) | `Multi` | `Automation` | 54,455 | - | A collection of OpenClaw skills selected from 6,000+ entries in ClawHub, the official OpenClaw skills registry, and organized by category. 🦞 |
| [reactive-resume](https://github.com/reactive-resume/reactive-resume) | `Multi` | `Automation` | 46,964 | v6.1.3 | A one-of-a-kind resume builder that keeps your privacy in mind. Completely secure, customizable, portable, open-source and free forever. Try it out today! |
| [LangGraph](https://github.com/langchain-ai/langgraph) | `Multi` | `Data`, `Automation` | 46,812 | 1.3.6 | Stateful graph framework for reliable long-running agents. |
| [agents](https://github.com/wshobson/agents) | `Claude` | `Automation` | 44,117 | - | Marketplace of plugins, agents, skills, and commands for Claude Code, Codex, Cursor, OpenCode, Antigravity, GitHub Copilot, and Pi, written once in Markdown and adapted to each tool by generators with validation and evals. |
| [awesome-copilot](https://github.com/github/awesome-copilot) | `Multi` | `Token Optimization` | 42,439 | - | Community-contributed instructions, agents, skills, and configurations to help you make the most of GitHub Copilot. |
| [nuwa-skill](https://github.com/alchaincyf/nuwa-skill) | `Claude`, `Gemini` | `Token Optimization` | 41,259 | v2.0.3 | 你想蒸馏的下一个员工，何必是同事。蒸馏任何人的思维方式——心智模型、决策启发式、表达DNA。Distill how anyone thinks. |
| [book-to-skill](https://github.com/virgiliojr94/book-to-skill) | `Multi` | `Token Optimization` | 40,925 | v2.2.0 | Turn books and documents into structured, on-demand Agent Skills — ready to study, reference, and apply knowledge across AI agents. |
| [claude-code-skills](https://github.com/VoltAgent/claude-code-skills) | `Claude`, `Gemini` | `Automation` | 38,584 | - | Claude Code skills: a curated collection of 1000+ agent skills from official dev teams and the community, compatible with Claude Code, Codex, Gemini CLI, Cursor, and more. |
| [claude-code-templates](https://github.com/davila7/claude-code-templates) | `Claude` | `Automation` | 35,234 | v1.29.7 | Open-source registry and CLI for Claude Code components: agents, commands, skills, hooks, MCPs, settings and mods |
| [cognee](https://github.com/topoteretes/cognee) | `Multi` | `Token Optimization`, `Data` | 34,182 | v1.6.19 | Cognee: AI Memory for Agents |
| [lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | `Claude` | `Video Editing`, `Website Builder`, `Token Optimization` | 33,358 | v2.0.0 | A toolbox of film styles made in code for Claude Code: 99 ready to use, and your own. Each style is a style prompt plus a demo film made entirely in code by Claude Opus 5.5, with no video model. By Lemomo. · 一套用代码做片的风格工具箱：99 种现成风格，也能做出你自己的 |
| [cli](https://github.com/googleworkspace/cli) | `Gemini` | `Automation` | 32,934 | v0.22.5 |  Community CLI for Google Workspace APIs. |
| [huashu-design](https://github.com/alchaincyf/huashu-design) | `Claude` | `Automation` | 32,846 | v4.1.0 | Huashu Design 3.4 · 在 agent 里打一句话，拿回能交付的设计：网页 / App 原型 / App Store 宣传图 / 小红书图文 / 可编辑 PPTX / 动画 / 信息图 · 六个候选挑三个方向 · 92 种带样张的风格库 · 该是图的地方放真图 · HTML-native design skill for Claude Code, Codex, Cursor & any agent |
| [claude-skills](https://github.com/alirezarezvani/claude-skills) | `Claude`, `Gemini`, `OpenAI` | `Token Optimization`, `Data` | 31,635 | v2.14.20 | 410 Claude Code skills & agent skills & plugins (120+ Agents, custom commands, 410+ skills, customizable references, scripts)for Claude Code, Codex, Gemini CLI, Cursor, and 8 more coding agents — engineering, marketing, product, compliance, C-level advisory, research, business operations, commercial & finance, and your daily productivity skills. |
| [AiToEarn](https://github.com/yikart/AiToEarn) | `Multi` | `Automation` | 31,136 | v2.5.0 | Let's use AI to Earn! |
| [SkillSpector](https://github.com/NVIDIA/SkillSpector) | `Claude` | `Token Optimization`, `Data` | 30,677 | v2.14.0 | Security scanner for AI agent skills. Detect vulnerabilities, malicious patterns, security risks, prompt injection, data exfiltration, and supply-chain risks in Claude Code, Codex, and MCP skills before you install them. |
| [ego-lite](https://github.com/citrolabs/ego-lite) | `Claude` | `Website Builder` | 29,829 | v2.3.0 | The fastest browser for AI agents to run browser automation, built for sharing your logged-in browser state with your AI agents, like Codex or Claude Code, without disturbing you. Zero cost, zero config. |
| [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | `Claude` | `Video Editing` | 29,060 | showcase-media | AI video skill for Claude Code & Codex — cinematic, editable product promos with Remotion: 124 shot recipe cards, 150 motion previews, beat sync, sound design, Motion Workbench & JianYing (CapCut CN) export. |
| [pm-skills](https://github.com/phuryn/pm-skills) | `Claude` | `Automation` | 28,973 | v2.3.0 | PM Skills Marketplace: 100+ agentic skills, commands, and plugins — from discovery to strategy, execution, launch, and growth. |
| [planning-with-files](https://github.com/OthmanAdi/planning-with-files) | `Claude` | `Token Optimization` | 28,802 | v3.35.0 | Planning with Files (PWF) is a Markdown planning skill for AI coding agents. Resume work after a context reset, keep parallel tasks separate and record what was tested. Works with Claude Code, Codex, Cursor, OpenCode, GitHub Copilot, Hermes Agent and Pi. |
| [baoyu-skills](https://github.com/JimLiu/baoyu-skills) | `Claude` | `Automation` | 28,731 | v2.5.2 | Repository tagged with agent-skills on GitHub. |
| [agentskills](https://github.com/agentskills/agentskills) | `Multi` | `Automation` | 28,427 | - | Specification and documentation for Agent Skills |
| [elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | `Claude`, `Gemini` | `Token Optimization` | 28,292 | v0.2.0 | Open-source plugin for designing and reviewing software with agents |
| [distilly](https://github.com/titanwings/distilly) | `Claude` | `Automation` | 27,422 | - | Distilly — Distill how they think into reusable Skills for any Agent or Bot. Formerly Colleague Skill（原同事 Skill）. |
| [editor](https://github.com/pascalorg/editor) | `Multi` | `Website Builder` | 26,886 | @pascal-app/cli@1.1.6 | Open-source 3D architecture software for AECO, scan-to-BIM. Agent-friendly, browser-first, MCP, CLI. |
| [brag](https://github.com/latent-spaces/brag) | `Claude` | `Video Editing` | 24,880 | v0.6.0 | You built it. Now brag. Turn the project you just created into a short, shareable launch video with one command. |
| [khazix-skills](https://github.com/KKKKhazix/khazix-skills) | `Claude` | `Automation` | 24,679 | v1.4.3 | 数字生命卡兹克开源的 AI Skills 合集 | agent-cast（多模型协作）、leader、storage-analyzer、aihot、neat-freak、hv-analysis、khazix-writer — Claude Code, Codex & 40+ agents |
| [rea-video](https://github.com/JuneYaooo/rea-video) | `Claude` | `Video Editing`, `Token Optimization` | 21,896 | v0.1.0 | Reverse-engineer any video, shot by shot: filmed, AI-generated or coded, and how to remake it. Breakdowns in the open VIDEO.md format. 逆向一切视频，逐个镜头看是拍的、AI 生成的还是代码做的，再告诉你怎么复刻；拆解结果按 VIDEO.md 格式输出。 |
| [Google Generative AI Python](https://github.com/google-gemini/generative-ai-python) | `Gemini` | `Data`, `Automation` | 2,333 | v0.8.6 | Gemini SDK examples for building agentic workflows. |
<!-- SKILLS_TABLE_END -->

_Last updated: <!-- LAST_UPDATED -->2026-12-26<!-- LAST_UPDATED_END -->_

## Contributing

Contributions are welcome.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for contribution steps and entry format.

Please keep entries:
- Real and public
- Clearly tagged
- Relevant to agentic workflows

## License

[MIT](LICENSE)
