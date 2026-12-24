"""Piezas comunes a los scripts del método de temas (pipeline/temas/METODO.md).

Los ficheros de diseño de una elección van en <eleccion>/proceso/diseno/:

    clave.json               correspondencia pNN → partido y reparto de la lectura (no la ven lectores ni diseñadores)
    semilla.txt              la semilla del reparto
    lectura/lectura-NN.json  lo que lee cada lector (repartir_lectura.py)
    propuestas/propuesta-NN.json   asuntos y posturas de cada lector (validar_lectura.py)
    anonimo/                 asuntos.json, posturas.json, programas.json (anonimizar.py)
    clave-anonimo.json       ids opacos → ids reales y asuntos → extractos (anonimizar.py; no la ven los diseñadores)
    taxonomia-A.json, taxonomia-B.json, diff-AB.md (compara_taxonomias.py)
    piloto/                  lotes/, clasif/ y muestra.json (muestra.py)

Solo biblioteca estándar.
"""
import json, re, sys, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from eleccion import CODIGO, RAIZ  # noqa: E402,F401


def diseno(E):
    return E.proceso / 'diseno'


def leer(ruta):
    ruta = pathlib.Path(ruta)
    if not ruta.is_file():
        sys.exit(f'no existe {ruta}')
    try:
        return json.loads(ruta.read_text(encoding='utf-8'))
    except json.JSONDecodeError as e:
        sys.exit(f'{ruta}: JSON inválido: {e}')


def escribir(ruta, datos, indent=1):
    ruta = pathlib.Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=indent) + '\n', encoding='utf-8')


def extractos(E):
    """Los extractos de la elección, en el orden de extractos.json."""
    xs = leer(E.proceso / 'extractos.json')
    if isinstance(xs, dict):
        xs = xs.get('extractos', [])
    return xs


def por_partido(xs):
    """{partido: [extractos]} conservando el orden de aparición de partidos y extractos."""
    d = {}
    for x in xs:
        d.setdefault(x['partido'], []).append(x)
    return d


def idioma(p):
    return CODIGO.get((p.get('idioma') or 'castellano').strip().lower(), 'es')


def capitulo(x):
    r = x.get('ruta') or []
    return r[0] if r else ''


def plano(s):
    """El texto sin formato Markdown (**, _) y con comillas y espacios normalizados, para comparar citas."""
    s = re.sub(r'[*_]', '', s or '')
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('«', '"').replace('»', '"')
    s = s.replace('\u00ad', '')
    return re.sub(r'\s+', ' ', s).strip()


def sufijo(eid):
    """«erc-0123» → «0123»"""
    return eid.rsplit('-', 1)[1]


def nombres_partido(E):
    """[(texto, regex)] de siglas y nombres de los partidos de la elección, para avisar si un texto los nombra.
    Distingue mayúsculas: «Junts» o «Sumar» como nombre, no «junts» (catalán) ni «sumar» (verbo)."""
    out, vistos = [], set()
    for p in E.partidos():
        for k in ('corto', 'clave', 'partido'):
            v = p.get(k)
            if not isinstance(v, str):
                continue
            v = re.sub(r'\s*\([^)]*\)\s*$', '', v).strip()
            if len(v) < 2 or v in vistos:
                continue
            vistos.add(v)
            out.append((v, re.compile(r'(?<!\w)' + re.escape(v) + r'(?!\w)')))
    return out
