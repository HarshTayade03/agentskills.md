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
| [AutoGen](https://github.com/microsoft/autogen) | `Multi` | `Automation`, `Data` | - | - | Multi-agent framework for orchestrating autonomous workflows. |
| [crewAI](https://github.com/crewAIInc/crewAI) | `Multi` | `Automation`, `Website Builder` | - | - | Agent role-based orchestration for production automation tasks. |
| [LangGraph](https://github.com/langchain-ai/langgraph) | `Multi` | `Data`, `Automation` | - | - | Stateful graph framework for reliable long-running agents. |
| [OpenHands](https://github.com/All-Hands-AI/OpenHands) | `Multi` | `Website Builder`, `Automation` | - | - | Software engineering agent platform for coding and task execution. |
| [browser-use](https://github.com/browser-use/browser-use) | `Multi` | `Website Builder`, `Data` | - | - | Browser automation toolkit for web-native agent skills. |
| [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook) | `Claude` | `Token Optimization`, `Data` | - | - | Claude-focused skill patterns and implementation recipes. |
| [Google Generative AI Python](https://github.com/google-gemini/generative-ai-python) | `Gemini` | `Data`, `Automation` | - | - | Gemini SDK examples for building agentic workflows. |
| [OpenAI Cookbook](https://github.com/openai/openai-cookbook) | `OpenAI` | `Data`, `Token Optimization` | - | - | Practical patterns for OpenAI-powered agents and tools. |
| [Model Context Protocol Servers](https://github.com/modelcontextprotocol/servers) | `Multi` | `Data`, `Excel` | - | - | Reusable MCP servers that expand agent tool capabilities. |
| [ComfyUI](https://github.com/comfyanonymous/ComfyUI) | `Multi` | `Photo Editing`, `Video Editing`, `Fashion` | - | - | Node-based visual generation workflows for image/video creative pipelines. |
<!-- SKILLS_TABLE_END -->

_Last updated: <!-- LAST_UPDATED -->2026-10-31<!-- LAST_UPDATED_END -->_

## Contributing

Contributions are welcome.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for contribution steps and entry format.

Please keep entries:
- Real and public
- Clearly tagged
- Relevant to agentic workflows

## License

[MIT](LICENSE)
