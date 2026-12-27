# Dos pasos desde una intersección

Codex, unión local. Demostración escrita, con [revisión independiente](revisiones/abanicos.md). Sin formalización en Lean.

## Resultado

Sea $K$ grande, $Q=K^3$, $L=K^4$ entero. Para cada primo $Q<q\le 2Q$ elijamos una clase $b_q\bmod q$, y sea $V$ la unión en $[1,L]$. Para cada $\beta<1/1.675131$ positivo y $\epsilon>0$ vale

$$|V|\gg_{\epsilon,\beta} K^{(5+\beta)/2-\epsilon}.$$

Así para OneEighth se obtiene incondicionalmente $|V|\ge L^{0.69962}$ para todo $L$ suficientemente grande, tomando por ejemplo $\beta=0.596965$. Aún no se alcanza la escala lineal. La prueba usa solo una franja diádica.

Usamos dos resultados externos. Para $n$ rectas distintas del plano, el número de puntos en al menos $d\ge 2$ rectas es $O(n^2/d^3+n/d)$ por Szemerédi–Trotter. Usamos asimismo la desigualdad de Katz y Tao para proyecciones racionales en la formulación de Green y Ruzsa y de Pohoata y Zakharov [1]. Para cada $\beta$ como arriba existe un conjunto finito $R$ de racionales tal que si $G\subset\mathbb Z^2$ tiene ordenadas distintas entonces

$$|G|^\beta\ll\max_{t\in R}|\{x+t y:(x,y)\in G\}|.$$

Podemos suponer $0,1\notin R$ trasladando todos los parámetros por un entero y cambiando la primera coordenada de $G$. Fijamos un entero $B$ que elimina los denominadores en $R$ y en $R'=\{t/(t-1):t\in R\}$.

En la demostración $A\lesssim D$ significa que para todo $\eta>0$ vale $A\ll_\eta K^\eta D$. Calculamos por contradicción en una sucesión con $|V|=K^{1+m+o(1)}$ para $m<(3+\beta)/2<1.8$. Las letras $o(1)$ se refieren a esta sucesión. Por la cota trivial de longitud de una fila, $m\ge 0$.

## 1. Rectas y grados altos

Una familia de filas de paso $q$ en un intervalo de longitud $O(QJ)$, una por cada primo considerado, con $K\le J\le 2K^{1.4}$, tiene grados $d(x)$. Para $D\gg J$ con $D/J\to\infty$ se cumple

$$\sum_{d(x)> D} d(x)\ll Q^2 J/D^2+Q. \tag{1}$$

En efecto, sea $\theta$ uniforme en el círculo. Seleccionamos $q$ si $\|q\theta\|\le 1/(10J)$ y $\|\theta\|>1/(2Q)$. La probabilidad es $\gg 1/J$ para cada $q$. Los enteros $a_q$ más próximos a $q\theta$, usando $\theta\in[0,1)$, satisfacen $0<a_q<q$. Las fracciones $a_q/q$ son distintas, distan entre sí al menos $1/(4Q^2)$ y están a distancia $O(1/(QJ))$ de $\theta$. Hay $O(Q/J)$ primos seleccionados. Bajo $x\mapsto(x,\{\theta x\})$, cada fila seleccionada está en $O(1)$ rectas de pendiente $\theta-a_q/q$, pues en $O(J)$ pasos se enrolla $O(1)$ veces. Se conservan las incidencias y las rectas de primos distintos tienen pendientes distintas.

Para cada $x$ con $d(x)>D$, la esperanza del número de incidencias seleccionadas es $\gg d(x)/J$. Descontando los sucesos en que dicho número es menor que $cD/J$ con $c$ suficientemente pequeño, sigue siendo $\gg d(x)/J$. Para esos puntos, sean $M$ su número, $I$ las incidencias seleccionadas y $n$ el número de rectas. Tenemos $M\le I/(cD/J)$ y por Szemerédi–Trotter $I\ll (Mn)^{2/3}+M+n$. Absorbiendo $M$ y despejando se obtiene $I\ll n^2/(D/J)^2+n$. Por tanto el total esperado es $O((Q/J)^2/(D/J)^2+Q/J)$, lo cual prueba (1).

## 2. Elección de las intersecciones

Tomamos $x$ en $[L/3,2L/3]$. Las incidencias en este intervalo son $\gg KQ/\log K$ por el teorema de los números primos. Podemos descartar los $x$ de grado superior a $K^{1.5+o(1)}$ con pérdida despreciable por (1), usando por ejemplo el umbral $K^{1.5}\exp(\sqrt{\log K})$. Por franjas diádicas quedan $X$ puntos con grados en $[d,2d]$ y $Xd\gtrsim KQ$. En particular $d\gtrsim K^{3-m}$ y $d\lesssim K^{1.5}$. Sean $\mathcal P$ las ternas $(x,q,r)$ de dichos puntos con dos primos incidentes distintos, en orden. Entonces

$$P=|\mathcal P|\asymp Xd^2\gtrsim K^{7-m}.$$

Cada pareja ordenada aparece a lo sumo una vez, porque $qr>L$.

Para cada terna tomamos $u,v$ múltiplos positivos de $B$ a lo sumo $c_0 K$, con $c_0>0$ fijo tan pequeño que $x+t u q,x+t'v r$ caen en $[1,L]$ para $t\in R\cup\{1\}, t'\in R'\cup\{1\}$. Definimos

$$y=x+u q,\qquad z=x+v r,\qquad \nu=x+u q+v r.$$

Hay $T\asymp PK^2$ quíntuplas $(x,q,r,u,v)$. Para $\nu$ fijo, la pareja $(x,y)$ recupera toda la quíntupla por factorización única de $y-x$ y $\nu-y$, cuyos cofactores son menores que $Q$.

## 3. Segundo momento de la suma

Sea $N_\nu$ la multiplicidad. Demostraremos

$$\sum_\nu N_\nu^2\lesssim P K^{5.5}. \tag{2}$$

Mayoramos los indicadores de $u/B,v/B$ por pesos suaves no negativos en $[-C K,C K]$ con transformada $D$ que satisface $|D(t)|\ll K(1+K\|t\|)^{-5}$. Sirve la convolución de cinco intervalos enteros simétricos de longitud $O(K)$, multiplicada por una constante grande y dividida por $K^4$. Por Parseval basta acotar la integral del cuadrado del módulo de

$$F(\theta)=\sum_{(x,q,r)\in\mathcal P} e(\theta x)D(B\theta q) D(B\theta r),\qquad e(t)=\exp(2\pi i t).$$

Si $\|B\theta\|<1/(4Q)$, ambos factores decaen como $K(1+KQ\|B\theta\|)^{-5}$ y se obtiene $O(P^2 K^4/L)=O(P^2)\lesssim P K^{5.5}$, pues $P\ll KQ d$. Para $1/(4Q)\le\|B\theta\|\le1/(2Q)$, puede haber $q$ cercanos a $2Q$ con $B\theta q$ cerca de un entero no nulo. Separamos en todo el complemento del arco pequeño los $q$ para los que el entero más cercano a $q\alpha$, $\alpha=\{B\theta\}$, sea $0$ o $q$. Tales factores tienen tamaño $O(K^{-4})$ y su aportación puntual total a $F$ es $O(P K^{-3})$.

Para los restantes, agrupamos las parejas por $H$ diádico comparable a $1+K\max(\|q\alpha\|,\|r\alpha\|)$. Hay $O(QH/K)$ primos posibles por separación de fracciones como en (1). Sus imágenes bajo $x\mapsto(x,\{\alpha x\})$ se descomponen ahora en $O(H)$ rectas por primo. El número de rectas es $n\ll K^2H^2$. El número total de incidencias de los primos considerados es $O(K^3 H)$. Contando las parejas incidentes en puntos de grado a lo sumo $K^{1/2}$ por esta última cota y los grados mayores por Szemerédi–Trotter con grado truncado en $2d$, obtenemos a lo sumo

$$O(K^{3.5} H+n^2/K^{1/2}+nd)\lesssim K^{3.5}H^4$$

parejas. En el uso de Szemerédi–Trotter se conservan solo las incidencias reales. Basta que la cantidad de puntos de grado al menos $s$ esté mayorada por la de puntos incidentes en al menos $s$ rectas. Multiplicando por $O(K^2 H^{-5})$ y sumando resulta $|F|\lesssim K^{5.5}$ fuera del arco pequeño.

Finalmente $\int|F|\ll P$. Para cada pareja se tiene $\int |D(q\alpha)D(r\alpha)|d\alpha\ll1$. En efecto, los $\alpha$ con ambas distancias a enteros $O(H/K)$ están dentro de intervalos de longitud $O(H/(KQ))$ alrededor de fracciones $a/q$ con $\|ra/q\|=O(H/K)$. Hay $O(QH/K)$ de ellas por coprimalidad. Multiplicando la medida $O((H/K)^2)$ por $O(K^2H^{-5})$ y sumando se obtiene la afirmación. La combinación de las cotas prueba (2).

## 4. Colisiones después de etiquetar

Etiquetaremos un entero $w$ por $i(w)=\lfloor C K\{\gamma w\}\rfloor$ con $\gamma$ uniforme en el círculo y $C$ una constante grande. Para un subconjunto fijo de $T-o(T)$ quíntuplas, el número esperado de pares ordenados que coinciden en

$$(\nu,i(x),i(y),i(z))$$

será $\lesssim T K^{1.5}$. Explicamos el recorte y la estimación.

En el plano de coordenadas $(x,y)$ para $\nu$ fijo, la longitud de una recta significa el número de puntos de la configuración en ella. Las verticales tienen longitud $O(dK)\lesssim K^{2.5}$, pues basta elegir $q,u$. En pendiente uno, $u q$ es constante, quedan fijos $u,q$ y hay $O(K)$ posibilidades para $x$.

Para una pendiente reducida $a/b\ne1$, $b>0$, sea $H$ diádico con $H\le\max(|a|,b)<2H$. Si $H\le K^{0.4}$, el valor constante en la recta es

$$w=b y-a x=(b-a)x+b u q.$$

En particular $|w|\ll HL$ y $w\equiv (b-a)b_q\pmod q$. Aplicamos (1) a estas filas de $w$ con $J=HK$ y $D=K^{1.5}H \exp(\sqrt{\log K})$. Por cada incidencia $(w,q)$ hay $O(K/H)$ parejas $(x,u)$ posibles. En efecto, escribiendo $x=b_q+t q$ se fija $(b-a)t+b u$, con coeficientes coprimos, el mayor en valor absoluto $\gg H$ y ambas variables en intervalos de tamaño $O(K)$. Cada $(x,q,u)$ da $O(d K)$ quíntuplas. Por tanto la proporción para esta pendiente con grado del centro $w$ mayor que $D$ es

$$\ll \frac{(Q^2 J/D^2+Q)(K/H)dK}{Xd^2 K^2}
\ll (\log K)^{O(1)}\left(\frac Q{D^2}+\frac1{KH}\right),$$

usando el recuento por franjas $Xd\gg KQ/(\log K)^2$. Sumando para $O(H^2)$ pendientes en cada franja, el coste es $o(1)$. Tras eliminar todas esas quíntuplas, como para $\nu$ fijo cada $(x,q,u)$ determina $v,r$ por factorización de $\nu-x-u q$, las rectas de esas pendientes tienen longitud $\ll D K/H\lesssim K^{2.5}$. Para $H>K^{0.4}$ basta $|V|\lesssim K^{1+m}$ pues la pendiente no es cero.

Para dos puntos distintos de igual $\nu$ en una recta de altura $H$, la probabilidad de colisión de las etiquetas es

$$\ll K^{-2}+(KH)^{-1}.$$

En efecto, la diferencia de coordenadas es un múltiplo entero no nulo de $(b,a)$ con $a,b$ coprimos, admitiendo $(0,1)$ para la vertical. El múltiplo se absorbe en el parámetro aleatorio. Deben cumplirse $\|b\gamma\|,\|a\gamma\|\le 1/(CK)$. Usando la mayor coordenada en valor absoluto como denominador y la coprimalidad, se obtienen $O(1+H/K)$ intervalos de longitud $O(1/(HK))$.

El término $K^{-2}$ y las alturas $H\ge K$ cuestan $\lesssim PK^{3.5}\asymp TK^{1.5}$ por (2). Para el otro término usamos que, con $N$ puntos del plano, las parejas distintas en $O(H^2)$ direcciones y en rectas de longitud máxima $A$ son

$$O(H N^{3/2}+N A).$$

En efecto, las rectas de longitud a lo sumo $\sqrt N/H$ aportan $O(H N^{3/2})$ contando por dirección. Para las demás, agrupadas por longitudes diádicas $s\ge2$, la versión dual de Szemerédi–Trotter da $O(N^2/s^3+N/s)$ rectas de longitud al menos $s$. La suma da la cota, también si $\sqrt N/H<2$.

Dividiendo por $KH$ y sumando en $\nu$, el primer término aporta por franja

$$K^{-1}\sum N_\nu^{3/2}\le K^{-1}(T\sum N_\nu^2)^{1/2}\lesssim TK^{0.75}.$$

El segundo aporta $\lesssim TK^{1.5}$ si $H\le K^{0.4}$ y $\lesssim T K^{m-0.4}$ en caso contrario. Sumando las franjas y la diagonal queda probada la estimación esperada.

## 5. Etiquetas y proyecciones

Elegimos $C$ suficientemente grande en función de las constantes anteriores. Se puede fijar $\gamma$ tal que la cota de colisiones se mantenga con un factor constante y queden $\gg T$ quíntuplas con dos propiedades.

* Para cada primo $p=q,r$ de la quíntupla, se tiene $\|j p\gamma\|>4/(CK)$ si $1\le j\le 3K$. La probabilidad de fallo por quíntupla es $O(1/C)$ por la unión de sucesos.
* Cada una de las etiquetas de los puntos $x+t u q$, $x+t'v r$ para $t\in R$, $t'\in R'$ contiene $\lesssim K^m$ puntos de $V$. En efecto, para cada punto fijo de $V$ la ocupación esperada de su etiqueta es $\le 1+2|V|/(CK)$, usando la diferencia con los demás puntos. Basta descartar las ocupaciones mayores que una constante suficientemente grande por esa esperanza superior, usando Markov y la finitud de los parámetros.

La elección simultánea se deduce aplicando Markov al número descartado y a las colisiones. Dentro de cada triple de etiquetas de $x,y,z$, la primera propiedad garantiza que $q$ determina $x$ por la clase de $q$ y que $x,y$ tienen a lo sumo una posibilidad de $u$ dado $q$ y esas etiquetas, pues dos valores de $u$ producirían dos puntos de la misma etiqueta. Análogamente $r$ determina $x,v$. Además para $t$ racional fijo, conocer las etiquetas de $x,y$ restringe la etiqueta de $(1-t)x+t y$ a $O_t(1)$ posibilidades, por la cantidad finita de ramas al dividir por el denominador en el círculo. Lo mismo vale para $x,z$.

Fijado $t\in R$, ponemos $t'=t/(t-1)$. Dentro de cada triple de etiquetas se conocen a lo sumo $\lesssim K^{2m}$ pares de valores

$$(A_t,B_t)=(x+t u q,x+t'v r).$$

El par determina $\nu$ por $A_t/t+B_t/t'=\nu$. Eliminamos en cada triple de etiquetas las quíntuplas cuyo par está representado menos de $\lambda=K^{6-3m-\rho}$ veces, para algún $t\in R$, con $\rho>0$ arbitrariamente pequeño fijo. El coste total es $\lesssim K^{3+2m}\lambda=o(T)$.

Para cada cuaterna $(\nu,i(x),i(y),i(z))$ antes de esa eliminación sea $N$ el tamaño de su fibra y $N'$ el tamaño después. Podemos desechar las fibras con $N'<N/2$ a coste adicional $o(T)$. En una fibra conservada, los pares $(x,u q)$ de las quíntuplas supervivientes tienen ordenadas distintas, pues $u q$ determina $q,u$, después $x$ por la etiqueta, y por último $v r=\nu-x-u q$ determina $v,r$. Cada proyección $A_t$ toma a lo sumo $N/\lambda$ valores, porque en la fibra $A_t$ determina $B_t$ y las $\lambda$ representaciones previas del par están todas en esa fibra. Katz y Tao da

$$N^\beta\ll N/\lambda,\qquad N\gg\lambda^{1/(1-\beta)}.$$

Por tanto las colisiones son $\gg T\lambda^{1/(1-\beta)}$. Comparando con la sección 4 se tiene $6-3m-\rho\le 1.5(1-\beta)$. Haciendo tender $\rho$ a cero se obtiene $m\ge (3+\beta)/2$, contradicción.

## Fuentes

[1] C. Pohoata y D. Zakharov, *Generalized Arithmetic Kakeya*, pp. 1–2, [arXiv:2411.13395](https://arxiv.org/abs/2411.13395). Se usa la formulación unidimensional del exponente conocido de Katz y Tao. El paso de entropías a cardinales se obtiene con la medida uniforme cuando la segunda coordenada es inyectiva. Véase también N. Katz y T. Tao, *New bounds for Kakeya problems*, §§3–4, [arXiv:math/0102135](https://arxiv.org/abs/math/0102135).
