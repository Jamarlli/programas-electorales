"""Limpieza propia del programa de Sumar «Un programa por ti» (generales del 23 de julio de 2023).

Estructura del PDF: portada (imagen), índice (pp. 2-5) y cinco bloques sin numerar, cada uno con su
página-portada: capítulos «N.», subcapítulos «N.N.», apartados en mayúsculas «I., II.…» y medidas
numeradas con el título en negrita («**N. Título.** Texto»), que se pasan a «N. **Título.** Texto».
- Bloques -> ##, capítulos -> ###, subcapítulos -> ####, apartados romanos -> ##### (en minúsculas).
- En «La transición ecológica justa» y en «Un feminismo del 99%» hay medidas con submedidas «N.M.»:
  cada submedida es su propio punto «- **N.M. …**»; si la medida madre es solo un título, va en el
  mismo bloque que su primera submedida para no dejar un extracto que sea solo un título.
- El programa internacional no numera medidas: sus «N. Título.» (1-35) son apartados (####) y las
  viñetas que cuelgan de ellos son las medidas.
- Las viñetas de las demás partes son subpuntos de la medida anterior (o del párrafo de exposición
  anterior) y van sangradas. Los párrafos que siguen a una medida se pegan a ella.
- La conversión pierde algunas líneas que el PDF pone arriba de la página (donde van las cabeceras):
  se reponen con el texto exacto del PDF (FALTAN).
"""
import re

TITULO = '# Un programa por ti'

BLOQUES = {
    'Una democracia económica y ecosocial al servicio de las personas':
        'Una democracia económica y ecosocial al servicio de las personas',
    'Una sociedad del bienestar justa, saludable y verde': 'Una sociedad del bienestar justa, saludable y verde',
    'Un proyecto para ensanchar la democracia': 'Un proyecto para ensanchar la democracia',
    'Un programa internacional. España, potencia de paz y de progreso':
        'Un programa internacional. España, potencia de paz y de progreso',
    'Un proyecto de educación, universidad, conocimiento, ciencia, cultura, deporte, innovación y '
    'digitalización para la cohesión social y la transición justa y sostenible':
        'Un proyecto de educación, universidad, conocimiento, ciencia, cultura, deporte, innovación y '
        'digitalización para la cohesión social y la transición justa y sostenible',
}

# Capítulos (3) y subcapítulos (4), en el orden del documento
CAPS = [
    (3, '1. Economía'), (4, '1.1. Economía para una vida mejor'), (4, '1.2. Consumo sostenible y con derechos'),
    (3, '2. Trabajo decente. Mejorar la vida de las personas trabajadoras'),
    (3, '3. La transición ecológica justa, el desafío de nuestro tiempo'),
    (3, '4. Por un mundo rural vivo y activo'), (4, '4.1. Agricultura y mundo rural'),
    (4, '4.2. Pesca, sostenbilidad y sector pesquero'), (4, '4.3. Alimentación saludable'),
    (3, '5. Hábitat para la vida'), (4, '5.1. Ciudades y pueblos habitables'), (4, '5.2. Derecho a la vivienda'),
    (4, '5.3. Movilidad sostenible'),
    (3, '1. Políticas de bienestar y de cuidados'), (3, '2. Derecho a la salud'),
    (3, '3. Protección de los derechos de los niños y las niñas y de sus familias'),
    (3, '4. Envejecer con autonomía y seguridad'), (3, '5. Inclusión de personas con discapacidad'),
    (3, '6. Un país para jóvenes'), (3, '7. Migraciones. Frenar el racismo y la xenofobia'),
    (3, '1. Feminismos e igualdad'), (4, '1.1. Un feminismo del 99%'), (4, '1.2. Derechos y libertades LGTBI+'),
    (3, '2. Democracia de calidad'), (4, '2.1. Democratización y sociedad civil'),
    (4, '2.2. Administración y buen gobierno'), (4, '2.3. Modelo territorial'),
    (3, '3. Un país más justo'), (4, '3.1. Un modelo de justicia'), (4, '3.2. Políticas de seguridad y prevención'),
    (4, '3.3. Memoria democrática'),
    (3, '1. Una política exterior para cuidar la democracia y el planeta'),
    (3, '2. Una Europa que proteja a las personas'),
    (3, '3. Una política de desarrollo a favor de la justicia global'),
    (3, '4. Una política de movilidad humana con los derechos humanos en el centro'),
    (3, '1. Derecho a la educación y sistema educativo'), (3, '2. Universidad, ciencia e innovación'),
    (4, '2.1. Universidad'), (4, '2.2. Ciencia e innovación'),
    (3, '3. Cultura y deporte'), (4, '3.1. Cultura'), (4, '3.2. Deporte'),
    (3, '4. Digitalización con derechos'),
]
CAP = {t: n for n, t in CAPS}

# Líneas que la conversión perdió (arriba de la página, en la franja de las cabeceras):
# (texto exacto del PDF, inicio de la línea del bruto delante de la que va)
FALTAN = [
    ('##### **12. Un servicio exterior moderno y democrático.**', '- Reordenaremos las prioridades de la política exterior'),
    ('#### **2. Una Europa que proteja a las personas**', '##### **13. Un Pacto Verde Europeo'),
    ('#### **3. Una política de desarrollo a favor de la justicia global**', '##### **24. Una cooperación al servicio'),
    ('#### **4. Una política de movilidad humana con los derechos humanos en el centro**',
     '##### **31. Abandono del paradigma securitario'),
]
# Primeras líneas de página perdidas que terminan un párrafo: (final del párrafo en el bruto, texto que falta)
CORTADAS = [
    ('sino que sea', 'siempre necesario el diálogo y el pacto con las autonomías.'),
    ('convirtiendo a España', 'en una potencia internacional en industria verde en 2030.'),
    ('herramientas de software libre', 'disponibles y actualizadas.'),
]

# Nombres propios y siglas de los apartados en mayúsculas
PROPIOS = [('españa', 'España'), ('europa', 'Europa'), (' ods', ' ODS'), ('losu', 'LOSU'), ('(pdi)', '(PDI)'),
           ('(ptgas)', '(PTGAS)'), ('personal docente e investigador', 'Personal Docente e Investigador'),
           ('personal técnico, de gestión y de administración y servicios',
            'Personal Técnico, de Gestión y de Administración y Servicios'),
           ('pilar europeo de derechos sociales', 'Pilar Europeo de Derechos Sociales')]

TERM = tuple('.:;!?')
ROMANO = re.compile(r'^([IVX]+)\. (.+)$')
MEDIDA = re.compile(r'^\d+\. ')
SUBMEDIDA = re.compile(r'^- \*\*\d+\.\d+')


def plano(s):
    s = re.sub(r'^#+\s*', '', s.strip())
    return re.sub(r'\s+', ' ', s.replace('**', '')).strip()


def frase(t):
    t = t.lower().rstrip('.')
    t = t[0].upper() + t[1:]
    t = re.sub(r'\. ([a-záéíóú])', lambda m: '. ' + m.group(1).upper(), t)
    for a, b in PROPIOS:
        t = re.sub(re.escape(a), b, t, flags=re.I)
    return t


def fin(s):
    return re.sub(r'[\s*_]+$', '', s)


def limpiar(lineas):
    # 1. Fuera la portada y el índice
    ini = next(i for i, l in enumerate(lineas) if l.startswith('# **Una democracia económica'))
    lineas = lineas[ini:]

    # 2. Reparaciones puntuales de la conversión
    fix = [
        ('**5.** I **nclusión', '**5. Inclusión'),
        ('públicas** **_._** Para', 'públicas.** Para'),
        ('contratación pública.** ● Regular', 'contratación pública.**\n- Regular'),
        ('#### **4. Digitalización con derechos Medidas para una transición tecnológica justa, sostenible y con derechos**',
         '#### **4. Digitalización con derechos**\n\n**Medidas para una transición tecnológica justa, sostenible y con derechos**'),
    ]
    res = []
    for l in lineas:
        for a, b in fix:
            l = l.replace(a, b)
        for a, b in CORTADAS:
            if l.rstrip().endswith(a):
                l = l.rstrip() + ' ' + b
        for falta, antes in FALTAN:
            if l.startswith(antes):
                res += [falta, '']
        res += l.split('\n')
    lineas = res

    # 3. Títulos y medidas
    out, bloque = [], ''
    for l in lineas:
        s = l.strip()
        if not s:
            out.append(''); continue
        t = plano(s)
        if t in BLOQUES:
            bloque = t
            out.append('## ' + BLOQUES[t]); continue
        if t == 'Introducción':
            out.append('### Introducción'); continue
        if t in CAP and (s.startswith('#') or s.startswith('**')):
            out.append('#' * CAP[t] + ' ' + t); continue
        if t == 'Medidas para una transición tecnológica justa, sostenible y con derechos':
            out.append('#### ' + t); continue
        m = ROMANO.match(t)
        if m and m.group(2).upper() == m.group(2) and (s.startswith('#') or s.startswith('**')):
            out.append(f'##### {m.group(1)}. {frase(m.group(2))}'); continue
        if bloque.startswith('Un programa internacional') and s.startswith('#####') and re.match(r'^\d+\. ', t):
            out.append('#### ' + t); continue
        s = re.sub(r'^#+\s*', '', s)
        s = re.sub(r'^-\s*●\s*', '- ', s)
        # medidas: «**N. Título.** Texto» / «**N.** Texto» / submedidas «**N.M. Título.**»
        s = re.sub(r'^(?:- )?\*\*(\d+\.\d+)\.?\s*', r'- **\1. ', s)
        s = re.sub(r'^\*\*(\d+)\.\*\*\s*', r'\1. ', s)
        s = re.sub(r'^\*\*(\d+)\.\s+', r'\1. **', s)
        s = s.replace('- **3.1. ** Tal como', '- **3.1.** Tal como')
        s = re.sub(r'^(?:- )?(\*\*[a-d]\)\*\*)', r'    - \1', s)
        out.append(s)
    lineas = out

    # 4. Viñetas como subpuntos, párrafos de la medida y párrafos cortados por el salto de página
    out, en_medida, bloque = [], False, ''

    def ultimo():
        k = len(out) - 1
        while k >= 0 and not out[k].strip():
            k -= 1
        return k

    for l in lineas:
        s = l.strip()
        if not s:
            out.append(''); continue
        if l.startswith('#'):
            if l.startswith('## '):
                bloque = l
            en_medida = False
            out.append(l); continue
        k = ultimo()
        prev = out[k] if k >= 0 else ''
        if MEDIDA.match(l) or SUBMEDIDA.match(l):
            # medida madre que es solo un título: va en el bloque de su primera submedida
            if SUBMEDIDA.match(l) and MEDIDA.match(prev) and prev.rstrip().endswith('**') \
                    and prev.count('**') == 2 and en_medida:
                del out[k + 1:]
            en_medida = True
            out.append(l); continue
        if l.startswith('    - '):
            out.append(l); continue
        if s.startswith('- '):
            if 'internacional' in bloque:
                out.append(s)  # las viñetas son las medidas
                en_medida = True
            else:
                out.append('  - ' + s[2:].strip())
            continue
        if re.match(r'^(\*\*)?[a-záéíóúñ(«"]', s):  # continuación en minúscula: la une join_broken
            out.append(s); continue
        if k >= 0 and not prev.startswith('#') and not fin(prev).endswith(TERM):
            # párrafo cortado por el salto de página, o título de medida en negrita sin punto
            out[k] = prev.rstrip() + ' ' + s
            del out[k + 1:]
            continue
        if en_medida and not s.startswith('Estas medidas, unidas'):  # cierre del apartado
            if MEDIDA.match(prev) and prev.rstrip().endswith('**'):  # «N. **Título.**» + texto
                out[k] = prev.rstrip() + ' ' + s
            else:  # otro párrafo de la misma medida
                del out[k + 1:]
                out.append('   ' + s)
            continue
        out.append(l)
    lineas = out

    # 5. Espacios de la conversión antes de la puntuación tras una negrita
    lineas = [re.sub(r'(\*\*|_) +([,.;:])', r'\1\2', l) for l in lineas]
    return [TITULO, ''] + lineas
