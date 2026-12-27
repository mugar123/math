"""Repite la búsqueda opcional en C++17 y compara los residuos uno por uno."""
from pathlib import Path
import argparse
import lzma
import subprocess
import tempfile
from verificar import CASOS, ROOT, corte, verificar

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('k', nargs='*', type=int, help='Exponentes k para L=2^k')
opciones = parser.parse_args()
with tempfile.TemporaryDirectory() as tmp:
    binario, salida = Path(tmp)/'generar', Path(tmp)/'residuos.txt'
    subprocess.run(['g++', '-std=c++17', '-O3', '-Wall', '-Wextra', str(ROOT/'generar.cpp'),
                    '-o', str(binario)], check=True)
    for k in opciones.k or CASOS:
        if k not in CASOS:
            parser.error(f'Elige exponentes del conjunto {list(CASOS)}.')
        L = 2**k
        subprocess.run([str(binario),str(L),str(corte(L,3,4)),str(corte(L,99,100)),str(salida)],
                       check=True)
        with lzma.open(ROOT/f'residuos-{k}.txt.xz') as original:
            assert salida.read_bytes() == original.read()
        with salida.open(encoding='ascii') as f:
            verificar(k, map(int, f))
        print(f'Coincidencia exacta para k={k}.', flush=True)
