# Criba inversa de pendientes para los módulos grandes

Intervalos, ronda 5. Demostración escrita. Se usan el determinante de líneas de [Shisong Xu, arXiv:2612.26206v1, Prop. 4.1, pp. 7–8](https://arxiv.org/abs/2612.26206v1) y la cota de puntos racionales de [G. Binyamini, R. Cluckers y D. Novikov, arXiv:2302.04209v2, Theorem 1, p. 2](https://arxiv.org/abs/2302.04209v2). En la aplicación requerimos una versión ponderada del determinante que no exige que todos los puntos satisfagan todas las congruencias. La probamos abajo. También necesitamos permitir números de líneas por primo mayores que los de la aplicación de Xu. La dependencia cuadrática en el grado de la segunda referencia permite hacerlo.

## 1. Impactos de primos pequeños en clases de módulos mayores que el umbral

Sean $1/3<x<1/2$, $1-x<b<1$ fijos, $P=n^x$, $Q=n^b$, $K=\lceil n/Q\rceil$ y $S$ los primos de $(P,2P]$. Elegimos cualquier clase $a_p$ para cada $p\in S$, escribimos $d(m)$ para su grado conjunto en $[1,n]$ y $s=|S|$. Definimos
$$B=\sqrt{sK},\qquad H=\{m:d(m)>B\}.$$
Para cada $\epsilon>0$ se cumple
$$
\boxed{|H|\ll \sqrt{s/K},\qquad
\sum_{\substack{m\le n,\ m\notin H\\m\equiv z\ (q)}}d(m)
\ll_x \sqrt{PK/\log n}}\tag{1}
$$
para todos los pares $(q,z\bmod q)$ con $q$ entero en $(Q,2Q]$, salvo a lo sumo $O_{x,b,\epsilon}(n^{(x+b)/2+\epsilon})$ pares en total. En las sumas $m\ge1$. Las excepciones se escogen después de fijar las clases pequeñas. En particular vale simultáneamente para todos los residuos de cada módulo que no aparezca en la lista, sin hipótesis de cobertura.

Para $x$ muy próximo a $1/e$ se puede tomar $b$ arbitrariamente próximo por arriba a $1-1/e$. La cota trivial de la segunda suma es $s+O(K)$, pues $pq>n$ y solo $O_x(1)$ primos de $S$ pueden dividir a $q$. La mejora es un factor de orden $\sqrt{s/K}=n^{(x+b-1)/2+o(1)}$. En particular en $x=0.368$, $b=0.8$ se retiran $O(n^{0.084}/\sqrt{\log n})$ puntos y $O(n^{0.585})$ pares módulo-residuo. Cada fila restante tiene $O(n^{0.284}/\sqrt{\log n})$ impactos, frente a la cota trivial de orden $n^{0.368}/\log n$.

El recorte de puntos es esencial. Si las clases pequeñas se centran todas en un punto $m_0\in[1,n]$, la clase de $m_0$ de cada $q$ aporta $s$ allí. Aun en el régimen de cobertura casi perfecta la exclusión de una masa positiva de primos centrados no prohíbe concentrar una franja diádica, que tiene masa evanescente. Para la primera cota de (1), si $h=|H|$ y $N_p$ cuenta los puntos de $H$ en la clase de $p$, entonces
$$\frac{(\sum N_p)^2}{s}\le\sum N_p^2\le\sum N_p+2h^2.$$
Dos puntos distintos comparten a lo sumo dos primos, por el tamaño de su diferencia. Como $\sum N_p\ge hB$ y $B^2/s=K\to\infty$, se absorbe $2h^2$ y resulta $hB\ll s$.

La contribución de los módulos excepcionales se puede absorber al sumar sobre $q$, pues $s\, n^{(x+b)/2+\epsilon}=o((Q/\log Q)B)$ si $\epsilon<1/2-x$. En particular (1) acota el promedio de los máximos sobre **todos** los primos de la franja. Para los enteros $q$ se obtiene lo mismo promediando sobre los $\asymp Q$ módulos, con independencia de sus factores primos.

## 2. Un determinante para incidencias parciales

Consideremos un conjunto de puntos enteros $(X,Y)$ con coordenadas de módulo $\le n^h$ para $h>0$ fijo. Para cada primo $p$ de una familia fijemos $m_p\ge1$ pendientes distintas $\Lambda_p\bmod p$ y un intercepto $a_p$. Marcamos ciertas incidencias de puntos con primos. Toda marca en $p$ debe satisfacer
$$Y-a_p\equiv \lambda X\pmod p\quad\text{para algún }\lambda\in\Lambda_p,$$
sin necesidad de marcar todas las soluciones. Tomemos $R$ entero creciente, $N=(R+1)(R+2)/2$, y $N$ puntos cualesquiera de la familia. Sea $\alpha_p$ la proporción de esos $N$ puntos marcados en $p$. Si la matriz de evaluación de los monomios de grado total $\le R$ tiene determinante no nulo, entonces
$$
\sum_p\left(\frac{\alpha_p^2}{m_p}-\frac{2(R+1)}N\alpha_p\right)\log p
\le (8h/3+o(1))\log n. \tag{2}
$$
Aquí y en las aplicaciones $R$ es de tamaño de potencia positiva de $n$ y a lo sumo polinómico.

En efecto, para cada $p$ en la columna de $X^iY^j$ sustituimos $Y^{m_p\lfloor j/m_p\rfloor}$ por
$$\left(\prod_{\lambda\in\Lambda_p}(Y-a_p-\lambda X)\right)^{\lfloor j/m_p\rfloor}.$$
Tomamos representantes enteros arbitrarios. Es una operación triangular con diagonal uno que no aumenta el grado total. En cada término de la expansión del determinante, las $\alpha_pN$ filas marcadas dan al menos la suma de los $\alpha_p N$ valores menores de $\lfloor j/m_p\rfloor$ entre columnas como valuación en $p$. Cada valor se repite a lo sumo $m_p(R+1)$ veces. Agrupando por niveles, o sumando $\lfloor i/(m_p(R+1))\rfloor$ para $0\le i<\alpha_p N$, obtenemos la cota inferior
$$\frac{(\alpha_pN)^2}{2m_p(R+1)}-\alpha_pN.$$
En efecto si $L=uD+v$, $0\le v<D$, la suma de $\lfloor i/D\rfloor$ para $0\le i<L$ es $Du(u-1)/2+uv\ge L^2/(2D)-L$. Sumamos con peso $\log p$ y usamos la cota superior del logaritmo del determinante original
$$\log(N!)+h\log n\sum_{j=0}^R j(j+1)=\log(N!)+h\log n\,R(R+1)(R+2)/3.$$
Multiplicar por $2(R+1)/N^2$ da (2). Si para cada elección de $N$ puntos la desigualdad falla, la matriz completa tiene rango menor que $N$ y un polinomio no nulo de grado $\le R$ se anula en todos los puntos.

Usaremos la siguiente consecuencia de los resultados de puntos enteros. Si $R=n^{r+o(1)}$ con $0<r<h/2$, la parte de los puntos situada en componentes no lineales de esa curva es de cardinal
$$\le n^{r+h/2+o(1)}.\tag{3}$$
En efecto, factorizamos sobre los reales. Para grados $2\le j<j_0$ fijos usamos [Bombieri–Pila para puntos enteros en la versión de Bloom y Lichtman, teorema 1, p. 1](https://arxiv.org/abs/2312.12890v3), con cota $n^{h/j+o(1)}$ por factor. La versión citada se aplica a factores irreducibles sobre los reales y es uniforme en los coeficientes. Una traslación entera lleva la caja a coordenadas positivas. Para $j\ge j_0$ usamos Binyamini–Cluckers–Novikov, Theorem 1, que da $O(j^2 n^{2h/j}(\log n)^{O(1)})$ para cada factor real irreducible. La suma de los cuadrados de los grados es a lo sumo $R^2$. Basta $j_0$ fijo suficientemente grande para que $2r+2h/j_0<r+h/2$. Esta es la única parte en que usamos cotas externas de puntos en curvas.

## 3. Prueba de la segunda cota de (1)

Supongamos que más de $n^{(x+b)/2+\epsilon}$ pares $(q,z)$, con $0\le z<q$, tienen más de $2C B$ impactos fuera de $H$, donde $C$ es una constante grande dependiente solo de $x$. Ignoramos los primos $p$ que dividen a $q$, cuyo coste total por par es $O_x(K)=o(B)$. Para cada par elegimos exactamente $\lceil CB\rceil$ primos distintos $p$ responsables de impactos fuera de $H$. Son distintos porque la fila tiene a lo sumo $K<p$ índices. El impacto se escribe $z+k_p q$ con $0\le k_p\le K$.

Tomamos todos los puntos
$$(X,Y)=(q,z+j q),\qquad 0\le j<K.$$
Son distintos por unicidad del resto al dividir $Y$ por $q$. Hay más de $n^{1+(x-b)/2+\epsilon}$ puntos y sus coordenadas son $O(n)$. En (2) y (3) se permite el factor constante en la altura con la misma cuenta para $h=1$. Marcamos en cada uno los primos elegidos para $(q,z)$. En efecto $Y-a_p\equiv(j-k_p)q\pmod p$, por lo que bastan las pendientes enteras de $-K$ a $K$, distintas para $n$ grande, con $m_p=2K+1\le3K$.

Tomamos $R=\lceil B\log n\rceil$, de exponente $r=(x+1-b)/2<1/2$. En toda muestra de $N$ puntos tenemos $\sum_p\alpha_p=\lceil CB\rceil$. Por Cauchy, el primer término de (2) suma al menos
$$\frac{x\log n}{3K s}C^2 B^2=\frac{xC^2}3\log n.$$
El término sustraído es $O(CB\log n/R)=o(\log n)$. Para $C$ grande falla (2). La cantidad de puntos supera $N$ porque $2r<r+1/2=1+(x-b)/2$. Tenemos por ello una curva de grado $\le R$ que contiene todos los puntos, y por (3) los factores no lineales aportan una fracción evanescente. Alguna recta contiene $\ge n^{1/2+\epsilon/2}$ puntos. Denotemos su población por $M$. Si es vertical, para cada $p$ las segundas coordenadas de los puntos marcados ocupan a lo sumo $3K$ residuos, pues $X$ está fijado. Se aplica directamente el argumento de la criba mayor al final de esta sección, usando las segundas coordenadas distintas, todas las marcas y $\log(O(n))$ como cota derecha. Da una contradicción para $C$ grande. En lo sucesivo la recta no es vertical y las primeras coordenadas de esos $M$ puntos son distintas.

Escribimos la recta como $Y=(c+aX)/e$, con $e>0$, $\gcd(a,e)=1$ e $a,c,e$ enteros de tamaño polinómico en $n$, por dos puntos enteros. Para $p\nmid e$ llamamos compatible al primo si $c\equiv e a_p\pmod p$. Los primos que dividen $e$ son $O_x(1)$. Si un primo compatible está marcado en la recta, entonces
$$a-e(j-k_p)\equiv0\pmod p$$
por invertibilidad de $X=q$. Para cada pendiente entera $l\in[-K,K]$ con $a-el\ne0$, ese entero tiene $O_x(1)$ divisores primos de $S$. En total se obtienen $O_x(K)=o(B)$ primos. Cuando $a=el$ exactamente, el impacto marcado está en
$$z+k_p q=Y-lq=c/e,$$
un punto entero fijo fuera de $H$ si hay alguna marca de esta clase. Tales primos son a lo sumo $B$. Por tanto cada punto de la recta tiene $\ge(C-2)B$ marcas en primos incompatibles.

Sea $\beta_p$ la fracción de puntos de la recta marcados en un primo incompatible $p$. Las primeras coordenadas de esos puntos ocupan a lo sumo $3K$ residuos módulo $p$, ya que cada pendiente $l$ conduce a $(el-a)X\equiv c-ea_p$ con miembro derecho no nulo. Por pares ordenados de primeras coordenadas distintas, como en la criba mayor de Gallagher,
$$\sum_{p\ \mathrm{incompatible}}\left(\frac{\beta_p^2}{3K}-\frac{\beta_p}{M}\right)\log p
\le \log(2Q).$$
En efecto los pares que coinciden módulo $p$ son al menos $(\beta_pM)^2/(3K)-\beta_p M$ y su peso total se acota usando la diferencia de primeras coordenadas. El término negativo es $o(1)$ por $M\ge n^{1/2+\epsilon/2}$ y $s\ll n^x$. Por Cauchy el positivo es al menos $x(C-2)^2\log n/3$, imposible para $C$ suficientemente grande. Esto concluye la prueba.

## 4. Límite de concentración angular bajo saturación

Sea ahora $c_n\to1/e$ y supongamos cubierto $[1,n]$ salvo $o(n)$ posiciones con los primos admisibles. Elegimos
$$1/e<u<v<1/2,\qquad 1/2<b<1,\qquad 0\le \alpha<u,\qquad 2v<b+\alpha.$$
La letra $\alpha$ designará solo el exponente de levantamiento. Sea $Q_*$ cualquier conjunto de primos entre $n^b$ y $2n^b$ con $|Q_*|=n^{b-o(1)}$. Para cada $q\in Q_*$ tomamos un representante $0\le z_q<q$ de una clase **arbitraria**, que puede ser la empleada por la cobertura o cualquier alternativa. Para cada primo $n^u<p\le n^v$ elegimos cualquier conjunto $\Lambda_p$ de residuos módulo $p$, con tamaño $\ge\kappa p$ para $\kappa>0$ fija. Escribamos
$$
J=\lfloor n^\alpha\rfloor,\quad m_p=|\Lambda_p+\{0,\ldots,J-1\}|,\quad
\beta_p=\frac{\#\{q\in Q_*:(z_q-a_p)q^{-1}\bmod p\in\Lambda_p\}}{|Q_*|}.
$$
Aquí $a_p$ es la clase de $p$ usada en la cobertura. Se cumple
$$
\boxed{\sum_{n^u<p\le n^v}\frac{\beta_p^2\log p}{m_p}
\le\left(\frac83(b+\alpha)+o(1)\right)\log n.}\tag{4}
$$
Para $b>2v$ se puede tomar $\alpha=0$, sin restricción geométrica sobre $\Lambda_p$. En particular, en el régimen $b>2/e$ se puede escoger una franja fija inmediatamente por encima de $1/e$ para la cual vale esta conclusión. Para $b$ próximo a $1-1/e$, o incluso tan próximo a $1/2$ como se desee, se permite $\alpha>0$ con $v-u$ suficientemente pequeño. Si cada $\Lambda_p$ es un intervalo cíclico o una unión de un número acotado de ellos, entonces $m_p=(1+o(1))|\Lambda_p|$ por $\alpha<u$.

**Prueba.** Si falla (4) en una subsucesión con holgura fija, ponemos
$$D=\frac1{\log n}\sum_p\frac{\beta_p^2\log p}{m_p},\qquad
L(q)=\frac1{\log n}\sum_{p:\,(z_q-a_p)/q\in\Lambda_p}\frac{\beta_p\log p}{m_p},$$
interpretando la división en el cuerpo finito. Las puntuaciones $L(q)$ tienen media $D$ y cota uniforme $O_\kappa(1)$ por Mertens. Por tanto para $\delta>0$ fijo tan pequeño como se requiera, una fracción positiva tiene $L(q)\ge D-\delta$. Tomamos para esos primos los puntos $(q,z_q+jq)$ con $0\le j<J$, de altura $O(n^{b+\alpha})$. Cada punto hereda las marcas de su primo en la definición de $L(q)$, con pendientes en el conjunto engrosado de tamaño $m_p$.

Ponemos $h=b+\alpha$ y escogemos $v<r<h/2$, $R=\lfloor n^r\rfloor$. Para cualquier muestra de $N$ puntos con proporciones de marcas $\alpha_p$, Cauchy da
$$
\frac1{\log n}\sum_p\frac{\alpha_p^2\log p}{m_p}\ge\frac{(D-\delta)^2}{D}>\frac{8h}{3}
$$
con holgura fija. El error sustractivo de (2) es $O(n^{v-r}\log n)$. Como hay $n^{h-o(1)}$ puntos, la curva de §2 contiene todos ellos y (3) proporciona una recta con $M\ge n^{h-r-o(1)}$ puntos. Esta recta no es vertical por $h-r>\alpha$, y $h-r>v$.

Con la notación de la recta en §3 los primos divisores de $e$ tienen masa recíproca $o(1)$. Esta vez **también todos los compatibles** tienen masa $o(1)$. En efecto fuera de una posible raíz entera el valor no nulo $em-c$ es de tamaño polinómico en $n$, por lo que solo tiene un número acotado de divisores primos mayores que $n^u$. Los pares ordenados de aciertos compatibles tienen por ello suma $O(W+n^{2v})=o(n)$, con $W=o(n)$ la redundancia global. Por el resto chino su suma equivale a $n$ veces el cuadrado de la masa salvo $o(n)$. En consecuencia el coste total de eliminar estos primos de $L(q)$ es $o(1)$ uniformemente, debido a $m_p\ge\kappa p$. Aplicando Cauchy a la muestra de puntos de la recta con los incompatibles restantes se conserva la cota inferior $8h/3$ con holgura. Sin embargo la criba mayor al final de §3, con $m_p$ en vez de $3K$ y $M\gg n^{v+\epsilon}$ para algún $\epsilon>0$, da la cota superior $b+o(1)$ tras dividir por $\log n$. Esto prueba (4).

**Lectura de (4).** Por ejemplo, si $u=0.37,v=0.39,b=0.632,\alpha=0.16$, para cualquier elección de intervalos cíclicos de longitud $\lceil p/1000\rceil$ obtenemos
$$\frac{\sum_p(\beta_p^2/p)\log p}{\sum_p(\log p)/p}
\le \frac{8(0.792)}{3\cdot1000\cdot0.02}+o(1)=0.1056+o(1).$$
Si las longitudes son $o(p)$ uniformemente y hay un número acotado de intervalos por primo, se deduce que esta media cuadrática es $o(1)$ agrandando primero los intervalos hasta una proporción fija arbitrariamente pequeña.

## 5. Qué queda abierto

Para cada $p,q$, los aciertos comunes en la clase de $q$ se localizan exactamente mediante las pendientes $-j$ con $1\le z_q+jq\le n$. Cuando $b>1-x$, esas pendientes forman una fracción evanescente de los residuos módulo $p$. El control superior de (1) y (4) no obliga a ocupación suficiente de esa fracción concreta. Un ejemplo que exige cuidado al buscar una cota inferior por momentos de Fourier es tomar las clases de todos los primos de ambas franjas en $-n$. Entonces $pq>2n$ para $n$ grande, y no hay un solo acierto común en $[1,n]$, aunque el único punto causante de la alineación perfecta esté fuera del intervalo. La saturación en toda la banda de primos pequeños prohíbe un centro único de masa fija por la prueba de §4, pero excluir esa situación no basta para una cota inferior uniforme. Estas conclusiones no mejoran por sí solas $1/e$.
