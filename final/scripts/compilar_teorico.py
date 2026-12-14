#!/usr/bin/env python3
"""Convert changed Markdown sections and compile the ordered master PDF."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "final/scripts/teórico"
MANIFEST = OUTPUT / "teorico-sections.txt"
MASTER = OUTPUT / "teorico.tex"
FILTER = ROOT / "final/scripts/teorico-latex.lua"
PREAMBLE = ROOT / "final/scripts/teorico-preamble.tex"
HEADER = ROOT / "final/scripts/teorico-latex-header.tex"
COMPILER = Path(__file__)
PDF = OUTPUT / "teorico.pdf"
FINAL_PDF = ROOT / "final/teórico.pdf"


def run(command: list[str], *, quiet: bool = False) -> None:
    result = subprocess.run(
        ["rtk", *command],
        cwd=ROOT,
        check=False,
        stdout=subprocess.DEVNULL if quiet else None,
        stderr=subprocess.DEVNULL if quiet else None,
    )
    if result.returncode:
        if quiet and command[0] == "xelatex":
            raise SystemExit(f"Falló XeLaTeX; revisá {OUTPUT / 'teorico.log'}")
        raise SystemExit(result.returncode)


def newer_than(path: Path, target: Path) -> bool:
    return path.exists() and (not target.exists() or path.stat().st_mtime > target.stat().st_mtime)


def main() -> None:
    names = [line.strip() for line in MANIFEST.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not names:
        raise SystemExit(f"No hay secciones en {MANIFEST}")

    changed_sections: list[str] = []
    for name in names:
        markdown = OUTPUT / f"{name}.md"
        latex = OUTPUT / f"{name}.tex"
        if (
            not latex.exists()
            or newer_than(markdown, latex)
            or newer_than(FILTER, latex)
            or newer_than(COMPILER, latex)
        ):
            run([
                "pandoc", str(markdown),
                "--from", "markdown",
                "--to", "latex",
                f"--lua-filter={FILTER.relative_to(ROOT)}",
                "-o", str(latex),
            ])
            changed_sections.append(name)

    compile_needed = (
        not PDF.exists()
        or newer_than(MASTER, PDF)
        or newer_than(PREAMBLE, PDF)
        or newer_than(HEADER, PDF)
        or bool(changed_sections)
    )

    if compile_needed:
        run([
            "xelatex",
            "-interaction=nonstopmode",
            "-halt-on-error",
            f"-output-directory={OUTPUT.relative_to(ROOT)}",
            str(MASTER.relative_to(ROOT)),
        ], quiet=True)
    else:
        print("No hubo cambios; se conserva el PDF existente.")

    if newer_than(PDF, FINAL_PDF):
        run(["cp", str(PDF), str(FINAL_PDF)])
    if changed_sections:
        print("Secciones convertidas por Pandoc: " + ", ".join(changed_sections))
    print(f"Ubicación PDF: {Path(os.path.relpath(FINAL_PDF, Path.cwd()))}")


if __name__ == "__main__":
    main()
