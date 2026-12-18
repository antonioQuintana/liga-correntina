# Tareas: Tabla de posiciones

**Módulo:** `datos`
**Plan:** `plan.md`

Marcá `[x]` al terminar cada una. Orden fijo: rojo, verde, prueba humana, E2E, cierre.
Los unitarios se escriben **antes** del código (T1). Los E2E se escriben **después** del OK de la persona (T4), nunca antes.

- [x] T1 **Rojo** (testeador): un test por criterio (CA-1 a CA-4). Correr: tienen que fallar por falta de funcionalidad.
- [x] T2 **Verde** (codeador): código mínimo en `sql/posiciones.sql` y `liga.py`. Correr: pasan los unitarios. Decir cómo probarlo a mano (menos de 5 líneas).
- [x] T3 **Prueba humana** (persona): prueba a mano (`python liga.py`) y da el OK.
- [x] T4 **E2E** (testeador): una prueba por historia (HU-1) en `tests/test_e2e.py`. Correr: pasan.
- [x] T5 **Cierre y documentación** (codeador): actualizar `datos/README.md`, pasar `spec.md` a `implementada` y resumir criterios e historias.
