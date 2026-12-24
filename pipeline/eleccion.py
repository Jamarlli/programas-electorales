"""Rutas y datos de una elección, comunes a todos los scripts del pipeline.

Cada elección se nombra por su id de elecciones.json (tipo-AAAA-MM, p. ej. generales-2023-07) y tiene sus datos
de trabajo en <eleccion>/proceso/:

    partidos.json        un programa por entrada: id, clave, pdf (ruta desde la raíz del repo)…
    limpia/<id>.py       la limpieza propia de cada programa
    markdown/            <CLAVE>_<año>_programa.md, con su cabecera
    extractos.json       los programas troceados (segment.py)
    taxonomia.json       temas, subtemas y preguntas de contraste de esa elección
    lotes/, clasif/      la clasificación por lotes; clasificacion.json, la fusionada
    ejes/                filtros.json, candidatos-NN.json y marcas-NN.json
    trad/                la traducción (lotes/, salida/, revision/, notas/, <idioma>.json)
    exportar/            lo que lee scripts/construir.py

La raíz es la del repo. Para probar el pipeline sobre otra carpeta con la misma estructura (con su
elecciones.json), se puede cambiar con la variable de entorno PROGRAMAS_RAIZ.
"""
import functools, hashlib, json, os, pathlib, re, sys

RAIZ = pathlib.Path(os.environ.get('PROGRAMAS_RAIZ') or pathlib.Path(__file__).resolve().parent.parent).resolve()
MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre',
         'noviembre', 'diciembre']
CAMARAS = {'congreso': 'Congreso', 'senado': 'Senado'}
# idioma de cada programa: campo «idioma» de partidos.json, con el nombre del idioma; si no lo tiene, castellano
CODIGO = {'castellano': 'es', 'catalán': 'ca', 'valenciano': 'va', 'gallego': 'gl', 'euskera': 'eu'}


class Eleccion:
    def __init__(self, eid):
        todas = json.loads((RAIZ / 'elecciones.json').read_text(encoding='utf-8'))['elecciones']
        info = next((e for e in todas if e['id'] == eid), None)
        if info is None:
            sys.exit(f'{eid}: no está en elecciones.json')
        self.id = eid
        self.info = info
        self.anio = info['fecha'][:4]
        self.dir = RAIZ / eid
        self.proceso = self.dir / 'proceso'

    def partidos(self):
        return json.loads((self.proceso / 'partidos.json').read_text(encoding='utf-8'))

    def partido(self, pid):
        p = next((p for p in self.partidos() if p['id'] == pid), None)
        if p is None:
            sys.exit(f'{pid}: no está en {self.proceso / "partidos.json"}')
        return p

    def markdown(self, clave):
        return self.proceso / 'markdown' / f'{clave}_{self.anio}_programa.md'

    def pdf(self, p):
        return RAIZ / p['pdf']

    def problema_pdf(self, p):
        """Por qué no vale el PDF de un programa que ya tiene Markdown, o None si vale: tiene que existir y ser el
        mismo del que salió el Markdown (el sha256_pdf de su cabecera). Las páginas de los extractos salen del PDF:
        con otra copia (otro proceso puede bajar y renombrar ficheros en fuentes/) cambiarían sin aviso."""
        pdf = self.pdf(p)
        if not pdf.is_file():
            return f"{p['id']}: no está el PDF {p['pdf']} (campo pdf de partidos.json)"
        m = re.search(r'^sha256_pdf:\s*"?([0-9a-f]{64})"?\s*$', self.markdown(p['clave']).read_text(encoding='utf-8').split('---', 2)[1], re.M)
        if m is None:
            return f"{p['id']}: la cabecera de {self.markdown(p['clave']).name} no tiene sha256_pdf"
        sha = sha256(pdf)
        if sha != m.group(1):
            return (f"{p['id']}: {p['pdf']} no es el PDF del que salió {self.markdown(p['clave']).name} "
                    f"(sha256 {sha[:12]}…, la cabecera dice {m.group(1)[:12]}…). Si el PDF ha cambiado de verdad, "
                    f"vuelve a pasar conv_uno.py y limpia_uno.py y usa actualizar_extractos.py")
        return None

    def pdf_comprobado(self, p):
        """El PDF de un programa con Markdown; para con un mensaje claro si no es el bueno (problema_pdf)."""
        e = self.problema_pdf(p)
        if e:
            sys.exit(e)
        return self.pdf(p)

    def cabecera(self):
        """La elección como la dice la cabecera de cada Markdown:
        «Elecciones generales (Congreso y Senado), 23 de julio de 2023»."""
        a, m, d = self.info['fecha'].split('-')
        fecha = f'{int(d)} de {MESES[int(m) - 1]} de {a}'
        tipo = self.info['tipo']
        if tipo == 'generales':
            return f"Elecciones generales ({' y '.join(CAMARAS[c] for c in self.info['camaras'])}), {fecha}"
        if tipo == 'europeas':
            return f'Elecciones al Parlamento Europeo, {fecha}'
        sys.exit(f'{self.id}: una votación de tipo {tipo} no tiene programas electorales')


@functools.cache
def _sha256(ruta, tam, mtime):
    return hashlib.sha256(pathlib.Path(ruta).read_bytes()).hexdigest()


def sha256(pdf):
    st = pdf.stat()
    return _sha256(str(pdf), st.st_size, st.st_mtime_ns)


def argumento(uso):
    """La elección del primer argumento de la línea de órdenes."""
    if len(sys.argv) < 2 or sys.argv[1].startswith('-'):
        sys.exit(uso)
    return Eleccion(sys.argv[1])
