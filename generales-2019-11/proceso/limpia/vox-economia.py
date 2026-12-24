"""Limpieza propia del programa económico de VOX para las generales del 10 de noviembre de 2019.

El PDF (17 páginas) es «Programa económico. Resumen ejecutivo», con «Elecciones 10N» en portada y
contraportada. Tiene índice (p. 2), una página de principios («Recuerda siempre»), una introducción
y seis capítulos en mayúsculas. Cada capítulo tiene exposición, un lema en mayúsculas («EN VOX
PENSAMOS QUE…») y una lista de medidas con letra («a.», «b.»…) tras «NUESTRAS PRINCIPALES MEDIDAS EN
ESTA ÁREA SON:». En impuestos, las medidas a, b y c tienen subpuntos con viñeta y párrafos
explicativos. Hay siete notas al pie numeradas.

Aquí:
- se pone como primera línea el título de la portada y se quitan el índice y la contraportada;
- los capítulos pasan a «## Título» en minúsculas normales (tabla CAPS);
- «NUESTRAS PRINCIPALES MEDIDAS…» y «EN VOX PENSAMOS QUE:» son frases de entrada, no títulos: se
  dejan como párrafos;
- los lemas en mayúsculas que la conversión puso como viñeta pasan a párrafo;
- las medidas «- a. …» quedan como punto de lista con su letra; los cuatro principios numerados de
  «Recuerda siempre» quedan como «N. »; los subpuntos, sangrados con dos espacios;
- se une la medida a de gasto público, cortada por el salto de página (p. 10-11);
- las notas al pie se pasan a párrafos «N texto» al final de su capítulo (las llamadas del cuerpo
  quedan como «<sup>N</sup>»).
"""
import re
import unicodedata

from clean import plain

TITULO = '# Programa económico. Resumen ejecutivo'

CAPS = {
    'RECUERDA SIEMPRE': 'Recuerda siempre',
    'INTRODUCCIÓN': 'Introducción',
    'EMPLEO Y PENSIONES. CREACIÓN Y SOSTENIBILIDAD': 'Empleo y pensiones. Creación y sostenibilidad',
    'FAMILIAS. LIBERTAD DE ELECCIÓN. PATRIMONIALIZACIÓN DE LAS FAMILIAS':
        'Familias. Libertad de elección. Patrimonialización de las familias',
    'REDUCCIÓN DEL GASTO PÚBLICO SUPERFLUO. SOSTENIBILIDAD DE LAS CUENTAS PÚBLICAS.':
        'Reducción del gasto público superfluo. Sostenibilidad de las cuentas públicas',
    'REDUCCIÓN DE IMPUESTOS. MÁS RENTA DISPONIBLE PARA LAS FAMILIAS':
        'Reducción de impuestos. Más renta disponible para las familias',
    'UNIDAD DE MERCADO. MENOS TRABAS PARA NUESTRAS EMPRESAS Y AUTÓNOMOS':
        'Unidad de mercado. Menos trabas para nuestras empresas y autónomos',
    'SECTOR EXTERIOR Y EMIGRACIÓN.': 'Sector exterior y emigración',
}

ENTRADAS = ('EN VOX PENSAMOS QUE:', 'NUESTRAS PRINCIPALES MEDIDAS EN ESTA ÁREA SON:')


def es_mayus(t):
    letras = [c for c in t if c.isalpha()]
    return len(letras) > 10 and all(c.isupper() for c in letras)


def limpiar(lineas):
    ls = [unicodedata.normalize('NFC', l.rstrip()) for l in lineas]
    # quitar todo hasta «RECUERDA SIEMPRE» (portada e índice) y desde «ELECCIONES 10N» (contraportada)
    ini = next(i for i, l in enumerate(ls) if plain(l) == 'RECUERDA SIEMPRE')
    fin = next(i for i, l in enumerate(ls) if plain(l) == 'ELECCIONES 10N')
    ls = ls[ini:fin]

    out = [TITULO, '']
    notas = []
    pendiente_union = False

    def volcar_notas():
        for n in notas:
            out.extend([n, ''])
        notas.clear()

    for l in ls:
        s = l.strip()
        if not s:
            if not pendiente_union:
                out.append('')
            continue
        # referencias a nota: «estructural<sup>1</sup> .» -> «estructural<sup>1</sup>.»
        s = re.sub(r'(</sup>) +([.,;:])', r'\1\2', s)
        if s.startswith('#'):
            t = plain(s)
            if t in CAPS:
                volcar_notas()
                out.append('## ' + CAPS[t])
                continue
            if t in ENTRADAS:
                out.append(t)
                continue
            if pendiente_union:  # «##### estructura central del Estado.»
                out[-1] = out[-1] + ' ' + t
                pendiente_union = False
                continue
            raise ValueError(f'título inesperado: {s}')
        # notas al pie: «- 1 Los expertos…», «> 4 Porcentaje…», «- 7 http://…»
        m = re.match(r'^(?:- |> )(\d) (.*)$', s)
        if m:
            notas.append(f'{m.group(1)} {m.group(2)}')
            continue
        # medida cortada por el salto de página (p. 10)
        if s.endswith(' en la') and s.startswith('- a. Integración'):
            out.append(s)
            pendiente_union = True
            continue
        if l.startswith('   - '):  # subpuntos con viñeta
            out.append('  - ' + s[2:])
            continue
        m = re.match(r'^(\d)\. (.*)$', s)
        if m:  # principios numerados de «Recuerda siempre»
            out.append(f'{m.group(1)}. {m.group(2)}')
            continue
        if s.startswith('- ') and es_mayus(s[2:]):  # lema en mayúsculas
            out.append(s[2:])
            continue
        out.append(s)
    volcar_notas()

    # párrafo de la introducción cortado por el salto de página (p. 4-5)
    texto = '\n'.join(out)
    texto = texto.replace('nuestros trabajadores, autónomos\n\ny empresarios',
                          'nuestros trabajadores, autónomos y empresarios')
    return texto.split('\n')
