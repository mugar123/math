# B-222 · Parámetros de la exploración

Para repetir la búsqueda aproximada desde la carpeta de esta exploración basta con NumPy y SciPy. El [verificador](../../../research/packets/paresfinales/verificar.py) usa solo la biblioteca estándar y contiene la tabla final.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 buscar.py /tmp/b222a.json mallaA.json 720 225 11000 0 .5 1 1 1
python3 buscar.py /tmp/b222b.json mallaB.json 570 158 8100 0 .5 .75 1 1
```

En la salida los valores aproximados de la función minimizada fueron −0,03728803 y −0,00357612. La función incluye una aproximación del término de cola. Las soluciones pueden cambiar con las versiones y tolerancias numéricas. No se utilizan en ninguna desigualdad de la prueba.

Al pasar a la comprobación exacta se redondean abscisas a enteros con escala 100 000 y alturas con escala 10 000 000. Se quitan los nudos interiores a la meseta de altura uno. En A se mantienen solo las abscisas múltiplos de 500 y las cuatro 200, 400, 600, 800. En B se aplica además el filtro que elimina las abscisas estrictamente comprendidas entre 3500 y 17000 y las de valor 19000, 49000, 49500. Las tablas finales se vuelven a analizar desde cero. El máximo de la zona gratuita y el de las progresiones completas se calculan independientemente del código del optimizador.
