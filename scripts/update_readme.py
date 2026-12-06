#!/usr/bin/env python3
"""Regenera la sección «Avance» de README.md y sus SVG a partir de progress.json.

Uso: python scripts/update_readme.py

Estado de cada capítulo: aprobado (approved), traducido sin aprobar (alguna
traducción y no aprobado) o pendiente. Solo biblioteca estándar.
"""
import html
import json
import math
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIR_SVG = "assets/avance"
INICIO, FIN = "<!-- avance:inicio -->", "<!-- avance:fin -->"

# Tinta (aprobado), ocre (traducido sin aprobar) y gris tenue (pendiente).
CLARO = dict(ap="#1f2328", tr="#9a6700", pe="#b6bec7", fg="#1f2328", mu="#59636e", rule="#d1d9e0")
OSCURO = dict(ap="#f0f6fc", tr="#d29922", pe="#4d5560", fg="#f0f6fc", mu="#9198a1", rule="#3d444d")
SERIF = "Georgia, 'Times New Roman', Times, serif"
ORDINAL = {1: "Parte primera", 2: "Parte segunda", 3: "Parte tercera"}


def contar(caps, total):
    ap = sum(c["estado"] == "ap" for c in caps)
    tr = sum(c["estado"] == "tr" for c in caps)
    return dict(total=total, ap=ap, tr=tr, pe=total - ap - tr)


def cargar():
    d = json.loads((RAIZ / "progress.json").read_text(encoding="utf-8"))
    caps = []
    for c in sorted(d["chapters"], key=lambda c: (c["part"], c["chapter"])):
        if c.get("approved"):
            e = "ap"
        elif any(c.get("translations", {}).values()):
            e = "tr"
        else:
            e = "pe"
        caps.append(dict(part=c["part"], roman=c["roman"], estado=e))
    partes = []
    for p in d["parts"]:
        cs = [c for c in caps if c["part"] == p["part"]]
        partes.append(dict(n=p["part"], titulo=p["title_es"], caps=cs, **contar(cs, p["chapters_count"])))
    return contar(caps, d["summary"]["total_chapters"]), partes


def pct(n, t):
    return f"{100 * n / t:.1f}".replace(".", ",") + " %"


def texto_alt(tot, partes):
    s = "" if tot["tr"] == 1 else "s"
    pp = "; ".join(f"{p['titulo']}: {p['ap']} de {p['total']} aprobados" for p in partes)
    return (f"Avance: {tot['ap']} de {tot['total']} capítulos aprobados ({pct(tot['ap'], tot['total'])}), "
            f"{tot['tr']} traducido{s} pendiente{s} de aprobación, {tot['pe']} pendiente{'' if tot['pe'] == 1 else 's'}. {pp}.")


def svg_indice(tot, partes, pal, alt):
    W, COLS, FH = 830, 12, 26
    CW = W / COLS
    f = lambda rol: f'fill="{pal[rol]}"'
    o = [f'<text x="{W / 2}" y="28" font-size="22" text-anchor="middle" letter-spacing="1" {f("fg")}>Resurrección</text>',
         f'<text x="{W / 2}" y="52" font-size="14" font-style="italic" text-anchor="middle" {f("mu")}>'
         f'{tot["ap"]} de {tot["total"]} capítulos aprobados · {pct(tot["ap"], tot["total"])}</text>',
         f'<rect x="{W / 2 - 40}" y="66" width="80" height="1" {f("rule")}/>']
    y = 100
    for p in partes:
        o.append(f'<text x="0" y="{y}" font-size="16" font-style="italic" {f("fg")}>{ORDINAL.get(p["n"], p["titulo"])}</text>')
        extra = f' · {p["tr"]} sin aprobar' if p["tr"] else ""
        o.append(f'<text x="{W}" y="{y}" font-size="13" text-anchor="end" {f("mu")}>{p["ap"]} de {p["total"]}{extra}</text>')
        o.append(f'<rect x="0" y="{y + 8}" width="{W}" height="1" {f("rule")}/>')
        for i, c in enumerate(p["caps"]):
            fila, col = divmod(i, COLS)
            cursiva = ' font-style="italic"' if c["estado"] == "tr" else ""
            o.append(f'<text x="{CW * col + CW / 2:.1f}" y="{y + 32 + fila * FH}" font-size="15" text-anchor="middle" '
                     f'{f(c["estado"])}{cursiva}>{c["roman"]}</text>')
        y += 32 + math.ceil(p["total"] / COLS) * FH + 22
    x = W / 2 - 230
    for rol, txt in [("ap", "aprobado"), ("tr", "traducido, sin aprobar"), ("pe", "pendiente")]:
        cursiva = ' font-style="italic"' if rol == "tr" else ""
        o.append(f'<text x="{x}" y="{y}" font-size="14" {f(rol)}{cursiva}>XII</text>')
        o.append(f'<text x="{x + 34}" y="{y}" font-size="12" {f("mu")}>{txt}</text>')
        x += 34 + len(txt) * 6.6 + 22
    h = y + 12
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" '
            f'role="img" aria-label="{html.escape(alt)}" font-family="{html.escape(SERIF)}">'
            f"<title>{html.escape(alt)}</title>{''.join(o)}</svg>\n")


def main():
    tot, partes = cargar()
    alt = texto_alt(tot, partes)
    destino = RAIZ / DIR_SVG
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "indice-claro.svg").write_text(svg_indice(tot, partes, CLARO, alt), encoding="utf-8")
    (destino / "indice-oscuro.svg").write_text(svg_indice(tot, partes, OSCURO, alt), encoding="utf-8")

    seccion = (f"{INICIO}\n<picture>\n"
               f'  <source media="(prefers-color-scheme: dark)" srcset="{DIR_SVG}/indice-oscuro.svg">\n'
               f'  <img alt="{html.escape(alt)}" src="{DIR_SVG}/indice-claro.svg">\n'
               f"</picture>\n{FIN}")
    readme = RAIZ / "README.md"
    texto = readme.read_text(encoding="utf-8")
    patron = re.compile(re.escape(INICIO) + ".*?" + re.escape(FIN), re.S)
    if not patron.search(texto):
        raise SystemExit(f"README.md no contiene los marcadores {INICIO} … {FIN}")
    readme.write_text(patron.sub(lambda _: seccion, texto), encoding="utf-8", newline="\n")
    print(f"README actualizado: {tot['ap']} aprobados, {tot['tr']} sin aprobar, {tot['pe']} pendientes de {tot['total']}")


if __name__ == "__main__":
    main()
