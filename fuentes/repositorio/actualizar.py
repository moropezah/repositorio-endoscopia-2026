#!/usr/bin/env python3
"""Inserta en index.html la Consulta rápida (Módulo 02), los datos del Atlas (Módulo 03)
y recalcula las cifras de la portada.

Fuentes:
  fuentes/rapida/rapida.html          -> entre <!-- RAPIDA:INICIO --> y <!-- RAPIDA:FIN -->
  fuentes/atlas/clasificaciones.json  -> entre <!-- ATLAS:DATOS:INICIO --> y <!-- ATLAS:DATOS:FIN -->
  cifras (bloques, perlas, flashcards, preguntas, tarjetas, clasificaciones,
  calculadoras, casos del quiz)       -> entre <!-- CIFRAS:INICIO --> y <!-- CIFRAS:FIN -->

Uso: python3 fuentes/repositorio/actualizar.py
"""
import json, pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parents[2]
INDEX = RAIZ / "index.html"


def reemplazar(texto, marca, contenido):
    ini, fin = f"<!-- {marca}:INICIO -->", f"<!-- {marca}:FIN -->"
    patron = re.compile(re.escape(ini) + r".*?" + re.escape(fin), re.S)
    if not patron.search(texto):
        sys.exit(f"No encuentro las marcas {marca} en index.html")
    return patron.sub(lambda _: f"{ini}\n{contenido}\n{fin}", texto, count=1)


def cifras(n_rapida, n_atlas):
    g = RAIZ / "fuentes/guia"
    bloques = json.loads((g / "bloques.json").read_text(encoding="utf-8"))
    archivos = [b["archivo"] for gr in bloques["grupos"] for b in gr["bloques"]]
    html = "".join((g / "bloques" / a).read_text(encoding="utf-8") for a in archivos)
    fc = html.count('class="fc"')
    qz = 0
    for m in re.finditer(r'<script type="application/json" class="qz-data"[^>]*>(.*?)</script>', html, re.S):
        qz += len(json.loads(m.group(1)))
    casos = html.count('class="caso"')
    perlas = sum(1 for l in (g / "perlas.txt").read_text(encoding="utf-8").splitlines() if l.startswith("@"))
    calc = len(re.findall(r"^\{id:'", (RAIZ / "calc/index.html").read_text(encoding="utf-8"), re.M))
    quiz = 0
    for f in sorted((RAIZ / "fuentes/quiz/banco").glob("*.js")):
        quiz += len(re.findall(r"\bid\s*:\s*['\"]", f.read_text(encoding="utf-8")))
    d = dict(bloques=len(archivos), perlas=perlas, fc=fc, qz=qz, casos=casos,
             rapida=n_rapida, atlas=n_atlas, calc=calc, quiz=quiz)
    filas = [("bloques", "bloques en la guía"), ("perlas", "perlas de examen"), ("fc", "flashcards"), ("qz", "preguntas en los bloques"), ("rapida", "tarjetas de consulta rápida"),
             ("atlas", "clasificaciones en el atlas"), ("calc", "calculadoras"), ("quiz", "casos en el quiz")]
    html = '    <div class="cifras">\n' + "\n".join(
        f'      <div><b>{d[k]}</b><small>{t}</small></div>' for k, t in filas if d[k]) + "\n    </div>"
    return d, html


def main():
    html = INDEX.read_text(encoding="utf-8")

    rapida = (RAIZ / "fuentes/rapida/rapida.html").read_text(encoding="utf-8").strip()
    n = [0]
    def _id(m):  # id estable por orden (r-1, r-2…) para los enlaces del buscador
        n[0] += 1
        return f'<details class="ac" id="r-{n[0]}"'
    rapida = re.sub(r'<details class="ac"(?![^>]*\bid=)', _id, rapida)
    html = reemplazar(html, "RAPIDA", rapida)

    datos = json.loads((RAIZ / "fuentes/atlas/clasificaciones.json").read_text(encoding="utf-8"))
    segs = {s[0] for s in datos["segmentos"]}
    ids = set()
    for c in datos["clasif"]:
        for campo in ("id", "n", "seg", "que"):
            assert c.get(campo), f"{c.get('id')}: falta el campo {campo}"
        assert c["seg"] in segs, f"{c['id']}: segmento desconocido {c['seg']}"
        assert c["id"] not in ids, f"id repetido {c['id']}"
        ids.add(c["id"])
        if c.get("h") and c.get("r"):
            for fila in c["r"]:
                assert len(fila) == len(c["h"]), f"{c['id']}: fila con {len(fila)} columnas y encabezado con {len(c['h'])}"
    js = json.dumps(datos, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = reemplazar(html, "ATLAS:DATOS",
                      f'<script type="application/json" id="atlas-data">{js}</script>')

    n_r = rapida.count('<details class="ac"')
    d, bloque = cifras(n_r, len(datos["clasif"]))
    html = reemplazar(html, "CIFRAS", bloque)
    # etiquetas de las tarjetas de módulo
    etiquetas = {"bloques": "BLOQUES", "rapida": "TARJETAS", "atlas": "CLASIFICACIONES", "calc": "CALCULADORAS", "quiz": "CASOS"}
    for k, t in etiquetas.items():
        html = re.sub(rf'(<span class="estado ok" data-cifra="{k}">)[^<]*(</span>)',
                      lambda m: f"{m.group(1)}{d[k]} {t}{m.group(2)}" if d[k] else f"{m.group(1)}{t}{m.group(2)}", html)

    INDEX.write_text(html, encoding="utf-8")
    print(f"index.html: consulta rápida {n_r} tarjetas · atlas {len(datos['clasif'])} clasificaciones en {len(segs)} segmentos · cifras {d}")
    import runpy; runpy.run_path(str(RAIZ / "fuentes/buscador/actualizar.py"), run_name="__main__")


if __name__ == "__main__":
    main()
