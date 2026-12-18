# Tabla de posiciones

**Módulo:** `datos`
**Estado:** implementada

## Problema
El módulo `datos/` solo calcula goles por fecha y no permite consultar la tabla de posiciones del torneo a partir de `data/partidos.csv`.

## Decisiones
- Puntaje estándar: `3` por victoria, `1` por empate y `0` por derrota.
- `posiciones(base)` devuelve `list[tuple]` con `(equipo, pj, pg, pe, pp, gf, gc, dg, pts)`.
- Orden y desempate: `pts DESC`, `dg DESC`, `gf DESC`, `equipo ASC`.
- Equipos presentes en el CSV sin partidos jugados aparecen con todas sus estadísticas en `0`.
- Partidos con uno o ambos goles `NULL` se ignoran como no jugados.
- `python liga.py` mantiene la salida actual de goles por fecha e imprime debajo la tabla de posiciones.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | seguidor de la liga | ver la tabla de posiciones ordenada del torneo | conocer el puntaje, estadísticas y ubicación de cada equipo |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | un conjunto de partidos jugados de local y visitante | consulto `posiciones(base)` | calcula `pj, pg, pe, pp, gf, gc, dg` y `pts` (`3/1/0`) por equipo |
| CA-2 | HU-1 | equipos empatados en puntos, diferencia de gol y goles a favor | consulto `posiciones(base)` | ordena por `pts DESC`, `dg DESC`, `gf DESC` y `equipo ASC` |
| CA-3 | HU-1 | partidos con ambos goles `NULL` o un solo gol `NULL` | consulto `posiciones(base)` | no los contabiliza como jugados ni suma sus goles o puntos |
| CA-4 | HU-1 | equipos que solo figuran en partidos sin jugar (`NULL`) | consulto `posiciones(base)` | aparecen en la tabla con `0` en todas sus estadísticas |

## Fuera de alcance
- Filtros por fecha o localía, persistencia en disco y modificación del CSV.
