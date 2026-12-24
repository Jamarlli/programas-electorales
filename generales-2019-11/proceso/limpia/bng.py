"""Limpieza propia del programa del BNG (Eleccións xerais, novembro de 2019, en gallego).

Estructura del PDF (53 páginas): portada (p. 1), portadilla (p. 2), «Introdución» y catorce capítulos
«01 … 14» con apartados sin numerar en negrita; al final, un «Anexo» con los compromisos asumidos con
entidades sociales (un apartado por entidad). Las propuestas son viñetas «•». No hay índice. El pie de
página («Programa electoral do BNG. Xerais Novembro 2019 · N») no llega al bruto.

Fallos de la conversión que se reparan aquí:
- el número del capítulo sale a veces en un título aparte («## 01» + «## **Título**»);
- viñetas dobles «- •»;
- viñetas partidas por el salto de línea o de página que la conversión abre como viñeta o subviñeta
  nueva («- Exixir … para a» + «- recepción …»), o cuyo final empieza por mayúscula («Réxime Xeral…»);
- el título de la entidad ESCULCA del anexo, pegado a su primer párrafo;
- en el apartado de la AGAL, los puntos «1.»/«2.» salen como títulos: pasan a medidas numeradas, con sus
  letras a), b)… como subpuntos.
"""
import re

TITULO = '# Programa electoral do BNG. Xerais novembro 2019'

# (final de la línea anterior, arranque de la continuación) en viñetas partidas
CORTES = (
    ('ao servizo de transformación', 'e desenvolvemento de Galiza.'),
    ('acordos parlamentares para a', 'recepción e difusión'),
    ('integración completa no', 'Réxime Xeral da Seguridade Social'),
)


def _cola(s):
    return re.sub(r'^\s*-\s+', '', s).strip()


def limpiar(lineas):
    out = []
    agal = False
    for l in lineas:
        s = l.strip()
        if not s:
            out.append('')
            continue
        # portada: se sustituye por el título del programa
        if s.startswith('**Con Voz Propia**') or s.startswith('Programa electoral do BNG **Xerais'):
            continue
        if s.startswith('# Programa electoral do BNG'):
            out.append(TITULO)
            continue
        # «## 01» + «## **Título**»
        m = re.match(r'^##\s+(\d\d)\s*$', s)
        if m:
            out.append(f'## {m.group(1)}')
            continue
        if s.startswith('## ') and out:
            k = len(out) - 1
            while k >= 0 and not out[k].strip():
                k -= 1
            if k >= 0 and re.match(r'^## \d\d$', out[k]):
                out[k] = out[k] + ' ' + s[3:].replace('**', '').strip()
                del out[k + 1:]
                continue
        s = re.sub(r'^-\s+•\s*', '- ', s)
        l = re.sub(r'^-\s+•\s*', '- ', l)
        if s == '## **ANEXO**':
            out.append('## Anexo')
            continue
        m = re.match(r'^\*\*<u>(ESCULCA \(Asociación para a defensa dos dereitos e liberdades\))</u>\*\*\s*(.*)$', s)
        if not m:
            m = re.match(r'^\*\*(ESCULCA \(Asociación para a defensa dos dereitos e liberdades\))\*\*\s*(.*)$', s)
        if m:
            out += [f'### {m.group(1)}', '', m.group(2)]
            continue
        if s.startswith('### ') and 'AGAL' in s:
            agal = True
        elif s.startswith('### ') and agal and not re.match(r'^### \d\.', s):
            agal = False
        if agal:
            m = re.match(r'^### (\d\.\s.*)$', s)
            if m:
                out.append(m.group(1))
                continue
            if re.match(r'^[a-d]\) ', s):
                out.append('  - ' + s)
                continue
        # viñetas partidas
        k = len(out) - 1
        while k >= 0 and not out[k].strip():
            k -= 1
        cola = _cola(l)
        if k >= 0 and any(out[k].rstrip().endswith(a) and cola.startswith(b) for a, b in CORTES):
            out[k] = out[k].rstrip() + ' ' + cola
            del out[k + 1:]
            continue
        out.append(l)
    # quitar las líneas en blanco entre la cabecera de AGAL y sus subpuntos para que formen lista
    res = []
    for l in out:
        if l.startswith('  - ') :
            while res and not res[-1].strip():
                res.pop()
        res.append(l)
    return res
