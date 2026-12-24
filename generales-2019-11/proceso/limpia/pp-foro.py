"""Limpieza propia del «Programa específico para Asturias» de PP-Foro (Oviedo, 5 de marzo de 2019).

El original son cinco páginas escaneadas sin capa de texto. El programa sale de su transcripción,
proceso/ocr/pp-foro.html, y no del bruto, que le añadiría errores de conversión.

- Los cinco apartados («I.- FINANCIACIÓN AUTONÓMICA»…) pasan a «##» en minúsculas normales; sus partes, a «###».
- Cada punto numerado es una medida, y también los tres párrafos sin número que son propuestas (Portuarias,
  Internet y Pesca). La lista de «Asimismo, construir:» va como subpuntos.
- Se unen los párrafos cortados por el salto de página. La fecha y las firmas del final no se copian.
- Las palabras pegadas («Salas-La Espinaen», «permitafijar»…) están así en el original.
"""
import html, pathlib, re

TITULOS = {
    'PROGRAMA ESPECÍFICO PARA ASTURIAS': 'Programa específico para Asturias',
    'I.- FINANCIACIÓN AUTONÓMICA': 'I.- Financiación autonómica',
    'II.- INFRAESTRUCTURAS, TRANSPORTES, Y COMUNICACIONES': 'II.- Infraestructuras, transportes, y comunicaciones',
    'III.- ENERGÍA, INDUSTRIA Y MINERÍA': 'III.- Energía, industria y minería',
    'IV.- AGROGANADERÍA Y FORESTAL': 'IV.- Agroganadería y forestal',
    'V.- PESCA': 'V.- Pesca',
}
SIN_NUMERO = ('Restablecer con urgencia', 'Aprobar y ejecutar', 'Asignar anualmente')


def limpiar(lineas):
    origen = pathlib.Path(__file__).resolve().parents[1] / 'ocr' / 'pp-foro.html'
    out = []
    for tag, texto in re.findall(r'<(h\d|p)>(.*?)</\1>', origen.read_text(encoding='utf-8'), re.S):
        t = html.unescape(texto)
        if tag != 'p':
            out.append('#' * int(tag[1]) + ' ' + TITULOS.get(t, t))
        elif t.startswith('En Oviedo a 5 de marzo'):
            continue
        elif t.startswith('- '):
            out.append('  ' + t)
        elif re.match(r'\d+º', t) or t.startswith(SIN_NUMERO):
            out.append('- ' + t)
        elif t[0].islower():
            out[-1] += ' ' + t
        else:
            out.append(t)
    return '\n\n'.join(out).split('\n')
