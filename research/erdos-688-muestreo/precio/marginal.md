# Muestras limpias con una misma ley de celda casi uniforme

[Condiciones M1–M3](../conjunto/limpio.md) · [Coste del área](informe.md) · [Ejemplo del coste de condicionar](condicion.md)

**29 de diciembre de 2026. Argumento de autor.** Bajo la hipótesis de cobertura crítica se puede exigir simultáneamente limpieza, un límite al coste de entropía de la muestra y una marginal de celda que no se concentre en un conjunto pequeño de sumas libres. Se usa una sola ley después de fijar el borrado. La prueba conserva la información de que cada lado inicial es una progresión de paso primo bajo.

## 1. Enunciado

Tomo las mismas hipótesis y parámetros que [M1](../conjunto/limpio.md). En particular, $`u=.369`$, $`k=\lceil2000\log n\rceil`$, $`m=\lfloor(n+1)/2\rfloor`$ y $`\mu`$ es la ley uniforme de las parejas de índices $`(x,y)`$ de la caja para las que $`s=x+y+1`$ pertenece al conjunto libre alto $`S`$. Se supone una sucesión de coberturas con $`c_n\to1/e`$. Para **cada** borrado $`Z\subseteq S`$ de masa relativa a lo sumo $`\eta=10^{-6}`$ según $`\mu`$, sea $`G`$ el evento de M1. Todas las sumas están en $`S\setminus Z`$, son distintas como enteros y tienen al menos $`k^2-k`$ residuos distintos módulo cada primo alto.

Escribo $`Q_0`$ para la ley uniforme de la muestra de $`2k`$ índices. Entonces existe una ley $`Q`$ soportada en $`G`$, invariante bajo permutaciones de filas y de columnas, con

```math
 \frac{D(Q\Vert Q_0)}{k\log n}
 \le d_0+\frac{180}{179}(\beta-d_0+.002)+o(1)
 =.73889630\ldots+o(1), \tag{P1}
```

donde $`d_0=2/e`$ y $`\beta=2(u-1/e)/(1+\log u)`$. Además para **toda función de parejas** $`0\le f\le1`$,

```math
 E_Q f(X_i,Y_j)\le
 \frac{180}{179}\,E_\mu\left[f(x,y)1_{x+y+1\notin Z}\right]+o(1)
 \qquad(1\le i,j\le k). \tag{P2}
```

El error es uniforme en la función y en el borrado. Si la masa relativa borrada tiende a cero, la cota de (P1) se reduce a $`\beta+o(1)`$ y la ley de cualquier celda dista $`o(1)`$ de $`\mu`$ en variación total.

Como $`D(Q\Vert Q_0)\ge-\log Q_0(G)`$, se obtiene en particular $`Q_0(G)\ge n^{-.73890k}`$ para $`n`$ grande. El interés de (P2) es que permite cobrar un precio adicional después de ver la ley elegida, sin buscar otro rectángulo ni cambiar de distribución.

## 2. Seleccionar columnas y conservar una ley objetivo

Sean $`R=A\times B`$ los rectángulos de las clases bajas de [B, §1](../../erdos-688-revision-estrategia/b/informe.md), elegidos con probabilidad proporcional a su área. Dentro del rectángulo se toman $`x,y`$ uniformes e independientes. Llamo $`\mathbb P`$ a esta ley con etiqueta. Su marginal de parejas dista $`o(1)`$ de $`\mu`$ porque el grado bajo domina la máscara libre y el exceso total es $`o(n)`$. Además

```math
 d_R=\frac{\log(m^2/|R|)}{\log n}\ge d_0-o(1),
 \qquad E_{\mathbb P}d_R=\beta+o(1)
```

por [la cuenta de áreas](informe.md). Dado $`R,y`$, sea $`r_y`$ la fracción de $`x\in A`$ con $`x+y+1\notin S\setminus Z`$. Se sobreentiende su dependencia en $`R`$. Entonces $`z=E_{\mathbb P}r_y\le\eta+o(1)`$.

Fijo $`t=.00018`$. Se aceptan las parejas de $`\mathbb P`$ tales que $`r_y\le t`$ y $`x+y+1\in S\setminus Z`$. Sea $`M`$ la probabilidad de aceptación y $`\theta`$ la distribución de parejas condicionada a aceptar. La pérdida de masa satisface

```math
 1-M=E_{\mathbb P}\big[1_{r_y\gt t}+r_y1_{r_y\le t}\big]
 \le z/t,\qquad M\ge179/180-o(1). \tag{P3}
```

Por tanto $`\theta`$ cumple (P2) en lugar de la ley de celda. La etiqueta de una pareja aceptada mantiene el rectángulo original. Bajo esa ley de etiquetas y parejas,

```math
 E_{\rm aceptada}\left[d_R-2000\log(1-r_y)\right]
 \le d_0+\frac{\beta-d_0+2000z}{M}+o(1). \tag{P4}
```

Para el área se usa el límite inferior sobre los descartes. Para el segundo término se usa $`-(1-r_y)\log(1-r_y)\le r_y`$ en las columnas conservadas. Si $`z=o(1)`$, entonces $`M\to1`$ y la derecha vale $`\beta+o(1)`$.

## 3. Una función de prueba en una caja de columnas

Sea $`f(x,y)\in[0,1]`$ arbitraria. Se construye de momento una ley dependiente de ella. Para cada columna conservada de cada $`R`$, llamo $`s_y`$ a la media de $`f(x,y)`$ en las filas aceptadas de esa columna. Parto esas columnas según $`r_y`$ y $`s_y`$ en intervalos de ancho $`1/\log n`$. Se descartan los grupos $`B'\subseteq B`$ de tamaño menor que $`|B|/(\log n)^4`$. Como hay $`O((\log n)^2)`$ grupos por rectángulo, la masa aceptada descartada es $`o(1)`$ uniformemente en $`f`$. El coste de (P4) está acotado, de modo que el promedio renormalizado cambia en $`o(1)`$.

Fijado un grupo restante, sea $`r_* =\max_{y\in B'}r_y\le t`$. Se sortean filas independientes uniformes en $`A`$. Una columna $`y\in B'`$ es válida si todas sus sumas caen en $`S\setminus Z`$ y

```math
 \frac1k\sum_{i=1}^k f(X_i,y)
 \ge s_y-(\log n)^{-1/4}.
```

Para cada $`y`$ fijo, la probabilidad de la condición sobre las sumas es $`(1-r_y)^k`$. Condicionadas a ella, las filas siguen siendo independientes, uniformes en las filas aceptadas de esa columna. Se puede aplicar Hoeffding **después** de condicionar. Si $`v=v(X)`$ es la proporción de columnas válidas dentro de $`B'`$, se obtiene

```math
 E_X v\ge(1-o(1))(1-r_*)^k,
 \qquad -2000\log(1-r_*)\le -2000\log(1-t)\lt .361. \tag{P5}
```

Se necesita una cota por residuos algo más fina que la unión cuadrática en la primera prueba de M1. Para las progresiones $`A,B`$, de paso bajo $`p`$ y tamaños $`\gg n^{.631}`$, toda clase de un primo alto tiene probabilidad a lo sumo $`1/q+1/|A|`$ o $`1/q+1/|B|`$, respectivamente, por invertibilidad de $`p`$. Ambas son $`O(n^{-.369})`$.

Se descartan filas repetidas, diferencias ordenadas no nulas repetidas y dos pares no ordenados diferentes de filas congruentes para un mismo primo alto. El coste es $`O(k^4 n^{-.369})`$ por [el argumento de M3](../conjunto/limpio.md). En detalle, las igualdades enteras fijan una coordenada y una diferencia no nula del primer par fija a lo sumo dos primos altos. Para cada uno queda en el segundo par una nueva coordenada restringida a una sola clase. También se quita $`v\lt n^{-.365}`$. El coste conjunto en la esperanza de (P5) es despreciable.

En las filas conservadas se eligen columnas independientes uniformes en el conjunto válido. Toda clase de un primo alto tiene ahora probabilidad

```math
 \ll n^{-.369} (\log n)^4 n^{.365}=n^{-.004+o(1)}.
```

Por ello con probabilidad $`1-o(1)`$ se cumplen todas las condiciones de M1, como en M3. Para explicitar el control, una igualdad entera entre sumas de dos columnas fija una columna. Cada congruencia no trivial entre dos sumas distintas como enteros fija a lo sumo dos primos altos. En dos congruencias que usan distintos pares no ordenados de columnas, la segunda restringe una columna nueva a un residuo. Si coinciden los pares de columnas, se orientan igual y se restan los lados de filas. Una diferencia no nula vuelve a fijar a lo sumo dos primos, y la diferencia nula corresponde a la misma colisión o a un único par de columnas repetido en las filas. Los primos que ya dividen una diferencia de filas son a lo sumo $`2k^2`$ y en ellos se descarta cualquier nueva colisión con columnas distintas. La unión de estas excepciones cuesta a lo sumo $`k^{O(1)} n^{-.004+o(1)}=o(1)`$. Los pares repetidos a lo largo de un lado hacen perder a lo sumo $`k`$ residuos por primo.

Al volver a la caja inicial se paga el área de $`A\times B'`$ y se eleva $`v`$ a la potencia $`k`$. Aplicando Jensen con $`v`$ anulado en los descartes, el evento construido tiene probabilidad bajo $`Q_0`$ al menos

```math
 (1-o(1))\left(\frac{|A||B'|}{m^2}\right)^k
 \left((1-o(1))(1-r_*)^k\right)^k.
```

La uniforme condicionada a este evento es una ley de muestras limpias cuyo coste de divergencia dividido por $`k\log n`$ es a lo sumo $`d_R-2000\log(1-r_*)+o(1)`$. Difiere en $`o(1)`$ del coste medio de (P4) dentro del grupo. En cada muestra de ese evento, la media de $`f`$ en las $`k^2`$ celdas es al menos la media aceptada del grupo menos $`o(1)`$, por el ancho del intervalo de los $`s_y`$.

## 4. Una ley para todas las pruebas

Se mezclan las leyes de cada grupo en proporción a sus masas **aceptadas**, renormalizando tras los descartes. Por convexidad de la divergencia y (P4), la ley $`Q_f`$ tiene coste a lo sumo la derecha de (P4) más $`o(1)`$. Para la ley de una celda elegida uniformemente, denotada $`\overline Q_f`$, se cumple

```math
 E_{\overline Q_f}f\ge E_\theta f-o(1).
```

Todos los errores anteriores son uniformes en $`f`$. Hay por tanto un conjunto convexo compacto común de leyes de muestras limpias con la cota de coste indicada, y para cada $`f`$ una ley en él que cumple la desigualdad. El minimax para la forma bilineal $`E_\theta f-E_{\overline Q}f`$ y el cubo de funciones $`0\le f\le1`$ da una sola ley con $`\|\theta-\overline Q\|_{\rm TV}=o(1)`$. Se puede aplicar el minimax finito tomando las leyes testigo de una red finita en norma uniforme con malla que tienda a cero. La mezcla de esas leyes conserva la cota de divergencia. Simetrizar las filas y columnas no altera la ley media y hace iguales todas las leyes de celda. Esto prueba (P1) y (P2).

**Alcance.** La ley se obtiene bajo la hipótesis crítica. El argumento mejora la condición necesaria M1 y muestra qué restricciones adicionales conservar al atacar una cota superior. La prueba no demuestra que esa ley sea imposible. Al perder la difusión de cada lado módulo todos los primos altos, el [modelo de condicionamiento](condicion.md) muestra que el paso de (P5) a una muestra limpia puede fallar.
