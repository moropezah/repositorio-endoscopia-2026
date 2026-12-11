#!/usr/bin/env python3
"""Genera informes/index.html (plantillas de informe endoscópico).
Toma el encabezado y la paleta de calc/index.html, agrega el CSS propio y app.html,
y copia plantillas.js. Uso (desde la raíz):  python3 fuentes/informes/construir.py
Para cambiar o agregar plantillas: editar fuentes/informes/plantillas.js y volver a correr."""
import pathlib, re, shutil, subprocess

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
calc = (RAIZ / "calc/index.html").read_text(encoding="utf-8")
head = calc[:calc.index("</style>")]
head = re.sub(r"<title>[^<]*</title>", "<title>Informes Endoscopia</title>", head)
head = re.sub(r'<meta name="description" content="[^"]*">',
              '<meta name="description" content="Plantillas de informe de endoscopía digestiva alta y colonoscopía: campos fijos, selectores de Boston, Toronto, Hill, Kimura, Los Ángeles, Praga, Forrest, MES, UCEIS, SES-CD y Rutgeerts, copiar por campo e imprimir.">', head)

CSS = """
.card{margin-bottom:16px}
.card h3{font-family:var(--ff-s);font-size:1.1rem;margin:0 0 2px}
.hint{font-size:.8rem;color:var(--fg-3);margin:0 0 12px}
.ph{background:color-mix(in srgb,var(--acento) 22%,transparent);color:var(--fg);border-radius:4px;padding:0 3px}
.tk{background:color-mix(in srgb,var(--marino-2) 18%,transparent);border-radius:4px;padding:0 3px;font-family:var(--ff-m);font-size:.85em}
.nota{border-left:3px solid var(--acento);background:var(--panel-2);padding:10px 14px;border-radius:0 10px 10px 0;margin:0 0 16px;font-size:.9rem;color:var(--fg-2);max-width:860px}
.nota b{color:var(--fg)}
.grid4{display:grid;grid-template-columns:2fr .7fr 1fr 1.6fr;gap:10px 14px}
.pcard .hint{margin:10px 0 0}
.wgs{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px 18px}
.wg h4{margin:0 0 6px;font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;color:var(--acento)}
.wg.full{grid-column:1/-1}
.wg select,.wg input,.campo select,.campo input,.les select,.les input{padding:7px 9px;border:1px solid var(--line-2);border-radius:8px;background:var(--bg);color:var(--fg);font:inherit;font-size:.88rem;max-width:100%}
.wg>select{width:100%}
.mini{display:flex;gap:8px;flex-wrap:wrap}
.mini label{display:flex;flex-direction:column;gap:3px;font-size:.72rem;font-weight:600;color:var(--fg-2);flex:1;min-width:70px}
.mini input{width:100%}
table.ses{border-collapse:collapse;width:100%;font-size:.8rem;min-width:620px}
table.ses th,table.ses td{border-bottom:1px solid var(--line);padding:5px 6px;text-align:left}
table.ses th{font-size:.66rem;text-transform:uppercase;letter-spacing:.05em;color:var(--fg-3)}
table.ses select{font-size:.78rem;padding:4px 6px;width:100%}
.stot{font-family:var(--ff-s);font-weight:700;font-size:1.1rem;color:var(--marino);text-align:center!important}
.tw{overflow-x:auto}
.les{display:flex;flex-wrap:wrap;gap:8px;align-items:flex-end;padding:10px 0;border-bottom:1px dashed var(--line)}
.les label{flex:1 1 150px}.les label:nth-of-type(2){flex:0 0 70px}
.les label{display:flex;flex-direction:column;gap:3px;font-size:.7rem;font-weight:600;color:var(--fg-2);min-width:0}
.les select,.les input{width:100%}
.nl{font-family:var(--ff-s);font-weight:700;color:var(--acento);padding-bottom:8px}
button.x{border:1px solid var(--line-2);background:var(--bg);color:var(--fg-3);border-radius:8px;height:32px;cursor:pointer;font-size:1rem}
button.x:hover{color:var(--rojo);border-color:var(--rojo)}
button.mas{margin-top:10px;border:1px dashed var(--line-2);background:none;color:var(--marino-2);border-radius:99px;padding:5px 12px;font:600 .8rem var(--ff-b);cursor:pointer}
.campo{margin:0 0 14px}
.fgr{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px}
.fgr .fg{border:1px solid var(--line-2);background:var(--panel);color:var(--fg-2);border-radius:99px;padding:5px 12px;font:600 .8rem var(--ff-b);cursor:pointer}
.fgr .fg.on{background:var(--marino);border-color:var(--marino);color:#fff}
.fls{display:flex;flex-direction:column;gap:6px}
.fls .fra{text-align:left;border:1px solid var(--line);background:var(--bg);color:var(--fg);border-radius:8px;padding:8px 11px;font:inherit;font-size:.88rem;line-height:1.45;cursor:pointer}
.fls .fra:hover{border-color:var(--acento)}
.fls .fra.ok{border-color:#2f7d5b;background:rgba(47,125,91,.08)}
@media print{.fras{display:none!important}}
.campo>label{display:block;font-size:.78rem;font-weight:700;color:var(--fg-2);margin:0 0 5px;text-transform:uppercase;letter-spacing:.05em}
.campo textarea{width:100%;padding:9px 11px;border:1px solid var(--line-2);border-radius:8px;background:var(--bg);color:var(--fg);font:inherit;font-size:.92rem;line-height:1.5;resize:vertical;overflow:hidden}
.campo textarea:focus,.campo input:focus,.wg select:focus{outline:2px solid var(--marino-2);outline-offset:1px}
.row{display:flex;gap:12px;align-items:center;flex-wrap:wrap}
.row input[type=number]{width:90px}
.row .u{font-size:.8rem;color:var(--fg-3)}
label.in{display:flex;gap:6px;align-items:center;font-size:.85rem;font-weight:600;color:var(--fg-2)}
.frs{margin-top:8px}
.fr{display:grid;grid-template-columns:1fr 70px 32px;gap:8px;margin-bottom:6px}
.fr input{width:100%}
.warn{color:var(--rojo);font-size:.85rem;font-weight:600;margin:-6px 0 12px;min-height:0}
.warn:empty{display:none}
.bar{position:sticky;top:58px;z-index:5;display:flex;gap:8px;align-items:center;flex-wrap:wrap;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(8px);padding:10px 0;margin:6px 0 10px;border-bottom:1px solid var(--line)}
.bar button{border:1px solid var(--line-2);background:var(--panel);color:var(--fg);border-radius:99px;padding:7px 15px;font:600 .86rem var(--ff-b);cursor:pointer}
.bar button.pri{background:var(--marino);border-color:var(--marino);color:var(--bg)}
.pend{margin-left:auto;font-size:.8rem;font-weight:700;color:var(--ambar)}.pend.ok{color:var(--verde)}
.hoja{background:#fff;color:#1b1b1b;border:1px solid var(--line);border-radius:var(--r);box-shadow:var(--sh);padding:34px 40px;max-width:820px;font-size:.93rem;line-height:1.55}
.hoja .hd{border-bottom:2px solid #2b2a6b;padding-bottom:10px;margin-bottom:14px}
.hoja h2{font-family:var(--ff-s);font-size:1.35rem;margin:0 0 8px;color:#2b2a6b}
.hoja .pac{display:flex;gap:22px;flex-wrap:wrap;font-size:.88rem}
.hoja .ln{display:inline-block;width:180px;border-bottom:1px solid #999;height:1em;vertical-align:-2px}.hoja .ln.sh{width:70px}
.hoja .sec{margin:0 0 10px;break-inside:avoid}
.hoja .lab{font-weight:700;font-size:.8rem;text-transform:uppercase;letter-spacing:.05em;color:#2b2a6b;display:flex;align-items:center;gap:8px}
.hoja .vv{white-space:pre-wrap}
.hoja .concl .vv{font-weight:700}
.hoja .ph{background:#fbe9c6;color:#1b1b1b}
.hoja .tk{background:#e6e5f6}
.cp{border:0;background:none;color:#8a89a6;font:600 .68rem var(--ff-b);cursor:pointer;padding:0;text-transform:none;letter-spacing:0}
.cp:hover{color:#4a47a3;text-decoration:underline}
.firma{margin-top:40px;display:flex;flex-direction:column;align-items:flex-end;font-size:.85rem;color:#444}
.firma .ln{width:240px;margin-bottom:4px}
details.reglas{font-size:.82rem;color:var(--fg-2);padding:4px 9px}
details.reglas summary{cursor:pointer;font-weight:600}
details.reglas ul{padding-left:16px;margin:8px 0}details.reglas li{margin-bottom:5px}
@media (max-width:820px){.grid4{grid-template-columns:1fr 1fr}.hoja{padding:22px 18px}.bar{top:54px}}
@media print{
  @page{margin:16mm 16mm}
  .top,nav.side,.selm,#app>*:not(.hoja),.cp,#bq-fab,#bq{display:none!important}
  body{background:#fff}
  .lay{display:block;padding:0;max-width:none}
  .hoja{border:0;box-shadow:none;padding:0;max-width:none;font-size:11pt}
  .hoja .ph{background:none;border-bottom:1px dotted #999}
}
"""
html = head + CSS + "</style>\n" + calc[calc.index("</style>") + 8:calc.index("<body>")] + "<body>\n" + (AQUI / "app.html").read_text(encoding="utf-8") + "\n</body>\n</html>\n"
html = html.replace('Buscador.prefer="c"', 'Buscador.prefer="g"')
d = RAIZ / "informes"; d.mkdir(exist_ok=True)
(d / "index.html").write_text(html, encoding="utf-8")
shutil.copy(AQUI / "plantillas.js", d / "plantillas.js")
n = len(re.findall(r'\{id:"', (AQUI / "plantillas.js").read_text(encoding="utf-8")))
print(f"informes/index.html: {n} plantillas")
