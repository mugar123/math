# Dos muestras de etiquetas y un potencial logarítmico

B-52, 25 de diciembre de 2026. Argumento independiente del potencial cúbico, pendiente de revisión. No demuestra una cota lineal para W.

## Resultado

Fijemos $1/e<u<v<1/2$. Sea $\mathcal P$ la franja $n^u<p\le n^v$, con $M$ primos, $Q=\max\mathcal P$, $s=\sum_{p\in\mathcal P}1/p$ y $w_D=n^{-1}\sum_{x=1}^n(D(x)-1)_+$ para el grado $D$ de una elección de clases. Suponemos $n$ suficientemente grande, en particular $0<s\le1$ por Mertens. Denotamos por $\mathbb E$ la media en $1\le x\le n$, por $\mathbb E_{\rm az}$ la esperanza de muestreo y por $\langle f,g\rangle=\mathbb E fg$.

Hay una familia explícita $\mathcal C_n$ de salidas de un algoritmo determinista de tiempo polinómico en $n$ por palabra, con
$$
 \boxed{\log|\mathcal C_n|\ll n^{(3v-1)/2}\log^4 n,\qquad
 \min_{E\in\mathcal C_n}w_E\le41\min_D w_D+4Q^2/n+8/t,}
 \qquad t=\lceil\log_2(24(n+1)^3)\rceil.\tag{1}
$$
Para $u=369/1000,v=37/100$ se cambia la potencia en el logaritmo del tamaño del dominio de $0.37$ a $0.055$ salvo logaritmos. La segunda minimización es sobre todas las clases. El algoritmo no recibe un minimizante.

## 1. Palabras y medidas empíricas

Sea $\delta=1/t$, $B=Q^3/n>1$ y $m=256 t^3\lceil\sqrt B\rceil$. Una palabra se compone de dos listas de $m$ etiquetas con sus residuos, con repeticiones. Basta permitir palabras con residuos coherentes en las repeticiones. Esta descripción da la primera cota de (1) pues hay a lo sumo $(\sum p)^{2m}$ palabras.

Cada una de las $m^2$ parejas entre listas con etiquetas distintas $p,r$ aporta la función
$$
 F_{ij}(x)=\frac{s^2pr}{m^2}1_{x\in R_p\cap R_r},\quad R_p=\{1\le x\le n:x\equiv a_p\pmod p\}.
$$
Aquí $p$ corresponde a la posición $i$ de la primera lista y $r$ a la posición $j$ de la segunda. Las parejas con $p=r$ se omiten en todas las sumas. Sea $F=\sum_{ij}F_{ij}$.

Dado cualquier perfil $D=\sum_q D_q$ con $D_q=1_{R_q}$, se construye una palabra de sus etiquetas que cumpla simultáneamente
$$
 \mathbb E F\ge s^2-Q^2/n-\delta,\qquad \mathbb E(F/D)\le4w_D,\tag{2}
$$
$$
 \frac qn\sum_{x\in R(q,b)}\sum_{ij:\,q\notin\{p,r\}}\frac{F_{ij}(x)}{D(x)}
 \le \frac qn\sum_{x\in R(q,b)}g_D(x)+2\delta
 \qquad (q\in\mathcal P,\ 0\le b<q),\tag{3}
$$
donde $R(q,b)=\{1\le x\le n:x\equiv b\pmod q\}$, $g_D=(D-1)_+$ y se pone $0/0=0$. El algoritmo **no calcula $1/D$**. Solo se usa para probar la existencia de una palabra buena y analizar su salida.

### Prueba de existencia

En ambas listas elegimos cada etiqueta con ley $\mu_p=1/(sp)$, de modo independiente en los $2m$ lugares, y tomamos su residuo en $D$. Entonces
$$
 \mathbb E_{\rm az} F=D(D-1),\qquad \mathbb E_{\rm az}\mathbb E(F/D)=w_D.
$$
La segunda condición de (2) falla con probabilidad a lo sumo $1/4$. La proporción $\rho$ de parejas omitidas tiene esperanza $\sum_p\mu_p^2\le1/(sn^u)=o(\delta)$ por Mertens. Si $\rho\le\delta$, por CRT $\mathbb E F\ge s^2(1-Q^2/n)(1-\rho)$, suficiente para la primera condición de (2). Su probabilidad de fallo es $o(1)$.

Fijamos una fila $R(q,b)$. El lado izquierdo de (3) es la media en las $m^2$ parejas de la matriz
$$
 H(p,r)=s^2pr\,\frac qn\sum_{x\in R(q,b)\cap R_p\cap R_r}\frac1{D(x)}
$$
si $p,r,q$ son distintos, y cero en los demás casos. Cada entrada está entre cero y $B$ pues $p r q>n$ fuerza la unicidad del encuentro. Para cada $p\ne q$,
$$
 \mathbb E_{r\sim\mu}H(p,r)\le s p\frac qn |R(q,b)\cap R_p|\le s(1+pq/n)\le2.
$$
En efecto, sumar los indicadores de $r$ permitidos en $x$ da a lo sumo $D(x)$. Vale también para columnas por simetría. Finalmente $\mathbb E_{p,r\sim\mu}H(p,r)\le(q/n)\sum_{x\in R(q,b)}g_D(x)$ por la fórmula de esperanza de $F$ y positividad.

Para explicitar la concentración, si $X_1,\ldots,X_m$ son independientes, de igual ley en $[0,L]$ con media $a$, entonces
$$
 \Pr(\overline X>a+h)\le\exp(-mh^2/(4L(a+h)))\quad (h>0).
$$
Basta aplicar Markov a la exponencial con $\lambda=h/(2L(a+h))$, usando $e^y\le1+y+y^2$ para $0\le y\le1$ y $X^2\le LX$.

En la primera lista, la media de $\mathbb E_r H(p_i,r)$ supera su esperanza en más de $\delta$ con probabilidad $\le e^{-t}$, tomando $L=2$. Para cada columna $r$ la media $V_r=m^{-1}\sum_i H(p_i,r)$ supera $L'=4+8Bt/m$ con probabilidad $\le e^{-t}$, tomando $L=B$, $h=2+8Bt/m\ge a$. Condicionalmente a una primera lista buena para toda fila y columna, $0\le V_r\le L'$ y $\mathbb E_rV_r\le2+\delta$. La media de los $V_{r_j}$ de la segunda lista supera esa esperanza en más de $\delta$ con probabilidad $\le e^{-t}$. En efecto $m\ge16t^3 L'$ por la elección de $m$. Sumando todos los fallos de estas tres pruebas se paga a lo sumo $(n+2)n^2 e^{-t}<1/12$. Junto con (2) queda probabilidad positiva de éxito.

## 2. Reconstrucción sin los pesos desconocidos

Para cada $q$ usamos una distribución $z_{qb}$ sobre sus residuos. Denotemos $f_q(x)=z_{q,x\bmod q}$, $f=\sum f_q$ y $f^{ij}=f-f_p-f_r$ en cada pareja. El potencial cóncavo es
$$
 \Psi(z)=\mathbb E\sum_{ij}F_{ij}\log(1+f^{ij}).
$$
Se empieza con todos los residuos cero. En cada paso se elige el vértice $y$ que maximiza $\nabla\Psi(z)\cdot y$, separadamente por primo y con desempate por menor residuo. Se para si $\nabla\Psi(z)\cdot(y-z)\le\delta$. En caso contrario se actualiza $z\leftarrow(1-\eta)z+\eta y$ con $\eta=\delta/(2M^2)$. Se devuelve el perfil entero de menor W entre el inicial y los vértices usados en las actualizaciones, desempatando por primera aparición.

Por CRT $\mathbb E F\le s^2(1+Q^2/n)\le2$, aun para una palabra arbitraria. La derivada segunda del potencial a lo largo del segmento está entre $-2M^2$ y cero pues cada $f^{ij}$ varía a lo sumo $M$ y el denominador es al menos uno. En cada actualización el potencial crece más de $\eta\delta-M^2\eta^2=\eta\delta/2$, y siempre está entre cero y $2\log(1+M)$. El número de pasos es polinómico. Solo se calculan derivadas racionales y W, jamás logaritmos. Los denominadores de las distribuciones dividen $(2tM^2)^j$ tras $j$ actualizaciones. Cada derivada es una suma de un número polinómico de racionales de longitud polinómica en bits, por lo que también su cálculo exacto es polinómico.

## 3. Por qué la salida conserva la redundancia pequeña

Tomemos una palabra que satisfaga (2) y (3). Al parar se puede comparar la derivada con el vértice de $D$, aunque el algoritmo no lo conozca. En el soporte de $F_{ij}$ ese vértice aporta $D-2$ a la función que omite $p,r$. Por tanto
$$
 \mathbb E\sum_{ij} F_{ij}\frac{D-2}{1+f^{ij}}
 \le \delta+\mathbb E\sum_{ij} F_{ij}\frac{f^{ij}}{1+f^{ij}}\le\delta+\mathbb E F.
$$
Para $D\ge2$ y $y=1+f^{ij}>0$ se tiene
$$
 \frac{D-2}{y}\ge (1-2/D)(2-y/D)\ge2-y/D-4/D.
$$
La primera desigualdad equivale, tras sacar el factor no negativo, a $D/y+y/D\ge2$. Resulta
$$
 \mathbb E\sum_{ij}\frac{F_{ij}}D f^{ij}
 \ge\mathbb E F-\delta-5\mathbb E(F/D)\ge s^2-Q^2/n-2\delta-20w_D.
$$
Por otra parte, multiplicar (3) por $z_{qb}/q$ y sumar da una cota superior $\langle g_D,f\rangle+2s\delta$ para el mismo lado izquierdo. El recorte $q\ne p,r$ es exactamente el que hace aparecer $f^{ij}$. La uniformidad permite usar aquí el $z$ adaptado a la palabra. Luego
$$
 \langle g_D,f\rangle\ge s^2-Q^2/n-4\delta-20w_D.
$$
Como $f$ es combinación convexa de los perfiles registrados, uno de ellos, digamos $E$, alcanza al menos esta cota. Para todo perfil entero $J$, $\|g_J\|_2^2+w_J=\mathbb E J(J-1)\le s^2+Q^2/n$ por CRT. Así
$$
 2\langle g_D,E\rangle\le 2w_D+\|g_D\|_2^2+\|g_E\|_2^2\le 2s^2+2Q^2/n+w_D-w_E.
$$
Se deduce $w_E\le41w_D+4Q^2/n+8\delta$ y el perfil devuelto es al menos igual de bueno. Tomando $D$ minimizante queda (1).

## 4. Ficha de la vía

1. **Obstáculos.** M1 no proporciona las consultas simultáneas de cada pareja contra todas las filas, incluidas las clases no elegidas. M3 permite alterar la respuesta de una consulta conservando ambas anclas. Aquí dos residuos especifican todos los puntos consultados y cada terna aportará a lo sumo uno. M2 no permite imponer a la vez la variación en un perfil entero verdadero y la selección posterior de un vértice de redundancia pequeña. El argumento no presupone centros de M4. En un sistema abstracto de clases pequeñas con las mismas propiedades también se obtendría compresión, sin deducir una contradicción en ese sistema.
2. **Puente.** (1) permite restringir W a un dominio estrictamente menor. Se usan dos listas de longitud $n^{(3v-1)/2+o(1)}$, sin pesos externos ni minimización implícita de W en las clases omitidas. La implicación desde W general a la premisa restringida sigue siendo inmediata. La reducción del tamaño y la posibilidad de enumerar con coste polinómico por palabra son el contenido adicional.
3. **Falsación.** En casos exactos comparar el estimador con todas las filas, verificar el doble uso de la exclusión de los dos extremos y la desigualdad tangente, con controles de dirección en los mismos datos. La cota (1) es demasiado holgada en tamaños accesibles para validar por sí sola el argumento.
4. **Escala.** Por debajo de $3u=1$ falla el límite de una sola coincidencia por terna. En $2v=1$ el error $Q^2/n$ deja de tender a cero. La muestra admite repeticiones y en tamaños pequeños supera al número de primos. Su ahorro exige $256t^3\lceil\sqrt B\rceil\ll M$, un cruce muy tardío. Se prevén perfiles con un centro, sin centro común y bordes de intervalos. Nada en el cálculo pequeño verifica el régimen asintótico.
5. **Medida.** La premisa W→H3 mantiene una cuestión abierta, la cota uniforme positiva para las salidas. Se gana frente al potencial cúbico en tamaño, en todo el rango de exponentes y en la dependencia lineal de $w_D$. Es una propuesta para revisión, sin certificado Lean.
