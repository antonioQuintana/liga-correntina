WITH apariciones AS (
    SELECT
        local AS equipo,
        goles_local AS gf,
        goles_visitante AS gc
    FROM partidos
    UNION ALL
    SELECT
        visitante AS equipo,
        goles_visitante AS gf,
        goles_local AS gc
    FROM partidos
)
SELECT
    equipo AS equipo,
    SUM(CASE WHEN gf IS NOT NULL AND gc IS NOT NULL THEN 1 ELSE 0 END) AS pj,
    SUM(CASE WHEN gf IS NOT NULL AND gc IS NOT NULL AND gf > gc THEN 1 ELSE 0 END) AS pg,
    SUM(CASE WHEN gf IS NOT NULL AND gc IS NOT NULL AND gf = gc THEN 1 ELSE 0 END) AS pe,
    SUM(CASE WHEN gf IS NOT NULL AND gc IS NOT NULL AND gf < gc THEN 1 ELSE 0 END) AS pp,
    SUM(CASE WHEN gf IS NOT NULL AND gc IS NOT NULL THEN gf ELSE 0 END) AS gf,
    SUM(CASE WHEN gf IS NOT NULL AND gc IS NOT NULL THEN gc ELSE 0 END) AS gc,
    SUM(CASE WHEN gf IS NOT NULL AND gc IS NOT NULL THEN gf - gc ELSE 0 END) AS dg,
    SUM(
        CASE
            WHEN gf IS NOT NULL AND gc IS NOT NULL AND gf > gc THEN 3
            WHEN gf IS NOT NULL AND gc IS NOT NULL AND gf = gc THEN 1
            ELSE 0
        END
    ) AS pts
FROM apariciones
GROUP BY equipo
ORDER BY pts DESC, dg DESC, gf DESC, equipo ASC;
