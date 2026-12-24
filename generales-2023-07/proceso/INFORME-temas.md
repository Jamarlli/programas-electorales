# Generales del 23 de julio de 2023: cierre de temas y «Dónde chocan»

Hecho el 23-12-2026 sobre `clasificacion.json` y `ejes/marcas-01` a `marcas-35.json`. Las tablas y los recuentos son los del estado final, sacados de `exportar/`.

## Resumen

- 7.776 extractos de 14 programas, todos clasificados en 18 bloques y 123 subtemas. Ningún subtema está vacío.
- 108 preguntas de contraste, con 1.212 marcas exportadas sobre 1.038 extractos distintos. `validar_ejes.py` da OK en los 35 grupos.
- Las 108 preguntas tienen partidos en dos o más posiciones, y ninguna posición se queda sin nadie. Otras 7 preguntas están aparte, en `ejes/sin-contraste.json`.
- Traducción al castellano completa: 18 de 18 lotes revisados, 3.860 extractos y 681 títulos.
- Muestra de 200 clasificaciones: 1 mal, corregida, y 1 dudosa.
- Exportado en `exportar/`. Para montar la elección con `construir.py` faltan los datos oficiales (véase «Cierre»).

## Extractos por bloque y partido

Cuenta el subtema principal de cada extracto.

| Bloque | Extractos | PP | PSOE | Vox | Sumar | ERC | Junts | EH Bildu | PNV | BNG | CC | UPN | Sumar-ECP | Compromís-Sumar | EiF al Senat |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Presentación de los programas | 70 | 7 | 11 | 0 | 0 | 7 | 10 | 3 | 6 | 12 | 6 | 3 | 0 | 0 | 5 |
| Economía, empresa y sociedad digital | 792 | 52 | 211 | 44 | 85 | 106 | 103 | 4 | 65 | 15 | 4 | 7 | 81 | 6 | 9 |
| Hacienda pública e impuestos | 208 | 8 | 27 | 20 | 28 | 22 | 29 | 6 | 10 | 19 | 0 | 2 | 28 | 8 | 1 |
| Trabajo, empleo y pensiones | 479 | 10 | 60 | 10 | 69 | 65 | 93 | 9 | 23 | 19 | 3 | 3 | 106 | 5 | 4 |
| Protección social, familias y cuidados | 643 | 47 | 185 | 35 | 66 | 46 | 73 | 4 | 13 | 20 | 5 | 4 | 127 | 11 | 7 |
| Sanidad | 389 | 28 | 114 | 39 | 44 | 31 | 15 | 5 | 6 | 18 | 1 | 3 | 73 | 11 | 1 |
| Educación, universidad y ciencia | 640 | 22 | 156 | 21 | 75 | 60 | 51 | 0 | 26 | 29 | 7 | 9 | 168 | 11 | 5 |
| Cultura, lenguas, medios de comunicación y deporte | 565 | 24 | 82 | 13 | 48 | 123 | 55 | 5 | 8 | 23 | 2 | 5 | 146 | 18 | 13 |
| Energía, clima, agua y medio ambiente | 797 | 29 | 90 | 48 | 140 | 98 | 89 | 9 | 36 | 34 | 3 | 3 | 197 | 11 | 10 |
| Agricultura, pesca y medio rural | 257 | 24 | 65 | 19 | 35 | 20 | 20 | 1 | 25 | 16 | 2 | 4 | 21 | 2 | 3 |
| Transporte e infraestructuras | 348 | 6 | 90 | 6 | 17 | 57 | 59 | 3 | 20 | 26 | 3 | 11 | 40 | 8 | 2 |
| Vivienda y urbanismo | 330 | 13 | 62 | 22 | 54 | 29 | 29 | 3 | 2 | 12 | 0 | 2 | 84 | 7 | 11 |
| Migraciones y extranjería | 248 | 9 | 34 | 24 | 29 | 66 | 11 | 4 | 10 | 7 | 2 | 0 | 45 | 6 | 1 |
| Justicia, seguridad y emergencias | 303 | 30 | 65 | 29 | 36 | 40 | 47 | 1 | 3 | 3 | 1 | 3 | 36 | 6 | 3 |
| Igualdad, derechos y libertades | 596 | 20 | 169 | 24 | 61 | 117 | 19 | 10 | 28 | 31 | 3 | 1 | 92 | 15 | 6 |
| Modelo territorial y autogobierno | 289 | 13 | 25 | 21 | 11 | 49 | 79 | 9 | 7 | 11 | 14 | 4 | 29 | 5 | 12 |
| Instituciones y Administración pública | 416 | 63 | 79 | 17 | 33 | 54 | 13 | 1 | 10 | 12 | 0 | 1 | 118 | 7 | 8 |
| Política exterior, Unión Europea y defensa | 406 | 36 | 101 | 38 | 76 | 60 | 30 | 0 | 14 | 12 | 2 | 0 | 26 | 7 | 4 |
| **Total** | **7776** | **441** | **1626** | **430** | **907** | **1050** | **825** | **77** | **312** | **319** | **58** | **65** | **1417** | **144** | **105** |

## Extractos por subtema y partido

«Principal» es el número de extractos que lo tienen como subtema; «Como “otros”», los que lo llevan de secundario. Las columnas de partidos cuentan solo el principal.

| Subtema | Principal | Como «otros» | PP | PSOE | Vox | Sumar | ERC | Junts | EH Bildu | PNV | BNG | CC | UPN | Sumar-ECP | Compromís-Sumar | EiF al Senat |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| **Presentación de los programas** | | | | | | | | | | | | | | | | |
| `pres-diagnostico` Diagnóstico y propósito del programa | 70 | 0 | 7 | 11 | · | · | 7 | 10 | 3 | 6 | 12 | 6 | 3 | · | · | 5 |
| **Economía, empresa y sociedad digital** | | | | | | | | | | | | | | | | |
| `eco-general` Política económica en general | 85 | 4 | 7 | 27 | 1 | 6 | 14 | 8 | · | 9 | · | · | · | 13 | · | · |
| `eco-industria` Política industrial y fondos europeos Next Generation | 118 | 42 | 7 | 24 | 10 | 15 | 8 | 9 | 2 | 17 | 14 | 1 | 1 | 9 | 1 | · |
| `eco-pymes` Pymes, competencia, unidad de mercado y banca | 124 | 37 | 11 | 24 | 9 | 9 | 20 | 32 | · | 6 | · | · | 1 | 11 | 1 | · |
| `eco-economia-social` Economía social y cooperativas | 72 | 14 | 1 | 16 | 1 | 16 | 12 | 3 | 1 | 4 | · | · | · | 17 | 1 | · |
| `eco-comercio` Comercio, consumo y precios | 96 | 35 | 1 | 24 | 1 | 13 | 24 | 10 | 1 | 12 | · | · | · | 9 | 1 | · |
| `eco-turismo` Turismo | 76 | 13 | 7 | 22 | 3 | 4 | 15 | 4 | · | 5 | · | 1 | 4 | 2 | 1 | 8 |
| `eco-comercio-exterior` Comercio exterior, tratados comerciales e inversión extranjera | 54 | 22 | 5 | 10 | 13 | 5 | · | 8 | · | 7 | 1 | 1 | 1 | 2 | 1 | · |
| `dig-telecom` Telecomunicaciones, conectividad y brecha digital | 63 | 19 | 1 | 28 | · | 5 | 11 | 7 | · | 1 | · | 1 | · | 8 | · | 1 |
| `dig-industria` Industria digital, inteligencia artificial, datos y ciberseguridad | 104 | 60 | 12 | 36 | 6 | 12 | 2 | 22 | · | 4 | · | · | · | 10 | · | · |
| **Hacienda pública e impuestos** | | | | | | | | | | | | | | | | |
| `hac-general` Sistema tributario en general | 48 | 11 | 4 | 10 | 10 | 2 | 5 | 7 | · | 1 | 2 | · | 1 | 4 | 2 | · |
| `hac-presupuesto` Presupuestos, déficit, deuda y reglas fiscales | 50 | 21 | 3 | 9 | 3 | 14 | 8 | 2 | 3 | 5 | · | · | · | 1 | 1 | 1 |
| `hac-irpf` IRPF e IVA | 35 | 32 | 1 | 2 | 4 | 1 | 2 | 9 | · | 1 | 8 | · | 1 | 5 | 1 | · |
| `hac-riqueza` Impuestos sobre la riqueza y gravámenes a banca y energéticas | 27 | 10 | · | 2 | 1 | 5 | 4 | 1 | 3 | 1 | 1 | · | · | 6 | 3 | · |
| `hac-sociedades` Impuesto sobre Sociedades, multinacionales y fraude fiscal | 48 | 21 | · | 4 | 2 | 6 | 3 | 10 | · | 2 | 8 | · | · | 12 | 1 | · |
| **Trabajo, empleo y pensiones** | | | | | | | | | | | | | | | | |
| `trab-general` Empleo y mercado de trabajo en general | 30 | 2 | 1 | 1 | 2 | 5 | 3 | 7 | · | 5 | · | 1 | · | 4 | · | 1 |
| `trab-legislacion` Legislación laboral: reforma laboral, despido y salud laboral | 99 | 30 | 1 | 10 | 3 | 21 | 14 | 9 | 2 | 2 | 3 | · | · | 32 | 2 | · |
| `trab-salarios` Salario mínimo, salarios y negociación colectiva | 47 | 22 | 1 | 1 | 2 | 13 | 8 | 4 | 2 | 2 | 4 | · | · | 8 | 1 | 1 |
| `trab-jornada` Jornada laboral, horarios y usos del tiempo | 51 | 13 | 1 | 10 | 1 | 12 | 5 | 1 | · | · | 1 | · | · | 20 | · | · |
| `trab-activas` Políticas activas de empleo y protección por desempleo | 51 | 37 | 2 | 7 | · | 4 | 2 | 16 | 1 | 2 | 1 | 1 | 1 | 12 | 1 | 1 |
| `trab-autonomos` Trabajo autónomo | 62 | 18 | 3 | 1 | 1 | 8 | 12 | 27 | · | 1 | 1 | · | 1 | 7 | · | · |
| `trab-pensiones` Sistema público de pensiones: revalorización y sostenibilidad | 108 | 25 | 1 | 28 | 1 | 6 | 14 | 20 | 3 | 10 | 6 | 1 | 1 | 15 | 1 | 1 |
| `trab-jubilacion` Edad y modalidades de jubilación | 31 | 8 | · | 2 | · | · | 7 | 9 | 1 | 1 | 3 | · | · | 8 | · | · |
| **Protección social, familias y cuidados** | | | | | | | | | | | | | | | | |
| `soc-general` Políticas sociales en general | 41 | 0 | 2 | 5 | 2 | 6 | 8 | 4 | 1 | 4 | 3 | · | · | 5 | · | 1 |
| `soc-pobreza` Pobreza, ingreso mínimo vital y sinhogarismo | 77 | 10 | 1 | 32 | 2 | 7 | 3 | 11 | 3 | · | 2 | 1 | · | 14 | · | 1 |
| `soc-servicios` Servicios sociales, tercer sector y voluntariado | 63 | 19 | · | 16 | · | 4 | 3 | 8 | · | · | · | · | 1 | 31 | · | · |
| `soc-dependencia` Dependencia, residencias y personas mayores | 106 | 26 | 13 | 36 | 5 | 11 | 5 | 8 | · | · | 3 | 1 | 1 | 19 | 2 | 2 |
| `soc-discapacidad` Personas con discapacidad: derechos, accesibilidad y empleo | 90 | 47 | 13 | 19 | 5 | 9 | 2 | 14 | · | 2 | 2 | · | 1 | 21 | · | 2 |
| `soc-familias` Familias, natalidad, permisos y conciliación | 120 | 55 | 7 | 30 | 16 | 15 | 16 | 13 | · | 2 | 3 | 1 | · | 12 | 4 | 1 |
| `soc-infancia` Infancia y adolescencia, también en internet | 75 | 27 | 10 | 31 | 5 | 7 | 3 | 5 | · | 3 | · | 1 | · | 8 | 2 | · |
| `soc-juventud` Juventud: empleo juvenil, prácticas y participación | 71 | 43 | 1 | 16 | · | 7 | 6 | 10 | · | 2 | 7 | 1 | 1 | 17 | 3 | · |
| **Sanidad** | | | | | | | | | | | | | | | | |
| `san-general` Sanidad en general | 31 | 3 | 3 | 15 | 1 | 2 | 5 | · | 1 | · | 2 | · | 1 | 1 | · | · |
| `san-sns` Sistema Nacional de Salud: gestión, financiación y listas de espera | 87 | 31 | 6 | 11 | 8 | 6 | 9 | 7 | 2 | 1 | 4 | 1 | · | 27 | 4 | 1 |
| `san-profesionales` Profesionales sanitarios y formación sanitaria | 46 | 14 | 5 | 14 | 4 | 2 | 3 | 3 | 1 | 1 | 8 | · | · | 4 | 1 | · |
| `san-mental` Salud mental y prevención del suicidio | 27 | 20 | 1 | 10 | 4 | 3 | 2 | 1 | 1 | · | 1 | · | 1 | 2 | 1 | · |
| `san-medicamentos` Medicamentos, cáncer, enfermedades raras y crónicas | 55 | 12 | 8 | 19 | 4 | 2 | 6 | 2 | · | 3 | 2 | · | · | 7 | 2 | · |
| `san-salud-publica` Salud pública, alimentación, adicciones y juego | 92 | 25 | 3 | 33 | 4 | 24 | 4 | 1 | · | 1 | 1 | · | · | 19 | 2 | · |
| `san-ive` Interrupción voluntaria del embarazo (aborto) y salud reproductiva | 43 | 8 | 1 | 12 | 11 | 4 | 2 | 1 | · | · | · | · | · | 11 | 1 | · |
| `san-eutanasia` Eutanasia (ayuda para morir) y cuidados paliativos | 8 | 8 | 1 | · | 3 | 1 | · | · | · | · | · | · | 1 | 2 | · | · |
| **Educación, universidad y ciencia** | | | | | | | | | | | | | | | | |
| `edu-general` Educación en general | 41 | 1 | 2 | 12 | 2 | 8 | 2 | · | · | 2 | 1 | 1 | · | 11 | · | · |
| `edu-sistema` Ley educativa, currículo, competencias y profesorado | 70 | 34 | 4 | 24 | 6 | 5 | 3 | 2 | · | 1 | 8 | · | 1 | 16 | · | · |
| `edu-centros` Red de centros, conciertos, financiación y etapa de 0 a 3 años | 47 | 13 | 3 | 6 | 2 | 6 | 2 | 2 | · | · | 3 | 2 | 2 | 16 | 2 | 1 |
| `edu-becas` Becas, tasas y gratuidad de la enseñanza | 49 | 18 | 1 | 12 | 2 | 6 | 4 | 3 | · | · | 2 | 1 | 1 | 15 | 1 | 1 |
| `edu-convivencia` Inclusión, convivencia, valores y religión en los centros | 90 | 30 | 4 | 32 | 3 | 9 | 5 | · | · | 1 | 4 | · | · | 30 | 2 | · |
| `edu-fp` Formación profesional y formación para el empleo | 85 | 35 | 1 | 30 | 2 | 9 | 4 | 13 | · | 3 | · | 1 | 1 | 17 | 2 | 2 |
| `edu-universidad` Universidad y carrera investigadora | 130 | 31 | 6 | 15 | 3 | 21 | 20 | 7 | · | 7 | 8 | · | · | 39 | 3 | 1 |
| `edu-idi` Investigación, innovación (I+D+i) y ciencia abierta | 128 | 59 | 1 | 25 | 1 | 11 | 20 | 24 | · | 12 | 3 | 2 | 4 | 24 | 1 | · |
| **Cultura, lenguas, medios de comunicación y deporte** | | | | | | | | | | | | | | | | |
| `cul-general` Política cultural en general | 112 | 18 | 7 | 33 | 2 | 15 | 10 | 6 | · | · | 1 | 1 | · | 32 | 2 | 3 |
| `cul-industrias` Artistas, industrias culturales, mecenazgo y patrimonio | 82 | 24 | 4 | 15 | 1 | 11 | 13 | 9 | · | · | 2 | · | 3 | 18 | 4 | 2 |
| `cul-medios` Medios de comunicación, cine y audiovisual | 102 | 40 | 2 | 17 | 4 | 4 | 25 | 4 | · | 1 | 4 | 1 | · | 37 | 2 | 1 |
| `cul-deporte` Deporte | 111 | 11 | 10 | 17 | · | 14 | 17 | 9 | · | · | 3 | · | 1 | 39 | 1 | · |
| `cul-selecciones` Selecciones deportivas autonómicas y federaciones | 18 | 1 | · | · | · | · | 5 | 6 | · | 1 | 4 | · | 1 | 1 | · | · |
| `cul-lenguas-oficiales` Lenguas oficiales: uso institucional, promoción y medios | 120 | 25 | · | · | 3 | 3 | 46 | 18 | 4 | 6 | 7 | · | · | 18 | 8 | 7 |
| `cul-lengua-ensenanza` Lenguas en la enseñanza: lengua vehicular e inmersión lingüística | 20 | 3 | 1 | · | 3 | 1 | 7 | 3 | 1 | · | 2 | · | · | 1 | 1 | · |
| **Energía, clima, agua y medio ambiente** | | | | | | | | | | | | | | | | |
| `amb-general` Política energética y ambiental en general | 72 | 6 | 4 | 8 | 4 | 10 | 9 | 10 | · | 4 | 8 | 1 | · | 12 | · | 2 |
| `ener-renovables` Energías renovables, hidrógeno y autoconsumo | 94 | 46 | 3 | 7 | 5 | 13 | 8 | 17 | 1 | 10 | 6 | 1 | 1 | 21 | 1 | · |
| `ener-mercado` Mercado eléctrico, precios, empresa pública y pobreza energética | 91 | 19 | 4 | 4 | 4 | 16 | 16 | 8 | 5 | 10 | 7 | · | · | 16 | 1 | · |
| `ener-mix` Energía nuclear, combustibles fósiles, minería y transición justa | 45 | 13 | 2 | 6 | 10 | 8 | 2 | · | · | 4 | 5 | · | · | 7 | 1 | · |
| `amb-clima` Cambio climático, emisiones y fiscalidad ambiental | 99 | 29 | · | 11 | 6 | 17 | 10 | 9 | 1 | 4 | 1 | · | · | 37 | 1 | 2 |
| `amb-costas` Costas, inundaciones y adaptación al cambio climático | 37 | 21 | 2 | 7 | 1 | 9 | 3 | 3 | · | · | 2 | · | · | 8 | 1 | 1 |
| `amb-biodiversidad` Biodiversidad, espacios naturales, montes e incendios | 68 | 19 | 3 | 14 | 4 | 18 | 6 | 4 | · | · | 3 | · | 1 | 12 | · | 3 |
| `amb-residuos` Residuos, economía circular, calidad del aire y ruido | 106 | 22 | 1 | 14 | · | 19 | 11 | 9 | · | 3 | 2 | · | · | 43 | 3 | 1 |
| `amb-animales` Protección y bienestar de los animales | 75 | 7 | · | · | 3 | 11 | 27 | 19 | · | · | · | · | · | 14 | 1 | · |
| `amb-agua-planificacion` Planificación hidrológica, cuencas, trasvases, regadío y sequía | 72 | 15 | 5 | 11 | 11 | 10 | 4 | 10 | 2 | · | · | · | 1 | 16 | 1 | 1 |
| `amb-agua-abastecimiento` Abastecimiento, gestión pública y derecho al agua | 38 | 21 | 5 | 8 | · | 9 | 2 | · | · | 1 | · | 1 | · | 11 | 1 | · |
| **Agricultura, pesca y medio rural** | | | | | | | | | | | | | | | | |
| `agri-general` Sector primario en general | 17 | 1 | 1 | 5 | 2 | 1 | 2 | 1 | · | 1 | · | · | · | 4 | · | · |
| `agri-pac` Agricultura, ganadería, PAC y cadena alimentaria | 124 | 32 | 12 | 26 | 12 | 13 | 15 | 16 | 1 | 8 | 6 | 1 | 1 | 10 | 1 | 2 |
| `agri-pesca` Pesca y acuicultura | 65 | 5 | 2 | 15 | · | 13 | 2 | 3 | · | 16 | 10 | 1 | · | 3 | · | · |
| `agri-rural` Despoblación, medio rural, caza y lobo | 51 | 56 | 9 | 19 | 5 | 8 | 1 | · | · | · | · | · | 3 | 4 | 1 | 1 |
| **Transporte e infraestructuras** | | | | | | | | | | | | | | | | |
| `trans-general` Infraestructuras y transporte en general | 36 | 0 | 1 | 8 | 2 | 1 | 4 | 9 | · | 4 | 2 | · | 3 | 2 | · | · |
| `trans-ferrocarril` Ferrocarril: Cercanías y Rodalies, alta velocidad y corredores | 103 | 15 | 2 | 21 | 2 | 2 | 24 | 18 | 2 | 7 | 9 | · | 3 | 10 | 3 | · |
| `trans-carreteras` Carreteras, peajes y seguridad vial | 50 | 12 | 2 | 17 | · | · | 6 | 8 | · | · | 9 | 1 | 3 | 3 | 1 | · |
| `trans-aeropuertos` Aeropuertos y puertos | 68 | 23 | 1 | 11 | · | 2 | 15 | 18 | · | 2 | 5 | 1 | · | 8 | 3 | 2 |
| `trans-publico` Transporte público, movilidad sostenible y vehículo eléctrico | 91 | 25 | · | 33 | 2 | 12 | 8 | 6 | 1 | 7 | 1 | 1 | 2 | 17 | 1 | · |
| **Vivienda y urbanismo** | | | | | | | | | | | | | | | | |
| `viv-general` Política de vivienda en general | 46 | 8 | 1 | 6 | 3 | 10 | 9 | 5 | · | 1 | · | · | · | 8 | 1 | 2 |
| `viv-alquiler` Ley de vivienda y regulación del alquiler | 49 | 13 | · | 5 | 5 | 9 | 5 | 4 | 1 | · | 1 | · | 1 | 14 | · | 4 |
| `viv-publica` Vivienda pública, protegida y social | 79 | 20 | 2 | 20 | 2 | 9 | 3 | 6 | · | · | 7 | · | · | 25 | 3 | 2 |
| `viv-compra` Compra, hipotecas, desahucios, fiscalidad y jóvenes | 66 | 29 | 1 | 12 | 4 | 7 | 8 | 8 | 2 | · | 3 | · | · | 18 | 1 | 2 |
| `viv-okupacion` Ocupación ilegal de viviendas (okupación, usurpación) y desalojos | 22 | 1 | 8 | 6 | 4 | · | 1 | 2 | · | · | · | · | 1 | · | · | · |
| `viv-suelo` Suelo, urbanismo, barrios y rehabilitación de edificios | 68 | 35 | 1 | 13 | 4 | 19 | 3 | 4 | · | 1 | 1 | · | · | 19 | 2 | 1 |
| **Migraciones y extranjería** | | | | | | | | | | | | | | | | |
| `mig-general` Política migratoria en general | 31 | 3 | · | 2 | 3 | 6 | 8 | 1 | 1 | 4 | 3 | · | · | 2 | 1 | · |
| `mig-extranjeria` Ley de extranjería, regularización, integración y nacionalidad | 63 | 18 | · | 10 | 7 | 5 | 20 | 2 | 1 | 3 | 2 | · | · | 11 | 1 | 1 |
| `mig-fronteras` Control de fronteras e inmigración irregular | 42 | 16 | 4 | 3 | 8 | 4 | 8 | 2 | 1 | 2 | 1 | 1 | · | 7 | 1 | · |
| `mig-asilo` Asilo, refugio y protección internacional | 59 | 19 | · | 7 | 1 | 9 | 18 | 5 | 1 | · | 1 | · | · | 15 | 2 | · |
| `mig-menores` Menores extranjeros no acompañados | 17 | 5 | 1 | · | 1 | 2 | 8 | 1 | · | 1 | · | 1 | · | 1 | 1 | · |
| `mig-prestaciones` Acceso de extranjeros a prestaciones y servicios | 9 | 8 | · | · | 4 | 1 | 2 | · | · | · | · | · | · | 2 | · | · |
| `mig-emigracion` Españoles en el exterior, emigración y retorno | 27 | 15 | 4 | 12 | · | 2 | 2 | · | · | · | · | · | · | 7 | · | · |
| **Justicia, seguridad y emergencias** | | | | | | | | | | | | | | | | |
| `jus-general` Justicia en general | 14 | 0 | 2 | 3 | 1 | 3 | 2 | 2 | · | · | · | · | · | 1 | · | · |
| `jus-cgpj` Gobierno del Poder Judicial, Tribunal Constitucional y Fiscalía | 38 | 7 | 5 | 4 | 7 | 4 | 9 | 2 | · | · | · | · | · | 4 | 3 | · |
| `jus-administracion` Administración de Justicia: medios, justicia gratuita y competencias | 91 | 33 | 5 | 31 | 3 | 13 | 11 | 16 | · | 1 | · | · | · | 9 | 1 | 1 |
| `jus-penal` Código Penal, proceso penal y sistema penitenciario | 36 | 35 | 6 | 3 | 6 | 4 | 6 | 5 | · | 1 | 2 | · | · | 3 | · | · |
| `jus-policia` Policía, seguridad ciudadana y emergencias | 108 | 30 | 7 | 24 | 6 | 12 | 12 | 21 | 1 | · | 1 | 1 | 1 | 19 | 1 | 2 |
| `jus-terrorismo` Terrorismo y víctimas del terrorismo | 16 | 8 | 5 | · | 6 | · | · | 1 | · | 1 | · | · | 2 | · | 1 | · |
| **Igualdad, derechos y libertades** | | | | | | | | | | | | | | | | |
| `der-general` Derechos fundamentales en general | 16 | 2 | · | 6 | · | · | 4 | · | 1 | 3 | 1 | · | · | · | · | 1 |
| `der-igualdad-genero` Políticas de igualdad entre mujeres y hombres | 69 | 18 | 1 | 15 | 3 | 13 | 12 | 3 | 1 | 3 | 3 | · | · | 11 | 3 | 1 |
| `der-igualdad-laboral` Igualdad de género en el empleo, la ciencia, la cultura y lo rural | 113 | 50 | 3 | 57 | 1 | 10 | 12 | 3 | · | 2 | 1 | 1 | · | 20 | 1 | 2 |
| `der-violencia-genero` Violencia de género (violencia machista) y violencia sexual | 116 | 22 | 9 | 40 | 7 | 9 | 15 | 3 | · | 7 | 8 | 1 | · | 13 | 2 | 2 |
| `der-trata` Trata de seres humanos y prostitución | 35 | 9 | 1 | 9 | · | · | 6 | · | · | 2 | 2 | · | · | 14 | 1 | · |
| `der-lgtbi` Derechos de las personas LGTBI | 79 | 28 | 2 | 13 | 3 | 13 | 12 | 4 | 1 | 2 | 8 | 1 | · | 15 | 5 | · |
| `der-racismo` Igualdad de trato, racismo y delitos de odio | 61 | 26 | 2 | 20 | 1 | 4 | 18 | · | 1 | · | 1 | · | · | 14 | · | · |
| `der-libertades` Libertades públicas, ley de seguridad ciudadana y secretos oficiales | 46 | 9 | 1 | · | 5 | 3 | 14 | 4 | 4 | 6 | 5 | · | · | 3 | 1 | · |
| `der-memoria` Memoria democrática (memoria histórica) | 61 | 6 | 1 | 9 | 4 | 9 | 24 | 2 | 2 | 3 | 2 | · | 1 | 2 | 2 | · |
| **Modelo territorial y autogobierno** | | | | | | | | | | | | | | | | |
| `terr-general` Modelo territorial en general | 7 | 1 | · | 2 | 3 | 1 | · | · | · | · | · | 1 | · | · | · | · |
| `terr-autodeterminacion` Autodeterminación, derecho a decidir y relación con el Estado | 46 | 12 | · | 1 | 1 | 2 | 9 | 13 | 6 | 2 | 4 | · | · | 7 | · | 1 |
| `terr-proces-penal` Proceso independentista: amnistía, sedición y causas judiciales | 31 | 2 | 2 | · | 6 | · | 7 | 15 | · | · | · | · | · | 1 | · | · |
| `terr-competencias` Competencias autonómicas, cooperación y acción exterior propia | 57 | 36 | 7 | 8 | 6 | 2 | 7 | 13 | 2 | 3 | 2 | 2 | 1 | 1 | 2 | 1 |
| `terr-financiacion` Financiación autonómica e inversión del Estado en las comunidades | 66 | 23 | 2 | 7 | 2 | 2 | 19 | 26 | · | · | 2 | 1 | · | 1 | 2 | 2 |
| `terr-foral` Regímenes forales: Concierto, Convenio y derechos históricos | 7 | 8 | · | · | 1 | · | · | · | 1 | 2 | · | · | 3 | · | · | · |
| `terr-insular` Insularidad y regímenes de Canarias y Baleares | 18 | 12 | · | · | · | · | 1 | · | · | · | · | 10 | · | · | · | 7 |
| `terr-local` Ayuntamientos, diputaciones y organización territorial | 57 | 34 | 2 | 7 | 2 | 4 | 6 | 12 | · | · | 3 | · | · | 19 | 1 | 1 |
| **Instituciones y Administración pública** | | | | | | | | | | | | | | | | |
| `inst-general` Instituciones en general | 12 | 2 | 4 | · | 1 | 1 | 3 | · | · | 1 | · | · | · | 2 | · | · |
| `inst-organos` Jefatura del Estado, Cortes Generales, Gobierno y otros órganos | 59 | 34 | 21 | 2 | 7 | · | 15 | 3 | · | 1 | · | · | · | 7 | 2 | 1 |
| `inst-corrupcion` Transparencia, corrupción e integridad pública | 69 | 25 | 4 | 18 | 6 | 3 | 4 | · | · | 6 | 3 | · | 1 | 21 | 1 | 2 |
| `inst-electoral` Sistema electoral, derecho de voto y participación ciudadana | 107 | 26 | 2 | 6 | · | 7 | 12 | 3 | · | 1 | 3 | · | · | 67 | 2 | 4 |
| `inst-administracion` Administración, función pública y contratación pública | 136 | 63 | 31 | 46 | 3 | 22 | 9 | 6 | 1 | 1 | 5 | · | · | 10 | 1 | 1 |
| `inst-laicidad` Laicidad, libertad religiosa y relaciones con las confesiones | 33 | 4 | 1 | 7 | · | · | 11 | 1 | · | · | 1 | · | · | 11 | 1 | · |
| **Política exterior, Unión Europea y defensa** | | | | | | | | | | | | | | | | |
| `ext-general` Política exterior en general | 47 | 5 | 6 | 11 | 6 | 10 | 2 | 8 | · | · | 1 | · | · | 3 | · | · |
| `ext-ue` Unión Europea: modelo, reforma e instituciones | 64 | 25 | 3 | 14 | 9 | 13 | 2 | 7 | · | 5 | 1 | · | · | 9 | · | 1 |
| `ext-latam` América Latina (Iberoamérica) y promoción exterior del español | 41 | 11 | 7 | 16 | 11 | 4 | · | · | · | · | 1 | · | · | 2 | · | · |
| `ext-magreb` Magreb, Sáhara Occidental, Mediterráneo y África | 34 | 2 | 2 | 11 | · | 7 | 5 | 2 | · | 1 | 1 | 2 | · | 2 | 1 | · |
| `ext-ddhh` Conflictos internacionales, derechos humanos y Naciones Unidas | 76 | 26 | 3 | 17 | 1 | 16 | 16 | 4 | · | 6 | 4 | · | · | 7 | 1 | 1 |
| `ext-cooperacion` Cooperación al desarrollo y acción humanitaria | 65 | 11 | 5 | 13 | 4 | 21 | 8 | 4 | · | 2 | · | · | · | 2 | 4 | 2 |
| `ext-defensa` Fuerzas Armadas, gasto en defensa, OTAN y comercio de armas | 79 | 13 | 10 | 19 | 7 | 5 | 27 | 5 | · | · | 4 | · | · | 1 | 1 | · |

## Revisión de las marcas

Es la revisión de los grupos 01 a 28, anterior al arreglo. Las marcas de los grupos 29 a 35 son posteriores y no están en estos recuentos.

He leído las 1.162 citas de los marcadores junto al nombre de su posición. El texto completo del extracto lo he abierto en las dudosas, no en todas.

**Quitadas (11):**

| Pregunta | Extracto | Posición | Motivo |
|---|---|---|---|
| `eje-paridad-2023` | erc-0104 | ampliar | Describe un órgano de gobierno de los jueces nuevo; no pide una ley de paridad. ERC sigue por erc-0349. |
| `eje-modelo-ue` | vox-0320 | estados | Trata de la primacía del Derecho nacional, que ya tiene su pregunta. Vox sigue con tres extractos. |
| `eje-cannabis-2023` | erc-0575 | integral | Se limita al cáñamo industrial y al cannabis no psicoactivo. ERC sale de la pregunta. |
| `eje-fracking` | vox-0291 | permitir | Habla de «recursos naturales y yacimientos minerales», no de gas ni petróleo. Queda vox-0295. |
| `eje-reforma-laboral-2021` | psoe-0007 | mantener | Es balance: cuenta que otros advierten a la derecha. El PSOE sigue por psoe-0042. |
| `eje-aborto-2023` | vox-0406 | derogar | La cita no nombra el aborto. Vox sigue con otros tres. |
| `eje-gestacion-2023` | psoe-0880 | prohibir | Solo pide incluirla en el marco europeo de violencia de género. Ya se había quitado de prostitución por lo mismo. |
| `eje-deficit-deuda` | erc-0167, erc-0188, junts-0734 | cumplir | Exigen al Ministerio de Defensa que cumpla la ley. Bajo «Cumplirlos y reducir el déficit y la deuda» se atribuiría a ERC y Junts lo contrario de lo que piden en general (flexibilizar). |
| `eje-deficit-deuda` | ecp-0048 | cumplir | Habla de reforma fiscal, no de los límites legales. |

**Añadida (1):** bng-0091 en `eje-ley-trans-2023`, `ampliar`. Dice que las personas no binarias, migrantes y menores trans siguen sin reconocimiento «mesmo despois dos avances normativos recentes» y propone «consolidar e ampliar o acadado». No cita la ley por su número.

**Búsqueda de posturas que faltaran.** Para cada pregunta he buscado, con palabras clave en castellano, catalán y gallego, extractos sin marcar de los partidos que no salían, y también de PP, PSOE, Vox y Sumar aunque ya salieran. He mirado los que más coincidencias tenían, no todos. En 46 preguntas he buscado además fuera de los candidatos: no hay ninguna postura clara que se quedara fuera del filtro. El caso más cercano es sumar-0366 (beneficios fiscales a los alimentos saludables), que no habla de IVA.

## Cada pregunta, con los partidos en cada posición

Estado final. Entre paréntesis, el número de extractos. Un partido puede estar en varias posiciones.

**¿Qué hacer con la garantía de la unidad de mercado?** (`eje-unidad-mercado`, grupo 06)

| Posición | Partidos (extractos) |
|---|---|
| Reforzarla | PP (1), Vox (3) |
| Derogar su ley, toda o en parte | ERC (1), Junts (2), Sumar-ECP (1) |

**¿Qué hacer con el acuerdo comercial entre la Unión Europea y Mercosur?** (`eje-mercosur-2023`, grupo 16)

| Posición | Partidos (extractos) |
|---|---|
| Firmarlo y ratificarlo | PP (2), PSOE (2) |
| Renegociarlo | Sumar (1) |

**¿Qué hacer con la tarifa del IRPF?** (`eje-irpf-2023`, grupo 23)

| Posición | Partidos (extractos) |
|---|---|
| Bajar los tipos | Vox (1), BNG (1) |
| Ajustarla a la inflación (deflactarla) | PP (1), Junts (1), BNG (1), UPN (1) |
| Subir los tipos a las rentas más altas | Sumar (1), ERC (1), BNG (2), Sumar-ECP (1) |

**¿Qué hacer con el impuesto temporal a las grandes fortunas?** (`eje-grandes-fortunas`, grupo 29)

| Posición | Partidos (extractos) |
|---|---|
| Eliminarlo | PP (1) |
| Evaluarlo antes de decidir sobre su futuro | PSOE (1) |
| Hacerlo permanente o crear un impuesto a la riqueza | Sumar (5), ERC (2), EH Bildu (1), BNG (1), Sumar-ECP (1), Compromís-Sumar (1) |

**¿Qué hacer con los impuestos de Patrimonio y de Sucesiones y Donaciones?** (`eje-patrimonio-sucesiones`, grupo 19)

| Posición | Partidos (extractos) |
|---|---|
| Suprimirlos en todo el territorio | Vox (2) |
| Fijar un mínimo común que las comunidades no puedan rebajar | Sumar (1), Compromís-Sumar (1) |

**¿Qué hacer con los gravámenes temporales a la banca y a las energéticas?** (`eje-gravamenes-banca-energeticas`, grupo 12)

| Posición | Partidos (extractos) |
|---|---|
| Hacerlos permanentes | ERC (1), EH Bildu (1), BNG (1), Compromís-Sumar (1) |
| Mantenerlos hasta que se reforme el impuesto de sociedades | Sumar (1) |
| Evaluar su prórroga y sus ajustes | PSOE (1) |
| Convertirlos en impuestos concertables con los territorios forales | PNV (1) |

**¿Qué hacer con el Impuesto sobre Sociedades?** (`eje-sociedades-2023`, grupo 18)

| Posición | Partidos (extractos) |
|---|---|
| Bajar el tipo general | Vox (1) |
| Bajar el tipo a las pymes | Junts (1) |
| Asegurar un tipo mínimo efectivo a las grandes empresas | PSOE (1), Sumar (2), ERC (1) |

**¿Qué hacer con la reforma laboral de 2021?** (`eje-reforma-laboral-2021`, grupo 14)

| Posición | Partidos (extractos) |
|---|---|
| Mantenerla y desarrollarla | PSOE (1), Sumar (2), Sumar-ECP (2) |
| Derogarla y hacer otra distinta | Vox (1) |
| Revertir lo que mantiene de las reformas de 2010 y 2012 | ERC (3), EH Bildu (1), BNG (2), Sumar-ECP (3) |

**¿Qué hacer con la indemnización por despido?** (`eje-despido-2023`, grupo 24)

| Posición | Partidos (extractos) |
|---|---|
| Aumentarla | Sumar (1), ERC (1), Junts (1), EH Bildu (1), BNG (1), Sumar-ECP (1), Compromís-Sumar (1) |
| Crear cuentas individuales de cada trabajador con aportación mensual | PP (1), Junts (1) |

**¿Qué hacer con el salario mínimo interprofesional (SMI)?** (`eje-smi-2023`, grupo 32)

| Posición | Partidos (extractos) |
|---|---|
| Actualizarlo en el marco del diálogo social | PP (1) |
| Subirlo | Sumar (2), ERC (1), Junts (1), EH Bildu (1), Sumar-ECP (2), Compromís-Sumar (1), EiF al Senat (1) |
| Ligarlo al 60 % del salario medio | PSOE (1), EH Bildu (1), BNG (1), Compromís-Sumar (1) |
| Permitir que cada comunidad fije el suyo | ERC (1), Junts (2), EH Bildu (2) |

**¿Qué hacer con la jornada laboral máxima?** (`eje-jornada-2023`, grupo 19)

| Posición | Partidos (extractos) |
|---|---|
| Reducirla por ley sin bajar el salario | Sumar (2), EH Bildu (1), BNG (2), Sumar-ECP (2), Compromís-Sumar (1) |
| Incentivar a las empresas que la reduzcan o la concentren | PSOE (4) |

**¿Qué hacer con la edad ordinaria de jubilación?** (`eje-jubilacion-2023`, grupo 10)

| Posición | Partidos (extractos) |
|---|---|
| Rebajarla a los 65 años | ERC (1), BNG (1), Sumar-ECP (1) |
| Mantenerla sin ningún aumento | EH Bildu (1) |
| Vincular sus cambios a la esperanza de vida | Junts (1) |

**¿Qué hacer con el Ingreso Mínimo Vital?** (`eje-ingreso-minimo-2023`, grupo 34)

| Posición | Partidos (extractos) |
|---|---|
| Condicionarlo a itinerarios de inserción laboral | PP (1) |
| Consolidarlo y facilitar el acceso | PP (1), PSOE (3), Sumar (1), Junts (1), EH Bildu (1), Sumar-ECP (2), Compromís-Sumar (1) |
| Ampliar quién puede cobrarlo | Sumar (1), EH Bildu (1), Sumar-ECP (1), Compromís-Sumar (1) |
| Traspasar su gestión a las comunidades | ERC (1), Junts (1), BNG (1), Sumar-ECP (1) |

**¿Qué hacer con la gestación subrogada (gestación por sustitución)?** (`eje-gestacion-2023`, grupo 34)

| Posición | Partidos (extractos) |
|---|---|
| Impedirla | PSOE (5), Vox (1), BNG (1) |
| Abrir el debate sobre su posible regulación | Junts (1) |

**¿Qué hacer con la gestión privada de la sanidad pública?** (`eje-gestion-sanidad`, grupo 21)

| Posición | Partidos (extractos) |
|---|---|
| Revertirla o impedirla por ley | Sumar (1), EH Bildu (1), BNG (1), Sumar-ECP (4), Compromís-Sumar (1) |
| Reforzar los conciertos con la sanidad privada | Vox (1) |

**¿Qué hacer con la regulación de la interrupción voluntaria del embarazo (aborto)?** (`eje-aborto-2023`, grupo 21)

| Posición | Partidos (extractos) |
|---|---|
| Derogar la ley de interrupción voluntaria del embarazo (aborto) | Vox (3) |
| Exigir consentimiento paterno a las menores de edad | PP (1) |
| Garantizarla en la sanidad pública de todo el territorio | PSOE (2), Sumar (2), ERC (2), Sumar-ECP (3), Compromís-Sumar (1) |
| Despenalizarla por completo, sin plazos | Sumar-ECP (1) |

**¿Qué hacer con la ley de eutanasia (ayuda para morir)?** (`eje-eutanasia-2023`, grupo 03)

| Posición | Partidos (extractos) |
|---|---|
| Derogarla | Vox (3) |
| Revisarla con el criterio del Comité de Bioética | PP (1) |
| Mantenerla y garantizar su aplicación | PSOE (1), Sumar (1), Sumar-ECP (1) |

**¿Qué hacer con la ley de educación de 2020 (LOMLOE)?** (`eje-lomloe-2023`, grupo 13)

| Posición | Partidos (extractos) |
|---|---|
| Derogarla | UPN (1) |
| Reformarla con un acuerdo social | PP (1) |
| Mantenerla y aplicarla | PSOE (1) |
| Sustituirla por leyes educativas de cada comunidad | BNG (1) |

**¿Qué hacer con los conciertos educativos (enseñanza concertada)?** (`eje-concertada-2023`, grupo 11)

| Posición | Partidos (extractos) |
|---|---|
| Sustituirlos progresivamente por plazas públicas | BNG (2), Sumar-ECP (1) |
| Limitarlos para que sean subsidiarios de la red pública | Sumar (1), Compromís-Sumar (1) |
| Mantenerlos y actualizar su financiación | PSOE (1), Junts (2) |
| Garantizar la libre elección de centro, también concertado | PP (1), Vox (1), UPN (1) |

**¿Qué hacer con la prueba de acceso a la universidad (EBAU)?** (`eje-ebau-2023`, grupo 05)

| Posición | Partidos (extractos) |
|---|---|
| Implantar una prueba común en toda España | PP (1), Vox (1) |
| Respetar el modelo de cada comunidad | PNV (1) |

**¿Qué hacer con las selecciones deportivas autonómicas?** (`eje-selecciones-2023`, grupo 01)

| Posición | Partidos (extractos) |
|---|---|
| Permitir que compitan oficialmente en el ámbito internacional | ERC (1), Junts (2), PNV (1), BNG (2), Sumar-ECP (1) |
| Suprimir esa posibilidad de la Ley del Deporte | UPN (1) |

**¿Qué hacer con el requisito de la lengua cooficial en el empleo público?** (`eje-requisito-linguistico`, grupo 11)

| Posición | Partidos (extractos) |
|---|---|
| Exigirla al personal del Estado en esos territorios | ERC (4), Junts (3) |
| Impedir que no saberla excluya del acceso a una plaza | Vox (2) |

**¿Qué hacer con la lengua de enseñanza en las comunidades bilingües?** (`eje-lengua-escuela`, grupo 06)

| Posición | Partidos (extractos) |
|---|---|
| Garantizar la enseñanza en español en todo el territorio | Vox (2) |
| Usar las dos lenguas oficiales como vehiculares, con equilibrio | PP (1) |
| Mantener la inmersión lingüística | ERC (3), Junts (3), Sumar-ECP (1), Compromís-Sumar (1) |
| Dejar la elección de lengua a las familias | UPN (1) |

**¿Qué hacer con los parques eólicos marinos?** (`eje-eolica-marina`, grupo 10)

| Posición | Partidos (extractos) |
|---|---|
| Impulsarlos con subastas propias | PNV (1) |
| Declarar el litoral no apto para instalarlos | BNG (2) |

**¿Qué hacer con la fijación de precios en el mercado mayorista eléctrico?** (`eje-mercado-electrico`, grupo 27)

| Posición | Partidos (extractos) |
|---|---|
| Cambiar el sistema marginalista | Vox (1), Sumar (4), ERC (3), Junts (1), EH Bildu (1), BNG (1), Sumar-ECP (1) |
| Eliminar las medidas excepcionales de intervención | PP (1) |

**¿Qué hacer con las centrales nucleares?** (`eje-nuclear-2023`, grupo 19)

| Posición | Partidos (extractos) |
|---|---|
| Alargar su vida útil | PP (1), Vox (2) |
| Cerrarlas según el calendario previsto | Sumar (1), Sumar-ECP (2) |

**¿Qué hacer con los compromisos climáticos de España?** (`eje-clima-2023`, grupo 21)

| Posición | Partidos (extractos) |
|---|---|
| Derogar la ley de cambio climático y salir del Acuerdo de París | Vox (3) |
| Aumentar los objetivos de reducción de emisiones | PSOE (1), Sumar (1), ERC (1), EH Bildu (1), Sumar-ECP (1) |

**¿Qué hacer con la Ley de Costas?** (`eje-costas-2023`, grupo 31)

| Posición | Partidos (extractos) |
|---|---|
| Reformarla para mantener los usos y actividades existentes | PP (1), Vox (1), Junts (1) |
| Ampliar la zona de servidumbre de protección | Sumar (2), Sumar-ECP (2) |
| Mantenerla y completar el deslinde | EiF al Senat (1) |
| Reformarla para dar más competencias a las comunidades | ERC (1), Junts (1), BNG (1) |

**¿Qué hacer con las zonas de bajas emisiones?** (`eje-zonas-bajas-emisiones`, grupo 33)

| Posición | Partidos (extractos) |
|---|---|
| Implantarlas o extenderlas | PSOE (1), Sumar-ECP (2), Compromís-Sumar (1) |
| Reducir el tráfico sin restringir por tipo o antigüedad del vehículo | BNG (1) |

**¿Qué hacer con la tauromaquia?** (`eje-tauromaquia-2023`, grupo 17)

| Posición | Partidos (extractos) |
|---|---|
| Apoyarla y defenderla | Vox (2), UPN (1) |
| Retirarle la protección cultural y la financiación pública | Sumar (1), ERC (2), Junts (1), Sumar-ECP (2), Compromís-Sumar (1) |
| Abolir las corridas de toros | ERC (1) |

**¿Qué hacer con los trasvases de agua entre cuencas?** (`eje-trasvases`, grupo 14)

| Posición | Partidos (extractos) |
|---|---|
| Interconectar todas las cuencas | Vox (3) |
| Garantizar los existentes y buscar alternativas | Compromís-Sumar (1) |
| Eliminarlos | Sumar-ECP (2) |

**¿Qué hacer con la superficie de regadío?** (`eje-regadio-2023`, grupo 08)

| Posición | Partidos (extractos) |
|---|---|
| Ampliarla | Vox (2) |
| Permitir nuevos regadíos si son sostenibles | PP (1) |
| Aplicar una moratoria | Sumar (2), Sumar-ECP (1) |

**¿Qué hacer con la protección legal del lobo?** (`eje-lobo-2023`, grupo 17)

| Posición | Partidos (extractos) |
|---|---|
| Sacarlo de la lista de protección especial en todo el territorio | Vox (1) |
| Sacar de la lista solo a las poblaciones al norte del Duero | PP (1) |
| Incluirlo en el catálogo de especies amenazadas | Sumar (1) |

**¿Qué hacer con los peajes de las autopistas?** (`eje-peajes`, grupo 24)

| Posición | Partidos (extractos) |
|---|---|
| Implantar el pago por uso o una viñeta | ERC (1), Junts (2), Sumar-ECP (2) |
| Mantener o ampliar la gratuidad | Vox (2), BNG (2), UPN (2) |

**¿Qué hacer con los vehículos con motor de combustión?** (`eje-motor-combustion`, grupo 03)

| Posición | Partidos (extractos) |
|---|---|
| Permitir que se fabriquen después de 2035 | Vox (2) |
| Fijar 2040 como fecha para que dejen de circular | Sumar (1) |

**¿Qué hacer con la ley estatal de vivienda de 2023?** (`eje-ley-vivienda-2023`, grupo 28)

| Posición | Partidos (extractos) |
|---|---|
| Derogarla | PP (1), Vox (1), UPN (1) |
| Desarrollarla y aplicarla | PSOE (3), Sumar (2), ERC (1), Sumar-ECP (3), EiF al Senat (1) |
| Ampliarla con más obligaciones y control del alquiler | Sumar (4), Sumar-ECP (1) |
| Dejar la regulación del alquiler a las comunidades | ERC (1), Junts (1) |

**¿Qué hacer con los extranjeros en situación administrativa irregular?** (`eje-regularizacion-2023`, grupo 23)

| Posición | Partidos (extractos) |
|---|---|
| Expulsarlos y suprimir el arraigo | Vox (4) |
| Dar permiso a quien tenga contrato, sin pasar por el arraigo | PNV (1) |
| Regularizarlos con un proceso extraordinario o permanente | Sumar (1), ERC (2), BNG (1), Sumar-ECP (1) |

**¿Qué hacer con los requisitos para obtener la nacionalidad española?** (`eje-nacionalidad-2023`, grupo 12)

| Posición | Partidos (extractos) |
|---|---|
| Aumentarlos y revisar la nacionalidad por nacimiento | Vox (4) |
| Reducir los plazos y eliminar el examen y las tasas | ERC (1), Sumar-ECP (3) |

**¿Qué hacer con las devoluciones de migrantes en la frontera?** (`eje-devoluciones-frontera`, grupo 25)

| Posición | Partidos (extractos) |
|---|---|
| Ponerles fin | Sumar (1), ERC (2), Junts (3), EH Bildu (2), BNG (1), Sumar-ECP (2), Compromís-Sumar (1) |
| Regularlas para que cumplan los tratados internacionales | PNV (1) |
| Devolver de inmediato a quien llegue de forma irregular | Vox (2) |

**¿Qué hacer con los Centros de Internamiento de Extranjeros (CIE)?** (`eje-cie-2023`, grupo 17)

| Posición | Partidos (extractos) |
|---|---|
| Cerrarlos | Sumar (1), ERC (1), BNG (1), Sumar-ECP (1), Compromís-Sumar (1) |
| Reformar su reglamento y buscar alternativas al internamiento | PNV (1) |

**¿Qué hacer con los menores extranjeros no acompañados?** (`eje-menores-migrantes`, grupo 21)

| Posición | Partidos (extractos) |
|---|---|
| Repatriarlos con sus familias | Vox (3) |
| Repartir su acogida entre todas las comunidades | ERC (1), PNV (1), CC (1) |
| Acogerlos y facilitarles permisos e integración | PP (1), Sumar (1), ERC (3), CC (1), Sumar-ECP (2), Compromís-Sumar (1) |

**¿Qué hacer con el acceso de los extranjeros a las ayudas y a la sanidad?** (`eje-prestaciones-extranjeros`, grupo 14)

| Posición | Partidos (extractos) |
|---|---|
| Dar preferencia a los españoles y exigir residencia legal | Vox (6) |
| Garantizar el acceso sin distinción de origen o situación | PSOE (1), Sumar (3), ERC (3), EH Bildu (1), BNG (1), Sumar-ECP (2) |

**¿Quién debe elegir a los vocales del Consejo General del Poder Judicial?** (`eje-cgpj-2023`, grupo 23)

| Posición | Partidos (extractos) |
|---|---|
| Atribuir a los jueces la elección de todos los vocales | Vox (1) |
| Atribuir a los jueces la elección de los 12 de procedencia judicial | PP (1) |
| Mantener la elección por las Cortes | PSOE (2), Sumar (1) |

**¿Quién debe dirigir la instrucción de los procesos penales?** (`eje-instruccion-penal`, grupo 25)

| Posición | Partidos (extractos) |
|---|---|
| Atribuirla al Ministerio Fiscal, con un juez de garantías | Sumar (1) |
| Rechazar que pase al Ministerio Fiscal | Vox (1) |

**¿Qué hacer con la prisión permanente revisable?** (`eje-prision-permanente`, grupo 16)

| Posición | Partidos (extractos) |
|---|---|
| Mantenerla y ampliarla a más delitos | PP (1), Vox (1) |
| Derogarla | Sumar (1), ERC (1), PNV (1), BNG (1), Sumar-ECP (1) |

**¿Qué hacer con las policías autonómicas?** (`eje-policias-autonomicas`, grupo 28)

| Posición | Partidos (extractos) |
|---|---|
| Suprimirlas e integrar a sus miembros en los cuerpos nacionales | Vox (1) |
| Darles las competencias de los cuerpos estatales en su territorio | ERC (1), Junts (3), PNV (1), BNG (1) |

**¿Qué hacer con las cuotas y la paridad entre mujeres y hombres?** (`eje-paridad-2023`, grupo 31)

| Posición | Partidos (extractos) |
|---|---|
| Eliminar las cuotas | Vox (2) |
| Fomentar la presencia equilibrada con planes y otras medidas | PP (2), PSOE (6), Sumar (6), PNV (5), Sumar-ECP (3) |
| Exigir la paridad en más órganos | PSOE (6), Sumar (3), ERC (2), PNV (1), Sumar-ECP (2), Compromís-Sumar (2) |

**¿Qué hacer con la ley y el Pacto contra la violencia de género (violencia machista)?** (`eje-violencia-genero-2023`, grupo 09)

| Posición | Partidos (extractos) |
|---|---|
| Derogar la ley y proteger a toda víctima de violencia en el hogar | Vox (3) |
| Mantenerlos y seguir desarrollándolos | PP (2), PSOE (5), Sumar (1), ERC (1), PNV (1), BNG (2), CC (1) |
| Ampliar la ley a todas las formas de violencia contra las mujeres | Sumar (1), ERC (1), CC (1), Sumar-ECP (1) |

**¿Qué hacer con la ley de libertad sexual de 2022?** (`eje-libertad-sexual`, grupo 12)

| Posición | Partidos (extractos) |
|---|---|
| Derogarla | Vox (1) |
| Corregirla en una revisión del Código Penal | PP (1) |
| Aplicarla y garantizar sus recursos | PSOE (1), Sumar (1) |

**¿Qué hacer con la prostitución?** (`eje-prostitucion-2023`, grupo 07)

| Posición | Partidos (extractos) |
|---|---|
| Abolirla y perseguir a quien se lucra con ella | PSOE (3), BNG (1) |
| Dejar de penalizar a quien la ejerce y reconocerle derechos | Sumar-ECP (3) |

**¿Qué hacer con la Ley 4/2023, de personas trans y derechos LGTBI?** (`eje-ley-trans-2023`, grupo 22)

| Posición | Partidos (extractos) |
|---|---|
| Derogarla | Vox (3) |
| Aprobar una nueva ley con más diálogo y consenso | PP (1) |
| Desarrollarla y aplicarla | PSOE (2), Sumar (4), ERC (1), Sumar-ECP (1) |
| Ampliarla a menores de 12 años y personas no binarias | ERC (2), BNG (1) |

**¿Qué hacer con la Ley de Protección de la Seguridad Ciudadana de 2015?** (`eje-ley-seguridad-ciudadana`, grupo 18)

| Posición | Partidos (extractos) |
|---|---|
| Derogarla | ERC (3), Junts (1), EH Bildu (1), BNG (1), Sumar-ECP (1), Compromís-Sumar (1) |
| Modificarla o derogarla solo en parte | Sumar (3), PNV (1), Sumar-ECP (1) |

**¿Qué hacer con los delitos de ultraje a los símbolos y de injurias a la Corona?** (`eje-simbolos-corona`, grupo 26)

| Posición | Partidos (extractos) |
|---|---|
| Agravar sus penas | Vox (2) |
| Derogarlos | ERC (2), BNG (1) |
| Reformarlos para proteger la libertad de expresión | PNV (1) |

**¿Qué hacer con la Ley de Memoria Democrática (memoria histórica)?** (`eje-memoria-2023`, grupo 17)

| Posición | Partidos (extractos) |
|---|---|
| Derogarla y, en su caso, aprobar otra norma | PP (1), Vox (2), UPN (1) |
| Desarrollarla y aplicarla | PSOE (3), Sumar (1), ERC (4), PNV (2), Sumar-ECP (1) |
| Ampliarla a más víctimas y periodos | EH Bildu (1) |

**¿Qué hacer con los referendos de autodeterminación (derecho a decidir)?** (`eje-referendo-autodeterminacion`, grupo 10)

| Posición | Partidos (extractos) |
|---|---|
| Reconocer ese derecho y poder ejercerlo en las urnas | ERC (8), Junts (4), EH Bildu (1), PNV (1), BNG (3), Sumar-ECP (1), EiF al Senat (1) |
| Castigar penalmente su convocatoria sin autorización | PP (1), Vox (2) |

**¿Qué hacer con la reforma penal de 2022 sobre sedición y malversación?** (`eje-sedicion-2023`, grupo 11)

| Posición | Partidos (extractos) |
|---|---|
| Revertirla y recuperar el delito de sedición | PP (2), Vox (2) |
| Reformar de nuevo malversación y desórdenes según la norma europea | Junts (1) |

**¿Qué hacer con las condenas y causas penales del proceso independentista?** (`eje-amnistia-proces`, grupo 13)

| Posición | Partidos (extractos) |
|---|---|
| Aprobar una ley de amnistía | ERC (2), Junts (1) |
| Impedir los indultos por delitos contra la integridad territorial | Vox (1) |

**¿Qué hacer con las competencias de las comunidades autónomas?** (`eje-competencias-autonomicas`, grupo 29)

| Posición | Partidos (extractos) |
|---|---|
| Devolver competencias al Estado, como educación, sanidad, seguridad o justicia | Vox (8) |
| Delimitarlas con más precisión | PP (1) |
| Respetar y defender las que ya tienen | Sumar (1), ERC (8), Junts (8), EH Bildu (1), PNV (4), BNG (2), UPN (2), Sumar-ECP (1), EiF al Senat (2) |
| Traspasarles más y ampliar el autogobierno | Sumar (3), ERC (29), Junts (40), EH Bildu (4), PNV (9), BNG (35), CC (2), Sumar-ECP (8), Compromís-Sumar (5), EiF al Senat (2) |

**¿Qué hacer con la financiación de las comunidades de régimen común?** (`eje-financiacion-2023`, grupo 13)

| Posición | Partidos (extractos) |
|---|---|
| Reformar el modelo común para repartir los recursos | PP (1), PSOE (5), Sumar (2), ERC (3), Junts (1), CC (1), Sumar-ECP (1), Compromís-Sumar (1), EiF al Senat (1) |
| Pasar a que la comunidad recaude todos sus impuestos | ERC (1), Junts (2), BNG (3) |
| Centralizar la gestión de todos los tributos en el Estado | Vox (1) |

**¿Qué hacer con los regímenes fiscales forales (Concierto y Convenio)?** (`eje-regimenes-forales`, grupo 15)

| Posición | Partidos (extractos) |
|---|---|
| Suprimirlos | Vox (1) |
| Mantenerlos y defenderlos | EH Bildu (2), PNV (6), UPN (1) |

**¿Qué hacer con las diputaciones provinciales?** (`eje-diputaciones-2023`, grupo 10)

| Posición | Partidos (extractos) |
|---|---|
| Suprimirlas | ERC (1), BNG (1), Sumar-ECP (1), Compromís-Sumar (1) |
| Reforzar su capacidad administrativa y técnica | Sumar (1) |

**¿Qué hacer con la monarquía?** (`eje-monarquia`, grupo 24)

| Posición | Partidos (extractos) |
|---|---|
| Sustituirla por una república o someterla a referéndum | ERC (6), Sumar-ECP (1) |
| Limitar la inviolabilidad del Rey | ERC (1), PNV (1) |
| Reforzar la protección jurídica de la Corona | Vox (1) |

**¿Qué hacer con el Senado?** (`eje-senado`, grupo 12)

| Posición | Partidos (extractos) |
|---|---|
| Suprimirlo | ERC (1), Compromís-Sumar (1) |
| Reformarlo como cámara de representación territorial | PSOE (1), Sumar-ECP (2), EiF al Senat (2) |

**¿Qué hacer con los acuerdos entre el Estado y la Santa Sede?** (`eje-acuerdos-santa-sede`, grupo 18)

| Posición | Partidos (extractos) |
|---|---|
| Denunciarlos o anularlos | ERC (1), BNG (2), Sumar-ECP (2) |
| Mantener la relación con la Iglesia católica en ese marco | PSOE (1) |

**¿Qué hacer con la regla de la unanimidad en la Unión Europea?** (`eje-unanimidad-ue`, grupo 21)

| Posición | Partidos (extractos) |
|---|---|
| Recuperarla donde ya no se aplica | Vox (1) |
| Sustituirla por mayorías cualificadas en más materias | PSOE (1), Sumar (4), Sumar-ECP (1) |

**¿Qué hacer respecto al Sáhara Occidental?** (`eje-sahara`, grupo 04)

| Posición | Partidos (extractos) |
|---|---|
| Apoyar una solución aceptada por las partes en la ONU | PP (1), PSOE (1) |
| Defender la libre determinación del pueblo saharaui | Sumar (1), ERC (2), Junts (1), PNV (1), BNG (1), Sumar-ECP (1), Compromís-Sumar (1) |

**¿Qué hacer con el apoyo a Ucrania?** (`eje-ucrania-armas`, grupo 32)

| Posición | Partidos (extractos) |
|---|---|
| Mantenerlo, también con ayuda militar | PP (1) |
| Mantenerlo, sin precisar si con ayuda militar | ERC (1), Junts (1), PNV (1) |
| Mantenerlo y buscar el fin de la guerra | PSOE (1), Sumar (1), Sumar-ECP (1) |
| Impedir la venta de armas si hay riesgo para los derechos humanos | ERC (1) |
| Dejar de enviar armas y reforzar la ayuda humanitaria | BNG (1) |

**¿Qué hacer con la pertenencia de España a la OTAN?** (`eje-otan-2023`, grupo 02)

| Posición | Partidos (extractos) |
|---|---|
| Salir de la alianza | BNG (1) |
| Depender menos de ella con una defensa europea propia | Sumar (1), Sumar-ECP (1) |
| Seguir en ella y cumplir los compromisos | PP (1), PSOE (1), Junts (1) |

**¿Qué hacer con el gasto en defensa?** (`eje-gasto-defensa`, grupo 06)

| Posición | Partidos (extractos) |
|---|---|
| Aumentarlo | PP (1), PSOE (1), Vox (1) |
| Reducirlo o anular su aumento | ERC (3), BNG (1), Compromís-Sumar (1) |

**¿Qué hacer con el Ministerio de Igualdad?** (`eje-ministerio-igualdad`, grupo 16)

| Posición | Partidos (extractos) |
|---|---|
| Suprimirlo | Vox (3) |
| Mantenerlo y reforzarlo | Sumar (1), Sumar-ECP (1) |

**¿Qué hacer con la acción exterior de las comunidades autónomas?** (`eje-accion-exterior-autonomica`, grupo 15)

| Posición | Partidos (extractos) |
|---|---|
| Suprimirla y reservarla al Estado | Vox (2) |
| Facilitarla en la Unión Europea bajo la coordinación del Estado | PP (1), PSOE (1) |
| Mantener y reforzar sus delegaciones y su presencia exterior | Sumar (1), ERC (3), Junts (8), PNV (3), BNG (1), Sumar-ECP (1) |

**¿Qué hacer con la Agenda 2030 de Naciones Unidas?** (`eje-agenda-2030`, grupo 04)

| Posición | Partidos (extractos) |
|---|---|
| Suprimir sus oficinas y el gasto público para aplicarla | Vox (4) |
| Cumplirla y dedicar políticas públicas a sus objetivos | PP (1), PSOE (5), Sumar (4), ERC (7), PNV (3), Sumar-ECP (2), Compromís-Sumar (1), EiF al Senat (1) |

**¿Qué hacer con el Pacto Verde Europeo?** (`eje-pacto-verde`, grupo 33)

| Posición | Partidos (extractos) |
|---|---|
| Suspenderlo y revisarlo entero | Vox (1) |
| Flexibilizar sus objetivos y su calendario | PP (1) |
| Cumplir sus objetivos o reforzar sus instrumentos | Sumar (3), PNV (1), Sumar-ECP (1) |

**¿Qué hacer con el modelo de integración de la Unión Europea?** (`eje-modelo-ue`, grupo 35)

| Posición | Partidos (extractos) |
|---|---|
| Dar más protagonismo a los Estados miembros | Vox (3) |
| Dar más poder al Parlamento y a las demás instituciones comunes | Sumar (5), Sumar-ECP (1) |
| Avanzar hacia una Unión federal | ERC (2), Junts (1) |

**¿Qué hacer con la primacía del Derecho de la Unión Europea?** (`eje-primacia-derecho-ue`, grupo 15)

| Posición | Partidos (extractos) |
|---|---|
| Anteponer la Constitución y el Derecho nacional | Vox (2) |
| Respetarla en todos los niveles de la Administración | Junts (1) |

**¿Qué hacer con los límites legales al déficit y a la deuda pública?** (`eje-deficit-deuda`, grupo 26)

| Posición | Partidos (extractos) |
|---|---|
| Cumplirlos y reducir el déficit y la deuda | PP (2), PSOE (3), Vox (2), PNV (2) |
| Flexibilizarlos para permitir más inversión pública | PSOE (1), Sumar (4), ERC (3), Junts (2), PNV (1), Sumar-ECP (4) |
| Rechazarlos y derogar la prioridad del pago de la deuda | Sumar (1), EH Bildu (2), Compromís-Sumar (1) |
| Fijar límites distintos para cada comunidad autónoma | PNV (1) |

**¿Qué hacer con el plazo para desalojar una vivienda ocupada ilegalmente?** (`eje-desalojo-viviendas`, grupo 16)

| Posición | Partidos (extractos) |
|---|---|
| Fijarlo en un máximo de 24 horas | PP (2) |
| Fijarlo en un máximo de 48 horas | PSOE (1), Junts (1) |

**¿Qué hacer con los centros de educación especial?** (`eje-educacion-especial`, grupo 08)

| Posición | Partidos (extractos) |
|---|---|
| Mantenerlos como opción que puedan elegir las familias | PP (2), PSOE (1) |
| Integrarlos en la red ordinaria | Sumar-ECP (1) |

**¿Qué hacer con la educación afectivo-sexual en los centros educativos?** (`eje-educacion-sexual`, grupo 35)

| Posición | Partidos (extractos) |
|---|---|
| Exigir que las familias conozcan y acepten sus contenidos | Vox (1) |
| Impartirla o reforzarla | PSOE (5), Sumar (4), Sumar-ECP (4), Compromís-Sumar (1) |

**¿Qué hacer con los aforamientos de los cargos públicos?** (`eje-aforamientos`, grupo 01)

| Posición | Partidos (extractos) |
|---|---|
| Suprimirlos por completo | PNV (1) |
| Limitarlos a los actos propios del cargo | PSOE (1), Sumar-ECP (1), Compromís-Sumar (1) |

**¿Qué hacer con el copago farmacéutico?** (`eje-copago-farmaceutico`, grupo 13)

| Posición | Partidos (extractos) |
|---|---|
| Reducirlo para las rentas más bajas | PSOE (1), Compromís-Sumar (1) |
| Suprimirlo | PSOE (1), Sumar (1), BNG (1), Sumar-ECP (1), Compromís-Sumar (1) |

**¿Qué hacer respecto al Estado palestino?** (`eje-palestina`, grupo 28)

| Posición | Partidos (extractos) |
|---|---|
| Reconocerlo | Sumar (1), BNG (1), Sumar-ECP (1) |
| Apoyar la negociación de una solución de dos Estados | PP (1), PSOE (1) |

**¿Qué hacer con el nombramiento y el mandato del fiscal general del Estado?** (`eje-fiscal-general`, grupo 32)

| Posición | Partidos (extractos) |
|---|---|
| Fijar un mandato de cinco años, desvinculado del Gobierno | PP (1) |
| Encargar su designación al Parlamento | Sumar-ECP (1) |

**¿Qué hacer con el proyecto de Ley de Familias?** (`eje-ley-familias`, grupo 20)

| Posición | Partidos (extractos) |
|---|---|
| Paralizar su tramitación | Vox (1) |
| Aprobar una ley que reconozca los distintos tipos de familia | PSOE (2), Sumar (1), Compromís-Sumar (1) |

**¿Qué hacer con la ley que da personalidad jurídica al Mar Menor?** (`eje-mar-menor`, grupo 08)

| Posición | Partidos (extractos) |
|---|---|
| Derogarla y sustituirla por otra ley de protección | Vox (1) |
| Extender esa defensa judicial a otros ecosistemas | PSOE (1) |

**¿Qué hacer con las presas, los azudes y otras obras fluviales?** (`eje-presas`, grupo 20)

| Posición | Partidos (extractos) |
|---|---|
| Conservar las existentes y construir más | Vox (3) |
| Retirar las que estén obsoletas | Sumar (1) |

**¿Qué hacer con la red estatal de Paradores?** (`eje-paradores`, grupo 30)

| Posición | Partidos (extractos) |
|---|---|
| Mantener la empresa y seguir modernizando sus establecimientos | PSOE (1) |
| Traspasar sus establecimientos a las comunidades autónomas | ERC (1), Junts (1) |

**¿Qué hacer con el pago en efectivo?** (`eje-dinero-efectivo`, grupo 26)

| Posición | Partidos (extractos) |
|---|---|
| Garantizar que se pueda seguir usando | PSOE (1), Vox (1) |
| Reducirlo al máximo en favor del pago electrónico | Sumar-ECP (1) |

**¿Qué hacer con la banca pública?** (`eje-banca-publica`, grupo 28)

| Posición | Partidos (extractos) |
|---|---|
| Crear un banco público estatal | Sumar (4), Sumar-ECP (2), Compromís-Sumar (1) |
| Reconocer plenamente la banca pública de las comunidades | ERC (2), Junts (1) |

**¿Qué hacer con la gestión de los puertos y aeropuertos del Estado?** (`eje-puertos-aeropuertos`, grupo 22)

| Posición | Partidos (extractos) |
|---|---|
| Traspasarla a las comunidades autónomas | Sumar (1), ERC (4), Junts (8), EH Bildu (1), PNV (2), BNG (5), Sumar-ECP (2), Compromís-Sumar (2) |
| Compartirla con las administraciones de cada territorio | CC (1), EiF al Senat (1) |

**¿Qué hacer con la duración de los permisos por nacimiento y cuidado?** (`eje-permisos-nacimiento`, grupo 18)

| Posición | Partidos (extractos) |
|---|---|
| Ampliarlos a 20 semanas | PSOE (2) |
| Ampliarlos a seis meses | Sumar (1), ERC (1), Sumar-ECP (1), Compromís-Sumar (1) |

**¿Qué hacer con los descuentos y la gratuidad del transporte público?** (`eje-descuentos-transporte`, grupo 34)

| Posición | Partidos (extractos) |
|---|---|
| Prorrogarlos o hacerlos permanentes | Sumar (2), EH Bildu (1), CC (1), Sumar-ECP (1) |
| Ampliarlos para niños, estudiantes o jóvenes | PSOE (2), BNG (1) |
| Asociar el precio a la renta | Sumar (2) |

**¿Qué hacer con el modelo territorial del Estado?** (`eje-modelo-territorial`, grupo 30)

| Posición | Partidos (extractos) |
|---|---|
| Pasar a un Estado unitario descentralizado administrativamente | Vox (1) |
| Conservar el Estado autonómico y reforzar la cooperación entre gobiernos | PP (2), PSOE (3) |
| Avanzar hacia un Estado plurinacional o federal | Sumar (2), EH Bildu (1), PNV (1), CC (1), Sumar-ECP (1), EiF al Senat (2) |
| Constituir un Estado propio, independiente o soberano | ERC (8), Junts (4), BNG (1) |

**¿Qué hacer con la regulación del cannabis?** (`eje-cannabis-2023`, grupo 07)

| Posición | Partidos (extractos) |
|---|---|
| Autorizar y regular su uso medicinal | PSOE (1), Sumar (1), PNV (1) |
| Regularlo íntegramente, también el autoconsumo | Sumar (1), Sumar-ECP (1) |

**¿Qué hacer con la regulación de los horarios comerciales?** (`eje-horarios-comerciales`, grupo 25)

| Posición | Partidos (extractos) |
|---|---|
| Devolverla a la competencia de las comunidades autónomas | ERC (2), Junts (2) |
| Limitar por ley la libertad de horarios y la apertura en festivos | Sumar-ECP (2), Compromís-Sumar (1) |

**¿Qué hacer con la financiación y los beneficios fiscales de las confesiones religiosas?** (`eje-fiscalidad-confesiones`, grupo 20)

| Posición | Partidos (extractos) |
|---|---|
| Suprimirlos | ERC (1), Sumar-ECP (4), Compromís-Sumar (1) |
| Aplicarles el régimen de las entidades sin ánimo de lucro | PSOE (1) |
| Extender los beneficios fiscales a más confesiones | PP (1) |

**¿Qué hacer con la exportación de armas?** (`eje-exportacion-armas`, grupo 04)

| Posición | Partidos (extractos) |
|---|---|
| Suspenderla a cualquier Estado | ERC (2) |
| Prohibirla a los países que vulneren los derechos humanos | Sumar (1), ERC (3), Junts (1), BNG (1) |

**¿Qué hacer con la inversión pública en investigación militar (I+D+i)?** (`eje-idi-militar`, grupo 05)

| Posición | Partidos (extractos) |
|---|---|
| Impulsarla con nuevos proyectos y centros | PSOE (2) |
| Reducirla en favor de la investigación civil | ERC (3), Sumar-ECP (1) |

**¿Qué hacer con el IVA de los alimentos?** (`eje-iva-alimentos`, grupo 22)

| Posición | Partidos (extractos) |
|---|---|
| Bajarlo de forma temporal en algunos productos | PP (1) |
| Bajarlo de forma permanente o en todos los productos | Junts (1), BNG (1) |

**¿Qué hacer con los planes de pensiones que complementan la pensión pública?** (`eje-planes-pensiones`, grupo 27)

| Posición | Partidos (extractos) |
|---|---|
| Impulsar los planes de empleo acordados en las empresas | PSOE (1), Junts (3), PNV (2) |
| Crear planes públicos y retirar los incentivos a los privados | Sumar-ECP (1) |

**¿Qué hacer con la gestión de las centrales hidroeléctricas?** (`eje-hidroelectricas`, grupo 35)

| Posición | Partidos (extractos) |
|---|---|
| Recuperarlas para que las gestionen organismos públicos | Sumar (2), Junts (1), Sumar-ECP (1) |
| Traspasarlas a las comunidades autónomas | ERC (1), BNG (1) |

**¿Qué hacer con las leyes estatales de régimen local (Ley de Bases y LRSAL)?** (`eje-ley-administracion-local`, grupo 09)

| Posición | Partidos (extractos) |
|---|---|
| Derogar la ley de reforma local de 2013 (LRSAL) | ERC (1), Junts (3), BNG (1), Sumar-ECP (3) |
| Reformar en profundidad la Ley de Bases del Régimen Local | PSOE (1) |

**¿Qué hacer con la Ley de Extranjería?** (`eje-ley-extranjeria`, grupo 24)

| Posición | Partidos (extractos) |
|---|---|
| Derogarla y sustituirla por otra ley | ERC (1), EH Bildu (1), Sumar-ECP (2), Compromís-Sumar (1) |
| Reformarla en parte | Sumar (4), ERC (2), Junts (1), PNV (1) |

**¿Qué hacer con la prestación económica por hijo a cargo?** (`eje-prestacion-hijo`, grupo 16)

| Posición | Partidos (extractos) |
|---|---|
| Darla a todas las familias, sin límite de renta | Sumar (1), ERC (1), Junts (1), CC (1), Sumar-ECP (3) |
| Aumentar la cuantía y el alcance de la actual | PP (1), PSOE (1), Junts (1) |

**¿Qué hacer con la Ley de Secretos Oficiales de 1968?** (`eje-secretos-oficiales`, grupo 26)

| Posición | Partidos (extractos) |
|---|---|
| Cambiarla para dar más acceso y plazos de desclasificación | Sumar (1), ERC (3), Junts (1), EH Bildu (1), PNV (1), BNG (1) |
| Cambiarla para proteger mejor los intereses nacionales | PP (1) |

**¿Qué hacer con el control de los precios del alquiler de vivienda?** (`eje-precio-alquiler`, grupo 33)

| Posición | Partidos (extractos) |
|---|---|
| Acabar con él | Vox (1) |
| Aplicarlo con precios de referencia, topes o límites a las subidas | PSOE (1), Sumar (6), ERC (1), EH Bildu (1), Sumar-ECP (5) |
| Dar ventajas fiscales a quien alquile por debajo del índice | Sumar (2), Junts (2) |

**¿Qué hacer con los vuelos cortos que tienen alternativa en tren?** (`eje-vuelos-cortos`, grupo 05)

| Posición | Partidos (extractos) |
|---|---|
| Limitarlos | Sumar (1), ERC (1) |
| Prohibirlos | Sumar (1), Sumar-ECP (1), Compromís-Sumar (1) |

**¿Qué hacer con la explotación de nuevos yacimientos de petróleo, gas o minerales?** (`eje-fracking`, grupo 31)

| Posición | Partidos (extractos) |
|---|---|
| Prohibir nuevos yacimientos, prospecciones o el fracking | Sumar (1), BNG (2), Sumar-ECP (1), Compromís-Sumar (1) |
| Permitirla con condiciones ambientales | Sumar (1), Sumar-ECP (1) |
| Permitirla | Vox (2) |

## Preguntas con una sola posición ocupada

Ya no hay ninguna. Las seis que había, y `eje-religion-escuela`, han salido a `ejes/sin-contraste.json` (véase «Preguntas que salen»).

Hay siete preguntas con solo dos partidos, uno contra uno: `eje-eolica-marina`, `eje-motor-combustion`, `eje-instruccion-penal`, `eje-primacia-derecho-ue`, `eje-fiscal-general`, `eje-mar-menor` y `eje-presas`.

Una pregunta pesa mucho más que las demás: `eje-competencias-autonomicas` tiene 175 marcas, el 14 % del total. La siguiente, `eje-paridad-2023`, tiene 40.

## Posiciones que convendría cambiar

Resuelto: lo que se cambió y lo que no está en «Preguntas cambiadas» y en «Último retoque del 23-12-2026». Las 19 preguntas ya están marcadas, en los grupos 29 a 35.

## Partidos que casi no salen

| Partido | Extractos | Preguntas en las que sale | Marcas |
|---|--:|--:|--:|
| PP | 441 | 48 | 57 |
| PSOE | 1626 | 55 | 111 |
| Vox | 430 | 63 | 124 |
| Sumar | 907 | 70 | 150 |
| ERC | 1050 | 65 | 187 |
| Junts | 825 | 47 | 141 |
| EH Bildu | 77 | 25 | 36 |
| PNV | 312 | 32 | 64 |
| BNG | 319 | 51 | 107 |
| CC | 58 | 8 | 11 |
| UPN | 65 | 11 | 13 |
| Sumar-ECP | 1417 | 79 | 148 |
| Compromís-Sumar | 144 | 39 | 48 |
| EiF al Senat | 105 | 10 | 15 |

- **CC, UPN y EiF al Senat** salen en 11 preguntas o menos. Son programas cortos, centrados en su territorio.
- **PSOE:** es el programa con más extractos, pero sale en menos preguntas que Vox, Sumar, ERC o Sumar-ECP. Mucho de lo que dice es balance o no encaja en las posiciones.
- **PP:** sale en 48. No aparece, entre otras, en precio del alquiler, monarquía, CIE ni tauromaquia: su programa no toma ahí una postura que encaje.

## Muestra de 200 clasificaciones

Al azar, con semilla 20261223 y un mínimo de 6 por partido: PP 10, PSOE 37, Vox 10, Sumar 21, ERC 24, Junts 19, EH Bildu 6, PNV 8, BNG 8, CC 6, UPN 6, Sumar-ECP 33, Compromís-Sumar 6 y EiF al Senat 6. He leído el texto entero de los 200 y comprobado el subtema, los secundarios y el titular.

- **Mal (1, el 0,5 %):** sumar-0022, «Gobernar la digitalización», estaba en `eco-general`. Pasa a `dig-industria` con `correcciones.json` y `fusionar_clasif.py`; es la única línea que cambia en `clasificacion.json`.
- **Dudosa, sin cambiar (1):** erc-0069, enseñar catalán y aranés en la educación exterior. Está en `cul-lengua-ensenanza` y también cabría en `cul-lenguas-oficiales`.
- **Titular impreciso (1):** vox-0235 dice «a puertos de origen» y el texto, «a los puertos cercanos más seguros en los países de origen y tránsito». `correcciones.json` solo cambia subtemas, así que sigue igual.

Ids de la muestra: pp-0036, pp-0052, pp-0053, pp-0260, pp-0282, pp-0285, pp-0341, pp-0342, pp-0375, pp-0404, psoe-0045, psoe-0057, psoe-0065, psoe-0081, psoe-0094, psoe-0153, psoe-0156, psoe-0199, psoe-0241, psoe-0343, psoe-0365, psoe-0517, psoe-0561, psoe-0595, psoe-0614, psoe-0631, psoe-0698, psoe-0702, psoe-0867, psoe-1008, psoe-1009, psoe-1041, psoe-1052, psoe-1056, psoe-1064, psoe-1094, psoe-1133, psoe-1297, psoe-1321, psoe-1324, psoe-1333, psoe-1400, psoe-1450, psoe-1463, psoe-1502, psoe-1528, psoe-1540, vox-0002, vox-0016, vox-0039, vox-0109, vox-0184, vox-0235, vox-0240, vox-0295, vox-0321, vox-0331, sumar-0022, sumar-0064, sumar-0090, sumar-0107, sumar-0123, sumar-0262, sumar-0303, sumar-0310, sumar-0431, sumar-0539, sumar-0586, sumar-0587, sumar-0606, sumar-0642, sumar-0752, sumar-0755, sumar-0766, sumar-0783, sumar-0819, sumar-0894, sumar-0907, erc-0022, erc-0069, erc-0107, erc-0131, erc-0260, erc-0315, erc-0339, erc-0351, erc-0478, erc-0483, erc-0516, erc-0518, erc-0580, erc-0666, erc-0795, erc-0796, erc-0813, erc-0829, erc-0882, erc-0885, erc-0904, erc-0912, erc-0973, erc-0989, junts-0007, junts-0157, junts-0169, junts-0174, junts-0256, junts-0333, junts-0335, junts-0407, junts-0440, junts-0454, junts-0508, junts-0512, junts-0523, junts-0531, junts-0563, junts-0586, junts-0687, junts-0718, junts-0740, bildu-0009, bildu-0021, bildu-0053, bildu-0064, bildu-0065, bildu-0077, pnv-0007, pnv-0064, pnv-0071, pnv-0117, pnv-0231, pnv-0260, pnv-0266, pnv-0287, bng-0002, bng-0017, bng-0087, bng-0090, bng-0135, bng-0156, bng-0277, bng-0305, cc-0004, cc-0005, cc-0021, cc-0029, cc-0050, cc-0055, upn-0006, upn-0017, upn-0018, upn-0036, upn-0049, upn-0059, ecp-0012, ecp-0051, ecp-0062, ecp-0066, ecp-0095, ecp-0204, ecp-0272, ecp-0301, ecp-0326, ecp-0357, ecp-0404, ecp-0424, ecp-0465, ecp-0490, ecp-0607, ecp-0613, ecp-0661, ecp-0682, ecp-0683, ecp-0706, ecp-0765, ecp-0774, ecp-0803, ecp-0840, ecp-0938, ecp-1135, ecp-1200, ecp-1211, ecp-1239, ecp-1261, ecp-1322, ecp-1359, ecp-1377, compromis-0039, compromis-0048, compromis-0091, compromis-0097, compromis-0119, compromis-0141, eif-0013, eif-0018, eif-0021, eif-0034, eif-0091, eif-0092.

## Dudas

Las dudas 1, 2 y 4 se resolvieron en el arreglo (véase «Marcas dudosas»). Las demás siguen abiertas.

1. **Iniciativas ya presentadas de Vox.** Sus listas de «acciones más destacadas» (vox-0019, 0033, 0072, 0163, 0204, 0247, 0267, 0295, 0316) se cuentan como postura si piden algo claro. En `eje-educacion-especial` (vox-0072), `eje-religion-escuela` (vox-0072), `eje-fracking` (vox-0295) y `eje-fiscal-general` (vox-0316) son lo único que sitúa a Vox. ¿Vale ese criterio?
2. **Marcas únicas y débiles.** Si se quitan, el partido sale de la pregunta o de la posición: sumar-0321 (LOMLOE, «cumpliendo la LOMLOE»), psoe-0344 (nucleares, «desmantelamiento ordenado y progresivo»), ecp-0073 (Patrimonio y Sucesiones, sin nombrarlos), junts-0474 (hidroeléctricas, sin hablar del fin de la concesión), psoe-1270 (precio del alquiler), psoe-1035 (prestación por hijo), cc-0057 (prestación universal), compromis-0086 (zonas de bajas emisiones), psoe-0168 (Paradores) y vox-0295 (fracking).
3. **bildu-0075 en puertos y aeropuertos.** «Puertos y aeropuertos» cierra una lista larga y no cabe en la cita, que solo dice «todas las competencias pendientes».
4. **cc-0016, sin marcar.** Pide bonificar guaguas y tranvías al 100 % «sin limitaciones, más allá del 31 de diciembre de 2023». Podría leerse como hacerlo permanente.
5. **Sumar, Sumar-ECP y Compromís-Sumar** salen por separado porque tienen programas distintos. Hay que decidir si la web los agrupa.
6. **Partidos en dos posiciones que chocan.** Sumar-ECP pide derogar la ley de seguridad ciudadana (ecp-1271) y también habla de reformarla (ecp-1167). ERC quiere derogar la ley de extranjería y, a la vez, cambiar artículos. PNV y PSOE están en cumplir y en flexibilizar los límites de déficit. Está así en sus programas.
7. **Preguntas cuyas posiciones no se excluyen:** `eje-fiscal-general`, `eje-cannabis-2023`, `eje-descuentos-transporte` e `eje-ingreso-minimo-2023`. Se pueden defender varias a la vez, así que no siempre hay choque.
8. **Extractos sin subtema propio (16 notas «SIN ENCAJE»).** Están en el más cercano: nueve de Sumar-ECP sobre asociacionismo y movimientos sociales, y el resto sobre eficiencia energética, redes eléctricas, mercados financieros y homologación de títulos.

## Arreglo del 23-12-2026

Esta sección cuenta el cambio tal como se hizo. Las tablas de las secciones anteriores ya recogen el resultado. La copia de lo que había está en `diseno/antes-arreglo/` (taxonomía, filtros, marcas y candidatos).

**Cómo queda:** 108 preguntas (antes, 115). 89 conservan sus marcas (803) en los grupos 01 a 28. Las otras 19 cambiaron y se han vuelto a marcar en los grupos 29 a 35 (368 marcas). Hay 7 en `ejes/sin-contraste.json`. La taxonomía pasa a la versión 5.

### Preguntas cambiadas (19, ya marcadas de nuevo)

| Pregunta | Cambio | Motivo |
|---|---|---|
| `eje-modelo-territorial` | Nueva `estado-propio`: «Constituir un Estado propio, independiente o soberano» | Es lo que piden erc-0004, junts-0015 y bng-0015. El referéndum tiene su propia pregunta. |
| `eje-competencias-autonomicas` | Nueva `delimitar`: «Delimitarlas con más precisión y reforzar la cooperación» | pp-0308 lo propone y no tenía sitio. No se usa «Mantener el reparto» porque ningún programa lo dice así. La cogobernanza del PSOE ya está en `eje-modelo-territorial`. |
| `eje-modelo-ue` | Nueva `instituciones`: «Dar más poder al Parlamento y a las demás instituciones comunes». `federal` no cambia | sumar-0738 y ecp-1393 piden eso, pero no una Unión federal. «Avanzar en la integración» habría mezclado las dos cosas. Una frase como «una Europa fuerte y unida» (psoe-1538) no basta. |
| `eje-smi-2023` | Nueva `subir`: «Seguir subiéndolo». La pregunta pasa a «¿Qué hacer con el salario mínimo interprofesional (SMI)?» | sumar-0005, erc-0707, ecp-0172 y eif-0015 piden subirlo sin ligarlo a un porcentaje. |
| `eje-precio-alquiler` | Nueva `incentivar`: «Dar ventajas fiscales a quien alquile por debajo del índice». `aplicar` pasa a «Aplicarlo con precios de referencia, topes o límites a las subidas» | junts-0520, junts-0521 y sumar-0412. Un límite a las subidas también es control y no estaba en el nombre. |
| `eje-ingreso-minimo-2023` | Nueva `facilitar`: «Consolidarlo y facilitar el acceso» | psoe-0946, psoe-1035 y psoe-1074. También pp-0038 habla de mejorar el acceso. |
| `eje-ucrania-armas` | La pregunta pasa a «¿Qué hacer con el apoyo a Ucrania?». `mantener` pasa a `militar`: «Mantenerlo, también con ayuda militar». Nueva `fin-guerra`: «Mantenerlo y buscar el fin de la guerra» | psoe-1529, sumar-0695 y ecp-1415 apoyan a Ucrania sin decir si con armas; bajo «apoyo militar» se les atribuiría algo que no dicen. |
| `eje-pacto-verde` | `reforzar` pasa a «Cumplir sus objetivos o reforzar sus instrumentos» | ecp-1395, sumar-0651 y pnv-0299 hablan de cumplirlo. |
| `eje-paridad-2023` | Nueva `fomentar`: «Fomentar la presencia equilibrada con planes y otras medidas» | pp-0046 y psoe-0797. No se añade «sin imponerla» porque ningún texto lo dice. |
| `eje-educacion-sexual` | `todas-etapas` pasa a `impartir`: «Impartirla o reforzarla» | psoe-0902, ecp-0547, ecp-0965 y sumar-0545 la piden sin hablar de todas las etapas. |
| `eje-costas-2023` | `paralizar` pasa a `actividades`: «Reformarla para mantener los usos y actividades existentes». Nueva `competencias`: «Reformarla para dar más competencias a las comunidades» | Vox quiere parar una reforma y hacer otra que asegure las actividades (vox-0266); pp-0093 y junts-0752 van en esa línea. erc-0799 y bng-0261 piden cambiar la ley por competencias. |
| `eje-grandes-fortunas` | `permanente` pasa a «Hacerlo permanente o crear un impuesto a la riqueza» | erc-0014, erc-0405 y ecp-0063 piden crearlo. No se amplía la pregunta para meter a Vox: su propuesta es sobre Patrimonio y ya está en `eje-patrimonio-sucesiones`. |
| `eje-gestacion-2023` | `prohibir` pasa a «Impedirla» | Solo bng-0085 y psoe-0914 hablan de otros países. |
| `eje-zonas-bajas-emisiones` | `extender` pasa a «Implantarlas o extenderlas» | compromis-0086 y ecp-0300 piden implantarlas. |
| `eje-hidroelectricas` | La pregunta pasa a «¿Qué hacer con la gestión de las centrales hidroeléctricas?» | junts-0474, erc-0823 y bng-0230 no hablan del fin de la concesión. |
| `eje-descuentos-transporte` | `permanentes` pasa a «Prorrogarlos o hacerlos permanentes» | cc-0016 y sumar-0430 piden prorrogarlos, no que sean permanentes. |
| `eje-paradores` | `mantener` pasa a «Mantener la empresa y seguir modernizando sus establecimientos» | psoe-0168 no dice «estatal», pero sí que la empresa debe continuar y mejorar. |
| `eje-fracking` | La pregunta pasa a «¿Qué hacer con la explotación de nuevos yacimientos de petróleo, gas o minerales?». Posiciones: «Prohibirla, también la fractura hidráulica (fracking)» y «Permitirla» | vox-0249 y vox-0291 proponen explorar y explotar recursos y derogar la ley de cambio climático para poder hacerlo, pero no nombran el fracking. |
| `eje-fiscal-general` | Sale `requisitos` | Solo la sostenía vox-0316 (véase el criterio de las iniciativas). |

**Sin cambio, aunque se proponía:** `eje-sedicion-2023`. ERC cuenta la supresión del delito como logro (erc-0004, erc-0005, erc-0023, erc-0075) y no hace una propuesta para el futuro. Una posición «Mantener la supresión» solo llenaría un hueco.

### Preguntas que salen (7)

Están en `ejes/sin-contraste.json` con sus marcas, citas y filtro.

- **Las seis con una sola posición ocupada:** `eje-voto16-2023`, `eje-voto-extranjeros`, `eje-jurisdiccion-universal`, `eje-lenguas-instituciones`, `eje-convenios-autonomicos` y `eje-gestion-agua`. Se ha buscado la postura contraria en todos los programas y no hay ninguna por escrito. Convenios se probó también como marco propio de relaciones laborales y como convenio de empresa frente a sector.
- **`eje-religion-escuela`, que no estaba en la lista.** Al aplicar el criterio de las iniciativas, la posición «Garantizarla» se queda sin citas y solo queda «Sacarla del currículo».

### Marcas dudosas

**Iniciativas parlamentarias, criterio único:** una iniciativa ya presentada vale si el programa la plantea para el futuro, en el mismo texto («la volverá a presentar») o repitiéndola como medida. Si solo aparece en una lista de acciones con su fecha, es balance. Se ha buscado en los 14 programas y solo Vox trae esas listas.
- **Caen:** vox-0072 (educación especial y religión), vox-0316 (fiscal general) y vox-0295 en `eje-fracking`, donde su sitio lo ocupan vox-0249 y vox-0291.
- **Siguen**, porque una medida numerada del programa pide lo mismo: vox-0019, 0033, 0091, 0163, 0204, 0247, 0267 y vox-0295 en nucleares (vox-0276).
- **Siguen también** pnv-0016 (declara su oposición actual a la ley) y erc-0621 (exige el traspaso).

| Extracto | Decisión | Motivo |
|---|---|---|
| sumar-0321 | Fuera de `eje-lomloe-2023` | Nombra la ley de pasada («cumpliendo la LOMLOE»). Por lo mismo salen psoe-0840 y psoe-0902 («en el marco» de la ley). Sumar sale de la pregunta; el PSOE sigue por psoe-1094, que defiende la ley. |
| psoe-0344 | Fuera de `eje-nuclear-2023` | Habla de residuos y de necesidades de desmantelamiento, no de cerrar centrales ni de un calendario. El PSOE sale de la pregunta. |
| ecp-0073 | Fuera de `eje-patrimonio-sucesiones` | No nombra esos impuestos. Tampoco se marcan otras frases generales sobre un suelo fiscal (sumar-0594, ecp-1170). Sumar-ECP sale de la pregunta. |
| junts-0474 | Cabe en `estatal` | Pide gestión pública de centrales hidroeléctricas. El problema era la pregunta, que ya no habla de la concesión. |
| psoe-1270 | Cabe en `aplicar` | Se compromete a activar los instrumentos de la ley, entre ellos controlar las subidas. |
| psoe-1035 | Se queda en `eje-prestacion-hijo` | Pone una cifra de ampliación: un millón de niños. |
| cc-0057 | Se queda en `eje-prestacion-hijo` | Pide que la ayuda «alcance automáticamente a todas las familias». |
| compromis-0086 | Cabe en `extender` | Con el nombre nuevo encaja literalmente. |
| psoe-0168 | Cabe en `mantener` | Con el nombre nuevo encaja literalmente. |
| vox-0295 | Fuera de `eje-fracking`, se queda en nucleares | Véase el criterio de las iniciativas. |
| cc-0016 | Cabe en `permanentes` | Pide seguir «más allá del 31 de diciembre de 2023». |

### Grupos nuevos y criterio para marcarlos

| Grupo | Preguntas | Candidatos | Palabras |
|---|---|--:|--:|
| 29 | `eje-competencias-autonomicas`, `eje-grandes-fortunas` | 387 | 30.497 |
| 30 | `eje-modelo-territorial`, `eje-paradores` | 352 | 30.140 |
| 31 | `eje-paridad-2023`, `eje-fracking`, `eje-costas-2023` | 390 | 30.516 |
| 32 | `eje-ucrania-armas`, `eje-smi-2023`, `eje-fiscal-general` | 368 | 29.735 |
| 33 | `eje-zonas-bajas-emisiones`, `eje-pacto-verde`, `eje-precio-alquiler` | 456 | 28.234 |
| 34 | `eje-gestacion-2023`, `eje-ingreso-minimo-2023`, `eje-descuentos-transporte` | 403 | 27.702 |
| 35 | `eje-educacion-sexual`, `eje-modelo-ue`, `eje-hidroelectricas` | 398 | 27.391 |

- Los «cabe en» de la tabla anterior son una orientación. Decide quien marque, leyendo el texto.
- El criterio de las iniciativas parlamentarias vale para todos los partidos y todos los grupos.
- `eje-smi-2023`: quien solo pide llegar al 60 % va en `salario-medio`; `subir` es para quien pide subirlo por sí mismo o hasta una cifra.
- `eje-modelo-territorial`: `estado-propio` exige que el texto hable de independencia, soberanía o Estado propio. Defender el referéndum no basta.
- `eje-competencias-autonomicas`: `delimitar` exige hablar del reparto de competencias. La cooperación sola no basta.
- `eje-ucrania-armas`: `militar` exige que el texto nombre la ayuda militar o las armas.

### Comprobaciones

- `validar_taxonomia.py` (`--fase diseno`, `--reglas`, `--extractos`, `--lexico`, `--partidos`, `--filtros`): OK, con dos avisos. Uno dice que en fase de diseño aún no debería haber preguntas; el otro, que «histórica» suena valorativo en la de memoria, donde es el nombre común de la ley.
- `validar_ejes.py`: OK en los grupos 01 a 35.
- `clasif/`: cambian de id dos marcas del primer clasificador (pp-0397 y vox-0266). `clasificacion.json` se ha vuelto a fusionar y solo cambian esas dos entradas.

### Queda por decidir

1. Si se acepta que `eje-religion-escuela` salga. Depende solo del criterio de las iniciativas.
2. Resuelto: ninguna de las 19 ha quedado con una sola posición ocupada.
3. En `eje-lomloe-2023`, vox-0054 propone una Ley Nacional de Educación con contenidos comunes, pero no nombra la LOMLOE. No se ha marcado.

## Cierre: traducción y exportación (23-12-2026)

### Traducción

- Aplicadas las 18 revisiones: 90 textos corregidos (84 extractos y 6 títulos). No se ha rechazado ninguna corrección.
- Unificados después 24 extractos que cada lote había resuelto distinto:
  - Organismos catalanes con nombre descriptivo, en castellano: Agencia Tributaria de Cataluña, Consejo del Audiovisual de Cataluña, Instituto Catalán de Finanzas, etc.
  - «No ha de» como prohibición: «no debe», no «no tiene que».
  - «Real decreto-ley», «Islas Baleares», «trata de personas», «personas mayores» y «acogimiento» en los permisos.
- `validar_trad.py`: 0 errores en los 18 lotes y 12 avisos del detector de idioma, todos falsos positivos. `trad_estado.py`: nada pendiente.

### Exportación

- 14 programas y 7.776 extractos, los mismos que `extractos.json`. Todos tienen página, titular y subtema; los 3.860 que no están en castellano tienen traducción.
- Las 1.212 citas son literales, y las traducidas están dentro de la traducción de su extracto.
- Los 14 PDF son los de la cabecera de su Markdown (mismo sha256).
- 40 extractos al azar contra la capa de texto de su PDF: los 40 están en su página. 40 traducidos al azar contra su original (los largos, solo el principio): sin errores.
- En `marcas-NN.json` hay 1.212 marcas y se exportan las 1.212. Hay 14 parejas de extractos con texto idéntico; ninguna pierde ya una marca (en la primera exportación, erc-0079 y erc-0170 se juntaban en una).
- 15 titulares dicen «Catalunya» o «País Valencià» en vez de la forma castellana (sin contar los nombres propios, como «Generalitat de Catalunya»). Uno, erc-0577, dice «viña» y la traducción, «vid». No se han tocado.

### Qué falta para `construir.py`

- `manual.json` de esta elección.
- `fuentes/fuentes.json` y las fuentes: `boe.xml` (BOE-A-2023-15066), sus correcciones (15548 y 15828) y los cuatro JSON de Interior.
- **Interior no está disponible.** `construir.py` lee el formato de la web de resultados de 2026. La de 2023 ya no responde e Infoelectoral devuelve 403. Los resultados oficiales de la Junta Electoral (BOE-A-2023-18907) servirían, pero hay que adaptar `construir.py` y `comprobar.py`.
- **PACMA en Teruel.** La corrección 15828 la proclama en las dos cámaras. `leer_boe()` solo sabe corregir nombres, no pasar una lista a proclamada.
- **Ids.** `construir.py` pide que el programa propio tenga el id de su candidatura. Aquí difieren `bildu`, `pnv`, `cc`, `ecp`, `compromis` y `eif` de los de `programas-buscados.json`.
- **Relación «estatal».** PSdeG y PSN la llevan en `programas-buscados.json`, y `comprobar.py` solo admite «propio» y «declarado».

## Último retoque del 23-12-2026

Con esto las preguntas quedan fijas. La copia de lo que había está en `diseno/antes-retoque/` (taxonomía, `ejes/` y `trad/`). La taxonomía pasa a la versión 6. Las tablas y los recuentos de arriba son los de después del retoque. La sección «Arreglo del 23-12-2026» conserva los nombres de entonces.

**Recuento:** había 1.167 marcas (las tablas decían 1.170: no recogían unos cambios posteriores a la primera exportación). Se añaden 45 y quedan 1.212. Siguen siendo 108 preguntas y 7 sin contraste.

### Nombres cambiados (los ids son los mismos)

| Pregunta | Posición | Nombre nuevo |
|---|---|---|
| `eje-paridad-2023` | `ampliar` | Exigir la paridad en más órganos |
| `eje-competencias-autonomicas` | `devolver` | Devolver competencias al Estado, como educación, sanidad, seguridad o justicia |
| `eje-competencias-autonomicas` | `delimitar` | Delimitarlas con más precisión |
| `eje-competencias-autonomicas` | `ampliar` | Traspasarles más y ampliar el autogobierno |
| `eje-fracking` | `prohibir` | Prohibir nuevos yacimientos, prospecciones o el fracking |
| `eje-smi-2023` | `subir` | Subirlo |
| `eje-gestacion-2023` | `regular` | Abrir el debate sobre su posible regulación |
| `eje-modelo-territorial` | `autonomico` | Conservar el Estado autonómico y reforzar la cooperación entre gobiernos |

### Posiciones nuevas

| Pregunta | Posición | Criterio | Marcas |
|---|---|---|---|
| `eje-ucrania-armas` | `apoyar`: «Mantenerlo, sin precisar si con ayuda militar» | Apoya a Ucrania sin nombrar armas ni ayuda militar (eso es `militar`) ni el fin de la guerra (`fin-guerra`) | junts-0098, erc-0068, pnv-0185 |
| `eje-competencias-autonomicas` | `defender`: «Respetar y defender las que ya tienen» | Pide respetar, blindar o no invadir competencias que la comunidad ya tiene. Una mención de pasada («respetando las competencias») no basta. Pedir competencias nuevas o recuperar las perdidas es `ampliar` | 29, en la lista siguiente |
| `eje-fracking` | `condiciones`: «Permitirla con condiciones ambientales» | Fija normas o garantías ambientales concretas para extraer. Una salvedad general no basta | sumar-0297, ecp-0455 |

- **`defender`.** Se propuso por upn-0003 y sumar-0594, pero otros programas lo piden con las mismas palabras y se habrían quedado sin marca. Se ha buscado en todos: upn-0003, upn-0054, sumar-0594, bildu-0076, pnv-0008, pnv-0204, pnv-0274, pnv-0290, erc-0442, erc-0493, erc-0629, erc-0630, erc-0632, erc-0635, erc-0645, erc-1022, junts-0483, junts-0555, junts-0592, junts-0662, junts-0683, junts-0688, junts-0694, junts-0725, bng-0147, bng-0261, ecp-1373, eif-0002 y eif-0053. No excluye `ampliar`: varios programas piden las dos cosas. Bildu-0076, junts-0662 y bng-0261 tienen las dos marcas, cada una con su cita.
- **ecp-0455** pasa de `prohibir` a `condiciones`: solo prohíbe en zonas protegidas y, en el resto, pide cumplir las normas y poner fianzas. Sumar-ECP sigue en `prohibir` por ecp-0446.
- **vox-0291** sigue en `permitir`, porque pide derogar la ley para poder explotar. Su cita se alarga para que se vea la salvedad «con pleno respeto a la protección del patrimonio natural».
- PSOE, Sumar y Sumar-ECP siguen en `fin-guerra` y PP en `militar`: encajan mejor ahí.

### Marcas que faltaban (12)

| Extracto | Pregunta y posición |
|---|---|
| junts-0800 | `eje-costas-2023`, `competencias` |
| sumar-0704 | `eje-pacto-verde`, `reforzar` |
| psoe-0752 | `eje-educacion-sexual`, `impartir` |
| pp-0005, psoe-1311 | `eje-modelo-territorial`, `autonomico` |
| erc-0502, erc-0503 | `eje-modelo-territorial`, `estado-propio` |
| ecp-0560, junts-0195 | `eje-competencias-autonomicas`, `ampliar` |
| vox-0200 | `eje-competencias-autonomicas`, `devolver` |
| ecp-0671 | `eje-precio-alquiler`, `aplicar` |
| sumar-0721 | `eje-modelo-ue`, `instituciones` |

### No se marcan

- Por dudosas, psoe-1543, erc-0350, erc-0628, pnv-0156, erc-0918 y ecp-1407. De ellas, erc-0628 («Revertir les invasions competencials de l’Estat en matèria de comerç») cabría en la posición nueva `defender`. ERC ya está ahí con otros ocho extractos.
- cc-0009: habla de «nuevos derechos adquiridos» con el Estatuto, no de competencias.
- pnv-0011: defiende el Estatuto y el Concierto en general, no las competencias.
- pp-0178, sumar-0383, sumar-0849, erc-0362, ecp-0572 y ecp-0858, entre otros: nombran el respeto a las competencias de pasada.
- psoe-1616: apoya a «los aliados afectados por el conflicto en Ucrania», no a Ucrania.

### Filtros, traducción y comprobaciones

- `filtros.json`: se amplían los patrones de competencias (29 candidatos más) y de costas (junts-0800). Los candidatos nuevos se han añadido a los grupos 29 y 31, sin rehacer los demás.
- Traducción: 29 extractos con cita nueva en `trad/lotes/` y `trad/salida/`, cada una fragmento exacto de la traducción que ya había. No se ha retraducido nada.
- `validar_taxonomia.py`: OK con `--reglas proceso/reglas.json`, que repite los umbrales de `reglas.json` y sube dos límites: 80 caracteres por posición (dos de los nombres nuevos pasan de 70) y 5 posiciones (Ucrania). Con el `reglas.json` de la raíz da esos tres errores.
- `validar_ejes.py`: OK en los 35 grupos. `validar_trad.py`: 0 errores en los 18 lotes.
- `exportar.py`, `construir.py` y `comprobar.py`: sin errores («Todo cuadra»).
