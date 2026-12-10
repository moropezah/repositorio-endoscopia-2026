# Repositorio Endoscopia 2026

Sitio de estudio de endoscopia digestiva para el postgrado de Gastroenterología de la Universidad de los Andes (Clínica Dávila / Clínica Universidad de los Andes). Autoría, compilación y edición: **Dr. Moisés Oropeza**.

Sitio estático (GitHub Pages), instalable como app y usable sin conexión. Sin compilación: cada módulo se regenera con un script de Python desde `fuentes/`.

Paleta índigo `#2b2a6b` y azafrán `#b7791f`; tipografía Newsreader (títulos), Manrope (texto) y DM Mono (cifras).

## Contenido

| Módulo | Qué es |
|---|---|
| 01 · Guía de estudio (`guia-2026.html`) | 8 bloques de semiología endoscópica por segmento, con «qué cambió», algoritmos, perlas, casos, flashcards y preguntas |
| 02 · Consulta rápida (`index.html#rapida`) | 18 tarjetas: antitrombóticos, ayuno y GLP-1, dosis de sedación, preparación, simeticona, Boston, Los Ángeles/Lyon, Barrett, EoE, várices, ACHED 2025, HDA, cápsula, técnica de polipectomía, intervalos, EII, HDB, calidad |
| 03 · Atlas de clasificaciones (`index.html#atlas`) | 45 clasificaciones por segmento (18 con esquema), con tabla, uso clínico, trampas, referencia, esquemas propios (mapa por segmento, Sydney, Seattle y Praga, Kimura, Borrmann, París, LST, cromoendoscopia, Los Ángeles, Hill, Forrest, NICE, JNET, Kudo, Haggitt y Kikuchi, Mayo, Boston) y enlaces a la guía y a la calculadora |
| 04 · Calculadoras (`calc/`) | Sedación por peso, edad y ASA; plan de preparación; Boston; Aldrete; antitrombóticos; Barrett; ACHED 2025 vs MAPS III; Glasgow-Blatchford; Rockall; Spigelman; post-polipectomía USMSTF/ESGE; SMSA; Oakland |
| 05 · Informes (`informes/`) | 14 plantillas de informe (5 de EDA, 9 de colonoscopía) con selectores de scores, vista previa, copiar por campo e imprimir |
| 06 · Quiz (`quiz/`) | 103 casos clínicos con explicación de cada distractor, modo estudio y examen, flashcards, progreso y exportación |

### Bloques de la guía

| Bloque | Tema |
|---|---|
| 0 | Calidad, sistemática de examen, documentación, antitrombóticos, GLP-1, profilaxis |
| 1 | Sedación (ESGE/ESGENA 2026) y preparación de alta, colon y cápsula (USMSTF 2025, simeticona) |
| 2 | Esófago: Lyon 2.0, Los Ángeles, Hill, Barrett (Praga, Seattle, intervalos), EoE, várices, cáusticos |
| 3 | Estómago: ACHED 2025, Sydney, OLGA/OLGIM, Kimura-Takemoto, EGGIM, Kyoto, MESDA-G, MAPS III |
| 4 | Duodeno y hemorragia alta: ESGE 2026, Glasgow-Blatchford, Forrest, Baveno VII, celíaca, Spigelman |
| 5 | Intestino delgado: cápsula, retención, enteroscopía, Saurin, Yano-Yamamoto, Lewis |
| 6 | Pólipos: París, LST, NICE, JNET, Kudo, WASP, técnica (ESGE 2024), pT1 |
| 7 | Vigilancia post-polipectomía (USMSTF 2020 vs ESGE 2020), EII, hemorragia baja |

## Estructura de archivos

```
index.html          · portada (#inicio), consulta rápida (#rapida), atlas (#atlas), fuentes (#fuentes)
calc/index.html     · módulo 04, calculadoras (autocontenido; se edita directamente: arreglos CALCS y META)
quiz/index.html     · módulo 05, GENERADO por fuentes/quiz/actualizar.py — no editar a mano
guia-2026.html      · módulo 01, GENERADO por fuentes/guia/actualizar.py — no editar a mano
buscador.js, buscador.css, buscador-indice.json · buscador global (índice GENERADO)
manifest.webmanifest, sw.js, icons/   · app instalable (funciona sin conexión)
fuentes/guia/
  bloques.json      · orden, grupos y estado de los bloques
  bloques/bNN_*.html· un archivo por bloque (empieza con <h2 id="bN">)
  perlas.txt        · cajas de perlas
  estilos.css, extra.css, pwa.css, guia.js · diseño y comportamiento
  actualizar.py     · ensambla guia-2026.html
fuentes/rapida/rapida.html          · contenido del módulo 02
fuentes/atlas/clasificaciones.json  · datos del módulo 03 (segmentos y clasificaciones)
fuentes/repositorio/actualizar.py   · inserta 02 y 03 en index.html y recalcula las cifras de la portada
fuentes/quiz/plantilla.html     · motor del quiz
fuentes/quiz/banco/*.js         · preguntas (Q1–Q6)
fuentes/quiz/actualizar.py      · valida el banco con Node y genera quiz/index.html
fuentes/quiz/Code.gs, INSTRUCCIONES.md · conexión opcional con Google Sheets
fuentes/buscador/actualizar.py  · regenera buscador-indice.json
.nojekyll           · evita el procesamiento Jekyll en GitHub Pages
```

## Cómo actualizar

| Cambio | Dónde | Luego |
|---|---|---|
| Escribir o corregir un bloque | `fuentes/guia/bloques/bNN_*.html` (y `bloques.json` si es nuevo) | `python3 fuentes/guia/actualizar.py` |
| Perlas | `fuentes/guia/perlas.txt` | `python3 fuentes/guia/actualizar.py` |
| Consulta rápida | `fuentes/rapida/rapida.html` | `python3 fuentes/repositorio/actualizar.py` |
| Agregar o corregir una clasificación | `fuentes/atlas/clasificaciones.json` (campos `id`, `n`, `seg`, `b`, `que`, `h`, `r`, `uso`, `ojo`, `ref`, `k`; opcionales `calc` y `svg`) | `python3 fuentes/repositorio/actualizar.py` |
| Plantillas de informe | `fuentes/informes/plantillas.js` (`[corchetes]` = dato manual, `{LLAVES}` = selector) | `python3 fuentes/informes/construir.py` |
| Esquemas SVG del atlas | `fuentes/atlas/herramientas/esquemas.py` | ese script y luego `python3 fuentes/repositorio/actualizar.py` |
| Calculadoras | `calc/index.html` (arreglos `CALCS` y `META`) | `python3 fuentes/repositorio/actualizar.py` (cifras y buscador) |
| Preguntas del quiz | `fuentes/quiz/banco/*.js` | `python3 fuentes/quiz/actualizar.py` y luego `fuentes/repositorio/actualizar.py` |
| Portada | `index.html` (fuera de las marcas RAPIDA, ATLAS:DATOS y CIFRAS) | — |
| Nueva versión de la app | subir la versión de `CACHE` en `sw.js` | — |

Cuando salga una guía nueva: actualizar el bloque (tabla «Qué cambió»), la tarjeta de consulta rápida, la clasificación del atlas y la calculadora que la use; la referencia va en cada uno.

## Supuestos de esta versión

- **«HET 2025»** se interpretó como la guía ACHED 2025 de cáncer gástrico incipiente y vigilancia de condiciones premalignas (Latorre et al., Gastroenterol Hepatol 2025).
- **Dosis de sedación** orientativas para el adulto, tituladas a efecto. El texto completo de ESGE/ESGENA 2026 no estaba disponible: las cifras siguen ESGE 2015 (NAAP) y ASGE 2018 con los cambios conceptuales de 2026. Remimazolam se incluye aunque su disponibilidad en Chile es limitada.
- **Sin fotografías endoscópicas**: esquemas propios. El material de atlas comerciales no se redistribuye.
- **Vigilancia post-polipectomía**: no hay guía chilena; se presentan USMSTF 2020 y ESGE 2020 lado a lado.

## Publicar en GitHub Pages

1. **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main` / `(root)` → Save** (GitHub Pages gratuito requiere repositorio público).
2. En 1–2 minutos queda en `https://moropezah.github.io/repositorio-endoscopia-2026/`.

## Fuentes principales

ESGE UGI performance measures 2025 · ACG/ASGE quality indicators 2024 (colonoscopía) y 2025 (EDA) · BSG/ESGE antitrombóticos 2021 · ESGE/ESGENA sedación 2026 · USMSTF preparación 2025 · Lyon 2.0 · ESGE Barrett 2023 · ACG Barrett 2022 · AGA Barrett 2024–2025 · consenso EoE 2022 · Baveno VII · ACHED 2025 · MAPS III 2025 · ESGE úlcera sangrante 2026 · ACG 2021 · ESGE cápsula y enteroscopía 2022 · ESGE polipectomía 2024 · USMSTF 2020 · ESGE 2020 · BSG 2019 · ECCO 2023 · ACG 2023 hemorragia baja. Referencias completas al final de cada bloque.
