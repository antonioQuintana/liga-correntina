# Plan: Tabla de posiciones

**Módulo:** `datos`
**Spec:** `spec.md`

## Archivo de código
- `datos/liga.py` y `datos/sql/posiciones.sql` (el estándar de `datos/` exige separar la consulta en `sql/`).

## Enfoque
- Crear `datos/sql/posiciones.sql` con una CTE (`WITH apariciones AS`) que unifique con `UNION ALL` las apariciones de cada equipo como local y visitante.
- Agregar por `equipo` contabilizando solo filas donde ambos goles sean `IS NOT NULL` para que equipos sin partidos jugados queden con `0` en cada columna.
- Ordenar por `pts DESC, dg DESC, gf DESC, equipo ASC`.
- Exponer `posiciones(base: sqlite3.Connection) -> list[tuple]` en `datos/liga.py` delegando en `consultar` e imprimir la tabla en `__main__`.

## Estándares que aplican
- `general.md`: dominio en español sin tildes/ñ, funciones <= 20 líneas, constantes sin textos mágicos, tests `CA-N` sin `if`/`for`.
- `datos.md`: SQL en MAYÚSCULA con una cláusula por línea, alias `AS` explícitos, CTE `WITH ... AS`, <= 40 líneas, type hints `sqlite3.Connection` y `-> list[tuple]`, docstring de una línea.

## Riesgos y casos borde
- Carga parcial (un solo gol `NULL`): validar ambos goles `IS NOT NULL` al sumar goles y puntos.
- Equipos con 0 partidos jugados: no filtrar en el `WHERE` de la CTE para no excluirlos del `GROUP BY`.
- Triple empate en puntos, `dg` y `gf`: desempate determinístico por `equipo ASC`.
