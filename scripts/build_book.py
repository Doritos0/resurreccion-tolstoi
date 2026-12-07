#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "typst>=0.15",
# ]
# ///
"""
Compilador incremental de «Resurrección» (Lev Tolstói) a PDF y EPUB de lectura real.
Lee todos los capítulos aprobados en `aprobadas/pXX-cYY.md` en orden secuencial,
incorpora páginas preliminares editoriales (portadilla, portada, hoja legal, índice,
portadas de parte y epígrafes originales de Tolstói) y genera:
  - output/resurreccion-tolstoi.pdf  (via Typst, con notas reales al pie de página)
  - output/resurreccion-tolstoi.epub (EPUB 3 válido con TOC y notas emergentes)
"""

import datetime
import html
import json
import re
import uuid
import zipfile
from pathlib import Path

try:
    import typst
except ImportError as exc:
    raise SystemExit(
        "Falta el paquete 'typst'. Ejecuta el compilador con: uv run scripts/build_book.py"
    ) from exc

ROOT = Path(__file__).resolve().parent.parent
APROBADAS_DIR = ROOT / "aprobadas"
OUTPUT_DIR = ROOT / "output"
PROGRESS_PATH = ROOT / "progress.json"
COVER_PATH = ROOT / "assets" / "cover.jpg"
FONTS_DIR = ROOT / "assets" / "fonts"
FONT_FILES = [
    ("font-ebg-regular", "EBGaramond-Regular.ttf", "normal", "400"),
    ("font-ebg-italic", "EBGaramond-Italic.ttf", "italic", "400"),
    ("font-ebg-bold", "EBGaramond-Bold.ttf", "normal", "700"),
    ("font-ebg-bolditalic", "EBGaramond-BoldItalic.ttf", "italic", "700"),
]

PART_TITLES = {
    1: ("PARTE PRIMERA", "ЧАСТЬ ПЕРВАЯ"),
    2: ("PARTE SEGUNDA", "ЧАСТЬ ВТОРАЯ"),
    3: ("PARTE TERCERA", "ЧАСТЬ ТРЕТЬЯ"),
}


def parse_chapter_md(path: Path):
    """Parse YAML frontmatter, optional epigraphs section, and chapter body."""
    raw = path.read_text(encoding="utf-8")
    meta = {}
    body = raw
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip().strip('"').strip("'")
        body = m.group(2).strip()

    epigraphs = []
    # Check if file includes "## Epígrafes de la Parte I" before "# Parte I — Capítulo I"
    epi_match = re.search(
        r"##\s+Epígrafes[^\n]*\n(.*?)(?=\n#\s+Parte|\Z)", body, re.S | re.I
    )
    if epi_match:
        epi_block = epi_match.group(1).strip()
        for line in epi_block.splitlines():
            cleaned = line.strip().lstrip(">").strip()
            if cleaned:
                epigraphs.append(cleaned)
        body = (body[: epi_match.start()] + body[epi_match.end() :]).strip()

    # Extract main heading and paragraphs
    lines = body.splitlines()
    heading = ""
    para_lines = []
    for line in lines:
        s = line.strip()
        if not heading and s.startswith("# "):
            heading = s[2:].strip()
        else:
            para_lines.append(line)

    # Split into paragraphs by blank lines
    raw_paras = re.split(r"\n\s*\n", "\n".join(para_lines).strip())
    paragraphs = [re.sub(r"\s+", " ", p).strip() for p in raw_paras if p.strip()]

    return {
        "file": path.name,
        "id": path.stem,
        "part": int(meta.get("part", 1)),
        "chapter": int(meta.get("chapter", 1)),
        "roman": meta.get("roman", "I"),
        "heading": heading or f"Capítulo {meta.get('roman', '')}",
        "epigraphs": epigraphs,
        "paragraphs": paragraphs,
        "meta": meta,
    }


NOTE_RE = re.compile(r"\s*\[N\. del T\.:\s*(.*?)\]")


def md_inline_to_html(text: str) -> str:
    """Convert minimal Markdown inline formatting (*italic*, **bold**) to HTML."""
    escaped = html.escape(text)
    # Bold first, then italic
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"\*(.+?)\*", r"<em>\1</em>", escaped)
    return escaped


def render_blocks_with_footnotes(blocks: list[str], scope: str):
    """Extract [N. del T.: ...] from blocks, replace with EPUB 3 noteref superscripts, and return (rendered_blocks, notes)."""
    notes = []
    rendered = []

    def _collect(match: re.Match) -> str:
        note_text = match.group(1).strip()
        if note_text and note_text[-1] not in ".!?…":
            note_text += "."
        notes.append(note_text)
        return f"@@FN_{len(notes)}@@"

    def _make_ref(n: int) -> str:
        return (
            f'<a id="fnref-{scope}-{n}" href="#fn-{scope}-{n}" '
            f'epub:type="noteref" role="doc-noteref" class="fn-ref"><sup>{n}</sup></a>'
        )

    for block in blocks:
        tokenized = NOTE_RE.sub(_collect, block)
        html_block = md_inline_to_html(tokenized)
        html_block = re.sub(
            r"@@FN_(\d+)@@",
            lambda m: _make_ref(int(m.group(1))),
            html_block,
        )
        rendered.append(html_block)

    rendered_notes = [md_inline_to_html(n) for n in notes]
    return rendered, rendered_notes


def build_notes_html(notes: list[str], scope: str, css_class: str) -> str:
    """Build EPUB 3 popup-compatible footnotes block using <aside epub:type='footnote'>."""
    if not notes:
        return ""
    items = []
    for idx, note_html in enumerate(notes, 1):
        items.append(
            f'<aside id="fn-{scope}-{idx}" epub:type="footnote" role="doc-footnote" class="footnote-item">'
            f'<p><a href="#fnref-{scope}-{idx}" class="fn-num" role="doc-backlink">{idx}.</a> '
            f'{note_html} '
            f'<a href="#fnref-{scope}-{idx}" class="fn-back" role="doc-backlink" aria-label="Volver al texto">↩</a></p>'
            f"</aside>"
        )
    return (
        f'<section class="{css_class}" epub:type="footnotes" role="doc-endnotes">'
        f'<h3 class="notes-title">Notas del traductor</h3>'
        f'{"".join(items)}'
        f"</section>"
    )


def load_approved_chapters():
    files = sorted(APROBADAS_DIR.glob("p*-c*.md"))
    chapters = [parse_chapter_md(f) for f in files]
    chapters.sort(key=lambda c: (c["part"], c["chapter"]))
    return chapters


def typst_str(text: str) -> str:
    """Return a Typst string literal expression safe from any markup interpretation."""
    escaped = text.replace("\\", "\\\\").replace('"', '\\"')
    return f'#"{escaped}"'


def md_inline_to_typst(text: str) -> str:
    """Convert minimal Markdown inline formatting (**bold**, *italic*) to Typst content."""
    if not text:
        return ""
    out = []
    pos = 0
    # Match **bold** first, then *italic*
    pattern = re.compile(r"\*\*(.+?)\*\*|\*(.+?)\*")
    for m in pattern.finditer(text):
        if m.start() > pos:
            out.append(typst_str(text[pos : m.start()]))
        if m.group(1) is not None:
            out.append(f"#strong[{md_inline_to_typst(m.group(1))}]")
        else:
            out.append(f"#emph[{md_inline_to_typst(m.group(2))}]")
        pos = m.end()
    if pos < len(text):
        out.append(typst_str(text[pos:]))
    return "".join(out)


def block_to_typst_with_footnotes(block: str) -> str:
    """Convert a Markdown paragraph/epigraph to Typst, turning [N. del T.: ...] into native #footnote[...] calls."""
    parts = []
    pos = 0
    for m in NOTE_RE.finditer(block):
        if m.start() > pos:
            parts.append(md_inline_to_typst(block[pos : m.start()]))
        note_text = m.group(1).strip()
        if note_text and note_text[-1] not in ".!?…":
            note_text += "."
        parts.append(f"#footnote[{md_inline_to_typst(note_text)}]")
        pos = m.end()
    if pos < len(block):
        parts.append(md_inline_to_typst(block[pos:]))
    return "".join(parts)


def build_pdf(chapters, total_chapters: int, compile_date: str):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    approved_count = len(chapters)
    pdf_path = OUTPUT_DIR / "resurreccion-tolstoi.pdf"

    # Build Typst body sections
    body_chunks = []
    current_part = None
    for ch in chapters:
        p = ch["part"]
        if p != current_part:
            current_part = p
            pt_es, pt_ru = PART_TITLES.get(p, (f"PARTE {p}", ""))
            epi_typst = ""
            if ch["epigraphs"]:
                epi_lines = "\n".join(
                    f"  #block(below: 3.5mm)[{block_to_typst_with_footnotes(e)}]"
                    for e in ch["epigraphs"]
                )
                epi_typst = f"""
  #v(14mm)
  #block(
    width: 100%,
    inset: (x: 6mm, y: 6mm),
    stroke: (top: 0.5pt + rgb("#BBBBBB"), bottom: 0.5pt + rgb("#BBBBBB")),
  )[
    #set text(size: 9pt, style: "italic", fill: rgb("#2C2C2C"))
    #set par(justify: false, leading: 0.58em, first-line-indent: 0pt)
{epi_lines}
  ]"""

            body_chunks.append(
                f"""
#page(header: none, footer: none)[
  #counter(footnote).update(0)
  #v(28mm)
  #align(center)[
    #heading(level: 1, outlined: true, numbering: none)[{typst_str(pt_es)}]
    #v(2mm)
    #text(size: 10pt, style: "italic", fill: rgb("#666666"))[{typst_str(pt_ru)}]
  ]{epi_typst}
]
"""
            )

        # Render chapter
        para_blocks = []
        for idx, raw_para in enumerate(ch["paragraphs"]):
            typst_para = block_to_typst_with_footnotes(raw_para)
            if idx == 0:
                para_blocks.append(f"#par(first-line-indent: 0pt)[{typst_para}]")
            else:
                para_blocks.append(typst_para)

        chapter_heading_label = f"Capítulo {ch['roman']}"
        body_chunks.append(
            f"""
#pagebreak(weak: true)
#counter(footnote).update(0)
#heading(level: 2, outlined: true, numbering: none)[{typst_str(chapter_heading_label)}] <{ch['id']}>

"""
            + "\n\n".join(para_blocks)
            + "\n"
        )

    cover_block = ""
    if COVER_PATH.exists():
        cover_rel = "/" + COVER_PATH.relative_to(ROOT).as_posix()
        cover_block = f"""
#page(margin: 0pt, fill: none, header: none, footer: none)[
  #image("{cover_rel}", width: 100%, height: 100%, fit: "cover")
]
"""

    typst_doc = f"""#set document(
  title: "Resurrección",
  author: "Lev Nikoláievich Tolstói",
)

#set page(
  width: 148mm,
  height: 210mm,
  margin: (top: 20mm, right: 18mm, bottom: 21mm, left: 20mm),
  fill: rgb("#F6F1E7"),
  header: align(center)[
    #text(size: 8pt, tracking: 1.4pt, fill: rgb("#6B6358"))[LEV TOLSTÓI — RESURRECCIÓN]
  ],
  header-ascent: 30%,
  footer: align(center)[
    #context text(size: 9.5pt, fill: rgb("#4A443C"))[#counter(page).display()]
  ],
  footer-descent: 35%,
)

#set text(
  font: "EB Garamond",
  size: 11pt,
  fill: rgb("#221F1B"),
  lang: "es",
  hyphenate: true,
)

#set par(
  justify: true,
  leading: 0.62em,
  spacing: 0.78em,
  first-line-indent: (amount: 6mm, all: true),
)

#set footnote.entry(
  separator: line(length: 34mm, stroke: 0.5pt + rgb("#B8B0A2")),
  gap: 1.8mm,
  clearance: 4.5mm,
  indent: 0.6em,
)
#show footnote.entry: set text(size: 8.5pt, fill: rgb("#3A352E"), lang: "es", hyphenate: true)
#show footnote.entry: set par(justify: true, leading: 0.48em, spacing: 0.45em, first-line-indent: 0pt)

#show heading.where(level: 1): it => {{
  text(size: 16pt, weight: "regular", tracking: 3pt, fill: rgb("#221F1B"))[#it.body]
}}

#show heading.where(level: 2): it => {{
  let roman = it.body.text.replace("Capítulo ", "") + "."
  block(above: 4mm, below: 7mm, sticky: true, width: 100%)[
    #align(center)[
      #text(size: 13pt, weight: "regular", tracking: 1.5pt, fill: rgb("#221F1B"))[#roman]
    ]
  ]
}}

#show outline.entry.where(level: 1): it => {{
  v(4mm, weak: true)
  link(it.element.location(), text(size: 9.5pt, weight: "bold", tracking: 1.2pt, fill: rgb("#1A1A1A"))[#it.body() #h(1fr) #it.page()])
  v(1.2mm, weak: true)
}}

#show outline.entry.where(level: 2): it => {{
  pad(left: 6mm, top: 0.8mm, bottom: 0.8mm)[
    #link(it.element.location(), text(size: 9.5pt, fill: rgb("#1A1A1A"))[#it.body() #box(width: 1fr, repeat(text(fill: rgb("#9E9589"))[ .])) #h(1.5mm) #it.page()])
  ]
}}
{cover_block}
#page(header: none, footer: none)[
  #v(58mm)
  #align(center)[
    #text(size: 20pt, weight: "regular", tracking: 4pt)[RESURRECCIÓN]
  ]
]

#page(header: none, footer: none)[
  #v(36mm)
  #align(center)[
    #text(size: 12pt, tracking: 2.5pt, fill: rgb("#333333"))[LEV NIKOLÁIEVICH TOLSTÓI]
    #v(10mm)
    #text(size: 26pt, weight: "regular", tracking: 4pt)[RESURRECCIÓN]
    #v(2mm)
    #text(size: 12pt, style: "italic", fill: rgb("#555555"))[Воскресение (1889–1890, 1895–1896, 1898–1899)]
    #v(8mm)
    #line(length: 32mm, stroke: 0.6pt + rgb("#888888"))
    #v(8mm)
    #box(width: 92mm)[
      #set par(justify: false, leading: 0.62em, first-line-indent: 0pt)
      #set text(size: 9.5pt, fill: rgb("#333333"))
      Traducción directa y literal del ruso al español sobre la edición crítica académica sin censura (#emph[Polnoie sobranie sochineni], Tomo 32), priorizando exactitud semántica y tiempos verbales por sobre la elegancia literaria.
    ]
    #v(34mm)
    #text(size: 8.5pt, tracking: 1.5pt, fill: rgb("#555555"))[EDICIÓN DE ESTUDIO Y COTEJO · {compile_date[:4]}]
  ]
]

#page(header: none, footer: none)[
  #set text(size: 8.3pt, fill: rgb("#333333"))
  #set par(justify: false, leading: 0.65em, spacing: 3.2mm, first-line-indent: 0pt)
  #v(24mm)
  #block(width: 100%, below: 5mm, inset: (bottom: 2mm), stroke: (bottom: 0.5pt + rgb("#CCCCCC")))[
    #text(size: 9.5pt, weight: "bold", tracking: 1pt)[NOTA EDITORIAL Y HOJA LEGAL]
  ]
  #strong[Título original:] #emph[Воскресение] (#emph[Voskresénie]), novela redactada entre 1889–1890, 1895–1896 y 1898–1899, publicada originalmente en 1899.

  #strong[Autor:] Lev Nikoláievich Tolstói (1828–1910). Obra en dominio público.

  #strong[Texto base crítico:] Л. Н. Толстой, #emph[Полное собрание сочинений в 90 томах] (Edición Académica Jubilar), Tomo 32: «Воскресение», bajo la redacción de N. K. Gudzi (Moscú: GIJL, 1933). Texto íntegro sin mutilaciones de la censura zarista, procedente del archivo académico digital oficial #emph[tolstoy.ru/online/90/32/].

  #strong[Criterio de traducción:] Traducción directa del ruso al español elaborada mediante cotejo multi-modelo (Anthropic, OpenAI y Google) y revisión editorial estricta contra el original ruso. Se priorizan el significado exacto, la distinción de tiempos y aspectos verbales (imperfectivo/perfectivo), las repeticiones intencionales de Tolstói y un glosario terminológico fijo.

  #strong[Nota sobre páginas preliminares:] Tolstói no incluyó prólogo ni dedicatoria en la edición definitiva de #emph[Resurrección]#";" la novela abre directamente la Parte Primera con cuatro epígrafes evangélicos (Mateo XVIII, 21–22; Mateo VII, 3; Juan VIII, 7; Lucas VI, 40), conservados íntegramente en esta edición.

  #strong[Estado de compilación:] Edición incremental en progreso — #strong[{approved_count} de {total_chapters} capítulos aprobados].

  #strong[Fecha de compilación:] {compile_date}
]

#page(header: none, footer: none)[
  #v(10mm)
  #align(center)[
    #text(size: 13pt, weight: "regular", tracking: 2.5pt)[ÍNDICE]
  ]
  #v(6mm)
  #outline(title: none, depth: 2)
]
{"".join(body_chunks)}
"""

    tmp_typ = OUTPUT_DIR / "_book_build_tmp.typ"
    tmp_typ.write_text(typst_doc, encoding="utf-8")
    try:
        typst.compile(
            str(tmp_typ),
            output=str(pdf_path),
            root=str(ROOT),
            font_paths=[str(FONTS_DIR)],
        )
    finally:
        try:
            tmp_typ.unlink()
        except OSError:
            pass
    return pdf_path


def xhtml_wrap(title: str, body_html: str) -> str:
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="es" lang="es">
<head>
  <meta charset="utf-8"/>
  <title>{html.escape(title)}</title>
  <link rel="stylesheet" type="text/css" href="styles.css"/>
</head>
<body>
{body_html}
</body>
</html>
"""


def build_epub(chapters, total_chapters: int, compile_date: str):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    epub_path = OUTPUT_DIR / "resurreccion-tolstoi.epub"
    book_uuid = f"urn:uuid:{uuid.uuid5(uuid.NAMESPACE_DNS, 'Doritos0/resurreccion-tolstoi')}"
    approved_count = len(chapters)
    modified_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    epub_font_faces = "\n".join(
        f"""@font-face {{
  font-family: "EB Garamond";
  src: url("fonts/{fn}") format("truetype");
  font-style: {style};
  font-weight: {weight};
}}"""
        for _, fn, style, weight in FONT_FILES
        if (FONTS_DIR / fn).exists()
    )

    css = epub_font_faces + """
html, body {
  background-color: #F6F1E7;
  color: #221F1B;
}
body {
  font-family: "EB Garamond", Georgia, "Palatino Linotype", serif;
  line-height: 1.55;
  margin: 1em 1.2em;
  text-align: justify;
}
.center { text-align: center; }
.half-title { margin-top: 35%; text-align: center; }
.half-title h1 { font-size: 1.8em; font-weight: normal; letter-spacing: 0.15em; text-transform: uppercase; }
.title-page { margin-top: 20%; text-align: center; }
.title-page .author { font-size: 1.1em; letter-spacing: 0.12em; text-transform: uppercase; margin-bottom: 1.5em; }
.title-page h1 { font-size: 2.2em; font-weight: normal; letter-spacing: 0.14em; text-transform: uppercase; margin: 0 0 0.3em 0; }
.title-page .orig { font-style: italic; color: #555; margin-bottom: 2em; }
.title-page .desc { font-size: 0.92em; margin: 1.5em auto 3em auto; max-width: 28em; }
.title-page .imprint { font-size: 0.85em; letter-spacing: 0.1em; text-transform: uppercase; color: #555; }
.legal { font-size: 0.88em; text-align: left; }
.legal h2 { font-size: 1em; text-transform: uppercase; letter-spacing: 0.08em; border-bottom: 1px solid #ccc; padding-bottom: 0.3em; }
.legal p { text-indent: 0; margin: 0 0 0.7em 0; }
.part-opener { margin-top: 18%; text-align: center; }
.part-opener h1 { font-size: 1.5em; font-weight: normal; letter-spacing: 0.14em; margin-bottom: 0.2em; }
.part-opener .ru { font-style: italic; color: #666; margin-bottom: 2em; }
.epigraphs { border-top: 1px solid #bbb; border-bottom: 1px solid #bbb; padding: 1em 0.5em; text-align: left; }
.epigraph { font-style: italic; font-size: 0.92em; text-indent: 0; margin: 0 0 0.8em 0; }
h2.chapter-num { text-align: center; font-size: 1.3em; font-weight: normal; letter-spacing: 0.1em; margin: 1.2em 0 1.4em 0; }
p { text-indent: 1.4em; margin: 0 0 0.4em 0; }
p.first-para { text-indent: 0; }
a.fn-ref {
  text-decoration: none;
  color: #5C5347;
}
a.fn-ref sup {
  font-size: 0.72em;
  line-height: 0;
  vertical-align: super;
  padding-left: 0.08em;
}
.chapter-notes, .epigraph-notes {
  margin-top: 1.8em;
  padding-top: 0.8em;
  border-top: 1px solid #bbb;
  font-size: 0.88em;
  line-height: 1.45;
  color: #3A352E;
  text-align: left;
}
.notes-title {
  font-size: 0.85em;
  font-weight: normal;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #6B6358;
  margin: 0 0 0.6em 0;
  text-indent: 0;
}
aside.footnote-item {
  margin: 0 0 0.55em 0;
}
aside.footnote-item p {
  text-indent: 0;
  margin: 0;
  text-align: justify;
}
a.fn-num {
  text-decoration: none;
  color: #5C5347;
  font-weight: bold;
  margin-right: 0.2em;
}
a.fn-back {
  text-decoration: none;
  color: #6B6358;
  font-size: 0.85em;
  margin-left: 0.25em;
}
"""

    files = {}
    spine = []
    manifest_items = []
    nav_links = []

    def add_doc(item_id: str, filename: str, title: str, body_html: str, in_nav=True):
        files[f"OEBPS/{filename}"] = xhtml_wrap(title, body_html)
        manifest_items.append(
            f'<item id="{item_id}" href="{filename}" media-type="application/xhtml+xml"/>'
        )
        spine.append(f'<itemref idref="{item_id}"/>')
        if in_nav:
            nav_links.append((filename, title))

    # Frontmatter docs
    available_fonts = [
        (fid, fn) for fid, fn, _, _ in FONT_FILES if (FONTS_DIR / fn).exists()
    ]
    for fid, fn in available_fonts:
        manifest_items.append(
            f'<item id="{fid}" href="fonts/{fn}" media-type="font/ttf"/>'
        )

    has_cover = COVER_PATH.exists()
    if has_cover:
        manifest_items.append(
            '<item id="cover-image" href="cover.jpg" media-type="image/jpeg" properties="cover-image"/>'
        )
        add_doc(
            "cover",
            "00-cover.xhtml",
            "Portada",
            '<div style="text-align:center;margin:0;padding:0;"><img src="cover.jpg" alt="Resurrección — Lev N. Tolstói" style="max-width:100%;max-height:100vh;height:auto;"/></div>',
            in_nav=False,
        )

    add_doc(
        "halftitle",
        "00-portadilla.xhtml",
        "Portadilla",
        '<div class="half-title"><h1>Resurrección</h1></div>',
        in_nav=False,
    )
    add_doc(
        "titlepage",
        "01-portada.xhtml",
        "Portada",
        f"""<div class="title-page">
  <div class="author">Lev Nikoláievich Tolstói</div>
  <h1>Resurrección</h1>
  <div class="orig">Воскресение (1889–1890, 1895–1896, 1898–1899)</div>
  <div class="desc">Traducción directa y literal del ruso al español sobre la edición crítica académica sin censura (<em>Polnoie sobranie sochineni</em>, Tomo 32), priorizando exactitud semántica y tiempos verbales por sobre la elegancia literaria.</div>
  <div class="imprint">Edición de estudio y cotejo · {compile_date[:4]}</div>
</div>""",
    )
    add_doc(
        "legal",
        "02-hoja-legal.xhtml",
        "Nota editorial y hoja legal",
        f"""<div class="legal">
  <h2>Nota editorial y hoja legal</h2>
  <p><strong>Título original:</strong> <em>Воскресение</em> (<em>Voskresénie</em>), novela redactada entre 1889–1890, 1895–1896 y 1898–1899, publicada originalmente en 1899.</p>
  <p><strong>Autor:</strong> Lev Nikoláievich Tolstói (1828–1910). Obra en dominio público.</p>
  <p><strong>Texto base crítico:</strong> Л. Н. Толстой, <em>Полное собрание сочинений в 90 томах</em> (Edición Académica Jubilar), Tomo 32: «Воскресение», bajo la redacción de N. K. Gudzi (Moscú: GIJL, 1933). Texto íntegro sin mutilaciones de la censura zarista (<em>tolstoy.ru/online/90/32/</em>).</p>
  <p><strong>Criterio de traducción:</strong> Traducción directa del ruso al español elaborada mediante cotejo multi-modelo (Anthropic, OpenAI y Google) y revisión editorial estricta contra el original ruso.</p>
  <p><strong>Nota sobre páginas preliminares:</strong> Tolstói no incluyó prólogo ni dedicatoria en la edición definitiva de <em>Resurrección</em>; la Parte Primera abre directamente con cuatro epígrafes evangélicos (Mateo XVIII, 21–22; Mateo VII, 3; Juan VIII, 7; Lucas VI, 40), conservados íntegramente.</p>
  <p><strong>Estado de compilación:</strong> Edición incremental en progreso — <strong>{approved_count} de {total_chapters} capítulos aprobados</strong>.</p>
  <p><strong>Fecha de compilación:</strong> {compile_date}</p>
</div>""",
    )

    # Parts and chapters
    current_part = None
    for ch in chapters:
        p = ch["part"]
        if p != current_part:
            current_part = p
            pt_es, pt_ru = PART_TITLES.get(p, (f"PARTE {p}", ""))
            epi_html = ""
            epi_notes_html = ""
            if ch["epigraphs"]:
                epi_rendered, epi_notes = render_blocks_with_footnotes(
                    ch["epigraphs"], f"part-{p}"
                )
                epi_ps = "\n".join(
                    f'<p class="epigraph">{e}</p>' for e in epi_rendered
                )
                epi_html = f'<div class="epigraphs">{epi_ps}</div>'
                epi_notes_html = build_notes_html(
                    epi_notes, f"part-{p}", "epigraph-notes"
                )
            add_doc(
                f"part-{p}",
                f"part-{p:02d}.xhtml",
                pt_es.title(),
                f'<div class="part-opener"><h1>{pt_es}</h1><div class="ru">{pt_ru}</div>{epi_html}{epi_notes_html}</div>',
            )

        rendered_paras, ch_notes = render_blocks_with_footnotes(
            ch["paragraphs"], ch["id"]
        )
        paras_html = []
        for idx, para_html in enumerate(rendered_paras):
            cls = ' class="first-para"' if idx == 0 else ""
            paras_html.append(f"<p{cls}>{para_html}</p>")
        notes_html = build_notes_html(
            ch_notes, ch["id"], "chapter-notes"
        )

        add_doc(
            ch["id"],
            f"{ch['id']}.xhtml",
            f"Parte {p} — Capítulo {ch['roman']}",
            f'<h2 class="chapter-num">{html.escape(ch["roman"])}.</h2>\n'
            + "\n".join(paras_html)
            + ("\n" + notes_html if notes_html else ""),
        )

    # EPUB 3 Navigation document
    nav_lis = "\n".join(
        f'      <li><a href="{fn}">{html.escape(t)}</a></li>' for fn, t in nav_links
    )
    nav_xhtml = f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="es" lang="es">
<head>
  <meta charset="utf-8"/>
  <title>Índice</title>
  <link rel="stylesheet" type="text/css" href="styles.css"/>
</head>
<body>
  <nav epub:type="toc" id="toc">
    <h1>Índice</h1>
    <ol>
{nav_lis}
    </ol>
  </nav>
</body>
</html>
"""

    # NCX for legacy EPUB 2 readers
    ncx_points = []
    for idx, (fn, t) in enumerate(nav_links, 1):
        ncx_points.append(
            f'    <navPoint id="navPoint-{idx}" playOrder="{idx}"><navLabel><text>{html.escape(t)}</text></navLabel><content src="{fn}"/></navPoint>'
        )
    toc_ncx = f"""<?xml version="1.0" encoding="UTF-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
  <head>
    <meta name="dtb:uid" content="{book_uuid}"/>
    <meta name="dtb:depth" content="1"/>
    <meta name="dtb:totalPageCount" content="0"/>
    <meta name="dtb:maxPageNumber" content="0"/>
  </head>
  <docTitle><text>Resurrección</text></docTitle>
  <navMap>
{chr(10).join(ncx_points)}
  </navMap>
</ncx>
"""

    content_opf = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="pub-id" xml:lang="es">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="pub-id">{book_uuid}</dc:identifier>
    <dc:title>Resurrección</dc:title>
    <dc:creator>Lev Nikoláievich Tolstói</dc:creator>
    <dc:language>es</dc:language>
    <dc:description>Traducción directa y literal del ruso al español sobre la edición crítica académica (PSS, Tomo 32).</dc:description>
    <dc:date>{compile_date}</dc:date>
    <meta property="dcterms:modified">{modified_iso}</meta>
    {'<meta name="cover" content="cover-image"/>' if has_cover else ''}
  </metadata>
  <manifest>
    <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
    <item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>
    <item id="css" href="styles.css" media-type="text/css"/>
    {chr(10).join("    " + m for m in manifest_items)}
  </manifest>
  <spine toc="ncx">
    {chr(10).join("    " + s for s in spine)}
  </spine>
</package>
"""

    container_xml = """<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>
  </rootfiles>
</container>
"""

    with zipfile.ZipFile(epub_path, "w") as zf:
        zf.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        zf.writestr("META-INF/container.xml", container_xml, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/content.opf", content_opf, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/nav.xhtml", nav_xhtml, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/toc.ncx", toc_ncx, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/styles.css", css, compress_type=zipfile.ZIP_DEFLATED)
        for _, fn in available_fonts:
            zf.writestr(
                f"OEBPS/fonts/{fn}",
                (FONTS_DIR / fn).read_bytes(),
                compress_type=zipfile.ZIP_DEFLATED,
            )
        if has_cover:
            zf.writestr("OEBPS/cover.jpg", COVER_PATH.read_bytes(), compress_type=zipfile.ZIP_STORED)
        for path_in_zip, content in files.items():
            zf.writestr(path_in_zip, content, compress_type=zipfile.ZIP_DEFLATED)

    return epub_path


def main():
    chapters = load_approved_chapters()
    if not chapters:
        print("No hay capítulos aprobados en aprobadas/ todavía.")
        return

    total_chapters = 129
    if PROGRESS_PATH.exists():
        prog = json.loads(PROGRESS_PATH.read_text(encoding="utf-8"))
        total_chapters = prog.get("summary", {}).get("total_chapters", 129)

    compile_date = datetime.date.today().isoformat()
    pdf_path = build_pdf(chapters, total_chapters, compile_date)
    epub_path = build_epub(chapters, total_chapters, compile_date)
    print(f"Compilados {len(chapters)}/{total_chapters} capítulos:")
    print(f"  PDF:  {pdf_path} ({pdf_path.stat().st_size} bytes)")
    print(f"  EPUB: {epub_path} ({epub_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
