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

# ---------- 8. Los Ángeles ----------
def losangeles():
    import math
    g = []
    ERO = '#c0392b'
    grados = [('A', '≤ 5 mm, sin cruzar pliegues'), ('B', '> 5 mm, sin cruzar pliegues'),
              ('C', 'cruza pliegues, < 75 %'), ('D', '≥ 75 % de la circunferencia')]
    for i, (gr, txt) in enumerate(grados):
        x0 = 10 + i * 150; cx = x0 + 65; cy = 92; R = 50
        g.append(T(cx, 20, 'LA ' + gr, 15, 'middle', 700, 'var(--marino)'))
        g.append(T(cx, 36, txt, 9.5, 'middle', 600, 'var(--fg-2)'))
        # vista endoscópica: lumen con 8 pliegues radiales
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{R}' fill='#f2d4c9' stroke='var(--fg-3)' stroke-width='1.2'/>")
        g.append(f"<circle cx='{cx}' cy='{cy}' r='9' fill='#3b2a2a'/>")
        for k in range(8):
            a = k * math.pi / 4
            g.append(f"<line x1='{cx+11*math.cos(a):.1f}' y1='{cy+11*math.sin(a):.1f}' x2='{cx+R*math.cos(a):.1f}' y2='{cy+R*math.sin(a):.1f}' stroke='#e7b9a8' stroke-width='5' stroke-linecap='round'/>")
        def arco(a0, a1, r0=16, r1=R - 2):
            p = []
            n = 24
            for j in range(n + 1):
                a = a0 + (a1 - a0) * j / n
                p.append(f"{cx+r1*math.cos(a):.1f},{cy+r1*math.sin(a):.1f}")
            for j in range(n, -1, -1):
                a = a0 + (a1 - a0) * j / n
                p.append(f"{cx+r0*math.cos(a):.1f},{cy+r0*math.sin(a):.1f}")
            return f"<polygon points='{' '.join(p)}' fill='{ERO}' opacity='.85'/>"
        if gr == 'A':
            g.append(arco(-0.08, 0.08, 34, R - 3))
        elif gr == 'B':
            g.append(arco(-0.09, 0.09, 16, R - 2)); g.append(arco(math.pi * 0.98, math.pi * 1.02 + 0.1, 30, R - 3))
        elif gr == 'C':
            g.append(arco(-0.15, math.pi * 0.8, 20, R - 2))
        else:
            g.append(arco(-0.2, math.pi * 1.62, 14, R - 1))
        # tira desenrollada con regla de circunferencia
        y0 = 160; w = 130; h = 60
        g.append(f"<rect x='{x0}' y='{y0}' width='{w}' height='{h}' fill='#f2d4c9' stroke='var(--fg-3)'/>")
        for k in range(8):
            fx = x0 + 8 + k * 16.4
            g.append(f"<rect x='{fx-3:.1f}' y='{y0}' width='6' height='{h}' fill='#e7b9a8'/>")
        def tira(xa, xb, ya, yb):
            g.append(f"<rect x='{xa:.1f}' y='{ya}' width='{xb-xa:.1f}' height='{yb-ya}' rx='3' fill='{ERO}' opacity='.85'/>")
        if gr == 'A': tira(x0 + 5, x0 + 11, y0 + 38, y0 + 56)
        elif gr == 'B': tira(x0 + 5, x0 + 11, y0 + 10, y0 + 58); tira(x0 + 70, x0 + 76, y0 + 30, y0 + 58)
        elif gr == 'C': tira(x0 + 2, x0 + 52, y0 + 22, y0 + 58)
        else: tira(x0 + 2, x0 + 104, y0 + 12, y0 + 58)
        yb = y0 + h + 6
        g.append(f"<line x1='{x0}' y1='{yb}' x2='{x0+w}' y2='{yb}' stroke='var(--fg-3)'/>")
        for pc in (0, 25, 50, 75, 100):
            tx = x0 + w * pc / 100
            col = 'var(--rojo)' if pc == 75 else 'var(--fg-3)'
            g.append(f"<line x1='{tx}' y1='{yb-3}' x2='{tx}' y2='{yb+3}' stroke='{col}' stroke-width='{2 if pc==75 else 1}'/>")
            g.append(T(tx, yb + 14, f'{pc}', 8.5, 'middle', 700 if pc == 75 else 500, col))
        g.append(f"<line x1='{x0+w*0.75}' y1='{y0}' x2='{x0+w*0.75}' y2='{y0+h}' stroke='var(--rojo)' stroke-dasharray='3 3'/>")
    g.append(T(300, 152, 'Mucosa «desenrollada»: franjas = crestas de pliegues · regla = % de la circunferencia', 9.5, 'middle', 500, 'var(--fg-3)'))
    g.append(T(300, 260, 'Confluencia = la erosión pasa de la cresta de un pliegue a la del siguiente', 10, 'middle', 600, 'var(--fg-2)'))
    return f"<svg viewBox='0 0 600 270' role='img' aria-label='Clasificación de Los Ángeles: tamaño, confluencia y circunferencia' {F}>" + ''.join(g) + "</svg>"

# ---------- 9. Kudo ----------
def kudo():
    import random, math
    rnd = random.Random(7)
    g = []
    tiles = [('I', 'redondo', 'normal'), ('II', 'estrellado', 'hiperplásico'), ('II-O', 'abierto', 'serrada sésil'),
             ('IIIS', 'tubular pequeño', 'deprimida'), ('IIIL', 'tubular largo', 'adenoma'), ('IV', 'ramificado', 'adenoma velloso'),
             ('VI', 'irregular', 'alto grado / SM1'), ('VN', 'no estructural', 'SM profunda')]
    S = 120
    for i, (k, pat, hist) in enumerate(tiles):
        col = i % 4; row = i // 4
        x0 = 15 + col * 145; y0 = 12 + row * 178
        cid = f'kc{i}'
        g.append(f"<clipPath id='{cid}'><rect x='{x0}' y='{y0}' width='{S}' height='{S}' rx='10'/></clipPath>")
        bg = '#e9d6cf' if k not in ('VI', 'VN') else '#e4cfc8'
        g.append(f"<rect x='{x0}' y='{y0}' width='{S}' height='{S}' rx='10' fill='{bg}' stroke='var(--fg-3)'/>")
        p = [f"<g clip-path='url(#{cid})' fill='#6d4c8f'>"]
        if k == 'I':
            for a in range(6):
                for b in range(6):
                    p.append(f"<circle cx='{x0+12+b*20+(a%2)*10}' cy='{y0+12+a*20}' r='4'/>")
        elif k == 'II':
            for a in range(5):
                for b in range(5):
                    cx = x0 + 14 + b * 24 + (a % 2) * 12; cy = y0 + 14 + a * 24
                    pts = []
                    for j in range(10):
                        r = 8 if j % 2 == 0 else 3
                        an = j * math.pi / 5
                        pts.append(f"{cx+r*math.cos(an):.1f},{cy+r*math.sin(an):.1f}")
                    p.append(f"<polygon points='{' '.join(pts)}'/>")
        elif k == 'II-O':
            for a in range(4):
                for b in range(4):
                    cx = x0 + 18 + b * 29 + (a % 2) * 12; cy = y0 + 18 + a * 29
                    p.append(f"<ellipse cx='{cx}' cy='{cy}' rx='10' ry='9' fill='#6d4c8f'/><ellipse cx='{cx}' cy='{cy}' rx='5' ry='4' fill='#2b1f3a'/>")
        elif k == 'IIIS':
            for a in range(9):
                for b in range(9):
                    p.append(f"<circle cx='{x0+7+b*13.5+(a%2)*6}' cy='{y0+7+a*13.5}' r='2.4'/>")
        elif k == 'IIIL':
            for a in range(7):
                for b in range(3):
                    p.append(f"<rect x='{x0+6+b*40+(a%2)*18}' y='{y0+6+a*17}' width='30' height='6' rx='3'/>")
        elif k == 'IV':
            for a in range(6):
                y = y0 + 10 + a * 20
                d = f"M{x0-5} {y} " + ' '.join(f"q 10 {-12 if j%2 else 12} 20 0" for j in range(7))
                p.append(f"<path d='{d}' fill='none' stroke='#6d4c8f' stroke-width='5' stroke-linecap='round'/>")
                p.append(f"<path d='M{x0+30+a*7} {y} l 6 9 M{x0+80-a*5} {y} l -5 9' stroke='#6d4c8f' stroke-width='4' stroke-linecap='round'/>")
        elif k == 'VI':
            for _ in range(34):
                cx = x0 + rnd.uniform(6, S - 6); cy = y0 + rnd.uniform(6, S - 6)
                t = rnd.random()
                if t < .4: p.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{rnd.uniform(1.5,5):.1f}'/>")
                elif t < .8: p.append(f"<rect x='{cx:.1f}' y='{cy:.1f}' width='{rnd.uniform(6,22):.1f}' height='{rnd.uniform(2,6):.1f}' rx='2' transform='rotate({rnd.uniform(0,180):.0f} {cx:.1f} {cy:.1f})'/>")
                else: p.append(f"<path d='M{cx:.1f} {cy:.1f} q {rnd.uniform(-10,10):.1f} {rnd.uniform(-10,10):.1f} {rnd.uniform(-14,14):.1f} {rnd.uniform(-14,14):.1f}' fill='none' stroke='#6d4c8f' stroke-width='3'/>")
        elif k == 'VN':
            for _ in range(7):
                cx = x0 + rnd.uniform(10, S - 10); cy = y0 + rnd.uniform(10, S - 10)
                p.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{rnd.uniform(1,2.5):.1f}' opacity='.6'/>")
            p.append(f"<ellipse cx='{x0+60}' cy='{y0+62}' rx='34' ry='26' fill='#d9c2bb'/>")
        p.append('</g>')
        g.extend(p)
        g.append(T(x0 + S / 2, y0 + S + 18, k, 13, 'middle', 700, 'var(--marino)'))
        g.append(T(x0 + S / 2, y0 + S + 32, pat + ' · ' + hist, 9.5, 'middle', 500, 'var(--fg-2)'))
    g.append(T(300, 368, 'Tipo I–II y II-O: no neoplásico o serrado · III–IV: adenoma · V: sospecha de cáncer (VN = no resecar endoscópicamente)', 9.5, 'middle', 600, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 378' role='img' aria-label='Patrones de criptas de Kudo' {F}>" + ''.join(g) + "</svg>"

# ---------- 10. JNET (vasos y superficie) ----------
def jnet():
    import random
    rnd = random.Random(3)
    g = []
    tipos = [('1', 'Hiperplásico / SSL', 'Vasos invisibles; puntos oscuros o blancos regulares'),
             ('2A', 'Bajo grado', 'Vasos de calibre y distribución regulares; superficie regular'),
             ('2B', 'Alto grado / SM superficial', 'Calibre y distribución variables; superficie irregular'),
             ('3', 'SM profunda', 'Áreas avasculares, vasos gruesos interrumpidos; superficie amorfa')]
    S = 122
    for i, (k, h, d) in enumerate(tipos):
        x0 = 12 + i * 148; y0 = 14
        cid = f'jc{i}'
        g.append(f"<clipPath id='{cid}'><rect x='{x0}' y='{y0}' width='{S}' height='{S}' rx='10'/></clipPath>")
        g.append(f"<rect x='{x0}' y='{y0}' width='{S}' height='{S}' rx='10' fill='#c9b48a' stroke='var(--fg-3)'/>")
        p = [f"<g clip-path='url(#{cid})'>"]
        if k == '1':
            for a in range(6):
                for b in range(6):
                    p.append(f"<circle cx='{x0+12+b*20+(a%2)*10}' cy='{y0+12+a*20}' r='4' fill='#5a4a35'/>")
        elif k == '2A':
            for a in range(4):
                for b in range(3):
                    xx = x0 + 6 + b * 40 + (a % 2) * 18; yy = y0 + 8 + a * 30
                    p.append(f"<rect x='{xx}' y='{yy}' width='30' height='14' rx='7' fill='#efe6cf' stroke='#7a3b1e' stroke-width='2.2'/>")
        elif k == '2B':
            for _ in range(14):
                xx = x0 + rnd.uniform(0, S - 20); yy = y0 + rnd.uniform(0, S - 14)
                w = rnd.uniform(14, 34); hh = rnd.uniform(8, 18)
                p.append(f"<rect x='{xx:.1f}' y='{yy:.1f}' width='{w:.1f}' height='{hh:.1f}' rx='5' fill='#efe6cf' stroke='#7a3b1e' stroke-width='{rnd.uniform(1.2,3.5):.1f}' transform='rotate({rnd.uniform(-30,30):.0f} {xx:.1f} {yy:.1f})'/>")
        else:
            p.append(f"<ellipse cx='{x0+64}' cy='{y0+60}' rx='38' ry='30' fill='#e3d6b6'/>")
            for _ in range(6):
                xx = x0 + rnd.uniform(5, S - 5); yy = y0 + rnd.uniform(5, S - 5)
                p.append(f"<path d='M{xx:.1f} {yy:.1f} q {rnd.uniform(-14,14):.1f} {rnd.uniform(-14,14):.1f} {rnd.uniform(-22,22):.1f} {rnd.uniform(-22,22):.1f}' fill='none' stroke='#6e2a12' stroke-width='4.5' stroke-linecap='round'/>")
        p.append('</g>')
        g.extend(p)
        g.append(T(x0 + S / 2, y0 + S + 20, 'JNET ' + k, 13, 'middle', 700, 'var(--marino)'))
        g.append(T(x0 + S / 2, y0 + S + 34, h, 9.5, 'middle', 700, 'var(--fg-2)'))
        words = d.split(' '); line = ''; yy = y0 + S + 48
        for w in words:
            if len(line + ' ' + w) > 27:
                g.append(T(x0 + S / 2, yy, line.strip(), 8.8, 'middle', 500, 'var(--fg-3)')); yy += 12; line = ''
            line += ' ' + w
        g.append(T(x0 + S / 2, yy, line.strip(), 8.8, 'middle', 500, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 220' role='img' aria-label='JNET: patrón vascular y de superficie' {F}>" + ''.join(g) + "</svg>"

# ---------- 11. Forrest ----------
def forrest():
    import math
    g = []
    tipos = [('Ia', 'Chorro', '≈ 55 %', 'Tratar', 'var(--rojo)'), ('Ib', 'Napa', '≈ 55 %', 'Tratar', 'var(--rojo)'),
             ('IIa', 'Vaso visible', '≈ 43 %', 'Tratar', 'var(--rojo)'), ('IIb', 'Coágulo adherido', '≈ 22 %', 'Remover y tratar', 'var(--acento)'),
             ('IIc', 'Mancha plana', '≈ 10 %', 'Solo IBP', '#2f7d5b'), ('III', 'Fondo limpio', '≈ 5 %', 'Solo IBP', '#2f7d5b')]
    for i, (k, d, rr, tx, col) in enumerate(tipos):
        cx = 52 + i * 99; cy = 78
        g.append(T(cx, 18, 'Forrest ' + k, 13, 'middle', 700, 'var(--marino)'))
        g.append(f"<circle cx='{cx}' cy='{cy}' r='44' fill='#e9b7a6' stroke='var(--fg-3)'/>")
        g.append(f"<ellipse cx='{cx}' cy='{cy}' rx='28' ry='24' fill='#f6f0dc' stroke='#c98d7a' stroke-width='5'/>")
        if k == 'Ia':
            for a in (-0.5, -0.1, 0.3):
                g.append(f"<path d='M{cx} {cy} q {10*math.sin(a):.1f} -18 {22*math.sin(a)+3:.1f} -34' fill='none' stroke='#b3121b' stroke-width='3.2' stroke-linecap='round'/>")
            g.append(f"<circle cx='{cx}' cy='{cy}' r='5' fill='#b3121b'/>")
        elif k == 'Ib':
            g.append(f"<circle cx='{cx}' cy='{cy-2}' r='4' fill='#b3121b'/>")
            g.append(f"<path d='M{cx-4} {cy} C{cx-8} {cy+14} {cx+8} {cy+14} {cx+6} {cy+28} L{cx-6} {cy+30} C{cx-10} {cy+16} {cx-12} {cy+10} {cx-4} {cy} Z' fill='#b3121b' opacity='.85'/>")
        elif k == 'IIa':
            g.append(f"<circle cx='{cx}' cy='{cy}' r='7' fill='#7b1f3a'/><circle cx='{cx-2}' cy='{cy-2}' r='2.4' fill='#f4c6c6'/>")
        elif k == 'IIb':
            g.append(f"<path d='M{cx-16} {cy+6} C{cx-20} {cy-14} {cx+4} {cy-22} {cx+16} {cy-8} C{cx+24} {cy+4} {cx+8} {cy+18} {cx-4} {cy+16} Z' fill='#5b1015'/>")
            g.append(f"<path d='M{cx-8} {cy-6} q 6 -6 12 -2' fill='none' stroke='#9b3a3f' stroke-width='2'/>")
        elif k == 'IIc':
            for dx, dy, r in ((-6, -3, 4), (5, 4, 3.4), (2, -8, 2.6), (-3, 8, 2.4)):
                g.append(f"<circle cx='{cx+dx}' cy='{cy+dy}' r='{r}' fill='#4a2c2a' opacity='.8'/>")
        g.append(f"<rect x='{cx-44}' y='{cy+54}' width='88' height='20' rx='10' fill='{col}'/>")
        g.append(T(cx, cy + 68, tx, 10, 'middle', 700, 'var(--panel)'))
        g.append(T(cx, cy + 92, d, 10, 'middle', 600, 'var(--fg-2)'))
        g.append(T(cx, cy + 106, 'resangrado ' + rr, 9, 'middle', 500, 'var(--fg-3)'))
    # barra de riesgo
    g.append("<defs><linearGradient id='frg' x1='0' x2='1'><stop offset='0' stop-color='#b3121b'/><stop offset='.55' stop-color='#b7791f'/><stop offset='1' stop-color='#2f7d5b'/></linearGradient></defs>")
    g.append("<rect x='10' y='206' width='580' height='8' rx='4' fill='url(#frg)'/>")
    g.append(T(10, 230, 'Alto riesgo: hemostasia endoscópica', 9.5, 'start', 600, 'var(--fg-2)'))
    g.append(T(590, 230, 'Bajo riesgo: alta precoz con IBP oral', 9.5, 'end', 600, 'var(--fg-2)'))
    return f"<svg viewBox='0 0 600 240' role='img' aria-label='Forrest: estigmas de hemorragia en la úlcera' {F}>" + ''.join(g) + "</svg>"

# ---------- 12. Hill ----------
def hill():
    import math
    g = []
    tipos = [('I', 'Pliegue que abraza; al endoscopio'), ('II', 'Pliegue menor; se abre al respirar'),
             ('III', 'Sin pliegue; hiato abierto'), ('IV', 'Hiato amplio y hernia hiatal')]
    for i, (k, d) in enumerate(tipos):
        cx = 75 + i * 150; cy = 92; R = 58
        g.append(T(cx, 18, 'Hill ' + k, 14, 'middle', 700, 'var(--marino)'))
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{R}' fill='#f0c9b8' stroke='var(--fg-3)'/>")
        # pliegues gástricos radiales
        for a in range(10):
            an = a * math.pi / 5 + .3
            g.append(f"<path d='M{cx+28*math.cos(an):.1f} {cy+28*math.sin(an):.1f} L{cx+(R-4)*math.cos(an):.1f} {cy+(R-4)*math.sin(an):.1f}' stroke='#e3a993' stroke-width='5' stroke-linecap='round'/>")
        sx, sy = cx, cy - 6
        if k == 'I':
            g.append(f"<path d='M{sx-26} {sy+4} A 26 24 0 1 1 {sx+26} {sy+4}' fill='none' stroke='#d98c73' stroke-width='11' stroke-linecap='round'/>")
        elif k == 'II':
            g.append(f"<path d='M{sx-22} {sy-8} A 24 22 0 0 1 {sx+22} {sy-8}' fill='none' stroke='#d98c73' stroke-width='7' stroke-linecap='round'/>")
            g.append(f"<path d='M{sx-19} {sy+10} A 19 13 0 0 0 {sx+19} {sy+10}' fill='#3b2a2a' opacity='.55'/>")
        elif k == 'III':
            g.append(f"<ellipse cx='{sx}' cy='{sy+4}' rx='27' ry='24' fill='#3b2a2a' opacity='.8'/>")
        else:
            g.append(f"<ellipse cx='{sx}' cy='{sy}' rx='40' ry='36' fill='#3b2a2a' opacity='.85'/>")
            for a in range(6):
                an = a * math.pi / 3
                g.append(f"<path d='M{sx+14*math.cos(an):.1f} {sy+14*math.sin(an):.1f} L{sx+32*math.cos(an):.1f} {sy+30*math.sin(an):.1f}' stroke='#a8695a' stroke-width='3' stroke-linecap='round'/>")
            g.append(T(sx, sy + 28, 'saco herniario', 8.5, 'middle', 600, '#f3dcd2'))
        # endoscopio
        g.append(f"<circle cx='{sx}' cy='{sy}' r='13' fill='#2a2a33' stroke='#55556a' stroke-width='2'/><circle cx='{sx-4}' cy='{sy-3}' r='3' fill='#8b8ba8'/>")
        _w = d.split('; ') if '; ' in d else [d]
        for _j, _l in enumerate(_w):
            g.append(T(cx, cy + R + 18 + _j * 13, _l, 9.5, 'middle', 600, 'var(--fg-2)'))
        lab, colr = (('competente', '#2f7d5b') if k in ('I', 'II') else ('incompetente', 'var(--rojo)'))
        g.append(f"<rect x='{cx-42}' y='{cy+R+36}' width='84' height='18' rx='9' fill='{colr}'/>")
        g.append(T(cx, cy + R + 49, lab, 9.5, 'middle', 700, 'var(--panel)'))
    g.append(T(300, 244, 'Vista en retroflexión, 2–3 cm bajo la unión: el círculo oscuro central es el endoscopio', 9.5, 'middle', 500, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 254' role='img' aria-label='Hill: válvula gastroesofágica en retroflexión' {F}>" + ''.join(g) + "</svg>"

# ---------- 13. NICE ----------
def nice():
    import random
    rnd = random.Random(5)
    g = []
    tipos = [('NICE 1', 'Hiperplásico · SSL', '#d9cba8', ['Color igual o más claro', 'Vasos ausentes o finos', 'Puntos uniformes']),
             ('NICE 2', 'Adenoma', '#a8794e', ['Más café', 'Vasos café rodean lo blanco', 'Oval, tubular, ramificada']),
             ('NICE 3', 'Invasión profunda', '#6e4126', ['Café oscuro, áreas blancas', 'Vasos interrumpidos', 'Amorfa o ausente'])]
    S = 150
    for i, (k, h, bg, rows) in enumerate(tipos):
        x0 = 22 + i * 196; y0 = 12
        cid = f'nc{i}'
        g.append(f"<clipPath id='{cid}'><rect x='{x0}' y='{y0}' width='{S}' height='{S}' rx='12'/></clipPath>")
        g.append(f"<rect x='{x0}' y='{y0}' width='{S}' height='{S}' rx='12' fill='{bg}' stroke='var(--fg-3)'/>")
        p = [f"<g clip-path='url(#{cid})'>"]
        if i == 0:
            for a in range(7):
                for b in range(7):
                    p.append(f"<circle cx='{x0+12+b*22+(a%2)*11}' cy='{y0+12+a*22}' r='3.2' fill='#f7f1e1'/>")
            p.append(f"<path d='M{x0+10} {y0+120} q 40 -18 80 -6 t 70 -10' fill='none' stroke='#9c6f4c' stroke-width='1' opacity='.6'/>")
        elif i == 1:
            for a in range(5):
                for b in range(4):
                    xx = x0 + 6 + b * 40 + (a % 2) * 18; yy = y0 + 10 + a * 29
                    p.append(f"<rect x='{xx}' y='{yy}' width='30' height='15' rx='7.5' fill='#f1e7cf' stroke='#5a2a14' stroke-width='2.6'/>")
        else:
            p.append(f"<path d='M{x0+30} {y0+40} C{x0+70} {y0+20} {x0+120} {y0+50} {x0+110} {y0+90} C{x0+100} {y0+130} {x0+40} {y0+120} {x0+35} {y0+85} Z' fill='#e6d6bc' opacity='.85'/>")
            for _ in range(9):
                xx = x0 + rnd.uniform(5, S - 5); yy = y0 + rnd.uniform(5, S - 5)
                p.append(f"<path d='M{xx:.1f} {yy:.1f} q {rnd.uniform(-12,12):.1f} {rnd.uniform(-12,12):.1f} {rnd.uniform(-20,20):.1f} {rnd.uniform(-20,20):.1f}' fill='none' stroke='#2e140a' stroke-width='{rnd.uniform(3,5.5):.1f}' stroke-linecap='round'/>")
        p.append('</g>')
        g.extend(p)
        cx = x0 + S / 2
        g.append(T(cx, y0 + S + 22, k, 14, 'middle', 700, 'var(--marino)'))
        g.append(T(cx, y0 + S + 38, h, 10.5, 'middle', 700, 'var(--fg-2)'))
        for j, r in enumerate(rows):
            g.append(T(cx, y0 + S + 56 + j * 14, r, 9.5, 'middle', 500, 'var(--fg-3)'))
    g.append(T(14, 112, '', 9))
    return f"<svg viewBox='0 0 600 262' role='img' aria-label='NICE: color, vasos y superficie con NBI' {F}>" + ''.join(g) + "</svg>"

# ---------- 14. Haggitt y Kikuchi ----------
def haggitt():
    g = []
    MUC, SM, MP = '#e9b7a6', '#f3e6c8', '#c58e78'
    # --- pediculado ---
    g.append(T(150, 18, 'Pediculado: Haggitt', 13, 'middle', 700, 'var(--marino)'))
    base = 236
    g.append(f"<rect x='20' y='{base}' width='260' height='14' fill='{SM}' stroke='var(--fg-3)' stroke-width='.8'/>")
    g.append(f"<rect x='20' y='{base+14}' width='260' height='14' fill='{MP}' stroke='var(--fg-3)' stroke-width='.8'/>")
    g.append(f"<rect x='20' y='{base-8}' width='260' height='8' fill='{MUC}'/>")
    # tallo + cabeza (submucosa dentro)
    g.append(f"<path d='M132 {base-8} L136 120 L164 120 L168 {base-8} Z' fill='{MUC}'/>")
    g.append(f"<path d='M140 {base} L142 120 L158 120 L160 {base} Z' fill='{SM}'/>")
    g.append("<ellipse cx='150' cy='80' rx='62' ry='50' fill='#d9806a' stroke='var(--fg-3)'/>")
    g.append(f"<path d='M120 104 C125 80 175 80 180 104 L158 122 L142 122 Z' fill='{SM}'/>")
    niveles = [(0, 46, 'Intramucoso (no invasor)'), (1, 92, 'Cabeza'), (2, 120, 'Cuello'), (3, 175, 'Tallo'), (4, base + 7, 'Submucosa (pared)')]
    for n, y, s in niveles:
        col = 'var(--rojo)' if n == 4 else 'var(--marino)'
        g.append(f"<line x1='86' y1='{y}' x2='214' y2='{y}' stroke='{col}' stroke-dasharray='4 3' stroke-width='1.4'/>")
        g.append(f"<circle cx='224' cy='{y}' r='9' fill='{col}'/>")
        g.append(T(224, y + 4, str(n), 10, 'middle', 700, 'var(--panel)'))
        g.append(T(238, y + 4, s, 9.5, 'start', 600, 'var(--fg-2)'))
    g.append(T(150, 286, 'Niveles 1–3: bajo riesgo si el resto es favorable', 9.5, 'middle', 600, 'var(--fg-3)'))
    # --- sésil ---
    g.append(T(470, 18, 'Sésil: Kikuchi', 13, 'middle', 700, 'var(--marino)'))
    x0, x1 = 360, 590
    g.append(f"<path d='M{x0} 120 L400 120 C410 70 530 70 540 120 L{x1} 120 L{x1} 132 L{x0} 132 Z' fill='{MUC}' stroke='var(--fg-3)' stroke-width='.8'/>")
    g.append(f"<path d='M420 112 C440 86 500 86 520 112 Z' fill='#d9806a'/>")
    yb = 132; th = 34
    for j, (lab, col) in enumerate((('sm1', '#f6ecd4'), ('sm2', '#efdcb4'), ('sm3', '#e6cc96'))):
        g.append(f"<rect x='{x0}' y='{yb+j*th}' width='{x1-x0}' height='{th}' fill='{col}' stroke='var(--fg-3)' stroke-width='.6'/>")
        g.append(T(x1 - 8, yb + j * th + 21, lab, 11, 'end', 700, 'var(--marino)'))
    g.append(f"<rect x='{x0}' y='{yb+3*th}' width='{x1-x0}' height='24' fill='{MP}' stroke='var(--fg-3)' stroke-width='.6'/>")
    g.append(T(x0 + 8, yb + 3 * th + 16, 'muscular propia', 9.5, 'start', 600, 'var(--panel)'))
    g.append(T(x0 + 8, yb + 21, 'submucosa', 9.5, 'start', 500, 'var(--fg-3)'))
    # regla 1000 µm desde la muscular de la mucosa
    g.append(f"<line x1='470' y1='{yb}' x2='470' y2='{yb+30}' stroke='var(--rojo)' stroke-width='2'/>")
    g.append(f"<path d='M465 {yb+30} L475 {yb+30}' stroke='var(--rojo)' stroke-width='2'/>")
    g.append(T(478, yb + 27, '1.000 µm', 9.5, 'start', 700, 'var(--rojo)'))
    g.append(T(475, 280, 'sm1 o &lt; 1.000 µm: posible curación endoscópica', 9.5, 'middle', 600, 'var(--fg-3)'))
    g.append(T(475, 294, 'sm2–sm3: cirugía', 9.5, 'middle', 600, 'var(--fg-3)'))
    g.append("<line x1='320' y1='30' x2='320' y2='270' stroke='var(--line)'/>")
    return f"<svg viewBox='0 0 600 302' role='img' aria-label='Haggitt y Kikuchi: nivel de invasión del pólipo maligno' {F}>" + ''.join(g) + "</svg>"

# ---------- 15. Mayo endoscópico ----------
def mayo():
    import random
    rnd = random.Random(11)
    g = []
    tipos = [('0', 'Normal o inactiva', '#f2c4b4', 'Patrón vascular visible'),
             ('1', 'Leve', '#ea9c8a', 'Eritema, menos vasos, friabilidad leve'),
             ('2', 'Moderada', '#dc6f5d', 'Sin vasos, friable, erosiones'),
             ('3', 'Grave', '#c4473b', 'Sangrado espontáneo, úlceras')]
    S = 128
    for i, (k, h, bg, d) in enumerate(tipos):
        x0 = 12 + i * 148; y0 = 12
        cid = f'mc{i}'
        g.append(f"<clipPath id='{cid}'><rect x='{x0}' y='{y0}' width='{S}' height='{S}' rx='12'/></clipPath>")
        g.append(f"<rect x='{x0}' y='{y0}' width='{S}' height='{S}' rx='12' fill='{bg}' stroke='var(--fg-3)'/>")
        p = [f"<g clip-path='url(#{cid})'>"]
        nv = (9, 4, 0, 0)[i]
        for _ in range(nv):
            xx = x0 + rnd.uniform(0, S); yy = y0 + rnd.uniform(0, S)
            p.append(f"<path d='M{xx:.1f} {yy:.1f} q {rnd.uniform(10,25):.1f} {rnd.uniform(-15,15):.1f} {rnd.uniform(30,55):.1f} {rnd.uniform(-10,10):.1f} m -20 0 q 8 8 6 22' fill='none' stroke='#a33a4a' stroke-width='{1.8 if i==0 else 1.1}' opacity='{.8 if i==0 else .45}'/>")
        if i >= 1:
            for _ in range((0, 25, 35, 30)[i]):
                p.append(f"<circle cx='{x0+rnd.uniform(0,S):.1f}' cy='{y0+rnd.uniform(0,S):.1f}' r='{rnd.uniform(1,2.4):.1f}' fill='#b0303a' opacity='.5'/>")
        if i == 2:
            for _ in range(7):
                p.append(f"<ellipse cx='{x0+rnd.uniform(12,S-12):.1f}' cy='{y0+rnd.uniform(12,S-12):.1f}' rx='{rnd.uniform(3,6):.1f}' ry='{rnd.uniform(2,4):.1f}' fill='#f7eedc' stroke='#b0303a' stroke-width='1'/>")
        if i == 3:
            for cx, cy, rx, ry in ((40, 44, 20, 13), (92, 82, 16, 22), (48, 100, 14, 9)):
                p.append(f"<ellipse cx='{x0+cx}' cy='{y0+cy}' rx='{rx}' ry='{ry}' fill='#f3ead2' stroke='#8e1f24' stroke-width='2.5'/>")
            p.append(f"<path d='M{x0+70} {y0+20} C{x0+66} {y0+40} {x0+80} {y0+56} {x0+72} {y0+76} L{x0+82} {y0+76} C{x0+88} {y0+56} {x0+78} {y0+40} {x0+80} {y0+20} Z' fill='#8e0f16'/>")
        p.append('</g>')
        g.extend(p)
        cx = x0 + S / 2
        g.append(T(cx, y0 + S + 22, 'Mayo ' + k, 14, 'middle', 700, 'var(--marino)'))
        g.append(T(cx, y0 + S + 37, h, 10, 'middle', 700, 'var(--fg-2)'))
        g.append(T(cx, y0 + S + 51, d, 8.8, 'middle', 500, 'var(--fg-3)'))
    g.append(f"<rect x='12' y='212' width='276' height='18' rx='9' fill='#2f7d5b'/>")
    g.append(T(150, 225, 'Meta terapéutica: Mayo 0 (≤ 1 aceptable)', 9.5, 'middle', 700, 'var(--panel)'))
    g.append(T(306, 225, 'Mayo modificado (FDA): toda friabilidad = Mayo 2', 9, 'start', 600, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 240' role='img' aria-label='Mayo endoscópico: actividad de la colitis ulcerosa' {F}>" + ''.join(g) + "</svg>"

# ---------- 16. Boston ----------
def boston():
    import random
    rnd = random.Random(21)
    g = []
    tipos = [('0', 'Heces sólidas no removibles'), ('1', 'Parte de la mucosa oculta'),
             ('2', 'Restos menores'), ('3', 'Toda la mucosa visible')]
    S = 128
    for i, (k, d) in enumerate(tipos):
        x0 = 12 + i * 148; y0 = 12; cx = x0 + S / 2; cy = y0 + S / 2
        cid = f'bc{i}'
        g.append(f"<clipPath id='{cid}'><circle cx='{cx}' cy='{cy}' r='{S/2}'/></clipPath>")
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{S/2}' fill='#f0c2ae' stroke='var(--fg-3)'/>")
        p = [f"<g clip-path='url(#{cid})'>"]
        # haustras (anillos)
        for r in (52, 38, 24):
            p.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='#d99c86' stroke-width='5'/>")
        p.append(f"<circle cx='{cx}' cy='{cy}' r='11' fill='#4a2f2a'/>")
        if i == 0:
            p.append(f"<path d='M{x0-5} {y0+30} C{x0+40} {y0+10} {x0+90} {y0+30} {x0+S+5} {y0+20} L{x0+S+5} {y0+S+5} L{x0-5} {y0+S+5} Z' fill='#7a5528'/>")
            for _ in range(10):
                p.append(f"<circle cx='{x0+rnd.uniform(0,S):.1f}' cy='{y0+rnd.uniform(35,S):.1f}' r='{rnd.uniform(4,9):.1f}' fill='#5e3f1b'/>")
        elif i == 1:
            p.append(f"<path d='M{x0-5} {y0+70} C{x0+30} {y0+60} {x0+60} {y0+90} {x0+S+5} {y0+76} L{x0+S+5} {y0+S+5} L{x0-5} {y0+S+5} Z' fill='#a9883d' opacity='.85'/>")
            for _ in range(6):
                p.append(f"<ellipse cx='{x0+rnd.uniform(10,S-10):.1f}' cy='{y0+rnd.uniform(10,60):.1f}' rx='{rnd.uniform(5,10):.1f}' ry='{rnd.uniform(3,6):.1f}' fill='#8a6a2a' opacity='.8'/>")
        elif i == 2:
            for _ in range(5):
                p.append(f"<circle cx='{x0+rnd.uniform(15,S-15):.1f}' cy='{y0+rnd.uniform(15,S-15):.1f}' r='{rnd.uniform(1.5,3):.1f}' fill='#8a6a2a'/>")
            p.append(f"<path d='M{x0+20} {y0+108} q 20 6 40 0' fill='none' stroke='#c9b46a' stroke-width='4' opacity='.7'/>")
        p.append('</g>')
        g.extend(p)
        col = 'var(--rojo)' if i < 2 else '#2f7d5b'
        g.append(f"<circle cx='{x0+S-10}' cy='{y0+12}' r='15' fill='{col}' stroke='var(--panel)' stroke-width='2'/>")
        g.append(T(x0 + S - 10, y0 + 17, k, 14, 'middle', 700, 'var(--panel)'))
        g.append(T(cx, y0 + S + 20, d, 9.5, 'middle', 600, 'var(--fg-2)'))
    # regla total
    y = 182
    segs = [('Derecho', 'D'), ('Transverso', 'T'), ('Izquierdo', 'I')]
    for j, (s, a) in enumerate(segs):
        x = 70 + j * 140
        g.append(f"<rect x='{x}' y='{y}' width='120' height='30' rx='8' fill='var(--panel-2)' stroke='var(--line-2)'/>")
        g.append(T(x + 60, y + 19, f'{s} ≥ 2', 11, 'middle', 700, 'var(--marino)'))
        g.append(T(x + 130, y + 20, '+' if j < 2 else '=', 14, 'middle', 700, 'var(--fg-3)'))
    g.append(f"<rect x='490' y='{y}' width='100' height='30' rx='8' fill='#2f7d5b'/>")
    g.append(T(540, y + 19, 'Total ≥ 6', 11, 'middle', 700, 'var(--panel)'))
    g.append(T(300, y + 48, 'Adecuada solo si cada segmento ≥ 2; un segmento en 0–1 obliga a repetir aunque el total sea ≥ 6', 9.5, 'middle', 600, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 240' role='img' aria-label='Boston: limpieza por segmento' {F}>" + ''.join(g) + "</svg>"

# ---------- aplicar ----------
segs = d['segmentos']
if not any(s[0] == 'pan' for s in segs):
    segs.insert(0, ['pan', 'Panorama anatómico'])
idx = {c['id']: c for c in d['clasif']}
idx['kimura']['svg'] = kimura()
idx['lst']['svg'] = lst()
idx['la']['svg'] = losangeles()
idx['kudo']['svg'] = kudo()
idx['jnet']['svg'] = jnet()
for _f in (forrest, hill, nice, haggitt, mayo, boston):
    idx[_f.__name__]['svg'] = _f()
if not any(r[0]=='II-O' for r in idx['kudo']['r']):
    idx['kudo']['r'].insert(2, ['II-O', 'Abierto: criptas redondas dilatadas con moco', 'Lesión serrada sésil'])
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
