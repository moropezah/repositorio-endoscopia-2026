#!/usr/bin/env python3
"""Ensambla quiz/index.html (Módulo 05) desde la plantilla y el banco de preguntas.

  fuentes/quiz/plantilla.html   · motor del quiz (estudio, examen, flashcards, progreso, temario, siglas, exportar)
  fuentes/quiz/banco/*.js       · preguntas, un archivo por grupo de bloques (const Q1..Q6 = [...])
  fuentes/quiz/config.json      · URL del Apps Script y clave (opcional; también se configura desde la app)

Valida cada pregunta con Node (ids únicos, respuesta correcta en rango, "por qué no" para cada distractor).
Uso: python3 fuentes/quiz/actualizar.py
"""
import json, pathlib, subprocess, sys

RAIZ = pathlib.Path(__file__).resolve().parents[2]
F = RAIZ / "fuentes/quiz"

TMAP = {
    "Calidad y periprocedimiento": [0, "BA"], "Sedación y preparación": [1, "BA"],
    "Esófago": [2, "AL"], "Estómago": [3, "AL"], "Duodeno y hemorragia alta": [4, "AL"],
    "Intestino delgado y cápsula": [5, "ID"],
    "Pólipos y resección": [6, "CO"], "Vigilancia, EII y hemorragia baja": [7, "CO"],
}

SIG = [
    ["ACG", "American College of Gastroenterology"], ["ACHED", "Asociación Chilena de Endoscopía Digestiva"],
    ["ACOD", "Anticoagulante oral directo"], ["ADR", "Tasa de detección de adenomas"], ["APC", "Coagulación con argón plasma"],
    ["ASA", "American Society of Anesthesiologists (estado físico)"], ["ASGE", "American Society for Gastrointestinal Endoscopy"],
    ["BBPS", "Escala de preparación de Boston"], ["CE", "Cápsula endoscópica"], ["CPRE", "Colangiopancreatografía retrógrada endoscópica"],
    ["DAG / DBG", "Displasia de alto / bajo grado"], ["EDA", "Endoscopía digestiva alta"], ["EET", "Terapia endoscópica de erradicación"],
    ["EGGIM", "Endoscopic Grading of Gastric Intestinal Metaplasia"], ["EII", "Enfermedad inflamatoria intestinal"],
    ["EMR", "Resección endoscópica mucosa"], ["EoE", "Esofagitis eosinofílica"], ["EREFS", "Edema, anillos, exudados, surcos, estenosis"],
    ["ESD", "Disección endoscópica submucosa"], ["ESGE", "Sociedad Europea de Endoscopía Gastrointestinal"],
    ["GBS", "Glasgow-Blatchford"], ["GLP-1", "Péptido similar al glucagón tipo 1"], ["HBPM", "Heparina de bajo peso molecular"],
    ["HDA / HDB", "Hemorragia digestiva alta / baja"], ["IBP", "Inhibidor de la bomba de protones"],
    ["IEE", "Endoscopía de imagen mejorada"], ["JNET", "Japan NBI Expert Team"], ["LA", "Clasificación de Los Ángeles"],
    ["LST", "Lesión de extensión lateral"], ["MAPS", "Management of Precancerous conditions and lesions in the Stomach"],
    ["NBI", "Imagen de banda estrecha"], ["NICE", "NBI International Colorectal Endoscopic"],
    ["OLGA / OLGIM", "Estadificación de gastritis (atrofia / metaplasia intestinal)"], ["OTSC", "Clip sobre el endoscopio"],
    ["PAF", "Poliposis adenomatosa familiar"], ["PEG", "Polietilenglicol"], ["SSL", "Lesión serrada sésil"],
    ["TIPS", "Derivación portosistémica intrahepática transyugular"], ["USMSTF", "US Multi-Society Task Force on Colorectal Cancer"],
    ["BRTO", "Obliteración transvenosa retrógrada con balón"], ["CEP", "Colangitis esclerosante primaria"],
    ["ENETS", "European Neuroendocrine Tumor Society"], ["FNB", "Aguja de biopsia guiada por ecoendoscopía"],
    ["GIST", "Tumor del estroma gastrointestinal"], ["GOV / IGV", "Várices gastroesofágicas / gástricas aisladas (Sarin)"],
    ["IPCL", "Asas capilares intrapapilares"], ["JES", "Japan Esophageal Society"], ["LCI", "Linked color imaging"],
    ["MESDA-G", "Algoritmo de diagnóstico simple por magnificación para cáncer gástrico incipiente"],
    ["PIVI", "Preservation and Incorporation of Valuable endoscopic Innovations (ASGE)"], ["RAC", "Vénulas colectoras en disposición regular"],
    ["RDI", "Red dichromatic imaging"], ["SCENIC", "Consenso internacional de vigilancia de displasia en EII"],
    ["SES-CD", "Simple Endoscopic Score for Crohn's Disease"], ["TNE", "Tumor neuroendocrino"], ["TXI", "Texture and color enhancement imaging"],
    ["UCEIS", "Ulcerative Colitis Endoscopic Index of Severity"],
]

VALIDA = r"""
const fs=require('fs');const files=process.argv.slice(1);let src=files.map(f=>fs.readFileSync(f,'utf8')).join('\n');
const qs=[...src.matchAll(/const (Q\d+)\s*=/g)].map(m=>m[1]);src+='\nmodule.exports=['+qs.map(q=>'...'+q).join(',')+'];';const m={exports:{}};new Function('module',src)(m);
const T=JSON.parse(process.env.TMAP);const ids=new Set();const err=[];
for(const q of m.exports){
  if(ids.has(q.id))err.push('id repetido '+q.id);ids.add(q.id);
  for(const k of ['id','b','t','n','md','q','o','c','e','w','p','r'])if(q[k]===undefined)err.push(q.id+': falta '+k);
  if(!['BA','AL','ID','CO'].includes(q.b))err.push(q.id+': bloque '+q.b);
  if(!['R','F','S'].includes(q.n))err.push(q.id+': nivel '+q.n);
  if(!['E','X'].includes(q.md))err.push(q.id+': modo '+q.md);
  if(!T[q.t])err.push(q.id+': tema desconocido '+q.t);else if(T[q.t][1]!==q.b)err.push(q.id+': grupo no coincide con el tema');
  if(!(q.c>=0&&q.c<q.o.length))err.push(q.id+': c fuera de rango');
  const wk=Object.keys(q.w).map(Number);
  if(wk.includes(q.c))err.push(q.id+': w explica la correcta');
  for(let i=0;i<q.o.length;i++)if(i!==q.c&&!wk.includes(i))err.push(q.id+': falta w['+i+']');
}
const by={};m.exports.forEach(q=>{by[q.t]=(by[q.t]||0)+1});
console.log(JSON.stringify({n:m.exports.length,err,by,E:m.exports.filter(q=>q.md==='E').length}));
"""


def main():
    banco = sorted((F / "banco").glob("*.js"))
    import os
    r = subprocess.run(["node", "-e", VALIDA, *map(str, banco)], capture_output=True, text=True,
                       env={**os.environ, "TMAP": json.dumps(TMAP, ensure_ascii=False)})
    if r.returncode:
        sys.exit(r.stderr)
    info = json.loads(r.stdout)
    if info["err"]:
        sys.exit("Errores en el banco:\n  " + "\n  ".join(info["err"]))

    cfg = {"api": "", "token": "endoscopia-2026"}
    if (F / "config.json").exists():
        cfg.update(json.loads((F / "config.json").read_text(encoding="utf-8")))

    html = (F / "plantilla.html").read_text(encoding="utf-8")
    datos = "\n".join(p.read_text(encoding="utf-8") for p in banco)
    html = html.replace("<!-- BANCO -->", "<script>\n" + datos + "\n</script>", 1)
    import re as _re
    qs = _re.findall(r"const (Q\d+)\s*=", datos)
    html = _re.sub(r"const ALL=\[[^\]]*\]", "const ALL=[" + ",".join("..." + q for q in qs) + "]", html, count=1)
    html = html.replace("__N__", str(info["n"]))
    html = html.replace("__API__", cfg["api"]).replace("__TOKEN__", cfg["token"])
    html = html.replace("__TMAP__", json.dumps(TMAP, ensure_ascii=False))
    html = html.replace("__SIG__", json.dumps(SIG, ensure_ascii=False))
    for ph in ("__N__", "__API__", "__TOKEN__", "__TMAP__", "__SIG__", "<!-- BANCO -->"):
        assert ph not in html, ph

    out = RAIZ / "quiz/index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"quiz/index.html: {info['n']} casos ({info['E']} estudio, {info['n']-info['E']} examen) · "
          f"{len(info['by'])} temas · {len(html)//1024} KB · nube: {'configurada' if cfg['api'] else 'sin configurar'}")


if __name__ == "__main__":
    main()
