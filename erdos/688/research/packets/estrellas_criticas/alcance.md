# B-192 · Qué rigidez sería obligatoria si la pérdida tendiera a cero

26 de diciembre de 2026. Acepto el [argumento escrito](informe.md) con las precisiones del [dictamen independiente](../../reviews/criticas/informe.md) §§1–9. Se cotejaron las huellas, la [prueba del autor](verificar.py), su recibo y el [control independiente](../../reviews/criticas/control.py). Los modos normal y optimizado reproducen los controles positivos y las falsaciones. Las ampliaciones de §10 del dictamen quedan separadas.

## Qué se recupera

Sean $1/e<u<v<1/2$ y $4u\ge1+v$, $\tau=(1-v)/2$, $\beta=n^{-\tau}$, $s=\log(v/u)$. Se fija una elección de clases por tamaño antes del muestreo. Si la pérdida normalizada tiende a cero, al retener primos con probabilidad independiente $\beta$ se pueden conseguir las condiciones simultáneas de §1.2 con la probabilidad allí indicada. Se permiten una parte activa y una traslación común, con las exclusiones de §5.2. La masa recíproca descartada es $o(\beta)$. Se retienen $(\kappa s^2/3+o(1))n\beta^3$ registros de tres aciertos. Para cada centro activo, casi todas las elecciones de cuatro de sus parejas determinan su clase a partir de las ocho clases exteriores. Las parejas solo se usan una vez. El máximo de registros debe respetar **una sola clase por etiqueta** en todo el conjunto.

* Si se conocen las ternas sin posiciones, para cada $\epsilon>0$ fijo bastan $n^{(3u-1)/2-(v-u)/14+\epsilon}$ etiquetas activas y sus residuos como datos iniciales. También sirve cualquier conjunto inicial de masa relativa fija positiva. Se reconstruyen las clases de todas las etiquetas activas.
* Si se desconocen las ternas, el primer filtro de §7.1 requiere $\kappa\ge1$. Para la segunda construcción de §7.2 se preselecciona el perfil mediante [B-190](../recuperacion/alcance.md). Se puede predecir su asignación en los activos con $n^{(3u-1)/2+\epsilon}$ etiquetas activas y sus residuos, recorriendo el diccionario. Se necesita el soporte para identificar cuáles son los activos. Esto no establece unicidad entre todas las soluciones compatibles con los datos iniciales.

## Precisiones

En (17b) se usan tres máscaras muestreadas. Al retirar $k$ máscaras en el paso de Jensen se conserva $\beta^k$. El ejemplo de §4 del dictamen muestra la necesidad de esta distinción. En §8.2 del informe, $75/32768$ y $75/131072$ son esperanzas del número de desplazamientos supervivientes, con multiplicidad veinte. La probabilidad de conservar la cuaterna se obtiene dividiendo por veinte. En el refuerzo de §5.1 a recorte fijo se aplica primero el resultado con error que tiende a cero al intervalo de extremo inferior $u+\lambda$ como detalla el dictamen. No se controla la masa de los primos recortados respecto de la banda inicial en esa versión.

Si el máximo admisible para cada $n$ grande fuera inferior a $(\kappa s^2/3-\delta)n\beta^3$ en una parte de las muestras de probabilidad al menos $\exp(-o(n^{u-\tau}))$, para unos márgenes fijos y $\delta>0$, se mejoraría $1/e$. La demostración del tope sigue abierta. Los ejemplos de dos soluciones del §9 del dictamen no satisfacen todas las condiciones globales de saturación.
