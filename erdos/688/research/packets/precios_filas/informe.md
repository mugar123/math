# B-323 · Primera barrera exacta de los pesos por fila desde el 17

OpenAI Codex como orquestador, encargo precios_filas del lote 208, 27 de diciembre de 2026 UTC. Base 940b01745a414947cea11d8f5f6be816465c0a4c, copia 70a3e6216c8b665d8028212172b59d458c6e6dce, v126/14/260.

**Teorema finito.** En el orden creciente de los primos desde 17, atribuyendo cada sitio cubierto al primer primo que lo cubre y relajando los descuentos de los anteriores de forma independiente para cada primo, se cumple lo siguiente.

1. En cada $17\le n\le3930$ existe una lista de pesos no negativos que descarta una cobertura.
2. En $n=3931$ **ninguna lista** de pesos no negativos, ni siquiera asimétrica, puede hacerlo mediante esa relajación. Hay un certificado racional explícito para esta afirmación universal.
3. En el mismo tamaño, fijar el residuo del 17 antes de elegir los pesos sí basta en las 17 ramas. De aquí se deduce que **ningún tamaño de 1 a 3942 admite el 17**. El primer tamaño que lo admite, si existe, es al menos 3943.

La distinción entre 2 y 3 precisa qué exige esta forma de prueba. Ni un cambio de pesos ni contabilizar más descuentos dentro de cada fila por separado bastan para salvar el paso a 3931. En cambio, basta usar que una clase concreta es común a todas las filas. El criterio estudiado generaliza el de [B-308, §3](../testigos_once/informe.md), que a su vez amplía la estrategia de ramificar y certificar por pesos de [Balsa y Beltran](../../prior_work/parciales-27.md). Quedan fuera del resultado otros órdenes de cobro, los precios para columnas acopladas y la cota límite.

## 1. Cuánto puede cobrar cada primo

En $I=[1,b]$ fijemos un primo $p$ entre $q$ y $b$ y llamemos admisible a cualquier subconjunto $L\subseteq I$ de **una** clase de $p$ que omita al menos un residuo de cada primo anterior $t$ de $[q,p)$. No exigimos que las clases omitidas sean iguales al cambiar de $p$. Escribimos
$$
 C_p(w)=\max_{L\text{ admisible para }p}\sum_{x\in L}w_x,\qquad
 \Delta(w)=\sum_{x\in I}w_x-\sum_p C_p(w),\qquad M=\max_{x\in I} w_x.
$$
Para $w\ge0$, esta definición da exactamente la relajación por descuentos completos. Los sitios que cobra $p$ pertenecen a una clase suya y omiten todas las clases ya elegidas. Recíprocamente, para una sola fila $L$ se puede elegir en cada primo anterior un residuo omitido y conseguir que $p$ cobre al menos $L$. Pueden aparecer sitios adicionales de peso no negativo.

En una elección común, las contribuciones cobradas son disjuntas y cubren la unión. Por tanto, en $[1,b]$ hay al menos $\lceil\Delta/M\rceil$ huecos si $\Delta>0$. En $[1,n]$ con $n\ge b$ basta extender la lista de pesos por cero. Cada nuevo primo $p>b$ cobra a lo sumo $M$ porque solo puede alcanzar un sitio del intervalo inicial. Los primos anteriores no cobran más que antes en la parte con peso. Si se añaden $e$ primos, la conclusión de imposibilidad sigue siendo válida para $\Delta>eM$.

Para calcular $C_p$ se prueban los $p$ primeros sitios posibles $r=1,\ldots,p$ de una fila $r+ip$. Como $t<p$ es primo, omitir un resto módulo $t$ equivale a borrar una clase de índices $i\bmod t$. Se prueban las clases de cada $t$ recursivamente, conservando el índice original al anular pesos para no descontarlos dos veces. Si $t$ es mayor que la longitud no se pierde nada en este primo ni en los siguientes. Si una clase ya tiene pérdida cero, elegirla domina a todas las demás elecciones por la no negatividad. La suma aún viva menos la pérdida mínima obligatoria permite podar una rama que no puede superar el máximo anterior.

## 2. Hasta dónde llega la lista única

Los 17 registros de [hasta.json](hasta.json) dan $b$, el final del tramo, una lista de pares $(h,v)$, el margen $\Delta$ y el máximo $M$. Se toma
$$
 w_x=\sum_{(h,v)} v\min(h,x,b+1-x).
$$
Los primeros catorce usan el perfil de B-308 con $d=\lfloor b/16\rfloor$ y $h=\lfloor b/3\rfloor$. La tabla completa se comprueba sobre todos los primeros sitios de fila, sin suponer simetría. Las tres últimas listas usan entre siete y nueve capas. En la tabla se ve el resultado después de cada entrada de primo relevante.

| $b$ | Final | $\Delta$ | $M$ | Margen al final |
|---:|---:|---:|---:|---:|
| 17 | 70 | 76 | 6 | 4 |
| 71 | 228 | 797 | 27 | 14 |
| 229 | 592 | 5172 | 90 | 42 |
| 593 | 1200 | 20605 | 234 | 13 |
| 1201 | 1950 | 47083 | 475 | 58 |
| 1951 | 2676 | 69785 | 771 | 395 |
| 2677 | 3216 | 70245 | 1059 | 351 |
| 3217 | 3540 | 51643 | 1273 | 723 |
| 3541 | 3708 | 30554 | 1401 | 1133 |
| 3709 | 3802 | 15829 | 1467 | 1159 |
| 3803 | 3862 | 9965 | 1504 | 941 |
| 3863 | 3906 | 4974 | 1528 | 390 |
| 3907 | 3916 | 2661 | 1546 | 1115 |
| 3917 | 3918 | 499 | 1549 | 499 |
| 3919 | 3922 | 48004093 | 99999258 | 48004093 |
| 3923 | 3928 | 24723292 | 100000378 | 24723292 |
| 3929 | 3930 | 12400485 | 49999995 | 12400485 |

## 3. Certificado contra cualquier lista de pesos en 3931

Se mantiene el orden creciente y $q=17$. Con $G=10^6$ se permite para cada primo un presupuesto de $2G$ unidades. [barrera.json](barrera.json) contiene 26 377 registros $(v,p,L)$. Cada uno gasta $v$ unidades del primo $p$ en la lista admisible $L$ y otras $v$ en su reflejo $3932-L$. La reflexión conserva tanto la congruencia módulo $p$ como la omisión de restos en los primos anteriores. El centro, si está en una fila, recibe las dos contribuciones. Para probar la admisibilidad, el programa coteja los residuos omitidos para cada $t<p$ con $t\le |L|$. Si $t>|L|$ hay necesariamente una clase ausente.

Después de estos registros quedan en conjunto **272 393 624** unidades sin gastar, con presupuesto no negativo primo a primo. Al contar cuánto falta para que cada sitio reciba al menos $2G$ unidades, sin descontar excesos en otros sitios, hacen falta **272 393 410** unidades. La diferencia es 214. Cualquier primo puede gastar una unidad en cualquier sitio por separado, porque un singleton es admisible. Distribuyamos así las cantidades pendientes. Para todo $w\ge0$ el gasto total ponderado es como mínimo $2G\sum_xw_x$. Por admisibilidad no supera $2G\sum_p C_p(w)$. Por tanto $\Delta(w)\le0$ para **todos** los pesos. Incluso se pueden distribuir uniformemente entre los sitios las 214 unidades sobrantes, permitiendo fracciones, lo que da una desigualdad estricta si $w$ no es idénticamente cero.

Esta combinación no impone que las distintas filas eviten el mismo residuo de cada primo anterior. Tampoco construye una distribución sobre coberturas reales. La distinción se comprueba en el apartado siguiente.

## 4. Fijar primero el 17

Para cada resto $a$ del 17 tomamos una lista que vale cero en $x\equiv a\bmod17$. Una cobertura con esa clase tendría que pagar todo el peso usando los primos desde $q=19$. Se vuelve a aplicar el §1 con ese corte. Ahora se permite cambiar la lista al cambiar $a$. El fichero [ramas_3931.json](ramas_3931.json) guarda un representante por la involución $a\mapsto 3932-a\bmod17$, la lista completa y el margen. Todos los máximos de sitio valen 65 536, y los siguientes son los márgenes recalculados.

| Resto | Reflejo | $\Delta$ |
|---:|---:|---:|
| 0 | 5 | 8760 |
| 1 | 4 | 4715 |
| 2 | 3 | 454 |
| 6 | 16 | 5663 |
| 7 | 15 | 6286 |
| 8 | 14 | 5162 |
| 9 | 13 | 1511 |
| 10 | 12 | 2683 |
| 11 | 11 | 3385 |

Como 3931 y 3943 son primos consecutivos, la imposibilidad se mantiene hasta 3942. Para $n<17$ no hay primos desde 17. Esto concluye la demostración del teorema.

## 5. Garantías en 3727 y 3769

Se han calculado además precios especiales para dos tamaños de la búsqueda de coberturas desde el 13. En [huecos.json](huecos.json) las diez listas dan las siguientes garantías **para cualquier elección de las clases desde 17**.

* En 3727, sin ramas, $\Delta=787955>12\cdot65536$, con $M=65536$. Deben quedar al menos **13 sitios sin cubrir**.
* En 3769, fijando el 17, los representantes son $0,1,2,3,4,5,6,14,15$ y la reflexión es $a\mapsto3770-a$ módulo 17. El menor margen es $657395>10\cdot65536$ y $M=65536$ en todos los casos. Deben quedar al menos **11 sitios sin cubrir**.

Por tanto, si se logra una cobertura desde el 13, hay al menos ese número de sitios cuya única clase es la del 13. Este argumento no estima el tamaño mínimo en que existe una cobertura desde el 13.

## 6. Cómo se encontraron los datos y cómo comprobarlos

El primer ensayo fue ampliar el descuento de B-308 en el tramo del 17 y probar una familia de capas no negativas. La falta de un buen perfil en 3931 podía explicarse por restricciones artificiales de concavidad o de simetría. Para intentar refutar esa explicación se consideraron todos los perfiles sin imponer concavidad. El criterio de cierre fue obtener una barrera sin hipótesis de forma y certificar de modo independiente lo que ocurre al condicionar en el mismo tamaño.

La búsqueda resolvió primero problemas lineales con una variable por capa y las restricciones que imponían las filas extremales de cada ensayo. Después se usaron pesos individuales de sitio entre cero y uno. La función a minimizar fue $\sum_p C_p(w)-\sum_xw_x$. En cada grupo de filas activas se reemplazó el máximo por el máximo sobre combinaciones convexas penalizando la suma de cuadrados de los coeficientes. Se incorporaron más filas mediante la recurrencia del §1, se redujo la penalización y se redondeó la mejor propuesta a valores enteros. Al fijar una clase del 17 se inmovilizaron en cero sus pesos. En el caso sin fijar, una lista de candidatos se obtuvo conservando para cada primo filas de ganancia próxima a la máxima. Solo hicieron falta filas de longitud al menos dos junto a la posibilidad de aciertos simples.

Para la barrera se aplicó la reflexión. Se asignó a cada par de sitios reflejados demanda dos y al centro demanda uno. Cada fila representa la media de sí misma y su reflejo. Por primo se impuso masa de filas a lo sumo uno. El programa lineal minimizó la suma de masas de las filas más la suma de déficits de cobertura positivos en las órbitas de sitios. Se buscó un valor menor que el número de primos disponibles. Este procedimiento construyó los registros del §3 tras redondeo hacia abajo y eliminación de filas de poca masa. La verificación entera multiplica por dos y recorre los sitios originales. No usa la optimalidad del programa lineal ni depende de que se hayan conservado todas las filas candidatas.

La exploración usó NumPy, SciPy, HiGHS y C++17. Las pruebas incluidas en esta carpeta son certificados autocontenidos que se comprueban sin optimizadores. El control de Python solo usa la biblioteca estándar.

~~~sh
cd research/packets/precios_filas
python3 verificar.py
python3 -O verificar.py --self-test
python3 -O verificar.py --completo
set -o pipefail
tmp=$(mktemp -d)
g++ -std=c++17 -O3 -Wall -Wextra -Werror -pedantic control.cpp -o "$tmp/comprobar"
python3 verificar.py --emitir | "$tmp/comprobar"
~~~

* El [control de Python](verificar.py) comprueba siempre todas las filas de la barrera y los saldos sitio por sitio. También las huellas SHA-256, los extremos de las ventanas, las clases del 17 y los márgenes de los perfiles. Por defecto recalcula los máximos de los cinco perfiles pequeños. La opción --completo vuelve a calcular todos, con enumeración en los primos pequeños. Si ninguna fila tiene longitud suficiente para un descuento obligatorio se suman los pesos por clases mediante plegado binario en columnas de 32 bits. Se comprueba antes que la cota de suma en cada columna cabe en los 32 bits. El modo --self-test da código 10 tras rechazar trece alteraciones, entre ellas eliminar una fila de la barrera, aceptar una fila sin residuo omitido, alterar un máximo o quitar una rama.
* El [control C++17](control.cpp) lee listas expandidas por Python y recalcula los **16 240 máximos** enteros de las 36 listas, incluso en los primos grandes, sin el plegado binario ni atajos de simetría dentro de cada lista. Usando pesos de a lo sumo $2^{40}$ y $n\le3931$, la suma de pesos no supera $3931\cdot 2^{40}$. Aun la suma de una cota tan grosera para los menos de 600 primos cabe en 64 bits con signo. Para el teorema se requiere también el control de la barrera en Python.
* En el contraste auxiliar de las ramas de 3931 se recalcularon también los reflejos en los 17 residuos. Para la prueba basta la reflexión, que es una biyección entre las clases permitidas.

La separación se refiere a dos niveles concretos de un procedimiento de prueba. El primer entero en que falla una prueba dada puede estar muy por debajo del primero en que existe un testigo. El paso siguiente es explotar la consistencia entre las clases de diferentes filas sin enumerar un número exponencial de elecciones comunes.
