"""Limpieza propia del programa de Ara Més-Front Ampli (generales 29N 2026, Illes Balears), en catalán.

Estructura del PDF (9 hojas: la portada y ocho hojas con dos páginas cada una): cinco capítulos en mayúsculas,
apartados y 160 medidas de numeración seguida, sin texto de exposición.

- La conversión mezcla las dos páginas de cada hoja: las medidas y los títulos salen desordenados. Se reordenan las
  medidas por su número y cada título se coloca delante de la medida que abre su apartado en el PDF (APARTADOS).
- Las medidas 93 y 123 están cortadas por el salto de página; la segunda parte de la 93 sale suelta, antes que
  la primera y como viñeta.
- Si falta una medida, sobra una línea o un título no está en el bruto, la limpieza se para.
"""
import re
from clean import plain

TITULO = '# Programa electoral'
SUBTITULO = 'Eleccions 29 novembre 2026'

# medida que abre el apartado -> títulos que lleva delante, comprobado en el PDF
APARTADOS = {
    1: ('## La vida més fàcil', '### Arribar a final de mes'),
    8: ('### Treball de qualitat',),
    17: ('### Desplaçar-nos',),
    23: ('## Habitatge', '### Cases assequibles i per viure-hi'),
    38: ('## Canvi de model econòmic', '### Acabar amb la massificació turística'),
    46: ('### Diversificació econòmica',),
    53: ('### Agricultura, ramaderia i pesca',),
    61: ('### Energia',),
    67: ('### Finançament i inversions',),
    75: ('## Igualtat, drets i serveis públics', '### Serveis públics i nous drets'),
    79: ('### Educació pública',),
    85: ('### Sanitat',),
    90: ('### Sistema de Dependència i Cures',),
    92: ('### Eradicació de la pobresa',),
    95: ('### Igualtat efectiva: vides lliures de masclisme i LGTBIfòbia',),
    103: ('### Joventut',),
    110: ('## Canvis socials i globals', '### Medi ambient i territori'),
    119: ('### Autogovern',),
    122: ('### El català, llengua de ple dret',),
    131: ('### Cultura',),
    135: ('### En defensa de la democràcia',),
    141: ('### Migracions i antiracisme',),
    147: ('### Pau, solidaritat i Europa',),
    156: ('### Drets dels animals',),
}
ULTIMA = 160
# arranque de la segunda parte de una medida cortada por el salto de página -> su número
CONTINUACIONES = {
    'per garantir una base de renda equivalent': 93,
    'l’Administració General de l’Estat destinats a les Balears': 123,
}


def limpiar(lineas):
    medidas, segundas, titulos = {}, {}, set()
    for l in lineas:
        s = l.strip()
        if not s:
            continue
        if s.startswith('#'):
            titulos.add(plain(s).lower())
            continue
        m = re.match(r'^(\d+)\. (.+)$', s)
        if m:
            n = int(m.group(1))
            if n in medidas:
                raise SystemExit(f'arames: medida {n} repetida')
            medidas[n] = m.group(2)
            continue
        s = re.sub(r'^- ', '', s)
        n = next((n for ini, n in CONTINUACIONES.items() if s.startswith(ini)), None)
        if n is None:
            raise SystemExit(f'arames: línea sin medida: {s[:80]}')
        segundas[n] = s
    if sorted(medidas) != list(range(1, ULTIMA + 1)):
        raise SystemExit(f'arames: faltan medidas: {sorted(set(range(1, ULTIMA + 1)) - set(medidas))}')
    if set(segundas) != set(CONTINUACIONES.values()):
        raise SystemExit('arames: falta la segunda parte de una medida cortada')
    for n, s in segundas.items():
        medidas[n] += ' ' + s
    esperados = {t.lstrip('# ').lower() for ts in APARTADOS.values() for t in ts}
    portada = {t for t in titulos if t.startswith('programa electoral')}
    if titulos - portada != esperados:
        raise SystemExit(f'arames: títulos que no cuadran: {(titulos - portada) ^ esperados}')

    out = [TITULO, '', SUBTITULO, '']
    for n in range(1, ULTIMA + 1):
        for t in APARTADOS.get(n, ()):
            out += [t, '']
        out += [f'{n}. {medidas[n]}', '']
    return out
