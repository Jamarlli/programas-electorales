"""Vuelve a bajar las fuentes de una elección a <eleccion>/fuentes/, según su fuentes.json, y apunta la fecha.

Uso: python scripts/descargar.py [--eleccion generales-2026-11] [--solo boe.xml ...] [--destino <carpeta>]

Con --destino baja a otra carpeta y no toca fuentes.json (sirve para comparar con lo que ya hay).
Para una elección nueva, se escribe antes su fuentes.json con el archivo, la url y la descripción de cada fuente.
"""
import argparse
import datetime
import gzip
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
        (destino / n).write_bytes(datos)
        print(f'{n}: {len(datos)} bytes')
        if not a.destino:
            fu[n]['descargado'] = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    if not a.destino:
        escribir_json(F / 'fuentes.json', fu)


if __name__ == '__main__':
    main()
