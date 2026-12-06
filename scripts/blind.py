#!/usr/bin/env python3
"""Prepara copias anonimizadas (A/B/C) sin cabecera YAML para evaluación a ciegas."""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
from pathlib import Path

PROVIDERS = ["anthropic", "openai", "google"]
LABELS = ["A", "B", "C"]
YAML_FRONTMATTER_RE = re.compile(
    r"\A---[ \t]*\r?\n.*?\r?\n---[ \t]*(?:\r?\n|$)",
    flags=re.DOTALL,
)


def strip_yaml_frontmatter(text: str) -> str:
    match = YAML_FRONTMATTER_RE.match(text)
    if match:
        return text[match.end():].lstrip("\r\n")
    return text


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Genera eval/<id>/{A,B,C}.md en orden aleatorio sin cabecera YAML."
    )
    parser.add_argument("chapter_id", help="Identificador del capítulo (ej. p01-c03)")
    args = parser.parse_args()

    chapter_id = args.chapter_id.strip()
    if not re.fullmatch(r"p\d{2}-c\d{2}", chapter_id):
        print(
            f"Error: identificador inválido '{chapter_id}'. Se esperaba formato pXX-cYY.",
            file=sys.stderr,
        )
        return 1

    repo_root = Path(__file__).resolve().parent.parent
    sources: dict[str, Path] = {}
    for provider in PROVIDERS:
        src = repo_root / "translations" / provider / f"{chapter_id}.md"
        if not src.is_file():
            print(f"Error: no se encontró {src}", file=sys.stderr)
            return 1
        sources[provider] = src

    shuffled = PROVIDERS[:]
    random.shuffle(shuffled)

    eval_dir = repo_root / "eval" / chapter_id
    eval_dir.mkdir(parents=True, exist_ok=True)

    mapping: dict[str, str] = {}
    for label, provider in zip(LABELS, shuffled):
        raw_text = sources[provider].read_text(encoding="utf-8")
        clean_text = strip_yaml_frontmatter(raw_text)
        dest = eval_dir / f"{label}.md"
        dest.write_text(clean_text, encoding="utf-8", newline="\n")
        mapping[label] = provider

    mapping_path = eval_dir / ".mapping.json"
    mapping_path.write_text(
        json.dumps(mapping, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    print(f"Generados A.md, B.md, C.md y .mapping.json en {eval_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
