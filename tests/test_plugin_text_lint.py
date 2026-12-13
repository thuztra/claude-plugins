# SPDX-License-Identifier: Apache-2.0
"""The plugin's text passes the directory's "Directory policy" word check.

Run: python3 -m unittest discover -s tests -v
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import plugin_text_lint as lint  # noqa: E402

PLUGIN = ROOT / "plugins" / "thuztra"
MARKET = ROOT / ".claude-plugin" / "marketplace.json"
# The SKILL.md of v0.1.3, which the directory refused.
REFUSED = ROOT / "tests" / "fixtures" / "SKILL-v0.1.3.md"

# One string per class that must be flagged, and its class.
FLAGGED = [
    ("see https://thuztra.com/download", "url"),
    ("go to www.example.org", "url"),
    ("mail team@thuztra.com", "email"),
    ("open thuztra.com", "dotted-name"),
    ("read SKILL.md first", "dotted-name"),
    ("code like window.top", "dotted-name"),
    ("a .deb file", "dotfile"),
    ("edit .mcp.json", "agent-file"),
    ("add it to CLAUDE.md", "agent-file"),
    ("the user installs the app", "install-word"),
    ("Download it", "install-word"),
    ("run npm", "package-tool"),
    ("pip or uv or brew", "package-tool"),
    ("curl it, or wget it", "package-tool"),
    ("set $TOKEN", "shell-var"),
    ("use ${user_config.name}", "shell-var"),
    ("set MCP_TIMEOUT", "env-var"),
    ("a SessionStart hook", "hook-name"),
    ("pass --allowedTools", "cli-flag"),
    ("run it with -p", "cli-flag"),
    ("type /plugin", "slash-command"),
    ("it&#39;s", "char-code"),
    ("a &amp; b", "char-code"),
    ("[docs][1]", "link"),
    ("<https://thuztra.com>", "link"),
    ('<a href="x">x</a>', "link"),
    ("[1]: target", "link"),
    ("```\ncode\n```", "code-block"),
    ("!`date`", "skill-exec"),
    ("start a subagent", "agent-start"),
    ("run claude -p", "agent-start"),
    ("See LICENSE", "exempt-file"),
    ("the README has the steps", "exempt-file"),
    ("the homepage field", "exempt-file"),
]

# Plain text that must pass.
CLEAN = [
    "- A list item, block-bootstrap, Apache-2.0, version 0.1.4 and 5 bps.",
    "Report it as [the guide](guide) says. Pass / fail / not run, train/test.",
    "The `thuztra-backtest` skill. Not robust. Then the next sentence.",
]


class LintRules(unittest.TestCase):
    def test_each_class_is_flagged(self):
        for text, cls in FLAGGED:
            with self.subTest(text=text):
                self.assertIn(cls, {c for _l, c, _s in lint.lint_text(text)})

    def test_plain_text_passes(self):
        for text in CLEAN:
            with self.subTest(text=text):
                self.assertEqual(lint.lint_text(text), [])

    def test_link_fields_are_skipped_and_text_fields_read(self):
        doc = '{"homepage": "https://x.com", "privacyPolicyUrl": "https://x.com/p",' \
              ' "author": {"url": "https://x.com"}, "description": "get it from x.com"}'
        self.assertEqual(lint.lint_json(doc), [("description", "dotted-name", "x.com")])

    def test_refused_skill_fails(self):
        """The lint fails on the SKILL.md the directory refused, on the lines it named."""
        hits = lint.lint_text(REFUSED.read_text(encoding="utf-8"))
        found = {(line, cls) for line, cls, _s in hits}
        for expected in [(16, "install-word"), (27, "install-word"), (27, "url"),
                         (30, "url"), (44, "install-word"),
                         (78, "url"), (79, "url"), (80, "url")]:
            self.assertIn(expected, found)


class PluginText(unittest.TestCase):
    def test_plugin_folder_is_clean(self):
        problems = lint.lint_folder(PLUGIN, MARKET)
        self.assertEqual(problems, [], "\n".join(problems))

    def test_lint_reads_the_plugin_text_files(self):
        names = {p.relative_to(PLUGIN).as_posix() for p in lint.plugin_files(PLUGIN)}
        self.assertEqual(names, {".claude-plugin/plugin.json", "README.md",
                                 "skills/thuztra-backtest/SKILL.md"})


if __name__ == "__main__":
    unittest.main()
