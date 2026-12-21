# programas-electorales

**Lo que propone cada partido en su programa electoral, con el texto literal y su página, junto a las candidaturas oficiales y sus escaños.**

Los datos de cada elección en España en ficheros JSON: las candidaturas proclamadas en el BOE, los resultados del Ministerio del Interior y el programa de cada partido, troceado y clasificado por temas. Sirven igual a una persona, a un script o a un asistente de IA, que los consulta con el [servidor MCP de Reforma Digital](https://reforma-digital.es/developers/mcp/programas). Empieza con las generales del 29 de noviembre de 2026.

[![Código: MIT](https://img.shields.io/badge/c%C3%B3digo-MIT-blue.svg)](LICENSE)
[![Clasificación: CC BY 4.0](https://img.shields.io/badge/clasificaci%C3%B3n-CC%20BY%204.0-lightgrey.svg)](#licencia)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](scripts)

> **No oficial.** Sin relación con ningún partido, la Junta Electoral Central ni el Ministerio del Interior.

## Qué hay

- **Todas las candidaturas del BOE, ni una más.** 83 candidaturas y sus 895 listas (534 al Congreso y 361 al Senado), con el nombre y las siglas tal como los escribe el BOE.
- **Los resultados de Interior, lista a lista.** Votos y diputados por provincia, senadores por circunscripción: 350 diputados y 209 senadores, que `comprobar.py` cuadra con los totales de Interior.
- **Cada programa, entero.** 28 programas con texto, en 10.264 extractos con su página del PDF, en el idioma en que se publicaron (castellano, catalán, valenciano y gallego) y con su traducción al castellano.
- **Por temas y por choques.** Cada extracto lleva su tema y subtema, y cada programa su postura en las preguntas en que los partidos chocan, como «¿Qué hacer con el IRPF?», con la cita que la justifica.
- **Un programa, varias candidaturas.** El del PSOE lo llevan también el PSC, el PSdeG, el PSE-EE, el PSN y el PSIB; el Frente Amplio y Comuns se presentan con programas distintos y van por separado.
- **Lo que no se sabe, se dice.** Una coalición sin programa publicado no hereda el de un socio: lleva el estado del suyo (anunciado, en papel, sin copia oficial…) y una nota con su fuente.

## Usarlo desde un asistente

El servidor MCP de Reforma Digital sirve estos datos a cualquier cliente MCP. Es remoto, de solo lectura y sin clave:

| Cliente | Cómo se añade |
| --- | --- |
| Claude Code | `claude mcp add --transport http programas https://reforma-digital.es/mcp/programas` |
| Codex | `codex mcp add programas --url https://reforma-digital.es/mcp/programas` |
| Cursor | en `mcpServers` de `~/.cursor/mcp.json`: `"programas": { "url": "https://reforma-digital.es/mcp/programas" }` |
| VS Code | en `servers` de `.vscode/mcp.json`: `"programas": { "type": "http", "url": "https://reforma-digital.es/mcp/programas" }` |
| Claude.ai y ChatGPT | como conector personalizado, sin autenticación, con la URL `https://reforma-digital.es/mcp/programas` |

Los demás clientes, y los parámetros de cada herramienta, en [la ficha del servidor](https://reforma-digital.es/developers/mcp/programas).

Después basta con preguntar: *«¿Qué proponen el PP y el PSOE sobre el alquiler?»*, *«¿Quién quiere subir el IRPF a las rentas altas y quién bajarlo?»*. Las siete herramientas:

| Herramienta         | Qué hace                                                                              |
| ------------------- | ------------------------------------------------------------------------------------- |
| `indice_elecciones` | Las elecciones con datos, los partidos por escaños, los temas y las preguntas         |
| `ver_partidos`      | Las candidaturas de cada partido, dónde se presentan, sus escaños y su programa        |
| `que_dice`          | Lo que dice cada partido de un subtema, con el mismo cupo para todos                   |
| `buscar_programas`  | Los extractos con todas las palabras buscadas, también en la traducción               |
| `ver_choque`        | La postura de cada partido en una pregunta y la cita que la justifica                  |
| `ver_extracto`      | Un extracto entero, con su sección y su página                                         |
| `leer_programa`     | Un programa tal cual, de principio a fin, por tramos                                   |

Cada cita llega con el enlace a su página del PDF del partido. El servidor lee una copia de estos ficheros fijada en un commit: un programa no cambia después de las elecciones.

## Usarlo desde un script

Son JSON y JSON Lines, sin nada que instalar. Lo que dicen el PP y el PSOE del alquiler, con su página:

```python
import json

for linea in open('generales-2026-11/extractos.jsonl', encoding='utf-8'):
    e = json.loads(linea)
    if e['partido'] in ('pp', 'psoe') and 'vivienda-alquiler' in [e['subtema'], *e['otros_subtemas']]:
        print(e['id'], f"p. {e['pagina']}", e['titular'])
```

```
psoe-0097 p. 30 Alquilar a los veinte y comprar a los treinta: estabilidad para inquilinos
psoe-0098 p. 30 Ampliar la duración de los contratos de arrendamiento
psoe-0099 p. 30 Congelar temporalmente las rentas que superen los índices de referencia
…
pp-0164 p. 42 Derogar la Ley de Vivienda y eliminar zonas tensionadas e índice de precios
pp-0175 p. 43 Deducciones en el IRPF para inquilinos y propietarios que renueven tres años
```

Cada extracto trae además su texto literal (`texto`), su traducción si el programa no está en castellano (`texto_es`) y la sección del programa en que aparece (`ruta`). Los subtemas están en `temas.json`.

## Los ficheros

```
scripts/
  descargar.py      vuelve a bajar las fuentes de una elección
  construir.py      genera los ficheros de la elección
  comprobar.py      falla si algo no cuadra y dice qué
generales-2026-11/
  fuentes/          copia tal cual de lo descargado, y fuentes.json con la URL y la fecha de cada cosa
  manual.json       todo lo decidido a mano, cada cosa con su motivo y su fuente
  eleccion.json     la elección: fecha, cámaras, fuentes y fecha de los datos
  candidaturas.json una ficha por candidatura proclamada en el BOE
  programas.json    los documentos, sin depender de ninguna candidatura
  temas.json        temas y subtemas con los que se clasifican los extractos
  extractos.jsonl   el texto de cada programa, troceado y clasificado
  choques.jsonl     las posturas de cada programa en las preguntas en que chocan
```

Así es una candidatura, la del PSdeG, con dos de sus cuatro listas (datos del 17 de diciembre de 2026):

```json
{
  "id": "psdeg",
  "nombre": "Partido dos Socialistas de Galicia-PSOE",
  "siglas": "PSdeG-PSOE",
  "agrupacion_interior": { "congreso": "1", "senado": null },
  "socios_boe": ["PSOE"],
  "programas": [
    { "programa": "psoe", "papel": "base", "relacion": "declarado", "fuente": "Programas 29N, candidaturas/programas-29N.md: «PSOE, PSC, PSdeG, PSE-EE, PSIB y PSN: el programa estatal del PSOE (114 p., el que ya usa la web)»" }
  ],
  "sin_programa": null,
  "resultados": { "diputados": 7, "votos_congreso": 515028, "senadores": null },
  "listas": [
    { "camara": "congreso", "circunscripcion": "A Coruña", "literal_boe": "Partido dos Socialistas de Galicia-PSOE (PSdeG-PSOE)", "codigo_interior": "54", "votos": 201429, "escanos": 2 },
    { "camara": "congreso", "circunscripcion": "Lugo", "literal_boe": "PARTIDO DOS SOCIALISTAS DE GALICIA-PSOE (PSdeG-PSOE)", "codigo_interior": "54", "votos": 61268, "escanos": 1 }
  ]
}
```

`senadores` es `null` porque el PSdeG no presenta listas al Senado: en Galicia, el PSOE va al Senado dentro del Senado de Progreso (PSOE-MS). `null` en los resultados quiere decir siempre eso, que no se presenta a esa cámara, no que falte el dato.

## De dónde sale cada dato

| Dato                                   | Fuente                                                                                                 |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| Candidaturas y listas                  | BOE-A-2026-23103, con sus dos correcciones (BOE-A-2026-23383 y BOE-A-2026-24503)                       |
| Votos y escaños                        | Ministerio del Interior                                                                                |
| Programas                              | La web de cada partido; si no estaba allí, la copia que se indica (`origen` y avisos de cada programa) |
| Extractos, temas, traducción y choques | [Programas 29N](https://github.com/Jamarlli/programas29N), que trocea y clasifica los programas        |

Algunos detalles:

- Dos listas son la misma candidatura si tienen las mismas siglas. Cuando el BOE escribe mal unas siglas, `manual.json` dice cómo leerlas (`lectura_siglas`), y eso decide también con qué listas se juntan; las demás excepciones van en `misma_candidatura`.
- Programas 29N contaba 84 candidaturas. Aquí se juntan dos listas del Senado de Progreso que allí iban aparte (La Rioja y Pontevedra) y se separa la de Ceuta, que el BOE da sin siglas ni partidos: 84 − 2 + 1 = 83.
- En el Senado, Interior da las tres primeras listas de cada circunscripción y no da votos por candidatura. Para las demás listas el código se busca en su catálogo; 35 (Falange, FIA y Por un Mundo Más Justo) se quedan con `codigo_interior` a `null` porque el catálogo tiene varios códigos con las mismas siglas y el mismo nombre. Ninguna saca senador.
- Lo que se dice de cada programa (si está publicado, sus avisos, el estado de los que no tienen texto) es de cuando Programas 29N los buscó, no del día en que se bajaron los datos oficiales. Por eso `eleccion.json` lleva dos fechas: `fecha_datos` (BOE e Interior) y `fecha_programas`.

## La regla de los programas

No se atribuye a una candidatura un programa que nadie ha declarado. Un vínculo es `propio` si el documento es suyo, o `declarado` si hay una fuente que dice que lo usa, y esa fuente está escrita en `manual.json`.

Las coaliciones sin programa común publicado (el Senado de Progreso, EH Bildu-ERC, ERC-EH Bildu y otras) no llevan programa, aunque en algunas lo probable sea que usen el de un socio. UPN-PP tampoco: su pacto anuncia un programa conjunto que no se ha publicado. Los socios de cada coalición van aparte, y solo los que salen del nombre o las siglas del BOE.

En `programas.json`, `publicacion` es `publicado` solo si la copia viene de la web oficial del partido. Si viene de otro sitio, como las del PSOE y Podemos, que son de democrata.es, es `sin-copia-oficial`.

## Lo que no hace

- **No valora ni ordena por méritos.** Las cifras son las de Interior y los programas, los de cada partido. Titulares, temas y posturas los pone Programas 29N con IA: orientan y pueden fallar. Antes de citar, el texto literal.
- **No rellena huecos.** Un dato que no existe va como `null` o con su estado, nunca como un cero o un programa prestado.
- **Todavía no tiene elecciones anteriores.** Cada elección irá en su propia carpeta, con su `manual.json`.

## Regenerarlo

Con Python 3.11 y nada más:

```sh
python scripts/descargar.py                                    # opcional: vuelve a bajar las fuentes
python scripts/construir.py <programas29N>/exportar/generales-2026-11
python scripts/comprobar.py --exportacion <programas29N>/exportar/generales-2026-11
```

`construir.py` da siempre los mismos bytes con las mismas entradas. `comprobar.py` revisa, entre otras cosas, que estén todas las listas proclamadas en el BOE y cada una en su candidatura, que los votos y escaños de cada lista sean los de Interior y los de cada candidatura la suma de sus listas, y que vínculos, socios y estados sean los de `manual.json`. Las cifras de cada elección salen de sus fuentes y de su `manual.json`, no del código.

Si ves un dato mal, abre una issue con la fuente que lo dice.

## Licencia

- El código de `scripts/`, [MIT](LICENSE).
- Titulares, clasificación y posturas son de Programas 29N, hechos con IA, bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es).
- Las candidaturas son del Boletín Oficial del Estado y los resultados, del Ministerio del Interior: si los reutilizas, cita la fuente.
- **Los programas son de sus partidos** y no están bajo ninguna licencia de este repositorio. Su texto se copia sin cambios, salvo la traducción automática al castellano de los que están en otra lengua, para que cada cita se pueda comprobar con su original. El PP ([CC BY-NC 3.0 ES](https://creativecommons.org/licenses/by-nc/3.0/es/)) y el Frente Amplio ([CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.es)) publican su web con licencia no comercial; este proyecto no tiene fines comerciales.

Si un partido no quiere que su programa esté aquí, que abra una issue: en una semana se quitan su texto y sus extractos. El partido se queda, con sus candidaturas y sus resultados, que son datos oficiales.
