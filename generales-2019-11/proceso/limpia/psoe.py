"""Limpieza propia del programa del PSOE para las elecciones generales del 10 de noviembre de 2019.

Estructura del PDF (54 páginas): portada («AHORA, PROGRESO.»), índice de once páginas (pp. 2-12), introducción
(pp. 13-17) y seis capítulos numerados («1. EMPLEO DIGNO Y PENSIONES JUSTAS»…), con apartados «2.1.», subapartados
«2.1.1.» y, en «2.2.4.», un nivel más («2.2.4.1.»). Cada página lleva la cabecera «AHORA,PROGRESO.» y el número de
página, que la conversión casi siempre quita.

- Se quita el índice: todo lo anterior al título «INTRODUCCIÓN» del cuerpo.
- Títulos: la lista TITULOS sigue los rótulos del cuerpo. Se reconocen por su texto, vengan como título, como
  negrita sola o como punto de lista («- **2.3. …**»). Capítulos → «##», apartados → «###», subapartados → «####»
  y los de «2.2.4.» → «#####». La introducción es «##».
- Medidas: en los capítulos 1, 5 y 6 (y en 2.3.2 y 2.3.6) son párrafos numerados con arranque en negrita
  («1.1.», «5.2.3.», «6.10.»); en el resto, viñetas. Todas pasan a «- » de primer nivel conservando su número
  dentro del texto. La conversión sangra al azar algunas viñetas que en el PDF están al mismo nivel que las demás;
  solo quedan como subpuntos («  - ») las que siguen a una medida que acaba en dos puntos (los cuatro vectores
  de 2.2.1, la carrera investigadora de 4.1 y lo que impulsará el PSOE en 6.3).
- Los párrafos que siguen dentro de una medida numerada sin número propio (en 1.7 y 6.6) quedan como párrafos.
- Párrafos cortados por un salto de página se unen aunque la continuación empiece por mayúscula; se quita el
  número de página que quedó en medio («mediante la 31»).
"""
import re
from clean import plain, norm

TITULO = '# Ahora, progreso.'

TITULOS = [
    (2, 'Introducción'),
    (2, '1. Empleo digno y pensiones justas'),
    (2, '2. Feminismo, lucha contra la desigualdad social y calidad democrática'),
    (3, '2.1. Agenda Feminista'),
    (4, '2.1.1. Igualdad de oportunidades en el empleo y la ocupación'),
    (4, '2.1.2. Lucha contra la violencia machista'),
    (4, '2.1.3. Derechos sexuales y reproductivos. Por una maternidad libremente decidida'),
    (4, '2.1.4. Contra los vientres de alquiler'),
    (3, '2.2. Lucha contra la desigualdad social'),
    (4, '2.2.1. Educación'),
    (4, '2.2.2. Vivienda'),
    (4, '2.2.3. Cultura y Deporte'),
    (4, '2.2.4. Sanidad, Bienestar Social y Consumo'),
    (5, '2.2.4.1. Derecho a la salud y asistencia sanitaria'),
    (5, '2.2.4.2. Servicios Sociales'),
    (5, '2.2.4.3 Protección para todo tipo de familias'),
    (5, '2.2.4.4. Consumo'),
    (5, '2.2.4.5. Pobreza energética.'),
    (5, '2.2.4.6. Prevención de adicciones'),
    (4, '2.2.5. Fiscalidad'),
    (3, '2.3. Calidad democrática y garantía de derechos y libertades de la ciudadanía'),
    (4, '2.3.1. Mejora de la calidad democrática, anticorrupción y transparencia'),
    (4, '2.3.2. Derechos de las personas con discapacidad'),
    (4, '2.3.3. Igualdad de trato y diversidad'),
    (4, '2.3.4. Inmigración'),
    (4, '2.3.5. Memoria democrática'),
    (4, '2.3.6. Lucha contra el terrorismo y atención a sus víctimas'),
    (4, '2.3.7 Justicia independiente'),
    (3, '2.4. Jóvenes'),
    (2, '3. Emergencia climática y transición ecologica de la economía'),
    (3, '3.1. Emergencia climática'),
    (3, '3.2. Transición ecológica de la economía'),
    (3, '3.3. Agricultura y pesca sostenibles'),
    (2, '4. Avance científico, tecnológico y transición digital'),
    (3, '4.1. Investigación, Desarrollo e Innovación (I+D+i)'),
    (3, '4.2. Transformación digital'),
    (2, '5. Estructura territorial'),
    (3, '5.1. Estado autonómico'),
    (3, '5.2. Reto demográfico en el medio rural'),
    (3, '5.3. Agenda 2030'),
    (2, '6. España en Europa, España en el mundo'),
]

TERM = tuple('.:;!?)»"”…')
CABECERA = re.compile(r'^(#+\s*)?(\*\*)?AHORA, ?PROGRESO\.(\*\*)?$')


def sin_marcas(s):
    return plain(re.sub(r'^\s*-\s+', '', s))


def acaba(s):
    """Último carácter significativo, sin cierres de negrita."""
    return re.sub(r'[\s*]+$', '', s)[-1:]


def limpiar(lineas):
    ini = next(i for i, l in enumerate(lineas) if re.match(r'^#+\s*\*\*INTRODUCCIÓN\*\*', l.strip()))
    ls = [l.rstrip() for l in lineas[ini:] if l.strip() and not CABECERA.match(l.strip())]

    out = []  # (texto, tipo) con tipo en 'tit', 'med', 'sub', 'par'
    k = 0
    for l in ls:
        s = l.strip()
        # título del cuerpo, venga como título, negrita o punto de lista
        if k < len(TITULOS) and norm(sin_marcas(s)) == norm(TITULOS[k][1]):
            nv, tit = TITULOS[k]
            out.append(('#' * nv + ' ' + tit, 'tit')); k += 1; continue
        # número de página que quedó al final de una línea cortada: «mediante la 31»
        s = re.sub(r'(?<=[a-záéíóúñ]) \d{1,2}$', '', s)
        # negrita rota: «**notificación. I** ncorporaremos»
        s = s.replace('**notificación. I** ncorporaremos', '**notificación.** Incorporaremos')
        # ordinal en superíndice partido en tres negritas: «**1**<sup>**er**</sup> **Plan»
        s = s.replace('**1**<sup>**er**</sup> **', '**1er ')
        # espacio que la conversión mete entre el cierre de negrita y la puntuación
        s = re.sub(r'\*\* +([,.;:])', r'**\1', s)
        m = re.match(r'^(\s*)- (.*)$', l)
        if m or re.match(r'^\*\*\d+(\.\d+)+\.', s):
            texto = re.sub(r'^\s*- ', '', s)
            # subpunto solo si sigue a una medida que acaba en dos puntos
            ult = next((t for t in reversed(out) if t[1] in ('med', 'tit')), None)
            if m and m.group(1) and ult and ult[1] == 'med' and acaba(ult[0]) == ':':
                out.append(('  - ' + texto, 'sub'))
            else:
                out.append(('- ' + texto, 'med'))
            continue
        if s.startswith('#'):
            raise SystemExit(f'Título no previsto: {s!r} (se esperaba {TITULOS[k][1]!r})')
        # salto de página a media frase: se une aunque siga en mayúscula
        if out and out[-1][1] != 'tit' and acaba(out[-1][0]) not in TERM:
            p, cur = out[-1][0].rstrip(), s
            if p.endswith('**') and cur.startswith('**'):
                p, cur = p[:-2].rstrip(), cur[2:]
            out[-1] = ((p[:-1] + cur) if re.search(r'[a-záéíóúñ]-$', p) else (p + ' ' + cur), out[-1][1])
            continue
        # párrafo normal, o párrafo que sigue dentro de una medida (1.7, 6.6)
        out.append((s, 'par'))
    if k < len(TITULOS):
        raise SystemExit(f'Títulos no encontrados a partir de: {TITULOS[k][1]!r}')

    res = [TITULO, '']
    for t, _ in out:
        res += [t, '']
    return res
