"""Structural checks for the templates and the example vault.

These tests cannot run Obsidian, Templater or Dataview. They check what can be
checked statically: front matter shape, Templater tag balance, code fences,
query syntax basics, and that every wiki link in the example vault resolves.

Run with: python3 -I -m unittest discover -s tests -v
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

import frontmatter
from frontmatter import FrontMatterError

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"
VAULT = ROOT / "examples" / "vault"

WIKI_LINK = re.compile(r"\[\[([^\]|#]*)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
FENCE = re.compile(r"^```")
DQL_START = ("LIST", "TABLE", "TASK", "CALENDAR")

EXPECTED_TEMPLATES = {"Project.md": "project", "Tool.md": "tool", "Team.md": "team"}
FOLDER_TYPES = {"Projects": "project", "Tools": "tool", "Teams": "team"}


def split_front_matter(text: str) -> tuple[list[str], str]:
    return frontmatter.split(text)


def meta(path: Path) -> dict:
    """Parsed front matter of a note (raises FrontMatterError if invalid)."""
    lines, _ = frontmatter.split(path.read_text(encoding="utf-8"))
    return frontmatter.parse(lines)


def code_blocks(body: str) -> list[tuple[str, list[str]]]:
    """Return (language, lines) for every fenced code block."""
    blocks: list[tuple[str, list[str]]] = []
    lang: str | None = None
    current: list[str] = []
    for line in body.splitlines():
        if FENCE.match(line):
            if lang is None:
                lang = line[3:].strip()
                current = []
            else:
                blocks.append((lang, current))
                lang = None
        elif lang is not None:
            current.append(line)
    if lang is not None:
        raise ValueError("unclosed code fence")
    return blocks


def prose(body: str) -> str:
    """Body text with fenced code blocks and inline code removed."""
    out: list[str] = []
    in_code = False
    for line in body.splitlines():
        if FENCE.match(line):
            in_code = not in_code
            continue
        if not in_code:
            out.append(re.sub(r"`[^`]*`", "", line))
    return "\n".join(out)


def markdown_files(folder: Path) -> list[Path]:
    return sorted(folder.rglob("*.md"))


class TemplateTests(unittest.TestCase):
    def test_expected_templates_exist(self) -> None:
        names = {p.name for p in markdown_files(TEMPLATES)}
        self.assertEqual(names, set(EXPECTED_TEMPLATES))

    def test_front_matter(self) -> None:
        for path in markdown_files(TEMPLATES):
            with self.subTest(template=path.name):
                data = meta(path)
                self.assertEqual(data.get("type"), EXPECTED_TEMPLATES[path.name])
                for key in ("created", "updated", "status", "aliases", "tags"):
                    self.assertIn(key, data)
                self.assertEqual(data["aliases"], [])
                self.assertEqual(data["tags"], [EXPECTED_TEMPLATES[path.name]])
                self.assertIsInstance(data["created"], str)

    def test_templater_only(self) -> None:
        for path in markdown_files(TEMPLATES):
            with self.subTest(template=path.name):
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("{{title}}", text, "core Templates syntax is not processed by Templater")
                self.assertNotIn("{{date}}", text)
                self.assertEqual(text.count("<%"), text.count("%>"), "unbalanced Templater tags")
                self.assertIn("<% tp.file.title %>", text)
                for tag in re.findall(r"<%(.*?)%>", text):
                    self.assertRegex(tag.strip(), r"^tp\.(date|file)\.[a-z_]+(\(.*\))?$")

    def test_dataview_blocks(self) -> None:
        for path in markdown_files(TEMPLATES) + markdown_files(VAULT):
            with self.subTest(file=path.name):
                _, body = split_front_matter(path.read_text(encoding="utf-8"))
                for lang, lines in code_blocks(body):
                    if lang != "dataview":
                        continue
                    self.assertTrue(lines and lines[0].startswith(DQL_START), lines[:1])
                    query = "\n".join(lines)
                    self.assertEqual(query.count("("), query.count(")"), "unbalanced parentheses")
                    self.assertEqual(query.count('"') % 2, 0, "unbalanced quotes")

    def test_team_query_identical_everywhere(self) -> None:
        def team_query(path: Path) -> str:
            _, body = split_front_matter(path.read_text(encoding="utf-8"))
            queries = ["\n".join(lines) for lang, lines in code_blocks(body) if lang == "dataview"]
            return next(q for q in queries if "flat(list(team), 3)" in q)

        reference = team_query(TEMPLATES / "Team.md")
        self.assertIn(reference, (ROOT / "docs" / "dataview-queries.md").read_text(encoding="utf-8"))
        for path in markdown_files(VAULT / "Teams"):
            with self.subTest(team=path.name):
                self.assertEqual(team_query(path), reference)


class ExampleVaultTests(unittest.TestCase):
    def setUp(self) -> None:
        self.notes = markdown_files(VAULT)
        self.names = {p.stem.lower() for p in self.notes}

    def test_vault_has_each_note_type(self) -> None:
        for folder, kind in FOLDER_TYPES.items():
            with self.subTest(folder=folder):
                files = markdown_files(VAULT / folder)
                self.assertTrue(files, f"no example notes in {folder}")
                for path in files:
                    self.assertEqual(meta(path).get("type"), kind, path.name)

    def test_no_unrendered_template_syntax(self) -> None:
        for path in self.notes:
            with self.subTest(note=path.name):
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("<%", text)
                self.assertNotIn("{{", text)

    def test_links_resolve(self) -> None:
        for path in self.notes:
            with self.subTest(note=path.name):
                text = path.read_text(encoding="utf-8")
                fm, body = split_front_matter(text)
                targets = WIKI_LINK.findall(prose(body)) + WIKI_LINK.findall("\n".join(fm))
                for target in targets:
                    self.assertIn(target.strip().lower(), self.names, f"unresolved link [[{target}]]")

    def test_front_matter_links_are_quoted(self) -> None:
        for path in self.notes:
            fm, _ = split_front_matter(path.read_text(encoding="utf-8"))
            for line in fm:
                with self.subTest(note=path.name, line=line):
                    for match in re.finditer(r"\[\[", line):
                        before = line[: match.start()]
                        self.assertTrue(before.endswith('"'), "front matter links must be quoted")

    def test_front_matter_is_valid_yaml(self) -> None:
        for path in self.notes:
            with self.subTest(note=path.name):
                data = meta(path)
                self.assertIsInstance(data.get("tags"), list)

    def test_team_field_variants_are_demonstrated(self) -> None:
        values = [meta(p).get("team") for p in self.notes]
        values = [v for v in values if v]
        self.assertIn("[[Platform Team]]", values, "single quoted link")
        self.assertTrue(
            any(isinstance(v, list) and all(str(x).startswith("[[") for x in v) for v in values),
            "list of links",
        )
        self.assertTrue(
            any(isinstance(v, list) and any(not str(x).startswith("[[") for x in v) for v in values),
            "mixed list of link and plain name",
        )
        self.assertTrue(any(isinstance(v, str) and not v.startswith("[[") for v in values), "alias")

    def test_aliases_used_as_text_exist(self) -> None:
        known = set(self.names)
        for path in markdown_files(VAULT / "Teams"):
            known.update(str(a).lower() for a in meta(path).get("aliases") or [])
        for path in self.notes:
            team = meta(path).get("team")
            items = team if isinstance(team, list) else [team] if team else []
            for item in items:
                text = str(item)
                if text.startswith("[["):
                    text = text[2:-2]
                with self.subTest(note=path.name, team=item):
                    self.assertIn(text.lower(), known)


class FrontMatterParserTests(unittest.TestCase):
    def parse(self, *lines: str) -> dict:
        return frontmatter.parse(list(lines))

    def test_scalars_and_comments(self) -> None:
        data = self.parse(
            "type: project",
            "progress: 40 # 0-100",
            "summary:",
            'created: <% tp.date.now("YYYY-MM-DD") %>',
            "category: # software | platform",
            "url: https://tickets.example.com",
        )
        self.assertEqual(data["type"], "project")
        self.assertEqual(data["progress"], 40)
        self.assertIsNone(data["summary"])
        self.assertEqual(data["created"], '<% tp.date.now("YYYY-MM-DD") %>')
        self.assertIsNone(data["category"])
        self.assertEqual(data["url"], "https://tickets.example.com")

    def test_quoted_and_flow_sequences(self) -> None:
        data = self.parse(
            'team: ["[[Service Desk]]", "Platform Team"]',
            "aliases: [NetOps, 'It''s Team']",
            "empty: []",
            'single: "[[Network Team]]"',
        )
        self.assertEqual(data["team"], ["[[Service Desk]]", "Platform Team"])
        self.assertEqual(data["aliases"], ["NetOps", "It's Team"])
        self.assertEqual(data["empty"], [])
        self.assertEqual(data["single"], "[[Network Team]]")

    def test_unquoted_link_is_a_nested_list(self) -> None:
        # This is how YAML reads an unquoted link, and why links must be quoted.
        self.assertEqual(self.parse("team: [[Network Team]]")["team"], [["Network Team"]])

    def test_invalid_front_matter_is_rejected(self) -> None:
        invalid = [
            "  indented: value",
            "no colon here",
            "key: value: more",
            'key: "unclosed',
            "key: [a, b",
            "key: {a: b}",
            "key: &anchor value",
            "key: |",
            "- item",
            "key:\tvalue",
            "key: [a,, b]",
            'key: "a" trailing',
        ]
        for line in invalid:
            with self.subTest(line=line), self.assertRaises(FrontMatterError):
                self.parse(line)
        with self.assertRaises(FrontMatterError):
            self.parse("a: 1", "a: 2")

    def test_split_requires_closed_front_matter(self) -> None:
        with self.assertRaises(FrontMatterError):
            frontmatter.split("# no front matter")
        with self.assertRaises(FrontMatterError):
            frontmatter.split("---\ntype: note\n")


if __name__ == "__main__":
    unittest.main()
