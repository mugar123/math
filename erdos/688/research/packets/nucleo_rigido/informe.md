# B-337 · Certificados cortos y los primos de las propias progresiones

Codex, producción matemática `nucleo_rigido`, lote 227, 27 de diciembre de 2026 UTC. Prueba escrita de autor. Queda pendiente su revisión independiente.

**Resultado.** En una franja fija con $1/(e-1)<a<b<3/5$, la unión escasa de [B-333, §8](../rectas_digitos/informe.md) obligaría a una descomposición que conserva casi todas las incidencias. Se puede exigir que en **cada grupo** la dimensión de las funciones afines compatibles sea la misma sobre los racionales y sobre **todos los primos de las filas conservadas**. Esa dimensión, dos o tres, persiste al quitar sitios comunes hasta una cuota **por fila**, incluso permitiendo retirar filas completas. En dimensión dos esto elimina la posible caída de rango de $2n-2$ a $2n-3$ en las características propias, tras la selección. Para un grupo original sin selección adicional doy una lista común de posibles excepciones.

La clave es que en dimensión dos, para algún par que determina el sistema entero, bastan $O((\log M)^{5/2})$ ecuaciones de intersección para forzar la misma función afín en ambas filas. No se presupone que una proyección auxiliar separe las pendientes. El volumen de un menor de esas pocas ecuaciones limita las excepciones. En §7 doy la identidad exacta de los máximos comunes divisores que queda tras la selección. En §8 pruebo que la rigidez racional y modular estable de dimensión dos también ocurre en progresiones completas con muchas posiciones simples. Esto limita lo que cabe deducir de la rigidez sola.

En dimensión tres, §9 obtiene **pendientes racionales dos a dos distintas en toda solución adicional**. La prueba combina la altura de una solución local con valoraciones sobre los primos propios. El §10 lo aplica a contactos de tres filas.

**Límite.** No he excluido que casi todas las posiciones de cada fila tengan a la vez muchos vecinos dentro del mismo grupo rígido. No obtengo una minoración fija de la unión ni una cota general menor que $1/e$ para el #688.

## 1. Pregunta, dominio y transferencia

Sean $M$ entero creciente, $I=[1,M]\cap\mathbb Z$, y
\[
  1/(e-1)<a<b<3/5,\qquad
  \mathcal P=\{p\text{ primo}: M^a<p\le M^b\},\qquad s=\log(b/a).
\]
Cada etiqueta $i$ es un primo distinto $p_i$ de la franja. Elegimos una clase por primo. Escribo
\[
 X_i=\{c_i+p_i t:0\le t<K_i,\ t\in\mathbb Z\},\qquad
 1\le c_i\le p_i,\quad K_i=1+\lfloor(M-c_i)/p_i\rfloor,\quad
 U=\bigcup_i X_i .
\]
Dos filas tienen a lo sumo un sitio común ya que $p_i p_j>M$. Uso $K=\lfloor M^{1-b}/100\rfloor$, $K^+=\max_i K_i$, $\ell=\log M$. Para $M$ grande se tiene $K_i\ge 90K$, $K^+<\min_i p_i$. Si $n$ es el número de etiquetas de cualquier grupo, entonces
\[
                n^2/K^3\ll M^{5b-3}.                                  \tag{1}
\]
Importa que la potencia sea estrictamente negativa.

Para una selección de incidencias llamadas marcas se forma la matriz entera $D$ con una ecuación por cada par de marcas en el mismo sitio $x$,
\[
 u_i+t_i(x)v_i=u_j+t_j(x)v_j,\qquad t_i(x)=(x-c_i)/p_i.                 \tag{2}
\]
Se cuentan las $2n$ coordenadas aun al borrar sitios. Denoto por $V$ su núcleo. Hay un plano de soluciones, al que llamaré **afín**, dado por
\[
           (u_i,v_i)=(A+B c_i,Bp_i)\quad\text{para todos los }i.         \tag{3}
\]
La restricción de este plano a dos etiquetas distintas tiene dimensión dos sobre $\mathbb Q$ y sobre todo cuerpo primo, pues no se anulan a la vez los dos pasos. Por «afín en el par» entiendo la pertenencia a esa restricción, con los mismos $A,B$.

Mi hipótesis de partida era que las identidades de pendientes que evitan todo borrado permitido en (31) de B-333 necesitarían determinantes incompatibles con los pasos primos. Primero intenté multiplicar las divisibilidades de (24) de ese trabajo. Contrasté esa operación calculando los cofactores de una misma base y construyendo identidades resistentes con filas verdaderas. Al fallar el producto, busqué reducir el número de ecuaciones que hay que usar en un solo menor. El criterio de parada fue la mejora fija o una restricción nueva con un ejemplo que identificase exactamente qué quedaba por excluir.

### 1.1. Por qué bastaría una franja tan corta

Reconstruyo la entrada de [B-324, §1](../descuento_general/informe.md). Para $x\ge 2$ el producto de primos de $(m,2m]$ divide a $\binom{2m}{m}\le4^m$. Sumando para potencias de dos da $\sum_{p\le x}\log p\ll x$, de donde $\pi(x)\ll x/\log x$ separando en $\sqrt x$. En la factorización de $\lfloor x\rfloor!$ quitar los suelos de las primeras potencias cuesta $O(x)$ y las potencias superiores cuestan $O(x)$ por convergencia de $\sum_{k\ge2}\log k/(k(k-1))$. Comparar con la integral de $\log t$ y sumar por partes da
\[
 \sum_{p\le x}\frac{\log p}p=\log x+O(1),\qquad
 \sum_{x^u<p\le x^v}\frac1p=\log(v/u)+O_u(1/\log x)
 \quad(0<u<v\le1\text{ fijos}).
\]
Así $S=\sum_i K_i=(s+o(1))M$ uniformemente.

En el #688 sea $N$ el tamaño del intervalo y sean $1/e<c<d<a/(1+a)$. Ordeno de mayor a menor los primos $N^\tau<p\le N$ con $\tau<1/e$ fijo. Cada sitio de grado positivo se descuenta una vez en cada fila posterior a la primera que lo cubre. La suma de los descuentos es $W=\sum_x(D_{\rm total}(x)-1)_+$. Para $N^c<r\le N^d$ la fila de $r$ tiene primer sitio $z_r$ y longitud $M_r=N/r+O(1)$. Un primo anterior $p$ descuenta en sus índices $1\le j\le M_r$ la clase $1+(z_p-z_r)r^{-1}\pmod p$. Están disponibles todos los primos de $(M_r^a,M_r^b]$ porque $(1-d)a>d$. Si $|U|/M\ge\delta-o(1)$ uniformemente, entonces $W/N\ge\delta\log(d/c)-o(1)$. La capacidad total es $(-\log \tau+o(1))N$ con error de extremos a lo sumo $\pi(N)$. Se excluiría toda cobertura para cada $\exp(-1-\delta\log(d/c))<\tau<1/e$ fijo y $N$ suficientemente grande. Extender cualquier cobertura de corte superior a dicho corte da
\[
             \limsup_N\varepsilon_N\le \exp(-1-\delta\log(d/c))<1/e.     \tag{4}
\]
Por ejemplo son admisibles $a=0{,}584$, $b=0{,}590$, $c=0{,}368$, $d=0{,}3685$. El ensayo no presupone una cobertura, y (4) sigue siendo condicional.

Hay un límite de tamaño incluso para ese traslado. Con $b<3/5$ se tiene $\delta\le s<1/20$ por $\log y\le y-1$ y $e\le65/24+1/100<11/4$, usando la cola geométrica desde $1/5!$. También $\log(d/c)<3e/8-1<1/32$. El lado derecho de (4) sería mayor que $(4/11)(1-1/640)=639/1760>0{,}36$. Una sola aplicación de (4) en esta franja solo podría aportar una mejora estricta menor que la requerida para $0{,}36$.

## 2. Selección de grupos y régimen de borrado

Por **borrado de cuota $\rho$** entiendo las dos operaciones siguientes en un grupo, siempre calculando el coste con las longitudes originales.

* Se quitan hasta $\rho K$ etiquetas y todos los sitios que tenían una marca de alguna de ellas.
* Se quita un conjunto común de sitios que contiene a lo sumo $\rho K_i$ marcas de cada fila restante $i$.

Las cotas reales para enteros se redondean hacia abajo. Se permite elegir el borrado tras ver todas las clases. El primer paso cuesta a cada superviviente a lo sumo $\rho K$ sitios porque cada par solo comparte uno. Al reunir varios borrados se suman las cuotas, tomando la unión de las etiquetas y de los sitios. Basta verificar el coste del segundo paso en las filas que sobreviven a todos.

**Proposición.** Si $|U|=o(M)$, hay grupos disjuntos en etiquetas que reúnen $S-o(M)$ marcas. Cada fila conservada lleva $(1-o(1))K_i$ marcas y cada sitio marcado de cada grupo lo está en un número de filas del grupo que tiende uniformemente a infinito. La suma de los tamaños de las uniones marcadas de los grupos es $o(M)$. Se puede exigir simultáneamente lo siguiente.

1. Cada grupo tiene una dimensión $d_0\in\{2,3\}$. Tras **todo** borrado de cuota $\ell^{-5}$, el núcleo de (2) tiene dimensión $d_0$ sobre $\mathbb Q$ y sobre $\mathbb F_q$ para todo $q$ que sea primo de alguna fila conservada en la selección, sea del mismo grupo o de otro.
2. En dimensión dos, en cada sistema así obtenido hay dos etiquetas y $O(\ell^{5/2})$ ecuaciones de (2) que, por sí solas sobre $\mathbb Q$, fuerzan (3) en ese par. A partir de los datos en el par se determinan todos los demás por interpolación de dos valores, también en cualquier característica $q>K^+$. Las ecuaciones cortas y el par pueden depender del borrado.
3. En dimensión tres, en cada sistema así obtenido, todo primo $q>K^+$ da dimensión tres. Para cada etiqueta superviviente $i$ hay una solución módulo $p_i$ con $v_i\ne0$. En toda solución racional fuera de (3), las pendientes $v_i/p_i$ son distintas dos a dos. Esta parte se demuestra en §9 mediante una segunda selección.

Las propiedades de marcas y uniones se refieren a los grupos antes de los borrados opcionales. También persisten con los errores indicados en las etiquetas y sitios supervivientes. No se afirma que la unión de todas las filas completas de cada grupo tenga la cota de su unión marcada.

### 2.1. Cortes con margen

Uso la selección de B-333, §§8.2 y 8.5, conservando el término de entropía de cada corte. La reconstruyo para precisar la simultaneidad. Sea $n_0=|\mathcal P|$ y pongamos
\[
 w=\max\{(|U|+40n_0^{3/2})/M,\ell^{-1}\},\quad
 \eta=w^{1/4},\quad L=w^{-1/4},\quad R=\max(2,S).
\]
Se tiene $w\to0$, $\eta\le1/2$ y $L\to\infty$ por (1). Para cualquier colección $E$ de marcas sea $T$ la suma de $K_i$ sobre las $n$ filas activas, $U_E$ la unión marcada, y
\[
 \Psi(E)=|E|-(1-\eta)T-L|U_E|-40Ln^{3/2}
                         -\frac{\eta T\log T}{2\log R},               \tag{5}
\]
con $0\log0=0$. Mientras las filas completas restantes den valor positivo, tomo una colección mínima por inclusión con valor positivo, formo el grupo de sus etiquetas activas y retiro sus filas completas, volviendo a marcar todo en el resto. Al parar queda una masa a lo sumo $2L(|U|+40n_0^{3/2})/\eta\le2\sqrt w M$. Borrar una fila con $\le(1-\eta)K_i$ marcas o un sitio con $\le L$ marcas no disminuiría (5), por lo que todas superan sus respectivos umbrales. De (5) se deduce $L|U_E|<\eta T$, y la suma de las cotas da $o(M)$.

Divido las filas del grupo en dos partes no vacías con masas $t,T-t$. Sus colecciones por separado dan valores no positivos. Al restar las dos expresiones de (5), el número $J$ de sitios marcados a ambos lados cumple
\[
 J>\frac{\eta}{2L\log R}
       (T\log T-t\log t-(T-t)\log(T-t))
 \ \ge\ \frac{\eta\log2}{2L\log R}\min(t,T-t).                        \tag{6}
\]
El término de $n^{3/2}$ omitido favorece la desigualdad. La última cota usa solo el sumando del lado menor, multiplicado por el logaritmo del cociente de masas.

Sea $\beta=\eta\log2/(4L\log R)\gg\ell^{-3/2}$. Tras cualquier borrado de cuota $\rho\le\beta/2$, el nuevo grupo sigue cumpliendo
\[
 J\ge\beta\min(t,T-t),\qquad
 \#\{\text{marcas en la fila }i\}\ge10K,\qquad
 \#\{\text{filas en cada sitio marcado}\}\ge3 .                       \tag{7}
\]
En (7), $t,T-t$ son las masas restantes. Para comprobar el corte pongo todas las filas retiradas en el lado mayor. Al lado menor le desaparecen a lo sumo $2\rho$ veces su masa en sitios, y en los sitios supervivientes quedan intactas las marcas. El grupo no se agota, pues inicialmente cada fila necesitaba vecinos distintos en sus más de $(1-\eta)K_i$ marcas. En adelante $n$ es el número de filas del grupo en el momento considerado. En (7) vale $n\ge10K$.

La cota de (31) de B-333 es para un número total de sitios comunes. En (7) se permite, por ejemplo, tocar muchas más posiciones si están repartidas entre las filas. El coste de escoger las etiquetas que se quitan también queda especificado. Las condiciones (7) serán las únicas usadas de la selección hasta §6.

## 3. Qué pares determinan todas las filas

Fijo cualquier grupo que satisface (7), después del eventual borrado. Ordeno las marcas de cada sitio cíclicamente y desde cada una trazo dos flechas hacia las dos siguientes. Cada etiqueta recibe en un mismo sitio exactamente dos flechas. Una etiqueta no puede enviar dos veces a otra, ni siquiera en sitios diferentes. Defino
\[
             h=\lfloor K^2/n\rfloor,\qquad d=\lceil 10 n/K\rceil .
\]
Por (1) se tiene $h/d\to\infty$ con margen de potencia y $d=o(\sqrt K)$. Formo un grafo $H$ sobre las etiquetas. Un par distinto $i,j$ es arista si hay al menos $h$ destinos que reciben de los dos **en sitios distintos**.

**Toda parte de al menos $d$ etiquetas contiene una arista de $H$.** Sea $r$ su tamaño y $m_k$ la cuenta de sus flechas hacia $k$. Se tiene $\sum_k m_k\ge20rK$. Por Cauchy,
\[
           \sum_k m_k(m_k-1)\ge20rK(20rK/n-1).
\]
Se promedia sobre los $r(r-1)$ pares ordenados. En cada par a lo sumo dos destinos pueden proceder del mismo sitio, pues las dos filas solo comparten un sitio. Incluso quitando esos destinos el promedio supera $h$.

Dado un conjunto de etiquetas, en una ronda de **interpolación** se agregan todas las filas que tocan el conjunto en dos sitios marcados distintos. Sus dos coeficientes están entonces determinados por las ecuaciones con las filas conocidas. La división se hace por una diferencia no nula de índices de valor absoluto menor que $K^+$. Vale sobre $\mathbb Q$ y sobre todo $\mathbb F_q$ con $q>K^+$, incluso $q=p_i$. La interpolación desde cualquier arista de $H$ acaba abarcando todas las filas. En efecto, en la primera ronda alcanza al menos $h$ etiquetas. Si se detuviese antes de acabar, cada etiqueta de fuera compartiría a lo sumo un sitio con las de dentro. El número de sitios del corte sería a lo sumo $n-r$ para $r\ge h$ dentro, contra (7). Si $r\le n/2$ se usa $\beta Kh/n\to\infty$ por (1), y si $r>n/2$ basta $\beta K>1$.

En particular, si la restricción de una solución a una arista es afín en el sentido de (3), la solución es afín entera en el grupo. La misma conclusión vale si su restricción a un conjunto de al menos $d$ etiquetas es afín. Esta última propiedad impedirá que una solución adicional desaparezca al retirar unas pocas etiquetas.

## 4. Cuatro rondas dejan a lo sumo un parámetro adicional

Para $e\in H$ sea $P_e$ el conjunto obtenido tras cuatro rondas a partir de sus dos etiquetas. Usamos en $P_e$ todas las ecuaciones de (2) entre sus miembros. Voy a probar
\[
          |P_e|\ge K,\qquad 2\le\dim_{\mathbb Q} V(P_e)\le3.          \tag{8}
\]
Aquí importa la localidad. (27) de B-333 se refiere a grupos completos con condiciones de corte. No se conoce a priori ningún corte de $P_e$.

### 4.1. La cuenta geométrica que se necesita

Doy el paso del plano tangente de B-333, §8.1. Para a lo sumo $m$ rectas distintas en tres dimensiones, sin más de $\sqrt m$ en un plano, si $\nu(y)$ cuenta las rectas que marcan un punto $y$, se tiene
\[
                     \sum_y(\nu(y)-2)_+\le13m^{3/2}.                 \tag{9}
\]
Considero primero $\mathbb Q$. En una familia no vacía sea $F$ un polinomio de grado mínimo $D$ no nulo que se anula idénticamente sobre cada recta. Para $j=\lceil3\sqrt m\rceil$ se tiene $\binom{j+3}3>m(j+1)$, luego $D\le4\sqrt m$. En alguna recta $\lambda(t)=u+tv$ el gradiente $G(t)$ no es idénticamente cero, por minimalidad aplicada a una derivada no nula.

Hay a lo sumo $D-1$ sitios singulares en esa recta. En un punto liso de ella marcado por tres rectas o más, las tres direcciones distintas están en el plano ortogonal al gradiente y anulan la forma cuadrática del hessiano, por derivación en cada recta. La forma restringida al plano es cero, al tener tres raíces proyectivas. Por polarización el hessiano aplicado a $v$ es proporcional a $G$, así que $G_iG'_j-G_jG'_i$ se anula allí. Si hay más de $3D$ puntos triples se anulan idénticamente estos polinomios de grado $\le2D$. Los cocientes $G_j/G_i$ para $G_i\ne0$ son constantes, ya que cada término no nulo de una fracción reducida de derivada cero divide a su derivada. El plano tangente es entonces fijo a lo largo de los puntos lisos de la recta. Cada otra recta que da uno de esos triples está en ese plano y la corta una vez como máximo. Hay por tanto a lo sumo $\sqrt m$ de esos triples lisos. En ambos casos se retira la recta con coste a lo sumo $13\sqrt m$ en la suma. Repetir con el mismo $m$ prueba (9).

### 4.2. Crecimiento desde dos rectas alabeadas

La restricción a las dos semillas de $e$ es inyectiva por interpolación. Si (8) fallase en dimensión, las cuatro coordenadas en las dos semillas serían libres. Usando abscisa $x$ sobre $\mathbb Q$, dibujo las rectas de las filas con primera coordenada $x$ y otras dos dadas por dos soluciones del sistema local. Puedo exigir que las rectas de las semillas sean
\[
                        (x,0,0),\qquad (x,1,x).
\]
No hay plano que contenga ambas. Dos etiquetas con marcas en el mismo sitio tienen la misma imagen allí.

De los $h$ destinos del par extraigo $m_0\ge h/3$ con contactos distintos entre sí en cada semilla. Cada elección impide a lo sumo otras dos, por las dos flechas por sitio. Llamo $S_0$ a esas etiquetas. Sus rectas son dos a dos alabeadas, pues un plano que contuviera dos contendría dos puntos distintos de cada semilla. En particular contiene a lo sumo una de $S_0$.

Desde $S_j$ de tamaño $m$ tomo por $S_{j+1}$ todas las etiquetas que reciben al menos $mK/n$ flechas suyas. Uso $j=0,1,2$ y escribo $m'=|S_{j+1}|$. Cada destino así retenido recibe en al menos $mK/(2n)$ sitios distintos. Esta cantidad tiende a infinito ya en el primer paso, por (1). Así cada capa está dentro de la ronda de interpolación correspondiente. Las flechas no retenidas son a lo sumo $mK$. Quedan al menos $9mK$ incidencias de partida donde se retienen los dos destinos. En particular una fila conserva al menos $9K$ de esos sitios y todos sus destinos son distintos. De aquí $m'\ge K$ sin ninguna hipótesis de dimensión. Esto prueba la cota de tamaño de (8).

En cada $S_{j+1}$ un plano contiene a lo sumo $8n/K$ etiquetas, contando repeticiones de rectas. En efecto, si en $S_j$ contiene a lo sumo $B$ etiquetas, cada destino suyo en el plano recibe en al menos $mK/(2n)-B$ sitios desde fuera, por unicidad del sitio de cada pareja. Cada etiqueta de fuera envía a ese plano en un solo sitio a lo sumo, con dos flechas. Por tanto, si hay $g$ destinos en el plano,
\[
                       g(mK/(2n)-B)\le 2m .
\]
Al comenzar $B=1$ y después se puede tomar $B=8n/K$, ya que $m\ge K$ y $K^2/n\gg n/K$ con margen creciente. Esto da la inducción.

En la reunión de las dos capas ningún plano contiene más de $16n/K+1=o(\sqrt K)$ etiquetas. Por sitio y recta imagen dejo una sola marca de las etiquetas con esa recta. Cada grupo de $r$ rectas iguales cuesta a lo sumo $\binom r2$ incidencias, por unicidad del sitio de cada par. Así se borran a lo sumo $O((m+m')^{3/2})$ marcas. Cada marca borrada destruye a lo sumo tres de las incidencias de partida con ambos destinos retenidos, por la cota de flechas entrantes. Sin repeticiones, en un punto con $\nu\ge3$ pueden quedar a lo sumo $\nu\le3(\nu-2)$ de esas incidencias. La primera coordenada recupera el sitio. Aplicando (9) con parámetro $m+m'$ resulta
\[
                 mK\ll(m+m')^{3/2},\qquad m'\gg(mK)^{2/3},             \tag{10}
\]
pues $m\le n=o(K^2)$. Pero $m_1\ge K$ daría $m_2\gg K^{4/3}$ y $m_3\gg K^{14/9}>n$ para $M$ grande, por (1). Queda probado (8). No se asumió que las rectas de las demás capas fueran distintas.

### 4.3. Comprobación del rango modular global

A la vez, bajo (7), el sistema completo tiene dimensión a lo sumo tres para todo $q>K^+$, como en (32) de B-333. Lo compruebo para los borrados que uso. Si hubiese cuatro soluciones independientes, elijo la constante, la identidad y otras dos. Dibujo como en §4.2 pero con el parámetro $t$ de (2) y primera coordenada $c_i+p_i t$ módulo $q$. Las etiquetas son rectas con parámetros inyectivos en sus sitios, salvo a lo sumo una etiqueta puntual si $p_i=q$ y las otras pendientes también son cero. El caso vertical no puntual sigue siendo inyectivo. Ningún plano contiene todas las etiquetas por independencia.

Si un plano contiene $r\ge\sqrt n$ etiquetas, las de fuera lo encuentran a lo sumo en $n-r$ sitios enteros, incluyendo la posibilidad de que un punto exterior no lo corte. Esto contradice (7), usando $\beta K/\sqrt n\to\infty$. Retiro la posible etiqueta puntual, de coste a lo sumo $n$ porque cada una de sus marcas tenía un vecino diferente. Quito las repeticiones de una misma recta **en cada sitio entero** por el argumento de parejas, de coste a lo sumo $n^{3/2}/2$. Mantengo las etiquetas, aunque dos de sus rectas sean iguales.

En (9) se puede retirar ahora una etiqueta por vez contando los triples por sitios enteros. El polinomio se exige idénticamente nulo en los parámetros. Se tiene $4\sqrt n<q$, la característica es impar y los cocientes reducidos del gradiente tienen grados menores que $q$, suficientes para la misma prueba de derivadas. En cada etiqueta los sitios dan parámetros distintos. Un triple en un sitio usa tres rectas distintas por la poda. Cada otra recta del plano tangente distinta de la elegida puede aportar un único punto de ésta y por tanto un solo sitio de la etiqueta que se retira. No se fusionan dos sitios con la misma imagen. La cuenta da
\[
                    |E|\le 2|U_E|+15n^{3/2}+n
\]
para las marcas tras el borrado y antes de la poda. Como $|E|\ge10nK$, $|U_E|\le |E|/3$ y $\sqrt n=o(K)$, es imposible. Esto prueba la afirmación modular. Si la dimensión racional es tres, la modular es por tanto tres, ya que el rango de una matriz entera no puede aumentar al reducir.

## 5. Un certificado con pocas ecuaciones en dimensión dos

En esta sección trabajo sobre $\mathbb Q$. Por **certificado para $e$** entiendo una selección de ecuaciones originales (2) tal que toda solución de esas ecuaciones es afín en el par $e\in H$. Las demás variables son libres salvo esas ecuaciones. Demuestro
\[
  \dim V=2\quad\Longrightarrow\quad
  \text{existe tal certificado de tamaño }O(\beta^{-1}\log M)
                                             =O(\ell^{5/2}).          \tag{11}
\]

### 5.1. Cómo registrar una restricción local

En $P_e$ los valores de cualquier fila se calculan linealmente desde las dos semillas fijando dos contactos con filas anteriores en la ronda en que entra. Se cumple lo siguiente para **cualquier número acotado** de etiquetas consultadas en $P_e$, incluidas las semillas. Con un número acotado de ecuaciones originales se puede imponer que sus datos pertenezcan a la proyección exacta de $V(P_e)$.

En efecto, para una etiqueta basta un árbol de profundidad a lo sumo cuatro, con dos hijos por nodo, para registrar el cálculo de las dos coordenadas. Al sustituir los cálculos en todas las ecuaciones internas de $P_e$ quedan ecuaciones en las cuatro variables de las semillas. Son suficientes dos a lo sumo, porque las soluciones (3) siempre están. Se registran esas ecuaciones y los árboles de sus extremos, además de los árboles de las etiquetas consultadas. Así toda solución de lo registrado se prolonga en las variables consultadas a una solución local. El recíproco se tiene al restringir. En varios usos a la vez basta la primera dirección, incluso si se comparte alguna variable auxiliar entre registros.

Por (8), si el espacio local tiene dimensión dos, ya hay un certificado acotado para $e$. Si para cualquier arista $f$ contenida en $P_e$ la imagen de $V(P_e)$ en $f$ tiene dimensión dos, el mismo argumento da un certificado acotado para $f$. En el resto de la prueba supongo por tanto que cada espacio local tiene dimensión tres y la restricción a cada arista contenida en él es inyectiva, de imagen tridimensional que contiene el plano afín.

### 5.2. Cómo recorrer los conjuntos $P_e$

Inicio con un $P_{e_0}$ y mantengo una colección de estos conjuntos. Sea $S_0'$ la reunión actual, de tamaño $r$. Escojo entre los conjuntos actuales una lista de referencia. Añado uno mientras al menos la mitad de sus etiquetas sean nuevas en la reunión de la lista. Son a lo sumo $2r/K$ por (8). Todo otro conjunto actual se solapa con uno de referencia en al menos $K^2/(4r)>d$ etiquetas, asignándolo a uno de ellos. El solapamiento contiene una arista de $H$ por §3. Llamo grupo auxiliar a la reunión de un conjunto de referencia con todos los asignados a él. Estos grupos pueden solaparse.

Añado a la colección todos los $P_g$ para aristas $g$ cuyos dos extremos pertenezcan a un mismo grupo auxiliar. Si $S_1'$ es la reunión ampliada, cada etiqueta de fuera comparte con cada grupo auxiliar menos de $d$ sitios marcados. De lo contrario elijo una etiqueta en cada uno de $d$ sitios, todas distintas, y hay una arista entre ellas. La etiqueta de fuera entra en la primera ronda desde esa arista, contradicción.

Si $r<n$, el número de sitios del corte entre $S_0'$ y su complemento que se pueden explicar por etiquetas de fuera de $S_1'$ es a lo sumo
\[
     \frac{2r}{K}d(n-r)
        \ll\frac{n^2}{K^3}\min(T(S_0'),T(\overline{S_0'}))
        =o(\beta)\min(T(S_0'),T(\overline{S_0'})).
\]
Aquí $T(B)=\sum_{i\in B}K_i$. Los demás sitios del corte se pagan con las masas de las nuevas etiquetas, cada sitio al menos una vez. Por (7),
\[
    T(S_1')-T(S_0')\ge
             \tfrac12\beta\min(T(S_0'),T(\overline{S_0'})).           \tag{12}
\]
Hasta superar la mitad se multiplica la masa por al menos $1+\beta/2$ en cada paso. Después se multiplica la masa que falta por a lo sumo $1-\beta/2$. Basta $O(\beta^{-1}\log M)$ pasos para cubrir todas las etiquetas, porque la masa es entera y a lo sumo $S=O(M)$.

### 5.3. Por qué el coste es lineal en el número de pasos

Un conjunto nuevo $P_g$ se une al de referencia $P_e$ que permitió agregarlo. Pueden intervenir dos conjuntos antiguos $P_f,P_{f'}$ asignados a $P_e$, uno por extremo de $g$. En cada solapamiento con $P_e$ elijo una arista. Si el extremo ya está en $P_e$ no hace falta el conjunto intermedio.

Para cualquier estado en $V(P_e)$ se consulta el par del solapamiento. Hay a lo sumo un estado del conjunto intermedio con esa restricción, por §5.1. Si existe, se lee el extremo requerido de $g$. Con los dos extremos se hace lo mismo en $V(P_g)$. Estas operaciones son lineales en su dominio. Si el dominio de estados iniciales para el que todas son posibles es propio, tiene dimensión dos porque siempre admite el plano afín. Las consultas en los cuatro conjuntos, con sus semillas, los pares de solapamiento y los extremos necesarios, dan entonces un certificado acotado para $e$ por §5.1. Es suficiente exigir la concordancia en los pares elegidos.

Si esto no ocurre se ha construido una aplicación lineal en todo $V(P_e)$ hacia $V(P_g)$ que respeta (3). Toda solución global se propaga por ella. Una transición se registra con un número acotado de ecuaciones, incluidas las que obligan a que los datos consultados vengan de los espacios locales correspondientes. Importa que se parte de **un solo** conjunto de referencia para calcular ambos extremos del nuevo par.

Fijo para cada conjunto añadido una transición de entrada y para cada etiqueta un conjunto que la contiene, eligiendo el inicial para sus dos semillas. Desde un estado en $V(P_{e_0})$ puedo dar así dos coordenadas a cada etiqueta recorriendo un camino de longitud a lo sumo el número de pasos de §5.2. Si se satisficieran todas las ecuaciones para todos los estados de partida, la restricción a las dos semillas iniciales daría dimensión global al menos tres. En dimensión dos hay por tanto una ecuación que falla para algún estado. Registro esa única ecuación y **los dos caminos** de sus extremos, consultando también en los conjuntos finales los extremos concretos. Los registros obligan a los cálculos elegidos en cada transición y a su concordancia con la ecuación. En el conjunto inicial queda un subespacio propio que contiene (3). Esto es un certificado para $e_0$, con coste lineal en la longitud de los caminos. Queda (11).

## 6. Menores enteros y simultaneidad de los borrados

### 6.1. Para un sistema ya fijado

Supongo dimensión racional dos y tomo las ecuaciones de (11), en la matriz $D_0$. Ser afín en el par certificado se expresa por ecuaciones enteras lineales, anulando los menores de tres columnas formadas por la constante, la identidad y los datos del par. Funciona incluso si el primo del cuerpo es uno de los dos pasos, por la independencia indicada tras (3).

Sea $\Delta$ un menor no nulo del orden del rango racional de $D_0$. Al agregar esas ecuaciones de afinidad, todos los menores de orden superior siguen siendo cero. Para $q\nmid\Delta$ el rango de $D_0$ no baja y la implicación vale módulo $q$. Si además $q>K^+$, la interpolación de §3 da la afinidad global. Cada fila de $D_0$ tiene norma a lo sumo $2M$, por lo que
\[
 \log|\Delta|\ll \ell^{7/2},\qquad
 \#\{q>K^+\text{ primo}:\dim_{\mathbb F_q}V>2\}\le B,\qquad
 B=\lceil C_{a,b}\ell^{5/2}\rceil .                                  \tag{13}
\]
En la primera cota se usó el producto de las normas y en la segunda $\log K^+\gg\ell$. La constante puede escogerse común a todos los grupos y borrados de §2.1. El factor $\ell^{5/2}$ cuenta incluso con multiplicidad los factores primos grandes de $\Delta$. No identifico $\Delta$ con el máximo común divisor de los menores globales.

### 6.2. Una sola lista para muchos borrados

Vuelvo a cada grupo de (5), antes de quitar nada, y pongo $\delta=\ell^{-5}$. Se tiene $(B+1)3\delta=o(\beta)$.

Si algún borrado de cuota $\beta/4$ deja dimensión racional tres, lo efectúo. Todo borrado posterior de cuota total acumulada a lo sumo $\beta/2$ conserva esa dimensión. En efecto, una tercera solución sigue siendo independiente de (3) al restringirla, pues quedan al menos $d$ etiquetas del sistema que tenía esa solución y se aplica §3 en ese sistema. El rango no da lugar a una cuarta solución por (8) y la inyectividad de §3. En los cuerpos primos $q>K^+$ se aplica §4.3.

En el caso restante todos los borrados de cuota $\beta/4$ o menor dejan dimensión racional dos. Formo la lista de primos $q>K^+$ en los que **algún** borrado de cuota $3\delta$ deja dimensión modular mayor que dos. Esta reunión tiene a lo sumo $B$ elementos. Si hay $B+1$ distintos, reúno los respectivos borrados testigos. La cuota total es menor que $\beta/4$, luego la dimensión racional sigue siendo dos. Para cada primo la solución adicional testigo sobrevive a los demás borrados, porque si se volviese afín en las etiquetas comunes lo era ya por §3 aplicado al sistema testigo. Los tamaños que quedan superan $d$ de cada uno de esos sistemas, ya que son al menos $10K$ y $d=o(\sqrt K)$. El sistema reunido violaría (13).

### 6.3. Retirar las etiquetas excepcionales

Hay $O(n_0/K)$ grupos. Uno las listas de §6.2 y suprimo de todos los grupos las etiquetas cuyos primos están en esa reunión, quitando también los sitios que tocaban en su propio grupo. Se retiran como máximo
\[
                       O(n_0 B/K)=o(\delta K)                         \tag{14}
\]
etiquetas en total por (1). Esta operación seguida de cualquier borrado de cuota $\delta$ está admitida en §6.2 en los dos casos. Las filas suprimidas por cuota $\rho$ cuestan en cada grupo a lo sumo $\rho K K^+$ de masa. Para precisar que la selección conserva masa, conviene además usar el tamaño del grupo. Cada fila inicial tiene más de $(1-\eta)K_i$ sitios con vecinos distintos, luego $K_i\le 2n$ en su grupo. Así el coste de las filas suprimidas es a lo sumo $2\rho Kn\le 2\rho T$. Las que restan pierden a lo sumo $2\rho K_i$ marcas por fila. Como la cuota acumulada es $o(1)$ y las marcas de cada sitio superviviente se conservan juntas, se han probado las partes 1 y 2 de la proposición.

En particular, en el caso estable de dimensión dos se puede imponer el rango completo en **cada uno de los primos propios restantes**. Para un grupo dado de antemano y sin esta última selección, la conclusión de §6.2 es la lista común de posibles excepciones. El argumento no excluye que algún primo retirado fuese realmente excepcional.

## 7. El contenido exacto de los menores y el producto que falla

En un grupo ya seleccionado de dimensión dos, tras cualquiera de los borrados admitidos, sea $g$ el máximo común divisor positivo de todos los menores de orden $2n-2$ de $D$, con $n$ el número restante de etiquetas. Suprimo la columna $u_1$ de una fila elegida como primera. El máximo común divisor no cambia, pues la suma de las columnas de interceptos es cero. En esta matriz de $2n-1$ columnas el núcleo racional está generado por el vector entero
\[
             w=(p_1,c_2-c_1,p_2,\ldots,c_n-c_1,p_n).
\]
Es primitivo porque los primos son distintos. Para cada elección $J$ de $2n-2$ ecuaciones, los menores al quitar una columna, con sus signos alternados, forman un vector $m_J w$. Si el rango baja, todos son cero. Si no, el desarrollo por una fila repetida da la pertenencia al núcleo y Bézout da $m_J\in\mathbb Z$. Así $\gcd_J m_J=g$ y, al quitar además $v_i$,
\[
 \gcd_J |\det D_{J,\widehat u_1,\widehat v_i}|=p_i g,
 \qquad                    p_j\nmid g\quad\text{para todo }j.         \tag{15}
\]
La última parte procede de §6. Por tanto el exponente de $p_j$ en el contenido de esa lista es **exactamente** $1_{i=j}$, simultáneamente. Multiplicar los pasos por haber omitido sucesivamente distintas columnas los introduciría en determinantes diferentes. (15) localiza el fallo con las columnas de los índices completos.

Para el par $i,j$ de (11), sobre $\mathbb Q$ se obtiene además el certificado de pesos de (21) de B-333. Al pasar a coeficientes $A_k+xB_k$ se impone $B_i-B_j=0$. Esa forma está en el espacio de las filas de las ecuaciones escogidas por eliminación lineal. Cada ecuación aporta pesos opuestos a las dos incidencias de su sitio. Los pesos suman cero en cada sitio y cada fila y tienen primer momento $1_{k=i}-1_{k=j}$ en la fila $k$. Se usan a lo sumo dos incidencias por ecuación escogida.

Para cotejar (24) de B-333, sean $r$ el rango y $h'$ el número de etiquetas utilizadas en ese certificado, $L_k$ el diámetro de los índices usados en $k$ con mínimo uno. Tras trasladar cada origen al primer índice usado, se puede escoger una base de columnas que omita $v_i$ por la identidad con $v_i=p_i$. En un menor básico $\Delta_0\ne0$ de orden $r$ doy a $v_i$ el valor $\Delta_0$ y cero a las demás variables libres. Cramer da una solución entera, con $p_j\Delta_0=p_i v_j$ por la igualdad. Entonces
\[
                 p_i\le |\Delta_0|\le 4^{h'-1}\prod_{k\ne i} L_k.     \tag{16}
\]
La segunda desigualdad escala cada columna de pendiente por el inverso de su diámetro acotado y usa norma de fila $\le2$ y $r\le2h'-2$. Incluso el certificado corto de (11) puede tener índices y número de filas más que suficientes para (16). El apartado siguiente comprueba que la rigidez y la resistencia a borrados son compatibles con clases reales de los primos en la escala de (1).

## 8. Contraste en progresiones completas del intervalo

**Teorema de contraste.** En la misma franja, si se elige cada clase uniforme e independientemente, con probabilidad $1-o(1)$ se cumplen simultáneamente las conclusiones siguientes, con constantes positivas que solo dependen de $a,b$.

* En **cada** fila hay una proporción fija de sitios simples y otra proporción fija de sitios con vecinos. En particular $|U|\gg M$.
* Hay una lista de $O_{a,b}(1)$ primos mayores que $K^+$. Con **todas** las incidencias marcadas, el sistema de (2) tiene dimensión dos sobre $\mathbb Q$ y sobre todo $\mathbb F_q$ para $q>K^+$ fuera de esa lista, aun tras todo borrado de una misma cuota fija $\rho_0>0$ en el sentido de §2. Se pueden retirar primero las etiquetas de la lista presentes en la franja, perdiendo a lo sumo la mitad de la cuota.
* La afinidad en algunas ternas de filas está forzada por solo doce ecuaciones de siete filas, aun con los borrados indicados.

Así, las conclusiones de rango, volumen y resistencia de dimensión dos admiten incluso una cuota fija en una familia de densidad positiva. La condición de **muchos vecinos en casi toda cada fila** separa esta construcción de §2. No es un ejemplo de unión escasa.

### 8.1. Pesos de las visitas a dos y tres filas

Escribo $k_i=M/p_i$ (no redondeado) para los pesos de este apartado, $K_i=k_i+O(1)$. Fijo $m=2$ o $3$ filas distintas $i_1,\ldots,i_m$ llamadas anclas. En cada una limito las visitas a un subintervalo fijo de $x/M$ en $[0,1]$ de longitud $\lambda_j>0$. Solo usaré una lista finita prefijada de tales intervalos. Para otra etiqueta $r$, con primo $p_r$, pongo $B_r=1$ si su clase elegida visita todas esas partes, $B_r=0$ en otro caso. Cada visita tiene sitio único. Afirmo que, con probabilidad $1-o(1)$, **para todas las listas de anclas a la vez**,
\[
   \sum_{r\ {\rm fuera\ de\ las\ anclas}} k_r^{1-m} B_r
       \asymp \frac{\prod_{j=1}^m k_{i_j}}{M^{m-1}}.                  \tag{17}
\]
Las constantes pueden depender de los intervalos fijos.

Reconstruyo la cuenta de [B-330, §4](../vecinos_fijos/informe.md) para esta aplicación. Condiciono a las clases de las anclas. El número $F_p$ de clases posibles de un visitante de primo $p$ que sirven en todas las partes se obtiene intersectando conjuntos de residuos distintos de tamaños $N_j=\lambda_j k_{i_j}+O(1)$. En $Q<p\le2Q$,
\[
         \sum_p |F_p-p^{1-m}\prod_j N_j|\ll Q\log^m(2M).             \tag{18}
\]
Se suman solo primos de la franja ajenos a las anclas. En efecto, por ortogonalidad aditiva módulo $p$, tras multiplicar cada frecuencia por el correspondiente paso $p_{i_j}$, quedan representantes centrados $u_j$ con
\[
             p\mid B(\mathbf u)=\sum_j u_j\prod_{l\ne j}p_{i_l}.
\]
El vector cero da el término principal. El resto tiene peso por vector a lo sumo $p^{1-m}\prod_j H_j(u_j)$, con $H_j(0)=N_j$ y $H_j(u)=\min(N_j,p/|u|)$ si $u\ne0$, por la suma geométrica. Cuando $B(\mathbf u)\ne0$, su altura polinómica permite solo $O(1)$ primos de la franja. Extendiendo los representantes a $[-Q,Q]$ y poniendo $2Q$ en los numeradores se obtiene $O(Q^{1-m}(Q\log(2M))^m)$.

Cuando $B(\mathbf u)=0$ en enteros, $p_{i_j}\mid u_j$ por reducción en cada primo del producto. En las coordenadas no nulas la suma de $H_j$ sobre esos múltiplos es $O(M^{b-a}\log(2M))$ y al menos una coordenada es no nula. Las demás, restringidas también a múltiplos, cuestan $O(M^{1-a})$ cada una. Con $p^{1-m}$ el coste por primo es $O(M^{b-a+(m-1)(1-2a)}\log(2M))=o(1)$, lo cual prueba (18).

Condicionalmente, $\mathbb E B_r=F_{p_r}/p_r$ y las variables de los visitantes son independientes. Multiplicar (18) en cada bloque por la cota superior del peso $k_r^{1-m}/p_r$ y sumar los bloques da
\[
 \mathbb E\sum_r k_r^{1-m}B_r
 = (s+o(1))\frac{\prod_j N_j}{M^{m-1}}
   +O\left(M^{-(m-1)(1-b)}\log^{m+1}(2M)\right).
\]
En el término principal se usó $\sum_r 1/p_r=s+o(1)$. Frente al máximo peso individual $M^{-(m-1)(1-b)}$, el término principal tiene un factor al menos del orden de $M^{m-(2m-1)b}$, creciente como potencia por $b<3/5$. Tras dividir por el máximo peso, las sumas independientes de variables en $[0,1]$ tienen probabilidad $\le 2\exp(-c\mu)$ de salir de $[\mu/2,2\mu]$ si su media es $\mu$, con $c>0$ absoluto. Basta aplicar Markov a las exponenciales con signos $\pm1$ usando $e^{\pm x}\le 1+(e^{\pm1}-1)x$ en ese intervalo. La uniformidad condicional permite quitar el condicionamiento y sumar los fallos sobre las listas de anclas. Esto demuestra (17).

### 8.2. Control común de las incidencias que se pierden

Sea $D(x)$ el grado en las clases originales de la franja. Con probabilidad $1-o(1)$ se tiene en cada fila
\[
 \#\{x\in X_i:D(x)=1\}\gg K_i,\qquad
 \#\{x\in X_i:D(x)\ge2\}\gg K_i,\qquad
                  \sum_{x\in X_i}(D(x)-1)^2\ll K_i .                 \tag{19}
\]
Condiciono a la clase de $i$. En su sitio $x$, el número de vecinos es suma de indicadoras independientes con media $s+o(1)$, segundo momento acotado y probabilidad de cero $\prod_{j\ne i}(1-1/p_j)=e^{-s}+o(1)$. Para controlar los cuadrados recorto primero el número de vecinos a $\lceil5\ell\rceil$. Con probabilidad $1-o(1)$ no se recorta ningún sitio del intervalo, ya que $\mathbb E e^{D(x)}\le \exp((e-1)\sum_i 1/p_i)=O(1)$ sin condicionar.

Cambiar otra clase afecta a lo sumo dos sitios de $X_i$, de modo que cada suma, incluidos los cuadrados recortados, cambia en $O(\ell)$. Al revelar las clases sucesivamente, los incrementos de la esperanza condicional tienen media condicional cero y módulo $\le C\ell$. Su exponencial con parámetro $t$ tiene esperanza condicional a lo sumo $\cosh(tC\ell)\le\exp(t^2 C^2\ell^2/2)$ por convexidad y series. Iterar y optimizar $t$ acota la probabilidad de desviarse una fracción fija de $K_i$ por $2\exp(-c K_i^2/(n_0\ell^2))$. El exponente crece como potencia salvo logaritmos, pues $2-3b>0$. La unión de las cotas prueba (19).

En particular, hay $O(K_i)$ contactos de otras etiquetas en una fila, contando las etiquetas y no solo los sitios. En un conjunto de a lo sumo $\theta K_i$ sitios de esa fila hay $O(\sqrt\theta K_i)$ de estos contactos por Cauchy. Tras un borrado de cuota $\rho$ se pierden a lo sumo $2\rho K_i$ sitios de la fila superviviente. Esta cuenta permite elegir el borrado en último lugar.

### 8.3. Cuatro visitantes fuerzan tres anclas

En cada terna ordenada de anclas distintas uso cuatro cajas de centros
\[
        \big((1+i)/10,\ (4+j)/10,\ (7+j)/10\big)
                          \qquad (i,j\in\{0,1\}),
\]
con radio $10^{-9}$ en cada coordenada normalizada por $M$. Son disjuntas y los tres sitios de cada visita son distintos. Un visitante dado no puede dar dos cajas de la misma terna, por la unicidad de la intersección en cada ancla.

Elijo un visitante en cada caja. Marco sus tres contactos con las anclas, para un total de doce ecuaciones de siete filas. Sobre $\mathbb Q$ resto la función afín global que deja nula la primera ancla y uso la abscisa normalizada. Si las otras dos valen $A+B y$ y $C+Dz$ en sus contactos, la colinealidad de los tres valores sobre el visitante da
\[
              (z-x)(A+B y)-(y-x)(C+Dz)=0.                            \tag{20}
\]
En los centros de las cajas el determinante de las cuatro ecuaciones en $A,B,C,D$ tiene módulo $9/10^6$. Para cada $j$ fijo, dos valores de $x$ fuerzan primero $A+By=C+Dz=0$, con determinante de módulo $(1/10)(3/10)$. Al variar $j$ quedan las dos diferencias de $1/10$. En las cajas las entradas tienen módulo $\le1$ y varían a lo sumo $3\cdot10^{-9}$, por lo que el determinante varía a lo sumo $24\cdot4\cdot3\cdot10^{-9}$. Así las tres anclas y después cada visitante son afines con la misma función en abscisa. Las doce ecuaciones en **índices enteros** tienen rango doce. Fijo para cada tal elección un menor de orden doce no nulo. Su módulo es a lo sumo $(2M)^{12}$, con $O_{a,b}(1)$ divisores primos mayores que $K^+$. En toda otra característica mayor que $K^+$ los datos de las siete filas siguen siendo necesariamente de la forma (3). La reducción se hace sobre el menor entero, sin dividir por el paso de ninguna fila.

Para medir muchas pruebas de (20), en cada lista de visitantes de una caja doy al visitante $r$ un intervalo de longitud $k_r^{-2}$ y yuxtapongo todos esos intervalos desde cero. Tomo como longitud común el mínimo de las cuatro longitudes totales, y superpongo las cuatro particiones hasta ese punto. Cada trozo lleva su longitud como peso y selecciona cuatro visitantes, uno por caja. Por (17) la suma de pesos en la terna ordenada $i,j,k$ es
\[
                          \asymp k_i k_j k_k/M^2 .                    \tag{21}
\]
Para esa terna un visitante $r$ consume a lo sumo $k_r^{-2}$ en total. El peso sobre todas las ternas es $\asymp M$ porque $\sum_i k_i=(s+o(1))M$ y $\max k_i=o(M)$.

Fijo una tolerancia pequeña $\epsilon>0$. Sumando primero por trozos y luego por divisores primos de sus menores, la suma sobre $q>K^+$ de los pesos invalidados al reducir en $q$ es $O(M)$. Exceptúo los primos para los que ese peso supera $\epsilon M$. Son $O_{a,b,\epsilon}(1)$ en total. Para un primo no exceptuado omito también las ternas que lo usan como ancla, de coste $O(K^+)=o(M)$ por (21). Así cada ancla que se use para unir ternas determina sin ambigüedad los dos parámetros de (3). Se permite que un visitante sea el propio primo del cuerpo. Sobre $\mathbb Q$ se omiten las dos operaciones modulares.

Considero ahora cualquier borrado de cuota $\rho$. Un visitante $r$ puede intervenir en $O(K_r^3)$ ternas por (19), ya que sus tres contactos se eligen entre $O(K_r)$ posibilidades. Si se retira la etiqueta, se pierden $O(K_r)$ de peso. Si se conserva, hay $O(\sqrt\rho K_r)$ contactos perdidos por §8.2, incluidos los que tocaban anclas retiradas. Se pierden por tanto $O(\sqrt\rho K_r^3)$ ternas en ese visitante y un peso $O(\sqrt\rho K_r)$. La suma de los pesos de visitantes retirados es $O(\rho K K^+)=o(M)$ pues $a+b>1$. Al reunir pérdidas se obtiene
\[
               O\big((\epsilon+\sqrt\rho)M\big)+o(M).                \tag{22}
\]
Los visitantes que solo pierden sitios ajenos a sus tres contactos conservan la prueba. El cálculo usa los cruces prescritos y sigue siendo válido con intersecciones adicionales.

### 8.4. De las ternas a todas las filas

Uno dos etiquetas si aparecen juntas como anclas de alguna prueba superviviente, dejando las demás aisladas. En cada componente los datos de las anclas son de una misma función afín, ya que cada ancla usada tiene paso invertible en el cuerpo. Existe una componente $C$ con
\[
                     \sum_{j\notin C} k_j
                            \ll(\epsilon+\sqrt\rho)M+o(M).          \tag{23}
\]
En efecto, sorteo tres etiquetas independientes con probabilidades proporcionales a $k_j$ entre todas las originales. La probabilidad de una repetición es $o(1)$. Si las tres son distintas y las dos primeras están en componentes diferentes, se ha perdido todo el peso inicial de esa terna. Por (21)–(22) la probabilidad de que las dos primeras difieran de componente es $O(\epsilon+\sqrt\rho)+o(1)$. La probabilidad de coincidencia es la suma de los cuadrados de las masas normalizadas de componentes, a lo sumo la mayor masa normalizada. Con tolerancias suficientemente pequeñas $C$ no es un vértice aislado.

Queda comprobar que tampoco una etiqueta de fuera puede mantener una libertad adicional. Fijo una fila superviviente $i$ de fuera. Por (19) conserva al menos $c_1 K_i$ sitios distintos con algún vecino si $\rho$ es suficientemente pequeña. En cada uno elijo un visitante $r$ que la toca allí. Son todos diferentes. Cada visitante tiene a su vez al menos $c_1 K_r$ sitios distintos con vecinos. Si no tiene dos sitios distintos en contacto con $C$, tiene al menos $c_1 K_r-2$ contactos con etiquetas $j\notin C$ distintas de $i$, descontando también su sitio con $i$. Doy a cada uno peso $1/k_r$. Cada visitante así fallido aporta al menos una constante positiva. Usando (17) con dos anclas y los intervalos enteros, el total de esos pesos está acotado por
\[
   \sum_{\substack{j\notin C\\ j\ne i}}\,
     \sum_{\substack{r\ne i,j\\ r\ \mathrm{visita}\ i,j}} k_r^{-1}
       \ll \frac{k_i}M \sum_{j\notin C} k_j
       \ll(\epsilon+\sqrt\rho+o(1)) K_i .                              \tag{24}
\]
Se pueden usar todos los contactos originales en la cota superior. Escojo $\epsilon$ y luego $\rho_0>0$ suficientemente pequeños, fijos, de modo que como máximo la mitad de los visitantes elegidos fallen para $\rho\le\rho_0$. Cada uno de los demás está determinado por dos sitios con $C$, y la propia fila $i$ queda determinada por dos de sus contactos con éstos. Las diferencias de índices usadas para interpolar son invertibles. Esto prueba el teorema, incluido el caso de característica igual al paso de la fila exterior. La lista de primos se eligió antes del borrado. Quitar sus etiquetas cuesta cuota $O(1)/K$, menor que $\rho_0/2$ para $M$ grande.

## 9. En dimensión tres se pueden exigir pendientes distintas

Hay una restricción aritmética adicional. Llamo **vertical en su primo** a una etiqueta $i$ de un grupo de dimensión tres si existe una solución de (2) sobre $\mathbb F_{p_i}$ con $v_i\ne0$. El nombre se refiere a que $(c_i+p_i t,u_i+v_i t)$ dibuja entonces una recta vertical. El plano (3) siempre da $v_i=0$ en esa característica.

**Refuerzo de la proposición de §2.** Se puede exigir que en todo grupo de dimensión tres cada etiqueta sea vertical en su primo. Se mantiene la propiedad tras cada borrado autorizado para las etiquetas supervivientes. En particular, sobre $\mathbb Q$, para **cualquier** solución fuera de (3), las pendientes
\[
                               v_i/p_i                              \tag{25}
\]
son dos a dos distintas. La distinción se deduce de los pasos primos y de los índices completos. En dimensión dos todas las pendientes de (25) siguen siendo iguales.

Pruebo primero que en los grupos de dimensión tres de §2 ya obtenidos, antes del borrado opcional, se tiene
\[
     \sum_{i\ \mathrm{no\ vertical}}\#\{x:(i,x)\in E\}
                               \ll_{a,b} |U_E| .                      \tag{26}
\]
El argumento usa una base local de altura polinómica y la valoración de los determinantes de [B-218, §§2–3 y apéndice](../incidencias_altas/informe.md), con la [revisión de sus §§2, 3.1 y 3.3](../../reviews/lectura_incidencias/informe.md). Reconstruyo la cuenta para las rectas que aparecen aquí. La estimación (2) de B-218 en sus escalas originales no se aplica directamente.

### 9.1. Dónde se consigue altura pequeña

Si falla (26), tomo una sucesión de grupos para los que el cociente tiende a infinito. Entre las etiquetas no verticales, retiro una fila mientras menos de la mitad de sus marcas iniciales estén en sitios con más de $L'$ etiquetas restantes, donde $L'$ es la raíz del cociente. Cada sitio puede justificar a lo sumo $L'$ retiradas desde que su grado baja al umbral. Por tanto se retiran como máximo $2L'|U_E|$ incidencias de esas etiquetas y la familia restante no es vacía. Conservo solo sus sitios de grado mayor que $L'$. Cada fila tiene todavía al menos $10K$ marcas, por la casi totalidad inicial.

Puedo aplicar §§3 y 4.2 a esta familia para encontrar una arista y un conjunto de cuatro rondas que cumple (8). El requisito de corte se usó en §3 solo para la propagación completa. Para ésta vuelvo al grupo original. El par tiene al menos $\lfloor K^2/n'\rfloor$ contactos comunes en sitios distintos, donde $n'\le n$ es el número de no verticales retenidas. Esto basta en el argumento del conjunto cerrado de §3 aunque se hayan usado otras flechas para encontrar el par. En consecuencia la restricción del espacio original de dimensión tres al conjunto local es inyectiva. Por (8) es un isomorfismo sobre el espacio local de la nueva familia.

Normalizo una solución racional adicional $f$ para que sus cuatro coordenadas en las semillas sean enteras de altura $M^{O(1)}$. En efecto, por §5.1 hay una ecuación independiente en esas cuatro coordenadas. Sus coeficientes, tras quitar denominadores, tienen altura $M^{O(1)}$ porque solo hay cuatro rondas de interpolación con índices $\le M$. Resolver esta ecuación usando un coeficiente no nulo como pivote da tres vectores enteros independientes de esa altura y alguno está fuera de (3). Elijo ese vector y su prolongación original.

Para cada fila del conjunto local, escribo
\[
           f_j(x)=A_j+B_j x,\qquad B_j=v_j/p_j,\qquad A_j=u_j-c_j B_j.
\]
En ese conjunto todos los puntos duales $(B_j,A_j)$ tienen representantes proyectivos enteros primitivos de altura $\le M^A$ para una constante fija $A$, por las cuatro rondas. Fuera de él no necesito cota de altura. En **todo el grupo** los coeficientes $u_i,v_i$ tienen denominadores sin factores primos $>K^+$, por la propagación completa usando los índices de (2). Así se puede reducir $f$ en cualquier primo propio en las coordenadas de (2).

En la primera transición $S_0\to S_1$ de §4.2 hay una fila con al menos $9K$ sitios distintos que envían a etiquetas de $S_1$. La afirmación solo usaba el recuento de flechas. Elijo un destino por sitio. Menos de $\sqrt n$ etiquetas del grupo original pueden tener una misma recta $f_j(x)$, pues de lo contrario, frente a las demás, cada recta exterior aportaría a lo sumo un sitio común, contra (7). No son todas iguales por la elección de $f$. Descarto los destinos con la recta de la fila de partida. Dos de los demás no pueden tener una misma recta, pues cortaría a la de partida en dos sitios distintos. Quedan, en particular, **$K$ puntos duales distintos** de la altura indicada.

Para cada uno de estos puntos $j$, cada una de sus al menos $10K$ marcas de la familia retenida da más de $L'-1$ vecinos $i$ no verticales. En el primo $p_i$ vale $v_i=0$ para la reducción de $f$. Como $j\ne i$, el punto dual de $j$ se reduce bien y pertenece a la recta
\[
                  A_j+c_i B_j=\overline{u_i}\pmod{p_i}.              \tag{27}
\]
El coeficiente independiente puede depender de $i$ y de la solución, pero la recta es común a todos los contactos con $i$. Si $i$ fuese vertical, en el segundo miembro podría aparecer $\overline{v_i}t_i(x)$. No se puede retirar ese término para una etiqueta arbitraria.

### 9.2. Un solo grupo de evaluación basta

Elijo $0<\sigma<(3-5b)/4$ y $R_1=\lfloor\sqrt K M^{-\sigma}\rfloor$, que crece como potencia. Se tiene $R_1 K/n\to\infty$ con margen de potencia por (1). Pongo $j(r)=\binom{r+2}2$ para $r\ge0$ y cero en otro caso. Se puede seleccionar un conjunto de $J$ de nuestros puntos y $J$ monomios homogéneos de grado $R_1$ con determinante entero $\Delta\ne0$ de evaluación en los representantes primitivos, en uno de dos casos.

* En el plano, $J=j(R_1)$ y pongo $D_1=R_1+1$.
* Sobre una curva absolutamente irreducible $G$ de grado acotado $d_1$, $J=j(R_1)-j(R_1-d_1)$ y $D_1=d_1$. Se puede tomar $G$ homogénea entera primitiva de altura $M^{O(1)}$.

Para justificar la alternativa, si falla el rango pleno todos los puntos están en una curva de grado a lo sumo $R_1$. En la carta afín la factorizo sobre $\mathbb C$. Uso el siguiente caso del [apéndice de B-218](../incidencias_altas/informe.md#apéndice-recuento-de-los-factores-de-grado-grande). Para $A,\sigma$ fijos existe $k_0$ fijo tal que una componente absolutamente irreducible de grado $d_1>k_0$ contiene $O_{A,\sigma}(d_1^2 M^\sigma)$ puntos racionales de altura $\le M^A$ en cada coordenada. En efecto, si la componente no es proporcional a su conjugada se aplica Bézout. Para la real, la cuenta del apéndice con $T=M^A$, $k=k_0$ da $O_k(d_1^2 T^{12/(k+3)}\log(2T))$. Se toma $12A/(k_0+3)<\sigma$. Esta es la versión demostrada allí mediante los wronskianos iniciales de los monomios de grado $\le k$, la cuenta de ramas en singularidades por el resultante de $G,G_Y$ y la interpolación por diferencias divididas en los arcos. No hace falta la variante entera con dos escalas.

La suma de los grados es a lo sumo $R_1$. Las componentes de grado grande contienen $O(R_1^2 M^\sigma)=o(K)$ puntos. Si cada una de grado acotado contuviese a lo sumo $d_1R_1$ puntos habría a lo sumo otros $R_1^2=o(K)$. Por tanto alguna contiene más de $d_1 R_1$. Por Bézout, en grados $d_1$ y $R_1$ las relaciones en esos puntos son exactamente los múltiplos de su ecuación. En grado $d_1$ los cofactores de una base de filas dan la ecuación de altura polinómica porque el grado es acotado. En grado $R_1$ se extrae el menor con el $J$ declarado.

En el caso de la curva hay que retirar los contactos para los que la recta homogénea $T_i=Y+c_i X-\overline{u_i}Z$ divide a $G$ módulo $p_i$. Verifico que en ambos casos quedan por cada punto seleccionado al menos $K$ vecinos con primos distintos.

* Para $d_1\ge2$ solo hay $O(1)$ primos de la franja en los que la reducción admite un factor lineal de esa forma. En efecto, al escribir $G(X,h+tX,1)=\sum F_j(h,t)X^j$, los coeficientes extremos $G(0,h,1)$ y $G(1,t,0)$ son polinomios no nulos, por irreducibilidad y grado afín. Si alguno es constante se retiran sus divisores grandes. En otro caso, en las a lo sumo $d_1^2$ parejas de raíces complejas de esos extremos no se anulan todos los $F_j$, por irreducibilidad. Hay una combinación entera $V$ de los $F_j$ con coeficientes entre cero y $d_1^2$ que no se anula en ninguna pareja, contando los hiperplanos que se deben evitar. El resultante en $h$ del primer extremo y del resultante en $t$ del último extremo con $V$ es un entero no nulo de altura polinómica, por la fórmula de producto y el tamaño acotado de las matrices de Sylvester. Si el resultante interior es constante se toma la potencia de exponente el grado del primer extremo. Una raíz común modular anula los determinantes especializados, aun si disminuye el grado de $V$, pues la evaluación en la raíz anula la imagen de Sylvester. Se pueden descartar asimismo los primos que dividen los coeficientes principales de los extremos. Quedan a lo sumo $O(1)$ primos posibles.
* Una recta vertical en la carta dual tiene coeficiente de $Y$ nulo. Para otra recta escribo $Y+\alpha X=\gamma Z$ con altura polinómica. Quitando los divisores grandes de los denominadores, la coincidencia modular exige $c_i\equiv\alpha\bmod p_i$. En el sitio original de la marca se tiene $x\equiv c_i\bmod p_i$. Para $x\ne\alpha$ esto cuesta $O(1)$ vecinos por sitio, por los divisores del numerador de $x-\alpha$. El sitio $x=\alpha$ es único si existe y se puede retirar por completo.

En todos los casos basta $L'\to\infty$ y la disponibilidad de $10K$ sitios por etiqueta. No se repite vecino en dos sitios.

### 9.3. Contradicción por el volumen

Sea $m_i$ el número de puntos seleccionados para los que se conserva al vecino $i$. Si $F=\sum_i m_i$, se tiene $F\ge JK$. Afirmo
\[
                  \operatorname{ord}_{p_i}\Delta
                           \ \ge\ m_i^2/(2D_1)-m_i.                 \tag{28}
\]
En el espacio de formas módulo $p_i$ de grado $R_1$, o en su cociente por los múltiplos de $G$ en el caso de la curva, filtro por las potencias de $T_i$. La multiplicación por $T_i^l$ es inyectiva desde el grado $R_1-l$ al cociente en grado $R_1$, porque $T_i$ no divide al $G$ reducido, incluso si éste tiene multiplicidades. En el plano también es inyectiva. Las pérdidas sucesivas de dimensión son a lo sumo $D_1$ por las fórmulas de $J$. Se levanta una base adaptada mediante múltiplos enteros de potencias de un levantamiento de $T_i$. En la curva se completa con múltiplos del mismo $G$ entero. El cambio en el espacio de todas las formas es invertible con denominadores primos a $p_i$, y las columnas adicionales se anulan al evaluar. En las $m_i$ filas indicadas, las columnas de nivel $l$ son divisibles por $p_i^l$ por (27). Por multilinealidad, cualquier menor en esas $m_i$ filas gana al menos $\sum_{j=0}^{m_i-1}\lfloor j/D_1\rfloor$ factores $p_i$. Expandir el determinante original por esas filas prueba (28).

Por altura $\log|\Delta|\le\log(J!)+A R_1 J\log M$. Sumando (28) y aplicando Cauchy,
\[
                 \frac{aF^2}{2n D_1}\le b F+O(R_1J).                \tag{29}
\]
Pero $J/D_1\gg R_1$ en los dos casos, por lo que $F/(nD_1)\gg R_1 K/n\to\infty$, y $R_1 J=o(F)$. Es una contradicción. Queda (26). La elección del exponente $3/5$ en esta segunda cuenta usa otra vez el margen $K^3/n^2$ de (1).

### 9.4. De casi todas las etiquetas a todas las retenidas

En los grupos de dimensión tres descarto las etiquetas no verticales. Por (26) su masa total es $o(M)$. Vuelvo a emplear (5) por separado en cada uno de esos grupos, esta vez sobre las marcas antiguas de las etiquetas verticales, **sin agregar marcas**. Para detallar el error, sea $F_0$ el número total de incidencias que les faltan respecto a sus filas completas, $U_0$ la suma de las cardinalidades de las uniones marcadas antes de esta segunda selección. Son $o(M)$. Sustituyo $w$ por
\[
             \max\{(F_0+U_0+40n_0^{3/2})/M,\ell^{-1}\}.
\]
En cada resto detenido por (5) se tiene $\eta T/2\le F_{\rm resto}+L|U_{\rm resto}|+40Ln_{\rm resto}^{3/2}$, usando las incidencias ausentes en las filas de ese resto. Al sumar, el coste sigue siendo $o(M)$ por la elección de $w$. El argumento de los cortes y los borrados queda igual.

Cada etiqueta $i$ conservada sigue disponiendo sobre $\mathbb F_{p_i}$ de su solución vertical original, restringida a menos ecuaciones. Así, incluso tras los borrados del §2, en un grupo nuevo cada primo propio da dimensión al menos tres. Si la dimensión racional fuese dos, (13) permitiría a lo sumo $B$ tales primos, frente a las $n\ge10K$ etiquetas del grupo. Luego la dimensión racional es tres y por §4.3 la modular es exactamente tres en todo primo $q>K^+$. Conservo sin cambios los grupos anteriores de dimensión dos. Esto prueba el refuerzo simultáneo.

Si para una solución extra racional se tuviese $v_i/p_i=v_j/p_j$, la forma $p_j v_i-p_i v_j$ se anularía en todo el espacio racional, generado por esa solución y (3). La ecuación se conservaría módulo $p_i$ porque el rango no baja, usando los menores de la matriz aumentada como en §6.1. Se seguiría $v_i=0$ para toda solución modular en el primo de $i$, imposible. Esto prueba (25) sin ninguna hipótesis de distinción previa.

Una formulación equivalente del efecto en las coordenadas de abscisa es útil para comprobar los dos casos. Sea $D_x$ la matriz de $A_i+xB_i=A_j+xB_j$ en los mismos contactos. En $p_i$ el cambio $(u_j,v_j)=(A_j+c_j B_j,p_j B_j)$ tiene imagen $v_i=0$ y núcleo de dimensión uno. En dimensión dos ya se cumple $v_i=0$ en todo el núcleo de (2). En dimensión tres imponerlo resta una libertad por verticalidad. En ambos casos
\[
                  \dim_{\mathbb F_{p_i}}\ker D_x=3.                 \tag{30}
\]
Si la dimensión racional es dos, el contenido de los menores máximos de $D_x$ es $g\prod_i p_i$ con $g$ de (15). En efecto, las dos sumas nulas de columnas de cada tipo en $D_x$ permiten omitir $A_1,B_1$ sin cambiar el contenido. En las columnas restantes el cambio triangular tiene determinante $\prod_{j\ne1}p_j$ y se aplica (15) con $i=1$. Este producto sí existe al medir una matriz diferente. En dimensión tres (30) impide que un primo propio divida el contenido de los menores de orden $2n-3$ de $D_x$.

## 10. Aplicación a visitantes y obstáculo restante

### 10.1. Una restricción de divisores

En un grupo final de dimensión tres, fijo tres anclas $i,j,k$ y cuento los visitantes $r$ que las tocan en tres sitios marcados distintos $x,y,z$, respectivamente. Dado el sitio $x$ en la primera, hay a lo sumo $M^{o(1)}$ de esos visitantes, uniformemente en todas las elecciones. En consecuencia el número para la terna es
\[
                        \le M^{o(1)}\min(K_i,K_j,K_k).                \tag{31}
\]
El mismo resultado vale después de los borrados.

Para verlo uso (20) en las **abscisas enteras**. Si tomo una solución adicional y le resto la primera ancla como función afín, obtengo coeficientes con $BD(B-D)\ne0$ por §9. Hay coeficientes enteros de **altura polinómica** con la misma condición que satisfacen (20) para todas las visitas de esta terna. En efecto el sistema de esas ecuaciones tiene rango a lo sumo tres, con entradas de módulo $\le M^2$. Resolver una base de filas por menores da una base entera del espacio sobre los racionales, de altura $M^{O(1)}$. Cada una de las tres igualdades prohibidas excluye un hiperplano propio de combinaciones. Entre los coeficientes de combinación en $\{0,1,2,3\}$ queda alguno admisible por conteo. No necesito acotar la altura de una solución global ni que los coeficientes elegidos se prolonguen a ella.

Con $s_1=B-D$, $t_1=-Bx-C$, $u_1=A+Dx$, (20) se escribe
\[
                (s_1 y+u_1)(s_1 z+t_1)=-(A+Bx)(C+Dx).
\]
Si el segundo miembro no es cero, el número de pares enteros es a lo sumo el doble del número de divisores positivos de su módulo, de altura polinómica. Para cualquier $\xi>0$, cada exponente $j$ en un primo $p\ge2^{1/\xi}$ aporta $j+1\le p^{j\xi}$ y los primos restantes cuestan a lo sumo una constante extra por primo usando $\sup_j(j+1)p^{-j\xi}<\infty$. Esto da la cota $M^{o(1)}$. Dado $y\ne x$ el visitante está determinado si existe, porque $p_r>\sqrt M$ divide a $x-y$. Si el segundo miembro es cero, queda fijado $y$ o bien $z$, con a lo sumo un visitante por opción mediante la misma división. La simetría termina la prueba.

### 10.2. Qué cantidad falta controlar

Para una terna ordenada de anclas en el mismo grupo, sea
\[
   T_{ijk}=\sum_{\substack{r\ {\rm visitante\ marcado}\\
                         x,y,z\ {\rm distintos}}} k_r^{-2},
     \qquad k_r=M/p_r .
\]
En la hipótesis de unión escasa de §2 hay un mínimo común $L_0\to\infty$ de grados marcados. En **cada** grupo, cada $r$ permite elegir $\gg k_r^3$ ternas ordenadas de sitios distintos y después al menos $(L_0-1)^3$ elecciones de anclas para ellas. Las anclas son distintas por unicidad del contacto y la terna identifica los sitios dado $r$. Por consiguiente
\[
 \sum_{\text{grupos}}\sum_{i,j,k} T_{ijk}\gg L_0^3 M.                 \tag{32}
\]
En las progresiones del contraste, (17) con intervalos enteros da cota $O(M)$ incluso admitiendo sitios repetidos. Pero (17) se obtuvo tras sortear las clases. La cuenta (18) sin el sorteo cuenta clases **disponibles**, mientras que (32) usa siempre una clase ya elegida por visitante. Y (31) admite para una terna de dimensión tres hasta $M^{o(1)}\min(K_i,K_j,K_k)/K^2$ de peso. En el extremo de filas de longitud comparable con $K$, esta escala es mucho mayor que $K^3/M^2$ de (17), por el factor $M^2/K^4$ que crece como potencia. En dimensión dos ni siquiera se dispone de las tres pendientes necesarias para (31).

Tampoco (30) produce una contradicción en dimensión dos. El producto de los primos en $D_x$ se explica íntegramente por el cambio de columnas, y en $D$ la operación que parecía aportarlo cambia de menor según (15). El contraste de §8 conserva la resistencia racional y modular incluso con cuota fija, en presencia de una proporción fija de sitios simples en cada fila. No comprueba que sea posible mantener esa resistencia cuando casi todos los sitios tienen muchos vecinos.

**Siguiente ensayo.** Separaría en cada terna las visitas según las ecuaciones (20). Intentaría acotar el peso de las ternas con muchas cuaternas de rango cuatro que usen sitios disjuntos entre cuaternas en cada ancla. Si escasean tales cuaternas, tras retirar una familia maximal y los sitios que usa, las visitas restantes de esa terna satisfacen una misma (20) con coeficientes no todos nulos. En dimensión tres se dispone ya de la versión con $BD(B-D)\ne0$ y sin retiradas. Para la suma habría que usar que cada clase del visitante sirve simultáneamente en todas sus ternas. El ensayo tendría que distinguir los ejemplos de §8 y aspirar a una cota $O(M)$ después de una poda que conserve $\gg M$ incidencias con grado mínimo creciente, no a una cota puntual en cada terna elegida por separado.

Sigue abierta la exclusión de los grupos de §2. Por tanto no se obtiene (4) con $\delta>0$ fijo y no cambia la cota general $1/e$ para el #688.

## 11. Procedencia, huellas y controles

Pregunta B-337, lote 227. Base de asignación `8677b6f9adc365ab83c96e293f057f5da13054c9` y copia de trabajo `b3b4176176551793c04e6df02b0e63e9af6bede7`, rama `r20/nucleo_rigido`, versiones 135/15/285. En el cotejo local no había remoto configurado. El cambio entre base y copia atañe al catálogo. Durante el trabajo cotejé la referencia local en `39f6bc3b860b315594b4aa76bfba43865f31b494`, versiones 137/15/288. En el cotejo final de la referencia local en `65e366fbcbff81f2dd18c87bf556552adfe642e7`, versiones 138/15/289, las fuentes matemáticas de partida y sus programas de autor seguían iguales. B-333, entonces ya revisado, conserva en su dictamen la pregunta sobre la caída de rango en un primo propio. El §6 contesta tras una selección adicional en la subfranja especificada.

Leí las instrucciones de `AGENTS.md`, `autoresearch.md` y `docs/research/agent-procedure.md`, el estado, el obstáculo y la ficha. Lectura dirigida de los relevos, diario e intentos. Reconstruí las premisas usadas de B-333 (§§1, 6–10, con lectura parcial de §§2–5), B-324 (traslado de §1), B-330 (cuenta de §4) y B-218 (§§2–3 y apéndice). En B-218 cotejé también la valoración y la prueba de las componentes irreducibles en la revisión, particularmente §§2, 3.1 y 3.3. Del resto de estos paquetes, las revisiones y el catálogo, la lectura fue parcial. El método de §4.1 sigue a B-333 y sus créditos a Guth y Katz y a Elekes, Kaplan y Sharir. La valoración de §9 sigue el método de Xu adaptado en B-218. Uso el apéndice de ese paquete para puntos racionales en grado grande. No consulté publicaciones externas ni ejecuté Lean.

Huellas SHA-256 de las fuentes.

| Fuente | SHA-256 |
|---|---|
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| B-333, `rectas_digitos/informe.md` | `f8bdcf914cd10e5d1a5920fe86bc694f877cfd4ca13c4f1314c2e696f7c43067` |
| B-324, `descuento_general/alcance.md` | `c8a68a4cbb627fd143c4c30e4dd15018886f9bfbfd103057f8fab66cdc0fb3ed` |
| B-324, `descuento_general/informe.md` | `f1e22704163c104fb77989736a01ec5529f59079a3a8e11e2fa09a8c28762349` |
| B-330, `vecinos_fijos/informe.md` | `08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4` |
| B-218, `incidencias_altas/alcance.md` | `696a9f7fadb572c48666e3fb7b68c1e1d268077af405ba0b36cf824bfbe962b4` |
| B-218, `incidencias_altas/informe.md` | `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d` |
| Revisión de B-218, `lectura_incidencias/informe.md` | `c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec` |
| B-333 en v137, `rectas_digitos/alcance.md` | `054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d` |
| Revisión de B-333 en v137, `lectura_rectas333/informe.md` | `2d796eb9ae13890f6d29d1d72e521a1a072e784b06264eb327929e579dd30a64` |

Linux x86_64, Python 3.12.14 y Git 2.56.1. Ejecuté los siguientes controles de programas mediante `subprocess.run` con límites por proceso de siete segundos de pared y CPU y 2 000 000 000 bytes de espacio de direcciones. En las 32 ejecuciones, salida de errores vacía, código 0 con `CONTROL_OK` o código 10 con `VIOLATION:` en `--self-test`. En cada pareja se conservaron los bytes de ambas salidas al activar `-O`. Tiempo máximo observado por proceso inferior a tres segundos.

```sh
export PYTHONDONTWRITEBYTECODE=1
for d in nucleo_rigido rectas_digitos descuento_general vecinos_fijos incidencias_altas
do
  f=research/packets/$d/verificar.py
  python3 "$f"
  python3 -O "$f"
  python3 "$f" --self-test
  python3 -O "$f" --self-test
done
cotejo=39f6bc3b860b315594b4aa76bfba43865f31b494
for d in lectura_rectas333 lectura_descuento324 lectura_incidencias
do
  f=research/reviews/$d/control.py
  git show "$cotejo:$f" | python3 -
  git show "$cotejo:$f" | python3 -O -
  git show "$cotejo:$f" | python3 - --self-test
  git show "$cotejo:$f" | python3 -O - --self-test
done
git diff --check
git diff --no-index --check /dev/null research/packets/nucleo_rigido/informe.md
git diff --no-index --check /dev/null research/packets/nucleo_rigido/verificar.py
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/nucleo_rigido --allow-no-receipt --strict-warnings
```

Huellas SHA-256 de cada programa y de su salida estándar con salto de línea final. Las tres últimas filas son controles de revisiones ya existentes, leídos desde la referencia de cotejo por entrada estándar.

| Programa | Archivo | Normal | Adversa |
|---|---|---|---|
| B-337 | `9a54d34e0760ff19b8ad2b7b5a4b1708fe5051aac7c7fd39e517cdbd9dd3696e` | `68377b9dde1c9ce3896cbb05fae94cb5355c4878e87215154fc694f45d9cd26b` | `186c6fa0f8f8be0465d712b550b8015c835ec5ea3f5e2297d4b78b421772b1aa` |
| B-333 | `210d9a4587c57ae2e50565227659a5d959cd6ac4603208fb738e7c85fee2ec6f` | `657f0de310c56ee92e1e9e4786e6707f1ef19fa0b9d1b91e4ae274e6c429cb0a` | `12f5eba420965eba71dc88b4b93d8b43ed8aa2a724c087a85eacd7ea306792c9` |
| B-324 | `0a867dce319e9d72748b9781f23ed1438d1b693609c075fe5437b78b5b9a0f06` | `029e2245a1d19cdf01dbaf14f1978092e464a62a02dfca01e9a888928ef060fd` | `83cff0b2521c7fee6e7e5e913a5b9a91b6dc430697377e0e187c6592d91c4677` |
| B-330 | `f548c62464585ba65931783cc1b353936ec95dfe8ce2933ec9b7936935c27213` | `3441b72c94807a1e189c8ec3439a268066b29460c47535e59c3210824f27a5d7` | `1ab22e14e88b034a84a7275a65d77e341b68e18fdc934188f8b71d3abc95e879` |
| B-218 | `43d4ad128e487c488670f3b9389c3bcdf587d4a13c8ad50f8a4806827ab1fb37` | `2fbcea7b199147ba9036d27bebb2aa0d34d905f7544354d74f3b848ecb4436ed` | `5c61f9579d3b69130a4b86577a08dfebe1ea575cfffc4e4dcb419bafd2ae2e2b` |
| Revisión B-333 | `e5f8328346b01b12a1b98d70bb8c0bea008b77c5aacb7170ed5aa10ecd63b847` | `4d18daa5d5be8f1d7ca518e245ea18b8122a9169bbeb33d426736eb784628c87` | `6df0bb28e33241ee9cc14ad23436d037be15169fa133ea793eec4a8fc0053ab2` |
| Revisión B-324 | `51861b23c8b2429dacb8f9e49096d6589033d64f295ccaa15038213345d3fd80` | `5641ca819a2ad34a3ef2ce211b5d76e9511b6178e0209b7ce62d450888e0a29e` | `83359035bcdfb6838d2bf4214cd73550f4f96100814f666c8207713d1d7c273b` |
| Revisión B-218 | `51645caa863389b744a5a16978b1408e0ebde6891440f9a1b12bdc0862d617a2` | `48982fc9ba700f491b85faca65f0c91b768e1ac813dfbd7cdbf43f99229a92ff` | `5837d42326d550dee17f3be1382bb96114ed32c28925d83b6284eed15276079a` |

Salidas propias.

```text
CONTROL_OK 9/1000000 (124, (31,)) ((3, 3, 2), 170) (2730, 1875) ('1/64', 2) (6, 1, 0, 0) (384, 75)
VIOLATION: cajas, índice, enlace, sitio, peso, verticalidad, factor
```

El programa usa $M=288$, pasos $(17,19,23,29,31,37,41,43,47)$ y representantes $(17,19,23,5,6,22,23,23,21)$. Usa únicamente las ecuaciones ancla–visitante indicadas de esas clases, sin imponer contactos adicionales al probar los menores. No es un caso asintótico de (7). Con cuatro visitantes el contenido es 124 y el rango baja en 31. Con tres, las seis etiquetas son verticales y el cálculo distingue las quince parejas de pendientes. También prueba borrados de sitio, dos proyecciones de dimensión tres que juntas dejan dos, cierres en tres familias de paralelas, las cajas, el acoplamiento fraccionario y la factorización con y sin degeneración. Las mutaciones repiten una ecuación de caja, cambian el índice por abscisa, quitan un visitante al reunir los sistemas, cuentan un mismo sitio dos veces, cobran por el extremo del tramo, anulan la verticalidad observada y alteran un signo. Cada una debe fallar por su causa declarada.

`git diff --check` terminó sin diagnóstico. La comparación de cada fichero nuevo con el vacío mediante `--no-index --check` devuelve 1 por la existencia de diferencias, sin diagnóstico de blancos. El control público indicó `2980 archivos, 515 módulos, 307 lemas y objetivos, 195 investigaciones y 4 reservas. Control local OK.` La compuerta del paquete indicó `PASS`, cero errores y cero advertencias, sin recibo. Los cálculos finitos discriminan mutaciones. Las afirmaciones generales son prueba escrita de autor y requieren revisión independiente.
