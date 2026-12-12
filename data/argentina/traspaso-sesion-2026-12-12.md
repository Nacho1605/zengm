# Mensaje de traspaso de sesión (12/12/2026)

Lo pidió el usuario al cerrar la sesión del 11-12/12: "redacta el mensaje de
traspaso de sesión porque esta ya está contaminada". Para pegar tal cual en la
sesión nueva:

---

Seguimos con el proyecto de la Liga Profesional Argentina 2026 en Basketball
GM (archivo de liga para la página oficial, fútbol simulado con el motor de
básquet, sin tocar el motor).

1. Traé la rama `liga-profesional-ar-2026-json` de GitHub (`git fetch` y
   `git merge --ff-only`): tu copia puede estar atrasada.
2. Leé `CLAUDE.md` y `data/argentina/TRASPASO.md` (el encabezado y la
   bitácora del 11 y 12/12, que está arriba de todo en §9).
3. La última versión es la **v3.7.3.0**
   (`data/argentina/BBGM_Argentina_2026_v.3.7.3.0_futbol.json`, huella
   `97db4ebcccafdd4478acaaf0a1dee4667cff9f0407c8ab83546f4f645723eefb`).
   Estamos en **modo lote**: no armes, no valides ni audites al empezar;
   confirmame la última versión en dos líneas y esperá mis listas o pedidos.
   Solo armás cuando te digo "armá".
4. Hablame en español, corto, sin jerga y de a una decisión por vez. Decime
   siempre qué verificaste y cómo. Cada mensaje termina con los cinco links
   (planilla de libres, escalera, retirados e históricos, premios por
   temporada y escudos por época: están en CLAUDE.md).

Lo último que se hizo (12/12):
- Las semillas de las llaves históricas salen de la tabla del año (los puntos
  que muestra el juego): ahora hay sorpresas y el mejor récord es siempre la
  #1.
- Semifinales de 1986 a 2025 (`tools/argentina/semifinales.py`): el mejor de
  la tabla que no llegó a la final entra siempre; donde un finalista eliminó
  de verdad a alguien ese año (playoffs de 2025, Copas de la Liga, Copa de la
  Superliga 2019...), ese cruce va con el resultado real.
- La final de 1991 es la real (ida y vuelta, penales 3-1 para Newell's).
- Subcampeón de 2019: Tigre. Los de 2021, 2023 y 2024: los campeones de la
  Copa de la Liga.
- El proyecto "Anuarios" terminó: no hay más datos de jugadores para pedirle.
  Para 1990-2025 solo hay goleadores y goles con autor de RSSSF (sin
  partidos jugados, puestos ni nacimientos).

Pendientes que tenés que tener presentes:
- Fichas: José Luis Luna (Playmaker 1968) y Pedro Catalano (Guante 1987)
  siguen sin foto ni dorsal (avisame con cada lista y versión, con
  `fichas-premiados.py`).
- En pausa: el Salón de la Fama (no correr `salon-de-la-fama.py` sin que lo
  pida), los 42 retirados fuera del archivo (`retirados/en-pausa.json`) y
  los libres (mi planilla).
- La final de 2025 (Estudiantes-Platense) sigue inventada: no hubo una real
  entre los dos campeones.
