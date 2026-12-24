"""Limpieza propia del programa de VOX para las generales del 23J de 2023.

El PDF tiene 20 capítulos, cada uno con una portadilla (una palabra grande y el número de
página), una exposición, «Nuestras medidas» (numeradas del 1 al 3xx, con subpuntos «N.M» o
sin número) y «Algunas de las acciones más destacadas de VOX…» (iniciativas ya presentadas,
que no son propuestas: se dejan como párrafos).

Aquí se quitan la portada, el índice y las palabras de las portadillas, se ponen los capítulos
como «## N. Título», los subpuntos sangrados y se unen las frases cortadas por el salto de
página o de columna (también las que siguen en mayúscula: «Cuidaremos el / Medio Ambiente»).
"""
import re
from clean import TERM

CAPS = ['Igualdad entre españoles', 'Unidad de España', 'Empleo y salarios dignos',
        'Educación en libertad', 'Acceso a la vivienda', 'Producido en España', 'Salud',
        'Protección social de los españoles', 'Fiscalidad para la prosperidad', 'Seguridad y defensa',
        'Inmigración e identidad nacional', 'España verde', 'Reindustrialización y soberanía energética',
        'Despolitización de la justicia', 'Unión Europea', 'Iberosfera', 'España rural',
        'Libertad de expresión', 'Perspectiva de familia', 'Dignidad humana']

# Palabras grandes de las portadillas de capítulo y números de página sueltos
PORTADILLA = {'IGUALDAD', 'UNIDAD', 'PROTECCI Ó N SOCIAL', 'PROTECCIÓN SOCIAL', 'SEGURIDAD',
              'DEFENSA', 'LIBERTAD', '154 EXP RE SIÓN'}

PROPIOS = ['VOX', 'España', 'Unión Europea', 'Iberosfera']


def frase(t):
    t = t.strip().lower()
    t = t[0].upper() + t[1:]
    for p in PROPIOS:
        t = re.sub(r'\b' + p.lower() + r'\b', p, t)
    return t


def norma(s):
    return re.sub(r'[^a-záéíóúñü]', '', s.lower())


def limpiar(lineas):
    # fuera portada e índice: el texto empieza en el primer capítulo
    i = next(k for k, l in enumerate(lineas) if l.startswith('#') and norma(l) == norma('IGUALDAD ENTRE ESPAÑOLES'))
    lineas = lineas[i:]
    # fuera la contraportada
    j = max(k for k, l in enumerate(lineas) if l.startswith('Programa electoral para las Elecciones'))
    lineas = lineas[:j]

    out = ['# Programa electoral para las elecciones generales 23 de julio de 2023', '']
    acciones = False
    for l in lineas:
        s = re.sub(r'^#+\s*', '', l).strip()
        if not s:
            out.append(''); continue
        l = re.sub(r' ?_([.,;])_', r'\1', l)  # signos sueltos en cursiva: «nacional _._»
        if re.fullmatch(r'\d{1,3}(<br>)?', s) or s in PORTADILLA:
            continue
        cap = next((n for n, c in enumerate(CAPS, 1) if norma(re.sub(r'^\d+\s*', '', s)) == norma(c)), None)
        if cap and l.startswith('#'):
            out.append(f'## {cap}. {CAPS[cap - 1]}'); acciones = False; continue
        if l.startswith('#'):
            acciones = s.startswith('ALGUNAS')
            out.append('### ' + frase(s)); continue
        if re.match(r'^\s*-\s+\d+\.\d+\s', l) or re.match(r'^\s+-\s', l):
            out.append('  - ' + re.sub(r'^\s*-\s+', '', l).strip()); continue
        if acciones and l.startswith('- '):
            out.append(l[2:].strip()); continue
        out.append(l)

    # unir frases cortadas por el salto de página o de columna
    res = []
    for l in out:
        if not l.strip():
            res.append(l); continue
        k = len(res) - 1
        while k >= 0 and not res[k].strip():
            k -= 1
        prev = res[k] if k >= 0 else ''
        cont = not re.match(r'^(#|\s*-\s|\d+\.\s)', l)
        if k >= 0 and cont and not prev.startswith('#') and not prev.rstrip().endswith(TERM):
            p = prev.rstrip()
            if re.search(r'\w-$', p):
                res[k:] = [p[:-1] + l.strip()]
            else:
                res[k:] = [p + ' ' + l.strip()]
            continue
        # «Hasta la consecución del tipo único al 15%:» presenta los subpuntos siguientes de la 148
        if l.startswith('Hasta la consecución del tipo único') and prev.startswith('  - '):
            res[k:] = [prev.rstrip() + '\n  ' + l.strip()]
            continue
        # el final de la medida 220 pasa sola a la página siguiente
        if l.startswith('La concesión de la nacionalidad debe ser fruto') and prev.startswith('220. '):
            res[k:] = [prev.rstrip() + ' ' + l.strip()]
            continue
        res.append(l)
    return '\n'.join(res).split('\n')
