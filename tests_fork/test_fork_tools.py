from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_divergence
import check_links


class ForkToolsTests(unittest.TestCase):
    def test_upstream_baseline_has_full_url_and_watermarks(self) -> None:
        data = json.loads((ROOT / "tools" / "upstream_baseline.json").read_text(encoding="utf-8"))
        self.assertTrue(data["repo"].startswith("https://github.com/"))
        self.assertTrue(data["repo"].endswith(".git"))
        self.assertEqual(len(data["reviewed_through"]), 40)
        for key in ("reviewed_pr_through", "reviewed_issue_through"):
            self.assertIsInstance(data[key], int)

    def test_skill_entrypoints_exist_with_frontmatter(self) -> None:
        for skill in ("code-cleanup-helper", "run-benchmark-driven-rd"):
            p = ROOT / skill / "SKILL.md"
            with self.subTest(skill=skill):
                self.assertTrue(p.is_file())
                text = p.read_text(encoding="utf-8")
                self.assertTrue(text.startswith("---"))
                self.assertIn("name:", text.split("---", 2)[1])

    def test_check_links_ignores_fenced_code_and_passes(self) -> None:
        self.assertEqual(check_links.main(ROOT), 0)

    def test_check_divergence_passes(self) -> None:
        with mock.patch.object(sys, "argv", ["check_divergence.py"]):
            self.assertEqual(check_divergence.main(), 0)

    def test_provider_portability_is_manual_only(self) -> None:
        text = (ROOT / ".github" / "workflows" / "provider-portability.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", text)
        self.assertNotIn("branches: [main]", text)


if __name__ == "__main__":
    unittest.main()
