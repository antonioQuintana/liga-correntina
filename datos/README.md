# Datos: tabla de posiciones

**Pedido:** "Quiero la tabla de posiciones del torneo."

- Datos: `data/partidos.csv` (los goles vacíos son partidos sin jugar).
- Dónde: una consulta nueva `sql/posiciones.sql` y su función en `liga.py`.
- Ejemplo a seguir: `sql/goles_por_fecha.sql` y `tests/test_liga.py`.
- E2E: en `tests/`, marcado con `@pytest.mark.e2e`.

El pedido está incompleto a propósito: descubrí qué falta decidir.

Probar a mano: `python liga.py`

## Implementación

- `sql/posiciones.sql` y `posiciones(base)` en `liga.py` calculan `(equipo, pj, pg, pe, pp, gf, gc, dg, pts)` (`3/1/0` puntos), ignorando partidos con goles `NULL` e incluyendo en `0` a equipos sin partidos jugados.
- Ordena por `pts DESC`, `dg DESC`, `gf DESC` y `equipo ASC`, y `python liga.py` imprime la tabla en consola.
- Tests: `python -m pytest -m "not e2e"` (unitarios) y `python -m pytest -m e2e` (punta a punta).
