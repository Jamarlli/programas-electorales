"""Limpieza propia de «Defiende Canarias», bases del programa de Coalición Canaria-Primero Canarias (29N 2026).

Estructura del PDF (23 páginas): portada, «Manifiesto político» con sus apartados (exposición), «Desarrollo
programático» con la presentación de las diez causas, y las diez causas (capítulos), cada una con una entradilla en
negrita y sus acciones numeradas de la 1 a la 100, que pasan a «N. » con su número. Cierran un párrafo final, la
página con las fotos y los nombres de las candidaturas (no es programa: se quita) y una contraportada sin texto.

Lo que rompe la conversión y se repara aquí: el número de la causa metido en medio de su título o suelto, tres
acciones pegadas a la anterior (6, 54 y 69), la 8 cortada por el salto de página en un punto y dos párrafos del
manifiesto pegados al anterior. La acción 11 se queda a medias en el propio PDF («… interinsulares por»).
"""
import re
from clean import plain

TITULO = ('# Defiende Canarias. Bases del programa electoral de Coalición Canaria y Municipalistas Primero Canarias '
          'para las elecciones generales')
CAUSAS = (
    'Defender los derechos de Canarias',
    'Defender nuestros servicios públicos y los cuidados',
    'Defender el derecho a vivir y permanecer en Canarias',
    'Defender a quienes levantan Canarias cada día',
    'Defender el futuro de nuestros jóvenes y el conocimiento',
    'Defender nuestra tierra y nuestros recursos',
    'Defender las ocho islas',
    'Defender una política migratoria solidaria y europea',
    'Defender nuestra identidad y nuestra posición en el Atlántico',
    'Defender nuestra capacidad para decidir y exigir resultados',
)
CAPITULOS = {'MANIFIESTO POLÍTICO': 'Manifiesto político', 'DESARROLLO PROGRAMÁTICO': 'Desarrollo programático'}
# Párrafos que en el PDF empiezan en línea aparte y el bruto pega al anterior
PARRAFOS = ('El trabajo en Madrid empieza y termina en Canarias.',
            'Los cuidados, la sanidad y la educación necesitan financiación suficiente')
SIGUE_LA_8 = 'Exigiremos la aplicación efectiva del régimen específico de los aeropuertos canarios'


def limpiar(lineas):
    out = [TITULO, '']
    causa = accion = 0
    dentro = False
    for l in lineas:
        s = l.strip()
        if not dentro:  # portada
            dentro = plain(s) == 'MANIFIESTO POLÍTICO'
            if not dentro:
                continue
        if s.startswith('#'):
            t = plain(s)
            if t in CAPITULOS:
                out.append('## ' + CAPITULOS[t]); continue
            if t == 'CONGRESO':  # candidaturas
                break
            if t == 'DEFIENDE CANARIAS' or t.isdigit():  # lema; número suelto de la causa 9
                continue
            sin_numero = re.sub(r'\s*\b\d+\b\s*', ' ', t).strip()
            if causa < len(CAUSAS) and sin_numero == CAUSAS[causa].upper():
                causa += 1
                out.append(f'## {causa}. {CAUSAS[causa - 1]}'); continue
            out.append('### ' + t); continue
        if s == '**29 DE NOVIEMBRE DE 2026**':  # cabecera
            continue
        if s.startswith(SIGUE_LA_8):
            while not out[-1].strip():
                out.pop()
            out[-1] = out[-1].rstrip() + ' ' + s
            continue
        for p in PARRAFOS:
            s = s.replace(' ' + p, '\n\n' + p)
        # acciones, también las pegadas a la anterior: solo vale el número que toca
        while True:
            m = re.search(rf'(?:^|(?<=\. ))(\*\*)?{accion + 1}\. (?=[A-ZÁÉÍÓÚ])', s)
            if not m or not causa:
                break
            accion += 1
            if m.start():
                out += [s[:m.start()].rstrip(), '']
            resto = (m.group(1) or '') + s[m.end():]
            s = f'{accion}. {resto}'
        out.append(s.replace('** . ', '**. '))
    if (causa, accion) != (10, 100):
        raise SystemExit(f'cca: salen {causa} causas y {accion} acciones, y son 10 y 100')
    return out
