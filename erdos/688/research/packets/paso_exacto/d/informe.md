# D · Tres visitas de una misma clase y todas las sumas enteras

**B-382.** Cuarta sesión del 28 de diciembre de 2026. Base 1dc9ec56ac47cdbf8aa9a9fbadc291ca94cd0088, versiones iniciales 179/16/374. Prueba escrita. Premisas aritméticas en [B-381 D, §4](../../compatibilidad_listas/d/informe.md) y [B-253, (1)](../../copias_filas/informe.md), con [lectura independiente de B-253](../../../reviews/lectura_copias/informe.md). El objetivo abierto es la cota inferior de (D4).

## 1. Resultado

En $n=5^j$ elegimos una clase por primo de $P=(n^{.368},n^{.369}]$. Tomamos $T=(n^{.490},n^{.493}]$ y $S=(n^{.4975},2n^{.4975}]$. Para cada familia la masa es la suma de sus recíprocos, respectivamente $a,b,\sigma$, con $a,b$ de límite positivo y $\sigma\asymp1/\log n$. Sea $d(x)$ el grado de $P$. Para $q\in T$ sean $L_q$ las listas del umbral $.05$ en B-381 D y
$$
 \lambda_q(x)=1_{x\bmod q\in L_q}/|L_q|,\qquad m(x)=\sum_{q\in T}\lambda_q(x)
$$
con peso cero para listas vacías. Para $r\in S$ elegimos una clase $z_r$ que minimice la suma de $d/(1+m)$ en su columna. Sus sitios en $[1,n]$ son $x_i=x_0+ir$ para $0\le i<N=N_r$, con $1\le x_0\le r$ y $N\asymp n^{.5025}$. Sean $s$ el grado de todas estas clases de $S$ y $H=n^{.185}$.

**Condición necesaria.** Si $\mathcal D_n(P)\to0$ a lo largo de una sucesión, existe $K\to\infty$ tal que, salvo $o(1)$ de la masa relativa de $S$, en cada fila de $r$ el conjunto
$$
 B=\{0\le i<N: K\le d(x_i)\le H,\ m(x_i)\ge K\}
$$
tiene $o(N)$ elementos. Sin embargo, para **todos** los enteros $u,v,w\ne0$ y $h$ arbitrario se cumple
$$
 \sum_{\substack{i,j,k\in B\\ui+vj+wk=h}} d(x_i)d(x_j)d(x_k)
   =a^3\#\{0\le i,j,k<N:ui+vj+wk=h\}+o(N^2).                       \tag{D6}
$$
El error es absoluto y uniforme, también si se eligen los coeficientes y el objetivo después de ver la fila. Si la cuenta principal es $o(N^2)$, no hay afirmación relativa. Basta que el segundo término de (D4) tienda a cero. No hay hipótesis de cobertura.

En particular, hay $(a^3/2+o(1))N^2$ progresiones ordenadas de tres visitas de alto grado, contando las elecciones de las etiquetas de $P$. Se pueden exigir tres sitios distintos, tres primos de $P$ distintos y, tras elegir un testigo de $T$ independientemente en cada sitio con ley $\lambda_q/m$, tres testigos distintos sin cambiar el término principal. El enunciado sobre testigos es de masa ponderada.

## 2. El paso exacto y el recorte

Dentro de la fila de $r$, los índices que acierta $p$ son exactamente una clase módulo $p$, puesto que la diferencia entre visitas consecutivas de $p,r$ es $pr$. Pongamos $Q=n^{.369}$, $d_i=d(x_i)$ y $e(t)=\exp(2\pi it)$. Afirmo que, para **cualquier** elección de la clase de $r$ y todo real $\theta$,
$$
 \left|\sum_{0\le i<N}(d_i-a)e(i\theta)\right|\ll Q\log n.          \tag{D7}
$$
Por el principio del palomar aplicado a las partes fraccionarias de $j\theta$ para $0\le j\le L=\lceil 2Q\rceil$, hay una fracción reducida $c/l$ con $1\le l\le L$ y $|\theta-c/l|\le1/(lL)$.

Si $l\ge2$ y $l\nmid p$ entonces $\|p\theta\|\ge\|pc/l\|/2$, donde $\|\cdot\|$ mide distancia a los enteros. La progresión geométrica de paso $p$ aporta a lo sumo $1/\|pc/l\|$ en módulo. Sumando incluso sobre todos los enteros positivos hasta $Q$ no divisibles por $l$, el coste es $O((Q/l+1)l\log(2l))$, porque multiplicar por $c$ permuta los residuos. Hay a lo sumo un primo con $l\mid p$ y su fila tiene $O(n^{.1345})$ términos. La parte de media $a$ cuesta $O(l)$ por $\|\theta\|\ge1/(2l)$.

Si $l=1$, escribimos $\alpha=\theta-c$, $|\alpha|\le1/L$. Para cada primo se compara su clase con la media sobre todas las clases. Dos clases tienen recuentos que difieren a lo sumo en uno. Tras igualar longitudes, sus sumas difieren por el cambio de fase inicial, de módulo a lo sumo $2\pi p|\alpha|$, multiplicado por una suma geométrica de módulo $\le1/(2p|\alpha|)$ cuando $\alpha\ne0$. Se paga $O(1)$ por primo, también en cero. Esto demuestra (D7).

Definimos $f_i=d_i1_{d_i\le H}$. El recorte cuesta a lo sumo $2\#P$ visitas **en cada fila**. En efecto, dos índices distintos comparten como mucho un primo de $P$ porque su diferencia tiene módulo menor que $N<n^{.736}$. Sean $k$ el número de sitios borrados, $a_p$ el número de esos sitios con la etiqueta $p$, $J=\sum a_p$. Contar pares ordenados da $\sum a_p(a_p-1)\le k(k-1)$. Luego
$$
 J\ge Hk,\qquad J^2\le\#P\,(J+k^2),\qquad H^2\ge 2\#P
$$
para $n$ grande, de donde $J^2\le\#P\,J+J^2/2$. Así (D7) sigue siendo válida con $f$ y el mismo $a$. La [comprobación en Lean](lean.md) cubre el paso desde el presupuesto de pares hasta el coste del recorte.

## 3. Media cuadrática en las filas elegidas

Escribimos $f(x)=d(x)1_{d(x)\le H}$ en el intervalo global. La cota (1) de B-253 da
$$
 \sum_{x\le n} f(x)^3\le n^{1+.0535+o(1)}.
$$
Para detallarlo, dividir $P$ en $O(\log n)$ franjas diádicas $(L,2L]$ con último extremo recortado, $n^{.368}\le L\le n^{.369}$. Si una contiene $s_0$ primos, la estimación de ternas truncadas es $24s_0^2\sqrt{s_0\lceil n/L^2\rceil}\ll n^{1/2}L^{3/2}$. Se cumplen $n<L^3$ y $H<\lceil n/L^2\rceil$, por lo que todas las ternas en los sitios conservados están incluidas. Los términos de orden uno y dos cuestan $O(n)$ por el resto chino. Para pasar a la suma de las franjas se pierde a lo sumo el cuadrado de su número por Hölder. Se usa solo la estimación (1), sin extrapolar la forma sin truncar a grados mayores.

Por el resto chino $\sum s^2=O(n\sigma)$, pues la parte no diagonal es $O(n\sigma^2+n^{.995})$. Por Cauchy,
$$
 \sum_{r\in S}\sum_i f_i^2=\sum_{x\le n} f(x)^2s(x)
 \le\left(H\sum f(x)^3\sum s(x)^2\right)^{1/2}
 \le n^{1+.11925+o(1)}.
$$
Este es el segundo paso de [Lean](lean.md). Podemos descartar una fracción $O(n^{-.00775+o(1)})$ de la masa recíproca de $S$ para garantizar en cada fila restante
$$
 \sum_i f_i^2\le N n^{.127}.                                           \tag{D8}
$$
En efecto $N=n/r+O(1)$ y $\sum_r N\sim n\sigma$. La cota es uniforme para **cualquier** vector de clases de $S$ fijado, con conjunto excepcional dependiente del vector.

## 4. Transferencia a tres sumandos

Extendemos por cero fuera de la fila. Sea $U_i=a1_{0\le i<N}$. Para factores $F,G,J$ escribamos $R(F,G,J)$ para la suma de $F_iG_jJ_k$ en $ui+vj+wk=h$. Por ortogonalidad es la integral en $[0,1]$ del producto de las tres transformadas en $u\theta,v\theta,w\theta$ multiplicado por $e(-h\theta)$, con el signo de (D7). Cada coeficiente entero no nulo conserva la norma dos de la transformada. Así (D7), Cauchy y Parseval dan, para $G,J$ dominados en módulo por $f$ o $U$,
$$
 |R(f-U,G,J)|\ll Q\log n\,N n^{.127}\ll N^2 n^{-.0065}\log n.           \tag{D9}
$$
El mismo control vale en cualquier posición de la diferencia. Tres sustituciones dan (D6) para $f$ sobre todos los índices.

Si $0\le g\le f$ y $\sum(f-g)\le\epsilon N$, el coste de sustituir $f$ por $g$ en los tres factores está acotado por la suma de los tres términos con una copia de $f-g$ y dos de $f$. En cada término sustituimos **uno de los otros factores** por $U$ con (D9). Como su índice queda determinado por los otros dos y $U\le a$, el resultado es a lo sumo $a\epsilon N\sum f_i=O(\epsilon N^2)$. El error combinado es
$$
 O\big((\epsilon+n^{-.0065}\log n)N^2\big).                              \tag{D10}
$$
Esta sustitución no requiere que el conjunto borrado sea ajeno a las opciones de $T$.

## 5. Aplicación a (D4)

Supongamos que el segundo término de (D4) tiende a cero. En las filas minimizadoras,
$$
 \sum_{r\in S}\sum_i \frac{d_i}{1+m(x_i)}=o(n\sigma),\qquad
 \sum_i m(x_i)\le Nb+\#T
$$
para la segunda desigualdad fila por fila, pues los $i$ de cada columna de $q$ forman una clase módulo $q$. Así, para todo $A\ge1$ fijo, la masa de visitas con $m\le A$ es $o(n\sigma)$ al sumar en $r$. Para $d_i\le A$ y $m>B_0$ fijo, la masa por fila es $\le A(Nb+\#T)/B_0$. Primero hacer tender $n$ y luego $B_0$ a infinito elimina los grados acotados de $P$.

Por diagonalización hay $K\to\infty$ con masa descartada por los dos cortes inferiores $o(n\sigma)$. Por Markov se puede fijar $\epsilon=o(1)$ de manera que salvo otra fracción $o(1)$ de la masa de $S$, $g_i=f_i1_{i\in B}$ cumpla la hipótesis de (D10). Así obtenemos (D6), y $|B|\le\sum_i d_i/K=O(N/K)$. En la ecuación $i+k=2j$ hay $N^2/2+O(1)$ soluciones sin pesos, al elegir extremos de igual paridad. Cualquier repetición de sitio fuerza la diagonal y cuesta a lo sumo $H^2\sum f_i=o(N^2)$.

Fijadas dos posiciones de la terna, el coste de repetir su etiqueta de $P$ es $\le H\sum_p (N/p+1)^2\ll H N^2 n^{-.368}=o(N^2)$, al quedar determinado el tercer índice. Para $q\in T$ sea $B_q=\sum_{i\in B} d_i\lambda_q(x_i)/m(x_i)$. Entonces $\sum_q B_q=O(N)$ y $B_q\le H(N/q+1)$ para $K\ge1$, por la normalización de la lista. Repetir testigo cuesta $\le H\sum_q B_q^2\ll H^2N^2 n^{-.490}=o(N^2)$. En ambos casos se suman tres posibles parejas.

## 6. Límite del ensayo

El antecedente [B-266, §§1–2](../../operador_filas/informe.md) estudia entre otras cuestiones la transferencia de sumas en filas de primos de la propia banda baja. Aquí la fila pertenece a la banda alta $S$, el intervalo de índices es más corto y se estima directamente la media en una fila con recorte previo por pares de sitios. Se permiten coeficientes enteros no nulos, objetivos simultáneos y borrado arbitrario de masa pequeña. Para dos sumandos la conclusión puntual análoga falla en el escenario del §1 al tomar diferencias con objetivo cero, ya que $\sum_{i\in B}d_i^2\ge K\sum_{i\in B}d_i\gg KN$.

El [modelo de particiones](../../compatibilidad_listas/d/modelo.md) no obliga a (D6). Por ejemplo, se puede ordenar cada celda distinguida de $S$ poniendo al principio sus contactos con $P$ sin cambiar la partición. En las filas donde el número de contactos distintos es $o(N)$ todos los índices elegidos caen al principio y faltan objetivos centrales para tres sumandos positivos. Tales filas son casi todas en masa relativa por la concentración de visitas a grado creciente y Markov. Esa reordenación no es admisible con el paso $pr$ de los enteros.

(D6) es necesaria pero no da una contradicción. La prueba no explota que el mismo residuo de $q$ marque todos los sitios de todas las ternas. Falta excluir una distribución de esa clase con marcas comunes. El [control finito](control.py) reproduce los pasos del recorte, los márgenes de exponentes y la identidad de sustitución en la suma ponderada. No es una comprobación de la cota asintótica.
