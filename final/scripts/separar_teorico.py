#!/usr/bin/env python3
"""Split teórico.md and generate an ordered LaTeX master document."""

from __future__ import annotations

import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "teórico.md"
OUTPUT = HERE / "teórico"
MASTER = OUTPUT / "teorico.tex"
MANIFEST = OUTPUT / "teorico-sections.txt"


def filename_title(title: str) -> str:
    """Keep Unicode letters and numbers; use underscores between title words."""
    title = title.strip().lower()
    title = re.sub(r"[^\w-]+", "_", title, flags=re.UNICODE)
    return title.strip("_-") or "sin_titulo"


def split_sections(source: str) -> list[tuple[str, str]]:
    sections: list[tuple[str, list[str]]] = []
    current_title: str | None = None
    current_lines: list[str] = []
    lint_directives: list[str] = []
    for line in source.splitlines():
        if "markdownlint-disable" in line:
            lint_directives.append(line)
        elif line.strip() and not line.lstrip().startswith("<!--"):
            break

    for line in source.splitlines():
        match = re.match(r"^##\s+(.+?)\s*#*\s*$", line)
        if match:
            if current_title is not None:
                sections.append((current_title, current_lines))
            current_title = match.group(1).strip()
            current_lines = [*lint_directives, "", line]
        elif current_title is not None:
            current_lines.append(line)

    if current_title is not None:
        sections.append((current_title, current_lines))

    return [(title, "\n".join(lines).rstrip() + "\n") for title, lines in sections]


def write_if_changed(path: Path, content: str) -> bool:
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    path.write_text(content, encoding="utf-8")
    return True


def main() -> None:
    sections = split_sections(SOURCE.read_text(encoding="utf-8"))
    if not sections:
        raise SystemExit(f"No se encontraron títulos ## en {SOURCE}")

    OUTPUT.mkdir(parents=True, exist_ok=True)
    names: list[str] = []
    for number, (title, content) in enumerate(sections, start=1):
        stem = f"{number}_{filename_title(title)}"
        names.append(stem)
        write_if_changed(OUTPUT / f"{stem}.md", content)

    write_if_changed(MANIFEST, "\n".join(names) + "\n")
    master = [
        r"\documentclass{article}",
        r"\input{final/scripts/teorico-preamble.tex}",
        r"\title{teórico}",
        r"\author{}",
        r"\date{}",
        r"\begin{document}",
        r"\maketitle",
        *(r"\input{final/scripts/teórico/" + name + r".tex}" for name in names),
        r"\end{document}",
        "",
    ]
    write_if_changed(MASTER, "\n".join(master))

    print(f"Secciones sincronizadas: {len(sections)} ({OUTPUT})")


if __name__ == "__main__":
    main()
