"""Convierte un PDF a Markdown bruto con pymupdf4llm (las mismas opciones que conv.py de Programas 29N).

Uso: python -I pipeline/conv_uno.py <pdf> <salida.raw.md>

El bruto depende de la versión de pymupdf4llm: las limpiezas de <eleccion>/proceso/limpia/ se escribieron sobre
el bruto de pymupdf4llm 2.1 (con pymupdf 2.1 y pymupdf_layout 2.1). Ver pipeline/README.md.
"""
import sys, site, pathlib
sys.path.append(site.getusersitepackages())  # psutil vive en el site de usuario y -I lo excluye
import importlib.metadata
import pymupdf4llm

VERSION = '2.1'  # la de las limpiezas de 2023 y 2026; con 2.3 cambia el bruto del PP de 2023
v = importlib.metadata.version('pymupdf4llm')
if v != VERSION:
    print(f'aviso: pymupdf4llm {v}; las limpiezas se escribieron sobre el bruto de pymupdf4llm {VERSION} '
          '(pip install -r pipeline/requisitos.txt)', file=sys.stderr)

pdf, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
md = pymupdf4llm.to_markdown(str(pdf), ignore_images=True, ignore_graphics=True, show_progress=False,
                             use_ocr=False, header=False, footer=False)
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(md, encoding='utf-8')
print(pdf.name, len(md), 'caracteres')
