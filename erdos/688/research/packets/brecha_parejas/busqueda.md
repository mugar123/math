# B-229 · Reproducir sin confiar en el optimizador

Los tres archivos comprimidos que comprueba [verificar.py](verificar.py) contienen cada uno una lista de tres entradas, el tamaño de la malla, el primer numerador y las filas. El [informe](informe.md) §5 describe la transformación de las filas en distribuciones. Se emplea exclusivamente la biblioteca estándar de Python para la comprobación.

## Búsqueda opcional

Usé el [generador de columnas](../fraccional/precio.cpp) de B-107 y los programas de [búsqueda de B-224](../../../concentracion/ronda26/defecto/busqueda.md). El objetivo lineal de B-229 permite un déficit de $b_0$ en cada celda antes de empezar a pagar, sin emplear primos por encima de la mitad. Los cálculos de desarrollo usaron Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, HiGHS 1.8.0 y G++ 14.2.0. El módulo interno de SciPy puede cambiar entre versiones.

Estos comandos, a partir de la raíz, identifican las iteraciones de las que se tomaron los datos. Se parte de la misma primera tabla de 480 que en B-224. Se usó un directorio diferente en cada búsqueda de 960. Los archivos temporales se guardan fuera del árbol de fuentes. La ejecución exacta puede depender de la máquina y la versión de las bibliotecas. El último plan usa la iteración 2 empezando la numeración en cero. También se ensayaron iteraciones posteriores sin cambiar la tabla objeto del control.

```bash
set -eu
base=$PWD
prog="$base/concentracion/ronda26/defecto"
tmp=$(mktemp -d)
cd "$tmp"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
g++ -std=c++17 -O3 -fPIC -shared "$base/research/packets/fraccional/precio.cpp" -o precio.so
python3 "$prog/optimiza.py" 480 1 18 -
for b in 19 48; do
    mkdir "n$b"
    cp precio.so t480.json "n$b/"
    cd "n$b"
    python3 "$prog/diferencias.py" 960 1 6 t480.json 960 960 "$((100*b))"
    cd ..
done
mkdir n50
cp precio.so n50/
cp n48/d960_5.json n50/semilla.json
cd n50
python3 "$prog/diferencias.py" 1920 1 7 semilla.json 1920 1920 5000
cd ..
python3 - <<'PY'
import json, lzma
from pathlib import Path
for b in (19, 48, 50):
    d = Path(f'n{b}')
    p = d / ('d1920_2.json' if b == 50 else 'd960_5.json')
    doc = json.dumps(json.loads(p.read_bytes()),separators=(',',':')).encode()
    Path(f'reserva{b}.json.xz').write_bytes(lzma.compress(doc,preset=5))
PY
cp "$base/research/packets/brecha_parejas/verificar.py" .
python3 verificar.py
```

El método numérico de punto interior sin cruce devolvió `Unknown`. Esto no certifica factibilidad u optimalidad. Se usaron exclusivamente las filas truncadas, con presupuesto máximo por celda aplicado en el guardado. El control de enteros vuelve a verificar todos los gastos, las posiciones, las velocidades, los depósitos redondeados y los tres techos. En las comparaciones de constantes se ajustó el techo de $\log 2$ de 0,693147181 a 0,69314718056 porque el primero no certificaba la octava cifra de $C$. Ninguna conclusión usa el valor en coma flotante del objetivo.
