import unittest
from unittest.mock import patch

from scripts.update_skills_readme import Skill, discover_new_skills


class DiscoverNewSkillsTests(unittest.TestCase):
    def test_discovers_new_repositories_and_skips_known_or_forked(self):
        existing = [
            Skill(
                name="Existing",
                repo_url="https://github.com/example/existing",
                providers=["Multi"],
                categories=["Automation"],
                description="Already listed",
            )
        ]
        results = {
            "items": [
                {
                    "name": "new-skill",
                    "full_name": "example/new-skill",
                    "html_url": "https://github.com/example/new-skill",
                    "stargazers_count": 145,
                    "description": "Gemini video workflow",
                    "topics": ["gemini", "video-editing"],
                },
                {
                    "name": "existing",
                    "full_name": "example/existing",
                    "html_url": "https://github.com/example/existing",
                    "stargazers_count": 500,
                },
                {
                    "name": "fork",
                    "full_name": "example/fork",
                    "html_url": "https://github.com/example/fork",
                    "stargazers_count": 200,
                    "fork": True,
                },
                {
                    "name": "private",
                    "full_name": "example/private",
                    "html_url": "https://github.com/example/private",
                    "stargazers_count": 300,
                    "private": True,
                },
                {
                    "name": "small",
                    "full_name": "example/small",
                    "html_url": "https://github.com/example/small",
                    "stargazers_count": 99,
                },
            ]
        }

        with patch("scripts.update_skills_readme._fetch_json", return_value=results):
            discovered = discover_new_skills(existing)

        self.assertEqual(len(discovered), 1)
        self.assertEqual(discovered[0].name, "new-skill")
        self.assertEqual(discovered[0].providers, ["Gemini"])
        self.assertEqual(discovered[0].categories, ["Video Editing"])

    def test_caps_discovery_at_25_repositories_per_run(self):
        repositories = [
            {
                "name": f"skill-{index}",
                "full_name": f"example/skill-{index}",
                "html_url": f"https://github.com/example/skill-{index}",
                "stargazers_count": 100,
                "topics": ["agent-skills"],
            }
            for index in range(26)
        ]
        with patch(
            "scripts.update_skills_readme._fetch_json",
            return_value={"items": repositories},
        ):
            discovered = discover_new_skills([])

        self.assertEqual(len(discovered), 25)

    def test_fails_when_github_discovery_fails(self):
        with patch("scripts.update_skills_readme._fetch_json", return_value=None):
            with self.assertRaisesRegex(RuntimeError, "discovery failed"):
                discover_new_skills([])


if __name__ == "__main__":
    unittest.main()
