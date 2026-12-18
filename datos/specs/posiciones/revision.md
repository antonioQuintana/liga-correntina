# Revisión: `datos` — Tabla de posiciones

- **Historias de usuario:** `HU-1` **cumplida**; probada por `test_hu1_imprime_tabla_de_posiciones_ordenada` (`@pytest.mark.e2e`) en `datos/tests/test_e2e.py`.
- **Criterios de aceptación:** todos **cumplidos** en `datos/tests/test_liga.py` — `CA-1`: `test_ca1_calcula_estadisticas_y_puntos`; `CA-2`: `test_ca2_ordena_por_puntos_diferencia_goles_y_nombre`; `CA-3`: `test_ca3_ignora_partidos_con_goles_nulos`; `CA-4`: `test_ca4_incluye_equipos_sin_partidos_jugados_en_cero`.
- **Estándares (`docs/estandares/general.md` y `docs/estandares/datos.md`):** **cumplidos** — dominio en español sin tildes/ñ en identificadores, límites en regla (funciones ≤ 20 líneas, consulta SQL de 32/40 líneas, archivos ≤ 150/200 líneas), CTE `WITH ... AS` en MAYÚSCULA con una cláusula por línea, alias `AS` explícitos y manejo explícito de `NULL` en `datos/sql/posiciones.sql`, constante `CONSULTA_POSICIONES`, type hints explícitos (`sqlite3.Connection`, `-> list[tuple]`) y docstring de una línea en `datos/liga.py`, tests AAA sin `if`/`for` y sin dependencias nuevas.
- **T3 (prueba humana) marcada antes de E2E:** **cumplida** — marcada `[x]` en `tasks.md` antes de escribir el E2E (`T4`).
- **Tareas de `tasks.md`:** todas (`T1` a `T5`) están marcadas `[x]` y coinciden con lo hecho (`spec.md` en estado `implementada` y `datos/README.md` actualizado).
- **Casos borde sin test:** CSV vacío (solo encabezado → `[]`), empate `0-0` (diferenciando `"0"` de vacío `NULL` en `cargar`), y equipo sin partidos jugados presente en múltiples filas `NULL` o con carga parcial.
- **Código que existe solo para que un test pase:** ninguno.
- **Cambios fuera del alcance de la spec:** ninguno (no se modificó `data/partidos.csv`, `goles_por_fecha` ni otros módulos).
