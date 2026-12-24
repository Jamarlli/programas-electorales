"""Pasa a PDF la transcripción de un programa del que solo hay imágenes de sus páginas.
Uso: python -I generales-2019-11/proceso/ocr/transcrito_pdf.py <transcripcion.html> <salida.pdf>

La transcripción (pp-foro.html, eh-bildu.html) lleva una <section> por página del original, así que el PDF tiene
las mismas páginas y los números coinciden. Está cotejada a mano con las imágenes: se copian las erratas y las
palabras pegadas que se ven en el original; no se copian cabeceras, folios ni firmas.
"""
import pathlib, re, sys
import pymupdf

entrada, salida = sys.argv[1:3]
paginas = re.findall(r'<section>(.*?)</section>', pathlib.Path(entrada).read_text(encoding='utf-8'), re.S)
doc = pymupdf.open()
for i, h in enumerate(paginas, 1):
    hoja = doc.new_page(width=595, height=842)
    sobra, escala = hoja.insert_htmlbox(pymupdf.Rect(60, 60, 535, 782), h, css='* {font-family: serif; font-size: 11pt}')
    if sobra < 0 or escala < 1:
        sys.exit(f'la página {i} no cabe')
doc.save(salida)
print(salida, len(paginas), 'páginas')
