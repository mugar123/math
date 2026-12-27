# Producto de los primos en coincidencias de multiplicidad intermedia

Prueba escrita de Intervalos. [alta.py](alta.py) certifica todas las desigualdades numéricas por aritmética racional. No es una prueba en Lean.

## 1. Conclusiones

Tomemos $c=9/25$, una clase por primo $n^c<p\le n$, y $U$ huecos en $[1,n]$. Para un punto $m$, escribamos $P(m)$ para los primos que aciertan allí hasta $n^{0.64}$ inclusive. Sea $E$ cualquier conjunto de esos módulos admisibles con $\sum_{p\in E}1/p\le10^{-5}$. Para todo $n$ suficientemente grande, si $U\le10^{-5}n$, existen $\gg n^{0.59696}$ puntos $m$ con las siguientes propiedades simultáneas.

* Hay un subconjunto $Z_m\subset P(m)\setminus E$ con $\prod_{p\in Z_m}p> n^{5.005}$.
* Dicho subconjunto se puede elegir con a lo sumo $n^{0.182}$ primos hasta $n^{0.45}$ y $n^{0.258}$ primos mayores.
* Se puede exigir además que el número total de aciertos en $m$ desde todos los primos admisibles sea menor que $n^{0.404}$.

En particular se excluye cualquier cobertura en la que para cada primo del tramo $n^{0.36}<p\le n^{0.64}$ fuera de $E$ la clase elegida sea una raíz de un polinomio común $F_n\in\mathbb Z[X]$ no nulo, de grado a lo sumo cinco, cuyos coeficientes tengan valor absoluto $\le n^{0.004}$. Los primos pueden elegir raíces diferentes. En realidad quedan más de $10^{-5}n$ huecos. En efecto, fuera de las cinco posibles raíces enteras, el producto anterior dividiría $F_n(m)$ y

$$0<|F_n(m)|\le6n^{5.004}<n^{5.005}.$$

También sirve cualquier polinomio entero no nulo que tenga $o(n^{0.59696})$ raíces enteras en el intervalo y que satisfaga $|F_n(m)|\le n^{5.005}$ en él. La hipótesis es una restricción aritmética. Los momentos abstractos no exigen que el producto de todos los primos incidentes divida un mismo valor no nulo de tamaño controlado. Las conclusiones no excluyen las clases arbitrarias.

## 2. Pesos de pares

Para cada primo sea $u_p=\log p/\log n$. Dividimos el tramo de exponentes en cuatro intervalos abiertos a izquierda y cerrados a derecha, numerados desde cero, por los extremos

$$0.36,\quad 0.396,\quad 0.424,\quad 0.45,\quad 0.64.$$

Usamos los pares no ordenados de primos distintos de producto $pq\le n$, salvo los de dos primos del cuarto intervalo. A cada par con exponentes $u,v$ en los intervalos $i\le j$ damos peso $w_{ij}(u,v)=(a+bu+dv)/10^5$ según la tabla. Para $i=j$ se usa el promedio de ambas orientaciones.

| $ij$ | $a$ | $b$ | $d$ |
|---|---:|---:|---:|
|00|−567153|0|817349|
|01|−252470|197416|225646|
|11|−73749|0|195220|
|02|−54463|53697|251042|
|12|23917|37113|110428|
|22|56863|0|74706|
|03|144239|−48681|216772|
|13|114881|8873|88736|
|23|77772|−16044|28240|

Todas las ponderaciones tienen módulo $\le4$. Para $j=3$ son no negativas en el rectángulo completo. Los pesos negativos en otras franjas están permitidos porque allí todos los pares tienen producto $\le n$.

Sea $B(Z)$ la suma de los pesos de los pares elegibles en un conjunto $Z$ de primos del tramo. La desigualdad puntual que utilizamos es

$$\sum_{p\in Z}u_p\le5.005\quad\Longrightarrow\quad B(Z)\le5.005(|Z|-1)_+. \tag{1}$$

Para verificarla se incorporan al lado izquierdo de la conclusión los pares de los tres primeros intervalos con el cuarto aunque su producto exceda $n$, lo que solo aumenta su valor. Para un perfil fijo de cantidades $T_i$ en cada intervalo, la suma es afín en los exponentes y la pendiente es igual para los primos de la misma franja. Arrancando en los extremos inferiores, se agota el presupuesto restante de $5.005$ por orden decreciente de pendientes positivas, sin superar los extremos superiores. Esto maximiza la suma por el intercambio elemental de dos incrementos. El programa comprueba los 1736 perfiles posibles con $|Z|\ge2$ y presupuesto suficiente para los extremos inferiores, incluyendo las fronteras. En las diagonales el intervalo se simetriza antes de maximizar. La derivación de los pesos fue por programación lineal y su validez depende solo de estas verificaciones.

## 3. Suma global

El teorema chino del resto y Mertens para primos dan

$$\frac1n\sum_m B(P(m))\longrightarrow
I=\sum_{i\le j,\ i<3}\frac{1}{1+1_{i=j}}
\iint_{u\in I_i,v\in I_j,u+v\le1}w_{ij}(u,v)\frac{du\,dv}{uv}.$$

El error de redondeo por par es $O(1)$ y se usan $O(n/\log n)$ pares por la cota de Chebyshev para $\pi(n/p)$ y Mertens. Los módulos iguales aportan $o(1)$ a la suma de pesos recíprocos. La frontera triangular es de medida nula para la medida límite, de modo que se puede aproximar mediante particiones rectangulares. Todo esto es uniforme en las clases.

El certificado da

$$31\cdot10^{-6}< I/5.005-(\log(25/9)-1)<32\cdot10^{-6}. \tag{2}$$

Para comprobar las integrales de los primeros tres intervalos basta separar las variables. En un rectángulo con $j=3$, $l<u\le r$ y $s=0.45<v\le1-u$, la integral de los monomios $1,u,v$ con medida $du\,dv/(uv)$ es, respectivamente,

$$\operatorname{Li}_2(l)-\operatorname{Li}_2(r)-\log s\log(r/l),$$
$$F(r)-F(l)-(r-l)\log s,\qquad (1-s)\log(r/l)-(r-l),$$

con $F(x)=-(1-x)\log(1-x)+(1-x)$. Se usan las series $\sum_{j\ge1}z^j/j^k$ para $k=1,2$ en $0<z<1$, con error entre 0 y $z^{90}/(1-z)$ tras el término 89.

Al suprimir $E$ se pierde en módulo a lo sumo

$$4n\left(\sum_{p\in E}1/p\right)(\log(0.64/0.36)+o(1))+o(n)\le 2.4\cdot10^{-5} n+o(n). \tag{3}$$

## 4. Recorte de los grados

En cada $m$ formamos el grafo de pares elegibles sobre $P(m)\setminus E$. Para cada primo incidente $q$ y $a=0.45,0.64$ contamos sus vecinos $p\le n^a$, con $pq\le n$. El número de incidencias de pares en que ese recuento excede $n^{b_a}$ es $o(n)$ **para los pares contados por ese recuento**, donde $b_{0.45}=0.182$, $b_{0.64}=0.258$. Explicamos el argumento para evitar confundir los dos recortes.

Usamos el lema de proyecciones y Szemerédi de la sección 2 de concentracion/ronda2/RESULTADOS.md, con $\beta=0.59696$. Recorremos la fila de $q$ en índices $1,\ldots,L_q$ con $L_q=n/q+O(1)$. Un vecino $p$ induce una clase de índices módulo $p$. Sea $X_q=\min(L_q,\lfloor n^a\rfloor)$. Por $p\le n/q$ y $p$ entero, $p\le X_q$. Separamos en bloques de entre $X_q$ y $2X_q$ índices fusionando el resto. La suma de sus longitudes sobre todas las filas es $O(n)$. En cada bloque hay $O(X_q)$ incidencias, por Mertens y la cota de $\pi(X_q)$.

Si en una sucesión los índices marcados donde el grado local excede $n^{b_a}$ acumulasen $\gg n$ incidencias del recuento considerado, habría bloques de longitud total $\gg n$ con $\gg X_q$ incidencias marcadas por bloque. Como en la referencia anterior se descartan las progresiones demasiado cortas o de densidad marcada demasiado baja. Los pasos con número de términos acotado contribuyen $O(\pi(X_q))=o(X_q)$ uniformemente, pues $X_q\gg n^{0.36}$. Por Szemerédi y su consecuencia de muchas diferencias, cada bloque bueno proporciona $\gg X_q$ diferencias distintas de progresiones de longitud fija entre los índices marcados. En efecto, las diferencias procedentes de distintos pasos primos no coinciden, porque $2X_q\le2n^{0.64}<n^{0.72}$. La desigualdad de proyecciones de Katz y Tao da $\gg X_q^\beta$ índices marcados por bloque. Sumando, se necesitarían

$$\gg n^{1-a(1-\beta)}$$

índices marcados contando las filas. Pero su número no supera $O(n^{1-b_a})$ por la suma de los recuentos, y $b_a>a(1-\beta)$ en los dos casos.

En consecuencia podemos retirar vértices completos de la manera siguiente.

1. Si el número $j$ de primos hasta $n^{0.45}$ en $P(m)\setminus E$ excede $n^{0.182}+1$, su contribución en pares pequeños es $o(n)$ en total por el recorte de $a=0.45$, puesto que esos primos forman un grafo completo. Esto por sí solo no permite borrar todas sus aristas cruzadas.
2. En la parte bipartita entre primos pequeños y mayores eliminamos los vértices de la parte mayor con más de $n^{0.182}$ vecinos y los de la parte pequeña con más de $n^{0.258}$ vecinos mayores. En el primer caso solo se pierden aristas cruzadas y se aplica $a=0.45$. En el segundo se pierden también las aristas pequeñas incidentes, pero el grado total de cada vértice suprimido supera $n^{0.258}$ y se aplica $a=0.64$. Todas las pérdidas suman $o(n)$ pares.
3. Descartamos los primos mayores aislados. Entre los primos pequeños restantes que tienen alguna arista cruzada, todos son vecinos del menor primo mayor restante porque la condición $pq\le n$ es monótona. Así hay a lo sumo $n^{0.182}$ de esos primos pequeños. Igualmente quedan a lo sumo $n^{0.258}$ primos mayores. Cuando el número inicial $j$ de pequeños excedía $n^{0.182}+1$, se eliminan todos los pequeños sin aristas cruzadas, lo que cuesta $o(n)$ por el paso 1.

Este recorte deja a lo sumo $n^{0.182}+1$ pequeños. Para obtener el límite exacto anunciado, se ejecutan los tres pasos con el exponente $0.1819$ en vez de $0.182$, lo que sigue permitido por $0.45(1-\beta)=0.181368$. Queda $n^{0.1819}+1\le n^{0.182}$ para $n$ suficientemente grande. Escribamos $Z_m$ para los vértices restantes. La suma de $B(Z_m)$ cambia en $o(n)$ por la cota absoluta de los pesos.

## 5. Conclusión

Sea $t_m$ el número total de aciertos, $W=\sum_m(t_m-1)_+$. Por capacidad, $W=(\log(25/9)-1+o(1))n+U$. La suma de (2), (3) y el recorte da

$$\sum_m B(Z_m)/5.005-W> 14\cdot10^{-6} n$$

para $n$ suficientemente grande si $U\le10^{-5}n$. Por (1), los puntos en que $\prod_{p\in Z_m}p>n^{5.005}$ acumulan $\gg n$ incidencias de pares elegibles, ya que el exceso positivo por punto es a lo sumo cuatro veces su número de pares. Los puntos con $t_m\ge n^{0.404}$ son $O(n^{0.596})$ por la suma de incidencias. Por el lema (1) de concentracion/ronda2/RESULTADOS.md con $D=1$ y $\beta=0.59696$, todos esos puntos juntos aportan $o(n)$ pares. El mismo lema en los puntos restantes exige $\gg n^{0.59696}$ posiciones, como se afirmó.

Queda abierto eliminar el presupuesto de producto. La prueba fuerza una concentración aritmética en los grados intermedios sin acotar suficientemente su contribución para residuos arbitrarios.
