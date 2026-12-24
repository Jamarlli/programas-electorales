"""Limpia el Markdown bruto de un programa y lo deja en <eleccion>/proceso/markdown/<CLAVE>_<año>_programa.md.

Uso: python -I pipeline/limpia_uno.py <eleccion> <id_partido> <bruto.raw.md>

Aplica la limpieza genérica de clean.py y, entre medias, la propia del programa:
<eleccion>/proceso/limpia/<id>.py, con una función limpiar(lineas) -> lineas y, opcionalmente,
DROP = (regex, ...) con líneas que se quitan enteras (cabeceras, pies, números de página).
Si la limpieza necesita leer el PDF, declara PDF = None y lo usa dentro de sus funciones: limpia_uno.py le pone
la ruta del campo pdf de partidos.json antes de llamar a limpiar(), para que no se repita en dos sitios.
Los datos del partido (nombre, fuente…) salen de <eleccion>/proceso/partidos.json y la elección, de elecciones.json.
"""
import sys, hashlib, pathlib, importlib.util
aqui = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(aqui))
from clean import generic_pre, join_broken, generic_post
from eleccion import argumento
import pymupdf

E = argumento(__doc__)
if len(sys.argv) != 4:
    sys.exit(__doc__)
pid, raw = sys.argv[2], pathlib.Path(sys.argv[3])
P = E.partido(pid)
spec = importlib.util.spec_from_file_location(f'limpia_{pid}', E.proceso / 'limpia' / f'{pid}.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
if hasattr(mod, 'PDF'):
    mod.PDF = E.pdf(P)

lines = generic_pre(raw.read_text(encoding='utf-8'))
lines = mod.limpiar(lines)
lines = '\n'.join(lines).split('\n')
lines = join_broken(lines)
body = generic_post(lines, getattr(mod, 'DROP', ()))
if not body.startswith('# '):
    sys.exit('El Markdown limpio debe empezar por «# Título del programa».')
titulo = body.split('\n', 1)[0][2:].strip()

pdf = E.pdf(P)
sha = hashlib.sha256(pdf.read_bytes()).hexdigest()
pags = pymupdf.open(pdf).page_count
q = lambda s: s.replace('"', "'")
# Programas escaneados: el campo pdf apunta a la copia con capa de texto hecha con OCR
# (<eleccion>/proceso/ocr/), y ocr = {"original": <ruta del PDF tal cual se bajó>, "herramienta": "..."}.
O = P.get('ocr')
if O:
    sha_o = hashlib.sha256((E.pdf({'pdf': O['original']})).read_bytes()).hexdigest()
    ocr = f'pdf_original: "{O["original"]}"\nsha256_pdf_original: "{sha_o}"\n'
    conv = f"OCR ({q(O['herramienta'])}) + pymupdf4llm (sin imagenes) + limpieza: union de palabras y parrafos partidos, indice y cabeceras eliminados, jerarquia de titulos normalizada"
else:
    ocr = ''
    conv = "pymupdf4llm (sin OCR, sin imagenes) + limpieza: union de palabras y parrafos partidos, indice y cabeceras eliminados, jerarquia de titulos normalizada"
head = f"""---
partido: "{q(P['partido'])}"
titulo: "{q(titulo)}"
eleccion: "{E.cabecera()}"
fuente_pdf: "{P['fuente']}"
tipo_fuente: "{q(P['tipo_fuente'])}"
paginas_pdf: {pags}
sha256_pdf: "{sha}"
fecha_descarga: "{P['descarga']}"
{ocr}conversion: "{conv}"
---

"""
dst = E.markdown(P['clave'])
dst.parent.mkdir(parents=True, exist_ok=True)
dst.write_text(head + body, encoding='utf-8', newline='\n')
print(f'{dst.name}: {len(body.split())} palabras, {pags} páginas del PDF')
