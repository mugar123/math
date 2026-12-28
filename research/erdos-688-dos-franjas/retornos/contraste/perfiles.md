# Recuentos exactos que admiten cobertura abstracta cerca de 1/e

Codex D, 28 de diciembre de 2026. Argumento de investigación motivado por [el ejemplo de los cuatro cuartos de Martini](README.md#3-qué-se-pierde-al-contar-intersecciones). Usamos el [cálculo de energía de C](../c/informe.md) y conservamos todos los primos hasta $`n`$. Se pierde la obligación de colocar la misma etiqueta en una progresión aritmética. **No se ha encontrado un contraejemplo para clases auténticas.**

## 1. Enunciado

Para $`n`$ suficientemente grande poner

```math
 \eta=(\log n)^{-1/3},\qquad c=1/e-\sqrt\eta,\qquad
 Y=n^{1+\eta},\qquad \mathcal P=\{p\text{ primo}:n^c\lt p\le n\}.
```

Partimos $`[1,n]`$ en un intervalo central $`J`$ de longitud $`\lceil n^{2/3}\rceil`$, con los dos lados de longitudes que difieren a lo sumo en uno, y en $`\lfloor n^{\eta/4}\rfloor`$ intervalos de tamaños casi iguales a cada lado. Estos últimos se llaman celdas y tienen longitudes $`B\ge n^{1-\eta/2}`$.

Una tabla tiene un conjunto de etiquetas de $`\mathcal P`$ en cada entero. Es auténtica si cada etiqueta ocupa exactamente una clase de su primo. Se registra el conjunto completo de cada sitio de $`J`$. En cada celda se registra, para todo conjunto no vacío de etiquetas de producto hasta $`Y`$, cuántos sitios contienen ese conjunto. Denotamos el registro conjunto por perfil.

**Proposición.** Hay un perfil de una tabla auténtica con estas propiedades simultáneas.

1. Toda tabla auténtica con ese perfil deja al menos
   $`\big(\tfrac12\log^2(e/2)-o(1)\big)n>0.047n`$ sitios sin cubrir.
2. Una tabla abstracta con el mismo perfil cubre los $`n`$ sitios. Su exceso total de incidencias es $`o(n)`$. Ninguna terna de etiquetas ni ninguna pareja de producto mayor que $`n`$ se repite en dos sitios.
3. En esa misma tabla abstracta la [energía de las dos franjas](../../README.md) cumple $`Q>1.438V`$ para cualquier escala inicial fija y $`n`$ suficientemente grande. Se ordenan los sitios de una etiqueta $`r`$ por su posición física y se usan sus índices en ese orden, como en [el enunciado de C](../c/informe.md). No se conservan los retornos de C.

La proposición descarta que basten las restricciones de la **tabla abstracta**. Los datos del intervalo central permiten deducir exactamente las clases de muchos primos si se utiliza la condición de progresión. De hecho así probaremos el primer punto. El resultado no descarta toda prueba que lea perfiles.

## 2. La tabla de referencia

Dar a todos los primos la clase $`-2`$. Cada sitio tiene a lo sumo dos etiquetas porque $`n^{3c}>n+2`$. Para cada hueco de $`J`$ cambiar la clase de un primo distinto mayor que $`3n/4`$ para cubrirlo. Hay suficientes por el teorema de los números primos. Su acierto original era el sitio único $`p-2`$ con una sola etiqueta. En efecto $`p-2`$ queda fuera de $`J`$ y $`p`$ no tiene otro divisor primo. El nuevo acierto es único por su posición central. Así $`J`$ queda cubierto y las cuentas de parejas no cambian.

Cualquier tabla auténtica con el perfil debe elegir $`-2`$ para todo $`p\in\mathcal P`$ con $`p\le\sqrt n`$, pues cada uno tiene un acierto en $`J`$. Los pares de estos primos coinciden en sitios distintos entre pares y no hay grados tres entre ellos. Por tanto el exceso de la tabla auténtica es al menos

```math
 \sum_{n^c\lt p\lt q\le\sqrt n}
 \left(\frac{n}{pq}+O(1)\right)
 = \left(\frac12\log^2(e/2)+o(1)\right)n.
```

En efecto $`\pi(\sqrt n)^2=o(n)`$ y la suma de recíprocos de cuadrados es $`o(1)`$. El número total de incidencias de cualquier tabla con el perfil es $`n\log(1/c)+O(n/\log n)=n+o(n)`$ por Mertens y la cuenta por primo. Los huecos son el exceso más $`n`$ menos ese número. Esto prueba el primer punto y la afirmación de exceso del segundo si hay cobertura.

## 3. Qué parejas hay que conservar

Trabajamos primero en una celda $`I`$ de longitud $`B`$ y usamos estimaciones uniformes. Escribimos

```math
 L=\mathcal P\cap(1,n^{1/2-\eta}],\qquad
 G=\mathcal P\cap(n^{1/2+\eta},n^{1-c-2\eta}],\qquad
 S=\sum_{p\in L}1/p\to\log(e/2).
```

Queremos agrupar todas las parejas posibles de dos primos de $`L`$ y las de $`p\in L,q\in G`$ con $`pq\le n^{1-\eta}`$. Llamaremos a estas dos familias juntas las parejas elegidas. Su recuento individual de referencia es $`B/(pq)+O(1)`$, con término principal al menos $`n^{\eta/2}`$. Para los demás pares la referencia puede tener aciertos solo si $`pq\le n+2`$. No hay ternas prescritas por $`Y`$ pues $`3c>1+\eta`$.

Usamos dos estimaciones uniformes.

- El número de incidencias de la referencia en $`I`$ es $`B(\log(1/c)+O(\eta))`$. Para primos hasta $`n^{1-\eta}`$ se usa Mertens con error $`O(1/\log n)`$ y el error total de los redondeos es $`O(n^{1-\eta})`$. Para los mayores, escribir $`x+2=k p`$, $`k\le2n^\eta`$. Para cada $`k`$ hay $`O(B/(k\log n))`$ primos en ese intervalo por Brun–Titchmarsh para módulo uno. Su longitud es $`B/k\ge n^{0.9}`$ eventualmente. El coste total es $`O(\eta B)`$. Las clases cambiadas en el centro solo quitan aciertos fuera de él.
- Hay $`O(\eta B)`$ apariciones de parejas no elegidas. Para $`n^{1-\eta}\lt pq\le n+2`$, ordenar $`p\lt q`$ y escribir $`x+2=kpq`$, $`k\le2n^\eta`$. Ahora la longitud al sumar en $`q`$ es $`B/(kp)\gg n^{1/2-3\eta/2}`$. La misma cota para primos en intervalos y $`\sum_{n^c\lt p\le\sqrt{n+2}}1/p=O(1)`$ dan el resultado. Si $`pq\le n^{1-\eta}`$ y el par no es elegido, una de las etiquetas está en $`(n^{1/2-\eta},n^{1/2+\eta}]`$ o en $`(n^{1-c-2\eta},n^{1-c-\eta}]`$. La masa recíproca allí es $`O(\eta)`$ y cada una de esas incidencias participa como máximo en una pareja de la referencia. Los redondeos suman $`o(\eta B)`$.

La forma usada de Brun–Titchmarsh es $`\pi(x+y)-\pi(x)\ll y/\log y`$ para $`y\ge2`$, uniforme en el inicio. En las aplicaciones se pueden redondear los extremos ampliando la longitud en dos unidades.

## 4. Grupos de primos

Escribimos $`a=\sum_{p\in P}1/p`$, $`b=\sum_{r\in R}1/r`$. Sea $`D`$ la menor potencia de dos al menos $`1/\eta`$ y

```math
 l=\lfloor SD/b\rfloor,\qquad
 Z_I=\left\lfloor\frac{(1-\eta)B S^2}{l(l-1)}\right\rfloor.
```

En cada celda sorteamos $`Z_I`$ grupos independientes, con independencia también entre celdas. Un grupo empieza con $`l`$ elecciones independientes de $`L`$ de ley $`1/(Sp)`$. Se registra la presencia de cada etiqueta. Al final eliminaremos los grupos que repitan etiqueta entre las elecciones.

Para cada $`q\in G`$ poner $`F_q=S^{-1}\sum_{p\in L,\ pq\le n^{1-\eta}}1/p`$. Si las $`l`$ elecciones cumplen $`pq\le n^{1-\eta}`$, añadir $`q`$ con probabilidad

```math
 \lambda_q=\frac{l-1}{S q F_q^{l-1}},
```

y en caso contrario no añadirlo. Los sorteos adicionales son independientes dadas las elecciones de $`L`$. Como $`n^{1-\eta}/q\ge n^{c+\eta}`$, Mertens da $`F_q\gg\eta`$ uniformemente y $`\lambda_q\le n^{o(\eta)}/q\lt1`$. Aquí usamos $`l=O(1/\eta)`$ y $`\eta^{-1}\log(1/\eta)=o(\eta\log n)`$.

Para cada pareja elegida el número medio de grupos que la contienen es

```math
 (1-\eta+o(\eta))B/(pq).
```

En efecto, para dos etiquetas distintas de $`L`$ la cuenta con multiplicidad por grupo tiene media $`l(l-1)/(S^2pq)`$. Para una de cada familia se cuenta cada aparición de $`p`$ junto a $`q`$. La media por grupo es
$`l F_q^{l-1}\lambda_q/(Sp)=l(l-1)/(S^2pq)`$.
Pasar a indicadores cuesta error relativo $`O(l/(n^c\eta))`$. Condicionada en las plazas que dan la aparición elegida, cada otra plaza tiene probabilidad $`O(1/(n^c\eta))`$ de repetir una etiqueta prescrita, incluso con la restricción del producto. El redondeo de $`Z_I`$ también tiene error relativo $`o(\eta)`$.

Por Chernoff, simultáneamente en todas las celdas y las parejas elegidas, el número de grupos que la contienen queda entre $`(1-2\eta)B/(pq)`$ y $`(1-\eta/2)B/(pq)`$ con probabilidad tendente a uno. El error individual es $`\le2\exp(-C\eta^2 n^{\eta/2})`$ con $`C>0`$ absoluto. La cota superior es menor que el recuento de referencia, incluso con su redondeo. La suma de los términos principales sobre parejas elegidas es $`O(B)`$.

## 5. Conservar la unicidad

Con probabilidad tendente a uno todos los grupos tienen tamaño $`\le K=\exp(\sqrt{\log n})=n^{o(\eta)}`$. En efecto la media condicional de altas añadidas es a lo sumo $`\sum_q\lambda_q\le\exp(O(l\log(1/\eta)))=o(K)`$. Chernoff y una unión sobre menos de $`n`$ grupos bastan.

Borrar los grupos que repitan una etiqueta baja. Borrar además ambos grupos de cualquier pareja de grupos distintos que compartan tres etiquetas o dos etiquetas de $`G`$, también si están en celdas diferentes. La probabilidad de contener un conjunto fijado de dos o tres etiquetas es a lo sumo $`n^{o(\eta)}`$ dividido por el producto de las etiquetas, por unión sobre las plazas bajas y el tope condicional de las altas. Usando independencia entre grupos, las esperanzas de los tres números de conflictos son a lo sumo

```math
 n^{1-c+o(\eta)},\quad
 n^{2+o(\eta)}\left(\sum_{p>n^c}p^{-2}\right)^3,\quad
 n^{2+o(\eta)}\left(\sum_{q>n^{1/2+\eta}}q^{-2}\right)^2.
```

El primero usa la cota $`O(l^2/n^c)`$ por grupo. En total dan $`O(n^{1-2\eta+o(\eta)})`$ porque $`3c`$ tiende a una constante mayor que uno. Por Markov se borran a lo sumo $`n^{1-\eta}`$ grupos con probabilidad tendente a uno. La pérdida de parejas elegidas en **cada** celda es a lo sumo $`K^2 n^{1-\eta}=o(\eta B)`$. Las únicas parejas nuevas no elegidas dentro de un grupo son las de $`G`$ entre sí. Su producto excede $`Y`$ y son únicas globalmente.

## 6. Reponer los recuentos exactos y cubrir

En cada celda conservamos un sitio por grupo superviviente. Para cada aparición prescrita de una pareja que falte ponemos un sitio con esa pareja sola. Se necesitan $`O(\eta B)`$ de estos sitios por los apartados 3 a 5. Completamos con sitios de una etiqueta para igualar las cuentas individuales. Siempre alcanzan los cupos. En efecto, cada aparición de una etiqueta en un grupo consume al menos una pareja elegida incidente en ella. En la tabla de referencia todas las parejas incidentes en una etiqueta ocupaban sitios distintos. Al reponer las parejas faltantes queda como máximo su grado inicial y hay lugar en su cuenta individual.

Estos sitios provisionales aún no se han situado en el intervalo. En un grupo cada etiqueta incide en al menos $`l-1`$ parejas elegidas. Por tanto el número de incidencias agrupadas es $`O(B/l)`$ y el exceso de todos los sitios provisionales es $`O(B/l+\eta B)=O(\eta B)`$. Así su número es

```math
 B(\log(1/c)+O(\eta))
   =B(1+e\sqrt\eta+O(\eta))>B.
```

Para reducir el número a $`B`$, combinar dos sitios individuales en una pareja, tantas veces como sea necesario. Tomar una etiqueta de $`(n^{.75},n^{.80}]`$ y la otra de $`(n^{.82},n^{.85}]`$. Ninguna aparece en grupos, parejas prescritas ni en cambios de clase. En cada intervalo de primos hay $`\gg B`$ incidencias de la celda por Mertens. Solo se usan $`o(B)`$. Para una etiqueta del primero evitar todos sus socios anteriores, también los de otras celdas. Son a lo sumo $`O(n^{.25})`$ y juntos tienen a lo sumo $`O(n^{.25+.18})=o(B)`$ incidencias disponibles. Así se mantiene la unicidad. Las parejas nuevas tienen producto superior a $`Y`$.

Esto da todos los sitios de la celda, con libertad de permutarlos. En $`J`$ mantenemos la referencia. Las parejas prescritas de producto mayor que $`n`$ solo podían proceder de $`n+1,n+2`$ en $`x+2`$ y no se repiten. Se han probado los dos primeros puntos.

## 7. Las dos franjas en los grupos

Para $`n`$ grande las dos franjas $`P,R`$ están en $`L`$. En cada fila de $`r\in R`$ de cada celda marcamos las posiciones de los grupos supervivientes que lo contienen. La longitud de esa parte de la fila es $`M_{Ir}=B/r+O(1)`$. Llamemos $`d`$ al número de etiquetas de $`P`$ en un sitio y escribamos $`m_0=aD/b`$, $`\rho=b/D`$. Queremos comparar las anotaciones $`d`$ con $`m_0`$ en las marcas y cero en los demás sitios.

Antes de borrar, el número de grupos que contienen $`r`$ tiene media

```math
 Z_I(1-(1-1/(Sr))^l)=(1+o(1))M_{Ir}\rho .
```

Por Chernoff estos números tienen el mismo equivalente uniformemente con probabilidad tendente a uno, pues la media es al menos $`n^{.6}`$ eventualmente. Usaremos ese número de marcas en cada fila parcial volviendo a marcar posiciones arbitrarias hasta reponer **la cantidad** eliminada. Hay sitio porque $`\rho\to0`$. Solo cambia la comparación, la tabla ya no se toca. El coste en norma uno de las reposiciones es $`O(m_0 K n^{1-\eta})=o(n)`$.

La media del error absoluto en los grupos supervivientes sumado sobre todas las filas es $`O(n/\sqrt l)`$. Para verlo, mayorarlo en cada grupo previo por la suma sobre sus plazas ocupadas por $`R`$ de la diferencia absoluta entre $`m_0`$ y el número de plazas ocupadas por $`P`$, incluyendo posibles repeticiones. Es una mayorante porque en los supervivientes no hay repeticiones. Dada la pertenencia de una plaza a $`R`$, esa cuenta tiene ley binomial de parámetros $`l-1,a/S`$, con media $`m_0+O(1)`$ y desviación $`O(\sqrt l)`$. Hay $`l`$ plazas por grupo y $`O(n/l^2)`$ grupos. Por Markov podemos imponer error $`o(n)`$ a la vez que las condiciones anteriores, por ejemplo usando el límite $`n/l^{1/4}`$.

Las parejas sueltas aportan $`O(\eta n)`$ visitas y el centro $`J`$ aporta $`O(n^{2/3})`$. Se obtiene error total $`o(n)=o(V)`$ pues el perfil fuerza $`V=(ab+o(1))n`$ por el recuento en $`x+2`$. El cálculo de variación del [apartado 5 de C](../c/informe.md) acota el coste en energía por dos veces la norma uno por escala. Basta calcular dieciocho escalas en las ventanas interiores de cada celda.

## 8. Orden físico común y energía

Fijar todos los grupos y las marcas de comparación que cumplen lo anterior. En cada celda permutar uniformemente los sitios físicos. Esto induce en cada fila parcial una permutación uniforme de sus posiciones, aun cuando las permutaciones de filas distintas sean dependientes. En una ventana de $`2H`$ índices, $`H=2^jD`$, $`-5\le j\le12`$, las marcas de comparación tienen la ley de extracción sin reemplazo. Sustituirla por la ley con reemplazo cuesta $`O(H^2/M_{Ir})=o(1)`$ en la esperanza de cada sumando, ya que el sumando está acotado por $`4/e^2`$ y esa es la cota de orden para la probabilidad de repetir algún índice. En esta última ley la probabilidad de marca es $`\rho'=(1+o(1))\rho`$, uniforme.

Poner $`z=m_0/(2H)`$. Con dos mitades de cuentas binomiales independientes $`X,Y'`$, la esperanza del sumando es

```math
 \mathbb E[e^{-z(X+Y')}z^2(X-Y')^2]
 =2H z^2\rho'e^{-z}(1-\rho')
       (1-\rho'+\rho'e^{-z})^{2H-2}.
```

Es la identidad comprobada en [el control de C](../c/control.py), que se obtiene inclinando las dos leyes por $`e^{-z}`$ y usando la varianza binomial. Dividiendo por $`a`$, la expresión es $`z e^{-z}\exp(-a(1-e^{-z})/z)+o(1)\ge z e^{-z}e^{-a}+o(1)`$. Aquí $`z=(a/b)2^{-j-1}`$ y las dieciocho cotas suman más de $`1.4383`$ para $`n`$ grande por [la misma estimación racional](../c/informe.md).

Hay $`(1+o(1))bn`$ inicios considerados por escala, descontando $`O(H\#R\,n^{\eta/4})=o(n)`$ por extremos de celdas y las posiciones del intervalo central. Sumando esperanzas y aplicando el error total del apartado 7, alguna permutación física alcanza $`Q>1.438V`$. Todas las escalas consideradas pertenecen al rango de la pregunta para cada $`H_0`$ fijo y $`n`$ grande.

## 9. Límite del argumento

En la tabla auténtica de referencia las clases quedan enlazadas entre celdas. La permutación y la reagrupación de la tabla abstracta rompen ese enlace. El contraejemplo solo afecta a pruebas que pretendan usar las restricciones explícitas de la tabla en el enunciado, incluso si se añade que el perfil procede de clases auténticas. No satisface el paso físico exacto ni proporciona un límite inferior para el exponente original.
