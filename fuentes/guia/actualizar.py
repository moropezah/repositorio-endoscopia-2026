#!/usr/bin/env python3
"""Ensambla guia-2026.html a partir de fuentes/guia/.

Uso (desde la raíz del repositorio):  python3 fuentes/guia/actualizar.py

- bloques.json define el orden, los grupos y qué bloques están escritos.
- Cada bloque escrito vive en bloques/<archivo>.html y empieza con su <h2 id="bN">.
- Un bloque con "archivo": null aparece en el índice como pendiente y con un aviso en el cuerpo.
Solo regenera guia-2026.html; no toca ningún otro módulo.
"""
import json, re, html, pathlib, datetime

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
cfg = json.loads((AQUI / "bloques.json").read_text(encoding="utf-8"))

css = (AQUI / "estilos.css").read_text(encoding="utf-8") + (AQUI / "extra.css").read_text(encoding="utf-8")
pwa_css = (AQUI / "pwa.css").read_text(encoding="utf-8")
js = (AQUI / "guia.js").read_text(encoding="utf-8")


# ---------- Perlas por patología (perlas.txt) ----------
ETQ = {"Definición", "Clínica", "Examen físico", "Patología", "Laboratorio", "Imagen", "Endoscopía", "Fisiopatología", "Tratamiento"}
def _fmt(t):
    t = html.escape(t, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
def leer_perlas():
    por_archivo, actual, p = {}, None, None
    for n, linea in enumerate((AQUI / "perlas.txt").read_text(encoding="utf-8").splitlines(), 1):
        s = linea.strip()
        if not s or (s.startswith("#") and not s.startswith("# b")):
            continue
        if s.startswith("# b"):
            actual = s[2:].strip(); por_archivo.setdefault(actual, []); continue
        if s.startswith("@"):
            h3, _, tit = s[1:].partition("::")
            p = {"h3": h3.strip(), "t": tit.strip(), "f": [], "q": []}; por_archivo[actual].append(p); continue
        if s.startswith("- "):
            p["q"].append(_fmt(s[2:])); continue
        k, sep, v = s.partition(":")
        if sep and k.strip() in ETQ:
            p["f"].append((k.strip(), _fmt(v.strip()))); continue
        raise SystemExit(f"perlas.txt línea {n}: no se entiende «{s[:60]}»")
    return por_archivo
def html_perla(p):
    filas = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in p["f"])
    q = ("<div class=\"pq\"><b>Lo que preguntan</b><ul>" + "".join(f"<li>{x}</li>" for x in p["q"]) + "</ul></div>") if p["q"] else ""
    return (f'\n<div class="perla"><div class="pt"><span>Perlas</span>{html.escape(p["t"])}</div>'
            + (f"<dl>{filas}</dl>" if filas else "") + q + "</div>\n")
def insertar_perlas(frag, lista):
    for p in reversed(lista):  # en orden inverso para respetar el orden de varias perlas bajo el mismo h3
        m = re.search(r"<h3[^>]*>\s*" + re.escape(html.escape(p["h3"], quote=False)) + r"\s*</h3>", frag)
        if not m:
            m = re.search(r"<h3[^>]*>\s*" + re.escape(p["h3"]) + r"\s*</h3>", frag)
        if not m:
            raise SystemExit(f"Perla «{p['t']}»: no encontré el h3 «{p['h3']}»")
        frag = frag[:m.end()] + html_perla(p) + frag[m.end():]
    return frag
PERLAS = leer_perlas()
nperlas = 0
escritos, total, nfc, npreg = 0, 0, 0, 0
nav, cuerpo = [], []
for g in cfg["grupos"]:
    nav.append(f'  <div class="grp">{html.escape(g["nombre"])}</div>')
    for i, b in enumerate(g["bloques"]):
        total += 1
        clase = ""  # todos los bloques al mismo nivel (segmentos equivalentes)
        if b["archivo"] and (AQUI / "bloques" / b["archivo"]).exists():
            escritos += 1
            frag = (AQUI / "bloques" / b["archivo"]).read_text(encoding="utf-8")
            if b["archivo"] in PERLAS:
                frag = insertar_perlas(frag, PERLAS[b["archivo"]]); nperlas += len(PERLAS[b["archivo"]])
            k = [0]
            def _h3(m, bid=b["id"]):  # id por sección (bN-s1, bN-s2…) para el buscador
                k[0] += 1
                return f'<h3 id="{bid}-s{k[0]}"{m.group(1)}>'
            frag = re.sub(r'<h3(?![^>]*\bid=)([^>]*)>', _h3, frag)
            if f'id="{b["id"]}"' not in frag:
                raise SystemExit(f'El bloque {b["archivo"]} no contiene id="{b["id"]}"')
            nfc += frag.count('class="fc"')
            for m in re.finditer(r'<script type="application/json" class="qz-data"[^>]*>(.*?)</script>', frag, re.S):
                npreg += len(json.loads(m.group(1)))
            nav.append(f'  <a href="#{b["id"]}"{clase}>{b["num"]} · {html.escape(b["corto"])}</a>')
            cuerpo.append(f'\n<!-- ================= BLOQUE {b["num"]} ================= -->\n' + frag.strip() + "\n")
        else:
            cl = ' class="off"'
            nav.append(f'  <a href="#{b["id"]}"{cl}>{b["num"]} · {html.escape(b["corto"])}</a>')
            cuerpo.append(
                f'\n<!-- ================= BLOQUE {b["num"]} (pendiente) ================= -->\n'
                f'<h2 id="{b["id"]}"><span class="num">{b["num"]}</span>{html.escape(b["titulo"])}</h2>\n'
                f'<div class="pend"><b>Bloque en preparación.</b> Se construirá con las guías vigentes y el mismo formato del resto.</div>\n')

nav.append('  <div class="grp">Cierre</div>')
nav.append('  <a href="#fuentes">Fuentes del curso</a>')

hoy = datetime.date.today().isoformat()
doc = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="author" content="Dr. Moisés Oropeza">
<title>Módulo 1 · Guía de estudio Endoscopia 2026</title>
<style>
{css}
</style>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;0,6..72,700;1,6..72,400&family=Manrope:wght@400;500;600;700&family=DM+Mono:wght@500&display=swap">
<link rel="stylesheet" href="buscador.css">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
</head>
<body>
<div id="wrap">
<aside id="nav">
  <div class="brand"><span>Guía de estudio</span><b>Endoscopia 2026</b></div>
  <a class="navback" href="./">← Volver al repositorio</a>
  <input id="navsearch" type="search" placeholder="Buscar en todo el repositorio…" autocomplete="off" data-buscador readonly>
  <button id="soloperlas" type="button" aria-pressed="false">Solo perlas</button>
  <div id="navlinks">
  <a href="#inicio">Cómo usar esta guía</a>
{chr(10).join(nav)}
  </div>
</aside>

<main>
<header class="hero"><div class="inner">
  <div class="kicker">Postgrado de Gastroenterología · Repaso integrado</div>
  <h1>Endoscopia 2026</h1>
  <p>Guía de estudio de endoscopía digestiva para el residente de gastroenterología: calidad y sistemática de examen, sedación y preparación,
  semiología endoscópica del esófago, estómago, duodeno, intestino delgado (cápsula y enteroscopia) y colon, con las clasificaciones que el informe
  debe usar (Los Ángeles, Praga, Kimura-Takemoto, EGGIM, OLGA/OLGIM, Forrest, Saurin, París, NICE, JNET, Kudo, Boston) y los intervalos de vigilancia
  vigentes a diciembre de 2026 (ACHED 2025, MAPS III, ESGE 2023–2026, USMSTF 2020 y 2025, ACG/ASGE 2024–2025), con el marco chileno declarado.</p>
  <div class="meta">
    <div><b>Actualizado</b> · {cfg["actualizado"]}</div>
    <div><b>Nivel</b> · residente de gastroenterología</div>
    <div><b>Marco local</b> · Chile</div>
    <div><b>{escritos} de {total} bloques</b> · {nperlas} perlas · {nfc} flashcards · {npreg} preguntas</div>
  </div>
  <div class="autor-g">
    <span class="ini-g">MO</span>
    <div>
      <div class="n-g">Dr. Moisés Oropeza</div>
      <div class="r-g">Residente de Gastroenterología, Universidad de los Andes · Clínica Dávila / Clínica Universidad de los Andes — autoría y edición</div>
    </div>
  </div>
</div></header>

<div class="inner">

<h2 id="inicio">Cómo usar esta guía</h2>
<p class="lead">Cada bloque es autosuficiente y sigue la misma estructura, para que se pueda estudiar por separado o repasar en orden.</p>
<div class="cards">
  <div class="card"><h5>Contenido</h5><p>Definiciones y clasificaciones vigentes, umbrales numéricos y algoritmos con fármaco, dosis y criterio de falla.</p></div>
  <div class="card"><h5>Qué cambió</h5><p>Tabla al inicio de cada bloque con lo nuevo frente a la guía previa (lo vigente antes de la última actualización de cada guía frente a lo vigente a diciembre de 2026).</p></div>
  <div class="card"><h5>Perlas</h5><p>Caja ámbar en cada tema: definición, hallazgo endoscópico, histología, conducta y lo que se pregunta en la visita o el examen. El botón <b>Solo perlas</b> del índice deja visibles únicamente estas cajas para un repaso rápido.</p></div>
  <div class="card"><h5>Marcadores</h5><p><b>Idea clave</b> para el examen oral, <b>error frecuente</b>, <b>perla</b> y <b>Chile</b> cuando la guía local (ACHED) o la disponibilidad cambian la conducta.</p></div>
  <div class="card"><h5>Autoevaluación</h5><p>Cada bloque cierra con un caso clínico, flashcards (clic para ver la respuesta) y preguntas con corrección razonada.</p></div>
</div>
<div class="box nue"><div class="t">Sobre la evidencia</div>
<p>No hay un texto base único: cada bloque se construyó sobre las guías vigentes de ESGE, ACG/ASGE, AGA, USMSTF y la guía chilena ACHED 2025, marcando dónde discrepan. Las dosis de sedación son orientativas para el adulto y se titulan según respuesta; la decisión final es del equipo que seda. Las imágenes endoscópicas no se incluyen en esta versión: el atlas usa esquemas propios y deja el espacio para fotos del autor.</p></div>
{"".join(cuerpo)}

<!-- ================= FUENTES ================= -->
<h2 id="fuentes">Fuentes</h2>
<p class="lead">Material de base y guías sobre las que se construyó la guía. Las referencias de cada tema están al final de su bloque.</p>
<div class="tw"><table class="sm">
<thead><tr><th style="width:30%">Fuente</th><th>Uso</th></tr></thead>
<tbody>
<tr><td><b>Calidad y bases</b></td><td>ESGE 2025 (EDA, Endoscopy 2025;57:1268) · ACG/ASGE 2025 (EDA) y 2024 (colonoscopía) · BSG/ESGE 2021 (antitrombóticos).</td></tr>
<tr><td><b>Sedación y preparación</b></td><td>ESGE/ESGENA 2026 · ESGE/ESGENA/ESA 2015 (NAAP) · ASGE 2018 · USMSTF 2025 (preparación) · ESGE 2019 (preparación) · ACHED 2025 (premedicación de EDA).</td></tr>
<tr><td><b>Esófago</b></td><td>Lyon 2.0 (2023) · ESGE 2023, ACG 2022 y AGA 2024–2025 (Barrett) · EREFS · Baveno VII · Zargar · JES.</td></tr>
<tr><td><b>Estómago y duodeno</b></td><td><b>ACHED 2025</b> · MAPS III (2025) · Kyoto · Kimura-Takemoto · EGGIM · MESDA-G · JGES 2020 · ESGE 2026 (úlcera sangrante) · ACG 2021 y 2023.</td></tr>
<tr><td><b>Intestino delgado</b></td><td>ESGE 2022 (cápsula y enteroscopia) · ESGE 2018 (revisión técnica) · ACG 2015 · Saurin · Yano-Yamamoto · Lewis.</td></tr>
<tr><td><b>Colon</b></td><td>ESGE 2024 (polipectomía) · USMSTF 2020 (resección y vigilancia) · ESGE 2020 y BSG 2020 (vigilancia) · París · NICE · JNET · Kudo · WASP · SMSA · BSG 2019 y ECCO 2023 (EII) · ACG 2023 y BSG 2019 (hemorragia baja).</td></tr>
</tbody></table></div>
<p class="small">Generado con <code>fuentes/guia/actualizar.py</code> el {hoy}.</p>

</div>
</main>
</div>
<script src="buscador.js"></script>
<script>
{js}
</script>
<style>
{pwa_css}
</style>
<div id="pwa-ui"></div>
<script>
(function(){{
  var SW="sw.js", KEY="pwa-ios-endoscopia", APP="Endoscopia 2026";
  var standalone=window.matchMedia('(display-mode: standalone)').matches||window.navigator.standalone===true;
  if('serviceWorker' in navigator&&/^https?:$/.test(location.protocol)&&!/claude\\.ai|claudeusercontent/.test(location.hostname)){{
    window.addEventListener('load',function(){{navigator.serviceWorker.register(SW).catch(function(){{}})}});
  }}
  if(standalone)return;
  var ui=document.getElementById('pwa-ui'),dp=null;
  window.addEventListener('beforeinstallprompt',function(e){{e.preventDefault();dp=e;
    var b=document.createElement('button');b.type='button';b.textContent='Instalar '+APP;
    b.onclick=function(){{dp.prompt();dp.userChoice.finally(function(){{b.remove()}})}};ui.appendChild(b)}});
  var ios=/iphone|ipad|ipod/i.test(navigator.userAgent)&&/safari/i.test(navigator.userAgent)&&!/crios|fxios/i.test(navigator.userAgent);
  var seen=false;try{{seen=localStorage.getItem(KEY)==='1'}}catch(e){{}}
  if(ios&&!seen){{var d=document.createElement('div');d.id='pwa-ios';
    d.innerHTML='<button class="x" type="button" aria-label="Cerrar">✕</button><b>Instalar '+APP+'</b>Toca <span aria-label="Compartir">Compartir ⬆︎</span> y luego «Agregar a inicio». Funcionará sin conexión.';
    d.querySelector('.x').onclick=function(){{d.remove();try{{localStorage.setItem(KEY,'1')}}catch(e){{}}}};ui.appendChild(d)}}
}})();
</script>
</body>
</html>
"""
(RAIZ / "guia-2026.html").write_text(doc, encoding="utf-8")
import runpy; runpy.run_path(str(RAIZ / "fuentes/buscador/actualizar.py"), run_name="__main__")
print(f"guia-2026.html: {escritos}/{total} bloques, {nperlas} perlas, {nfc} flashcards, {npreg} preguntas, {len(doc)//1024} KB")
