"""Minimal, strict parser for the YAML subset used in note front matter.

Only the standard library is available in the tests, so this module parses
the small part of YAML 1.2 that the templates and example notes use, and
rejects everything else instead of guessing:

* one ``key: value`` pair per line, no indentation, no duplicate keys;
* values: empty (null), plain scalars, single- or double-quoted strings, and
  flow sequences (``[a, "b", [c]]``), which may be nested;
* ``#`` comments after whitespace.

Block sequences, mappings, anchors, tags and multi-line scalars raise
``FrontMatterError``. A file that passes is therefore valid YAML with the
structure shown by the returned values.
"""

from __future__ import annotations

import re

KEY_LINE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*):(?: (.*))?$")
RESERVED_START = set("{}&*!|>%@`")
DOUBLE_ESCAPES = {'"': '"', "\\": "\\", "/": "/", "n": "\n", "t": "\t"}

Value = None | int | str | list["Value"]


class FrontMatterError(ValueError):
    """The front matter is not valid YAML within the supported subset."""


def split(text: str) -> tuple[list[str], str]:
    """Return (front matter lines, body). Raise FrontMatterError if missing."""
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise FrontMatterError("file does not start with front matter")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise FrontMatterError("front matter is not closed") from exc
    return lines[1:end], "\n".join(lines[end + 1 :])


def parse(lines: list[str]) -> dict[str, Value]:
    """Parse front matter lines into a dict of typed values."""
    data: dict[str, Value] = {}
    for number, line in enumerate(lines, 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if "\t" in line:
            raise FrontMatterError(f"line {number}: tab characters are not allowed")
        match = KEY_LINE.match(line)
        if not match:
            raise FrontMatterError(f"line {number}: expected 'key: value', got {line!r}")
        key, raw = match.group(1), match.group(2) or ""
        if key in data:
            raise FrontMatterError(f"line {number}: duplicate key {key!r}")
        try:
            data[key] = _parse_value(raw)
        except FrontMatterError as exc:
            raise FrontMatterError(f"line {number} ({key}): {exc}") from exc
    return data


def _parse_value(raw: str) -> Value:
    value, pos = _parse_node(raw, 0, in_flow=False)
    rest = raw[pos:]
    comment_ok = rest.lstrip().startswith("#") and (pos == 0 or raw[pos - 1] == " " or rest[0] == " ")
    if rest.strip() and not comment_ok:
        raise FrontMatterError(f"unexpected text after value: {rest!r}")
    return value


def _skip_spaces(text: str, pos: int) -> int:
    while pos < len(text) and text[pos] == " ":
        pos += 1
    return pos


def _parse_node(text: str, pos: int, in_flow: bool) -> tuple[Value, int]:
    pos = _skip_spaces(text, pos)
    if pos >= len(text) or text[pos] == "#":
        if in_flow:
            raise FrontMatterError("empty item in flow sequence")
        return None, pos
    char = text[pos]
    if char == "[":
        return _parse_sequence(text, pos)
    if char == '"':
        return _parse_double(text, pos)
    if char == "'":
        return _parse_single(text, pos)
    if char in RESERVED_START or (char == "-" and text[pos : pos + 2] in ("- ", "-")):
        raise FrontMatterError(f"unsupported construct starting with {char!r}")
    return _parse_plain(text, pos, in_flow)


def _parse_sequence(text: str, pos: int) -> tuple[list[Value], int]:
    items: list[Value] = []
    pos = _skip_spaces(text, pos + 1)
    if pos < len(text) and text[pos] == "]":
        return items, pos + 1
    while True:
        item, pos = _parse_node(text, pos, in_flow=True)
        items.append(item)
        pos = _skip_spaces(text, pos)
        if pos >= len(text):
            raise FrontMatterError("unclosed flow sequence")
        if text[pos] == ",":
            pos += 1
            continue
        if text[pos] == "]":
            return items, pos + 1
        raise FrontMatterError(f"unexpected {text[pos]!r} in flow sequence")


def _parse_double(text: str, pos: int) -> tuple[str, int]:
    out: list[str] = []
    pos += 1
    while pos < len(text):
        char = text[pos]
        if char == '"':
            return "".join(out), pos + 1
        if char == "\\":
            pos += 1
            if pos >= len(text) or text[pos] not in DOUBLE_ESCAPES:
                raise FrontMatterError("unsupported escape in double-quoted string")
            out.append(DOUBLE_ESCAPES[text[pos]])
        else:
            out.append(char)
        pos += 1
    raise FrontMatterError("unclosed double-quoted string")


def _parse_single(text: str, pos: int) -> tuple[str, int]:
    out: list[str] = []
    pos += 1
    while pos < len(text):
        if text[pos] == "'":
            if text[pos + 1 : pos + 2] == "'":
                out.append("'")
                pos += 2
                continue
            return "".join(out), pos + 1
        out.append(text[pos])
        pos += 1
    raise FrontMatterError("unclosed single-quoted string")


def _parse_plain(text: str, pos: int, in_flow: bool) -> tuple[Value, int]:
    start = pos
    stop_chars = ",[]{}" if in_flow else ""
    while pos < len(text):
        char = text[pos]
        if char in stop_chars:
            break
        if char == "#" and text[pos - 1] == " ":
            break
        if char == ":" and (pos + 1 == len(text) or text[pos + 1] == " " or text[pos + 1] in stop_chars):
            raise FrontMatterError("':' followed by a space is not allowed in a plain scalar")
        pos += 1
    scalar = text[start:pos].rstrip()
    if not scalar:
        raise FrontMatterError("empty value")
    if re.fullmatch(r"-?[0-9]+", scalar):
        return int(scalar), start + len(scalar)
    return scalar, start + len(scalar)
