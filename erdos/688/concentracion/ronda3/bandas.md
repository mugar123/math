# Franjas parciales y excepciones distintas en cada fila

Intervalos, ronda 3. Demostración escrita y [certificado racional](bandas.py), sin formalización Lean. Estas condiciones necesarias de cobertura no presuponen que las clases se hayan elegido por una fórmula común.

## 1. Tres consecuencias concretas

Fijamos $c=0.36$, $U\le10^{-5}n$ huecos y $n$ suficientemente grande. Escribamos $d(m)$ para los aciertos hasta $\sqrt n$ y $j_x(m)$ para los aciertos hasta $n^x$.

* En **más de $n^{0.725}$ posiciones** hay al menos tres aciertos hasta $n^{0.412}$. Esto sigue valiendo si en cada fila de un primo de esa franja se ignora un conjunto diferente de hasta el 2 % de sus puntos, siempre que tenga norma de Fourier a lo sumo $n^{0.087}$ en los índices de esa fila.
* En las filas hasta $n^{3/7}$ se puede ignorar hasta el **24 %** de cada fila con norma de Fourier a lo sumo $n^{0.071}$. Todavía hay más de $n^{0.714}$ posiciones con tres aciertos no ignorados. Para el corte $n^{0.42}$ son admisibles el 14 %, norma $n^{0.079}$ y más de $n^{0.719}$ posiciones. Los conjuntos ignorados pueden depender de todas las clases, incluso de las de otros primos.
* Tras suprimir **cualquier** subconjunto de los primos pequeños de suma recíproca $\le0.001$, en más de $n^{0.679}$ posiciones el producto de los aciertos restantes hasta $\sqrt n$ supera $n^{2.005}$. En esos puntos puede exigirse además $d(m)<n^{0.161}$. En particular se excluye cualquier perfil que, salvo esa masa de primos excepcionales, elija las clases como raíces de un polinomio entero común no nulo de grado dos y altura $\le n^{0.004}$. Los primos mayores que $\sqrt n$ quedan completamente libres. El resultado usa los pesos de la sección 5.

Por norma de Fourier de un subconjunto de $[1,R]$ entendemos la suma de módulos de los coeficientes de cualquier expansión de su indicador en exponenciales $e(k\theta)$ válida sobre esos índices, con $e(t)=\exp(2\pi it)$. Basta que exista una expansión que cumpla la cota. Una clase de residuos tiene coste uno. Un patrón arbitrario de periodo $M$ cuesta a lo sumo $\sqrt M$ por Parseval en el ciclo de tamaño $M$. Una progresión finita de paso arbitrario cuesta $O(\log(2R))$ al multiplicar una clase por un intervalo, cuyo coste se estima por la suma geométrica. Se pueden sumar estos costes para conjuntos disjuntos. Por ejemplo, la segunda conclusión vale si cada fila usa una unión disjunta de hasta $n^{0.07}$ progresiones de índices, sujeta al límite de densidad. No se requiere periodicidad común ni la misma estructura entre filas.

## 2. Intersecciones sobre conjuntos dispersos

Sea $0.36<x<1/2$, y pongamos

$$\tau(x)=\max(x/3,3x/2-1/2),\qquad b(x)=1-2\tau(x).$$

Para cada $b'<b(x)$, uniformemente en todas las clases y los conjuntos $H$ de cardinal a lo sumo $n^{b'}$, se tiene

$$\sum_{m\in H} j_x(m)d(m)=o(n). \tag{1}$$

Damos una prueba con el lema robusto de espejo.md. Por Cauchy y $\sum_m d(m)^2=O(n)$ basta $\sum_H j_x^2=o(n)$. La diagonal es $O(\sqrt{n|H|})=o(n)$ por Cauchy. Si los pares aportasen $\gg n$ en una sucesión, recorreríamos cada fila de primo $q\le n^x$ de la franja, de longitud $R=n/q+O(1)$, separando los demás primos $p$ hasta $n^x$ en $O(\log n)$ franjas diádicas $(Q,2Q]$, recortadas en los extremos. Dentro de la fila de $q$, cada $p$ induce una clase de índices módulo $p$. Escribimos $s$ para el número de esos primos en la franja y $K=R/Q$. Como $2c>1-c$, tenemos $Q^2>R$ para $n$ grande, y $K\gg n^{1-2x}\to\infty$.

La suma de los $Ks$ sobre filas y franjas es $O(n)$ por Mertens. Por tanto se pueden conservar las parejas fila-franja en que las incidencias sobre $H$ superan $\delta Ks$ con $\delta>0$ fijo pequeño, reteniendo $\gg n$ incidencias en total. El lema robusto de espejo.md asegura en cada una de esas parejas que el número $N$ de índices marcados por $H$ cumple

$$N\gg_\delta\min(Ks^{2/3},K^{3/2}\sqrt s)
\gg_\delta Ks\,n^{-\tau(x)}.$$

Para la segunda desigualdad usamos $s\le 2Q\ll n^x$, $K\gg n^{1-2x}$. Cada índice de cada fila se cuenta en $O(\log n)$ franjas. Por tanto $\sum_H j_x\gg n^{1-\tau(x)}/\log n$, contradictorio con $\sum_H j_x\ll\sqrt{n|H|}$. Esto prueba (1). En particular $b(x)=1-2x/3$ para $x\le3/7$ y $b(0.44)=0.68$.

## 3. Un criterio para subconjuntos arbitrarios de módulos

Sea $S\subset(n^{0.36},n^x]$ cualquier conjunto de primos, y $0\le a_p\le1$ pesos reales. En esta sección los residuos elegidos se denotan por $r_p$. Para cada $p\in S$ sea $A_p$ un conjunto de índices ignorados en la fila $r_p+kp$, renumerada como $k=1,\ldots,R_p$. Escribimos $\delta_p=|A_p|/R_p$ y exigimos norma de Fourier $\le n^\gamma$ con $\gamma<1/2-x$. Definimos

$$J(m)=\sum_{p\in S,\ p\ \mathrm{acierta\ en}\ m} a_p1_{k_p(m)\notin A_p},\qquad
\lambda=\log(25/18),\quad \omega=\log(25/9)-1.$$

Si fuera de $n^{b'}$ puntos, con $b'<b(x)$, se tiene $J(m)\le D$ para $D$ fijo, entonces

$$\boxed{\lambda\sum_{p\in S}\frac{a_p(1-\delta_p)}p\le D(\omega+U/n)+o(1).} \tag{2}$$

La prueba descansa en la identidad

$$\frac1n\sum_m J(m)(d(m)-1)=\lambda\sum_{p\in S}\frac{a_p(1-\delta_p)}p+o(1). \tag{3}$$

En una fila de $p$, restamos de la suma de los indicadores inducidos por los demás primos $q\le\sqrt n$ su media teórica $\lambda_n-1/p$, donde $\lambda_n$ suma los inversos de los primos pequeños. La transformada no normalizada en $[1,R_p]$ de la diferencia tiene norma suprema $O(\sqrt n\log^2 n)$. En efecto, para cada banda $Q<q\le 2Q$ se suman los coeficientes de módulo $1/q$ en frecuencias no nulas separadas por $1/(4Q^2)$. En cada corona de ancho $1/R_p$ hay $O(1+Q^2/R_p)$ frecuencias y la caja tiene transformada $O(R_p/(1+j))$ en la corona de índice $j$. Sumando se obtiene $O((R_p/Q+Q)\log n)$, suficiente porque $R_p\ll n^{0.64}$ y $Q\gg n^{0.36}$. Al pasar al complemento de $A_p$ el coste es a lo sumo $1+n^\gamma$. El error total es $O(n^{x+1/2+\gamma}\log^2 n)=o(n)$. Se reemplaza $R_p$ por $n/p$ a coste $O(n^x)$ y se usa Mertens, lo que demuestra (3). No se emplea ninguna hipótesis de independencia entre los conjuntos ignorados.

Fuera de los puntos excepcionales el sumando de la izquierda de (3) se acota por $D(t_m-1)_+$, donde $t_m$ cuenta todos los aciertos. Sobre las excepciones se aplica (1). Como $\sum_m(t_m-1)_+=(\omega+o(1))n+U$, queda (2).

Para las dos primeras consecuencias de la sección 1 se toma $a_p=1$ en la franja completa y $D=2$. Las tres cotas inferiores de $\lambda(1-\delta)\log(x/0.36)$ para los cortes $0.412,3/7,0.42$ son respectivamente $0.04343,0.04352,0.04354$, superiores a $2(\omega+10^{-5})<0.04333$. Se pueden comprobar con la serie racional de logaritmos usada en el certificado. La conclusión cuenta solo posiciones donde las filas no ignoradas realizan los tres aciertos.

Más generalmente, para un subconjunto $S$ arbitrario basta que $\sum_{p\in S}(1-\delta_p)/p>0.1320$ para exigir tres aciertos fuera de cualquier conjunto de $n^{b'}$ posiciones. Con $a_p=\log_n p$, la misma fórmula controla el producto de los primos no ignorados.

## 4. Primos mayores y masa excepcional

Si no se necesitan conjuntos ignorados en cada fila se puede incorporar el intervalo por encima de $\sqrt n$. Para un subconjunto cualquiera $S$ de primos de $(n^{0.36},n^{0.64}]$, pesos $a_p\in[0,1]$ y $J(m)$ definido como antes sin índices ignorados, se tiene, si $J(m)\le D$ salvo en $n^{0.596}$ posiciones,

$$\boxed{\sum_{p\in S}\frac{a_p}{p}\log\frac{1-\log_n p}{0.36}\le D(\omega+U/n)+o(1).} \tag{4}$$

En efecto, cada acierto de $p\in S$ se multiplica por el número de los demás aciertos $q$ con $pq\le n$. El teorema chino del resto y Mertens uniformemente para $n^{0.36}\le n/p\le n^{0.64}$ producen el miembro izquierdo. El error de redondeo es $o(n)$ antes de normalizar, como en alta.md. Para los puntos excepcionales se aplica el lema (1) de concentracion/ronda2/RESULTADOS.md con exponente $0.59696$ y para los demás se usa la redundancia.

En particular, si $S$ son todos los primos hasta $n^x$ en la franja admisible salvo una familia de suma recíproca $\mu$, con $a_p=\log_n p$, el miembro izquierdo es al menos

$$\int_{0.36}^x\log\frac{1-u}{0.36}\,du-0.21\mu+o(1),$$

pues $u\log((1-u)/0.36)$ tiene derivada $\log((1-u)/0.36)-u/(1-u)$, decreciente, y su tangente en $0.37$ está por debajo de $0.21$ hasta $0.64$. De aquí se excluyen las siguientes familias de elecciones de raíces de un mismo polinomio entero no nulo de grado $d$ y altura $\le n^{0.001}$, sobre los primos de $S$. Los restantes módulos son arbitrarios.

| $x$ | $d$ | Masa excepcional $\mu$ permitida | Cota inferior de la integral |
|---|---:|---:|---:|
|0.45|2|0.008|0.04513|
|0.52|3|0.024|0.07014|
|0.64|4|0.007|0.08823|

Se usa $D=d+0.002$ por $|F_n(m)|\le(d+1)n^{d+0.001}$ y se exceptúan las raíces enteras. En las tres filas el límite inferior tras restar $0.21\mu$ supera $(d+0.002)(\omega+10^{-5})$. Para el grado cinco véase alta.md.

## 5. Una cota cuadrática con muchos puntos excepcionales

En los intervalos de extremos $0.36,0.39,0.41,0.44,0.50$ usamos la tabla siguiente con las convenciones de alta.md. Cada fila representa $(a+bu+dv)/10^5$ en los exponentes de los dos primos, con promedio de las dos orientaciones si $i=j$. No se cuentan pares entre dos primos del cuarto intervalo.

| $ij$ | $a$ | $b$ | $d$ |
|---|---:|---:|---:|
|00|−430110|0|1256790|
|01|−626188|789232|936425|
|11|−480873|0|1338443|
|02|−176131|145125|426479|
|12|−85249|345554|27507|
|22|61194|0|13753|
|03|−63932|−72563|455191|
|13|239607|−300174|32150|
|23|153451|−13754|−32151|

Sea $B(Z)$ la suma sobre los pares de un conjunto $Z$ de primos pequeños. El programa bandas.py verifica los 94 perfiles de cardinal al menos dos y presupuesto de exponentes $2.005$ mediante el mismo principio de pendientes de alta.py. Se obtiene

$$\sum_{p\in Z}\log_n p\le2.005\quad\Longrightarrow\quad B(Z)\le2.005(|Z|-1)_+.$$

Para el conjunto de todos los aciertos pequeños en $m$, la suma de $B$ sobre $m$, dividida por $2.005 n$, supera $\omega+0.00038$ para $n$ grande. El certificado calcula las integrales exactas con intervalos racionales, ahora sin recorte triangular porque todos los productos son $\le n$. Los pesos tienen módulo a lo sumo 2, por lo que suprimir los primos de suma recíproca $\le0.001$ reduce el coeficiente en a lo sumo $2\cdot0.001\lambda/2.005+o(1)<0.00033$. Queda un margen superior a $10^{-5}$.

Todo par contado tiene un primo hasta $n^{0.44}$. Si solo en un conjunto de hasta $n^{0.679}$ puntos excediese el producto el límite $n^{2.005}$, salvo quizá en los puntos de $d\ge n^{0.161}$, la unión de ambas excepciones tendría tamaño $\le n^{0.679}+O(n^{0.678})$ por la energía de $d$. La contribución total en esa unión sería $o(n)$ por (1) con $0.679<b'<0.68$. En los demás puntos la suma se controla por $2.005$ veces la redundancia, imposible por el margen. Esto demuestra la tercera consecuencia anunciada.

Los criterios de esta nota admiten residuos arbitrarios en los primos no seleccionados y errores elegidos después de conocer la configuración. Sigue pendiente demostrar que alguna de estas restricciones falla necesariamente para toda elección de clases.
