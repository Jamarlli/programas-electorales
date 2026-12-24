# Generales del 10 de noviembre de 2019: cierre de temas y «Dónde chocan»

Hecho el 24-12-2026 sobre `clasificacion.json` y `ejes/marcas-01` a `marcas-33.json`. Los recuentos son los del estado final, sacados de `exportar/`.

## Resumen

- 7.396 extractos de 21 programas, todos clasificados en 19 bloques y 140 subtemas. Ningún subtema está vacío.
- 144 preguntas de contraste, con 1.581 marcas sobre 1.359 extractos distintos. `validar_ejes.py` da OK en los 33 grupos.
- Las 144 preguntas tienen partidos en dos o más posiciones, y ninguna posición se queda sin nadie. Otros 141 asuntos en que solo hay una postura están aparte, en `ejes/sin-contraste.json`.
- Traducción al castellano completa: los 25 lotes, revisados.
- Muestra de 200 clasificaciones leída a ciegas: 191 bien, 1 mal, corregida, y 8 dudosas. De las dudosas se corrigieron cuatro titulares; quedan igual cuatro subtemas que admiten dos lecturas (bng-0277, junts-0387, compromis-0451 y junts-0355).

## Cómo se hizo

Siguió `pipeline/clasificacion/INSTRUCCIONES.md` y `pipeline/ejes/INSTRUCCIONES.md`. Los temas y las preguntas son propios de esta elección. Cada grupo de preguntas lo marcó un agente y lo revisó otro que no había participado, con el texto del extracto delante.

PP-Foro, EH Bildu y PRC se encontraron después que los demás y se añadieron al final: lote 31 y grupo 33. Sus 92 extractos se marcaron dos veces por separado. Coincidieron 27 marcas; las demás se decidieron mirando cómo se había tratado lo mismo en los otros partidos.

## Extractos por bloque y programa

Cuenta el subtema principal de cada extracto.

| Bloque | Extractos | ECP | Més Compromís | En Común-UP | ERC | JxCat-Junts | Más País | Unidas Podemos | BNG | Cs | PNV | PP | PSOE | CCa-PNC-NC | Vox | Vox (economía) | PSC-PSOE | CUP-PR | PRC | PP-Foro | Teruel Existe | EH Bildu |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Presentación del programa | 122 | 9 | 4 | 8 | 2 | 6 | · | 4 | 6 | · | 7 | 3 | 7 | 44 | · | 2 | 4 | 4 | 9 | · | 1 | 2 |
| Cataluña, autonomías y organización territorial | 361 | 54 | 13 | 18 | 70 | 97 | 4 | 5 | 20 | 10 | 8 | 10 | 7 | 14 | 6 | 4 | 1 | 9 | 3 | 2 | · | 6 |
| Instituciones, participación y Administración pública | 487 | 127 | 53 | 70 | 56 | 30 | 30 | 24 | 19 | 26 | 9 | 10 | 8 | 1 | 8 | 5 | 1 | 8 | · | · | 1 | 1 |
| Justicia, libertades y seguridad | 436 | 67 | 62 | 60 | 81 | 52 | 12 | 13 | 8 | 19 | 12 | 20 | 9 | · | 17 | · | 1 | 1 | · | · | 1 | 1 |
| Política exterior, Unión Europea y defensa | 274 | 69 | 21 | 14 | 47 | 26 | 20 | 11 | 10 | 10 | 10 | 8 | 12 | 5 | 10 | · | · | 1 | · | · | · | · |
| Inmigración, asilo y emigración | 201 | 50 | 24 | 24 | 21 | 28 | 7 | 8 | 5 | 5 | 6 | 3 | 6 | 4 | 9 | 1 | · | · | · | · | · | · |
| Economía, empresa y digitalización | 588 | 87 | 82 | 50 | 93 | 88 | 27 | 23 | 14 | 18 | 32 | 23 | 16 | 5 | 3 | 15 | 2 | 4 | 1 | 1 | 3 | 1 |
| Impuestos, cuentas públicas y banca | 347 | 54 | 26 | 61 | 39 | 41 | 16 | 21 | 11 | 14 | 13 | 6 | 9 | · | 6 | 27 | 2 | 1 | · | · | · | · |
| Empleo y relaciones laborales | 497 | 96 | 65 | 95 | 44 | 75 | 15 | 21 | 20 | 13 | 11 | 11 | 10 | 3 | 4 | 8 | 3 | · | · | · | · | 3 |
| Pensiones, dependencia y protección social | 478 | 87 | 45 | 50 | 40 | 74 | 41 | 28 | 23 | 15 | 23 | 17 | 8 | 7 | 2 | 6 | 4 | 1 | 3 | · | · | 4 |
| Igualdad, familias e infancia | 559 | 97 | 102 | 79 | 63 | 46 | 38 | 26 | 23 | 23 | 12 | 12 | 12 | 4 | 10 | 2 | 4 | 4 | · | · | · | 2 |
| Sanidad | 356 | 57 | 72 | 44 | 24 | 31 | 32 | 14 | 15 | 21 | 5 | 11 | 16 | 1 | 7 | · | 3 | 1 | 1 | · | · | 1 |
| Educación, universidad y ciencia | 619 | 154 | 85 | 51 | 73 | 54 | 29 | 27 | 25 | 25 | 24 | 23 | 26 | 7 | 4 | 3 | 6 | · | 3 | · | · | · |
| Cultura, lenguas, medios de comunicación y deporte | 467 | 112 | 62 | 46 | 93 | 46 | 29 | 13 | 24 | 13 | 1 | 14 | 4 | 2 | 4 | 1 | · | · | 2 | · | 1 | · |
| Vivienda y urbanismo | 255 | 69 | 39 | 42 | 22 | 23 | 12 | 11 | 4 | 7 | 6 | 9 | 5 | · | 2 | · | 1 | · | · | · | 1 | 2 |
| Transporte e infraestructuras | 331 | 46 | 41 | 40 | 28 | 56 | 2 | 22 | 18 | 8 | 14 | 8 | 4 | 7 | · | · | 2 | · | 11 | 16 | 8 | · |
| Cambio climático y energía | 333 | 88 | 60 | 24 | 22 | 42 | 11 | 15 | 10 | 4 | 25 | 3 | 8 | 5 | 2 | · | 2 | 3 | · | 6 | 1 | 2 |
| Medio ambiente, agua y animales | 456 | 96 | 136 | 64 | 18 | 24 | 35 | 12 | 26 | 11 | 4 | 9 | 7 | 5 | 3 | · | 1 | 1 | · | 1 | 2 | 1 |
| Medio rural, agricultura y pesca | 229 | 27 | 46 | 44 | 21 | 12 | 10 | 8 | 5 | 8 | 4 | 4 | 15 | 6 | 3 | · | 1 | · | 2 | 5 | 8 | · |
| **Total** | **7396** | **1446** | **1038** | **884** | **857** | **851** | **370** | **306** | **286** | **250** | **226** | **204** | **189** | **120** | **100** | **74** | **38** | **38** | **35** | **31** | **27** | **26** |
