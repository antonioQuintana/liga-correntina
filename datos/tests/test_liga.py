from pathlib import Path

import liga
from liga import cargar, goles_por_fecha


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_calcula_estadisticas_y_puntos(tmp_path: Path) -> None:
    ruta = tmp_path / "partidos.csv"
    ruta.write_text(
        "fecha,local,visitante,goles_local,goles_visitante\n"
        "1,camba-cua,mandiyu,2,0\n"
        "2,mandiyu,camba-cua,1,1\n"
        "3,mandiyu,camba-cua,0,3\n",
        encoding="utf-8",
    )

    tabla = liga.posiciones(cargar(ruta))

    assert tabla == [
        ("camba-cua", 3, 2, 1, 0, 6, 1, 5, 7),
        ("mandiyu", 3, 0, 1, 2, 1, 6, -5, 1),
    ]


def test_ca2_ordena_por_puntos_diferencia_goles_y_nombre(tmp_path: Path) -> None:
    ruta = tmp_path / "partidos.csv"
    ruta.write_text(
        "fecha,local,visitante,goles_local,goles_visitante\n"
        "1,sportivo,curupay,3,0\n1,mandiyu,river,2,1\n"
        "1,boca-unidos,boca,1,0\n1,alvear,camba-cua,1,0\n",
        encoding="utf-8",
    )
    tabla = liga.posiciones(cargar(ruta))
    assert tabla == [
        ("sportivo", 1, 1, 0, 0, 3, 0, 3, 3),
        ("mandiyu", 1, 1, 0, 0, 2, 1, 1, 3),
        ("alvear", 1, 1, 0, 0, 1, 0, 1, 3),
        ("boca-unidos", 1, 1, 0, 0, 1, 0, 1, 3),
        ("river", 1, 0, 0, 1, 1, 2, -1, 0),
        ("boca", 1, 0, 0, 1, 0, 1, -1, 0),
        ("camba-cua", 1, 0, 0, 1, 0, 1, -1, 0),
        ("curupay", 1, 0, 0, 1, 0, 3, -3, 0),
    ]


def test_ca3_ignora_partidos_con_goles_nulos(tmp_path: Path) -> None:
    ruta = tmp_path / "partidos.csv"
    ruta.write_text(
        "fecha,local,visitante,goles_local,goles_visitante\n"
        "1,camba-cua,river,2,1\n"
        "2,camba-cua,river,,\n"
        "3,river,camba-cua,4,\n"
        "4,camba-cua,river,,5\n",
        encoding="utf-8",
    )

    tabla = liga.posiciones(cargar(ruta))

    assert tabla == [
        ("camba-cua", 1, 1, 0, 0, 2, 1, 1, 3),
        ("river", 1, 0, 0, 1, 1, 2, -1, 0),
    ]


def test_ca4_incluye_equipos_sin_partidos_jugados_en_cero(tmp_path: Path) -> None:
    ruta = tmp_path / "partidos.csv"
    ruta.write_text(
        "fecha,local,visitante,goles_local,goles_visitante\n"
        "1,camba-cua,river,1,0\n"
        "1,sportivo,alvear,,\n",
        encoding="utf-8",
    )

    tabla = liga.posiciones(cargar(ruta))

    assert tabla == [
        ("camba-cua", 1, 1, 0, 0, 1, 0, 1, 3),
        ("alvear", 0, 0, 0, 0, 0, 0, 0, 0),
        ("sportivo", 0, 0, 0, 0, 0, 0, 0, 0),
        ("river", 1, 0, 0, 1, 0, 1, -1, 0),
    ]
