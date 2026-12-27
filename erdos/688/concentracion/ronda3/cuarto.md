# Cuarto momento de bloques más cortos que todos los periodos

Resultado escrito para clases arbitrarias. No prueba una mejora estricta de $1/e$. La conclusión se aplica a los puntos donde dos primos inciden simultáneamente, con su multiplicidad. El parámetro de bloques permite hacer variar las excepciones en cada ventana dentro de una misma fila.

## Lema de promedio simultáneo

Sean $2\le K\le P\le n$, $1\le R\le n$ enteros, $S$ cualquier conjunto de primos entre $K$ y $P$, y $a_p$ clases arbitrarias. Sean $|c_p|\le1$ y $\theta_p\in\mathbb R$ arbitrarios, fijos al recorrer los pasos. Con $e(t)=\exp(2\pi it)$ ponemos
$$
F_r(x)=\frac1K\sum_{1\le j\le K}\sum_{p\in S,\ p\nmid r}
 c_p e(j\theta_p)\left(1_{x+jr\equiv a_p\ (p)}-\frac1p\right).
$$
Para todo $\epsilon>0$ vale
$$
\boxed{\sum_{1\le r\le R}\frac1n\sum_{1\le x\le n}|F_r(x)|^4
\ll_\epsilon n^\epsilon
\left[\frac R{K^2}+\left(\frac PK\right)^3
\left(\frac1K+\frac{PR}n\right)\right].} \tag{1}
$$
La normalización solo divide por $n$, sin promedio en el paso $r$. Este recorre todos los enteros, no solo los primos. En particular se permite restringirse a **una clase arbitraria de orígenes para cada paso** sin pagar un factor adicional. Los coeficientes pueden incorporar pesos arbitrarios de valor absoluto a lo sumo uno que dependan simultáneamente de $p,r$ si se mantienen fijas las fases $\theta_p$.

### Demostración

Para cada $p\nmid r$ cambiamos la frecuencia aditiva módulo $p$ al representante $1\le k<p$ obtenido al multiplicarla por $r$. Así
$$F_r(x)=\sum_{p\in S,\ p\nmid r}\sum_{1\le k<p}
\frac{c_p}{p} V(\theta_p+k/p) e(k\bar r_p(x-a_p)/p),\qquad
V(t)=\frac1K\sum_{1\le j\le K} e(jt),$$
donde $\bar r_p$ es el inverso de $r$ módulo $p$. El valor absoluto de cada coeficiente es a lo sumo
$$b_{p,k}:=p^{-1}\min(1,(2K\|\theta_p+k/p\|)^{-1}),$$
con valor $1/p$ si la norma es cero. Por espaciado y $p\ge K$,
$$
\sum_{1\le k<p} b_{p,k}\ll(1+\log p)/K,\qquad
\sum_{1\le k<p} b_{p,k}^2\ll1/(pK). \tag{2}
$$

Para mayorar la suma en $x$ usamos un peso no negativo $w(x/n)$, con $w(t)=C(\sin(\pi t/4)/(\pi t/4))^2$ y $C$ suficiente para que $w\ge1$ en $[0,1]$. Su transformada real es triangular y tiene soporte en $[-1/4,1/4]$. Por sumación de Poisson, $n^{-1}\sum_{x\in\mathbb Z} w(x/n)e(\alpha x)$ está acotada por una constante absoluta y se anula si $\|\alpha\|>1/(4n)$. También se deduce directamente periodizando la transformada triangular, cuyos coeficientes de Fourier son absolutamente sumables.

Al desarrollar la cuarta potencia tenemos signos $\sigma_i=1,1,-1,-1$, cuatro parejas $(p_i,k_i)$ y la condición
$$\left\|\sum_{i=1}^4 \sigma_i k_i\bar r_{p_i}/p_i\right\|\le\frac1{4n}.$$
Pongamos $M=\prod_i p_i$, incluso con repeticiones, y $D=\sum_i\sigma_i k_i M/p_i$. Hay un entero $t$ con $|t|\le M/(4n)$ y $rt\equiv D\pmod M$. En efecto basta tomar como $t$ el numerador centrado de la frecuencia anterior escrita con denominador $M$. Por tanto
$$\left\|\sum_i \sigma_i k_i/p_i\right\|\le R/(4n). \tag{3}$$
Además $rt$ está en $[-M/4,M/4]$ y queda determinado por las cuatro parejas. Si $M\nmid D$ es un entero no nulo, luego tiene $O_\epsilon(n^\epsilon)$ divisores posibles $r$, por $M\le n^4$. Esta es la ganancia al sumar sobre los pasos.

En este caso no diagonal fijamos tres parejas, de peso total al sumar todas ellas $\ll(P(1+\log n)/K)^3$ por (2). La cuarta fracción $k/p$ queda en un arco de longitud $R/(2n)$ por (3). Para $Q\le p<2Q$, la separación de las fracciones reducidas es $\ge1/(4Q^2)$, de modo que la suma de sus pesos en el arco es $O(1/Q+QR/n)$ por $b_{p,k}\le1/p$. Sumando las escalas a partir de $K$ resulta $O(1/K+PR/n)$. Esto prueba la segunda contribución de (1), absorbiendo los logaritmos al disminuir el $\epsilon$ de la cota de divisores.

Si $M\mid D$, la suma de las fracciones con signo es entera. Cada primo ha de aparecer al menos dos veces, porque el numerador con denominador común **sin repeticiones** excluye una aparición única. Con dos parejas de primos repetidos, el otro índice de cada pareja se obtiene del primero por la identidad o la reflexión $k\mapsto p-k$. Por Cauchy y (2) el coste es
$$\ll R\left(\sum_{p\in S}\frac1{pK}\right)^2.$$
Si hay un solo primo, tres índices determinan el cuarto y su peso es a lo sumo $1/p$. El coste es $\ll R\sum_{p\in S}(1+\log p)^3/(pK^3)$. Ambas cotas son admisibles.

## Desplazamientos compuestos y clases de residuos en ventanas móviles

Tomemos $K=\lfloor n^b\rfloor$, $P=\lfloor n^u\rfloor$, $R=\lfloor n^v\rfloor$ con $0<b\le u<1$, $0<v<1$ y
$$
\gamma=\min(2b-v,\ 4b-3u,\ 1+3b-4u-v)>0.
$$
Para cada $r\le R$ elijamos un conjunto de orígenes $X_r\subset[1,n]$ con $\sum_r|X_r|=O(n)$. Puede depender de todas las clases. Denotemos por $d_r$ el número de aciertos de $S$ al excluir los $p\mid r$ y por $s_r$ la correspondiente masa recíproca. Para $3\eta<\gamma$, en cada $(r,x)$ elijamos un módulo $t\le n^\eta$ y un subconjunto cualquiera $E_{r,x}$ de sus clases, con libertad de variar ambos incluso al cambiar solamente $x$. Entonces, uniformemente en todas las elecciones,
$$
\frac1n\sum_{r\le R}\sum_{x\in X_r}
\left|\frac1K\sum_{1\le j\le K,\ j\bmod t\in E_{r,x}}
 (d_r(x+jr)-s_r)\right|
\ll_\epsilon n^{(3\eta-\gamma)/4+\epsilon}. \tag{4}
$$
En efecto la expansión de Fourier del indicador de $E$ módulo $t$ tiene norma cuadrática a lo sumo uno. Por Cauchy y Hölder la cuarta potencia de cada media de (4) se acota por
$t\sum_{k=0}^{t-1}|F_{r,k/t}(x)|^4$, donde todas las fases de $F$ son $k/t$ y los coeficientes son uno. Sumamos este mayorante sobre todos los módulos posibles, con coste $O(n^{3\eta})$ por (1). Finalmente pasamos a medias absolutas por Hölder. Si el módulo queda fijado de antemano, basta $2\eta<\gamma$.

En particular si $r$ es primo de una franja fija y $X_r$ es su fila elegida, $\sum_r|X_r|=O(n)$ por Mertens. Cuando $s_r$ está separado de cero y $\eta<b$, en casi todas las ventanas, salvo $o(n)$ de los pares $(r,x)$, los índices que contienen al menos un acierto de los otros primos ocupan $(1-o(1))t$ clases **para todos** los $t\le n^\eta$. Para verlo se elige el módulo que maximiza la proporción de clases ausentes y se toma $E$ como esas clases. El lado interior de (4) es $s_r(|E|/t+O(t/K))$. La misma afirmación sigue siendo cierta si en todas las ventanas juntas se borran $o(nK)$ incidencias, contando por separado cada ventana.

## Consecuencia en la frontera de capacidad

Supongamos que en una sucesión se cubre salvo $o(n)$ posiciones con corte $c_n\to1/e$. Fijamos
$$
S=\{p\text{ primo}:n^{0.36788}<p\le n^{0.3679}\},\qquad
r\in S,\qquad X_r=\{x\le n-Kr:x\equiv a_r\pmod r\}.
$$
Se tiene $1/e<0.36788$ y $s_r\to\log(0.3679/0.36788)>0$. Se pueden tomar, por ejemplo, los siguientes pares de exponentes.
|$b$|$\eta$|$\gamma$|
|---|---|---|
|0.28|0.00015|0.0005|
|0.36|0.079|0.2405|
|0.3678|0.087|0.2639|

Al calcular $\gamma$ en la tabla se toma $u=v=0.3679$. Ninguna ventana alcanza un periodo completo de un primo de $S$. La restricción del origen cerca del extremo cuesta $O(K|S|)=o(n)$. Entre los $j$ de cada ventana marcamos aquellos para los que $d_r(x+jr)>0$. En total hay $o(nK)$ marcas. En efecto, cada posición cubierta por $d\ge2$ primos de $S$ da a lo sumo $Kd\le 2K(d-1)$ marcas y la redundancia es $o(n)$ por capacidad. Así en casi todas las ventanas hay $o(K)$ marcas. Sin embargo sus pesos $d_r$ suman $(s_r+o(1))K$ y se reparten casi uniformemente módulo todos los $t\le n^\eta$ por (4).

Incluso se pueden limitar las marcas a posiciones con un número de aciertos de $S$ que tienda a infinito. Basta descartar las incidencias en puntos con $2\le d\le D_n$ para $D_n\to\infty$ suficientemente lento. Cuestan $\le KD_n\sum_m(d(m)-1)_+=o(nK)$ incidencias. No sería correcto sustituir la redundancia por el segundo momento de los grados.

La dificultad que subsiste es que un conjunto escaso de índices puede ocupar muchas clases módulo todos los enteros pequeños. La conclusión nueva controla simultáneamente ventanas muy cortas y módulos adaptativos dentro de cada una, pero no da una cota lineal del tamaño del soporte.
