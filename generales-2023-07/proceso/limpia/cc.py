"""Limpieza propia del manifiesto «Coalición por Canarias» (generales 23J 2023), firmado el 26-6-2023.

Estructura del PDF (14 páginas): lugar y fecha, título «Manifiesto / Un objetivo común, la defensa de
Canarias.», tres párrafos de presentación, el apartado «MANIFIESTO» (exposición) y «COMPROMISOS CON
CANARIAS» con 52 compromisos numerados «1)»…«52)», que pasan a «N. » con su número. Al final, una tabla
con las casillas de firma de las once fuerzas firmantes, que se deja como tabla.
No hay cabeceras; los números de página y la franja de colores del pie no llegan al bruto.
"""
import re
from clean import plain

TITULO = '# Manifiesto. Un objetivo común, la defensa de Canarias.'


def limpiar(lineas):
    out = []
    fecha = None
    for l in lineas:
        s = l.strip()
        if s.startswith('En Canarias, a 26 de junio de 2023'):
            fecha = s; continue
        if s.startswith('# '):
            out += [TITULO, '']
            if fecha:
                out += [fecha, '']
            continue
        if s.startswith('## '):
            out.append('## ' + {'MANIFIESTO': 'Manifiesto', 'COMPROMISOS CON CANARIAS': 'Compromisos con Canarias'}[plain(s)]); continue
        m = re.match(r'^-\s+\*\*(\d+)\)\*\*\s*(.*)$', s)
        if m:
            out.append(f'{m.group(1)}. {m.group(2)}'); continue
        if s.startswith('|'):
            out.append(s.replace('**<br>**', ' ')); continue
        out.append(l)
    return out
