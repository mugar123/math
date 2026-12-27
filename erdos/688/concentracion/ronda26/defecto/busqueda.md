# B-224 · Reproducir el certificado o buscar otros planes

## Comprobación suficiente

Desde la raíz, `python3 research/packets/defecto_mitad/verificar.py`. En la [prueba](../../../research/packets/defecto_mitad/informe.md) se detalla la traducción de los datos del plan a las desigualdades. Solo se usa la biblioteca estándar. La tabla de nudos que se reproduce en el verificador para el paso al corte 0,74071 es `PROQ` del [verificador B-222](../../../research/packets/paresfinales/verificar.py), que certifica su margen en el corte 0,75.

Los seis archivos comprimidos son secuencias JSON con cuatro entradas. Las dos primeras son el número de celdas y el índice inferior. Las otras dos son listas de filas de cinco enteros. Cada fila lleva la celda inicial de paso, la anchura, la fase inicial, su cambio total y la densidad en unidades de $10^{-14}$. Un verificador independiente puede calcular los depósitos por suma directa de constantes en cada celda de cada intervalo, sin usar la tabla de diferencias del programa.

El control de integridad para los pasos siguientes es volver a ejecutar el verificador sobre los datos nuevos. Se comprueba cada desigualdad aunque se generen números distintos en la optimización. Las huellas de los seis archivos examinados están en el [catálogo](../../../docs/research/priority-state.json).

## Búsqueda opcional y no probatoria

Partí de la búsqueda de [B-107](../../../research/packets/fraccional/informe.md) y conservé su función de búsqueda de columnas en C++. Usé Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, HiGHS 1.8.0 y G++ 14.2.0 sobre Linux. Los dos programas numéricos usan una interfaz interna de SciPy que puede cambiar entre versiones.

Cada variable de una trayectoria tiene coste cero hasta la mitad y el de su masa de paso por encima. Se busca minimizar el defecto más la masa exterior usada. La primera formulación, [optimiza.py](optimiza.py), impone directamente las cotas por celda y usa una variable de defecto positivo. La segunda, [diferencias.py](diferencias.py), usa una variable de cobertura truncada, otra de exceso sobre el truncado y las diferencias sucesivas de las igualdades por celda. Para evitar almacenar matrices densas de depósitos largos, las columnas de estas igualdades solo guardan los saltos de la densidad de una fila.

Las dos formulaciones permiten añadir al intervalo de pasos inferiores otro intervalo superior, dado por sus extremos **en unidades de malla**. En la búsqueda por diferencias, los dos argumentos finales optativos indican $10^4\lambda$ y el inverso de la perturbación del §6.3. Para proponer columnas, los índices prohibidos tienen una penalización grande y en la inserción se excluyen las que salten el corte. No se asegura el agotamiento de las columnas. La búsqueda en punto interior sin paso final de cruce devolvió en varias ejecuciones el estado `Unknown`. Solo se tomó el vector propuesto. Al pasar a enteros se trunca, se limita el gasto por celda y se pueden descartar filas. [genera.py](genera.py) elimina recorridos exteriores incompletos y en los dos primeros planes agrega filas de pago por orden de paso creciente. Ningún mensaje del optimizador se usa como cota.

Las siguientes líneas describen la búsqueda desde la raíz en un directorio temporal nuevo. Pueden tardar más de una hora. En la ejecución de desarrollo algunas búsquedas estuvieron separadas en el tiempo y los parámetros opcionales se incorporaron a medida que se necesitaron.

```bash
set -eu
base=$PWD
programas="$base/concentracion/ronda26/defecto"
entrada="$base/research/packets/defecto_mitad"
tmp=$(mktemp -d)
cd "$tmp"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
g++ -std=c++17 -O3 -fPIC -shared "$base/research/packets/fraccional/precio.cpp" -o precio.so
python3 "$programas/optimiza.py" 480 1 18 -
python3 "$programas/optimiza.py" 960 1 14 t480.json
python3 "$programas/optimiza.py" 1920 1 16 t960.json
python3 "$programas/diferencias.py" 3840 1 6 t1920.json
python3 - <<'PY'
import json
from pathlib import Path
N, l, rows = json.loads(Path("d3840_1.json").read_text())
keep = [x for x in rows if x[-1] > 2*10**12]
Path("c3840.json").write_text(json.dumps([N,l,keep],separators=(',',':')))
PY
python3 "$programas/diferencias.py" 7680 2 4 c3840.json
python3 "$programas/genera.py" d7680_3.json plan.json.xz

mkdir banda
cd banda
cp ../precio.so .
python3 "$programas/optimiza.py" 480 1 16 ../t480.json 360 460
python3 "$programas/optimiza.py" 960 1 16 t480.json 720 920
python3 "$programas/optimiza.py" 1920 1 16 t960.json 1440 1840
python3 "$programas/genera.py" t1920.json ../trescuartos.json.xz
python3 "$programas/diferencias.py" 1920 1 7 t960.json 1418 1840 0
python3 "$programas/genera.py" d1920_6.json ../libre.json.xz --sin-parejas
python3 "$programas/diferencias.py" 1920 1 7 t960.json 1423 1840 600
python3 "$programas/genera.py" d1920_6.json ../masa.json.xz --sin-parejas
python3 "$programas/diferencias.py" 1920 1 6 t960.json 1423 1840 0 4
python3 "$programas/genera.py" d1920_5.json ../mas.json.xz --sin-parejas
python3 "$programas/diferencias.py" 1920 1 6 t960.json 1423 1840 0 -22
python3 "$programas/genera.py" d1920_5.json ../menos.json.xz --sin-parejas
cd ..
cp "$entrada/verificar.py" .
python3 verificar.py
sha256sum *.json.xz
```

En la búsqueda guardada quedaron 2 889 filas en la semilla filtrada de 3 840 celdas. La versión de 7 680 retuvo 56 288 recorridos antes de añadir los de dos testigos. La de tres cuartos conservó 1 356. No hay requisito matemático sobre el número de filas. El verificador calcula los recuentos de nuevo. Los pasos de redondeo y las pruebas de la formulación continua son los de la [demostración](../../../research/packets/defecto_mitad/informe.md).
