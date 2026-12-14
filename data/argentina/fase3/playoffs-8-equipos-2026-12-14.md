# Playoffs de 8 equipos en 1931-2025 (14/12/2026)

El usuario: "Le pedí a Gemini Neon que analizara qué finales son imposibles en
unos playoffs de 8 equipos desde cuartos, tanto en llave fija como con
re-seeding [...] ¿Podemos ampliar TODOS los playoffs de 1931 hasta 2025 a ocho
equipos por postemporada?". Sin construir nada todavía (modo lote: primero las
decisiones).

## Lo que hay hoy en el archivo

- 1931-1966: una final (2 clubes; reales 1932, 1936 y 1951, las demás inventadas).
- 1967-1984: ya son de 8 (cada lado de la llave es un torneo: las semifinales y la
  final del Metropolitano y del Nacional, y la final de los dos campeones).
- 1985: 16 (la llave real de la ronda de ganadores del Nacional; opción 1 del 13/12).
- 1986-2025: 4 (semifinales, `semifinales-historicas.json`; algunas con cruces reales).

## Control de la matriz de Gemini

Con un programa (cuartos 1-8, 4-5 / 2-7, 3-6; con re-seeding, semifinales
s1-s4 y s2-s3 con los cuatro ganadores ordenados): de los 28 cruces, 14 posibles
en los dos formatos, 8 solo con re-seeding, 2 solo en llave fija (1-7 y 2-8) y 4
imposibles en los dos (los cruces de cuartos). Coincide con Gemini.

## Las finales reales en una llave de 8 por la tabla del año

Los 8: los dos finalistas y los campeones de cada torneo del año entran siempre;
el resto, los mejores de la tabla anual (puntos que muestra el juego, después
ganados y diferencia de gol). Semillas por la tabla (como desde el 12/12).
Borrador v.3.7.3.3.3. Sin 1967-1985, que ya son de 8 o 16.

- 1931-1966 (36): todas posibles en los dos formatos (siempre 1.º contra 2.º o 3.º).
- 1986-2025 (40): 30 posibles en los dos; 7 solo con re-seeding; 1 solo en llave
  fija; 2 imposibles en los dos.

| Año | Campeón (semilla; lugar en la tabla) | Subcampeón (semilla; lugar) | Llave fija | Re-seeding |
| --- | --- | --- | --- | --- |
| 1992 | RIV (1; 1.º) | NOB (5; 5.º) | no | sí |
| 1993 | VEL (2; 2.º) | BOC (3; 3.º) | no | sí |
| 2005 | VEL (1; 1.º) | NOB (5; 5.º) | no | sí |
| 2007 | EST (2; 2.º) | SLO (3; 3.º) | no | sí |
| 2012 | BOC (1; 1.º) | ARS (4; 4.º) | no | sí |
| 2013 | VEL (5; 5.º) | NOB (1; 1.º) | no | sí |
| 2021 | RIV (1; 1.º) | COL (4; 4.º) | no | sí |
| 2024 | VEL (1; 1.º) | EST (7; 7.º) | sí | no |
| 2014 | RAC (8; 12.º) | RIV (1; 1.º) | no | no |
| 2019 | RAC (1; 1.º) | TIG (8; 8.º) | no | no |

En 2014 y 2019 los dos finalistas son la semilla 1 y la 8: se cruzan en cuartos
en los dos formatos. Con llave fija se arreglan los 9 años pasando al finalista
peor ubicado al otro lado de la llave (en 2014 y 2019, cuartos 1-7 y 2-8); con
re-seeding no hay forma para 1 contra 8.

Herramienta del análisis (en el scratchpad de la sesión, sin guardar): la
cuenta de arriba sobre el archivo armado.

## Respuesta de Gemini, tal cual

-----------------

Para bajarlo a detalle sobre el cuadro de **8 equipos desde cuartos de final** (`#1 vs. #8`, `#2 vs. #7`, `#3 vs. #6` y `#4 vs. #5`), lo más revelador es cruzar los **28 pares posibles** en una misma matriz. Ahí aparece un dato contraintuitivo: el *re-seeding* destraba 8 finales que la llave fija prohibía, pero **bloquea 2 finales que la llave fija sí permitía** (`#1 vs. #7` y `#2 vs. #8`).

### Matriz completa de los 28 cruces posibles

* **✅** Posible en ambos formatos (**14**)
* **🔄** Solo posible con *re-seeding* — imposible en llave fija (**8**)
* **🔒** Solo posible en llave fija — imposible con *re-seeding* (**2**)
* **❌** Imposible en ambos — se eliminan en cuartos (**4**)

| | **#1** | **#2** | **#3** | **#4** | **#5** | **#6** | **#7** | **#8** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **#1** | — | ✅ | ✅ | 🔄 | 🔄 | ✅ | 🔒 | ❌ |
| **#2** | ✅ | — | 🔄 | ✅ | ✅ | 🔄 | ❌ | 🔒 |
| **#3** | ✅ | 🔄 | — | ✅ | ✅ | ❌ | 🔄 | ✅ |
| **#4** | 🔄 | ✅ | ✅ | — | ❌ | ✅ | ✅ | 🔄 |
| **#5** | 🔄 | ✅ | ✅ | ❌ | — | ✅ | ✅ | 🔄 |
| **#6** | ✅ | 🔄 | ❌ | ✅ | ✅ | — | 🔄 | ✅ |
| **#7** | 🔒 | ❌ | 🔄 | ✅ | ✅ | 🔄 | — | ✅ |
| **#8** | ❌ | 🔒 | ✅ | 🔄 | 🔄 | ✅ | ✅ | — |

---

### 1. Qué bloquea la llave fija (12 imposibles)

Al dividir el cuadro desde el arranque en **Lado A** (`#1, #4, #5, #8`) y **Lado B** (`#2, #3, #6, #7`), cualquier cruce interno de un mismo lado muere a más tardar en semifinales:

* **4 en cuartos (`❌`):** `#1-#8`, `#2-#7`, `#3-#6` y `#4-#5`.
* **8 en semifinales (`🔄`):** `#1-#4`, `#1-#5`, `#4-#8` y `#5-#8` por el Lado A; `#2-#3`, `#2-#6`, `#3-#7` y `#6-#7` por el Lado B.

Por contrapartida, cualquier par que mezcle un equipo del Lado A con uno del Lado B (4 × 4 = **16 finales**) queda habilitado sin depender de terceros resultados.

---

### 2. Qué bloquea y qué destraba el *re-seeding* (6 imposibles)

En este sistema, los cuatro ganadores de cuartos se ordenan de mejor a peor sembrado (`s1`, `s2`, `s3`, `s4`) y las semifinales son siempre `s1 vs. s4` y `s2 vs. s3`. Una final es **imposible** únicamente si los dos equipos quedan forzados a ocupar `{s1, s4}` o `{s2, s3}` en todos los escenarios posibles.

**Por qué caen `#1 vs. #7` y `#2 vs. #8` (`🔒`):**
* Si pasan `#1` y `#7`, los otros dos semifinalistas salen de `{#3, #6}` y `{#4, #5}`. Ambos números quedan siempre en el medio, entre el 1 y el 7. Así, `#1` es inevitablemente `s1` y `#7` es inevitablemente `s4`: **se cruzan en semifinales el 100% de las veces**.
* Con `#2` y `#8` pasa el espejo exacto: los otros dos clasificados vuelven a estar entre el 3 y el 6, garantizando `#2` como `s1` y `#8` como `s4`.

**Cómo se destraban los 8 cruces que prohibía la llave fija (`🔄`):**
No todos se destraban igual; algunos quedan garantizados en lados opuestos y otros dependen de una sorpresa en otra serie de cuartos:

| Final destrabada | Condición en los otros cuartos para evitarse en semifinales |
| :--- | :--- |
| **`#2 vs. #6`** y **`#3 vs. #7`** | **Ninguna.** Si ambos avanzan, quedan siempre en lados opuestos en semifinales (en las 4 combinaciones posibles de los otros cuartos). |
| **`#1 vs. #4`** y **`#1 vs. #5`** | Necesitan al menos un golpe: que **`#6` elimine a `#3`** o que **`#7` elimine a `#2`** (así `#4`/`#5` dejan de ser el peor sembrado frente a `#1`). |
| **`#4 vs. #8`** y **`#5 vs. #8`** | Necesitan que no ganen `#6` y `#7` a la vez: alcanza con que avance **`#2`** o **`#3`** (así `#4`/`#5` dejan de ser el mejor sembrado frente a `#8`). |
| **`#2 vs. #3`** | Depende de una sola llave: **tiene que ganar `#8` sobre `#1`**. Si gana `#1`, `#2` y `#3` quedan atrapados como `s2 vs. s3`. |
| **`#6 vs. #7`** | Caso espejo: **tiene que ganar `#1` sobre `#8`**. Si pasa `#8`, `#6` y `#7` quedan atrapados como `s2 vs. s3`. |

*(Como detalle simétrico extra: en re-seeding, las finales de zona media `#3-#4`, `#3-#5`, `#4-#6` y `#5-#6` solo se habilitan si en las dos llaves de arriba ocurre lo mismo —o pasan ambos favoritos `#1` y `#2`, o dan el golpe `#7` y `#8`—; si pasa un favorito y un batacazo, esos dos equipos de la zona media chocan en la semifinal `s2 vs. s3`.)*

------------------------

## Hecho (v3.7.3.4, 14/12/2026)

Con la libertad creativa del usuario: llave fija con el cambio de lado (10 años
con el orden exacto de las semillas del juego), 8 en 1931-1966 y 1986-2025,
1967-1985 como estaban. Herramienta: `tools/argentina/llaves-de-8.py`;
detalle en la bitácora de TRASPASO (14/12).
