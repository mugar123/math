# Cuatro clases con seis encuentros y fases aleatorias

## 1. Resultado

Sean $R=n^{0,628}$, $P=n^{0,629}$, $K=\lceil n/R\rceil$. Para cada primo $p\in[R,P]$ elijamos una clase $R_p$ independiente uniforme restringida a $[1,n]$. Un cuarteto consiste en cuatro primos distintos de esta franja con intersecciones dos a dos no vacías. Es concurrente si las cuatro clases comparten un punto. Cada pareja tiene a lo sumo un encuentro.

**Teorema.** El número esperado de cuartetos no concurrentes es $O(n^{0,977+o(1)})$. El de cuartetos concurrentes es $O(n)$. En particular, con probabilidad $1-o(1)$ hay $O(n)$ cuartetos en total.

Veremos en §5 una consecuencia para la salvedad en `anclas.md`. Aun sin obligar a conservar los encuentros originales de productos mayores que $n$, prohibir encuentros nuevos entre etiquetas de esta franja impide la cobertura cerca de $1/e$ para fases típicas de la franja. Aquí «nuevo» significa que las dos clases originales no se cortaban en $[1,n]$. No hay condición espacial sobre el lugar del encuentro.

## 2. Reducción a matrices

El número de cuartetos concurrentes es $\sum_{t\le n}\binom{d_R(t)}4$, con $d_R$ el grado de las clases de la franja. Tiene esperanza $O(n)$ por independencia y Mertens. Para comprobar la afirmación con probabilidad tendente a uno, se puede truncar $d_R$ en $\lceil\log n\rceil$. La cola en cualquier punto es $\le (C/\lceil\log n\rceil)^{\lceil\log n\rceil}$ por momentos factoriales. El recuento truncado cambia en $O((n/p)\log^3 n)$ al cambiar una fase. McDiarmid con suma de cuadrados $O(n^2R^{-1}\log^6 n)$ da concentración a escala $o(n)$.

Contemos cuartetos ordenados no concurrentes. Si tres clases concurren en $t$, la cuarta las alcanza en $t+j_i p_i$ para $i=1,2,3$ con $0<|j_i|\le K$. Los tres productos $j_i p_i$ son iguales módulo $p_4$. Elegidos $p_4,p_1,j_1$, cada uno de los otros dos productos tiene $O(K)$ posibilidades en $[-n,n]$, y cada producto no nulo determina su primo grande por $R^2>n$. Para cada $t$ tenemos $O(P^2K^3)$ configuraciones. Cada una fija las cuatro fases y tiene probabilidad a lo sumo $R^{-4}$.

Queda el caso sin terna concurrente. Denotemos por $t_{ij}$ la posición de cada encuentro y por $t=t_{12}$ la de referencia. Para $i=3,4$ ponemos
$$
 t_{1i}=t+j_i p_1,\qquad t_{2i}=t+k_i p_2,\qquad
 t_{1i}-t_{2i}=m_i p_i,\qquad t_{34}=t_{13}+a p_3=t_{14}+b p_4.
$$
Los ocho coeficientes son enteros no nulos de módulo a lo sumo $K$. Tampoco se anulan $j_3-j_4,k_3-k_4,a+m_3,b+m_4$, por unicidad de la intersección de cada par y ausencia de ternas. Eliminando $p_3,p_4$ obtenemos
$$
 D_2p_1=D_1p_2,\quad
 D_1=a m_4 k_3-b m_3 k_4,\quad
 D_2=(m_3+a)m_4 j_3-(m_4+b)m_3 j_4.
$$
Fijados $t$, los coeficientes y los primos, las posiciones fijan las cuatro fases. Basta contar elecciones de coeficientes y primos con coste $o(R^4)$.

## 3. Rango tres

Si $D_1D_2\ne0$, se tiene $D_i=g p_i$ para $i=1,2$, con un entero $g\ne0$. Fijados los ocho coeficientes y $g$, los cuatro primos quedan determinados. Tomamos una franja $G\le|g|<2G$, con $G$ potencia de dos y $G\ll K^3/R$. Fijemos $a,b,m_3,m_4$. Las variables $(k_3,k_4)$ y $(j_3,j_4)$ se separan. Para $D_1$ definimos $U=a m_4,V=b m_3$, y para $D_2$ definimos $U=(m_3+a)m_4,V=(m_4+b)m_3$. En ambos casos escribimos $M=\max(|U|,|V|)$ y $h=\gcd(U,V)$ positivo. Sea $N_g(U,V)$ la cantidad de pares $(x,y)$ en $[-K,K]^2\cap\mathbb Z^2$ con
$$ Ux-Vy=g p,\qquad R\le p\le P\text{ primo}.$$

Afirmamos que en cada una de las dos familias
$$
 \sum_{a,b,m_3,m_4}\ \sum_{G\le|g|<2G} N_g(U,V)^2
 \ll n^{o(1)}(K^6+K^5P). \tag{1}
$$
Para ello, los pares de vectores colineales aportan $O(K^2\log(2K)n^{o(1)})$ por cuádrupla de coeficientes. En efecto, una dirección primitiva de altura $d$ admite $O((K/d)^2)$ pares y hay $O(d)$ direcciones. El primer vector tiene $Ux-Vy\ne0$, así que solo admite $n^{o(1)}$ divisores $g$.

Si hay dos vectores independientes, todos están en el retículo $g\mid Ux-Vy$, de determinante $|g|/\gcd(g,U,V)$. En este caso $h\mid g$, pues $h$ divide productos de factores menores que $R$ y es coprimo con $p$. El polígono simétrico $|x|,|y|\le K$, $|Ux-Vy|\le2GP$ tiene área $O(\min(K^2,KGP/M))$. La cantidad de puntos de retículo en él es a lo sumo una constante por el área dividida por el determinante. En efecto el casco convexo de esos puntos es bidimensional y cada triángulo no degenerado de una triangulación con todos los puntos como vértices tiene área al menos la mitad del determinante. Como hay $O(G/h)$ múltiplos de $h$ posibles cuando los hay, el coste cuadrático por cuádrupla es
$$
 \ll \frac hG\min(K^4,K^2G^2P^2/M^2)\le K^3 P h/M.
$$
Para cada $U,V$ no nulos hay $n^{o(1)}$ cuádruplas que los producen por la cota de divisores, también con los coeficientes desplazados. Además
$$
 \sum_{1\le |U|,|V|\le2K^2}\frac{\gcd(U,V)}{\max(|U|,|V|)}\ll K^2\log(2K)
$$
por reducción a direcciones primitivas. Esto prueba (1). Cauchy entre las dos familias y suma sobre $G$ dan $O(n^{o(1)}(K^6+K^5P))$ para el rango tres.

## 4. Rango dos

En cada vértice $i$ tomamos las tres diferencias entre sus tres encuentros divididas por $p_i$. Su altura primitiva es el mayor módulo de estas diferencias enteras dividido por su mcd. Numeramos desde el principio en orden de alturas crecientes y las agrupamos en franjas diádicas $[H_i,2H_i)$ con $H_1\le H_2\le H_3\le H_4$. Hay solo una pérdida logarítmica y un factor constante por las permutaciones. Esta convención se aplica antes de separar los rangos, sin necesidad de cambiar después las variables.

Si $D_1=D_2=0$, fijados $(j_3,j_4,k_3,k_4)$ quedan determinadas las razones $A=a/m_3$ y $B=b/m_4$. En efecto
$$ A k_3=B k_4,\qquad A j_3-B j_4=j_4-j_3\ne0.$$
Los dos funcionales son independientes porque la primera fila no es nula y el sistema tiene solución con segundo miembro no nulo.

Fijados $j_4,k_4$ no nulos, hay a lo sumo $n^{o(1)}H_1H_2$ opciones de $j_3,k_3$. Para $j_3$, el mcd de $j_3,j_4$ divide $j_4$ y el cociente de $j_3$ por el mcd tiene módulo menor que $2H_1$. Para $k_3$ vale lo mismo. Fijadas después las razones $A,B$, hay $O(K^2/(H_3H_4))$ opciones de $a,m_3,b,m_4$, pues los pares primitivos son fijos salvo signo y se multiplican por enteros de módulo a lo sumo $K/H_i$ en cada vértice. Aquí se usa que también $|a+m_3|,|b+m_4|\le K$ por provenir de diferencias de posiciones.

Para cada elección, las ternas $(p_1,p_2,p_4)$ satisfacen
$$ j_4 p_1-k_4 p_2=m_4 p_4.$$
Fijado $p_4$ la recta tiene a lo sumo $1+O(P\gcd(j_4,k_4)/\max(|j_4|,|k_4|))$ puntos enteros en la caja por el paso primitivo. Queda determinado $p_3$ pues $m_3\ne0$. Sumando y usando de nuevo la cota de direcciones primitivas de §3 y $H_1 H_2\le H_3 H_4$, obtenemos
$$
 \ll n^{o(1)}(P K^4+P^2 K^3).
$$

En total la esperanza de cuartetos no concurrentes está acotada por
$$
 n^{1+o(1)} R^{-4}(P^2 K^3+P K^4+K^6+K^5P)\le n^{0,977+o(1)}.
$$
El término mayor tiene exponente $1-4(0,628)+5(0,372)+0,629=0,977$. Markov termina la demostración del teorema.

## 5. Aplicación a la aproximación por clases

Sea $c_n\to1/e$. Consideremos conjuntos $A_p\subset[1,n]$ para las etiquetas primas $n^{c_n}<p\le n$, con $\sum_p |A_p|\le (1+o(1))n$. Sean $S$ las etiquetas de exponente en $[0,369;0,370]$ y $T$ las de $[0,628;0,629]$, con masas recíprocas límite $s,t>0$. Suponemos solamente

* $|A_p\cap A_q|=(1+o(1))n/(pq)$ uniformemente para $p\in S$, $q\in T$ o $q\in S\setminus\{p\}$, lo que resulta de preservar los cardinales de las intersecciones originales por $0,370+0,629<1$.
* Para $p,q$ distintos de $T$ se tiene $|A_p\cap A_q|\le1$ y, si se encuentran, $R_p\cap R_q\ne\varnothing$.

Con probabilidad $1-o(1)$ sobre las fases de $T$, **ninguna** elección de los demás datos da cobertura. En efecto sean $d_S,d_T$ las multiplicidades de llegada, $W=\sum_y(d_A(y)-1)_+$ y $H=\{d_A\ge2\}$. Se tiene
$$
 \sum_y d_S^2\ll n,\qquad \sum_{y\in H}d_S d_T=(st+o(1))n.
$$
Por el teorema $\sum_y\binom{d_T(y)}4\ll n$ con alta probabilidad, pues cada cuarteto realizado es un cuarteto original y solo puede contarse una vez. Por tanto $\sum_y d_T^4\ll n$ usando $\sum d_T\ll n$. Hölder da
$$
 (st+o(1))n\le (\sum d_S^2)^{1/2}(\sum d_T^4)^{1/4}|H|^{1/4}\ll n^{3/4} W^{1/4}.
$$
Se deduce $W\gg n$, incompatible con cobertura. En particular el modelo de `anclas.md` cerca de $1/e$ necesita aristas nuevas en esta franja para fases típicas, aun permitiendo desplazamientos arbitrarios. El argumento no excluye fases especialmente elegidas en que el grafo original tenga un número superlineal de cuartetos.

De hecho, manteniendo la unicidad de los encuentros de $T$, hacen falta $\gg n$ parejas nuevas. Si hay $o(n)$, marquemos los lugares donde más de $1/12$ de las parejas de $T$ presentes sean nuevas. La suma de $d_T^2$ en los lugares marcados es $o(n)$ por unicidad y $d^2\le4\binom d2$ para $d\ge2$. Por Cauchy la contribución al momento mixto allí es $o(n)$. En el resto, si $d_T\ge4$, al menos la mitad de los cuartetos presentes tienen todas las aristas originales por la cota de unión sobre las seis parejas de un cuarteto uniforme. Se recupera en el resto la misma estimación de cuarto momento con factor constante y la contradicción anterior. El argumento por subsucesiones da la cota lineal indicada.
