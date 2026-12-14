#!/usr/bin/env python3
"""Convert bare Markdown _ and ^ notation into inline LaTeX math scripts."""

from pathlib import Path
import unicodedata
import sys


def previous_atom_start(text: str, pos: int) -> tuple[int, bool]:
    """Return the start of the base atom ending just before pos."""
    end = pos
    if end == 0:
        return end, False
    # Keep combining marks with the symbol they modify (for example C̃).
    while end > 0 and unicodedata.category(text[end - 1]) == "Mn":
        end -= 1
    if end == 0:
        return end, False
    # Ignore the Unicode variation selector attached to the summation glyph.
    if ord(text[end - 1]) == 0xFE01:
        end -= 1
        if end == 0:
            return end, False
    if text[end - 1] == "}":
        depth = 0
        for i in range(end - 1, -1, -1):
            if text[i] == "}":
                depth += 1
            elif text[i] == "{":
                depth -= 1
                if depth == 0:
                    return i, True
    if text[end - 1] == ")":
        depth = 0
        for i in range(end - 1, -1, -1):
            if text[i] == ")":
                depth += 1
            elif text[i] == "(":
                depth -= 1
                if depth == 0:
                    return i, False
    start = end - 1
    if text[start].isascii() and text[start].isalpha():
        while start > 0 and text[start - 1].isascii() and text[start - 1].isalpha():
            start -= 1
    return start, False


def read_script(text: str, pos: int) -> tuple[str, int] | None:
    if pos >= len(text):
        return None
    opening = text[pos]
    if opening in "{(":
        closing = "}" if opening == "{" else ")"
        depth = 0
        for i in range(pos, len(text)):
            if text[i] == opening:
                depth += 1
            elif text[i] == closing:
                depth -= 1
                if depth == 0:
                    return text[pos + 1 : i], i + 1
        return None
    if text[pos].isascii() and text[pos].isalpha():
        i = pos + 1
        while i < len(text) and text[i].isascii() and text[i].isalpha():
            i += 1
        return text[pos:i], i
    # Consume one full UTF-8 character rather than one byte.
    i = pos + 1
    while i < len(text) and (ord(text[i]) & 0xC0) == 0x80:
        i += 1
    return text[pos:i], i


def convert_segment(text: str) -> str:
    out: list[str] = []
    cursor = 0
    i = 0
    while i < len(text):
        if text[i] not in "_^" or i == 0:
            i += 1
            continue
        base_start, is_braced_base = previous_atom_start(text, i)
        scripts: list[str] = []
        next_pos = i
        while next_pos < len(text) and text[next_pos] in "_^":
            marker = text[next_pos]
            payload = read_script(text, next_pos + 1)
            if payload is None:
                break
            value, after = payload
            scripts.append(f"{marker}{{{value}}}")
            next_pos = after
        if not scripts or base_start < cursor:
            i += 1
            continue
        out.append(text[cursor:base_start])
        base = text[base_start:i]
        if is_braced_base:
            base = r"\{" + base[1:-1] + r"\}"
        out.append("$" + base + "".join(scripts) + "$")
        cursor = next_pos
        i = next_pos
    out.append(text[cursor:])
    return "".join(out)


def convert_line(line: str) -> str:
    # Preserve fenced code blocks, inline code, and existing dollar math.
    parts: list[str] = []
    i = 0
    mode = "text"
    while i < len(line):
        if line.startswith("```", i):
            end = line.find("```", i + 3)
            if end == -1:
                parts.append(line[i:])
                break
            parts.append(line[i : end + 3])
            i = end + 3
            continue
        if line[i] == "`":
            end = line.find("`", i + 1)
            if end == -1:
                parts.append(line[i:])
                break
            parts.append(line[i : end + 1])
            i = end + 1
            continue
        if line[i] == "$":
            end = line.find("$", i + 1)
            if end == -1:
                parts.append(line[i:])
                break
            parts.append(line[i : end + 1])
            i = end + 1
            continue
        start = i
        while i < len(line) and line[i] not in "`$":
            i += 1
        parts.append(convert_segment(line[start:i]))
    return convert_arrows("".join(parts))


def convert_arrows(text: str) -> str:
    """Typeset prefix edge arrows over both endpoint symbols."""
    out: list[str] = []
    i = 0
    in_math = False

    def is_vertex(cp: int) -> bool:
        return 0x1D44E <= cp <= 0x1D467

    def is_script(cp: int) -> bool:
        return 0x2070 <= cp <= 0x209F or 0x1D62 <= cp <= 0x1D6A

    def read_vertex(start: int) -> int | None:
        if start >= len(text):
            return None
        cp = ord(text[start])
        if not is_vertex(cp):
            return None
        end = start + 1
        while end < len(text) and is_script(ord(text[end])):
            end += 1
        return end

    while i < len(text):
        if text[i] == "$":
            in_math = not in_math
            out.append(text[i])
            i += 1
            continue
        if text[i] in "→←":
            first_end = read_vertex(i + 1)
            second_end = read_vertex(first_end) if first_end is not None else None
            if first_end is not None and second_end is not None:
                command = "overrightarrow" if text[i] == "→" else "overleftarrow"
                formula = f"\\{command}{{{text[i + 1:second_end]}}}"
                out.append(formula if in_math else f"${formula}$")
                i = second_end
                continue
        out.append(text[i])
        i += 1
    return "".join(out)


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: convert_math_indices.py FILE.md")
    path = Path(sys.argv[1])
    source = path.read_text(encoding="utf-8")
    in_fence = False
    result = []
    for line in source.splitlines(keepends=True):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            result.append(line)
        elif in_fence:
            result.append(line)
        else:
            ending = "\n" if line.endswith("\n") else ""
            result.append(convert_line(line.rstrip("\n")) + ending)
    path.write_text("".join(result), encoding="utf-8")


if __name__ == "__main__":
    main()
