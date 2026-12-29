# Revisión de las historias ponderadas

**29 de diciembre de 2026. Dictamen interno favorable sobre L1–L3.** Revisé el [informe de la ley ponderada](../ley/informe.md), SHA-256 `d5a223d8a68e9d467085dea9709e0f1d7132d8612d1a0f02401c5af16611a628`, y la [formulación D2](../../erdos-688-revision-estrategia/d/informe.md), SHA-256 `682f886b8e25499fc39a8007a575f4d5d6bca710dfd78f34fbda6ab15e5fd89a`. La revisión es matemática escrita. No establece D2 para tablas genuinas.

## 1. Condicionamientos y recuento en L1

* En $`s=i+1`$ el cociente de los dos momentos de D2 es exactamente $`E_{\nu_i}(m_i b_i)`$. Los $`i`$ valores de la historia son independientes al calcular el momento inicial. Después de inclinar la ley, cada eliminación de un subconjunto fijo de $`h`$ filas cancela el factor $`m_i^i`$ en L2. Al promediar primero en las filas restantes, Jensen para la potencia $`1-h/i`$ da el coste $`n^{h f_i}`$, incluso sin simetría de la matriz.
* Un subconjunto de filas con media alta de $`V`$ no exige que su producto tenga media alta. El argumento usa una cantidad lineal de filas con **sus propias** medias altas y sortea entre ellas un subconjunto mucho menor. Para cada columna fija y tras cualquier extracción parcial, la caída posible en la media es a lo sumo $`2h/(d-h)\lt10^{-6}`$. El producto de los factores vistos es no negativo. Por tanto se puede iterar el límite inferior condicional, integrar en $`\gamma_X`$ y aplicar Jensen. El subconjunto final depende de la historia, pero la unión sobre todos los subconjuntos fijos en L2 cuesta a lo sumo $`2^i`$. El término $`n^{-.006h}`$ domina ese coste con exponente cuadrático en $`\log n`$ para $`\delta\gt0`$ fijo.
* En la lista de columnas, Hoeffding permite el exponente $`-r\,10^{-12}/2`$ porque $`0\le V\lt2`$. Es suficiente aunque la constante sea pequeña. Se pide capturar todas las filas buenas de la historia, que suman a lo sumo $`i`$. Para las demás filas de la matriz basta estimar la esperanza del tamaño de la lista. Su cota es $`2m n^{-d}`$ en el nivel elegido. Con probabilidad al menos $`3/4`$ el tamaño no supera $`8m n^{-d}`$, lo que permite intersectar con la captura de probabilidad $`1-o(1)`$.
* El coste al sustituir las $`r`$ columnas de $`\gamma_X`$ por columnas uniformes se paga para cada historia. La lista se define solo por las columnas y la matriz. Por tanto, en el recuento inverso sí se puede fijar la lista mientras se sortean filas uniformes independientes. La densidad para volver a $`\nu_i`$ es a lo sumo $`n^{i(f_i-l)}`$ en el nivel. La contribución al exponente del cambio de columnas, dividida por $`i\log n`$, es a lo sumo $`(l+\xi)(a-l-\xi)/(1959D)+o(1)\le a^2/(4\cdot1959D)+o(1)`$. Los niveles son una cantidad fija una vez elegida $`\xi`$. Elegir $`\xi+\delta a\lt\varepsilon/2`$, $`2\xi\lt\varepsilon/2`$ y $`2\xi\lt a`$ deja margen en ambas colas.

## 2. Márgenes comprobados

Para la eliminación basta $`1959(x-x^2/2)\gt .806`$ con $`x=.000412`$. En el control de la lista, la derivada de $`(1+v)(1-e^{-2v})/v`$ tiene el signo indicado. Como $`e\lt2.72`$, basta el extremo $`v=1.72`$. Con $`S=\sum_{j=0}^9 3.44^j/j!`$ se tiene $`(2.72/1.72)(1-1/S)\gt1.53053`$. Para el exponente del recuento, con $`z=1.53(.005-.005^2/2)`$ se obtiene la minoración racional

```math
 -\log(1-1.53(1-e^{-.005}))-2\cdot.000414
 \ge z+z^2/2-.000828
 =\frac{874494736209}{128000000000000}\gt .00683.
```

Por sustitución directa en L1, los umbrales en $`a=.8`$ y $`a=.7506`$ son mayores que $`.7880418`$ y $`.7400730`$ respectivamente. Para inferir el fallo del momento de D2 hay que tomar $`a\lt .80`$ con margen, tal como hace el informe. La ventana tiene $`41\log n+O(1)`$ índices frente a los $`40\log n+O(1)`$ descartes admitidos. L3 resulta al condicionar en el rectángulo y aplicar Jensen. Para la implicación inversa, el límite de masa por columna $`1/(m m_i)`$ hace que el promedio de las $`\lfloor m m_i\rfloor`$ más baratas sea a lo sumo el de $`\gamma_X`$. El redondeo es relativo $`o(1)`$ porque $`L_i\gt n^{-a}`$ implica $`m m_i\gg n^{1-a}`$.

## 3. Dictamen sobre el emparejamiento

**Favorable** sobre [las marcas de la diagonal](../ley/diagonal.md), SHA-256 `0318aa2c802015cc0894e84a3bf73a59f4daef4a04f987a984ff4e21fc62dbe2`. Se mantienen la hipótesis crítica y todas las restricciones de la nota. Revisé de manera separada el denominador, la sustitución y las colisiones.

* En L5 el paso bajo es invertible para todos los primos de la franja. La gran criba en cada eje de índices da $`O(1/L+L/M)`$ por bloque. Como $`M\gg n^{.631}`$ y $`L\le n^{.40}`$, la pérdida de bloques y la división por $`b\gg1`$ permiten $`n^{-.231+o(1)}`$.
* El primer Hölder de L6 usa $`r-h`$ copias del factor común y $`h`$ factores con una fila retirada. Elevar cada uno a $`r`$ y promediar da exactamente los dos momentos de L6. La monotonía de las normas de momentos aplicada primero en un lado y después en el otro da $`A_{r,s}\le A_*^{rs/N^2}`$. El denominador de L7 es al menos $`A_*`$. Así se obtiene la cota aun si $`l`$ crece. En L8, con $`P=\prod_{j\lt k}m_{-j}`$, el producto $`P m_{-k}^{N-k+1}`$ contiene $`N`$ factores, cada uno con el mismo momento $`A_{N-1,N}`$. La división por $`Z_{N,k-1}`$ y $`1-e^{-x}\le x`$ dan precisamente el denominador $`N(N-k+1)`$.
* En L9, al retirar ambos extremos de una marca, todas las demás marcas quedan en el peso exterior. Las únicas restricciones que se mantienen sobre el par retirado son las dos indicadoras separadas. Cauchy coteja el cuadrado menor con el actual sin ese factor. El paso con los normalizadores pierde $`n^{.01}`$ y volver a sumar en $`l=0`$ cuesta en total $`n^{.03}`$ frente a $`n^{-.231+o(1)}`$. Se conserva el margen de $`O(n^{-.20})`$ incluso tras sumar sobre las marcas. El uso de $`G=U(t(X_j,Y_j))`$ en §5 del anexo es válido al sustituir solo las demás marcas. El factor restante restringido a $`d\le D`$ se domina por $`DU/b`$.
* Para la proyección sobre un número fijo de parejas, tras retirar $`l`$ parejas completas y luego $`s`$ marcas, la versión restante sigue siendo cuadrada de lado $`N-l-s`$. El número de huecos restantes no excede ese lado. La misma prueba de L7 con $`l+s`$ y la inducción normalizada dan $`n^{o(1)}`$ para $`l`$ fijo. Cada peso puntual retenido es la uniforme o bien su producto por $`d/b`$.
* En una pareja retenida hay $`O(M/q+1)`$ representantes por suma para una forma no proporcional a la suma. Para una condición solo sobre la suma, el teorema chino deja a lo sumo un índice por cada primo diferente de $`q`$ porque $`n^{.39+u}\gg M`$. El caso de rango dos en una misma pareja usa el mismo recuento, sustituyendo el máximo $`O(M)`$ de representantes de una suma por $`O(M/q+1)`$. No se necesita un límite inferior sobre los representantes en las sumas extremas. En el caso de bloques de rango uno, una contribución no proporcional a la suma se completa con otra dirección en una pareja distinta por rango total dos. Cuando todos los bloques son formas de suma, una colisión solo compara entradas diagonales. Tras excluir igualdades enteras, la primera diferencia restringe el primo a lo sumo a dos posibilidades y la segunda deja una pareja nueva. La suma sobre primos de los errores de los otros casos solo pierde un logaritmo. La estimación $`.40-2\cdot .231\lt0`$ verifica la no reutilización de etiquetas aun sumando sobre todos los primos de la franja.

## 4. Refuerzo de L4 a variación total conjunta

**Deducción adicional del revisor, pendiente de contraste separado.** Fijar antes de la muestra a lo sumo un extremo de cada pareja marcada. Sea $`V`$ la colección de esos extremos y de todas las variables sin marca. Escribo $`\pi_Q(q)=1/(bq)`$. Con la notación de la nota revisada se tiene

```math
 \left\|\mathcal L_{\widehat\sigma}(q_1,\ldots,q_k,V)
    -\pi_Q^{\otimes k}\otimes\mathcal L_\sigma(V)\right\|_{\rm TV}
 \le n^{-.1155+o(1)} . \tag{R1}
```

Así la prueba puede depender de manera arbitraria y simultánea de las etiquetas y de los extremos observados. La cota $`O(n^{-.20})`$ de L4 para pruebas separadas es mejor en el exponente.

**Prueba.** En una sustitución supóngase que se observa el extremo $`x`$ y se oculta $`y`$. Después de fijar las demás variables, el coeficiente de L5 puede ser una función $`\lambda_q(x)`$ de módulo a lo sumo uno. En índices de progresión, sea $`z'_q`$ la suma de índices prescrita, y para el factor de columnas $`g`$ se define

```math
 h_q(r)=E_s g(s)\left(1_{r+s\equiv z'_q\bmod q}-1/q\right),\qquad
 \widehat g(\theta)=E_s g(s)e^{2\pi i s\theta}.
```

Como el intervalo de índices de fila tiene longitud $`\asymp M\gg q`$, cada residuo de $`r`$ pesa a lo sumo $`2/q`$. Por Parseval en el período completo de $`h_q`$,

```math
 \|h_q\|_{2,r}^2\le\frac{2}{q^2}\sum_{j=1}^{q-1}|\widehat g(j/q)|^2 .
```

Por Cauchy primero en $`r`$ y luego en los primos del bloque, y por la misma gran criba de L5 solo en el eje de columnas,

```math
 \begin{aligned}
 \sum_{q\asymp L}|E_r f(r)\lambda_q(r) h_q(r)|
 &\le\|f\|_{2,r}
 \left(\sum_{q\asymp L}\frac{2}{q^2}\right)^{1/2}
 \left(\sum_{q\asymp L}\sum_{j=1}^{q-1}|\widehat g(j/q)|^2\right)^{1/2}
\\ &\ll (1/L+L/M)^{1/2}\|f\|_{2,r}\|g\|_{2,s}.
 \end{aligned}
```

De esta forma se obtiene la versión de L5 con $`n^{-.1155+o(1)}`$ y coeficientes dependientes de un extremo. Si se observa el otro, se intercambian los lados. Para aplicar L9 a una función conjunta, fijar también las otras etiquetas antes de la sustitución y absorber la prueba en $`\lambda_q(r)`$. Al sumar las demás etiquetas después de tomar módulos se recuperan los mismos pesos exteriores. Los factores de normalización $`Z(0,h)/Z`$ y $`Z(1,h)/Z`$ son $`n^{o(1)}`$ uniformemente, ya demostrados mediante L9 sin pruebas. Por tanto el coste total de las $`k`$ sustituciones, dividido por $`Z`$, es $`n^{-.1155+o(1)}`$. Normalizar la ley marcada usa el error menor de §4 del anexo. Tomar el supremo sobre indicadores conjuntos prueba (R1).
