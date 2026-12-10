"""Agrega esquemas SVG propios al atlas (fuentes/atlas/clasificaciones.json).
Idempotente: reescribe los svg y las entradas nuevas cada vez."""
import json, pathlib
P = pathlib.Path(__file__).resolve().parents[1] / 'clasificaciones.json'
d = json.loads(P.read_text(encoding='utf-8'))

F = "font-family='var(--ff-b)'"
def T(x, y, s, size=11, anchor='start', w=600, fill='var(--fg)'):
    return f"<text x='{x}' y='{y}' font-size='{size}' font-weight='{w}' text-anchor='{anchor}' fill='{fill}'>{s}</text>"

# ---------- estómago base (coordenadas 460 x 300) ----------
STOM = ("M190 60 C150 40 110 60 105 100 C100 160 120 230 190 255 C250 275 320 262 360 228 "
        "L392 196 L400 188 C392 178 386 178 380 182 C350 202 300 216 262 202 C226 190 210 150 212 92 "
        "C213 76 211 66 207 60 Z")
ESO = "M190 60 L192 10 L206 10 L207 60"
DUO = "M394 194 C410 186 425 178 440 176"

# ---------- 1. Mapa anatómico ----------
def mapa():
    g = []
    o = "transform='translate(70,0)'"
    g.append(f"<g {o}>")
    # colon (marco)
    g.append("<path d='M70 480 L70 360 C70 345 80 340 95 340 L300 352 C318 353 325 360 325 375 L325 450 C325 480 300 495 270 490 C240 485 220 470 205 492 L200 520' fill='none' stroke='var(--marino-2)' stroke-opacity='.55' stroke-width='22' stroke-linecap='round' stroke-linejoin='round'/>")
    # intestino delgado
    g.append("<path d='M110 385 C140 365 170 400 200 380 C230 360 260 395 285 380 M115 420 C145 400 175 440 205 418 C235 398 262 430 288 415 M120 455 C150 438 175 470 205 452 C230 438 250 462 270 455' fill='none' stroke='var(--acento-2)' stroke-opacity='.55' stroke-width='10' stroke-linecap='round'/>")
    # esófago
    g.append("<path d='M141 18 L141 168 M159 18 L159 168' stroke='var(--fg-3)' stroke-width='2'/><rect x='141' y='18' width='18' height='150' fill='var(--panel)' stroke='none'/><path d='M141 18 L141 168 M159 18 L159 168' stroke='var(--fg-3)' stroke-width='2'/>")
    # estómago
    g.append("<path d='M141 168 C110 172 92 200 92 240 C92 298 138 330 200 322 C240 316 262 294 266 266 L282 258 C276 250 270 250 262 254 C250 272 224 286 198 282 C164 276 152 248 162 214 C168 194 168 180 159 168 Z' fill='var(--panel-2)' stroke='var(--fg-3)' stroke-width='2'/>")
    # duodeno
    g.append("<path d='M280 256 C306 250 318 272 312 302 C306 326 282 336 262 334' fill='none' stroke='var(--fg-3)' stroke-width='12' stroke-linecap='round' stroke-opacity='.6'/>")
    # puntos de riesgo
    pts = [(150, 160, '1'), (150, 60, '2'), (215, 300, '3'), (128, 228, '4'), (308, 300, '5'), (70, 420, '6'), (205, 500, '7')]
    for x, y, n in pts:
        g.append(f"<circle cx='{x}' cy='{y}' r='13' fill='var(--acento)' stroke='var(--panel)' stroke-width='2'/>{T(x, y+5, n, 13, 'middle', 700, 'var(--panel)')}")
    g.append("</g>")
    # rótulos de segmento
    lab = [(245, 95, 'Esófago'), (150, 250, 'Estómago'), (395, 300, 'Duodeno'), (230, 470, 'Delgado'), (125, 370, 'Colon derecho'), (405, 430, 'Colon izq.'), (290, 528, 'Recto')]
    for x, y, s in lab:
        a = 'end' if x < 160 and s != 'Delgado' else 'start'
        g.append(T(x, y, s, 15, a, 700, 'var(--marino)'))
    return (f"<svg viewBox='0 0 470 540' style='max-height:620px' role='img' aria-label='Mapa anatómico de lesiones premalignas y malignas' {F}>" + ''.join(g) + "</svg>")

# ---------- 2. Sydney ----------
def sydney():
    g = [f"<path d='{ESO}' fill='none' stroke='var(--fg-3)' stroke-width='2'/>",
         f"<path d='{STOM}' fill='var(--panel)' stroke='var(--fg-3)' stroke-width='2'/>",
         f"<path d='{DUO}' fill='none' stroke='var(--fg-3)' stroke-width='10' stroke-linecap='round' stroke-opacity='.5'/>",
         # zona antral
         "<path d='M262 202 L262 270' stroke='var(--line-2)' stroke-dasharray='4 4'/>",
         T(150, 150, 'cuerpo', 11, 'middle', 500, 'var(--fg-3)'), T(318, 238, 'antro', 11, 'middle', 500, 'var(--fg-3)'),
         T(400, 214, 'píloro', 10, 'start', 500, 'var(--fg-3)'), T(212, 8, 'cardias', 10, 'start', 500, 'var(--fg-3)')]
    P1, P2 = 'var(--acento)', 'var(--marino-2)'
    pts = [(345, 212, 'A1', P1, 'curvatura menor, 2–3 cm del píloro', 352, 160),
           (318, 254, 'A2', P1, 'curvatura mayor, 2–3 cm del píloro', 330, 290),
           (258, 214, 'IA', P1, 'incisura angular', 250, 262),
           (200, 132, 'B1', P2, 'curvatura menor, ~4 cm sobre la incisura', 250, 96),
           (122, 172, 'B2', P2, 'curvatura mayor, ~8 cm del cardias', 10, 214)]
    for x, y, n, col, txt, lx, ly in pts:
        g.append(f"<circle cx='{x}' cy='{y}' r='10' fill='{col}'/>{T(x, y+4, n, 9, 'middle', 700, 'var(--panel)')}")
        g.append(T(lx, ly, f"{n} · {txt}", 10, 'start', 500, 'var(--fg-2)'))
    # frascos
    for i, (col, t1, t2) in enumerate([(P1, 'Frasco 1', 'A1 + A2 + IA'), (P2, 'Frasco 2', 'B1 + B2')]):
        y = 18 + i * 42
        g.append(f"<rect x='300' y='{y}' width='16' height='26' rx='3' fill='{col}' fill-opacity='.85'/><rect x='298' y='{y-4}' width='20' height='6' rx='2' fill='var(--fg-3)'/>")
        g.append(T(324, y + 11, t1, 11, 'start', 700, 'var(--fg)') + T(324, y + 24, t2, 10, 'start', 500, 'var(--fg-2)'))
    return f"<svg viewBox='0 0 460 300' role='img' aria-label='Protocolo de Sydney: sitios de biopsia' {F}>" + ''.join(g) + "</svg>"

# ---------- 3. Seattle + Praga ----------
def seattle():
    g = []
    s = 22  # px por cm
    ueg = 262
    top = ueg - 7 * s  # M = 7
    cTop = ueg - 3 * s  # C = 3
    # esófago abierto
    g.append("<rect x='130' y='20' width='110' height='262' rx='10' fill='var(--panel)' stroke='var(--line-2)'/>")
    g.append(f"<rect x='130' y='{cTop}' width='110' height='{ueg-cTop}' fill='var(--acento)' fill-opacity='.5'/>")
    g.append(f"<path d='M175 {cTop} L175 {top} L205 {top} L205 {cTop} Z' fill='var(--acento)' fill-opacity='.5'/>")
    g.append(f"<path d='M118 {ueg} H252' stroke='var(--marino)' stroke-width='3'/>")
    g.append(T(256, ueg + 4, 'unión EG (pliegues)', 10, 'start', 600, 'var(--marino)'))
    # escala
    for k in range(0, 9):
        y = ueg - k * s
        g.append(f"<path d='M112 {y} H120' stroke='var(--fg-3)'/>" + (T(108, y + 4, f'{k}', 9, 'end', 500, 'var(--fg-3)') if k % 1 == 0 else ''))
    g.append(T(108, 14, 'cm', 9, 'end', 500, 'var(--fg-3)'))
    # niveles Seattle cada 2 cm
    for k in (1, 3, 5, 7):
        y = ueg - k * s + 4
        xs = (150, 170, 200, 220) if k <= 3 else (180, 190, 192, 200)
        g.append(f"<path d='M126 {y} H244' stroke='var(--fg)' stroke-width='1' stroke-dasharray='3 3'/>")
        for x in (xs if k <= 3 else (182, 198)):
            g.append(f"<circle cx='{x}' cy='{y}' r='4.5' fill='var(--marino-2)'/>")
    # lesión visible
    g.append(f"<path d='M222 {ueg-2*s} l5 -11 l5 11 l-10 -7 h10 z' fill='var(--rojo)'/>")
    g.append(T(256, ueg - 2 * s - 2, 'lesión visible → biopsia dirigida', 10, 'start', 600, 'var(--rojo)'))
    g.append(T(256, ueg - 2 * s + 11, 'o resección, frasco aparte', 10, 'start', 500, 'var(--fg-2)'))
    # cotas Praga
    g.append(f"<path d='M98 {cTop} V{ueg}' stroke='var(--fg)' stroke-width='2'/>" + T(60, (cTop + ueg) // 2, 'C = 3', 11, 'middle', 700))
    g.append(f"<path d='M250 {top} V{ueg}' stroke='var(--fg)' stroke-width='1.5' stroke-dasharray='4 3'/>")
    g.append(T(256, top + 14, 'M = 7 (lengüeta)', 11, 'start', 700))
    g.append(T(256, ueg - 5 * s + 18, 'nivel cada 2 cm', 10, 'start', 500, 'var(--fg-2)'))
    g.append(T(256, ueg - 5 * s + 31, '(cada 1 cm si hubo displasia)', 10, 'start', 500, 'var(--fg-2)'))
    # corte transversal: 4 cuadrantes
    cx, cy = 410, 62
    g.append(f"<circle cx='{cx}' cy='{cy}' r='30' fill='var(--acento)' fill-opacity='.35' stroke='var(--fg-3)'/>")
    for dx, dy in ((0, -22), (22, 0), (0, 22), (-22, 0)):
        g.append(f"<circle cx='{cx+dx}' cy='{cy+dy}' r='5' fill='var(--marino-2)'/>")
    g.append(T(cx, cy - 42, '4 cuadrantes por nivel', 10, 'middle', 600, 'var(--fg-2)'))
    g.append(T(190, 296, 'Informe: C3M7 · Seattle + dirigidas', 10, 'middle', 600, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 460 302' role='img' aria-label='Barrett: Praga y protocolo de Seattle' {F}>" + ''.join(g) + "</svg>"

# ---------- 4. Kimura-Takemoto ----------
def kimura():
    polys = {
        'C1': '300,150 460,150 460,300 300,300',
        'C2': '290,300 250,230 222,170 238,150 460,150 460,300',
        'C3': '250,300 205,210 198,100 214,60 460,60 460,300',
        'O1': '205,300 182,190 186,60 200,20 460,20 460,300',
        'O2': '165,300 148,170 160,60 180,20 460,20 460,300',
        'O3': '110,300 100,180 112,70 140,20 460,20 460,300',
    }
    g = [f"<defs><clipPath id='kt-clip'><path d='{STOM}'/></clipPath></defs>"]
    for i, (k, pts) in enumerate(polys.items()):
        x, y = (i % 3) * 200, (i // 3) * 150
        g.append(f"<g transform='translate({x+4},{y+4}) scale(.4)'>")
        g.append(f"<path d='{STOM}' fill='var(--panel)' stroke='var(--fg-3)' stroke-width='4'/>")
        g.append(f"<polygon points='{pts}' fill='var(--acento)' fill-opacity='.65' clip-path='url(#kt-clip)'/>")
        g.append(f"<path d='{STOM}' fill='none' stroke='var(--fg-3)' stroke-width='4'/><path d='{ESO}' fill='none' stroke='var(--fg-3)' stroke-width='4'/>")
        g.append("</g>")
        tipo = 'cerrado' if k[0] == 'C' else 'abierto'
        g.append(T(x + 96, y + 136, k, 15, 'end', 700, 'var(--marino)') + T(x + 102, y + 136, tipo, 11, 'start', 500, 'var(--fg-3)'))
    g.append(T(300, 314, 'sombreado = mucosa atrófica · ≥ C3 = alto riesgo', 11, 'middle', 600, 'var(--fg-2)'))
    return f"<svg viewBox='0 0 600 320' role='img' aria-label='Kimura-Takemoto C1 a O3' {F}>" + ''.join(g) + "</svg>"

# ---------- 5. LST ----------
def lst():
    g = []
    tit = [('G-H', 'granular homogénea', '&lt; 1 %'), ('G-NM', 'granular nodular mixta', '≈ 7–10 %'),
           ('NG-FE', 'no granular plana elevada', '≈ 5 %'), ('NG-PD', 'no granular seudodeprimida', '≈ 30 %')]
    for i, (a, b, r) in enumerate(tit):
        x = i * 150 + 75
        g.append(f"<ellipse cx='{x}' cy='62' rx='62' ry='38' fill='var(--acento)' fill-opacity='{.35 if i < 2 else .5}' stroke='var(--acento-2)'/>")
        if i < 2:
            for gx in range(-48, 52, 13):
                for gy in range(-26, 30, 12):
                    if (gx / 58) ** 2 + (gy / 34) ** 2 < 0.85:
                        g.append(f"<circle cx='{x+gx}' cy='{62+gy}' r='4.2' fill='var(--acento)' fill-opacity='.85'/>")
            if i == 1:
                g.append(f"<circle cx='{x+18}' cy='58' r='15' fill='var(--acento-2)' stroke='var(--panel)' stroke-width='2'/>")
        if i == 3:
            g.append(f"<ellipse cx='{x}' cy='64' rx='30' ry='17' fill='var(--rojo)' fill-opacity='.35' stroke='var(--rojo)' stroke-dasharray='3 2'/>")
        g.append(T(x, 122, a, 13, 'middle', 700, 'var(--marino)') + T(x, 137, b, 9.5, 'middle', 500, 'var(--fg-2)'))
        g.append(T(x, 156, 'invasión SM ' + r, 10, 'middle', 700, 'var(--rojo)' if i in (1, 3) else 'var(--fg-2)'))
    return f"<svg viewBox='0 0 600 164' role='img' aria-label='Subtipos de LST' {F}>" + ''.join(g) + "</svg>"

# ---------- 6. Borrmann ----------
def borrmann():
    g = []
    shapes = [
        "M20 90 C18 40 122 40 120 90 Z",
        "M14 90 C18 58 42 54 50 68 L56 104 L84 104 L90 68 C98 54 122 58 126 90 Z",
        "M14 90 C20 62 42 58 50 72 L58 108 L88 108 L110 90 Z",
        None,
    ]
    names = ['1 · polipoide', '2 · ulcerado, bordes netos', '3 · ulcerado infiltrante', '4 · difuso (linitis)']
    for i in range(4):
        x0 = i * 150
        g.append(f"<g transform='translate({x0+5},0)'>")
        th = (78, 146) if i == 3 else (90, 128)
        g.append(f"<rect x='0' y='{th[0]}' width='140' height='{th[1]-th[0]}' fill='var(--panel-2)' stroke='var(--line-2)'/>")
        g.append(f"<path d='M0 {th[0]} H140' stroke='var(--fg-3)' stroke-width='2'/>")
        if i == 2:
            g.append("<path d='M40 90 C60 118 100 122 128 104 L128 128 L30 128 Z' fill='var(--acento)' fill-opacity='.35'/>")
        if i == 3:
            g.append("<rect x='0' y='78' width='140' height='68' fill='var(--acento)' fill-opacity='.4'/>")
        if shapes[i]:
            g.append(f"<path d='{shapes[i]}' fill='var(--acento)' fill-opacity='.85' stroke='var(--acento-2)'/>")
        g.append("</g>")
        g.append(T(x0 + 75, 166, names[i], 10.5, 'middle', 700, 'var(--marino)'))
    g.append(T(300, 18, 'Corte de la pared: mucosa arriba, muscular y serosa abajo', 10, 'middle', 500, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 176' role='img' aria-label='Clasificación de Borrmann' {F}>" + ''.join(g) + "</svg>"

# ---------- 7. Cromoendoscopia virtual y con tinte ----------
def iee():
    g = []
    # corte de mucosa
    g.append("<rect x='20' y='70' width='250' height='80' fill='#f3d9cf' stroke='var(--fg-3)' stroke-width='1'/>")
    g.append("<rect x='20' y='150' width='250' height='90' fill='#ead7c4' stroke='var(--fg-3)' stroke-width='1'/>")
    g.append(T(85, 135, 'mucosa', 9.5, 'start', 600, 'var(--fg-2)'))
    g.append(T(85, 166, 'submucosa', 9.5, 'start', 600, 'var(--fg-2)'))
    for x in range(40, 260, 28):  # capilares superficiales
        g.append(f"<path d='M{x} 72 q7 16 14 0' fill='none' stroke='#8a4b2a' stroke-width='2'/>")
    g.append("<path d='M30 188 C90 172 150 205 260 182' fill='none' stroke='#2a8a96' stroke-width='5'/>")
    g.append("<path d='M30 222 C110 236 170 208 260 226' fill='none' stroke='#b03a2e' stroke-width='7' opacity='.75'/>")
    for x, y2, col, lab in [(70, 98, '#3a4fd0', '415 nm azul'), (150, 186, '#2f9e5a', '540 nm verde'), (225, 228, '#c0392b', 'ámbar/rojo (RDI)')]:
        g.append(f"<line x1='{x}' y1='28' x2='{x}' y2='{y2}' stroke='{col}' stroke-width='3'/>")
        g.append(f"<path d='M{x-5} {y2-8} L{x} {y2} L{x+5} {y2-8}' fill='{col}'/>")
        g.append(T(x, 22, lab, 9.5, 'middle', 700, col))
    g.append(T(145, 258, 'Capilares superficiales → café · vasos submucosos → cian', 9.5, 'middle', 500, 'var(--fg-3)'))
    g.append(T(145, 272, 'Más larga la onda, más profunda la penetración', 9.5, 'middle', 500, 'var(--fg-3)'))
    # dos cajas: detección vs caracterización
    col = {'O': 'var(--marino)', 'F': 'var(--acento)', 'P': '#2f7d6b'}
    def caja(y, titulo, sub, items):
        g.append(f"<rect x='300' y='{y}' width='285' height='108' rx='10' fill='var(--panel)' stroke='var(--line)'/>")
        g.append(T(314, y + 20, titulo, 12, 'start', 700, 'var(--fg)'))
        g.append(T(314, y + 35, sub, 9.5, 'start', 500, 'var(--fg-3)'))
        xx, yy = 314, y + 50
        for lab, m in items:
            w = 10 + len(lab) * 7
            if xx + w > 575: xx, yy = 314, yy + 26
            g.append(f"<rect x='{xx}' y='{yy}' width='{w}' height='20' rx='10' fill='{col[m]}'/>")
            g.append(T(xx + w / 2, yy + 14, lab, 10, 'middle', 700, '#fff'))
            xx += w + 6
    caja(22, 'Buscar (detección)', 'Vista lejana, más luz, realce de color y textura',
         [('TXI-1', 'O'), ('TXI-2', 'O'), ('LCI', 'F'), ('BLI-bright', 'F'), ('i-scan 1', 'P'), ('Lugol', 'P')])
    caja(142, 'Decidir (caracterización)', 'Acercamiento o magnificación: vasos y superficie',
         [('NBI', 'O'), ('BLI', 'F'), ('i-scan OE', 'P'), ('i-scan 2-3', 'P'), ('Cristal violeta', 'P')])
    for i, (lab, m) in enumerate([('Olympus', 'O'), ('Fujifilm', 'F'), ('Pentax / tintes', 'P')]):
        x = 310 + i * 95
        g.append(f"<circle cx='{x}' cy='266' r='5' fill='{col[m]}'/>")
        g.append(T(x + 9, 270, lab, 10, 'start', 600, 'var(--fg-2)'))
    return f"<svg viewBox='0 0 600 280' role='img' aria-label='Cromoendoscopia: penetración de la luz y usos' {F}>" + ''.join(g) + "</svg>"

# ---------- aplicar ----------
segs = d['segmentos']
if not any(s[0] == 'pan' for s in segs):
    segs.insert(0, ['pan', 'Panorama anatómico'])
idx = {c['id']: c for c in d['clasif']}
idx['kimura']['svg'] = kimura()
idx['lst']['svg'] = lst()
idx['bormann']['svg'] = borrmann()
idx['bormann']['n'] = 'Borrmann (cáncer gástrico avanzado)'
idx['bormann']['ojo'] = 'Borrmann describe el cáncer avanzado; el incipiente se describe con París (tipo 0).'

nuevos = {
 'mapa': {"id": "mapa", "n": "Mapa de lesiones premalignas y malignas por segmento", "seg": "pan", "b": "b0",
   "que": "Dónde mirar con más cuidado en cada segmento y qué lesión buscar.",
   "h": ["Punto", "Segmento", "Premaligna", "Maligna", "Dónde y cómo buscar"],
   "r": [["1", "Esófago distal y unión EG", "Barrett (Praga), displasia", "Adenocarcinoma", "Retroflexión y luz blanca + IEE a las 12–3 h, donde se concentra la displasia"],
         ["2", "Esófago medio y proximal", "Displasia escamosa (lesión no teñida con Lugol)", "Carcinoma escamoso (JES / IPCL)", "Alcohol, tabaco, cáusticos, acalasia, cáncer de cabeza y cuello: NBI o Lugol"],
         ["3", "Antro e incisura", "Atrofia y metaplasia intestinal (OLGA/OLGIM)", "Adenocarcinoma tipo intestinal; incipiente tipo 0-IIc", "Sydney; curvatura menor e incisura son sitios frecuentes de cáncer incipiente; MESDA-G"],
         ["4", "Cuerpo y fondo", "Gastritis atrófica autoinmune, atrofia extensa (≥ C3)", "TNE gástrico tipo 1; cáncer difuso (Borrmann 4)", "Pared rígida o poca distensión: sospechar linitis; nódulos múltiples &lt; 1 cm con atrofia: TNE"],
         ["5", "Duodeno y papila", "Adenoma duodenal y ampular (PAF: Spigelman)", "Adenocarcinoma ampular", "Visión lateral (duodenoscopio o cap) para la papila"],
         ["6", "Colon derecho", "Lesiones serradas sésiles, LST no granulares", "Cáncer de intervalo (planos y serrados)", "Retiro ≥ 8 min, segunda mirada en retroflexión o vista frontal del ciego, buena preparación"],
         ["7", "Recto y sigmoides", "Adenomas, LST granulares", "Adenocarcinoma (mayor proporción distal)", "Retroflexión en el recto; distensión adecuada; marcar distancia al margen anal"]],
   "uso": "Úsalo como lista de chequeo mental de la exploración: en cada punto numerado hay un error de omisión frecuente.",
   "ojo": "Esquema didáctico: no representa proporciones exactas ni la incidencia por segmento.",
   "ref": "ESGE UGI performance measures 2025 · ACG/ASGE 2024–2025 · ACHED 2025 · MAPS III · ESGE 2023 (Barrett).",
   "k": "anatomía segmentos premalignas malignas dónde buscar", "svg": mapa()},
 'sydney': {"id": "sydney", "n": "Protocolo de Sydney (biopsias gástricas)", "seg": "est", "b": "b3",
   "que": "Cinco biopsias estandarizadas para H. pylori y para estadificar atrofia y metaplasia (OLGA/OLGIM).",
   "h": ["Sitio", "Ubicación", "Frasco (MAPS III)"],
   "r": [["A1", "Antro, curvatura menor, 2–3 cm del píloro", "1"], ["A2", "Antro, curvatura mayor, 2–3 cm del píloro", "1"],
         ["IA", "Incisura angular", "1"], ["B1", "Cuerpo, curvatura menor, ≈ 4 cm proximal a la incisura", "2"],
         ["B2", "Cuerpo, curvatura mayor, ≈ 8 cm del cardias", "2"]],
   "uso": "ACHED 2025: en toda EDA de personas ≥ 40 años (y antes con factores de riesgo). Lesiones visibles: biopsias dirigidas en frasco aparte.",
   "ojo": "Sin frascos separados no se puede calcular OLGA/OLGIM. La incisura va con el antro.",
   "ref": "Dixon MF et al. Am J Surg Pathol 1996;20:1161-81 · MAPS III 2025 · ACHED 2025.", "calc": "ached",
   "k": "sydney biopsias atrofia metaplasia frascos", "svg": sydney()},
 'seattle': {"id": "seattle", "n": "Barrett: protocolo de Seattle con Praga", "seg": "eso", "b": "b2",
   "que": "Cómo medir y biopsiar un Barrett en el mismo examen.",
   "h": ["Paso", "Qué hacer"],
   "r": [["1. Reparos", "Unión EG (extremo proximal de pliegues), unión escamocolumnar, pinzamiento diafragmático"],
         ["2. Praga", "C (circunferencial) y M (máxima, incluidas lenguas) en cm desde la unión EG"],
         ["3. Inspección", "Alta definición + IEE o ácido acético, ≥ 1 min por cm"],
         ["4. Dirigidas", "Primero toda lesión visible (París), frasco aparte; si es focal, resección"],
         ["5. Seattle", "4 cuadrantes cada 2 cm desde la unión hasta el borde proximal (cada 1 cm si hubo displasia)"]],
   "uso": "Ejemplo del esquema: C3M7 = 4 niveles × 4 cuadrantes + dirigidas.",
   "ojo": "Biopsiar con esofagitis activa sobrestima la displasia: tratar con IBP y repetir.",
   "ref": "ESGE 2023 · ACG 2022 · Sharma P et al. Gastroenterology 2006.", "calc": "barrett",
   "k": "seattle barrett biopsias cuadrantes praga", "svg": seattle()},
 'iee': {"id": "iee", "n": "Cromoendoscopia virtual (IEE) y con tinte: qué resalta cada una", "seg": "gen", "b": "b0",
   "que": "Modos de realce de imagen por fabricante y tinciones clásicas: principio, qué hacen visible y para qué se usan.",
   "h": ["Técnica", "Fabricante y principio", "Qué resalta", "Para qué sirve"],
   "r": [["NBI", "Olympus · filtro óptico de banda estrecha (415 y 540 nm, picos de absorción de la hemoglobina)", "Capilares superficiales en café, vasos submucosos en cian; patrón de superficie", "Caracterizar: NICE y JNET (colon), IPCL/JES (esófago escamoso), Barrett (BING), VS de Yao/MESDA-G (estómago). Detección de carcinoma escamoso"],
         ["TXI modo 1", "Olympus (EVIS X1) · procesamiento: textura + brillo + realce de color", "Diferencias sutiles de color y relieve; aclara zonas oscuras", "Detección: lesiones planas gástricas y colónicas, atrofia y metaplasia, gastritis por H. pylori, Barrett"],
         ["TXI modo 2", "Olympus · textura + brillo, sin realce de color", "Relieve con color cercano a la luz blanca", "Reemplazo de la luz blanca en la exploración de rutina"],
         ["RDI", "Olympus · tres longitudes (verde, ámbar, rojo)", "Vasos profundos y el punto de sangrado", "Hemostasia, disección submucosa (ESD), várices"],
         ["BLI", "Fujifilm · luz azul de banda estrecha (láser o LED)", "Equivalente a NBI: microvasculatura y superficie", "Caracterización con acercamiento; JNET se aplica igual que con NBI"],
         ["BLI-bright", "Fujifilm · BLI con más luz", "Microvasculatura a media distancia", "Detección y caracterización sin magnificación"],
         ["LCI", "Fujifilm · amplía las diferencias entre rojo y blanco", "Inflamación más roja; metaplasia intestinal lavanda; cáncer gástrico anaranjado sobre fondo violeta", "Detección: H. pylori activo (enrojecimiento difuso), metaplasia, neoplasia gástrica, adenomas; actividad en colitis ulcerosa"],
         ["FICE", "Fujifilm (procesadores antiguos) · reconstrucción espectral por software", "Contraste según el canal elegido", "Hoy desplazado por BLI y LCI"],
         ["i-scan 1 / 2 / 3", "Pentax · procesamiento (realce de superficie, contraste y tono)", "1: superficie; 2: superficie y vasos; 3: vasos", "1 para detectar; 2 y 3 para caracterizar en colon y Barrett"],
         ["i-scan OE", "Pentax · filtro óptico", "Equivalente a NBI", "Caracterización con acercamiento"],
         ["Lugol 1,5–3 %", "Tinte de reacción: el yodo se une al glucógeno del epitelio escamoso normal", "Displasia y carcinoma escamoso no se tiñen; «pink color sign» a los 2–3 min", "Tamizaje de carcinoma escamoso en alto riesgo y delimitar márgenes; evitar en alergia al yodo"],
         ["Ácido acético 1,5–2,5 %", "Tinte de reacción: blanqueamiento del epitelio", "La neoplasia pierde antes el blanco (pérdida focal)", "Barrett: dirigir biopsias (clasificación de Portsmouth)"],
         ["Índigo carmín 0,1–0,4 %", "Tinte de contraste: se deposita en surcos, no se absorbe", "Relieve, bordes y patrón de criptas", "Delimitar lesiones; vigilancia en EII cuando no hay IEE"],
         ["Azul de metileno 0,5–1 %", "Tinte absortivo: lo capta el epitelio intestinal", "Metaplasia intestinal y criptas", "Poco usado en vía alta; formulación oral MMX para detección de adenomas"],
         ["Cristal violeta 0,05 %", "Tinte absortivo: tiñe el borde de las criptas", "Patrón de criptas de Kudo (V<sub>I</sub> / V<sub>N</sub>) con magnificación", "Predecir invasión submucosa profunda antes de resecar"]],
   "uso": "Para buscar usa los modos brillantes que realzan color y textura (TXI-1, LCI, BLI-bright, i-scan 1); para decidir, acércate con banda estrecha (NBI, BLI, i-scan OE). En esófago escamoso de alto riesgo, Lugol sigue siendo el estándar.",
   "ojo": "Las clasificaciones de magnificación (JNET, VS de Yao, IPCL) se validaron con NBI y se trasladan a BLI, no a TXI ni a LCI. El nombre del modo depende del procesador: revisa cuáles tiene tu sala.",
   "ref": "Bisschops R et al. ESGE advanced imaging. Endoscopy 2019;51:1155-79 · ESGE UGI 2025 · MAPS III 2025 · ESGE 2023 (Barrett).",
   "k": "cromoendoscopia nbi txi bli lci rdi fice i-scan lugol índigo carmín ácido acético azul de metileno cristal violeta olympus fujifilm pentax", "svg": iee()},
}
lista = [c for c in d['clasif'] if c['id'] not in nuevos]
pos = {'mapa': 0}
out = []
for c in lista:
    if c['id'] == 'asa':
        out.append(nuevos['mapa'])
    out.append(c)
    if c['id'] == 'praga':
        out.append(nuevos['seattle'])
    if c['id'] == 'boston':
        out.append(nuevos['iee'])
    if c['id'] == 'olga':
        out.append(nuevos['sydney'])
d['clasif'] = out
P.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
print(len(out), [c['id'] for c in out if c.get('svg')])
