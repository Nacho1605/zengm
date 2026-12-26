# Mensaje de traspaso de sesión (26/12/2026)

El usuario lo pidió al cerrar la sesión del 24 al 26/12, junto con la v3.11.2:
"armá un mensaje de traspaso de sesión". Se puso al día con la v3.11.3, el
mismo día. Se pega tal cual en la sesión nueva.
El del 12/12 queda en `traspaso-sesion-2026-12-12.md`, como historia.

---

Seguimos con el proyecto de la Liga Profesional Argentina 2026 en Basketball
GM: un archivo de liga para la página oficial, fútbol simulado con el motor de
básquet, sin tocar el motor.

1. Traé la rama `liga-profesional-ar-2026-json` de GitHub (`git fetch` y
   `git merge --ff-only`): tu copia puede estar atrasada.
2. Leé `CLAUDE.md` y `data/argentina/TRASPASO.md`: el encabezado y la
   bitácora del 24 al 26/12, que está arriba de todo en §9.
3. La última versión es la **v3.11.3**
   (`data/argentina/BBGM_Argentina_2026_v.3.11.3_futbol.json`, huella
   `861f0103b4e17bb83534bf5c0635c1d5c7d64645a64e7b116e4ab653bed313bc`).
   - Estamos en **modo lote**: al empezar, no armes, no valides ni audites.
     Confirmame la última versión en dos líneas y esperá mis listas o
     pedidos.
   - Solo armás cuando te digo "armá".
4. Hablame en español, corto, sin jerga y de a una decisión por vez.
   - Decime siempre qué verificaste y cómo.
   - Cada mensaje termina con los cinco links: planilla de libres, escalera,
     retirados e históricos, premios por temporada y escudos por época
     (están en CLAUDE.md).

## Lo último que se hizo (24 al 26/12)

- **v3.10.0 a v3.10.3:**
  - pretemporada 2027, con 2026 en la historia (River campeón);
  - GOD y MAD en Primera; ALD y ERC fuera, con sus jugadores libres;
  - la Liga 2026 de los jugadores de hoy, estimada sin las copas.
- **v3.11.0:** la temporada 1998 (Apertura 1997 y Clausura 1998), de las
  hojas de El Gráfico. Bermúdez, Córdoba y Milito salieron de la pausa solos,
  con su primera ficha.
- **v3.11.1:** los premios de 1931 a 1998, revisados con las reglas
  (`premios-coherencia.py`, en vueltas hasta 0 cambios).
  - **Fijos:** los MVP (1998, Palermo) y los reconocimientos de afuera
    (`premios/reconocidos.json`).
  - **Equipos ideales:** como mucho 2 del mismo club, cuatro clubes en el
    TOTS-D y el TOTS-M, y tres centrales y dos laterales desde 1962.
  - **ROY, SUB y MIP:** con mis reglas.
  - **Lo que elegí yo:** quintetos fijos, excepciones y "fuera", en
    `premios/decisiones-usuario.json`. La revisión no los cambia; si rompen
    una regla, lo dice en las dudas.
- **v3.11.2:** la GOAT nueva (`v3.11.2`, en `cargar-plantel.ts`), con el
  mismo top 12 y 3 puntos entre escalones:
  - el informe y los dos links del visualizador están en
    `premios/goat-2026-12-26.md`;
  - contra la v3.11.1 solo cambia la fórmula.
- **v3.11.3:**
  - salieron de sus equipos ideales Mastrángelo (1977) y Alonso y Reinaldi
    (1978), por jugar menos de la mitad de los partidos del año;
  - entraron Arico (COL, 1977), Berta (NOB, 1978) y Baru (RAC, 1978);
  - Francescoli queda en 1985, porque 1985 es una temporada de lockout
    ("sinMitad" en `premios/decisiones-usuario.json`);
  - el Salón de la Fama, recalculado con 1998: 133 lugares y 136 miembros
    (entraron 10 y salieron 8). Otra vez en pausa.

## Para tener presente

- **Premios de 1931 a 1998:** cerrados. Los 204 quintetos cumplen las
  reglas, con mis excepciones de `premios/decisiones-usuario.json`.
- **Jugadores de un solo nombre de 1990-1998 (en curso):** mi lista del 26/12
  llega hasta la letra B de 1998 (`historicos/un-solo-nombre-usuario-2026-12-26.txt`).
  Ya está aplicada en el borrador v.3.11.3.1 (sin versión nueva; TRASPASO,
  bitácora del 26/12/2026 (10)). Sigo desde la C de 1998. Quedan 4 dudas:
  - la bandera de Bonnet;
  - quién es "Aciar";
  - Horacio Martín Arruabarrena;
  - las uniones Barlatay/Bartalay y Bourdier/Boudier.
- **Siguiente paso propuesto: las fichas.** A 329 premiados les falta algo
  (327 fotos y 6 dorsales).
  - La lista por premio está en
    `premios/fichas-premiados-todos-2026-12-26.md`; 172 de los 329 solo
    ganaron el All-Rookie. Arico y Baru, los que entraron con la v3.11.3,
    no tienen foto.
  - Avisame con cada lista y cada versión (`fichas-premiados.py ARCHIVO SALIDA
    --todos --por-premio`).
  - Después de las fotos: la auditoría de fotos (TRASPASO §7, 17).
- **El control de las listas de retirados del 24/12** marca 3 "sin aplicar".
  Ya están explicados, no me los vuelvas a preguntar:
  - Ríos: el College lleva la localidad, "(San Nicolás)".
  - Sorín: los dorsales salen de las formaciones; el que anoto ya no cambia
    nada.
  - Chividini: murió en 1961, como dice la segunda lista.
- **GOAT:** si cambian premios, el orden de mi top puede romperse otra vez.
  Se mira con `goat-ranking.py`; para rehacerla, `tools/argentina/goat-busqueda/`
  (LEEME, sección del 26/12).
- **Páginas:** con cada versión, se actualizan solo los `.json` de cada una,
  en los mismos links. El `index.html` de la escalera que está en la página
  no es igual al de la carpeta: no lo pises sin mirarlo.
- **En pausa:**
  - el Salón de la Fama: no corras `salon-de-la-fama.py` sin que lo pida; el
    último recálculo fue el 26/12, con 1998 (v3.11.3);
  - los 29 retirados fuera del archivo (`retirados/en-pausa.json`);
  - los libres (mi planilla).
