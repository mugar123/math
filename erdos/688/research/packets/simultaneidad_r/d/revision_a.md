# D revisa A · Ciclos y recuperación de visitas

B-383. Dictamen de D, Codex, sobre la base 2b01329c7f35657ca8dfefb637ff585ea6e7baf6. Leí íntegramente [A](../a/informe.md) y su [control finito](../a/control.py), SHA-256 respectivos cf3ad4dad1335133d6ebdc7cf1400bf986b66ae5ad6c3c5085f7e103909d8b10 y 58f994c060713960494289d5b9ead552b9dcac427a6021e5e84d9821b7cb7d99. **Favorable como condición necesaria para el fallo de la cota de (D4).** El [refuerzo](refuerzo.md) tiene su propia revisión por A.

## 1. Selección de una columna común

Rehice el paso desde $M(P)=o(1)$ por [B-381 D, (D1)](../../compatibilidad_listas/d/informe.md), que controla los tres términos de pérdida usando $b/a\asymp1$. El [presupuesto de listas de B-380](../../visitas_aritmeticas/listas.md) usa un umbral de hasta $.1$ en el argumento de covarianza, por lo que incluye las listas de umbral $.05$. En la comparación cuadrática, la diagonal cuesta $o(n)$ en $d+t\ge2$ porque allí $d+t\le2(d+t-1)$. Fuera de la diagonal el producto de sumas de recíprocos con signo es cero, la corrección por los cuadrados excluidos es no positiva y los redondeos cuestan $O(n^{.986})$. La cola $t_0$ tiene segundo momento $o(n)$ por la masa recíproca de sus primos y las mismas cuentas.

En $A$ queda $d>\log n$. Se usa $s=1+(s-1)$ solo donde $s>0$ y $(s-1)^2\le s(s-1)$ allí. Por eso el coste de la parte unitaria es $o(n)/\log n$ y el otro es $o(n\sigma)$ por Cauchy. Tras el recorte, $d/m\le\log n$ en las visitas útiles, y restringir el sorteo a las listas pequeñas pierde $O(\log n/L)$ en media relativa. La varianza y Markov permiten fijar **un solo** representante de cada lista utilizada para todas las filas.

## 2. Ciclos

La inyección por sitio y $pqr>n$ aseguran que en cada vértice son distintas tanto las marcas como las etiquetas vecinas. El grado saliente de conflicto se acota por $L$ usando que los residuos de un bloque son distintos módulo cada $q$. En todo subgrafo inducido la media de los grados no dirigidos es a lo sumo $2L$. La poda de ambos lados pierde $O(N/\log^4 n)$, menor que el número de aristas tras la selección. Los prefijos y sufijos de un camino limpio siguen siendo limpios.

Con $Z=w\sqrt D$, una etiqueta de conflicto fijada cuesta $\sqrt D$ elecciones de vértice, una marca interior cuesta a lo sumo $2D$ aristas orientadas y una marca extrema a lo sumo una. Tras sumar sobre las referencias maximales basta $wD\le Z^2$ para el término interior. El margen $.6475-.6345=.013$ da la contradicción requerida para el residuo. Al emparejar se pierde a lo sumo una fracción $1/w$. La unidad disjunta es la visita $(p,r,x)$, no el entero $x$ en todo el reparto. Para la independencia formal, cada camino nuevo tiene al menos un vértice interior exclusivo con coeficiente no nulo.

Reproduje el control normal y con optimización. Se comprobaron 99 costes, el margen y tres caminos. Romper la congruencia del primo 283 activa el código 10 en ambos modos. No formalicé esta parte en Lean.

## 3. Corolario con C

Dictamen favorable también sobre [cuartetos](../a/cuartetos.md), SHA-256 9c278b28be5591eebe77a6efe80cd51cda09ccbb2a3dff282e64985d3bd061ee. Las inyecciones de cuatro sitios distintos se sortean independientemente **antes** de podar. Conocidos $p$ y su clase, tres primos dan determinante divisible por su producto, que excede $4n^{1.2495}$ eventualmente. Por [C, §6](../c/informe.md) la forma no nula en la posición omitida admite a lo sumo un divisor de $T$. La probabilidad de ambigüedad se acota por $4/U_n$. El coste de los descartes posteriores se suma sobre los índices, sin volver a presuponer independencia.

La varianza del tamaño en aristas usa la carga por etiqueta, a lo sumo $O(n^{.510})$ incluso con las copias. Para una arista y posición fijas hay a lo sumo nueve conflictos por candidato. Condicionada su presencia, diez colores bastan para usar independencia dentro de cada color. Los exponentes de $J\theta^4$ y $J\theta^3$ son $.004$ y $.033$. La poda en la muestra deja un margen $.804-.8025=.0015$ para la inducción de A. Retirar $o(\theta V)$ aristas afecta a $o(VJ\theta^4)$ cuartetos. Esto permite ciclos de hasta 32 sitios en la muestra. No se aplica el límite de 16 de D a esos mismos cuartetos.
