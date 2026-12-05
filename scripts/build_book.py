#!/usr/bin/env python3
"""
Compilador incremental de «Resurrección» (Lev Tolstói) a PDF y EPUB de lectura real.
Lee todos los capítulos aprobados en `aprobadas/pXX-cYY.md` en orden secuencial,
incorpora páginas preliminares editoriales (portadilla, portada, hoja legal, índice,
portadas de parte y epígrafes originales de Tolstói) y genera:
  - output/resurreccion-tolstoi.pdf  (via Chrome/Edge headless)
  - output/resurreccion-tolstoi.epub (EPUB 3 válido con TOC y estilos de lectura)
"""

import datetime
import html
import json
import os
import re
import subprocess
import uuid
import zipfile
from pathlib import Path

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


def md_inline_to_html(text: str) -> str:
    """Convert minimal Markdown inline formatting (*italic*, **bold**, [N. del T.: ...]) to HTML."""
    escaped = html.escape(text)
    # Bold first, then italic
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"\*(.+?)\*", r"<em>\1</em>", escaped)
    # Subtle styling for translator notes [N. del T.: ...]
    escaped = re.sub(
        r"(\[N\. del T\.:.*?\])", r'<span class="nt">\1</span>', escaped
    )
    return escaped


def load_approved_chapters():
    files = sorted(APROBADAS_DIR.glob("p*-c*.md"))
    chapters = [parse_chapter_md(f) for f in files]
    chapters.sort(key=lambda c: (c["part"], c["chapter"]))
    return chapters


def build_pdf(chapters, total_chapters: int, compile_date: str):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    approved_count = len(chapters)

    # Build TOC items
    toc_items = []
    seen_parts = set()
    for ch in chapters:
        p = ch["part"]
        if p not in seen_parts:
            seen_parts.add(p)
            toc_items.append(
                f'<li class="toc-part"><a href="#part-{p}">{PART_TITLES[p][0]}</a></li>'
            )
        toc_items.append(
            f'<li class="toc-ch"><a href="#{ch["id"]}">Capítulo {ch["roman"]}</a></li>'
        )

    # Build body sections
    body_chunks = []
    current_part = None
    for ch in chapters:
        p = ch["part"]
        if p != current_part:
            current_part = p
            pt_es, pt_ru = PART_TITLES.get(p, (f"PARTE {p}", ""))
            epi_html = ""
            if ch["epigraphs"]:
                epi_ps = "\n".join(
                    f'<p class="epigraph">{md_inline_to_html(e)}</p>'
                    for e in ch["epigraphs"]
                )
                epi_html = f'<div class="epigraphs">{epi_ps}</div>'
            body_chunks.append(
                f"""
<section class="part-opener" id="part-{p}">
  <div class="part-number">{pt_es}</div>
  <div class="part-ru">{pt_ru}</div>
  {epi_html}
</section>
"""
            )

        # Render chapter
        para_html_list = []
        for idx, para in enumerate(ch["paragraphs"]):
            cls = "first-para" if idx == 0 else ""
            if para.startswith("—"):
                cls = (cls + " dialog").strip()
            cls_attr = f' class="{cls}"' if cls else ""
            para_html_list.append(f"<p{cls_attr}>{md_inline_to_html(para)}</p>")

        body_chunks.append(
            f"""
<section class="chapter" id="{ch['id']}">
  <h2 class="chapter-num">{html.escape(ch['roman'])}.</h2>
  {"".join(para_html_list)}
</section>
"""
        )

    pdf_font_faces = "\n".join(
        f"""  @font-face {{
    font-family: "EB Garamond";
    src: url("file:///{str(FONTS_DIR / fn).replace(chr(92), "/")}") format("truetype");
    font-style: {style};
    font-weight: {weight};
  }}"""
        for _, fn, style, weight in FONT_FILES
        if (FONTS_DIR / fn).exists()
    )

    html_doc = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Resurrección — Lev Nikoláievich Tolstói</title>
<style>
{pdf_font_faces}
  @page {{
    size: 148mm 210mm; /* Formato libro A5 clásico */
    margin: 20mm 18mm 21mm 20mm;
    background-color: #F6F1E7; /* Papel blanco ahuesado */
    @top-center {{
      content: "LEV TOLSTÓI — RESURRECCIÓN";
      font-family: "EB Garamond", "Georgia", serif;
      font-size: 8pt;
      letter-spacing: 1.4px;
      color: #6B6358;
    }}
    @bottom-center {{
      content: counter(page);
      font-family: "EB Garamond", "Georgia", serif;
      font-size: 9.5pt;
      color: #4A443C;
    }}
  }}
  @page coverpage {{
    margin: 0;
    background-color: transparent;
    @top-center {{ content: none; }}
    @bottom-center {{ content: none; }}
  }}
  @page frontmatter {{
    @top-center {{ content: none; }}
    @bottom-center {{ content: none; }}
  }}
  @page partpage {{
    @top-center {{ content: none; }}
    @bottom-center {{ content: none; }}
  }}
  .cover-page {{
    page: coverpage;
    page-break-after: always;
    width: 148mm;
    height: 210mm;
    margin: 0;
    padding: 0;
    overflow: hidden;
  }}
  .cover-page img {{
    width: 148mm;
    height: 210mm;
    object-fit: cover;
    display: block;
  }}
  html, body {{
    background-color: #F6F1E7;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}
  body {{
    font-family: "EB Garamond", "Georgia", "Palatino Linotype", serif;
    font-size: 11pt;
    line-height: 1.5;
    color: #221F1B;
    text-align: justify;
    hyphens: auto;
    margin: 0;
  }}
  .front-page {{
    page: frontmatter;
    page-break-after: always;
  }}
  .half-title {{
    text-align: center;
    padding-top: 58mm;
  }}
  .half-title h1 {{
    font-size: 20pt;
    font-weight: normal;
    letter-spacing: 4px;
    text-transform: uppercase;
    margin: 0;
  }}
  .title-page {{
    text-align: center;
    padding-top: 38mm;
  }}
  .title-page .author {{
    font-size: 12pt;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: #333;
    margin-bottom: 12mm;
  }}
  .title-page h1 {{
    font-size: 26pt;
    font-weight: normal;
    letter-spacing: 4px;
    text-transform: uppercase;
    margin: 0 0 3mm 0;
  }}
  .title-page .orig-title {{
    font-size: 12pt;
    font-style: italic;
    color: #555;
    margin-bottom: 10mm;
  }}
  .title-page .rule {{
    width: 32mm;
    height: 0.6pt;
    background: #888;
    margin: 0 auto 10mm auto;
  }}
  .title-page .edition-desc {{
    font-size: 9.5pt;
    line-height: 1.5;
    color: #333;
    max-width: 92mm;
    margin: 0 auto 38mm auto;
  }}
  .title-page .imprint {{
    font-size: 8.5pt;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: #555;
  }}
  .legal-page {{
    padding-top: 26mm;
    font-size: 8.3pt;
    line-height: 1.55;
    color: #333;
    text-align: left;
  }}
  .legal-page h2 {{
    font-size: 9.5pt;
    font-weight: bold;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin: 0 0 5mm 0;
    border-bottom: 0.5pt solid #ccc;
    padding-bottom: 2mm;
  }}
  .legal-page p {{
    text-indent: 0;
    margin: 0 0 3.2mm 0;
  }}
  .toc-page {{
    padding-top: 12mm;
  }}
  .toc-page h2 {{
    text-align: center;
    font-size: 13pt;
    font-weight: normal;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    margin: 0 0 8mm 0;
  }}
  .toc-list {{
    list-style: none;
    padding: 0;
    margin: 0;
  }}
  .toc-part {{
    font-size: 9.5pt;
    font-weight: bold;
    letter-spacing: 1.2px;
    margin: 5mm 0 2mm 0;
  }}
  .toc-ch {{
    font-size: 9.5pt;
    margin: 1.5mm 0 1.5mm 6mm;
  }}
  .toc-list a {{
    color: #1a1a1a;
    text-decoration: none;
  }}
  .part-opener {{
    page: partpage;
    page-break-before: always;
    page-break-after: always;
    padding-top: 32mm;
  }}
  .part-number {{
    text-align: center;
    font-size: 16pt;
    letter-spacing: 3px;
    margin-bottom: 2mm;
  }}
  .part-ru {{
    text-align: center;
    font-size: 10pt;
    font-style: italic;
    color: #666;
    margin-bottom: 16mm;
  }}
  .epigraphs {{
    border-top: 0.5pt solid #bbb;
    border-bottom: 0.5pt solid #bbb;
    padding: 6mm 4mm;
    margin: 0 6mm;
  }}
  .epigraph {{
    text-indent: 0;
    font-style: italic;
    font-size: 9pt;
    line-height: 1.48;
    margin: 0 0 3.5mm 0;
    text-align: left;
    color: #2c2c2c;
  }}
  .epigraph:last-child {{
    margin-bottom: 0;
  }}
  .chapter {{
    page-break-before: always;
  }}
  h2.chapter-num {{
    text-align: center;
    font-size: 13pt;
    font-weight: normal;
    letter-spacing: 1.5px;
    margin: 4mm 0 7mm 0;
    page-break-after: avoid;
  }}
  p {{
    margin: 0 0 1.4mm 0;
    text-indent: 6mm;
    orphans: 2;
    widows: 2;
  }}
  p.first-para {{
    text-indent: 0;
  }}
  span.nt {{
    font-size: 8.5pt;
    color: #444;
    font-style: italic;
  }}
</style>
</head>
<body>
{f'<section class="cover-page"><img src="file:///{str(COVER_PATH).replace(chr(92), "/")}" alt="Portada — Resurrección"/></section>' if COVER_PATH.exists() else ''}

<section class="front-page half-title">
  <h1>Resurrección</h1>
</section>

<section class="front-page title-page">
  <div class="author">Lev Nikoláievich Tolstói</div>
  <h1>Resurrección</h1>
  <div class="orig-title">Воскресение (1889–1890, 1895–1896, 1898–1899)</div>
  <div class="rule"></div>
  <div class="edition-desc">
    Traducción directa y literal del ruso al español sobre la edición crítica académica sin censura (<em>Polnoie sobranie sochineni</em>, Tomo 32), priorizando exactitud semántica y tiempos verbales por sobre la elegancia literaria.
  </div>
  <div class="imprint">Edición de estudio y cotejo · {compile_date[:4]}</div>
</section>

<section class="front-page legal-page">
  <h2>Nota editorial y hoja legal</h2>
  <p><strong>Título original:</strong> <em>Воскресение</em> (<em>Voskresénie</em>), novela redactada entre 1889–1890, 1895–1896 y 1898–1899, publicada originalmente en 1899.</p>
  <p><strong>Autor:</strong> Lev Nikoláievich Tolstói (1828–1910). Obra en dominio público.</p>
  <p><strong>Texto base crítico:</strong> Л. Н. Толстой, <em>Полное собрание сочинений в 90 томах</em> (Edición Académica Jubilar), Tomo 32: «Воскресение», bajo la redacción de N. K. Gudzi (Moscú: GIJL, 1933). Texto íntegro sin mutilaciones de la censura zarista, procedente del archivo académico digital oficial <em>tolstoy.ru/online/90/32/</em>.</p>
  <p><strong>Criterio de traducción:</strong> Traducción directa del ruso al español elaborada mediante cotejo multi-modelo (Anthropic, OpenAI y Google) y revisión editorial estricta contra el original ruso. Se priorizan el significado exacto, la distinción de tiempos y aspectos verbales (imperfectivo/perfectivo), las repeticiones intencionales de Tolstói y un glosario terminológico fijo.</p>
  <p><strong>Nota sobre páginas preliminares:</strong> Tolstói no incluyó prólogo ni dedicatoria en la edición definitiva de <em>Resurrección</em>; la novela abre directamente la Parte Primera con cuatro epígrafes evangélicos (Mateo XVIII, 21–22; Mateo VII, 3; Juan VIII, 7; Lucas VI, 40), conservados íntegramente en esta edición.</p>
  <p><strong>Estado de compilación:</strong> Edición incremental en progreso — <strong>{approved_count} de {total_chapters} capítulos aprobados</strong>.</p>
  <p><strong>Fecha de compilación:</strong> {compile_date}</p>
</section>

<section class="front-page toc-page">
  <h2>Índice</h2>
  <ul class="toc-list">
    {"".join(toc_items)}
  </ul>
</section>

{"".join(body_chunks)}

</body>
</html>
"""

    tmp_html = OUTPUT_DIR / "_book_build_tmp.html"
    pdf_path = OUTPUT_DIR / "resurreccion-tolstoi.pdf"
    tmp_html.write_text(html_doc, encoding="utf-8")

    chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(chrome):
        chrome = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

    cmd = [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--print-to-pdf={pdf_path}",
        "--no-pdf-header-footer",
        "file:///" + str(tmp_html).replace("\\", "/"),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    try:
        tmp_html.unlink()
    except OSError:
        pass
    if res.returncode != 0:
        raise RuntimeError(f"PDF build failed: {res.stderr}")
    return pdf_path


def xhtml_wrap(title: str, body_html: str) -> str:
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="es" lang="es">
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
span.nt { font-size: 0.88em; font-style: italic; color: #444; }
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
            if ch["epigraphs"]:
                epi_ps = "\n".join(
                    f'<p class="epigraph">{md_inline_to_html(e)}</p>'
                    for e in ch["epigraphs"]
                )
                epi_html = f'<div class="epigraphs">{epi_ps}</div>'
            add_doc(
                f"part-{p}",
                f"part-{p:02d}.xhtml",
                pt_es.title(),
                f'<div class="part-opener"><h1>{pt_es}</h1><div class="ru">{pt_ru}</div>{epi_html}</div>',
            )

        paras_html = []
        for idx, para in enumerate(ch["paragraphs"]):
            cls = ' class="first-para"' if idx == 0 else ""
            paras_html.append(f"<p{cls}>{md_inline_to_html(para)}</p>")

        add_doc(
            ch["id"],
            f"{ch['id']}.xhtml",
            f"Parte {p} — Capítulo {ch['roman']}",
            f'<h2 class="chapter-num">{html.escape(ch["roman"])}.</h2>\n' + "\n".join(paras_html),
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
