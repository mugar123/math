# B-109 · Huecos y filas de paso primo

Codex, 26 de diciembre de 2026. Argumento escrito del autor, pendiente de revisión. No se ha ejecutado Lean. Los resultados sobre conjuntos aleatorios se refieren a un modelo de comparación. Las clases inferiores pueden dejar conjuntos excepcionales.

## Resultados

Escribo \(L=\log n,\ l=\log L,\ Q=n/L,\ y=e^\xi n^{1/e}\), con \(\xi\) fijo. Sean \(H\subset[1,n]\cap\mathbb Z\) los puntos libres después de elegir una clase para cada primo \(y<p\le\delta n\). El tramo superior consta de los primos \(\delta n<p\le n\).

* Para \(\delta=l/(10L)\), si hay cobertura, la parte de \(H\) que se asigna a los primos hasta \(nl/L\) contiene al menos \((\log 10-\gamma+e\xi-o(1))Q\) puntos distintos en una fila por primo de esa banda. Para \(\xi=0\) hay además más de \(0,57Q\) inicios distintos de ternas consecutivas en esas mismas filas. Se da abajo una versión simultánea por residuos e intervalos.
* Con ese corte, entre los conjuntos uniformes de cualquier tamaño compatible con la cobertura completa, la proporción cubrible por el tramo superior es a lo sumo
\[
 \exp\{-(\log 10-0,9-\gamma+e\xi-o(1))Q l\}.
\]
Para \(\xi=0\) el coeficiente supera \(0,825\). El resultado persiste con pérdida explícita si se permite dejar puntos libres.
* En cambio, para **cada** \(\delta\) fijo, los huecos independientes de probabilidad \(b/L\) admiten cobertura entera con probabilidad tendente a uno para todo \(0<b<B_\delta\), y ni siquiera fraccionaria para \(b>B_\delta\). El umbral es exactamente el supremo continuo definido en §3. La prueba incluye el redondeo y no usa los certificados de la ronda 5. También vale para conjuntos uniformes de tamaño \(\lfloor bQ\rfloor\).
* En conjuntos prescritos sí puede haber diferencia entre las dos coberturas. El §4 da un criterio entero y un ejemplo con todos los primos de la mitad superior.

## 1. Qué debe contener un conjunto cubrible

Sea \(P\) el tramo superior, \(c_p=\lceil n/p\rceil\), \(S=\sum_P c_p-|H|\). Si se dejan \(u\) puntos sin cubrir, asignemos cada uno de los demás a un único primo que lo cubre. Quedan conjuntos disjuntos \(W_p\subset H\) en sendas clases, con
\[
 \sum_P(c_p-|W_p|)=S+u.
\]
En particular para **cada** banda \(B\subset P\), \(M=\sum_B c_p\), se necesitan \(M-S-u\) puntos distintos de \(H\) en la unión de una clase por primo de \(B\). Se puede comprobar la condición maximizando el tamaño de la intersección con esa unión. Sumar máximos individuales puede contar muchas veces el mismo punto.

Para cada \(k\ge1\) cuéntense los pares \((a,p)\) con \(p\in B\) y \(a,a+p,\ldots,a+(k-1)p\in W_p\). Los inicios son distintos, aunque ventanas de la misma fila puedan compartir términos. Su número es al menos
\[
 M-(k-1)|B|-k(S+u). \tag{1}
\]
En efecto se prolonga la clase hasta \(c_p\) términos desde su primer punto positivo, permitiendo un último término exterior. Cada término ausente destruye a lo sumo \(k\) ventanas. Para un módulo \(q\) coprimo con los pasos y cada residuo \(r\), el número con \(a\equiv r\bmod q\) es al menos
\[
 \sum_B\left\lfloor (c_p-k+1)_+/q\right\rfloor-k(S+u).
\]
Más precisamente la **suma de las partes positivas de los déficits** respecto de esos sumandos agregados sobre \(p\), al variar \(r\), es a lo sumo \(k(S+u)\). La misma prueba funciona si se separan simultáneamente los pasos según \(p\bmod q\), dando el patrón completo de residuos de la ventana. Si se restringen los inicios a un intervalo entero \(I\subset[1,n]\), en cada fila basta reemplazar \(c_p-k+1\) por \(\lfloor |I\cap[1,n-(k-1)p]|/p\rfloor\), pues los inicios posibles en esa intersección son consecutivos en la fila. El presupuesto de pérdidas también se comparte entre intervalos disjuntos. Estas cotas valen para la misma asignación en todas las pruebas.

Hay otra condición, independiente del redondeo superior. Para \(q\le y\), \(J=I\cap(r+q\mathbb Z)\), cada clase inferior toca a lo sumo \(|J|/p+1\) puntos de \(J\), por invertibilidad de \(q\). Por tanto
\[
 |H\cap J|\ge |J|(1-\sum_{y<p\le\delta n}1/p)-\pi(\delta n). \tag{2}
\]
En particular la suma de los déficits de la distribución resultante en una partición en \(m\) de estas celdas es a lo sumo \(m\pi(\delta n)\).

## 2. Corte móvil y coste de concentrar los puntos

Usamos como entrada analítica el TNP clásico con \(\pi(x)=\operatorname{Li}(x)+O(x/\log^3 x)\). Sea \(\delta=d l/L\) con \(0<d<1\) fijo, \(B=(\delta n,nl/L]\cap P\). Por sumación parcial, entre \(y\) y \(\delta n\) la suma de recíprocos es
\(\log(\log(\delta n)/\log y)+O(L^{-2})\), pues los errores de borde son \(O(L^{-3})\) y se integra \(O(1/(x\log^3 x))\). Al desarrollar, (2) da
\[
 |H|\ge Q(\log(1/\delta)+e\xi-o(1)).
\]
Aquí el error de desarrollo en unidades de \(Q\) es \(O((1+l^2)/L)\) y \(\pi(\delta n)=o(Q)\). Igualmente, \(\sum_P n/p=Q(\log(1/\delta)+o(1))\), \(M=Q(\log(1/d)+o(1))\) y \(|B|=(1-d+o(1))Ql/L\). El exceso de techos en \(P\) dividido por \(Q\) tiende a
\(\int_0^1(\lceil1/t\rceil-1/t)\,dt=\gamma\).
En \([\varepsilon,1]\) basta el TNP por intervalos, la cola cuesta a lo sumo \(\pi(\varepsilon n)/Q\), y la integral desde \(1/N\) es \(\sum_{j=1}^N1/j-1/N-\log N\). En consecuencia \(S\le(\gamma-e\xi+o(1))Q\). Sustituir en (1) prueba las cifras anunciadas. Si se desea evitar decimales, \(\gamma<0,5773\) se obtiene con \(N=10000\) y la cota superior \(\sum_{j\le N}1/j-\log N\).

Para medir la restricción, fijemos cualquier tamaño \(h\) entre el mínimo de (2) para \(J=[1,n]\) y \(\sum_P c_p+vQ\), con \(v\ge0\) fijo. Sea \(U\) un conjunto uniforme de tamaño \(h\). Si quedan a lo sumo \(vQ\) sin cubrir, alguna unión de filas de \(B\) contiene al menos
\(m=\lceil M-\sum_P c_p+h-vQ\rceil\)
puntos de \(U\). Hay a lo sumo \(n^{|B|}\) uniones de tamaño a lo sumo \(M\), cada una con a lo sumo \(2^M\) subconjuntos, y la probabilidad de contener un subconjunto prefijado de tamaño \(m>0\) es a lo sumo \((h/n)^m\). Así
\[
 \Pr(\text{quedan a lo sumo }vQ)
 \le \exp\{-[\log(1/d)-(1-d)-\gamma+e\xi-v-o(1)]Ql\}. \tag{3}
\]
Solo interesa el coeficiente positivo, que garantiza \(m>0\). Se ha usado \(\log(n/h)=l-o(l)\) uniformemente. La misma demostración funciona para huecos independientes de probabilidad \(O(l/L)\) si se exige simultáneamente el mínimo de (2), usando para \(m\) ese mínimo. El extremo \(nl/L\) maximiza el coeficiente entre bandas con extremo \(anl/L\), pues se maximiza \(\log(a/d)-(a-d)\).

Esta estimación es aritmética en los pasos permitidos y combinatoria en los orígenes. Incluso una cobertura fraccionaria de \(H\) proporciona una versión más débil por sumas de máximos. La selección de **una unión** en (3) utiliza la integridad. La rareza no descarta que todos los residuos inferiores útiles produzcan precisamente conjuntos raros.

## 3. Para δ fijo, el umbral aleatorio coincide con el fraccionario

Fijemos \(0<\delta<1\). Una configuración es \((t,x,k)\) con \(\delta\le t\le1,\ k\ge1\) entero, \(0\le x\le1-(k-1)t\). El espacio es compacto con \(k\) discreto. Para una medida positiva \(\lambda\) con marginal \(dt\), sea \(D_\lambda\) la integral de \(\sum_{j<k}\delta_{x+jt}\). Defino
\[
 B_\delta=\sup\{b:D_\lambda\ge b\,dx\text{ para alguna }\lambda\}.
\]
Es finito por el rango acotado y positivo tomando \(k=1\) y \(x\) uniforme. La definición coincide con la de capacidad_geometrica.md. Reproduzco el argumento de suavizado necesario y demuestro el paso entero aparte. No supongo ninguna cifra sobre \(B_\delta\).

### Necesidad

Si las medidas \(Q^{-1}\sum_{a\in H}\delta_{a/n}\) tienden débilmente a \(b\,dx\) y hay cobertura fraccionaria superior por una subsucesión, cada distribución de clases da configuraciones con \(t=p/n\), \(x\) su primer punto normalizado y \(k\) el tamaño real. Se completa con clases libres cualquier presupuesto sin gastar. Al sumar esas distribuciones divididas por \(Q\), la marginal tiende a \(dt\) por el TNP. Por compacidad hay un límite subsecuencial cuya medida de depósitos domina \(b\,dx\), probando \(b\le B_\delta\). Para los huecos independientes de probabilidad \(r=b/L\) la convergencia vale casi seguramente, por la cota exponencial de Hoeffding en cada intervalo racional con desviación \(\varepsilon Q\), sumable en \(n\), y aproximación por escalones. Por tanto para \(b>B_\delta\) la probabilidad de cobertura fraccionaria tiende a cero.

### Distribuciones difusas con margen

Supongamos \(0<b<b_0<B_\delta\) y tomemos \(\lambda\) con \(D_\lambda\ge b_0\,dx\). Se pueden construir distribuciones \(\mu_p\) tales que
\[
 \max_{p,a}\mu_p(a)\le C/n,\qquad
 \min_{m\le n}\sum_P\mu_p(m\bmod p)\ge b_1/L,\quad b_1>b. \tag{4}
\]
En los mínimos se entiende \(1\le m\le n\). Dividimos \([\delta,1]\) en \(|P|\) partes iguales en orden de primos y para cada primo usamos la restricción normalizada de \(\lambda\) a su parte. Uniformemente \(t-p/n=o(1)\) por el TNP en mallas fijas y monotonía. Los puntos provisionales \(z_j=\lfloor nx\rfloor+jp\), incluso exteriores, dan al sumar sus medidas esperadas en \(z_j/n\) divididas por \(Q\) una medida \(\nu_n\to D_\lambda\) débilmente, por continuidad uniforme y \(|P|/Q\to1-\delta\).

Sea \(D=\lfloor hn\rfloor\) con \(0<h<\delta/4\) fijo. Desplazamos todos los términos de la fila por un entero uniforme en \([-D,D]\) y elegimos su clase. Para \(D<m\le n-D\) la carga multiplicada por \(L\) es al menos
\(n\nu_n([(m-D)/n,(m+D)/n])/(2D+1)\ge b_0-o(1)\).
Los impactos para un mismo \(m\) son incompatibles entre términos distintos porque \(2D<p\). La uniformidad se sigue pasando a una subsucesión \(m/n\to z\) y probando en el abierto \((z-h+\epsilon,z+h-\epsilon)\) antes de enviar \(\epsilon\) a cero. Con probabilidad \(\rho=2hb_0/(1-\delta)\) sustituimos esa regla por elegir uniformemente uno de los \(2D\) puntos del borde y tomar su clase. Allí la carga multiplicada por \(L\) es al menos \(b_0-o(1)\). En el interior se conserva el factor \(1-\rho\). Elegimos \(h\) suficientemente pequeño para \((1-\rho)b_0>b_1>b\). Ambas reglas dan probabilidad \(O(1/n)\) por clase, en la segunda porque una clase tiene tamaño acotado.

Reservamos una fracción fija pequeña \(\theta>0\) de los primos para el final. En efecto, reservando independientemente con esa probabilidad, Hoeffding y (4) dan simultáneamente al menos \(\theta |P|/2\) reservados y cargas \(d_m\ge b_2/L\) sobre los restantes con \(b<b_2<(1-\theta)b_1\). La probabilidad de fallo por punto es \(\le\exp(-\Omega(n/L))\) al sumar \(O(Q)\) variables acotadas por \(C/n\). Fijemos tal reserva.

### Restricción al conjunto aleatorio

Cada clase \(A\) de un primo restante \(p\) produce aristas \(\{p\}\sqcup T\) con \(\varnothing\ne T\subseteq A\). Los primos y los puntos viven en copias disjuntas. Repartimos \(\mu_p(A)\) entre los subconjuntos reteniendo cada \(m\in A\) independientemente con probabilidad \(r/d_m\) y descartando el vacío. Los pesos resultantes \(w_{p,T}\) tienen suma por punto exactamente \(r\) y por primo a lo sumo uno.

Una vez sorteado \(H\), conservamos solo \(T\subseteq H\) y ponemos peso \(w_{p,T}r^{-|T|}\). En esperanza cada primo tiene grado ponderado a lo sumo uno y cada punto, condicionado a estar presente, grado uno. Estos grados se concentran simultáneamente con error \(o(1)\). Para un primo se suman contribuciones independientes por clase, pues sus puntos son disjuntos. Para un punto presente se suman contribuciones independientes por primo, pues las clases por ese punto de dos primos distintos no comparten otro punto al ser \(pq>n\). Cada sumando es a lo sumo \(C r^{-K}/n\) con \(K=\lceil1/\delta\rceil+1\), y hay a lo sumo \(n\) sumandos. Hoeffding para error \(1/L\) permite unión sobre todos los vértices. El peso total por pareja de vértices distintos es \(O(r^{-K}/n)=o(1)\), pues una pareja de puntos determina a lo sumo un primo, y una de primo y punto determina la clase. Dividiendo por \(1+1/L\), el grado máximo es uno a lo sumo y cada punto tiene grado \(1-o(1)\). El número \(N\) de vértices es \(O(Q)\) con alta probabilidad por concentración de \(|H|\).

### Lema de redondeo y prueba

En hipergrafos de rango acotado \(R\), con pesos no negativos, grados \(d_v\le1\) y máximo peso por pareja \(\eta=o(1)\), si un conjunto de vértices marcados tiene \(\sum_{\rm marcados}(1-d_v)=o(N)\), existe un emparejamiento que deja \(o(N)\) marcados libres. Aquí \(N\) es el número inicial de vértices. Damos una prueba para evitar depender de versiones externas del método de selección aleatoria por rondas.

Fijemos \(0<\alpha<1/2,\ s=1-\alpha\). Activamos independientemente las aristas con probabilidad \(\alpha w_e\). Añadimos en cada vértice una activación auxiliar independiente con probabilidad \(1-s/\prod_{e\ni v}(1-\alpha w_e)\), no negativa por la cota de unión. Cada vértice sobrevive con probabilidad \(s\) si no recibe activaciones. Borramos todos los tocados y guardamos para el emparejamiento las aristas reales activadas sin ninguna otra activación incidente. Para cada \(v\), la probabilidad de borrarlo sin emparejarlo es a lo sumo
\[
 \alpha(1-d_v)+R\alpha^2.
\]
En efecto, condicionada la activación de una arista, la probabilidad de alguna otra activación en cada uno de sus vértices es a lo sumo \(\alpha\) por independencia y por la regla de supervivencia. Las victorias en \(v\) son disjuntas.

Multiplicamos cada peso superviviente por \(s^{1-|e|}\). Para comprobar el grado antes de recortar, consideremos incluso si \(v\) desaparece
\[
 Y_v=\sum_{e\ni v}w_e s^{1-|e|}1_{\{e\setminus\{v\}\ {\rm sobrevive}\}}.
\]
Para cualquier conjunto de a lo sumo \(2R\) vértices la probabilidad de supervivencia conjunta difiere de \(s^{|A|}\) en \(O_R(\alpha\eta)\). En el producto de probabilidades individuales se repite el factor \(1-\alpha w_f\) por cada incidencia de \(f\) con \(A\). Al quitar las repeticiones el cambio es a lo sumo \(\alpha\sum_f w_f\binom{|A\cap f|}{2}\le\alpha\binom{|A|}{2}\eta\). Así \(\mathbb EY_v=d_v+O_R(\eta)\). En la varianza, términos con conjuntos exteriores disjuntos tienen covarianza \(O_R(\eta)\) antes de los pesos. Para cada \(e\ni v\) el peso de los \(f\ni v\) que comparten otro vértice con \(e\) es a lo sumo \((R-1)\eta\). Por tanto \({\rm Var}(Y_v)=O_R(\eta)\), incluidas las diagonales. Se sigue \(\mathbb E\sum_v|Y_v-d_v|=o(N)\).

Recortamos sucesivamente peso incidente hasta tener grado a lo sumo uno en cada superviviente. Se quita peso total a lo sumo \(\sum_v|Y_v-d_v|\), afectando al déficit total en a lo sumo \(R\) veces esa suma. El peso por pareja crece a lo sumo por el factor \(s^{1-R}\). Para cualquier número fijo de rondas el déficit esperado de los marcados supervivientes sigue siendo \(o(N)\) por inducción condicional. Después de \(j\) rondas el número esperado de marcados sin emparejar es a lo sumo
\[
 (s^j+jR\alpha^2)N+o(N).
\]
Para cada tolerancia primero elegimos \(\alpha\) pequeño y \(j=\lceil\alpha^{-3/2}\rceil\), luego \(N\) grande. El mínimo está acotado por la media, lo que prueba el lema.

Aplicamos el lema marcando los puntos de \(H\). Asignamos a cada primo usado su clase y a cada punto restante un primo distinto de la reserva, suficiente por ser de orden \(Q\). Se obtiene cobertura completa. Para el modelo de tamaño fijo se acopla mediante una permutación uniforme y tamaños binomiales de parámetros ligeramente superior o inferior a \(b/L\), usando monotonía y concentración. No se afirma nada en la igualdad.

**Límite del modelo.** Con probabilidad tendente a uno estos conjuntos aleatorios ni siquiera pueden ser el conjunto libre de una elección inferior. Por ejemplo, por el TNP existe un primo entre \(y\) y \(2y\), y la probabilidad de que alguna de sus clases evite \(H\) es a lo sumo \(2y\exp(-r\lfloor n/(2y)\rfloor)=o(1)\). La comparación aísla lo que puede conseguir la capa superior sola. El rango fijo y el margen estricto son esenciales en esta prueba.

## 4. Una obstrucción estrictamente entera

Para pasos \(p>n/2\) forme el grafo sobre los puntos pendientes, con arista \(x,x+p\) de color \(p\). Sea \(\nu\) el máximo número de aristas sin vértices ni colores repetidos. Con un conjunto \(P'\) de tales primos hay cobertura entera de \(H'\) si y solo si
\[
 |H'|\le |P'|+\nu(H').
\]
Asignar un primo único a cada punto cubierto demuestra la necesidad contando los primos usados dos veces. A la inversa, tras escoger el emparejamiento, cada primo libre puede ocuparse de cualquier punto restante. Para \(\delta<1/2\) esto se aplica tras cualquier elección intermedia hasta \(n/2\). Incluso antes de elegirla, se necesita \(|H|\le\sum_{\delta n<p\le n/2}c_p+|P'|+\nu(H)\) por monotonía, tomando \(P'\) toda la mitad superior.

En \(n=81\), tómense
\[
 H'=\{20,2,81,63\}\cup\{7,1,80,74\}\cup\{23,24,25,26,29,30\}.
\]
Hay diez primos en la mitad superior. Los dos primeros bloques inducen sendos ciclos de cuatro, con colores opuestos \(61,61\) frente a \(43,79\), y \(73,73\) frente a \(67,79\). No hay más aristas. Cubrir los ocho vértices con cuatro aristas de colores distintos requeriría el 79 en ambos ciclos. Se alcanzan tres aristas tomando las de 43 y 79 del primero y la de 67 del segundo. Así la capacidad entera es 13. Fraccionariamente se da media unidad a cada arista y se reparte el resto en medias unidades sobre los seis aislados, dos por punto. Se cubren los 14, de modo que ningún peso lineal no negativo sobre posiciones puede certificar la imposibilidad. Este ejemplo es de la capa aislada y no acredita una brecha asintótica.

## 5. Reproducción y alcance

Desde esta carpeta, ejecutar primero `python3 verificar.py --self-test` y después `python3 verificar.py`. La primera ejecución exige deliberadamente que el ejemplo admita el redondeo exacto y devuelve `VIOLATION:` con código 10. La segunda termina en `CONTROL_OK` con código 0. No hay dependencias externas.

El control acota por debajo \(\log 10=2\operatorname{atanh}(9/11)\) por sus primeros 50 términos positivos y comprueba los dos márgenes numéricos con la cota armónica para \(\gamma\). También enumera los pares del ejemplo y todos los emparejamientos por colores. Para \(5\le n\le11\) toma todos los primos \(p>n/4\), todas las selecciones de clases y sus uniones con retirada opcional de un punto, en 12 080 casos contando repeticiones. Comprueba masa, ventanas de longitudes 2 a 4 y residuos módulo 2 y 3 cuando son menores que todos los pasos. También enumera las 512 activaciones posibles de una ronda ponderada de cinco vértices con aristas de tamaños dos y tres. Comprueba supervivencia, media, varianza y coste de borrado por aritmética racional. Son controles finitos, sin verificación formal de las transferencias asintóticas.

Queda abierta la cuestión de si las clases inferiores pueden dejar conjuntos con las concentraciones de §1 a la vez que satisfacen todas las restricciones de cobertura. Ninguno de estos pasos mejora por sí solo el coeficiente universal de \(\xi\) ni resuelve I o II.
