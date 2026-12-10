"""The Claude plugin directory refuses plugin text with commands or web addresses.

Its automatic check flags install steps, shell commands, package manager names,
settings file names and web addresses anywhere in the plugin's text. Links may
only live in the homepage field of plugin.json.
"""

import json
import re
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent / "plugin"

FORBIDDEN = [
    r"https?://",
    r"www\.",
    r"\b[\w.-]+\.(com|org|io|dev|net|sh)\b",
    r"\b[\w.+-]+@[\w-]+\.\w+",
    r"```",
    r"\]\(",
    r"\b(uvx|uv|pip|pipx|npm|npx|brew|curl|wget)\b",
    r"\bPyPI\b",
    r"/plugin\b",
    r"\$\{?\w+",
    r"&#\d+;",
    r"\.mcp\.json|CLAUDE\.md|SessionStart|--allowedTools|user_config",
]


def plugin_text_files():
    for path in sorted(PLUGIN.rglob("*")):
        if path.is_file() and path.suffix in {".md", ".json", ".txt", ".yaml", ".yml"}:
            yield path


class TestPluginDirectoryPolicy(unittest.TestCase):
    def test_no_commands_or_web_addresses(self):
        for path in plugin_text_files():
            text = path.read_text(encoding="utf-8")
            if path.name == "plugin.json":
                data = json.loads(text)
                data.pop("homepage", None)
                text = json.dumps(data)
            for pattern in FORBIDDEN:
                with self.subTest(file=str(path.relative_to(PLUGIN)), pattern=pattern):
                    self.assertIsNone(re.search(pattern, text, re.IGNORECASE))

    def test_only_homepage_link_in_manifest(self):
        data = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertNotIn("repository", data)
        self.assertNotIn("url", data.get("author", {}))


if __name__ == "__main__":
    unittest.main()
