# Contributing

Thanks for helping grow this agent skills library.

## Add a new skill

1. Edit `data/skills.json`
2. Add an entry with this shape:

```json
{
  "name": "Skill Name",
  "repo": "https://github.com/owner/repo",
  "providers": ["Claude"],
  "categories": ["Data"],
  "description": "Short practical summary"
}
```

## Tagging rules

- `providers` must include one or more: `Claude`, `Gemini`, `OpenAI`, `Multi`
- `categories` should describe practical use-cases (for example: `Video Editing`, `Photo Editing`, `Website Builder`, `Excel`, `Data`, `Fashion`, `Token Optimization`)

This project stores catalog metadata and links; skill source files stay in their original repositories and are never cloned or copied here. Public repositories tagged `agent-skills` with at least 100 stars are added automatically, up to 25 per run. The updater infers provider and category tags from GitHub metadata; please correct those tags when they do not accurately describe the project.

## Validation

Run:

```bash
python scripts/update_skills_readme.py
```

This discovers eligible repository metadata, updates `data/skills.json`, and refreshes the generated table in `README.md`.

## Review expectations

PRs should add real, public repositories and include clear provider/category tags.
