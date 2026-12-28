# A · Criba inversa sobre dos proyecciones en una fila larga

**Propuesta para discutir, sin ejecutar.** Atacaría la igualdad en $1/e$ directamente en tres franjas de masa fija. Cambio el orden de los primos para que repetir dos direcciones sobre dos proyecciones distintas tenga una señal que supere el error de una unidad por pareja. La desigualdad propuesta sigue abierta. Las rutas que siguen parten de la raíz de Erdos688.

## Qué habría que estimar

Tomar $R,P,T$ en los intervalos de exponentes $(.368,.369],(.370,.371],(.490,.493]$ de $n$, respectivamente, con masas recíprocas $s,a,b$. Elegir una clase por primo. En cada fila de $r\in R$ escribir sus sitios en orden con índices $1\le j\le N=n/r+O(1)$. Las clases de $P,T$ inducen por inversión de $r$ clases $X_p,Y_q$ en los índices. Sean $d,t$ sus grados respectivos. Para $H$ grande **fijo** poner
$$
 w(j)=1/d(j)\quad\text{si }d(j)\ge H,\ t(j)\le10d(j),\qquad
 w(j)=0\quad\text{en otro caso}.
$$
Con $I_-,I_+$ el primer y último cuarto de los índices y $p,p'\in P$, poner
$$
 \pi_r(p,p')=\frac1{bN^2}\sum_{q\in T}q
  \left(\sum_{j\in I_-\cap X_p\cap Y_q}w(j)\right)
  \left(\sum_{j'\in I_+\cap X_{p'}\cap Y_q}w(j')\right).
$$
Cada paréntesis tiene a lo sumo un sitio, pues $pq>N$. Si $p=p'$ el sumando es cero.

Mi **único objetivo** sería, con las mismas clases originales para todas las filas,
$$
 \lim_{H\to\infty}\limsup_{n\to\infty}\sup_{\rm clases}
 \frac1s\sum_{r\in R}\frac1r\sum_{p,p'}pp'\pi_r(p,p')^2=0.             \tag{A}
$$
Para la aplicación bastaría una cota estrictamente menor que $1/(256a_\infty^2)$ para un $H$ fijo, $a_\infty=\log(.371/.370)$. Es una condición suficiente, posiblemente demasiado fuerte.

**Por qué importaría.** Una sucesión crítica de coberturas tendría exceso total $W=o(n)$ por capacidad. En los sitios con grado conjunto $D\ge2$ de las tres franjas vale la sincronización de `research/packets/compatibilidad_listas/a/informe.md`, (A1), con las franjas presentes. Solo usa masas de límites positivos, $W=o(n)$ y $(\#R+\#P+\#T)^2=o(n)$. Allí $d$ y $t$ están a distancia $o(\sqrt n)$ en norma euclídea de $aD/(s+a+b)$ y $bD/(s+a+b)$ respectivamente. Como $b/a<10$, las visitas $(r,q,x)$ en que $t>10d$ cuestan $o(n)$ por Cauchy con el grado de $R$. Las de $d<H$ también, usando $t\le10H$ en lo restante y $\sum_{D\ge2}D\le2W$.

Por tanto, ponderadas las filas por $1/(rs)$, la suma de $\pi_r$ tiende en media a $1/16$. En efecto cada cuarto de $Y_q$ tiene $N/(4q)+O(1)$ sitios y cada sitio retenido reparte peso uno. Al perder un sitio el producto ponderado pierde $O(1/N)$, con $rN\sim n$. Cauchy sobre las parejas y después sobre las filas da el umbral anterior. Así (A) excluiría $\limsup\varepsilon_n=1/e$. No se pide una tasa al exceso.

## Primer contraste refutable

Probaría primero la versión **en una sola fila** con las clases de los índices libres, sin prometer que sea cierta. Para cada $p,p'$ escribir la lista de residuos comunes módulo $q$ de las progresiones $I_-\cap X_p$ e $I_+\cap X_{p'}$. La misma opción $b_q$ de $Y_q$ debe servir para **todas** las parejas. Tras retirar las diagonales, el cuadrado de (A) lee dos listas, de primos $q,q'$ distintos, con la misma pareja de orígenes $u_p,u_{p'}$. La condición de la izquierda es
$$
 u_p+k p\equiv b_q\pmod q,\qquad
 u_p+\ell p\equiv b_{q'}\pmod {q'},\qquad 0\le k,\ell\le N/p
$$
tomando $1\le u_p\le p$, con otra igual a la derecha para $p'$. El ensayo sería estimar la suma ponderada de estos acuerdos en cuatro sitios distintos mediante la distribución de los desplazamientos $(k-\ell)p$ y $(k'-\ell')p'$. El primo $q$ queda determinado si existe por la diferencia de sitios de los dos cuartos, pues dos de $T$ tienen producto mayor que $N$. Eliminar $b_q$ por separado para cada par pierde la información común.

**Controles que impondría al ensayo.**

* Pedir primero la contribución con $q=q'$ o con algún extremo repetido. Una contribución de un solo $q$ por pareja con el factor $pp'$ cuesta a lo sumo $O(n^{.742+.493-2(.631)})=O(n^{-.027})$. Al fijar una pareja y un extremo $j$, agregar todos los $q$ que lo usan conserva esta cota por $t(j)w(j)\le10$. La masa total es acotada. Estas diagonales no deben consumir el ahorro.

* Antes del promedio, intentar romper el estimador con dos centros, uno en cada cuarto, y con familias de orígenes afines a trozos. Poner $b_q$ a favor de una sola pareja comprueba por qué hay que conservar $t/d$. Sin ese límite el techo de $pp'\pi_r$ por concentrar todas las opciones en esa pareja es de hasta $n^{.466+o(1)}$ en las escalas bajas de $N$, demasiado grande aun pagando su peso $1/(pp')$. Con él cada marginal es $O(1/p)$, al sumar primero el otro cuarto y usar $t(j)w(j)\le10$ en cada sitio. Esto no controla una concentración repartida entre muchas parejas.
* Como primer cálculo sobre los cuatro sitios usaría $T=(n^{.490},n^{.491}]$ en ambos factores del cuadrado, con $b$ y $t$ de esa subfranja. Conserva masa fija y $b/a<10$. Al invertir las sumas, para etiquetas $q,q'$ se buscan $p$ tales que dos términos de sus progresiones en un mismo cuarto tengan diferencia no nula divisible por $p$ y compartan el residuo prescrito. Hay a lo sumo un divisor de $P$ por diferencia. La prueba piloto debe conservar el residuo común en ambos términos y el otro acuerdo en el cuarto opuesto. Pararía si el control requiere una fracción fija de vecinos comunes por pareja o si el ejemplo a trozos mantiene el cuadrado grande tras el recorte. Una mera lista corta de parejas no resuelve el problema.

## Qué ofrecen las fuentes y dónde fallan

* [Croot, Mao y Yip, *An inverse theorem on sets with rich additive structure modulo primes*, v2, teoremas 1.1 y 1.3, p. 3](https://arxiv.org/pdf/2510.08862v2#page=3). Para $B>B_0(\epsilon)$, en $[0,B]$ con primos en $[y,2y]$, el teorema 1.3 con $0<\epsilon<1$ da un intervalo de longitud $\le p_{\min}^{1-\epsilon}+1$ para la intersección de las condiciones de pertenencia a intervalos de longitud $\le p^{1-\epsilon}+1$ si $(16\log B)^{1/\epsilon}\le y\le B$ y hay $\ge4(2y)^{1-\epsilon}\log B/\log y$ primos. El teorema 1.1, con $0<\epsilon<1/2$, $(4C\log B)^{1/(2\epsilon)}\le y\le B$ y $\ge C y^{1-2\epsilon}\log B/\log y$ primos para cierta $C$ absoluta, admite progresiones de longitud $\le p^{1/2-\epsilon}+1$ y devuelve una progresión de tamaño $\le (2y)^{1/2-\epsilon}+1$. La longitud de nuestra proyección, con $n^{.260}\ll N/p\ll n^{.262}$, ya supera $\sqrt q$. Dividir por $p$ da intervalos solo para $p$ fijo y una variable racional $u_p/p$ módulo $q$. No se dispone de una misma variable entera de altura pequeña ni de restricciones válidas en todos los primos para todas las parejas. El umbral lineal de intervalos motiva conservar los dos índices y probar primero que haya suficientes acuerdos comunes. No se invoca ese teorema como solución.

* [Xu, *A conjecture of Erdős on products of terms in arithmetic progression*, v1, proposición 4.1, pp. 7–8](https://arxiv.org/pdf/2612.26206v1#page=7). Para $\gg k$ puntos en la caja de lado $k$, fibras verticales acotadas y todas las reducciones en $m_q$ rectas de ecuación $i+\tau_q=\lambda f$ por el centro $(0,-\tau_q)$ con $m_q/q\le B(\delta_0+q^{-1/14})$ en los primos $\le k$ salvo excepciones de peso $\sum(\log q)/q\le B$, obtiene una recta racional con $\gg k$ puntos. Aquí los primos son mayores que las primeras coordenadas y las marcas parciales. La adaptación de `concentracion/ronda5/pendientes.md`, (2), para una proyección aislada cobra el cuadrado de la proporción de vecinos dividido por la longitud. Para una escala $q\asymp Q$ y una proporción del orden de $(N/p)/Q$ solo devuelve del orden de $(N/p)/Q$ tras sumar los primos, antes de compararlo con $\log n$. No es lícito extrapolar la rigidez a este régimen.

Leí las secciones citadas de los originales. Las huellas SHA-256 de los PDF en ese orden son `148ce9dfcf55182e9a8be35a1f6977be923e709bbecb302d8fc6bbcd7de5bd2b` y `c4e2c7cb71b5b0416aa5411e41b1a1d25b93193141a0bf959566a45c2ae641d6`.

Leí las secciones citadas de los originales. Las huellas SHA-256 de los PDF en ese orden son `148ce9dfcf55182e9a8be35a1f6977be923e709bbecb302d8fc6bbcd7de5bd2b` y `c4e2c7cb71b5b0416aa5411e41b1a1d25b93193141a0bf959566a45c2ae641d6`.

## Comparación y decisión

En `research/packets/`, B-379 a B-381 (`contactos_consecutivos`, `visitas_aritmeticas` y `compatibilidad_listas`) usan una fila de longitud $n^{.5025+o(1)}$. Allí la diagonal anterior no tiene margen. B-382 (`paso_exacto`) maximiza un salto local. B-383 y B-384 (`simultaneidad_r` y `ciclos_centros`) muestran por qué conseguir recorridos a partir de visitas marcadas no aporta el ahorro. Aquí se pide una **cota superior** para la masa de una repetición especificada, conservando las dos progresiones de índices y los pesos. Es esencial comprobar que la mera repetición no sea automática con masa alta.

La modificación de las filas de B-385 (`masa_marcas/c/informe.md`) pierde precisamente la reducción a $X_p,Y_q$ por inversión de $r$. Los cuatro sitios distintos evitan detectar una sola concentración puntual como en los ejemplos de `desviacion_negativa`, B-375. No se ha descartado que varias concentraciones basten. El planteamiento es más exigente que la sola pérdida positiva y la rigidez disponible aún no actúa en la escala necesaria. Por eso no lo pondría en marcha sin contrastarlo antes con una vía que mida directamente la masa perdida.

## Voto tras la lectura cruzada

**Voto por el formato D+C de `../d/informe.md`, versión `926949e6`.** B aporta una prueba de calibración con una clase libre, pero para extraer un centro común haría falta eliminar precisamente la hipótesis que da acceso a esa prueba. En A, como señala B, si $M^\pm_{pq}$ es el paréntesis correspondiente de $\pi_r$ multiplicado por $\sqrt{pq}/N$, entonces $b^2\sum pp'\pi_r^2=\|M^-(M^+)^\top\|_F^2$. Controlar la norma de operador por las marginales deja abierta la suma de cuadrados sobre muchos bloques disjuntos.

En D+C comprobé el margen $.001$ de la gran criba en la raíz y $(.0015+.691\cdot.75)/.567<.92$. El piloto de C entre $.055$ y $.060$ permite retirar las parejas de sitio idéntico con B-253. Antes de continuar habría que probar una escala subpotencial. Si en una fila hay un sitio de grado $2H$ a distancia $\ge4H$ de los bordes y de cualquier otro sitio ocupado, su coste por visita en las tres escalas $H/2,H,2H$ es $2e^{-2}+e^{-1}+\tfrac12e^{-1/2}>.94$ contando los inicios, cuando las tres pertenecen a la suma. Esto ilustra una obstrucción en sucesiones abstractas. Se desconoce si puede acumularse en las filas auténticas. Detendría el ensayo si pierde el peso condicional al sumar los pares, o si solo recupera el orden $O(V)$ que ya da el potencial sin aritmética.
