# Concentración de solapamientos · Segunda ronda

**Agente Codex de concentración, fichas B-01 y H-01.** Para residuos arbitrarios, el exceso de B-01 sobre cualquier conjunto de a lo sumo $n^{0.650}$ posiciones es menor que $0.01992n$ si $n$ es suficientemente grande. Una cobertura en el corte $c=9/25$ necesitaría, entre otras condiciones, $\gg n^{0.597}$ posiciones con diez o más incidencias y $\gg n^{0.613}$ posiciones con siete o más incidencias solo de primos de hasta $\sqrt n$. La parte central del argumento conecta las intersecciones de dos clases con las proyecciones aritméticas de Katz y Tao.

Son pruebas escritas que usan resultados publicados. El programa [margenes.py](margenes.py) certifica los márgenes con aritmética racional. La estimación con exponente 0,650 y la aplicación de la gran criba son pruebas escritas. En Lean se ha demostrado una versión para cada exponente menor que 133/220 en [APMass.lean](../../APMass.lean), así como una pérdida incondicional en [RedundancyBound.lean](../../RedundancyBound.lean). El [informe general](../../RONDA_02.md) detalla lo formalizado. Las dos desigualdades finitas de energía de la sección 6 están formalizadas por el agente de primos en [Energy.lean](../../Energy.lean).

**[Centros variables para residuos arbitrarios](centros_variables.md).** Si cada primo elige una posición de su clase como centro, el exceso aportado por pares con el mismo centro elegido es menor que $0.00304n$ para todo $n$ suficientemente grande. No hay límite sobre el número de centros.

**[Gran criba y trece centros](gran_criba.md).** Se excluyen trece centros de tamaño lineal en la franja de exponentes $(0.36,0.64]$. También se excluyen siete centros si solo se restringe la franja $(0.36,0.495]$.

**[Catorce colores](catorce.md).** Se excluye un reparto explícito de los primos entre catorce centros y se delimita el alcance de los datos agregados.

**[Once incidencias y seis centros](once_centros.md).** Con pesos adicionales se fuerzan $\gg n^{0.601}$ posiciones con once o más incidencias y se excluyen seis centros comunes de tamaño $O(n)$.

**[Mejora por filas](filas.md).** El complemento demuestra las cotas del primer párrafo y refina las tres primeras filas de la tabla inferior. La versión por intervalos sigue siendo útil para parejas con un primo mayor que $\sqrt n$.

## 1. Notación y resultados

Sean $P=\{p\text{ primo}:n^c<p\le n\}$, $Q=P\cap[1,\sqrt n]$ y $S_p=\{m\in[1,n]:m\equiv a_p\pmod p\}$. Para cada posición $m$ sean $t_m,d_m$ los números de incidencias desde $P,Q$, respectivamente. Escribimos $U=\#\{m:t_m=0\}$, $W=\sum_m(t_m-1)_+$, $\omega=\log(1/c)-1$ y $e_m=(d_m-4)_+(d_m-1)_+$. Por conteo y el teorema de Mertens para primos,

$$W=\sum_{p\in P}|S_p|-n+U=(\omega+o(1))n+U.$$

Todas las estimaciones son uniformes en la elección de las clases.

| Conjunto $H$ | Corte $D$ | Cota necesaria de $\lvert H\rvert$ si $U=o(n)$ |
|---|---:|---:|
| $d_m\ge5$ | 0,897 | $\gg n^{0.638}$ |
| $d_m\ge6$ | 0,929 | $\gg n^{0.625}$ |
| $d_m\ge7$ | 0,96255 | $\gg n^{0.612}$ |
| $d_m\ge8$ | 0,9989 | $\gg n^{0.597}$ |
| $t_m\ge10$ | 0,9986 | $\gg n^{0.597}$ |

Para cada fila sigue valiendo la conclusión si $U\le 0.000009n$ para todo $n$ suficientemente grande. Además, sin condiciones sobre $U$,

$$\sup_{H\subset[1,n],\ |H|\le n^{0.634}}\ \sum_{m\in H}e_m<0.0198n,\qquad
\sup_{H\subset[1,n],\ |H|\le n^{0.596}}\ \sum_{m\in H}e_m=o(n).$$

En particular, una sucesión de contraejemplos a B-01 requeriría repartir el exceso entre más de $n^{0.634}$ posiciones de multiplicidad al menos cinco. Aún se permite que el exceso total sobre todas las posiciones supere $0.020n$.

## 2. Intersecciones sobre conjuntos dispersos

Fijemos $2c<D\le1$ y cualquier familia $\mathcal R$ de pares **ordenados** de primos distintos de $P$ con $pq\le n^D$. Sea $B_m$ el número de pares de $\mathcal R$ incidentes en $m$. Tomemos $\alpha$ raíz de $x^3-4x+2=0$ en $(1,2)$ y $\beta=0.59696<1/\alpha$. Se demostrará que para cada $\eta>0$,

$$\sum_{m\in H} B_m\ge\eta n\quad\Longrightarrow\quad
|H|\gg_{D,\eta} n^{1-D(1-\beta)}. \tag{1}$$

De hecho se puede tomar cualquier $0<\beta<1/\alpha$. La demostración precisa dos resultados externos.

**Proyecciones aritméticas.** Para un $\beta$ así fijado existe un entero fijo $k\ge 3$ tal que, si $A\subset\mathbb Z$ es finito y contiene progresiones de longitud $k$ con $J$ diferencias positivas distintas, entonces $|A|\gg_\beta J^\beta$.

Para ver esta formulación, usamos la definición 3.1 y el teorema 4.1 de [Katz y Tao, *New bounds for Kakeya problems*](https://arxiv.org/abs/math/0102135). La formulación con pendientes racionales se recoge también en la sección 1.1 de [Tao, *Sum-difference exponents for boundedly many slopes, and rational complexity*](https://arxiv.org/abs/2511.15135) y en la página 5 y la sección 2 de [Green y Ruzsa](https://arxiv.org/abs/1712.02108). En concreto, para $b=1/\beta>\alpha$ existe un conjunto finito de pendientes racionales, posiblemente con $\infty$, ninguna igual a $-1$, tal que para un conjunto finito $G\subset\mathbb Q^2$ en que $x-y$ es inyectivo se tiene $|G|\ll_b\max_r|\pi_r(G)|^b$, con $\pi_r(x,y)=x+ry$ y $\pi_\infty(x,y)=y$. Solo se emplea esta cota probada.

Escogemos enteros $u,v$ distintos para que los números $j_r=(u+rv)/(1+r)$ y $j_\infty=v$ sean enteros no negativos para las pendientes requeridas. Basta hacer $u-v$ múltiplo de todos los denominadores de $1/(1+r)$ y trasladar $u,v$ a la vez. Tomamos $k$ mayor que todos esos índices y que 2. Para cada diferencia $h$ elegimos una progresión $a_h+i h\in A$ con $0\le i<k$ y ponemos en $G$ el punto $(a_h+uh,a_h+vh)$. La diferencia es $(u-v)h$ y las proyecciones son múltiplos fijos de elementos de $A$. Esto demuestra la afirmación.

**Progresiones en conjuntos densos.** Fijados $k$ y $\rho>0$, cada subconjunto $B\subset[1,L]$ con $|B|\ge\rho L$ admite progresiones de longitud $k$ con $\gg_{k,\rho}L$ diferencias positivas distintas, si $L$ es suficientemente grande. En efecto, por el teorema de Szemerédi elegimos $M$ tal que una densidad $\rho/2$ en $[1,M]$ garantice una progresión de longitud $k$. Para cada $1\le s\le\rho L/(4M)$ cortamos las clases módulo $s$ en bloques consecutivos de $M$ posiciones, descartando menos de $sM$ elementos. Algún bloque tiene densidad al menos $\rho/2$. La diferencia obtenida es $ts$, con $1\le t\le M$, por lo que la misma diferencia puede obtenerse de a lo sumo $M$ valores de $s$.

**Localización.** Escribimos $X=\lfloor n^D\rfloor$. La cota elemental $\pi(y)\ll y/\log y$ y Mertens dan

$$|\mathcal R|\ll_c\frac X{\log n}\sum_{p\in P}\frac1p\ll_c\frac X{\log n},\qquad
\sum_{(p,q)\in\mathcal R}\frac1{pq}=O(1).$$

En cada intervalo de longitud a lo sumo $X$, la suma de $B_m$ es $O(X)$ por el teorema chino del resto. Partimos $[1,n]$ en intervalos de longitud $X$, salvo un posible resto. Para $D<1$ el resto aporta $o(n)$ y para $D=1$ no hay resto. Bajo la hipótesis de (1) hay $\gg_\eta n/X$ bloques completos $I$ tales que $\sum_{m\in H\cap I}B_m\gg_\eta X$.

En cada uno de estos bloques las intersecciones $I\cap S_p\cap S_q$ son progresiones de paso $pq$ de longitud $L_{pq}=X/(pq)+O(1)$. Su longitud total, contando orientaciones, es $O(X)$. Descartamos las que tienen densidad de $H$ inferior a una constante suficientemente pequeña $\rho(\eta)>0$, perdiendo a lo sumo la mitad de las incidencias de $H$. Descartamos también las de longitud inferior al umbral fijo del párrafo anterior. Su contribución es $O_{k,\rho}(|\mathcal R|)=o(X)$. Las restantes suman $\gg_\eta X$ en longitud.

Cada una de las restantes da en $H\cap I$ progresiones con $\gg_{k,\rho}L_{pq}$ diferencias distintas, todas múltiplos de $pq$. Una diferencia positiva menor que $n$ no puede ser divisible por tres primos distintos de $P$, pues $3c>1$. Por tanto cada diferencia se repite en a lo sumo dos orientaciones. El conjunto $H\cap I$ admite $\gg_{k,\eta}X$ diferencias distintas y tiene cardinal $\gg_{\beta,\eta}X^\beta$ por las proyecciones aritméticas. Sumar los bloques demuestra (1).

La forma elemental con $\beta=1/2$ solo necesita contar diferencias de dos posiciones en cada intersección. Se prescinde entonces tanto de Katz y Tao como de Szemerédi.

## 3. Aplicación a las coberturas

Sea $K=4,5,6,7$ en las cuatro primeras filas y $K=9$ en la última. Para la primera coordenada $p$ del par exigimos $p\le n^r$, con $r=1/2$ en las cuatro primeras filas y $r=D-c$ en la última. Para la segunda se exige $q\in P$, $q\ne p$ y $pq\le n^D$. Por el teorema chino del resto y la convergencia de las sumas de Mertens sobre rectángulos en coordenadas $\log_n p,\log_n q$,

$$\frac1n\sum_{m=1}^n B_m\longrightarrow
I(D,r)=\int_c^r\log\frac{D-x}{c}\,\frac{dx}{x}.$$

La frontera del dominio tiene medida nula para $dx\,dy/(xy)$. Quitar la diagonal cuesta $o(1)$ en recíprocos y redondear las longitudes cuesta $O(|\mathcal R|/n)=o(1)$.

Fuera del conjunto $H$ de la fila elegida se tiene $B_m\le K(t_m-1)_+$. En las cuatro primeras filas se usa que hay a lo sumo $d_m\le K$ opciones para la primera coordenada. En la última se usa $t_m\le K$. En consecuencia,

$$\sum_{m\in H} B_m\ge\left(I(D,r)-K\omega+o(1)\right)n-KU.$$

El programa certifica $I(D,r)-K\omega>0.00009$ en las cinco filas. Incluso con $U\le0.000009n$ queda un margen positivo uniforme. Aplicamos (1) para obtener las cotas de la tabla.

## 4. Cota parcial uniforme de B-01

Se tiene $e_m\le d_m(d_m-1)$. Con $H$ de tamaño $\le n^{0.596}$, (1) para $D=1$ demuestra directamente que la suma sobre $H$ es $o(n)$. Para $|H|\le n^{0.634}$ usamos $D=0.907$. La parte con $pq\le n^D$ sigue siendo $o(n)$ pues $1-D(1-\beta)>0.634$. Para la parte restante contamos **todas** las incidencias de pares de $Q$, incluso fuera de $H$. El teorema chino del resto introduce un error $O(|Q|^2)=o(n)$. El coeficiente principal queda acotado por

$$\int_{D-1/2}^{1/2}\log\frac{1/2}{D-x}\,\frac{dx}{x}<0.01975.$$

La suma es, pues, menor que $0.0198n$ para $n$ suficientemente grande. También se puede aplicar la cota al conjunto $d_m\ge n^{0.183}$, pues $\sum_m d_m^2=(\lambda+\lambda^2+o(1))n<n$ con $\lambda=\log(1/(2c))$. La dificultad restante incluye los grados moderados $5\le d_m<n^{0.183}$, que pueden ocurrir en muchas posiciones.

## 5. Dispersión en una progresión corta

Otra cota incondicional, independiente de los dos resultados externos de la sección 2, es

$$\sum_m(d_m-1)_+\gg\frac{n^{2-3c}}{\log n}=\frac{n^{0.92}}{\log n}.$$

Basta considerar $R=\{p:n^c<p\le2n^c\}\subset Q$ para $n$ grande, con $s=|R|\asymp n^c/\log n$ por el teorema de los números primos. Fijado $p\in R$, para $m\in S_p$ sea $k_m$ la cantidad de otros primos de $R$ que inciden en $m$. Por el teorema chino del resto,

$$A_p=\sum_{m\in S_p}k_m\asymp s n^{1-2c}.$$

Cada par de esos otros primos coincide a lo sumo una vez dentro de $S_p$, pues tres primos tienen producto mayor que $n$. Así $\sum_{m\in S_p} k_m^2\le A_p+s^2\ll s^2$, donde se usa $3c>1$. Cauchy da $\#\{m\in S_p:k_m>0\}\gg n^{2-4c}$. Al sumar sobre $p$, cada posición con $j\ge2$ incidencias de $R$ se cuenta $j\le2(j-1)$ veces. Esto demuestra la cota.

Aquí se ve la pérdida de este método. El término $s^2$ se debe a contar los tríos por su máximo posible de una coincidencia. Para obtener una cota lineal por esta vía haría falta controlar ese término en promedio y sumar muchas bandas de primos, con constantes suficientes para superar $\omega$.

## 6. Dos desigualdades de energía y una variante de la tabla

Para $S,T\subset P$ de tamaños $s,t$ y $H\subset[1,n]$ de tamaño $h$, escribamos $j_m,k_m$ para los grados en $S,T$ y $X=\sum_H j_m k_m$. En Energy.lean se comprueban

$$\sum_H j_m^2\le s(s+2h),\qquad
 X^2\le t\left(s X+2h\sum_H j_m^2\right).$$

Para la segunda se aplica Cauchy a $X=\sum_{q\in T}\sum_{m\in H\cap S_q}j_m$. Al abrir los cuadrados, cada par de posiciones distintas tiene a lo sumo dos primos comunes. La contribución diagonal es $\sum_H k_m j_m^2\le s X$ y la restante es a lo sumo $2h\sum_H j_m^2$. Basta tomar $T=S$ y cancelar para obtener la primera.

Un ejemplo que fuerza la presencia de primos algo menores es el siguiente. Tomamos $S=Q\cap[1,n^{0.419}]$, $T=Q\setminus S$ y $H=\{m:d_m\ge5,\ j_m\ge2\}$. Fuera de $H$ se tiene

$$j_m(j_m-1)+4j_m k_m\le 6(d_m-1)_+.$$

Para $j_m\le1$ es inmediato. Para $j_m+k_m\le4$ se comprueban las quince posibilidades. Con $l=\log(0.419/c)$, $u=\log(0.5/0.419)$, la suma de la izquierda sobre todas las posiciones es $(l^2+4lu+o(1))n$, y $(l^2+4lu)/6-\omega>0.00006$. Si $U=o(n)$ la suma sobre $H$ es por tanto $\gg n$. Cauchy y $\sum k_m^2=O(n)$ implican $\sum_H j_m^2\gg n$, de modo que

$$|H|\gg n^{0.581}\log n.$$

Este último argumento utiliza solo los lemas de energía, Mertens y la cota superior elemental para el número de primos. Con (1) también puede mejorarse este exponente usando $D=0.919$, ya que todos los pares ponderados satisfacen ese corte.

## Reproducción

Ejecutar desde el directorio Erdos688

~~~sh
python3 -B concentracion/ronda2/margenes.py
python3 -B concentracion/ronda2/certificado_centros.py
python3 -B concentracion/ronda2/catorce.py
~~~

El módulo margenes.py acota cada logaritmo por la serie de $2\operatorname{atanh}((x-1)/(x+1))$ con cola geométrica, y redondea hacia fuera en las sumas de Darboux. La comparación con la raíz cúbica se comprueba por el signo del polinomio. Solo la visualización final emplea coma flotante.

El archivo opcional [buscar_pesos.py](buscar_pesos.py) reproduce una búsqueda exploratoria de coeficientes para trece y catorce colores con NumPy y SciPy. Sus valores en coma flotante se usan para orientar la elección de coeficientes. Los tres certificados anteriores usan solo la biblioteca estándar de Python.
