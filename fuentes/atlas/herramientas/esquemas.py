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

# ---------- 17. Zargar ----------
def zargar():
    import math, random
    rnd = random.Random(4)
    g = []
    tipos = [('0', 'Normal', '#2f7d5b'), ('1', 'Edema, hiperemia', '#2f7d5b'), ('2a', 'Erosiones, úlceras superficiales', '#8a8a2a'),
             ('2b', 'Úlceras profundas o circunferenciales', '#b7791f'), ('3a', 'Necrosis focal', '#b35a1f'),
             ('3b', 'Necrosis extensa', 'var(--rojo)'), ('4', 'Perforación', '#6e0f14')]
    pron = ['', '', 'estenosis rara', 'estenosis ≈ 70 %', 'estenosis frecuente', 'mortalidad alta', 'cirugía']
    for i, (k, d, col) in enumerate(tipos):
        cx = 44 + i * 85; cy = 70; R = 36
        g.append(T(cx, 18, k, 15, 'middle', 700, 'var(--marino)'))
        bg = '#f2c9ba' if i == 0 else '#e48f7c'
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{R}' fill='{bg}' stroke='var(--fg-3)'/>")
        for a in range(6):
            an = a * math.pi / 3
            g.append(f"<line x1='{cx+9*math.cos(an):.1f}' y1='{cy+9*math.sin(an):.1f}' x2='{cx+(R-3)*math.cos(an):.1f}' y2='{cy+(R-3)*math.sin(an):.1f}' stroke='{'#e7b9a8' if i==0 else '#d36d5b'}' stroke-width='4' stroke-linecap='round'/>")
        if i == 2:
            for _ in range(5):
                an = rnd.uniform(0, 6.28); r = rnd.uniform(14, 28)
                g.append(f"<ellipse cx='{cx+r*math.cos(an):.1f}' cy='{cy+r*math.sin(an):.1f}' rx='4' ry='2.6' fill='#f7eedc' stroke='#b0303a' stroke-width='.8'/>")
        if i == 3:
            g.append(f"<circle cx='{cx}' cy='{cy}' r='22' fill='none' stroke='#f3ead2' stroke-width='9'/><circle cx='{cx}' cy='{cy}' r='22' fill='none' stroke='#b0303a' stroke-width='1' stroke-dasharray='3 3'/>")
        if i == 4:
            g.append(f"<path d='M{cx+6} {cy-26} q 18 4 20 18 q -2 12 -16 10 q -10 -12 -4 -28 Z' fill='#3d3a3a'/>")
        if i == 5:
            g.append(f"<circle cx='{cx}' cy='{cy}' r='{R-2}' fill='#3d3a3a' opacity='.88'/>")
            g.append(f"<path d='M{cx-30} {cy+12} q 12 -8 22 2' stroke='#e48f7c' stroke-width='4' fill='none'/>")
        if i == 6:
            g.append(f"<circle cx='{cx}' cy='{cy}' r='{R-2}' fill='#3d3a3a' opacity='.88'/>")
            g.append(f"<path d='M{cx+8} {cy-14} l 14 -6 l -4 14 l 12 4 l -18 8 Z' fill='#0d0d10' stroke='#f3ead2' stroke-width='1.5'/>")
        g.append(f"<circle cx='{cx}' cy='{cy}' r='7' fill='#2e1f1f'/>")
        words = d.split(' '); line = ''; yy = cy + R + 18
        for w in words:
            if len(line + ' ' + w) > 15:
                g.append(T(cx, yy, line.strip(), 9, 'middle', 600, 'var(--fg-2)')); yy += 11; line = ''
            line += ' ' + w
        g.append(T(cx, yy, line.strip(), 9, 'middle', 600, 'var(--fg-2)'))
        g.append(f"<rect x='{cx-40}' y='170' width='80' height='6' rx='3' fill='{col}'/>")
        if pron[i]: g.append(T(cx, 190, pron[i], 8.8, 'middle', 600, 'var(--fg-3)'))
    g.append(T(44, 190, 'sin secuelas', 8.8, 'start', 600, 'var(--fg-3)'))
    g.append(T(300, 216, 'EDA entre 12 y 48 h · 0–2a: alimentación precoz · ≥ 2b: estenosis probable, vigilar · 3b–4: evaluar cirugía', 9.5, 'middle', 600, 'var(--fg-2)'))
    return f"<svg viewBox='0 0 600 226' role='img' aria-label='Zargar: lesión por cáusticos' {F}>" + ''.join(g) + "</svg>"

# ---------- 18. Sakita-Miwa ----------
def sakita():
    import math
    g = []
    et = [('A1', 'Fibrina gruesa, borde edematoso'), ('A2', 'Borde definido, menos edema'),
          ('H1', 'Epitelio rojo; fibrina menor'), ('H2', 'Casi cubierta'),
          ('S1', 'Cicatriz roja'), ('S2', 'Cicatriz blanca')]
    fases = [('Activa (A)', 'var(--rojo)', 0), ('Cicatrización (H)', '#b7791f', 2), ('Cicatriz (S)', '#2f7d5b', 4)]
    for nombre, col, j in fases:
        x0 = 8 + j * 98
        g.append(f"<rect x='{x0}' y='8' width='190' height='22' rx='11' fill='{col}'/>")
        g.append(T(x0 + 95, 23, nombre, 10.5, 'middle', 700, 'var(--panel)'))
    for i, (k, d) in enumerate(et):
        cx = 53 + i * 98; cy = 98; R = 44
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{R}' fill='#eab4a2' stroke='var(--fg-3)'/>")
        if i >= 2:  # pliegues convergentes
            for a in range(10):
                an = a * math.pi / 5
                r0 = (16, 10, 8, 8)[i - 2]
                g.append(f"<line x1='{cx+r0*math.cos(an):.1f}' y1='{cy+r0*math.sin(an):.1f}' x2='{cx+(R-3)*math.cos(an):.1f}' y2='{cy+(R-3)*math.sin(an):.1f}' stroke='#d98c78' stroke-width='3.5' stroke-linecap='round'/>")
        if i == 0:
            g.append(f"<circle cx='{cx}' cy='{cy}' r='32' fill='#f0a08e'/>")
            g.append(f"<circle cx='{cx}' cy='{cy}' r='22' fill='#f6efd8' stroke='#e6d8b0' stroke-width='3'/>")
        elif i == 1:
            g.append(f"<circle cx='{cx}' cy='{cy}' r='22' fill='#f6efd8' stroke='#b04a3c' stroke-width='2'/>")
        elif i == 2:
            g.append(f"<circle cx='{cx}' cy='{cy}' r='18' fill='#d9473a'/><circle cx='{cx}' cy='{cy}' r='11' fill='#f6efd8'/>")
        elif i == 3:
            g.append(f"<circle cx='{cx}' cy='{cy}' r='11' fill='#d9473a'/><circle cx='{cx}' cy='{cy}' r='4' fill='#f6efd8'/>")
        elif i == 4:
            g.append(f"<circle cx='{cx}' cy='{cy}' r='10' fill='#d9473a'/>")
        else:
            g.append(f"<circle cx='{cx}' cy='{cy}' r='10' fill='#f7ede6' stroke='#e6c9bd'/>")
        g.append(T(cx, cy + R + 20, k, 14, 'middle', 700, 'var(--marino)'))
        _w2 = d.split(', ') if ', ' in d else d.split('; ')
        for _j, _l in enumerate(_w2):
            g.append(T(cx, cy + R + 34 + _j * 12, _l, 8.8, 'middle', 600, 'var(--fg-2)'))
    g.append(T(300, 218, 'Pliegues convergentes y regulares hacia la cicatriz: benigno · pliegues cortados, en palillo o fusionados: sospechar cáncer', 9, 'middle', 600, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 228' role='img' aria-label='Sakita-Miwa: etapas de la úlcera' {F}>" + ''.join(g) + "</svg>"

# ---------- 19. Spigelman ----------
def spigelman():
    g = []
    filas = [('Número', ['1–4', '5–20', '&gt; 20']), ('Tamaño', ['1–4 mm', '5–10 mm', '&gt; 10 mm']),
             ('Histología', ['tubular', 'tubulovellosa', 'vellosa']), ('Displasia', ['bajo grado', '—', 'alto grado'])]
    cols = ['#f3e3c2', '#e7c58a', '#d9963f']
    for j, p in enumerate((1, 2, 3)):
        x = 130 + j * 150
        g.append(f"<rect x='{x}' y='8' width='140' height='22' rx='11' fill='{cols[j]}'/>")
        g.append(T(x + 70, 23, f'{p} punto' + ('s' if p > 1 else ''), 10.5, 'middle', 700, 'var(--marino)'))
    for i, (v, vals) in enumerate(filas):
        y = 40 + i * 34
        g.append(T(14, y + 19, v, 11, 'start', 700, 'var(--marino)'))
        for j, s in enumerate(vals):
            x = 130 + j * 150
            g.append(f"<rect x='{x}' y='{y}' width='140' height='28' rx='6' fill='var(--panel)' stroke='var(--line-2)'/>")
            # iconos
            if i == 0:
                n = (2, 6, 14)[j]
                for q in range(n):
                    g.append(f"<circle cx='{x+10+(q%7)*8}' cy='{y+9+(q//7)*10}' r='3' fill='#b56a4a'/>")
            elif i == 1:
                r = (3, 6, 10)[j]
                g.append(f"<circle cx='{x+18}' cy='{y+14}' r='{r}' fill='#b56a4a'/>")
            elif i == 2:
                n = (1, 3, 5)[j]
                for q in range(n):
                    g.append(f"<path d='M{x+8+q*6} {y+22} q 3 -14 6 0' fill='none' stroke='#b56a4a' stroke-width='2'/>")
            elif j != 1:
                g.append(f"<rect x='{x+8}' y='{y+8}' width='22' height='12' rx='3' fill='{'#e9c2b0' if j==0 else '#8e1f24'}'/>")
            g.append(T(x + 132, y + 18, s, 10, 'end', 600, 'var(--fg-2)'))
    # regla de estadios
    y = 192
    est = [('0', 0, 0, '5 años', '#2f7d5b'), ('I', 1, 4, '3–5 años', '#5f9a5a'), ('II', 5, 6, '3 años', '#b7a22f'),
           ('III', 7, 8, '1–2 años', '#b7791f'), ('IV', 9, 12, 'resecar o cirugía', 'var(--rojo)')]
    U = 44
    for k, a, b, iv, col in est:
        x0 = 20 + a * U; w = (b - a + 1) * U - 2
        g.append(f"<rect x='{x0}' y='{y}' width='{w}' height='26' rx='6' fill='{col}'/>")
        g.append(T(x0 + w / 2, y + 17, k if k == '0' else f'Estadio {k}', 10.5, 'middle', 700, 'var(--panel)'))
        g.append(T(x0 + w / 2, y + 40, (f'{a}' if a == b else f'{a}–{b}') + ' pts', 9, 'middle', 600, 'var(--fg-3)'))
        g.append(T(x0 + w / 2, y + 54, iv, 9.5, 'middle', 700, 'var(--fg-2)'))
    g.append(T(300, 268, 'Suma de las 4 variables (4–12) · intervalo de vigilancia con duodenoscopio', 9.5, 'middle', 500, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 278' role='img' aria-label='Spigelman: puntaje y estadio' {F}>" + ''.join(g) + "</svg>"

# ---------- 20. Rutgeerts y SES-CD ----------
def sescd():
    import random
    rnd = random.Random(8)
    g = []
    tipos = [('i0', 'Sin lesiones'), ('i1', '≤ 5 aftas'), ('i2a', 'Solo en la anastomosis'),
             ('i2b', '&gt; 5 aftas, mucosa sana entre ellas'), ('i3', 'Ileítis aftosa difusa'), ('i4', 'Úlceras grandes, nódulos, estrechez')]
    W, H = 88, 96
    for i, (k, d) in enumerate(tipos):
        x0 = 8 + i * 98; y0 = 10
        cid = f'rc{i}'
        g.append(f"<clipPath id='{cid}'><rect x='{x0}' y='{y0}' width='{W}' height='{H}' rx='10'/></clipPath>")
        g.append(f"<g clip-path='url(#{cid})'>")
        g.append(f"<rect x='{x0}' y='{y0}' width='{W}' height='{H}' fill='#f2c9ba'/>")
        g.append(f"<rect x='{x0}' y='{y0}' width='26' height='{H}' fill='#e9d3c4'/>")  # colon
        g.append(f"<line x1='{x0+26}' y1='{y0}' x2='{x0+26}' y2='{y0+H}' stroke='#8e5a4a' stroke-width='2' stroke-dasharray='5 3'/>")
        def afta(x, y):
            g.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='3.4' fill='#f7eedc' stroke='#c0392b' stroke-width='1.4'/>")
        if k == 'i1':
            for _ in range(3): afta(x0 + rnd.uniform(36, W - 8), y0 + rnd.uniform(10, H - 10))
        elif k == 'i2a':
            for yy in (20, 44, 70): g.append(f"<ellipse cx='{x0+26}' cy='{y0+yy}' rx='4' ry='9' fill='#f7eedc' stroke='#c0392b' stroke-width='1.4'/>")
        elif k == 'i2b':
            for _ in range(8): afta(x0 + rnd.uniform(36, W - 8), y0 + rnd.uniform(8, H - 8))
        elif k == 'i3':
            g.append(f"<rect x='{x0+27}' y='{y0}' width='{W}' height='{H}' fill='#e48f7c'/>")
            for _ in range(20): afta(x0 + rnd.uniform(32, W - 4), y0 + rnd.uniform(4, H - 4))
        elif k == 'i4':
            g.append(f"<rect x='{x0+27}' y='{y0}' width='{W}' height='{H}' fill='#d76a58'/>")
            g.append(f"<path d='M{x0+30} {y0+30} q 25 -14 50 0 q -25 10 -50 0 Z' fill='#f3ead2' stroke='#8e1f24' stroke-width='2'/>")
            g.append(f"<path d='M{x0+34} {y0+70} q 22 -10 44 2 q -22 12 -44 -2 Z' fill='#f3ead2' stroke='#8e1f24' stroke-width='2'/>")
            for xx, yy in ((50, 50), (70, 52), (60, 88)): g.append(f"<circle cx='{x0+xx}' cy='{y0+yy}' r='5' fill='#c25a48'/>")
            g.append(f"<path d='M{x0+W} {y0} q -10 {H/2} 0 {H}' fill='#3d2626' opacity='.5'/>")
        g.append("</g>")
        g.append(f"<rect x='{x0}' y='{y0}' width='{W}' height='{H}' rx='10' fill='none' stroke='var(--fg-3)'/>")
        rec = k in ('i2b', 'i3', 'i4')
        g.append(T(x0 + W / 2, y0 + H + 18, k, 14, 'middle', 700, 'var(--rojo)' if rec else 'var(--marino)'))
        words = d.split(' '); line = ''; yy = y0 + H + 32
        for w in words:
            if len(line + ' ' + w) > 17:
                g.append(T(x0 + W / 2, yy, line.strip(), 8.8, 'middle', 600, 'var(--fg-2)')); yy += 11; line = ''
            line += ' ' + w
        g.append(T(x0 + W / 2, yy, line.strip(), 8.8, 'middle', 600, 'var(--fg-2)'))
    g.append(T(12, 8 + 0, '', 8))
    g.append(T(21, 100, 'colon', 7.5, 'middle', 600, 'var(--fg-3)'))
    g.append(f"<rect x='302' y='168' width='290' height='18' rx='9' fill='var(--rojo)'/>")
    g.append(T(447, 181, 'Recurrencia (≥ i2b): escalar tratamiento', 9.5, 'middle', 700, 'var(--panel)'))
    g.append(T(8, 181, 'Línea punteada = anastomosis ileocólica', 9, 'start', 600, 'var(--fg-3)'))
    # SES-CD escala
    y = 210
    g.append(T(8, y + 14, 'SES-CD', 12, 'start', 700, 'var(--marino)'))
    seg = [('0–2', 'remisión', '#2f7d5b', 3), ('3–6', 'leve', '#8a8a2a', 4), ('7–15', 'moderado', '#b7791f', 9), ('≥ 16', 'grave', 'var(--rojo)', 6)]
    x = 70; U = 23
    for r, s, col, n in seg:
        w = n * U - 3
        g.append(f"<rect x='{x}' y='{y}' width='{w}' height='22' rx='6' fill='{col}'/>")
        g.append(T(x + w / 2, y + 15, f'{r} · {s}', 9.5, 'middle', 700, 'var(--panel)'))
        x += n * U
    g.append(T(300, y + 40, 'SES-CD: tamaño de úlceras + superficie ulcerada + superficie afectada + estrechez (0–3 cada una) en 5 segmentos', 8.8, 'middle', 500, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 258' role='img' aria-label='Rutgeerts y SES-CD: Crohn' {F}>" + ''.join(g) + "</svg>"

# ---------- 21+. Escalas de puntaje y esquemas restantes ----------
VERDE, AMBAR, NARANJA, ROJO, GRIS = '#2f7d5b', '#b7a22f', '#b7791f', 'var(--rojo)', '#7d7d8c'

def _wrap(g, x, y, s, n=18, size=9, w=600, fill='var(--fg-2)', lh=11, anchor='middle'):
    words = s.split(' '); line = ''
    for wd in words:
        if line and len(line + ' ' + wd) > n:
            g.append(T(x, y, line.strip(), size, anchor, w, fill)); y += lh; line = ''
        line += ' ' + wd
    g.append(T(x, y, line.strip(), size, anchor, w, fill))
    return y

def escala(aria, titulo, segs, nota, icon=None, H=146):
    """segs: (rango, etiqueta, conducta, color, peso)"""
    g = [T(300, 22, titulo, 13, 'middle', 700, 'var(--marino)')]
    tot = sum(s[4] for s in segs); x = 20; W = 560
    for r, lab, cond, col, p in segs:
        w = W * p / tot
        g.append(f"<rect x='{x+1:.1f}' y='44' width='{w-2:.1f}' height='40' rx='8' fill='{col}'/>")
        g.append(T(x + w / 2, 62, r, 12, 'middle', 700, 'var(--panel)'))
        g.append(T(x + w / 2, 77, lab, 9, 'middle', 600, 'var(--panel)'))
        _wrap(g, x + w / 2, 102, cond, max(10, int(w / 6.2)), 9, 600)
        x += w
    g.append(T(300, H - 10, nota, 9.5, 'middle', 500, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 {H}' role='img' aria-label='{aria}' {F}>" + ''.join(g) + "</svg>"

def asa():
    return escala('ASA: clases de estado físico', 'Riesgo de la sedación según ASA',
        [('I', 'sano', 'sedación habitual', VERDE, 1), ('II', 'leve', 'sedación habitual', '#5f9a5a', 1),
         ('III', 'grave', 'más eventos; evaluar vía aérea', AMBAR, 1), ('IV', 'amenaza vital', 'anestesiólogo', NARANJA, 1),
         ('V', 'moribundo', 'solo terapéutica salvadora', ROJO, 1), ('VI', 'donante', '—', GRIS, .7)],
        'Sufijo E = urgencia · ASA III con vía aérea difícil (Mallampati III–IV, apnea): anestesiólogo')

def aldrete():
    g = [T(300, 20, 'Cinco ítems de 0 a 2 · alta de recuperación con ≥ 9', 12, 'middle', 700, 'var(--marino)')]
    items = ['Actividad', 'Respiración', 'Circulación', 'Conciencia', 'SpO₂']
    for i, it in enumerate(items):
        x = 20 + i * 114
        g.append(T(x + 50, 46, it, 10, 'middle', 700, 'var(--fg-2)'))
        for j, col in enumerate((ROJO, AMBAR, VERDE)):
            g.append(f"<rect x='{x+j*34}' y='54' width='30' height='26' rx='6' fill='{col}' opacity='{.35+.3*j}'/>")
            g.append(T(x + j * 34 + 15, 72, str(j), 11, 'middle', 700, 'var(--panel)'))
    for k in range(11):
        x = 30 + k * 54; col = VERDE if k >= 9 else (AMBAR if k >= 7 else ROJO)
        g.append(f"<circle cx='{x}' cy='112' r='13' fill='{col}'/>")
        g.append(T(x, 116, str(k), 10.5, 'middle', 700, 'var(--panel)'))
    g.append(f"<path d='M{30+9*54-18} 134 h {2*54+36}' stroke='{VERDE}' stroke-width='3'/>")
    g.append(T(30 + 9.5 * 54, 150, 'alta de la sala', 9.5, 'middle', 700, VERDE))
    g.append(T(30, 150, 'seguir observando', 9.5, 'start', 600, 'var(--fg-3)'))
    g.append(T(300, 172, 'El alta a domicilio exige además acompañante e instrucciones escritas', 9.5, 'middle', 500, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 182' role='img' aria-label='Aldrete modificado' {F}>" + ''.join(g) + "</svg>"

def gbs():
    return escala('Glasgow-Blatchford', 'Glasgow-Blatchford (0–23): quién necesita intervención',
        [('0–1', 'muy bajo riesgo', 'alta y EDA ambulatoria', VERDE, 1.2), ('≥ 2', 'hospitalizar', 'EDA dentro de 24 h tras reanimar; mayor puntaje, mayor necesidad de transfusión o hemostasia', ROJO, 4)],
        'Se calcula antes de la EDA con urea, Hb, PAS, FC, melena, síncope, hepatopatía e insuficiencia cardíaca')

def rockall():
    return escala('Rockall completo', 'Rockall completo (0–11): mortalidad y resangrado tras la EDA',
        [('0–2', 'bajo', 'alta precoz si la hemostasia es segura', VERDE, 2), ('3–7', 'intermedio', 'hospitalizar', AMBAR, 4), ('≥ 8', 'alto', 'mortalidad elevada; monitorización estrecha', ROJO, 3)],
        'Tres variables clínicas (edad, shock, comorbilidad) + dos endoscópicas (diagnóstico, estigmas)')

def oakland():
    return escala('Oakland', 'Oakland (0–35): alta segura en la hemorragia digestiva baja',
        [('≤ 8', 'bajo riesgo', 'alta y colonoscopía ambulatoria', VERDE, 1.4), ('&gt; 8', 'hospitalizar', 'reanimar; angio-TC si inestable; colonoscopía en la hospitalización', ROJO, 3.6)],
        'Pesa sobre todo la hemoglobina (hasta 22 puntos) y la PAS (hasta 5)')

def lewis():
    return escala('Lewis', 'Lewis en cápsula endoscópica',
        [('&lt; 135', 'normal', 'inflamación no significativa', VERDE, 1), ('135–790', 'leve', 'inflamación leve', AMBAR, 1.5), ('≥ 790', 'moderada a grave', 'Crohn activo probable', ROJO, 1.5)],
        'Calculado por el software: edema vellositario, úlceras (número, tamaño, distribución) y estenosis por tercil')

def smsa():
    return escala('SMSA', 'SMSA: dificultad de la polipectomía',
        [('I', '4–5 pts', 'cualquier endoscopista', VERDE, 1), ('II', '6–9 pts', 'endoscopista entrenado', AMBAR, 1.2), ('III', '10–12 pts', 'experiencia en EMR', NARANJA, 1), ('IV', '&gt; 12 pts', 'experto o centro de referencia', ROJO, 1)],
        'Tamaño (1–9) + morfología (1–3) + sitio (1–2) + acceso (1–3)')

def mallampati():
    g = []
    for i, k in enumerate(('I', 'II', 'III', 'IV')):
        cx = 75 + i * 150; cy = 92
        g.append(T(cx, 20, 'Clase ' + k, 14, 'middle', 700, 'var(--marino)'))
        g.append(f"<clipPath id='mp{i}'><ellipse cx='{cx}' cy='{cy}' rx='56' ry='50'/></clipPath>")
        g.append(f"<ellipse cx='{cx}' cy='{cy}' rx='56' ry='50' fill='#6e2a2a'/><g clip-path='url(#mp{i})'>")
        g.append(f"<path d='M{cx-48} {cy-22} Q{cx} {cy-58} {cx+48} {cy-22} L{cx+46} {cy-12} Q{cx} {cy-46} {cx-46} {cy-12} Z' fill='#f0c7bb'/>")  # paladar duro
        if i <= 2:
            g.append(f"<path d='M{cx-44} {cy-12} Q{cx} {cy-44} {cx+44} {cy-12} L{cx+40} {cy+4} Q{cx} {cy-26} {cx-40} {cy+4} Z' fill='#e9a89a'/>")  # paladar blando
        if i <= 1:
            g.append(f"<path d='M{cx-5} {cy-26} Q{cx} {cy+(10 if i==0 else 2)} {cx+5} {cy-26} Z' fill='#d9877a'/>")  # úvula
            g.append(f"<circle cx='{cx}' cy='{cy+(4 if i==0 else -3)}' r='5' fill='#d9877a'/>")
        if i == 0:
            for s in (-1, 1):
                g.append(f"<path d='M{cx+s*30} {cy-8} q {s*6} 20 {s*2} 36' fill='none' stroke='#d9877a' stroke-width='5' stroke-linecap='round'/>")
        if i == 2:
            g.append(f"<path d='M{cx-5} {cy-26} Q{cx} {cy-14} {cx+5} {cy-26} Z' fill='#d9877a'/>")
        lengua = (cy + 22, cy + 10, cy - 6, cy - 24)[i]
        g.append(f"<path d='M{cx-56} {cy+50} L{cx-56} {lengua+20} Q{cx} {lengua-18} {cx+56} {lengua+20} L{cx+56} {cy+50} Z' fill='#e07b72'/>")
        g.append(f"<path d='M{cx} {lengua+4} L{cx} {cy+44}' stroke='#c35e57' stroke-width='2'/></g>")
        g.append(f"<ellipse cx='{cx}' cy='{cy}' rx='56' ry='50' fill='none' stroke='#d79a8e' stroke-width='8'/>")
        txt = ('paladar blando, úvula, pilares', 'paladar blando, úvula', 'base de la úvula', 'solo paladar duro')[i]
        g.append(T(cx, 168, txt, 9.5, 'middle', 600, 'var(--fg-2)'))
        col = VERDE if i < 2 else ROJO
        g.append(f"<rect x='{cx-48}' y='176' width='96' height='18' rx='9' fill='{col}'/>")
        g.append(T(cx, 189, 'vía aérea fácil' if i < 2 else 'vía aérea difícil', 9.5, 'middle', 700, 'var(--panel)'))
    g.append(T(300, 214, 'Sentado, boca abierta al máximo, lengua afuera, sin fonar', 9.5, 'middle', 500, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 224' role='img' aria-label='Mallampati modificado' {F}>" + ''.join(g) + "</svg>"

def _lumen(g, cx, cy, R, bg='#f2c9ba', pl='#e7b9a8', n=8):
    import math
    g.append(f"<circle cx='{cx}' cy='{cy}' r='{R}' fill='{bg}' stroke='var(--fg-3)'/>")
    for k in range(n):
        a = k * 2 * math.pi / n
        g.append(f"<line x1='{cx+10*math.cos(a):.1f}' y1='{cy+10*math.sin(a):.1f}' x2='{cx+(R-3)*math.cos(a):.1f}' y2='{cy+(R-3)*math.sin(a):.1f}' stroke='{pl}' stroke-width='4' stroke-linecap='round'/>")

def erefs():
    import math, random
    rnd = random.Random(2)
    g = []
    comp = [('E', 'Edema', 'pérdida del patrón vascular', '0–1'), ('R', 'Anillos', 'traquealización', '0–3'),
            ('E', 'Exudados', 'placas blancas', '0–2'), ('F', 'Surcos', 'líneas longitudinales', '0–1'), ('S', 'Estenosis', 'calibre reducido', '0–1')]
    for i, (L, n, d, p) in enumerate(comp):
        cx = 60 + i * 120; cy = 96; R = 46
        g.append(T(cx, 22, L, 20, 'middle', 700, 'var(--acento)'))
        g.append(T(cx, 38, n, 11, 'middle', 700, 'var(--marino)'))
        if i == 0:
            g.append(f"<circle cx='{cx}' cy='{cy}' r='{R}' fill='#efe0d8' stroke='var(--fg-3)'/>")
        else:
            g.append(f"<circle cx='{cx}' cy='{cy}' r='{R}' fill='#f2c9ba' stroke='var(--fg-3)'/>")
            for _ in range(4):
                x = cx + rnd.uniform(-30, 30); y = cy + rnd.uniform(-30, 30)
                g.append(f"<path d='M{x:.1f} {y:.1f} q 8 -4 16 2' stroke='#c46a6a' stroke-width='1' fill='none' opacity='.6'/>")
        if i == 1:
            for r in (40, 31, 22, 14):
                g.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='#d48a78' stroke-width='3.5'/>")
        if i == 2:
            for _ in range(16):
                a = rnd.uniform(0, 6.28); r = rnd.uniform(10, 40)
                g.append(f"<circle cx='{cx+r*math.cos(a):.1f}' cy='{cy+r*math.sin(a):.1f}' r='{rnd.uniform(1.6,3):.1f}' fill='#fbf7ea'/>")
        if i == 3:
            for k in range(8):
                a = k * math.pi / 4 + .2
                g.append(f"<line x1='{cx+10*math.cos(a):.1f}' y1='{cy+10*math.sin(a):.1f}' x2='{cx+42*math.cos(a):.1f}' y2='{cy+42*math.sin(a):.1f}' stroke='#b9675a' stroke-width='1.6'/>")
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{4 if i==4 else 8}' fill='#2e1f1f'/>")
        if i == 4:
            g.append(f"<circle cx='{cx}' cy='{cy}' r='16' fill='none' stroke='#d48a78' stroke-width='10'/>")
        g.append(T(cx, cy + R + 18, d, 9, 'middle', 600, 'var(--fg-2)'))
        g.append(T(cx, cy + R + 32, p + ' pts', 9, 'middle', 700, 'var(--fg-3)'))
    g.append(T(300, 196, 'Inflamatorios (E, E, F) responden al tratamiento · fibróticos (R, S) indican remodelación: dilatar', 9.5, 'middle', 600, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 206' role='img' aria-label='EREFS' {F}>" + ''.join(g) + "</svg>"

def kodsi():
    import math, random
    rnd = random.Random(6)
    g = []
    d = ['Pocas placas &lt; 2 mm', 'Múltiples placas &gt; 2 mm, edema', 'Confluentes lineales, úlcera', 'III + friabilidad y estrechez']
    for i, k in enumerate(('I', 'II', 'III', 'IV')):
        cx = 75 + i * 150; cy = 86; R = 52
        g.append(T(cx, 20, 'Kodsi ' + k, 14, 'middle', 700, 'var(--marino)'))
        _lumen(g, cx, cy, R, '#f2c9ba' if i < 2 else '#e8a291', '#e7b9a8' if i < 2 else '#d97f6c')
        if i == 0:
            for _ in range(5):
                a = rnd.uniform(0, 6.28); r = rnd.uniform(18, 44)
                g.append(f"<circle cx='{cx+r*math.cos(a):.1f}' cy='{cy+r*math.sin(a):.1f}' r='2' fill='#fbf7ea' stroke='#d8cfb8'/>")
        elif i == 1:
            for _ in range(16):
                a = rnd.uniform(0, 6.28); r = rnd.uniform(16, 46)
                g.append(f"<ellipse cx='{cx+r*math.cos(a):.1f}' cy='{cy+r*math.sin(a):.1f}' rx='4.5' ry='3.5' fill='#fbf7ea' stroke='#d8cfb8'/>")
        else:
            for k2 in range(6):
                a = k2 * math.pi / 3 + .3
                g.append(f"<line x1='{cx+14*math.cos(a):.1f}' y1='{cy+14*math.sin(a):.1f}' x2='{cx+48*math.cos(a):.1f}' y2='{cy+48*math.sin(a):.1f}' stroke='#fbf7ea' stroke-width='8' stroke-linecap='round'/>")
            g.append(f"<ellipse cx='{cx+20}' cy='{cy+22}' rx='6' ry='4' fill='#b3121b' opacity='.8'/>")
            if i == 3:
                g.append(f"<circle cx='{cx}' cy='{cy}' r='20' fill='none' stroke='#c95a49' stroke-width='9'/>")
                g.append(f"<path d='M{cx-30} {cy-10} q 4 10 -2 18' stroke='#b3121b' stroke-width='3' fill='none'/>")
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{5 if i==3 else 8}' fill='#2e1f1f'/>")
        _wrap(g, cx, cy + R + 20, d[i], 24, 9.5)
    g.append(T(300, 196, 'Fluconazol oral · buscar inmunosupresión, diabetes o corticoides inhalados', 9.5, 'middle', 500, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 206' role='img' aria-label='Kodsi: candidiasis esofágica' {F}>" + ''.join(g) + "</svg>"

def varices():
    import math
    g = []
    VAR = '#7f8fc4'
    # tamaño
    for i, (k, w) in enumerate((('Pequeñas &lt; 5 mm', 6), ('Grandes &gt; 5 mm', 14))):
        cx = 62 + i * 128; cy = 90; R = 50
        g.append(T(cx, 22, k, 11, 'middle', 700, 'var(--marino)'))
        _lumen(g, cx, cy, R, '#f2c9ba', '#f2c9ba', 4)
        for a in (0.4, 2.0, 3.6, 5.2):
            g.append(f"<line x1='{cx+12*math.cos(a):.1f}' y1='{cy+12*math.sin(a):.1f}' x2='{cx+(R-4)*math.cos(a):.1f}' y2='{cy+(R-4)*math.sin(a):.1f}' stroke='{VAR}' stroke-width='{w}' stroke-linecap='round'/>")
        if i == 1:
            for a in (0.4, 3.6):
                for r in (22, 32):
                    g.append(f"<circle cx='{cx+r*math.cos(a):.1f}' cy='{cy+r*math.sin(a):.1f}' r='2.6' fill='#c0182a'/>")
            g.append(f"<path d='M{cx+16*math.cos(2.0):.1f} {cy+16*math.sin(2.0):.1f} l -3 10 l 4 8' stroke='#c0182a' stroke-width='2' fill='none'/>")
        g.append(f"<circle cx='{cx}' cy='{cy}' r='8' fill='#2e1f1f'/>")
    _wrap(g, 126, 160, 'Signos rojos: puntos rojo cereza, marcas en látigo, manchas hematoquísticas', 44, 9, 600, 'var(--rojo)')
    _wrap(g, 126, 196, 'Grandes, o con signos rojos, o Child C: profilaxis', 44, 9, 600)
    g.append("<line x1='258' y1='20' x2='258' y2='220' stroke='var(--line)'/>")
    g.append("<g transform='translate(250,14) scale(.56)'>")
    g.append(f"<path d='{ESO}' fill='none' stroke='var(--fg-3)' stroke-width='2'/><path d='{STOM}' fill='var(--panel)' stroke='var(--fg-3)' stroke-width='2'/>")
    g.append(f"<path d='M196 20 L196 60 M202 20 L202 60' stroke='{VAR}' stroke-width='5'/>")
    g.append(f"<path d='M205 62 C215 110 230 160 258 198' fill='none' stroke='{VAR}' stroke-width='8' stroke-linecap='round'/>")
    g.append(f"<path d='M190 62 C165 62 140 70 130 90' fill='none' stroke='#5566aa' stroke-width='8' stroke-linecap='round'/>")
    g.append("<circle cx='150' cy='130' r='14' fill='#3b4b8f'/><circle cx='300' cy='238' r='9' fill='#3b4b8f'/>")
    for x, y, n in ((238, 150, '1'), (122, 66, '2'), (150, 130, '3'), (300, 238, '4')):
        g.append(f"<circle cx='{x}' cy='{y}' r='13' fill='var(--acento)' stroke='var(--panel)' stroke-width='2'/>" + T(x, y + 5, n, 14, 'middle', 700, 'var(--panel)'))
    g.append("</g>")
    leg = [('1', 'GOV1', 'curvatura menor', 'ligadura, como esofágicas'), ('2', 'GOV2', 'hacia el fondo', 'cianoacrilato, TIPS o BRTO'),
           ('3', 'IGV1', 'fondo aislado', 'cianoacrilato; ver vena esplénica'), ('4', 'IGV2', 'ectópica gástrica', 'individualizar')]
    for j, (n, k, d, c) in enumerate(leg):
        y = 34 + j * 48
        g.append(f"<circle cx='430' cy='{y}' r='9' fill='var(--acento)'/>" + T(430, y + 4, n, 10, 'middle', 700, 'var(--panel)'))
        g.append(T(445, y + 4, k + ': ' + d, 9.5, 'start', 700, 'var(--marino)'))
        g.append(T(445, y + 18, c, 8.8, 'start', 500, 'var(--fg-2)'))
    return f"<svg viewBox='0 0 600 236' role='img' aria-label='Várices: tamaño, signos rojos y Sarin' {F}>" + ''.join(g) + "</svg>"

def jes():
    import random
    rnd = random.Random(9)
    g = []
    tipos = [('A', 'IPCL normales', 'no neoplasia', VERDE), ('B1', 'Asas dilatadas, tortuosas', 'EP / LPM', AMBAR),
             ('B2', 'Sin asa, en red', 'MM / SM1', NARANJA), ('B3', 'Muy gruesos (&gt; 60 µm)', 'SM2 o más', ROJO)]
    S = 122
    for i, (k, d, prof, col) in enumerate(tipos):
        x0 = 12 + i * 148; y0 = 12; cid = f'jsc{i}'
        g.append(f"<clipPath id='{cid}'><rect x='{x0}' y='{y0}' width='{S}' height='{S}' rx='10'/></clipPath>")
        g.append(f"<rect x='{x0}' y='{y0}' width='{S}' height='{S}' rx='10' fill='#c7b38f' stroke='var(--fg-3)'/><g clip-path='url(#{cid})'>")
        if i == 0:
            for a in range(6):
                for b in range(6):
                    x = x0 + 10 + b * 20 + (a % 2) * 8; y = y0 + 12 + a * 20
                    g.append(f"<path d='M{x} {y+5} q 3 -9 6 0' fill='none' stroke='#6e2a12' stroke-width='1.6'/>")
        elif i == 1:
            for a in range(5):
                for b in range(5):
                    x = x0 + 8 + b * 24 + rnd.uniform(-3, 3); y = y0 + 12 + a * 24
                    g.append(f"<path d='M{x} {y+8} c -4 -12 10 -14 8 -4 c -2 6 8 6 6 -2' fill='none' stroke='#6e2a12' stroke-width='{rnd.uniform(2.2,3.4):.1f}'/>")
        elif i == 2:
            pts = [(x0 + rnd.uniform(0, S), y0 + rnd.uniform(0, S)) for _ in range(22)]
            for a in range(len(pts) - 1):
                g.append(f"<line x1='{pts[a][0]:.1f}' y1='{pts[a][1]:.1f}' x2='{pts[a+1][0]:.1f}' y2='{pts[a+1][1]:.1f}' stroke='#6e2a12' stroke-width='2.2'/>")
        else:
            for _ in range(4):
                x = x0 + rnd.uniform(0, S); y = y0 + rnd.uniform(0, S)
                g.append(f"<path d='M{x:.1f} {y:.1f} q {rnd.uniform(-30,30):.1f} {rnd.uniform(-30,30):.1f} {rnd.uniform(-50,50):.1f} {rnd.uniform(-50,50):.1f}' fill='none' stroke='#4a1608' stroke-width='7' stroke-linecap='round'/>")
        g.append("</g>")
        cx = x0 + S / 2
        g.append(T(cx, y0 + S + 20, 'JES ' + k, 13, 'middle', 700, 'var(--marino)'))
        g.append(T(cx, y0 + S + 34, d, 9, 'middle', 600, 'var(--fg-2)'))
        g.append(f"<rect x='{cx-44}' y='{y0+S+42}' width='88' height='18' rx='9' fill='{col}'/>")
        g.append(T(cx, y0 + S + 55, prof, 9.5, 'middle', 700, 'var(--panel)'))
    g.append(T(300, 212, 'B1: ESD estándar · B2: indicación relativa · B3: estadificar (cirugía o quimiorradioterapia)', 9.5, 'middle', 600, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 222' role='img' aria-label='JES: asas capilares intrapapilares' {F}>" + ''.join(g) + "</svg>"

def kyoto():
    import math, random
    rnd = random.Random(12)
    g = []
    it = [('Atrofia', '0–2'), ('Metaplasia intestinal', '0–2'), ('Pliegues engrosados', '0–1'), ('Nodularidad', '0–1'), ('Enrojecimiento difuso', '0–2')]
    for i, (n, p) in enumerate(it):
        cx = 60 + i * 120; cy = 62; R = 40
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{R}' fill='#efc3b2' stroke='var(--fg-3)'/>")
        if i == 0:
            g.append(f"<circle cx='{cx}' cy='{cy}' r='{R-1}' fill='#efdfd4'/>")
            for _ in range(6):
                x = cx + rnd.uniform(-30, 25); y = cy + rnd.uniform(-28, 25)
                g.append(f"<path d='M{x:.1f} {y:.1f} q 10 -8 20 2 q 6 6 12 0' fill='none' stroke='#8d5aa0' stroke-width='1.6'/>")
        elif i == 1:
            for _ in range(9):
                x = cx + rnd.uniform(-28, 28); y = cy + rnd.uniform(-28, 28)
                g.append(f"<ellipse cx='{x:.1f}' cy='{y:.1f}' rx='6' ry='4' fill='#e7e3f2' stroke='#b6a9d6'/>")
        elif i == 2:
            for k in range(4):
                g.append(f"<path d='M{cx-34} {cy-24+k*16} q 34 10 68 0' fill='none' stroke='#d57e6b' stroke-width='9' stroke-linecap='round'/>")
        elif i == 3:
            for a in range(5):
                for b in range(5):
                    x = cx - 28 + b * 14; y = cy - 28 + a * 14
                    if (x - cx) ** 2 + (y - cy) ** 2 < 36 ** 2:
                        g.append(f"<circle cx='{x}' cy='{y}' r='5' fill='#f6dccf' stroke='#d9a18f'/>")
        else:
            g.append(f"<circle cx='{cx}' cy='{cy}' r='{R-1}' fill='#dd6f5c'/>")
        g.append(T(cx, cy + R + 18, n, 9.5, 'middle', 700, 'var(--marino)'))
        g.append(T(cx, cy + R + 31, p + ' pts', 9, 'middle', 600, 'var(--fg-3)'))
    y = 150
    for k in range(9):
        x = 35 + k * 60; col = VERDE if k < 2 else (AMBAR if k < 4 else ROJO)
        g.append(f"<rect x='{x}' y='{y}' width='56' height='24' rx='6' fill='{col}'/>")
        g.append(T(x + 28, y + 16, str(k), 11, 'middle', 700, 'var(--panel)'))
    g.append(T(35 + 3 * 60, y + 42, '≥ 2: sugiere H. pylori', 9.5, 'middle', 700, AMBAR))
    g.append(T(35 + 6.5 * 60, y + 42, '≥ 4: mayor riesgo de cáncer gástrico', 9.5, 'middle', 700, 'var(--rojo)'))
    return f"<svg viewBox='0 0 600 204' role='img' aria-label='Kyoto: puntaje de gastritis' {F}>" + ''.join(g) + "</svg>"

def eggim():
    g = [f"<path d='{ESO}' fill='none' stroke='var(--fg-3)' stroke-width='2'/>",
         f"<path d='{STOM}' fill='var(--panel)' stroke='var(--fg-3)' stroke-width='2'/>",
         f"<path d='{DUO}' fill='none' stroke='var(--fg-3)' stroke-width='10' stroke-linecap='round' stroke-opacity='.5'/>"]
    pts = [(345, 212, 'antro menor', 0), (318, 254, 'antro mayor', 2), (258, 214, 'incisura', 2), (200, 132, 'cuerpo menor', 1), (122, 172, 'cuerpo mayor', 0)]
    cols = {0: '#cfe3d6', 1: '#e7c58a', 2: '#c96a4a'}
    for x, y, n, v in pts:
        g.append(f"<circle cx='{x}' cy='{y}' r='17' fill='{cols[v]}' stroke='var(--fg-3)'/>")
        g.append(T(x, y + 5, str(v), 13, 'middle', 700, 'var(--marino)'))
    for x, y, n in ((292, 184, 'antro c. menor'), (330, 290, 'antro c. mayor'), (230, 250, 'incisura'), (225, 120, 'cuerpo c. menor'), (40, 210, 'cuerpo c. mayor')):
        g.append(T(x, y, n, 10, 'start', 600, 'var(--fg-2)'))
    # leyenda
    for j, (v, s) in enumerate(((0, 'sin metaplasia'), (1, 'MI ≤ 30 % del área'), (2, 'MI &gt; 30 % del área'))):
        y = 40 + j * 30
        g.append(f"<circle cx='440' cy='{y}' r='11' fill='{cols[v]}' stroke='var(--fg-3)'/>")
        g.append(T(440, y + 4, str(v), 11, 'middle', 700, 'var(--marino)'))
        g.append(T(458, y + 4, s, 10, 'start', 600, 'var(--fg-2)'))
    g.append(f"<rect x='420' y='112' width='170' height='50' rx='10' fill='var(--panel-2)' stroke='var(--line-2)'/>")
    g.append(T(505, 132, 'Ejemplo: 0+2+2+1+0 = 5', 10, 'middle', 700, 'var(--marino)'))
    g.append(T(505, 150, '&gt; 4 = alto riesgo', 10.5, 'middle', 700, 'var(--rojo)'))
    g.append(T(505, 250, 'Equivale a OLGIM III–IV', 9.5, 'middle', 600, 'var(--fg-3)'))
    g.append(T(505, 264, 'Se puntúa con IEE (NBI, LCI)', 9.5, 'middle', 600, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 300' role='img' aria-label='EGGIM: metaplasia por área' {F}>" + ''.join(g) + "</svg>"

def olga():
    g = []
    M = [['0', 'I', 'II', 'II'], ['I', 'I', 'II', 'III'], ['II', 'II', 'III', 'IV'], ['III', 'III', 'IV', 'IV']]
    col = {'0': '#cfe3d6', 'I': '#e6e0a8', 'II': '#e7c58a', 'III': '#d9863f', 'IV': '#b3121b'}
    lab = ['sin', 'leve', 'moderada', 'grave']
    x0, y0, C = 150, 50, 62
    g.append(T(x0 + 2 * C, 24, 'Atrofia del cuerpo →', 11, 'middle', 700, 'var(--marino)'))
    g.append(f"<text x='40' y='{y0+2*C}' font-size='11' font-weight='700' fill='var(--marino)' text-anchor='middle' transform='rotate(-90 40 {y0+2*C})'>Atrofia del antro (incl. incisura) →</text>")
    for j in range(4):
        g.append(T(x0 + j * C + C / 2, y0 - 6, lab[j], 9.5, 'middle', 600, 'var(--fg-2)'))
        g.append(T(x0 - 8, y0 + j * C + C / 2 + 4, lab[j], 9.5, 'end', 600, 'var(--fg-2)'))
        for k in range(4):
            v = M[j][k]
            g.append(f"<rect x='{x0+k*C+1}' y='{y0+j*C+1}' width='{C-2}' height='{C-2}' rx='6' fill='{col[v]}'/>")
            g.append(T(x0 + k * C + C / 2, y0 + j * C + C / 2 + 6, v, 16, 'middle', 700, 'var(--panel)' if v in ('III', 'IV') else 'var(--marino)'))
    x = 430
    g.append(T(x, 70, 'Conducta (ACHED 2025)', 11, 'start', 700, 'var(--marino)'))
    for i, (s, c, t) in enumerate((('0–I', '#cfe3d6', 'sin vigilancia'), ('II', '#e7c58a', 'EDA cada 4 años'), ('III–IV', '#b3121b', 'EDA cada 2 años'))):
        y = 92 + i * 34
        g.append(f"<rect x='{x}' y='{y}' width='56' height='24' rx='6' fill='{c}'/>")
        g.append(T(x + 28, y + 16, s, 11, 'middle', 700, 'var(--marino)' if i < 2 else 'var(--panel)'))
        g.append(T(x + 64, y + 16, t, 10, 'start', 600, 'var(--fg-2)'))
    g.append(T(x, 214, 'OLGIM: misma matriz', 9.5, 'start', 600, 'var(--fg-3)'))
    g.append(T(x, 228, 'con metaplasia intestinal', 9.5, 'start', 600, 'var(--fg-3)'))
    g.append(T(x, 248, 'Requiere Sydney en', 9.5, 'start', 600, 'var(--fg-3)'))
    g.append(T(x, 262, 'frascos separados', 9.5, 'start', 600, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 310' role='img' aria-label='OLGA: matriz de estadificación' {F}>" + ''.join(g) + "</svg>"

def _caja(g, x, y, w, h, titulo, lineas, col, sub=None):
    g.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='12' fill='var(--panel)' stroke='{col}' stroke-width='2'/>")
    g.append(f"<rect x='{x}' y='{y}' width='{w}' height='26' rx='12' fill='{col}'/><rect x='{x}' y='{y+14}' width='{w}' height='12' fill='{col}'/>")
    g.append(T(x + w / 2, y + 18, titulo, 11, 'middle', 700, 'var(--panel)'))
    yy = y + 44
    for l in lineas:
        yy = _wrap(g, x + w / 2, yy, l, int(w / 5.6), 9.5, 600) + 15
    return yy

def ached():
    g = []
    cats = [('1 · Bajo', VERDE, ['Sin H. pylori actual ni pasado', 'Sin atrofia, metaplasia ni familiar'], 'Sin vigilancia'),
            ('2 · Reversible', AMBAR, ['H. pylori sin atrofia ni metaplasia'], 'Erradicar y confirmar'),
            ('3 · Persistente', ROJO, ['Atrofia o metaplasia con o sin H. pylori'], 'Vigilar el subgrupo de mayor riesgo')]
    for i, (t, c, l, cond) in enumerate(cats):
        x = 14 + i * 196
        _caja(g, x, 14, 180, 86, t, l, c)
        g.append(f"<path d='M{x+90} 102 v 16' stroke='{c}' stroke-width='2.5'/><path d='M{x+84} 114 l 6 8 l 6 -8' fill='{c}'/>")
        g.append(f"<rect x='{x}' y='124' width='180' height='26' rx='13' fill='{c}'/>")
        g.append(T(x + 90, 141, cond, 9.5, 'middle', 700, 'var(--panel)'))
    g.append(T(404, 172, 'OLGA/OLGIM II: cada 4 años', 9.5, 'middle', 600, 'var(--fg-2)'))
    g.append(T(404, 186, 'III–IV, Kimura C3 o más, EGGIM &gt; 4: cada 2 años', 9.5, 'middle', 600, 'var(--fg-2)'))
    g.append(T(110, 172, 'Toda EDA en adultos es tamizaje', 9.5, 'middle', 600, 'var(--fg-3)'))
    g.append(T(110, 186, 'oportunista: Sydney desde 40 años', 9.5, 'middle', 600, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 196' role='img' aria-label='ACHED 2025: categorías de riesgo' {F}>" + ''.join(g) + "</svg>"

def _rombo(g, cx, cy, w, h, s, col='var(--marino)'):
    g.append(f"<path d='M{cx} {cy-h/2} L{cx+w/2} {cy} L{cx} {cy+h/2} L{cx-w/2} {cy} Z' fill='var(--panel)' stroke='{col}' stroke-width='2'/>")
    _wrap(g, cx, cy - 2, s, int(w / 8), 9.5, 700, 'var(--marino)')

def _flecha(g, x1, y1, x2, y2, lab='', col='var(--fg-3)'):
    g.append(f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{col}' stroke-width='2' marker-end='url(#fl)'/>")
    if lab: g.append(T((x1 + x2) / 2 + 6, (y1 + y2) / 2 - 4, lab, 9.5, 'start', 700, col))

_DEF = "<defs><marker id='fl' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto'><path d='M0 0 L10 5 L0 10 Z' fill='var(--fg-3)'/></marker></defs>"

def _resultado(g, x, y, w, s, col):
    g.append(f"<rect x='{x}' y='{y}' width='{w}' height='30' rx='15' fill='{col}'/>")
    g.append(T(x + w / 2, y + 19, s, 10, 'middle', 700, 'var(--panel)'))

def mesda():
    g = [_DEF]
    _rombo(g, 130, 60, 200, 84, '¿Línea de demarcación?')
    _flecha(g, 30, 60, 30, 150, 'no'); _resultado(g, 0, 152, 130, 'No cáncer', VERDE)
    _flecha(g, 230, 60, 290, 60, 'sí')
    _rombo(g, 400, 60, 220, 84, '¿Vasos (V) o superficie (S) irregulares?')
    _flecha(g, 400, 102, 400, 150, 'sí'); _resultado(g, 320, 152, 160, 'Cáncer: biopsia, ESD', ROJO)
    _flecha(g, 510, 60, 560, 60); _flecha(g, 560, 60, 560, 150, 'no'); _resultado(g, 490, 152, 106, 'No cáncer', VERDE)
    g.append(T(300, 210, 'VS de Yao: «present» o «absent» en vasos y superficie · se aplica con NBI o BLI y magnificación', 9.5, 'middle', 500, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 220' role='img' aria-label='MESDA-G: algoritmo' {F}>" + ''.join(g) + "</svg>"

def wasp():
    g = [_DEF]
    _caja(g, 10, 14, 170, 150, 'Paso 1 · NICE', ['¿Rasgos NICE 1 o NICE 2?'], 'var(--marino)')
    _flecha(g, 182, 60, 210, 60)
    _caja(g, 212, 14, 196, 150, 'Paso 2 · SSL si ≥ 2', ['superficie en nube', 'bordes indefinidos', 'forma irregular', 'puntos oscuros en criptas'], NARANJA)
    _flecha(g, 410, 60, 438, 60)
    _caja(g, 440, 14, 150, 150, 'Paso 3 · Displasia', ['rasgo adenomatoso dentro de una SSL'], ROJO)
    g.append(T(515, 140, 'resección en bloque', 9.5, 'middle', 700, 'var(--rojo)'))
    g.append(T(300, 196, 'WASP: NICE + criterios de SSL de Hazewinkel · útil en colon derecho', 9.5, 'middle', 500, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 206' role='img' aria-label='WASP' {F}>" + ''.join(g) + "</svg>"

def gastropatia():
    import random
    rnd = random.Random(15)
    g = []
    S = 160
    t = [('Portal leve', 'mosaico «piel de serpiente»; fondo y cuerpo', 'betabloqueador'),
         ('Portal grave', 'manchas rojas sobre el mosaico, sangrado difuso', 'betabloqueador; TIPS'),
         ('Ectasia vascular antral', 'bandas rojas radiales hacia el píloro', 'argón, banda o radiofrecuencia')]
    for i, (n, d, tx) in enumerate(t):
        x0 = 20 + i * 196; y0 = 12; cid = f'gp{i}'
        g.append(f"<clipPath id='{cid}'><rect x='{x0}' y='{y0}' width='{S}' height='{S-30}' rx='12'/></clipPath>")
        g.append(f"<rect x='{x0}' y='{y0}' width='{S}' height='{S-30}' rx='12' fill='#f1c3b3' stroke='var(--fg-3)'/><g clip-path='url(#{cid})'>")
        if i < 2:
            for a in range(8):
                for b in range(10):
                    x = x0 + b * 18 + (a % 2) * 9; y = y0 + a * 18
                    g.append(f"<rect x='{x}' y='{y}' width='15' height='15' rx='4' fill='#e8a796' stroke='#f8e6dc' stroke-width='2'/>")
            if i == 1:
                for _ in range(14):
                    g.append(f"<circle cx='{x0+rnd.uniform(6,S-6):.1f}' cy='{y0+rnd.uniform(6,S-36):.1f}' r='{rnd.uniform(3,6):.1f}' fill='#c0182a'/>")
        else:
            cx = x0 + S / 2; cy = y0 + 65
            g.append(f"<circle cx='{cx}' cy='{cy}' r='9' fill='#2e1f1f'/>")
            import math
            for k in range(8):
                a = k * math.pi / 4
                g.append(f"<line x1='{cx+16*math.cos(a):.1f}' y1='{cy+16*math.sin(a):.1f}' x2='{cx+90*math.cos(a):.1f}' y2='{cy+90*math.sin(a):.1f}' stroke='#c0182a' stroke-width='7' stroke-dasharray='5 3' stroke-linecap='round'/>")
        g.append("</g>")
        cx = x0 + S / 2
        g.append(T(cx, y0 + S - 2, n, 12, 'middle', 700, 'var(--marino)'))
        _wrap(g, cx, y0 + S + 13, d, 30, 9, 600)
        col = AMBAR if i < 2 else VERDE
        g.append(f"<rect x='{cx-70}' y='{y0+S+34}' width='140' height='18' rx='9' fill='{col}'/>")
        g.append(T(cx, y0 + S + 47, tx, 9, 'middle', 700, 'var(--panel)'))
    g.append(T(300, 250, 'La gastropatía portal no responde a terapia endoscópica; la ectasia vascular antral sí', 9.5, 'middle', 600, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 260' role='img' aria-label='Gastropatía portal y ectasia vascular antral' {F}>" + ''.join(g) + "</svg>"

def tnegastrico():
    g = []
    t = [('Tipo 1', '70–80 %', ['gastritis atrófica autoinmune', 'gastrina alta', 'múltiples, &lt; 1 cm'], 'vigilar o resecar', VERDE, 'multi'),
         ('Tipo 2', '5 %', ['Zollinger-Ellison', 'en MEN1', 'múltiples'], 'tratar gastrinoma', AMBAR, 'multi2'),
         ('Tipo 3', '15–20 %', ['esporádico', 'gastrina normal', 'único, &gt; 1–2 cm'], 'como adenocarcinoma', ROJO, 'uno')]
    for i, (n, f, l, c, col, k) in enumerate(t):
        x = 14 + i * 196
        g.append(f"<g transform='translate({x+10},4) scale(.36)'><path d='{STOM}' fill='#f3d6ca' stroke='var(--fg-3)' stroke-width='3'/></g>")
        if k.startswith('multi'):
            for px, py in ((50, 40), (62, 58), (44, 66), (74, 44), (56, 82)):
                g.append(f"<circle cx='{x+10+px}' cy='{py+4}' r='4' fill='#7b4a8f'/>")
        else:
            g.append(f"<circle cx='{x+10+96}' cy='86' r='11' fill='#7b4a8f'/>")
        if k == 'multi2':
            g.append(f"<circle cx='{x+155}' cy='82' r='7' fill='#b3121b'/>")
            g.append(T(x + 155, 100, 'gastrinoma', 8, 'middle', 600, 'var(--rojo)'))
        g.append(T(x + 90, 124, n, 13, 'middle', 700, 'var(--marino)'))
        g.append(T(x + 140, 22, f, 11, 'start', 700, col))
        for j, s in enumerate(l):
            g.append(T(x + 90, 142 + j * 13, s, 9.5, 'middle', 600, 'var(--fg-2)'))
        g.append(f"<rect x='{x+10}' y='186' width='160' height='20' rx='10' fill='{col}'/>")
        g.append(T(x + 90, 200, c, 9.5, 'middle', 700, 'var(--panel)'))
    g.append(T(300, 226, 'Pedir gastrina, pH gástrico y Ki-67 · biopsiar también la mucosa de fondo', 9.5, 'middle', 500, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 236' role='img' aria-label='Tumores neuroendocrinos gástricos' {F}>" + ''.join(g) + "</svg>"

def marsh():
    import random
    rnd = random.Random(1)
    g = []
    t = [('0', 'normal', 1.0, 0, 1.0), ('1', 'LIE &gt; 25/100', 1.0, 9, 1.0), ('2', '+ criptas hiperplásicas', 1.0, 9, 1.6),
         ('3a', 'atrofia parcial', .6, 10, 1.7), ('3b', 'atrofia subtotal', .3, 11, 1.8), ('3c', 'atrofia total', 0, 12, 1.9)]
    for i, (k, d, vh, lie, cr) in enumerate(t):
        x0 = 10 + i * 98; base = 110; W = 88
        g.append(f"<rect x='{x0}' y='{base}' width='{W}' height='60' fill='#f3e3d4' stroke='var(--fg-3)' stroke-width='.8'/>")
        for c in range(3):  # criptas
            cx = x0 + 14 + c * 30
            g.append(f"<rect x='{cx-5}' y='{base}' width='10' height='{20*cr:.0f}' rx='5' fill='#c98fb0'/>")
        if vh > 0:
            for v in range(3):
                vx = x0 + 6 + v * 29
                h = 70 * vh
                g.append(f"<path d='M{vx} {base} L{vx} {base-h+10} Q{vx+9} {base-h-4} {vx+18} {base-h+10} L{vx+18} {base} Z' fill='#e9b3a3' stroke='#c97f70'/>")
        else:
            g.append(f"<path d='M{x0} {base} L{x0+W} {base}' stroke='#c97f70' stroke-width='3'/>")
        for _ in range(lie):
            vx = x0 + rnd.uniform(6, W - 6)
            yy = base - rnd.uniform(4, 60 * max(vh, .1))
            g.append(f"<circle cx='{vx:.1f}' cy='{yy:.1f}' r='2.2' fill='#3b2a6b'/>")
        g.append(T(x0 + W / 2, 22, 'Marsh ' + k, 12, 'middle', 700, 'var(--marino)'))
        _wrap(g, x0 + W / 2, 190, d, 16, 9, 600)
    g.append(T(300, 228, 'Puntos = linfocitos intraepiteliales · ≥ 4 biopsias de duodeno distal + 1–2 del bulbo, con gluten', 9.5, 'middle', 500, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 238' role='img' aria-label='Marsh-Oberhuber' {F}>" + ''.join(g) + "</svg>"

def saurin():
    g = []
    cols = [('P0', 'Sin potencial', VERDE, ['venas', 'linfangiectasia', 'nódulo sin rotura'], 'no tratar'),
            ('P1', 'Incierto', AMBAR, ['manchas rojas', 'erosiones pequeñas'], 'individualizar'),
            ('P2', 'Alto', ROJO, ['angiectasias', 'úlceras grandes', 'tumores', 'várices'], 'enteroscopia terapéutica')]
    for i, (k, n, col, l, c) in enumerate(cols):
        x = 14 + i * 196
        _caja(g, x, 14, 180, 180, f'{k} · {n}', [], col)
        for j, s in enumerate(l):
            y = 64 + j * 30
            cx = x + 30
            if s in ('venas', 'várices'):
                g.append(f"<path d='M{cx-12} {y} q 6 -8 12 0 t 12 0' fill='none' stroke='#5566aa' stroke-width='4'/>")
            elif s == 'linfangiectasia':
                for q in range(4): g.append(f"<circle cx='{cx-9+q*6}' cy='{y}' r='2.5' fill='#fbf7ea' stroke='#d8cfb8'/>")
            elif s in ('nódulo sin rotura', 'tumores'):
                g.append(f"<circle cx='{cx}' cy='{y}' r='{7 if s=='tumores' else 6}' fill='{'#a0525a' if s=='tumores' else '#efc7b8'}' stroke='var(--fg-3)'/>")
            elif s == 'manchas rojas':
                g.append(f"<circle cx='{cx}' cy='{y}' r='4' fill='#e07060'/>")
            elif s.startswith('erosion'):
                g.append(f"<ellipse cx='{cx}' cy='{y}' rx='5' ry='3' fill='#fbf7ea' stroke='#c0392b'/>")
            elif s == 'angiectasias':
                g.append(f"<circle cx='{cx}' cy='{y}' r='4' fill='#c0182a'/><path d='M{cx-9} {y} h18 M{cx} {y-9} v18' stroke='#c0182a' stroke-width='1.5'/>")
            elif s.startswith('úlceras'):
                g.append(f"<ellipse cx='{cx}' cy='{y}' rx='10' ry='6' fill='#fbf7ea' stroke='#8e1f24' stroke-width='2'/>")
            g.append(T(cx + 20, y + 4, s, 10, 'start', 600, 'var(--fg-2)'))
        g.append(f"<rect x='{x+10}' y='170' width='160' height='18' rx='9' fill='{col}'/>")
        g.append(T(x + 90, 183, c, 9.5, 'middle', 700, 'var(--panel)'))
    return f"<svg viewBox='0 0 600 204' role='img' aria-label='Saurin: potencial de sangrado' {F}>" + ''.join(g) + "</svg>"

def yano():
    g = []
    t = [('1a', 'punto &lt; 1 mm', 'angiectasia'), ('1b', 'mancha de pocos mm', 'angiectasia'), ('2a', 'punto pulsátil', 'Dieulafoy'),
         ('2b', 'protrusión pulsátil', 'Dieulafoy'), ('3', 'pulsátil + vena dilatada', 'MAV'), ('4', 'no clasificable', '—')]
    for i, (k, d, l) in enumerate(t):
        cx = 50 + i * 100; cy = 70
        g.append(f"<circle cx='{cx}' cy='{cy}' r='38' fill='#f2c9ba' stroke='var(--fg-3)'/>")
        if k == '1a': g.append(f"<circle cx='{cx}' cy='{cy}' r='2.5' fill='#c0182a'/><circle cx='{cx}' cy='{cy}' r='6' fill='#e07060' opacity='.35'/>")
        if k == '1b': g.append(f"<circle cx='{cx}' cy='{cy}' r='12' fill='#d6402f' opacity='.9'/><path d='M{cx-18} {cy} h36 M{cx} {cy-18} v36' stroke='#d6402f' stroke-width='1.5'/>")
        if k in ('2a', '2b', '3'):
            r = 3 if k == '2a' else 8
            for rr in (r + 6, r + 12):
                g.append(f"<circle cx='{cx}' cy='{cy}' r='{rr}' fill='none' stroke='#c0182a' stroke-width='1' stroke-dasharray='2 3'/>")
            g.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#b3121b'/>")
        if k == '3': g.append(f"<path d='M{cx-34} {cy+16} q 16 -12 26 -10' fill='none' stroke='#5566aa' stroke-width='6' stroke-linecap='round'/>")
        if k == '4': g.append(T(cx, cy + 6, '?', 20, 'middle', 700, 'var(--fg-3)'))
        g.append(T(cx, 22, 'Tipo ' + k, 12, 'middle', 700, 'var(--marino)'))
        g.append(T(cx, cy + 56, d, 9, 'middle', 600, 'var(--fg-2)'))
        g.append(T(cx, cy + 70, l, 9.5, 'middle', 700, 'var(--acento)'))
    g.append(T(300, 172, 'Tipo 1: argón · tipo 2: clips · tipo 3: cirugía o embolización', 10, 'middle', 600, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 182' role='img' aria-label='Yano-Yamamoto' {F}>" + ''.join(g) + "</svg>"

# ---------- 48+. Tarjetas nuevas (temas de práctica) ----------
def ueg():
    g = []
    # tubo esofágico visto de lado, distancias desde incisivos
    def tubo(x0, titulo, z, pl, dia, nota, col, circ=None):
        g.append(T(x0 + 70, 20, titulo, 12, 'middle', 700, 'var(--marino)'))
        y = lambda cm: 40 + (cm - 34) * 34
        g.append(f"<rect x='{x0+40}' y='{y(34)}' width='60' height='{y(42)-y(34)}' fill='#f3e2da' stroke='var(--fg-3)'/>")
        if circ is None:
            g.append(f"<rect x='{x0+40}' y='{y(z)}' width='60' height='{y(42)-y(z)}' fill='#e7907a'/>")
        else:
            g.append(f"<rect x='{x0+40}' y='{y(circ)}' width='60' height='{y(42)-y(circ)}' fill='#e7907a'/><rect x='{x0+64}' y='{y(z)}' width='16' height='{y(circ)-y(z)+2}' rx='4' fill='#e7907a'/>")
            g.append(f"<path d='M{x0+118} {y(circ)} v {y(pl)-y(circ)}' stroke='var(--acento)' stroke-width='2'/>" + T(x0 + 122, (y(circ)+y(pl))/2 + 4, 'C2', 9, 'start', 700, 'var(--acento)'))
            g.append(f"<path d='M{x0+138} {y(z)} v {y(pl)-y(z)}' stroke='var(--acento)' stroke-width='2'/>" + T(x0 + 142, (y(z)+y(pl))/2 + 4, 'M4', 9, 'start', 700, 'var(--acento)'))
        g.append(f"<rect x='{x0+40}' y='{y(pl)}' width='60' height='{y(42)-y(pl)}' fill='#d76a58'/>")
        for k in range(4):
            g.append(f"<line x1='{x0+48+k*14}' y1='{y(pl)+4}' x2='{x0+48+k*14}' y2='{y(42)}' stroke='#b9503f' stroke-width='3'/>")
        g.append(f"<line x1='{x0+30}' y1='{y(dia)}' x2='{x0+110}' y2='{y(dia)}' stroke='var(--marino)' stroke-width='4'/>")
        for cm in range(34, 43, 2):
            g.append(T(x0 + 34, y(cm) + 4, str(cm), 8.5, 'end', 500, 'var(--fg-3)'))
        if z == pl == dia:
            g.append(T(x0 + 114, y(z) + 4, 'Z = pliegues = diafragma', 8.5, 'start', 700, 'var(--marino)'))
        else:
            g.append(T(x0 + 104 if circ is None else x0 + 84, y(z) - 3 if circ else y(z) + 4, 'Z', 9, 'start', 700, 'var(--acento)'))
            if pl == dia:
                g.append(T(x0 + 114, y(pl) + 16, 'pliegues = diafragma', 8.5, 'start', 700, 'var(--marino)'))
            else:
                g.append(T(x0 + 104, y(pl) + 4, 'Z = pliegues' if z == pl else 'pliegues', 8.5, 'start', 700, '#b9503f'))
                g.append(T(x0 + 114, y(dia) + 4, 'diafragma', 8.5, 'start', 700, 'var(--marino)'))
        g.append(f"<rect x='{x0}' y='326' width='150' height='20' rx='10' fill='{col}'/>")
        g.append(T(x0 + 75, 340, nota, 9.5, 'middle', 700, 'var(--panel)'))
    tubo(10, 'Normal', 38, 38, 38, 'reparos al mismo nivel', '#2f7d5b')
    tubo(210, 'Hernia hiatal 3 cm', 38, 38, 41, 'diafragma − pliegues', '#b7791f')
    tubo(410, 'Barrett C2M4', 34.5, 38.5, 38.5, 'Z sobre los pliegues ≥ 1 cm', 'var(--rojo)', circ=36.5)
    g.append(T(300, 368, 'Cm desde incisivos · la unión real es el extremo proximal de los pliegues gástricos · lengüetas &lt; 1 cm = Z irregular: no biopsiar', 9, 'middle', 600, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 378' role='img' aria-label='Unión esofagogástrica: reparos, hernia y Barrett' {F}>" + ''.join(g) + "</svg>"

def ulcerahda():
    g = [f"<path d='{ESO}' fill='none' stroke='var(--fg-3)' stroke-width='2'/>",
         f"<path d='{STOM}' fill='var(--panel)' stroke='var(--fg-3)' stroke-width='2'/>",
         "<path d='M394 194 C410 186 425 178 440 176 C455 174 462 186 458 206 C454 230 440 250 420 262' fill='none' stroke='var(--fg-3)' stroke-width='18' stroke-linecap='round' stroke-opacity='.25'/>"]
    # arterias
    g.append("<path d='M230 20 C226 50 220 70 214 92' fill='none' stroke='#b3121b' stroke-width='4'/>")
    g.append(T(236, 30, 'a. gástrica izquierda', 9.5, 'start', 700, '#b3121b'))
    g.append("<path d='M470 150 C466 180 452 200 440 206' fill='none' stroke='#b3121b' stroke-width='4'/>")
    g.append(T(474, 146, 'a. gastroduodenal', 9.5, 'start', 700, '#b3121b'))
    for x, y, n in ((216, 98, '1'), (440, 200, '2'), (432, 182, '3'), (258, 214, '4')):
        g.append(f"<circle cx='{x}' cy='{y}' r='11' fill='var(--acento)' stroke='var(--panel)' stroke-width='2'/>" + T(x, y + 4, n, 11, 'middle', 700, 'var(--panel)'))
    leg = [('1', 'Curvatura menor alta', 'vaso grande: hemostasia difícil'), ('2', 'Bulbo, cara posterior', 'gastroduodenal: alto riesgo'),
           ('3', 'Bulbo, cara anterior', 'sangra menos; riesgo de perforación'), ('4', 'Incisura y antro', 'lo más frecuente')]
    for j, (n, a, b) in enumerate(leg):
        y = 300 + j * 24
        g.append(f"<circle cx='{20}' cy='{y}' r='8' fill='var(--acento)'/>" + T(20, y + 4, n, 9.5, 'middle', 700, 'var(--panel)'))
        g.append(T(34, y + 4, a + ': ', 9.5, 'start', 700, 'var(--marino)'))
        g.append(T(170, y + 4, b, 9.5, 'start', 500, 'var(--fg-2)'))
    g.append(f"<rect x='360' y='296' width='230' height='76' rx='10' fill='var(--panel-2)' stroke='var(--line-2)'/>")
    g.append(T(475, 316, 'Úlcera difícil', 11, 'middle', 700, 'var(--rojo)'))
    for j, s in enumerate(('≥ 2 cm, cráter profundo', 'cara posterior o curvatura menor alta', 'considerar OTSC y avisar a radiología')):
        g.append(T(475, 334 + j * 14, s, 9.5, 'middle', 600, 'var(--fg-2)'))
    return f"<svg viewBox='0 0 600 388' role='img' aria-label='Úlcera sangrante: localización y vaso' {F}>" + ''.join(g) + "</svg>"

def ulceragastrica():
    import math
    g = []
    for i, (t, col) in enumerate((('Aspecto benigno', '#2f7d5b'), ('Aspecto maligno', 'var(--rojo)'))):
        cx = 150 + i * 300; cy = 130; R = 95
        g.append(T(cx, 22, t, 13, 'middle', 700, col))
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{R}' fill='#eab4a2' stroke='var(--fg-3)'/>")
        for k in range(12):
            a = k * math.pi / 6
            if i == 0:
                g.append(f"<line x1='{cx+34*math.cos(a):.1f}' y1='{cy+30*math.sin(a):.1f}' x2='{cx+(R-6)*math.cos(a):.1f}' y2='{cy+(R-6)*math.sin(a):.1f}' stroke='#d98c78' stroke-width='5' stroke-linecap='round'/>")
            else:
                r0 = 52 + (k % 3) * 8
                g.append(f"<line x1='{cx+r0*math.cos(a):.1f}' y1='{cy+r0*math.sin(a):.1f}' x2='{cx+(R-6)*math.cos(a):.1f}' y2='{cy+(R-6)*math.sin(a):.1f}' stroke='#d98c78' stroke-width='5' stroke-linecap='round'/>")
                if k % 3 == 0:
                    g.append(f"<circle cx='{cx+r0*math.cos(a):.1f}' cy='{cy+r0*math.sin(a):.1f}' r='7' fill='#d98c78'/>")
        if i == 0:
            g.append(f"<ellipse cx='{cx}' cy='{cy}' rx='32' ry='28' fill='#f6efd8' stroke='#c98d7a' stroke-width='3'/>")
        else:
            pts = []
            for k in range(18):
                a = k * 2 * math.pi / 18; r = 40 + (8 if k % 2 else -4) + (k % 5)
                pts.append(f"{cx+r*math.cos(a):.1f},{cy+r*math.sin(a):.1f}")
            g.append(f"<polygon points='{' '.join(pts)}' fill='#c4685a' stroke='#8e3b30' stroke-width='3'/>")
            g.append(f"<ellipse cx='{cx+4}' cy='{cy-2}' rx='26' ry='20' fill='#eadcc0'/>")
            for dx, dy in ((-8, -4), (6, 6), (12, -8)):
                g.append(f"<circle cx='{cx+dx}' cy='{cy+dy}' r='4' fill='#c79d8a'/>")
    rows = [('Forma', 'redonda u oval', 'irregular'), ('Borde', 'liso, plano', 'sobreelevado, nodular'),
            ('Fondo', 'fibrina lisa', 'irregular, nodular'), ('Pliegues', 'convergen hasta el borde', 'en maza, fusionados o cortados')]
    for j, (a, b, c) in enumerate(rows):
        y = 252 + j * 16
        g.append(T(300, y, a, 9.5, 'middle', 700, 'var(--marino)'))
        g.append(T(150, y, b, 9.5, 'middle', 600, 'var(--fg-2)'))
        g.append(T(450, y, c, 9.5, 'middle', 600, 'var(--fg-2)'))
    g.append(T(300, 330, 'Toda úlcera gástrica: biopsias del borde y control a las 8–12 semanas hasta la cicatriz', 9.5, 'middle', 700, 'var(--rojo)'))
    return f"<svg viewBox='0 0 600 340' role='img' aria-label='Úlcera gástrica benigna frente a maligna' {F}>" + ''.join(g) + "</svg>"

def _colon(g, ox, oy, s, segs):
    """Marco colónico simplificado. segs: dict nombre -> color"""
    P = {'recto': f"M{ox+60*s} {oy+150*s} L{ox+60*s} {oy+125*s}",
         'sigma': f"M{ox+60*s} {oy+125*s} C{ox+60*s} {oy+108*s} {ox+82*s} {oy+112*s} {ox+92*s} {oy+100*s}",
         'desc': f"M{ox+92*s} {oy+100*s} L{ox+92*s} {oy+22*s}",
         'trans': f"M{ox+92*s} {oy+22*s} C{ox+70*s} {oy+40*s} {ox+30*s} {oy+40*s} {ox+10*s} {oy+22*s}",
         'asc': f"M{ox+10*s} {oy+22*s} L{ox+10*s} {oy+100*s}",
         'ciego': f"M{ox+10*s} {oy+100*s} L{ox+10*s} {oy+115*s}",
         'ileon': f"M{ox+10*s} {oy+100*s} C{ox+24*s} {oy+104*s} {ox+34*s} {oy+96*s} {ox+44*s} {oy+92*s}"}
    for k, d in P.items():
        g.append(f"<path d='{d}' fill='none' stroke='var(--line-2)' stroke-width='{11*s:.1f}' stroke-linecap='round'/>")
    for k, col in segs.items():
        if isinstance(col, tuple):
            col, dash = col
        else:
            dash = None
        extra = f" stroke-dasharray='{dash}'" if dash else ''
        g.append(f"<path d='{P[k]}' fill='none' stroke='{col}' stroke-width='{11*s:.1f}' stroke-linecap='round'{extra}/>")

def colitis():
    g = []
    R = '#c0392b'
    pan = [('E1 · proctitis', {'recto': R}), ('E2 · izquierda', {'recto': R, 'sigma': R, 'desc': R}),
           ('E3 · extensa', {'recto': R, 'sigma': R, 'desc': R, 'trans': R, 'asc': R, 'ciego': R})]
    g.append(T(300, 18, 'Colitis ulcerosa: extensión de Montreal (continua desde el recto)', 11.5, 'middle', 700, 'var(--marino)'))
    for i, (t, sg) in enumerate(pan):
        x = 40 + i * 190
        _colon(g, x, 30, .9, sg)
        g.append(T(x + 46, 180, t, 10.5, 'middle', 700, 'var(--marino)'))
    g.append(T(240, 196, 'E2 llega hasta el ángulo esplénico; E3 lo supera', 9, 'middle', 600, 'var(--fg-3)'))
    g.append("<line x1='10' y1='210' x2='590' y2='210' stroke='var(--line)'/>")
    g.append(T(300, 230, 'Patrón por distribución', 11.5, 'middle', 700, 'var(--marino)'))
    pat = [('Colitis ulcerosa', {'recto': R, 'sigma': R, 'desc': R}, 'continua, recto afectado, superficial'),
           ('Crohn', {'ileon': R, 'asc': (R, '6 8'), 'trans': (R, '5 9'), 'sigma': (R, '4 10')}, 'salteada, íleon, recto respetado'),
           ('Isquémica', {'desc': R}, 'segmentaria, ángulo esplénico, recto respetado'),
           ('Infecciosa', {'recto': '#b7791f', 'sigma': '#b7791f', 'desc': '#b7791f', 'trans': '#b7791f'}, 'aguda; pseudomembranas = C. difficile')]
    for i, (t, sg, d) in enumerate(pat):
        x = 30 + i * 145
        _colon(g, x, 240, .75, sg)
        g.append(T(x + 38, 375, t, 10.5, 'middle', 700, 'var(--marino)'))
        _wrap(g, x + 38, 390, d, 24, 8.8, 600)
    g.append(T(300, 432, 'En todo brote: descartar C. difficile y CMV · biopsias de cada segmento en frascos separados, también la mucosa normal', 9, 'middle', 600, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 442' role='img' aria-label='Patrones de colitis y extensión de Montreal' {F}>" + ''.join(g) + "</svg>"

def scenic():
    g = []
    MUC = '#e9b7a6'
    tipos = [('Polipoide pediculada', 'pedi', 'resecar; seguir vigilancia'), ('Polipoide sésil', 'sesil', 'resecar; seguir vigilancia'),
             ('No polipoide, borde nítido', 'nitido', 'resección endoscópica (EMR/ESD)'), ('No polipoide, borde mal definido', 'difuso', 'centro experto; evaluar colectomía'),
             ('Displasia invisible', 'invis', 'repetir con cromo HD en centro experto')]
    for i, (t, k, c) in enumerate(tipos):
        x0 = 10 + i * 118; base = 110
        g.append(f"<rect x='{x0}' y='{base}' width='106' height='14' fill='{MUC}'/><rect x='{x0}' y='{base+14}' width='106' height='10' fill='#f3e6c8'/>")
        if k == 'pedi':
            g.append(f"<rect x='{x0+48}' y='{base-36}' width='10' height='36' fill='{MUC}'/><circle cx='{x0+53}' cy='{base-46}' r='20' fill='#c96a5a'/>")
        elif k == 'sesil':
            g.append(f"<path d='M{x0+22} {base} C{x0+26} {base-50} {x0+80} {base-50} {x0+84} {base} Z' fill='#c96a5a'/>")
        elif k == 'nitido':
            g.append(f"<rect x='{x0+28}' y='{base-6}' width='50' height='8' rx='2' fill='#c96a5a'/>")
            g.append(f"<path d='M{x0+28} {base-14} v 26 M{x0+78} {base-14} v 26' stroke='var(--marino)' stroke-dasharray='3 2'/>")
        elif k == 'difuso':
            g.append(f"<defs><linearGradient id='scg' x1='0' x2='1'><stop offset='0' stop-color='#c96a5a' stop-opacity='0'/><stop offset='.3' stop-color='#c96a5a'/><stop offset='.7' stop-color='#c96a5a'/><stop offset='1' stop-color='#c96a5a' stop-opacity='0'/></linearGradient></defs>")
            g.append(f"<rect x='{x0+8}' y='{base-5}' width='90' height='7' fill='url(#scg)'/>")
            g.append(T(x0 + 53, base - 16, '?', 14, 'middle', 700, 'var(--rojo)'))
        else:
            g.append(f"<circle cx='{x0+53}' cy='{base+18}' r='4' fill='#7b4a8f'/>")
            g.append(T(x0 + 53, base - 14, 'solo en biopsia', 9, 'middle', 700, 'var(--fg-3)'))
        _wrap(g, x0 + 53, 148, t, 18, 9.5, 700, 'var(--marino)')
        _wrap(g, x0 + 53, 186, c, 20, 8.8, 600)
    g.append(f"<rect x='10' y='226' width='580' height='22' rx='11' fill='var(--marino)'/>")
    g.append(T(300, 241, 'Vigilar con colitis en remisión y buena preparación · cromoendoscopía (virtual o con tinte) en alta definición', 9.5, 'middle', 700, 'var(--panel)'))
    g.append(T(300, 266, 'SCENIC: describir como un pólipo esporádico (París), agregando borde nítido o mal definido y si hay ulceración', 9, 'middle', 500, 'var(--fg-3)'))
    return f"<svg viewBox='0 0 600 276' role='img' aria-label='SCENIC: displasia en EII' {F}>" + ''.join(g) + "</svg>"

def fotodoc():
    g = [T(150, 18, 'EDA: ≥ 10 imágenes (ESGE)', 12, 'middle', 700, 'var(--marino)')]
    g.append(f"<g transform='translate(-40,40) scale(.62)'><path d='{ESO}' fill='none' stroke='var(--fg-3)' stroke-width='3'/><path d='M192 10 L190 -30 M206 10 L208 -30' stroke='var(--fg-3)' stroke-width='3'/><path d='{STOM}' fill='var(--panel)' stroke='var(--fg-3)' stroke-width='3'/><path d='{DUO}' fill='none' stroke='var(--fg-3)' stroke-width='12' stroke-linecap='round' stroke-opacity='.5'/></g>")
    est = [(80, 10, '1'), (80, 26, '2'), (82, 58, '3'), (62, 70, '4'), (36, 112, '5'), (52, 150, '6'), (100, 102, '7'), (108, 152, '8'), (162, 140, '9'), (192, 128, '10')]
    for x, y, n in est:
        g.append(f"<circle cx='{x}' cy='{y+34}' r='8' fill='var(--acento)' stroke='var(--panel)' stroke-width='1.5'/>" + T(x, y + 37.5, n, 8.5, 'middle', 700, 'var(--panel)'))
    lst = ['esófago proximal', 'esófago distal', 'línea Z y diafragma', 'cardias (retroflexión)', 'fondo (retroflexión)', 'cuerpo, curvatura mayor',
           'cuerpo, curvatura menor', 'incisura', 'antro y píloro', 'bulbo y segunda porción']
    for j, s in enumerate(lst):
        g.append(T(210 if j < 5 else 210, 0, '', 1))
    for j, s in enumerate(lst):
        x = 18 + (j // 5) * 140; y = 232 + (j % 5) * 15
        g.append(T(x, y, f'{j+1}. {s}', 9, 'start', 600, 'var(--fg-2)'))
    g.append(T(150, 316, 'Más imágenes si hay Barrett (1 por cm) o atrofia extensa', 9, 'middle', 600, 'var(--fg-3)'))
    g.append(T(150, 330, 'Tiempo ≥ 7 min en la primera EDA', 9, 'middle', 700, 'var(--rojo)'))
    g.append("<line x1='300' y1='10' x2='300' y2='336' stroke='var(--line)'/>")
    g.append(T(450, 18, 'Colonoscopía: probar el ciego', 12, 'middle', 700, 'var(--marino)'))
    _colon(g, 380, 30, 1.0, {})
    pc = [(390, 145, 'A'), (395, 128, 'B'), (430, 122, 'C'), (440, 172, 'D')]
    for x, y, n in pc:
        g.append(f"<circle cx='{x}' cy='{y}' r='8' fill='var(--acento)' stroke='var(--panel)' stroke-width='1.5'/>" + T(x, y + 3.5, n, 8.5, 'middle', 700, 'var(--panel)'))
    lc = ['A. orificio apendicular', 'B. válvula ileocecal', 'C. íleon terminal (si se intuba)', 'D. recto en retroflexión', 'más cada lesión, antes y después de resecar']
    for j, s in enumerate(lc):
        g.append(T(330, 226 + j * 15, s, 9, 'start', 600, 'var(--fg-2)'))
    g.append(T(450, 316, 'Intubación cecal ≥ 95 % documentada', 9, 'middle', 600, 'var(--fg-3)'))
    g.append(T(450, 330, 'Retiro ≥ 8 min (ACG/ASGE 2024)', 9, 'middle', 700, 'var(--rojo)'))
    return f"<svg viewBox='0 0 600 340' role='img' aria-label='Fotodocumentación en EDA y colonoscopía' {F}>" + ''.join(g) + "</svg>"

NUEVOS2 = {
 'ueg': ('hill', {"id": "ueg", "n": "Unión esofagogástrica: reparos, hernia hiatal y Barrett", "seg": "eso", "b": "b2",
   "que": "Los tres reparos que se miden en cm desde los incisivos y cómo distinguir hernia, línea Z irregular y Barrett.",
   "h": ["Reparo o hallazgo", "Cómo se define", "Qué informar"],
   "r": [["Unión EG", "Extremo proximal de los pliegues gástricos (con insuflación mínima)", "cm desde incisivos"],
         ["Línea Z", "Unión escamocolumnar: mucosa pálida frente a salmón", "cm; regular o irregular"],
         ["Pinzamiento diafragmático", "Impronta del hiato; se acentúa al inspirar", "cm desde incisivos"],
         ["Hernia hiatal", "Pliegues gástricos sobre el diafragma: distancia diafragma − unión EG", "Longitud axial en cm; Hill en retroflexión"],
         ["Línea Z irregular", "Lengüetas salmón &lt; 1 cm sobre la unión EG", "No biopsiar de rutina"],
         ["Barrett", "Mucosa columnar ≥ 1 cm sobre la unión EG", "Praga C y M; Seattle"]],
   "uso": "Medir siempre los tres reparos; si coinciden, la unión es normal. La hernia se informa en cm y con Hill.",
   "ojo": "Con mucha insuflación los pliegues se aplanan y la unión parece más baja: se sobrestima el Barrett.",
   "ref": "Sharma P et al. Gastroenterology 2006 (Praga) · Shaheen NJ et al. ACG 2022 · Weusten BLAM et al. ESGE 2023 · Gyawali CP et al. Lyon 2.0, Gut 2024.",
   "k": "unión esofagogástrica línea z hernia hiatal pinzamiento diafragmático barrett corto", "svg": ueg()}),
 'ulcerahda': ('forrest', {"id": "ulcerahda", "n": "Úlcera sangrante: localización, vaso y úlcera difícil", "seg": "duo", "b": "b4",
   "que": "Dónde sangran las úlceras más peligrosas y qué vaso hay debajo.",
   "h": ["Sitio", "Vaso", "Implicancia"],
   "r": [["Bulbo duodenal, cara posterior", "Arteria gastroduodenal", "Alto riesgo de resangrado; hemostasia difícil"],
         ["Curvatura menor alta", "Ramas de la gástrica izquierda", "Vaso de gran calibre"],
         ["Bulbo, cara anterior", "Vasos pequeños", "Sangra menos; riesgo de perforación"],
         ["Úlcera ≥ 2 cm o cráter profundo", "—", "Más resangrado: considerar OTSC y aviso precoz a radiología intervencionista"]],
   "uso": "Úlcera difícil (grande, profunda, posterior): planificar el rescate antes de empezar. Hemostasia con dos métodos o clip mecánico; adrenalina nunca sola.",
   "ojo": "Si no se encuentra el origen: revisar cardias en retroflexión, cuello de la hernia (Cameron), segunda porción y papila (hemobilia).",
   "ref": "Gralnek IM et al. ESGE 2021 · Laine L et al. ACG 2021 · Barkun AN et al. Ann Intern Med 2019.",
   "k": "úlcera sangrante gastroduodenal gástrica izquierda bulbo posterior otsc cameron dieulafoy", "svg": ulcerahda()}),
 'ulceragastrica': ('sakita', {"id": "ulceragastrica", "n": "Úlcera gástrica: aspecto benigno frente a maligno", "seg": "est", "b": "b3",
   "que": "Rasgos que hacen sospechar cáncer en una úlcera gástrica.",
   "h": ["Rasgo", "Benigna", "Maligna"],
   "r": [["Forma", "Redonda u oval, regular", "Irregular"], ["Borde", "Liso, plano, bien definido", "Sobreelevado, nodular, mamelonado"],
         ["Fondo", "Fibrina lisa y limpia", "Sucio, irregular, nodular"],
         ["Pliegues", "Convergen regulares hasta el borde", "En maza, fusionados, cortados en seco"],
         ["Mucosa vecina", "Normal o edematosa", "Rígida; línea de demarcación con IEE"]],
   "uso": "Toda úlcera gástrica: biopsias del borde (al menos 4–6) y EDA de control a las 8–12 semanas con IBP hasta documentar la cicatriz.",
   "ojo": "Un cáncer incipiente tipo 0-III o 0-IIc con úlcera puede cicatrizar con IBP: la cicatrización no descarta malignidad.",
   "ref": "Banerjee S et al. ASGE 2010 · Sakita T, Miwa T 1973 · ACHED 2025.",
   "k": "úlcera gástrica maligna benigna pliegues convergentes biopsia control", "svg": ulceragastrica()}),
 'colitis': ('mayo', {"id": "colitis", "n": "Patrones de colitis y extensión de Montreal", "seg": "col", "b": "b7",
   "que": "Distribución que orienta a colitis ulcerosa, Crohn, isquemia o infección, y extensión de la colitis ulcerosa.",
   "h": ["Patrón", "Distribución", "Pistas"],
   "r": [["Colitis ulcerosa", "Continua desde el recto (E1 proctitis · E2 hasta ángulo esplénico · E3 más allá)", "Superficial, friable; parche cecal o ileítis por reflujo leve pueden verse"],
         ["Crohn", "Salteada; íleon frecuente; recto a menudo respetado", "Aftas, úlceras longitudinales, empedrado, estenosis, perianal"],
         ["Isquémica", "Segmentaria en zonas limítrofes (ángulo esplénico, unión rectosigmoidea)", "Inicio brusco, edad avanzada, mucosa violácea, signo de la banda única"],
         ["Infecciosa", "Variable, aguda", "Pseudomembranas (C. difficile); úlceras en sacabocados (CMV); amebas en ciego"]],
   "uso": "En todo brote, descartar C. difficile y, si es grave o refractario, CMV por biopsia. Biopsias de cada segmento, en frascos separados, incluida la mucosa de aspecto normal.",
   "ojo": "Colitis aguda grave: solo rectosigmoidoscopia con poca insuflación; la colonoscopia completa aumenta el riesgo de perforación.",
   "ref": "Satsangi J et al. Gut 2006 (Montreal) · Magro F et al. ECCO-ESGAR 2019 · Brandt LJ et al. ACG 2015 (isquemia).",
   "k": "montreal extensión colitis ulcerosa crohn isquémica infecciosa difficile cmv", "svg": colitis()}),
 'scenic': ('mayo', {"id": "scenic", "n": "SCENIC: descripción y manejo de la displasia en EII", "seg": "col", "b": "b7",
   "que": "Cómo describir la displasia en colitis y qué hacer según su aspecto.",
   "h": ["Tipo", "Descripción", "Conducta"],
   "r": [["Polipoide", "Pediculada o sésil (París 0-Ip, 0-Is)", "Resección endoscópica completa y seguir vigilancia"],
         ["No polipoide, borde nítido", "0-IIa, IIb o IIc delimitada", "Resección endoscópica (EMR o ESD) si es completa"],
         ["No polipoide, borde mal definido", "Sin límites claros", "Centro experto; discutir colectomía"],
         ["Invisible", "Solo en biopsias aleatorias", "Repetir con cromoendoscopía de alta definición por experto"]],
   "uso": "Vigilancia desde 8 años del inicio con colitis en remisión y buena preparación; con colangitis esclerosante, anual desde el diagnóstico.",
   "ojo": "Los pseudopólipos múltiples dificultan la vigilancia: considerar intervalo corto.",
   "ref": "Laine L et al. SCENIC. Gastroenterology 2015;148:639-51 · Gordon H et al. ECCO 2023 (cáncer en EII).",
   "k": "scenic displasia eii vigilancia cromoendoscopía colitis", "svg": scenic()}),
 'fotodoc': ('iee', {"id": "fotodoc", "n": "Fotodocumentación: estaciones en EDA y colonoscopía", "seg": "gen", "b": "b0",
   "que": "Imágenes mínimas que prueban que el examen fue completo.",
   "h": ["Examen", "Imágenes mínimas", "Indicador"],
   "r": [["EDA", "≥ 10: esófago proximal y distal, línea Z, cardias y fondo en retroflexión, cuerpo (curvatura mayor y menor), incisura, antro, duodeno", "≥ 90 % de los informes · tiempo ≥ 7 min"],
         ["EDA con Barrett", "Una imagen por cm de Barrett más las lesiones", "≥ 1 min por cm de inspección"],
         ["Colonoscopía", "Orificio apendicular, válvula ileocecal (o íleon), recto en retroflexión y cada lesión antes y después de resecar", "Intubación cecal ≥ 95 % · retiro ≥ 8 min"]],
   "uso": "Mismas estaciones y mismo orden en todos los exámenes: facilita la auditoría y la comparación en la siguiente endoscopía.",
   "ojo": "Una foto del ciego sin el orificio apendicular ni la válvula no prueba la intubación cecal.",
   "ref": "Bisschops R et al. ESGE UGI performance measures. Endoscopy 2016;48:843-64 (actualización 2025) · Rex DK et al. ACG/ASGE 2024.",
   "k": "fotodocumentación fotos estaciones calidad ciego tiempo de retiro", "svg": fotodoc()}),
}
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
for _f in (forrest, hill, nice, haggitt, mayo, boston, zargar, sakita, spigelman, sescd,
           asa, aldrete, gbs, rockall, oakland, lewis, smsa, mallampati, erefs, kodsi, varices, jes,
           kyoto, eggim, olga, ached, mesda, wasp, gastropatia, tnegastrico, marsh, saurin, yano):
    idx[_f.__name__]['svg'] = _f()
if not any(r[0]=='II-O' for r in idx['kudo']['r']):
    idx['kudo']['r'].insert(2, ['II-O', 'Abierto: criptas redondas dilatadas con moco', 'Lesión serrada sésil'])
if not any(r[0].startswith('Tamaño (japonesa)') for r in idx['varices']['r']):
    idx['varices']['r'].insert(1, ['Tamaño (japonesa)', 'F1 rectas y pequeñas · F2 tortuosas, &lt; 1/3 de la luz · F3 en rosario, &gt; 1/3 de la luz', 'F2–F3 equivalen a grandes; graduar con el esófago insuflado'])  # F1 rectas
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
lista = [c for c in d['clasif'] if c['id'] not in nuevos and c['id'] not in ('ueg','ulcerahda','ulceragastrica','colitis','scenic','fotodoc')]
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
# tarjetas nuevas: después del id indicado
for _id, (_tras, _e) in NUEVOS2.items():
    out = [c for c in out if c['id'] != _id]
    _k = [c['id'] for c in out].index(_tras)
    _desp = 1
    while _k + _desp < len(out) and out[_k + _desp]['id'] in NUEVOS2: _desp += 1
    out.insert(_k + _desp, _e)
d['clasif'] = out
P.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
print(len(out), [c['id'] for c in out if c.get('svg')])
