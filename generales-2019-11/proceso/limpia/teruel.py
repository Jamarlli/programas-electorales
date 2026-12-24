"""Limpieza propia del programa de la Agrupación de Electores «Teruel Existe» (Elecciones generales del 10 de
noviembre de 2019).

Teruel Existe publicó el programa como entrada de su web (2 de noviembre de 2019); el PDF (3 páginas) se generó
con proceso/ocr/web_html.py a partir de la copia descargada: una nota inicial sobre la procedencia del documento,
el título «Programa electoral Teruel Existe», cuatro párrafos de presentación, el encabezado «Teruel Existe nos
comprometemos a trabajar en el Congreso y el Senado para exigir:» y los cinco ejes en mayúsculas (sin formato de
título), cada uno con su lista de viñetas. No hay cabeceras, pies ni folios.

- La nota inicial («Documento generado a partir de…») no es del partido: se quita.
- Título → «# Programa electoral Teruel Existe».
- El encabezado del compromiso → «##»; los cinco ejes → «###» en minúsculas normales.
- Cada viñeta es una medida («- »).
- Arreglos de la conversión: las viñetas «Descentralización…» y «Elevación de aguas…», que el bruto pega a la
  anterior (en el PDF y en la web son viñetas aparte); la viñeta «A-40…», cortada por el salto de página; «TeruelZaragoza», que pierde el
  guion del final de línea («Teruel-Zaragoza» en el PDF).
"""
import re

TITULO = '# Programa electoral Teruel Existe'

EJES = {
    'PACTO DE ESTADO CONTRA LA DESPOBLACIÓN': 'Pacto de Estado contra la despoblación',
    'MEDIO RURAL': 'Medio rural',
    'COMUNICACIONES Y ACCESIBILIDAD': 'Comunicaciones y accesibilidad',
    'TELECOMUNICACIONES': 'Telecomunicaciones',
    'TRANSICIÓN JUSTA': 'Transición justa',
}

# viñetas que el bruto pega a la anterior (en el PDF y en la web son viñetas aparte)
PEGADAS = ('Descentralización de las sedes de órganos de la Administración', 'Elevación de aguas: completar')


def limpiar(lineas):
    out = []
    for l in lineas:
        s = l.strip()
        if not s:
            continue
        if s.startswith('Documento generado a partir de una página web'):
            continue
        s = s.replace('TeruelZaragoza', 'Teruel-Zaragoza')
        if s.startswith('# '):
            out.append(TITULO)
            continue
        m = re.match(r'^## \*\*(.+?)\*\*$', s)
        if m:
            out.append(f'## {m.group(1).strip()}')
            continue
        t = re.sub(r'^#+\s*', '', s)
        if t in EJES:
            out.append(f'### {EJES[t]}')
            continue
        if s.startswith('- '):
            for p in PEGADAS:
                i = s.find(p)
                if i > 0:
                    out.append(s[:i].rstrip())
                    s = '- ' + s[i:]
            out.append(s)
            continue
        if out and out[-1].startswith('- ') and s[:1].islower():
            # viñeta cortada por el salto de página
            out[-1] = out[-1] + ' ' + s
            continue
        out.append(s)
    res = []
    for l in out:
        if res:
            res.append('')
        res.append(l)
    return res
