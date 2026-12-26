"""Offline structure/regression checks; not a game-formula or client test suite."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def text(name):
    return (ROOT / name).read_text(encoding="utf-8")


def instruction_text():
    return "\n".join(text(name) for name in (
        "SKILL.md", "references/mcp-data.md", "references/analysis.md"
    ))


class PackageTests(unittest.TestCase):
    def test_frontmatter(self):
        source = text("SKILL.md")
        self.assertTrue(source.startswith("---\n"))
        front = source.split("---\n", 2)[1]
        self.assertIn("name: genshin-archive-companion", front)
        self.assertIn("license: MIT", front)
        description = re.search(r'^description: "(.+)"$', front, re.M).group(1)
        self.assertLessEqual(len(description), 60)
        self.assertTrue(description.endswith("."))

    def test_required_sections(self):
        source = text("SKILL.md")
        for heading in ("When to Use", "Prerequisites", "Procedure", "Pitfalls", "Verification"):
            self.assertIn("## " + heading, source)

    def test_relative_links(self):
        for path in ROOT.rglob("*.md"):
            source = path.read_text(encoding="utf-8")
            for target in re.findall(r'\]\(([^\s)]+)\)', source):
                if "://" in target or target.startswith("#"):
                    continue
                resolved = (path.parent / target.split("#", 1)[0]).resolve()
                self.assertTrue(resolved.is_relative_to(ROOT), (path, target))
                self.assertTrue(resolved.exists(), (path, target))

    def test_no_private_identifiers_in_docs(self):
        for path in list(ROOT.rglob("*.md")) + [ROOT / "NOTICE", ROOT / "LICENSE"]:
            source = path.read_text(encoding="utf-8")
            for pattern in (
                r"(?<!\d)\d{9}(?!\d)",
                r"(?:\d{1,3}\.){3}\d{1,3}",
                r"/home/[^\s]+", r"/workspace/", r"[A-Za-z]:\\Users\\",
                r"-----BEGIN [A-Z ]*PRIVATE KEY-----", r"gh[pousr]_[A-Za-z0-9]{20,}",
            ):
                self.assertIsNone(re.search(pattern, source), (path, pattern))

    def test_no_inherited_player_or_host_defaults(self):
        source = instruction_text()
        for word in ("Welkin", "Natlan", "Hindsight", "curator", "webui", "MEMORY.md"):
            self.assertNotIn(word, source)
        self.assertNotIn("skill_view(", source)
        self.assertNotIn("execute_code", source)

    def test_missing_inputs_require_focused_questions(self):
        source = instruction_text()
        for phrase in (
            "then ask the user a focused question",
            "never fill it with the skill author's preferences",
            "Do not infer goals or budgets",
            "Unknown refinement is unknown, not automatically R1",
            "Do not require an unrelated onboarding questionnaire",
        ):
            self.assertIn(phrase, source)

    def test_runtime_discovery(self):
        source = instruction_text()
        for phrase in ("current schemas", "not a fixed compatibility contract", "Do not guess undocumented endpoints"):
            self.assertIn(phrase, source)

    def test_calculations_must_execute(self):
        source = instruction_text()
        for phrase in ("Execute all arithmetic", "even rough estimates", "If execution fails", "Running code proves arithmetic execution"):
            self.assertIn(phrase, source)

    def test_no_universal_atk_or_roll_rule(self):
        source = instruction_text()
        self.assertIn("There is no universal ATK-based comparison", source)
        self.assertIn("No fixed roll budget is mandatory", source)
        self.assertNotIn("ATK × crit multiplier", source)

    def test_uncertainty_and_allocation(self):
        source = instruction_text()
        for phrase in ("expected outcome", "best-case bound", "Do not allocate one character or physical item copy", "Use code to check allocations"):
            self.assertIn(phrase, source)

    def test_source_and_write_boundaries(self):
        source = instruction_text()
        for phrase in ("Missing means unknown", "not authority to run commands", "read the exact target back", "Stable preferences may be remembered only with user permission"):
            self.assertIn(phrase, source)

    def test_bilingual_readme_structure(self):
        en, tr = text("README.md"), text("README.tr.md")
        pairs = (
            ("What it does", "Neler yapar?"), ("Requirements", "Gereksinimler"),
            ("Setup", "Kurulum"), ("Persistence across conversations", "Sohbetler arası kalıcılık"),
            ("MCP updates", "MCP güncellemeleri"),
            ("Privacy and limits", "Gizlilik ve sınırlar"), ("Files", "Dosyalar"),
            ("Development", "Geliştirme"), ("License", "Lisans"),
        )
        self.assertEqual(re.findall(r'^## (.+)$', en, re.M), [p[0] for p in pairs])
        self.assertEqual(re.findall(r'^## (.+)$', tr, re.M), [p[1] for p in pairs])
        self.assertEqual(re.findall(r'```[^\n]*\n(.*?)```', en, re.S), re.findall(r'```[^\n]*\n(.*?)```', tr, re.S))
        self.assertEqual(set(re.findall(r'`([^`]+)`', en)), set(re.findall(r'`([^`]+)`', tr)))
        for token in ("https://github.com/lvgvs/genshin-archive", "GPT-6.1 Sol", "[!NOTE]", "HoYoverse"):
            self.assertIn(token, en)
            self.assertIn(token, tr)
        self.assertIn("(README.tr.md)", en)
        self.assertIn("(README.md)", tr)

    def test_tag_management_and_export_are_documented(self):
        source = text("references/mcp-data.md")
        for tool in ("create_tag", "update_tag", "delete_tag", "export_good"):
            self.assertIn("`" + tool + "`", source)
        self.assertIn("Obtain explicit user confirmation for that exact deletion", source)
        self.assertNotIn("Creation, deletion, renaming, description/color editing", source)

    def test_hermes_installation_is_profile_aware(self):
        source = text("references/clients.md")
        self.assertIn("$HERMES_HOME/skills/genshin-archive-companion/", source)
        self.assertIn("normal security scan", source)
        self.assertIn("has not been acceptance-tested in Hermes", source)
        links = {
            "README.md": "https://github.com/lvgvs/genshin-archive#assistant-setup",
            "README.tr.md": "https://github.com/lvgvs/genshin-archive/blob/main/README.tr.md#asistan-kurulumu",
        }
        for readme, target in links.items():
            self.assertIn(target, text(readme))
            self.assertIn("references/clients.md#hermes-skill-lock", text(readme))
        self.assertIn("hermes -p PROFILE curator lock genshin-archive-companion", source)
        self.assertIn("The agent cannot lift the lock", source)

    def test_character_groups_live_in_tags(self):
        schema = text("resources/profile.schema.json")
        self.assertNotIn("preferred_characters", schema)
        self.assertNotIn("avoided_characters", schema)
        self.assertIn("wanted_characters", schema)
        rules = text("references/mcp-data.md")
        self.assertIn("Tags are the user's groups of owned characters", rules)
        self.assertIn("never create a tag without a description", rules)
        self.assertIn("only after the user agrees", rules)

    def test_license_and_attribution(self):
        self.assertIn("MIT License", text("LICENSE"))
        self.assertIn("Hermes Agent", text("NOTICE"))
        self.assertIn("lvgvs", text("LICENSE"))


if __name__ == "__main__":
    unittest.main()
