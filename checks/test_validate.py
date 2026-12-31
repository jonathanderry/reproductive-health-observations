# SPDX-License-Identifier: MIT
import json
import tempfile
import unittest
from pathlib import Path

from validate import check

DATA = Path(__file__).resolve().parents[1] / "fixtures/cases.json"


class CorpusTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.file = self.root / "fixtures/cases.json"
        self.file.parent.mkdir()
        self.cases = json.loads(DATA.read_text(encoding="utf-8"))
        self.file.write_bytes(DATA.read_bytes())

    def test_valid(self):
        (self.root / "fixtures/index.md").write_text(
            "[cases](cases.json#section) [home](../fixtures/) [web](https://example.org)")
        self.assertEqual(check(self.root), [])

    def test_invalid_structure(self):
        for content in ("[", "{}", "[]", "[null]", "[{}]"):
            with self.subTest(content=content):
                self.file.write_text(content)
                self.assertTrue(check(self.root))

    def test_fields_and_losses(self):
        for field, value in (("id", " "), ("input", None), ("target", []),
                             ("answer", 1), ("reverse", ""), ("outcome", "other"),
                             ("loss", "missing"), ("loss", [None]), ("loss", [" "])):
            with self.subTest(field=field):
                self.file.write_text(json.dumps([{**self.cases[1], field: value}]))
                self.assertTrue(check(self.root))
        for case in self.cases:
            changed = {**case, "loss": [] if case["loss"] else self.cases[1]["loss"]}
            self.file.write_text(json.dumps([changed]))
            self.assertTrue(check(self.root))

    def test_duplicate(self):
        self.file.write_text(json.dumps(self.cases + self.cases[:1]))
        self.assertIn("duplicate", str(check(self.root)))

    def test_bad_links(self):
        for target in ("missing.md", "../", "%2e%2e/", "/"):
            with self.subTest(target=target):
                (self.root / "index.md").write_text(f"[link]({target})")
                self.assertIn("index.md:1", str(check(self.root)))
