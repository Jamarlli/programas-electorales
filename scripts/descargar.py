"""Vuelve a bajar las fuentes de una elección a <eleccion>/fuentes/, según su fuentes.json, y apunta la fecha.

Uso: python scripts/descargar.py [--eleccion generales-2026-11] [--solo boe.xml ...] [--destino <carpeta>]

Con --destino baja a otra carpeta y no toca fuentes.json (sirve para comparar con lo que ya hay).
Para una elección nueva, se escribe antes su fuentes.json con el archivo, la url y la descripción de cada fuente.
Si una fuente lleva «sha256_pdf», su url es un PDF y se guarda solo su texto (los resultados de la Junta Electoral Central:
el XML del BOE da parte de ellos como imagen). Para eso hace falta PyMuPDF; para lo demás, solo Python.
"""
import argparse
import datetime
import gzip
import hashlib
import pathlib
import sys
import time
import urllib.request

from comun import escribir_json, leer_json

RAIZ = pathlib.Path(__file__).resolve().parent.parent
# la web de resultados de Interior responde 403 sin un User-Agent de navegador
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'


def bajar(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Encoding': 'gzip'})
    with urllib.request.urlopen(req, timeout=60) as r:
        datos = r.read()
    if datos[:2] == b'\x1f\x8b':
        datos = gzip.decompress(datos)
    return datos


def texto_pdf(datos):
    """El texto de un PDF del BOE, página a página, ordenado por su posición y sin el margen derecho (texto en vertical)."""
    try:
        import pymupdf
    except ImportError:
        sys.exit('para leer un PDF hace falta PyMuPDF (pip install pymupdf)')
    paginas = []
    for p in pymupdf.open(stream=datos, filetype='pdf'):
        r = p.rect
        t = p.get_text(sort=True, clip=pymupdf.Rect(r.x0, r.y0, r.x1 - 33, r.y1))
        paginas.append(''.join(linea.rstrip() + '\n' for linea in t.split('\n') if linea.strip()))
    return '\f'.join(paginas).encode('utf-8')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--eleccion', default='generales-2026-11')
    ap.add_argument('--solo', nargs='*', help='solo estos archivos de fuentes.json')
    ap.add_argument('--destino', help='carpeta donde dejar lo bajado, en vez de <eleccion>/fuentes')
    a = ap.parse_args()
    F = RAIZ / a.eleccion / 'fuentes'
    fu = leer_json(F / 'fuentes.json')
    nombres = a.solo or list(fu)
    if set(nombres) - set(fu):
        sys.exit(f'no están en fuentes.json: {set(nombres) - set(fu)}')
    destino = pathlib.Path(a.destino) if a.destino else F
    destino.mkdir(parents=True, exist_ok=True)
    for i, n in enumerate(nombres):
        if i:
            time.sleep(3)
        datos = bajar(fu[n]['url'])
        if 'sha256_pdf' in fu[n]:
            sha = hashlib.sha256(datos).hexdigest()
            if fu[n]['sha256_pdf'] not in (None, sha):
                print(f'AVISO {n}: el PDF ha cambiado (sha256 {sha})')
            if not a.destino:
                fu[n]['sha256_pdf'] = sha
            datos = texto_pdf(datos)
        (destino / n).write_bytes(datos)
        print(f'{n}: {len(datos)} bytes')
        if not a.destino:
            fu[n]['descargado'] = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    if not a.destino:
        escribir_json(F / 'fuentes.json', fu)


if __name__ == '__main__':
    main()
