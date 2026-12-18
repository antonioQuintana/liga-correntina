import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent.parent / "liga.py"


@pytest.mark.e2e
def test_el_script_corre_de_punta_a_punta():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    assert "Fecha 1: 10 goles" in salida.stdout


@pytest.mark.e2e
def test_hu1_imprime_tabla_de_posiciones_ordenada() -> None:
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)
    esperado = (
        "boca-unidos: 4 pts (PJ:2 PG:1 PE:1 PP:0 GF:4 GC:1 DG:3)\n"
        "sportivo: 4 pts (PJ:2 PG:1 PE:1 PP:0 GF:3 GC:1 DG:2)\n"
        "camba-cua: 4 pts (PJ:2 PG:1 PE:1 PP:0 GF:4 GC:3 DG:1)\n"
        "mandiyu: 4 pts (PJ:2 PG:1 PE:1 PP:0 GF:2 GC:1 DG:1)\n"
        "alvear: 3 pts (PJ:2 PG:1 PE:0 PP:1 GF:1 GC:3 DG:-2)\n"
        "boca: 2 pts (PJ:2 PG:0 PE:2 PP:0 GF:3 GC:3 DG:0)\n"
        "river: 0 pts (PJ:2 PG:0 PE:0 PP:2 GF:1 GC:3 DG:-2)\n"
        "curupay: 0 pts (PJ:2 PG:0 PE:0 PP:2 GF:0 GC:3 DG:-3)"
    )

    assert esperado in salida.stdout
