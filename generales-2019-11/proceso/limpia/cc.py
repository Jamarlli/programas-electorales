"""Limpieza propia del «Acuerdo de constitución de Coalición Electoral para las Elecciones Generales de 10 de
noviembre de 2019 entre Coalición Canaria y Nueva Canarias» (CC-PNC-NC), fechado el 4 de octubre de 2019 en la
cabecera y firmado el 8 de octubre de 2019.

Estructura del PDF (33 páginas, una columna): portada (p. 1, «ACUERDO» en vertical, que no llega al bruto, y el
resto del título); nueve capítulos numerados «1  Exposición de motivos» … «9  Funcionamiento de la representación
parlamentaria…», que pasan a «## N. Título». Dentro del capítulo 2 va el «Manifiesto Electoral» («Hagamos fuerte a
Canarias», pp. 4-21), con apartados en mayúsculas («INTRODUCCIÓN», «DERECHOS DE CANARIAS»…) que pasan a «####»
en minúsculas normales. Los capítulos 3-9 son las normas de la coalición, con apartados «4.1 | …» y «4.1.1.- …»
(«###» y «####»; en el capítulo 9, «Bases generales» es «###» y sus apartados 9.x, «####»).

- Cabecera repetida «ACUERDO DE COALICIÓN ELECTORAL CC/PNC-NC (4 DE OCTUBRE DE 2019)» y números de página: fuera.
  Se quitan aquí y no en DROP para que join_broken una los párrafos cortados por el salto de página.
- Medidas: el manifiesto no tiene viñetas; desde «Para ello, proponemos las siguientes acciones» (apartados
  «Derecho…» / «Derechos…») cada párrafo es una propuesta («Exigiremos…», «Reclamaremos…») y pasa a «- », salvo
  unos pocos párrafos de diagnóstico (EXPO). Antes de esas acciones todo es exposición, salvo el párrafo de las
  comisiones de estudio (Base Naval), que es una propuesta. La lista «I+D+i…» de la UE va como subpuntos.
- Las listas de las normas de funcionamiento (funciones de la Mesa, nombramientos, ejemplos de reparto,
  portavocías, financiación) no son propuestas: van como lista sangrada «  - ». Las fuentes de financiación
  («Recursos propios…», «Otras formas…») son viñetas en el PDF que el bruto pierde.
- Tablas de datos (Mesa de seguimiento, candidaturas, financiación) se quedan como tablas: se reparan los nombres
  pegados de la Mesa, se despliega la última fila del Senado y se rehace la de financiación según el PDF.
- Las firmas salen cruzadas en el bruto; se ponen como en el PDF (cada partido con su firmante).
"""
import re

TITULO = ('# Acuerdo de constitución de Coalición Electoral para las Elecciones Generales de 10 de noviembre de '
          '2019 entre Coalición Canaria y Nueva Canarias')

CABECERA = 'ACUERDO DE COALICIÓN ELECTORAL CC/PNC-NC (4 DE OCTUBRE DE 2019)'

APARTADOS = {
    'HAGAMOS FUERTE A CANARIAS': 'Hagamos fuerte a Canarias',
    'INTRODUCCIÓN': 'Introducción',
    'DOS PARTIDOS CENTRADOS EN CANARIAS': 'Dos partidos centrados en Canarias',
    'ELECCIÓN DE LAS MUJERES Y LOS HOMBRES QUE NOS REPRESENTARÁN EN MADRID':
        'Elección de las mujeres y los hombres que nos representarán en Madrid',
    'UN GRUPO CANARIO EN LAS CORTES': 'Un grupo canario en las Cortes',
    'DERECHOS DE CANARIAS': 'Derechos de Canarias',
    'DERECHO AL EMPLEO': 'Derecho al empleo',
    'DERECHO A LA EDUCACIÓN': 'Derecho a la educación',
    'DERECHO A UNAS PENSIONES DIGNAS': 'Derecho a unas pensiones dignas',
    'DERECHOS SOCIALES Y SANITARIOS': 'Derechos sociales y sanitarios',
    'DERECHO A LA IGUALDAD Y CONTRA LA VIOLENCIA DE GÉNERO Y LA LGTBIFOBIA':
        'Derecho a la igualdad y contra la violencia de género y la LGTBIfobia',
    'DERECHO A LA CULTURA Y AL DEPORTE': 'Derecho a la cultura y al deporte',
    'DERECHO A UNA ECONOMÍA QUE TRABAJE PARA TODAS Y PARA TODOS':
        'Derecho a una economía que trabaje para todas y para todos',
    'DERECHO A LA MOVILIDAD PARA AVANZAR HACIA UN TERRITORIO DE ISLAS IGUALES':
        'Derecho a la movilidad para avanzar hacia un territorio de islas iguales',
    'DERECHO A UNA CANARIAS SOSTENIBLE Y LÍDER EN RENOVABLES': 'Derecho a una Canarias sostenible y líder en renovables',
    'DERECHOS DE CANARIAS EN LA UE': 'Derechos de Canarias en la UE',
    'DERECHO A UNA CANARIAS ABIERTA AL MUNDO': 'Derecho a una Canarias abierta al mundo',
    'DERECHO A UNA MIGRACIÓN ORDENADA Y APOYO A LOS CANARIOS RETORNADOS':
        'Derecho a una migración ordenada y apoyo a los canarios retornados',
    'DERECHOS DE LOS ANIMALES': 'Derechos de los animales',
}

# párrafos de diagnóstico dentro de las acciones del manifiesto (no son medidas)
EXPO = (
    'El pueblo canario ha demostrado',
    'Alcanzar la cohesión territorial',
    'La defensa de las singularidades canarias como Región Ultraperiférica',
    'La realidad ultraperiférica se ha visto',
    'Partimos, por tanto,',
    'Es importante recordar',
    'Todo ello desde la exigencia',
)

MESA = [
    '|**Coalición Canaria**|**Nueva Canarias**|',
    '|---|---|',
    '|_Titulares_|_Titulares_|',
    '|1. Guadalupe González Taño|1. Pedro Quevedo Iturbe|',
    '|2. David de la Hoz Fernández|2. Carmen Hernández Jorge|',
    '|3. Pablo Rodríguez Valido|3. Carmelo Ramírez Marrero|',
    '|4. Isaac Godoy Delgado|4. Luis Campos Jiménez|',
    '|_Suplentes_|_Suplentes_|',
    '|1. Mario Cabrera González|1.|',
    '|2.|2.|',
]

FINANCIACION = [
    '|**Distribución de financiación por la Ley de partidos políticos**||**Coalición Canaria**|**Nueva Canarias**|',
    '|---|---|---|---|',
    '|Por votos (2/3)||75%|25%|',
    '|Por escaños obtenidos al Congreso (1/3)|Si se obtienen 2 escaños|60%|40%|',
    '||Si se obtienen 3 escaños|66,66 %|33,34%|',
    '||Si se obtienen 4 escaños|75 %|25 %|',
]

FIRMAS = ['COALICION CANARIA El Secretario General', '', 'Fdo: José Miguel Barragán Cabrera', '',
          'NUEVA CANARIAS El Presidente', '', 'Fdo: Román Rodríguez Rodríguez']


def _titulo(s):
    t = s.strip().lstrip('#').strip().replace('**', '').strip()
    m = re.match(r'^(\d)\s+(.*)$', t)  # capítulo «1 Exposición de motivos»
    if m:
        return f'## {m.group(1)}. {m.group(2)}'
    m = re.match(r'^(\d\.\d)\s*\|\s*(.*?)\.?$', t)  # «4.1 | Constitución…»
    if m:
        return f'{"####" if t.startswith("9.") else "###"} {m.group(1)}. {m.group(2)}'
    m = re.match(r'^(\d\.\d\.\d)\.-\s*(.*?)[.:]?$', t)  # «4.1.1.- Constitución:»
    if m:
        return f'#### {m.group(1)}. {m.group(2)}'
    if t == 'Bases generales.':
        return '### Bases generales'
    if t in ('Hagamos fuerte a Canarias', 'HAGAMOS FUERTE A CANARIAS'):
        return '### Hagamos fuerte a Canarias'
    return f'#### {APARTADOS[t]}'


def _tabla(ls, i):
    j = i
    while j < len(ls) and ls[j].startswith('|'):
        j += 1
    return j


def limpiar(lineas):
    ls = [l for l in lineas if l.strip() != CABECERA]
    # «… Trabajaremos para exigir al» + «Gobierno de España que aplique…» (salto de página)
    for k, l in enumerate(ls):
        if l.rstrip().endswith('Trabajaremos para exigir al'):
            n = next(j for j in range(k + 1, len(ls)) if ls[j].strip())
            ls[k] = l.rstrip() + ' ' + ls[n].strip()
            del ls[n]
            break
    out = []
    acciones = False  # dentro de las acciones del manifiesto
    normas = False    # capítulos 3-9
    i = 0
    while i < len(ls):
        l = ls[i]
        s = l.strip()
        i += 1
        if s.startswith('de constitución de **Coalición Electoral**'):
            out += [TITULO, '']; continue
        if s in ('COALICION CANARIA El Secretario General', 'NUEVA CANARIAS El Presidente'):
            out += FIRMAS
            i = len(ls); continue
        if s.startswith('Coalición Canaria – Nueva Canarias **Manifiesto Electoral**'):
            banner = s
            continue
        if s == '# **Hagamos fuerte a Canarias**':
            out += ['### Hagamos fuerte a Canarias', '', banner, '']; continue
        if s == 'HAGAMOS FUERTE A CANARIAS' or s.startswith('#'):
            h = _titulo(s if s.startswith('#') else s)
            if h.startswith('## 3.'):
                acciones, normas = False, True
            out.append(h); continue
        if s.startswith('|'):
            j = _tabla(ls, i - 1)
            tabla = ls[i - 1:j]
            i = j
            if 'Coalición Canaria' in tabla[0] and 'Nueva Canarias' in tabla[0] and len(tabla[0].split('|')) == 4:
                out += MESA; continue
            if 'Distribución de financiación' in tabla[0]:
                out += FINANCIACION; continue
            for t in tabla:
                if '<br>' in t:  # última fila del Senado: «2 CC<br>S CC<br>S CC»
                    celdas = t[1:-1].split('|')
                    partes = [c.split('<br>') for c in celdas]
                    for r in range(max(len(p) for p in partes)):
                        out.append('|' + '|'.join(p[r] if r < len(p) else '' for p in partes) + '|')
                else:
                    out.append(t)
            continue
        if not s:
            out.append(''); continue
        s = s.replace('“ **', '“**').replace('** ”', '**”')
        s = re.sub(r'\*\* ([.,:;])', r'**\1', s)
        if s.startswith('Para ello, proponemos las siguientes **acciones**'):
            out.append(s); acciones = True; continue
        if normas:
            if s.startswith('- '):
                out.append('  ' + s); continue
            if s in ('Recursos propios que aportaran CC y NC.', 'Otras formas de financiación previstas en la LOREG.'):
                out.append('  - ' + s); continue
            out.append(s); continue
        if acciones:
            if s.startswith('- '):  # «I+D+i…», «Redes transeuropeas»… (participación de Canarias como RUP)
                out.append('  ' + s); continue
            if s.startswith(EXPO) or not re.match(r'^[A-ZÁÉÍÓÚÑ¿“]', s):
                out.append(s); continue
            out.append('- ' + s); continue
        if s.startswith('Reviste especial interés recuperar aquellas comisiones'):
            out.append('- ' + s); continue
        out.append(s)
    return out
