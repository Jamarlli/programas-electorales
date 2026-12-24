"""Limpieza propia del programa de EAJ-PNV para las generales del 23J de 2023 («Euskadiren ahotsa.
Con voz propia.»), versión en castellano.

El PDF (52 páginas) tiene portada, índice y 14 capítulos «01. TÍTULO» con el lema «EUSKADIREN
AHOTSA. CON VOZ PROPIA.» en el lateral. Cada capítulo abre con una exposición y una frase del tipo
«nos comprometemos a trabajar en:»; a partir de ahí vienen las medidas: párrafos con arranque en
negrita, viñetas y, en algunos capítulos, rótulos en mayúsculas (apartados) o en negrita
(subapartados) seguidos de uno o varios párrafos con la propuesta.

- Capítulos → «## N. Título»; rótulos en mayúsculas → «###»; rótulos en negrita → «####».
- Antes de la frase de arranque de cada capítulo todo es exposición (párrafos). Desde ella, los
  párrafos con arranque en negrita, las viñetas y los párrafos de MEDIDA_EXTRA son medidas «- ».
- Las viñetas que siguen a una medida que acaba en «:» son sus subpuntos; las de EXPOSITIVAS
  (objetivos, principios…) se dejan como lista sangrada bajo su párrafo.
- La conversión rompe la ligadura «fi»/«fl» («defi enden»), separa algunas letras («d e») y junta
  párrafos seguidos (SEPARAR); se reparan, igual que los párrafos cortados por el salto de página.
"""
import re

TITULO = '# Euskadiren ahotsa. Con voz propia.'

CAPS = {
    1: 'Análisis de la XIV legislatura (2019-2023)',
    2: 'Al lado de las personas y su bienestar. Más autogobierno, más Europa y Agenda 2030',
    3: 'Liderar derechos y libertades',
    4: 'Ética en la acción pública',
    5: 'Horizonte económico: fondos europeos y fiscalidad justa y redistributiva',
    6: 'Lucha contra el cambio climático, sostenibilidad ambiental y energética',
    7: 'Igualdad',
    8: 'El empleo, nuevos retos',
    9: 'Pensiones justas y dignas',
    10: 'Europa: retos y oportunidades',
    11: 'Apuesta por la industria, colaboración público-privada, pymes, autónomos, sectores económicos, '
        'innovación e internacionalización',
    12: 'Políticas sociales para reducir la desigualdad y proteger el Estado del bienestar',
    13: 'Un modelo de aprendizaje para el futuro',
    14: 'Infraestructuras del transporte para el desarrollo sostenible',
}

# Rótulos en mayúsculas (apartados)
APARTADOS = {
    'FONDOS NEXT': 'Fondos Next', 'REGLAS FISCALES': 'Reglas fiscales', 'OTRAS MEDIDAS': 'Otras medidas',
    'INICIATIVAS EN CIUDADANÍA': 'Iniciativas en ciudadanía',
    'INICIATIVAS PARA LAS EMPRESAS CONSUMIDORAS': 'Iniciativas para las empresas consumidoras',
    'INICIATIVAS PARA FOMENTAR EL DESARROLLO TECNOLÓGICO E INDUSTRIAL':
        'Iniciativas para fomentar el desarrollo tecnológico e industrial',
    'INICITIVAS EN EL MERCADO ELÉCTRICO': 'Inicitivas en el mercado eléctrico',
    'INICIATIVAS EN AGUA-REGADÍOS': 'Iniciativas en agua-regadíos',
    'INICIATIVAS EN MOVILIDAD SOSTENIBLE': 'Iniciativas en movilidad sostenible',
    'TURISMO': 'Turismo', 'COMERCIO': 'Comercio',
    'SECTOR PRIMARIO: AGRICULTURA Y PESCA': 'Sector primario: agricultura y pesca',
    'AGRICULTURA': '#Agricultura', 'PESCA': '#Pesca',  # «#» → un nivel más (####)
}

# Frase a partir de la cual empiezan las medidas en cada capítulo
ARRANQUE = {
    2: 'Por todo ello:',
    3: 'En esta materia tan vital para EAJ-PNV',
    4: 'Siguiendo estos principios y estos objetivos',
    5: '### FONDOS NEXT',
    6: 'Por todo lo expuesto, EA-PNV',
    7: 'Por ello, proponemos las siguientes medidas',
    8: 'A tales efectos, desde EAJ-PNV',
    9: 'Para el pleno respeto al marco',
    10: '#### **Ucrania',
    11: 'Por ello, proponemos las siguientes medidas',
    12: 'En este ámbito, nuestras propuestas son las siguientes',
    13: 'En esta nueva legislatura desde EAJ-PNV',
    14: 'En base a todo ello desde EAJ-PNV proponemos',
}

# Capítulos donde, tras el arranque, todo párrafo es medida (salvo NO_MEDIDA)
TODO_MEDIDA = {6, 12, 13}

# Párrafos sin arranque en negrita que son medidas
MEDIDA_EXTRA = (
    'En cuanto a las **prestaciones', 'En cuanto al **Impuesto', 'EAJ-PNV defenderá en Europa que el ajuste',
    'Impulsar **propuestas y ayudas', 'Actuar en la **acción política', 'Trabajaremos también con el objetivo',
    'Para el pleno respeto al marco', 'EAJ-PNV entiende conveniente **impulsar', 'Igualmente, proponemos que aquellas',
    'La guerra de agresión de Rusia', 'En este sentido EAJ-PNV defenderá que la Unión', 'Sería necesario, igualmente',
    'Impulsar que el Consejo Europeo', 'En este sentido, defenderemos que la Seguridad', 'Asimismo, defenderemos el modelo',
    'En el campo industrial', 'Mediante la provisión', 'Mediante el impulso de un plan', 'Defender, en su caso, una **ley',
    'Desde Euskadi siempre se ha defendido', 'Además de la transposición', 'Apoyo decidido a las empresas',
)

# Párrafos que no son medidas aunque estén en la zona de medidas
NO_MEDIDA = (
    'Por todo ello:', 'En esta materia tan vital', 'Siguiendo estos principios', 'Por todo lo expuesto',
    'Por ello, proponemos', 'A tales efectos', 'En este ámbito, nuestras propuestas', 'En base a todo ello',
    '**Propuestas en materia de migración y asilo:**', 'El sector del transporte es el principal emisor',
    'Para ello entendemos que es responsabilidad', 'Consecuentemente, hemos participado',
)

# Párrafos tras los que viene una lista expositiva (no son medidas)
EXPOSITIVAS = ('a los siguientes objetivos:', 'a través de dos mecanismos:', 'de la sociedad, mediante:',
               'debe atender a los principios de:')

# Párrafos que la conversión juntó: (texto, texto con el salto)
SEPARAR = [
    ('convivencia. EAJ-PNV defiende una', 'convivencia.**\n**EAJ-PNV defiende una'),
    ('ni deseable. EAJ-PNV considera', 'ni deseable.**\n**EAJ-PNV considera'),
    ('Derechos Humanos. **- Transferencia', 'Derechos Humanos.\n**- Transferencia'),
    ('shocks externos. **Lucha', 'shocks externos.\n**Lucha'),
    ('inclusión social. **Impulsar', 'inclusión social.\n**Impulsar'),
    ('pensiones justas y dignas: Para el pleno', 'pensiones justas y dignas:\nPara el pleno'),
    ('todos los depósitos. **Circunscripciones', 'todos los depósitos.\n**Circunscripciones'),
]


def ligaduras(s):
    # letras separadas en la capa de texto del PDF
    s = s.replace('demográfi - co-social', 'demográfico-social').replace('subastas d e', 'subastas de')
    s = s.replace('material rodan te', 'material rodante')
    return re.sub(r'(fi|fl) (?=[a-záéíóúñü])', r'\1', s)


def limpiar(lineas):
    ini = next(i for i, l in enumerate(lineas) if l.startswith('# **01.**'))
    ps = [ligaduras(l.strip()) for l in lineas[ini:] if l.strip()]
    ps = [p for p in ps if p != '**EUSKADIREN AHOTSA. CON VOZ PROPIA.**']

    # párrafos cortados por el salto de página
    unidos = []
    for p in ps:
        if unidos and re.match(r'^[a-záéíóúñ]', p) and not unidos[-1].endswith(('.', ':')) \
                and not unidos[-1].startswith('#'):
            prev = unidos[-1]
            unidos[-1] = prev[:-1] + p if prev.endswith('-') and not prev.endswith(' -') else prev + ' ' + p
        else:
            unidos.append(p)
    ps = unidos

    # párrafos juntados por la conversión
    texto = '\n'.join(ps)
    for antes, despues in SEPARAR:
        assert texto.count(antes) == 1, antes
        texto = texto.replace(antes, despues)
    ps = [p.strip() for p in texto.split('\n') if p.strip()]

    out = [TITULO]
    cap, zona, sub = 0, False, False  # capítulo, zona de medidas, lista de subpuntos en curso
    for p in ps:
        # negritas: «**texto** ,» → «**texto**,»; «( **x**» → «(**x**»; «**-  Texto**» → «- **Texto**»
        p = re.sub(r'\*\* +([,.;:)])', r'**\1', p)
        p = p.replace('( **', '(**')
        p = re.sub(r'^(?:-\s+)?\*\*-\s+', '- **', p)

        m = re.match(r'^(?:#\s+)?\*\*(\d{2})\.\*\*\s', p)
        if m:
            cap = int(m.group(1))
            out += ['', f'## {cap}. {CAPS[cap]}']
            zona, sub = False, False
            continue
        if cap in ARRANQUE and p.startswith(ARRANQUE[cap]):
            zona = True

        # apartados en mayúsculas
        h = re.sub(r'\*\*', '', re.sub(r'^#+\s*', '', p)).strip()
        h = re.sub(r'\s+', ' ', h)
        if h in APARTADOS and (p.startswith('#') or p.startswith('**')):
            t = APARTADOS[h]
            out += ['', '#### ' + t[1:] if t.startswith('#') else '### ' + t]
            sub = False
            continue
        if p.startswith('####'):
            if h.endswith(':') and not h.startswith('Mantener'):  # «EAJ-PNV apuesta por:»
                out += ['', h]
            elif h.startswith('Mantener el espíritu'):  # medida con subpuntos
                out += ['', f'- **{h}**']
                sub = True
                continue
            else:
                out += ['', '#### ' + h]
            sub = False
            continue
        if p == '**Mejorar las redes e instalaciones de distribución eléctrica urbana**':
            out += ['', '#### ' + h]
            continue

        # viñetas
        if p.startswith('- '):
            out += ['', '  ' + p if sub else p]
            continue

        es_medida = zona and not p.startswith(NO_MEDIDA) and (
            p.startswith('**') or p.startswith(MEDIDA_EXTRA) or cap in TODO_MEDIDA)
        if es_medida:
            out += ['', '- ' + p]
        else:
            out += ['', p]
        # ¿la lista que sigue cuelga de este párrafo?
        sub = p.endswith(EXPOSITIVAS) or (es_medida and p.endswith(':'))
    return out
