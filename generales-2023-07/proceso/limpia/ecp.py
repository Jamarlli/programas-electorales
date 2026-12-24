"""Limpieza propia del programa de Sumar-En Comú Podem «A favor teu» (generales del 23 de julio de 2023), en catalán.

Estructura del PDF: portada, índice (pp. 2-3) y cinco capítulos «01 … 05» con su título grande; apartados
«N.N.», subapartados «N.N.N.» y, en algunos, subsubapartados «N.N.N.N.». Las medidas son viñetas (●) con
subpuntos (·), que la conversión ya da como «- » y «   - ».
- Capítulos -> ## «0N. Título» (como en el índice), N.N -> ###, N.N.N -> ####, N.N.N.N -> #####.
- La conversión no marca como título algunos subsubapartados («**5.2.3.4. …**») y parte en dos el 1.5.2.
- «Així doncs, impulsarem:» y «Algunes dades:» no son títulos, sino párrafos.
- En 1.7 la lista numerada 1-3: la 1 es medida; «2. Àmbit laboral» y «3. Mesures a nivell transversal» son
  apartados (####). Los párrafos de «3.» son medidas sin viñeta (-> «- »); el último lleva sus viñetas como
  subpuntos. En «2.», los objetivos en párrafo que no van seguidos de viñetas también son medidas (-> «- »).
- Viñetas que son datos o beneficios, no propuestas («Algunes dades», «grans beneficis») y los tres objetivos
  del Conveni sobre la Diversitat Biològica (numerados 4-6 en el PDF) van como subpuntos del párrafo anterior.
- «L’impost tindrà dos fets imposables:» (párrafo en el PDF, viñeta en la conversión) se deja como medida con
  sus dos viñetas como subpuntos.
- Fuera la contraportada y los pies «Programa Electoral Eleccions Generals del 23J N / 162».
"""
import re

TITULO = '# A favor teu'

DROP = (r'^\*\*Programa Electoral Eleccions Generals del 23J \d+ / 162\*\*$',)

CAPITOLS = {
    '01 Un nou model econòmic a favor de la vida': '01. Un nou model econòmic a favor de la vida',
    '02 Un país a favor de la planificació ecològica': '02. Un país a favor de la planificació ecològica',
    '03 A favor d’ampliar drets': '03. A favor d’ampliar drets',
    'Un país a favor 04 de la igualtat': '04. Un país a favor de la igualtat',
    'A favor d’un país 05 plural i democràtic': '05. A favor d’un país plural i democràtic',
}

# En «2. Àmbit laboral», objetivos que son medidas en párrafo (sin viñetas propias detrás)
OBJECTIUS = ('Garantir major transparència i previsibilitat en l’ordenació del temps de treball.',
             'Flexibilitat en l’ordenació del temps de treball.',
             'Avançar en una ordenació del temps de treball corresponsable i igualitària.',
             'Fomentar una major participació en l’empresa en l’ordenació del temps de treball.')

NUM = re.compile(r'^(\d+(?:\.\d+)+)\.?\s')


def plano(s):
    s = re.sub(r'^#+\s*', '', s.strip())
    return re.sub(r'\s+', ' ', s.replace('**', '')).strip()


def limpiar(lineas):
    # 1. Fuera portada, índice y contraportada
    ini = next(i for i, l in enumerate(lineas) if l.startswith('# **01 Un nou model'))
    fin = next(i for i, l in enumerate(lineas) if l.startswith('## **A favor teu Programa Electoral'))
    lineas = lineas[ini:fin]

    # 2. Títulos partidos por la conversión
    txt = '\n'.join(lineas)
    txt = txt.replace('##### **1.5.2. Promoure la innovació i consolidar Catalunya com a**\n\n'
                      '##### **referent mundial de l’economia col·laborativa**',
                      '##### **1.5.2. Promoure la innovació i consolidar Catalunya com a referent mundial de '
                      'l’economia col·laborativa**')
    # Párrafos cortados por el salto de página que join_broken no une (coma final; «ò» inicial)
    txt = txt.replace('Diputació de Barcelona,\n\nAutoritat Portuària', 'Diputació de Barcelona, Autoritat Portuària')
    txt = txt.replace('La cultura política i organitzativa en aquests\n\nòrgans',
                      'La cultura política i organitzativa en aquests òrgans')
    lineas = txt.split('\n')

    out = []
    seccio = ''      # último título N.N
    transversal = False
    subs = False     # las viñetas siguientes son subpuntos del párrafo anterior
    pend = 0         # viñetas siguientes que son subpuntos de la anterior
    for l in lineas:
        s = l.strip()
        if not s:
            out.append(''); continue
        t = plano(s)
        if s.startswith('#') or (s.startswith('**') and s.endswith('**') and NUM.match(t)):
            if t in CAPITOLS:
                out.append('## ' + CAPITOLS[t]); seccio = ''; transversal = subs = False; continue
            m = NUM.match(t)
            if m:
                n = m.group(1).count('.')
                out.append('#' * (n + 2) + ' ' + t)
                if n == 1:
                    seccio = m.group(1)
                transversal = subs = False
                continue
            if t in ('Així doncs, impulsarem:', 'Algunes dades:'):
                out.append(t)
                subs = t == 'Algunes dades:'
                continue
            if t == '3. Mesures a nivell transversal:':
                out.append('#### 3. Mesures a nivell transversal'); transversal = True; subs = False; continue
            if t in ('Territoris dels 30 minuts', 'Ciutats dels 15 minuts'):
                out.append('#### ' + t); continue
            raise ValueError('Título no previsto: ' + s)
        if s == '**2.** Àmbit laboral:':
            out.append('#### 2. Àmbit laboral'); subs = False; continue
        if s.startswith('**1.** Aprovar la Llei dels Usos del Temps'):
            out.append('1. ' + s[len('**1.** '):]); subs = False; continue
        m = re.match(r'^\*\*([456])\.\*\* (.+)$', s)
        if m and seccio == '2.17':
            out.append(f'  - {m.group(1)}. {m.group(2)}'); continue
        if s == '- L’impost tindrà dos fets imposables:':  # párrafo en el PDF; sus dos viñetas cuelgan de él
            out.append(s); pend = 2; continue
        if l.startswith('- '):
            out.append(('  - ' + s[2:]) if subs or pend else s); pend = max(pend - 1, 0); continue
        if re.match(r'^\s+- ', l):
            out.append(('    - ' if subs else '  - ') + s[2:]); continue
        # párrafo
        subs = s.endswith('aconseguir aquests grans beneficis:')
        if s.startswith(OBJECTIUS):
            out.append('- ' + s); continue
        if transversal:
            if s.startswith('Una Administració Pública exemple'):
                subs = True  # sus viñetas son subpuntos de este párrafo-medida
            out.append('- ' + s); continue
        out.append(s)

    return [TITULO, ''] + out
