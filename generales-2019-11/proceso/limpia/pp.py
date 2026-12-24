"""Limpieza propia del programa del Partido Popular (Elecciones generales 10N 2019): «Por todo lo que nos une.
Programa electoral 2019».

Estructura del PDF (59 páginas): portada, una foto sin texto (p. 2), una introducción sin título en letra grande
(pp. 3-10), diez capítulos con portadilla («N» en grande + título en mayúsculas) y 200 medidas numeradas «N_»
correlativas en todo el programa, con rótulos de apartado en mayúsculas («SANIDAD», «CULTURA»…). La última página
es el lema «#ContigoSumamos».

- Introducción → párrafos (la conversión la pone entera en negrita: se quita).
- Capítulos → «## N. Título», con el número de la portadilla, que la conversión pierde.
- Apartados → «###».
- Medidas → «N. texto»; las líneas que siguen a una medida sin ser medida ni título (corte de página o un segundo
  párrafo de la medida) se unen a ella; la lista de la 165 → subpuntos «  - ».
- Reparaciones comprobadas en el PDF: tres frases de la introducción con las palabras desordenadas por el texto
  justificado («sin exclusiones para tratar de desbloquear», «se han congelado y todos», «gobiernos
  autonómicos»), el guion de «2021-2027» perdido a final de línea y las medidas 181 y 194, que salen pegadas a la
  anterior.
"""
import re

TITULO = '# Por todo lo que nos une. Programa electoral 2019'

CAPITULOS = [
    'LA CONSTITUCIÓN, LA UNIÓN DE TODOS LOS ESPAÑOLES.',
    'UNA REVOLUCIÓN FISCAL PARA LA REACTIVACIÓN DEL EMPLEO Y LA COMPETITIVIDAD.',
    'POR UNA ECONOMÍA MODERNA Y AVANZADA.',
    'POR UNA EDUCACIÓN DE CALIDAD Y EN LIBERTAD.',
    'MÁS Y MEJOR SOCIEDAD DEL BIENESTAR.',
    'FAMILIA. POLÍTICAS SOCIALES PARA LA IGUALDAD DE OPORTUNIDADES.',
    'MÁS OPORTUNIDADES PARA LAS PERSONAS.',
    'UNA ESPAÑA SOSTENIBLE CON FUTURO.',
    'UNA MEJOR DEMOCRACIA.',
    'RETOS GLOBALES DE UNA SOCIEDAD ABIERTA',
]

TITULOS_CAP = [
    'La Constitución, la unión de todos los españoles',
    'Una revolución fiscal para la reactivación del empleo y la competitividad',
    'Por una economía moderna y avanzada',
    'Por una educación de calidad y en libertad',
    'Más y mejor sociedad del bienestar',
    'Familia. Políticas sociales para la igualdad de oportunidades',
    'Más oportunidades para las personas',
    'Una España sostenible con futuro',
    'Una mejor democracia',
    'Retos globales de una sociedad abierta',
]

APARTADOS = {
    'I + D + i': 'I + D + i', 'AUTÓNOMOS': 'Autónomos', 'EMPLEO': 'Empleo', 'TURISMO': 'Turismo',
    'UNIVERSIDADES': 'Universidades', 'DEPORTE': 'Deporte', 'SANIDAD': 'Sanidad', 'CONSUMO': 'Consumo',
    'DEPENDENCIA': 'Dependencia', 'PENSIONES': 'Pensiones', 'FAMILIA': 'Familia', 'DISCAPACIDAD': 'Discapacidad',
    'SERVICIOS SOCIALES': 'Servicios sociales', 'IGUALDAD': 'Igualdad', 'VIOLENCIA DE GÉNERO': 'Violencia de género',
    'MOVILIDAD': 'Movilidad', 'INFRAESTRUCTURAS': 'Infraestructuras', 'VIVIENDA Y URBANISMO': 'Vivienda y urbanismo',
    'CULTURA': 'Cultura', 'ENERGÍA Y CAMBIO CLIMÁTICO': 'Energía y cambio climático',
    'MEDIO AMBIENTE': 'Medio ambiente', 'AGRICULTURA, GANADERÍA Y PESCA': 'Agricultura, ganadería y pesca',
    'AGUA': 'Agua', 'MEDIO RURAL': 'Medio rural', 'JUSTICIA': 'Justicia', 'FUNCIÓN PÚBLICA': 'Función pública',
    'TRANSPARENCIA Y REGENERACIÓN': 'Transparencia y regeneración', 'TERRORISMO': 'Terrorismo',
    'INMIGRACIÓN': 'Inmigración', 'ACCIÓN EXTERIOR': 'Acción exterior', 'UNIÓN EUROPEA': 'Unión Europea',
    'DEFENSA': 'Defensa', 'EMIGRACIÓN: ESPAÑOLES EN EL EXTERIOR': 'Emigración: españoles en el exterior',
}

ARREGLOS = [
    ('sin exclusiones tratar de para desbloquear', 'sin exclusiones para tratar de desbloquear'),
    ('las reformas se han todos congelado y los', 'las reformas se han congelado y todos los'),
    ('la conformación de autonómicos gobiernos y municipales', 'la conformación de gobiernos autonómicos y municipales'),
    ('Innovación 20212027', 'Innovación 2021-2027'),
    ('institucional. **181_**', 'institucional.\n\n**181_**'),
    ('VI Flota. **194_**', 'VI Flota.\n\n**194_**'),
    # párrafo de la introducción cortado por el salto de página
    ('superar la**\n\n**fragmentación', 'superar la fragmentación'),
]


def limpiar(lineas):
    texto = '\n'.join(l.rstrip() for l in lineas)
    for a, b in ARREGLOS:
        if texto.count(a) != 1:
            raise SystemExit(f'pp: no encuentro una vez {a!r}')
        texto = texto.replace(a, b)
    ls = [l.strip() for l in texto.split('\n')]
    i0 = next(i for i, l in enumerate(ls) if l.startswith('**Por segunda vez'))

    out = [TITULO, '']
    cap, nmed = 0, 0
    en_medida = False
    for s in ls[i0:]:
        if not s or s in ('**PROGRAMA ELECTORAL 2019**', '#ContigoSumamos'):
            continue
        plano = re.sub(r'^#+\s*', '', s).replace('**', '').strip()
        if cap < len(CAPITULOS) and plano == CAPITULOS[cap]:
            out.extend([f'## {cap + 1}. {TITULOS_CAP[cap]}', ''])
            cap += 1
            en_medida = False
            continue
        if plano in APARTADOS and (s.startswith('#') or s.startswith('**')):
            out.extend([f'### {APARTADOS[plano]}', ''])
            en_medida = False
            continue
        m = re.match(r'^\*\*(\d+)(?:_\*\*|\*\*\s*\.)\s*(.*)$', s)
        if m:
            nmed += 1
            if int(m.group(1)) != nmed:
                raise SystemExit(f'pp: medida {m.group(1)} fuera de orden (esperaba {nmed})')
            out.extend([f'{nmed}. {m.group(2)}', ''])
            en_medida = True
            continue
        if s.startswith('#'):
            raise SystemExit(f'pp: título no previsto: {s!r}')
        if nmed == 0:  # introducción, entera en negrita
            out.extend([s.replace('**', '').strip(), ''])
            continue
        if not en_medida:
            raise SystemExit(f'pp: texto fuera de medida: {s[:80]!r}')
        if s.startswith('- '):  # lista de supuestos de la medida 165
            out[-1:] = ['  - ' + s[2:], '']
            continue
        # continuación de la medida (o de su subpunto) tras un corte de página o en otro párrafo
        out[-2] = out[-2].rstrip() + ' ' + s
    if cap != len(CAPITULOS) or nmed != 200:
        raise SystemExit(f'pp: salen {cap} capítulos y {nmed} medidas')
    return out
