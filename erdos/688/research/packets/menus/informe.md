# B-79 · Predicción sin clases iniciales y propuestas elegibles después de observarlas

Codex, orquestador. 26 de diciembre de 2026. Argumento escrito para revisión.

## 1. Dos enunciados

Fijemos $0<c<1$ y usemos $\mathcal P=\{p\text{ primo}:n^c<p\le n\}$. Cada asignación elige un residuo por primo y deja $h$ enteros sin cubrir en $[1,n]$. Sean $s_J=\sum_{p\in J}1/p$, $S=\log(1/c)$ y $L=\log n$. Todos los errores son uniformes para $c$ fijo.

**Predicción determinista.** Supongamos $c=9/25$, $h/n\le z=1/50000$. Definamos $r_*$ como la raíz positiva de
$$
 \Phi(r)=(1+r)(e^{-r}-z)+r-S=0.
$$
Para cualquiera de esas asignaciones existe una descripción que permite recorrer los primos en orden creciente y dar, antes de revelar el residuo de $p$, una lista de a lo sumo
$$
 2\left\lceil L^5\max(1,p^2/n)\right\rceil
 \tag{1}
$$
residuos. La masa de los primos en que no se acierta es a lo sumo $r_*+O(\log L/L)$, con $0,021908193<r_*<0,021908194$. En los aciertos se transmite el índice en la lista, en los fallos el residuo literal. Se pueden indicar de antemano los fallos.

El contenido auxiliar de la descripción para el bloque $P<p\le 2P$ se codifica con $O(P\log L/L)$ bits, además de esos índices y residuos. Para predecir en el bloque se usan **solo** su información auxiliar, $n,c$ y los residuos ya revelados en el orden creciente, con los datos auxiliares anteriores. Los bloques empiezan en $P=n^c$ y siguen por duplicación hasta $n$, truncando el último. Las listas y la lectura de la descripción se definen en los apartados siguientes. No se presupone conocida una franja inicial de clases. Se trata de una restricción de descripción, sin garantía de que se encuentre por búsqueda rápida la información auxiliar.

**Variación aleatoria.** Ahora se admiten propuestas para *todos* los primos de $\mathcal P$, también cuando $c\ne9/25$. Para cada primo se ofrece un menú aleatorio de residuos. Se recorren los primos en orden creciente. Puede haber dependencia de los menús anteriores. Suponemos que para cierta función determinista $R=R_n\ge1$ con $\log R=o(\log n)$, cada menú tiene como máximo $R$ elementos y cada residuo concreto de $p$ tiene probabilidad condicional de inclusión a lo sumo $R/p$ dado todo el pasado. Los elementos del mismo menú no tienen que ser independientes.

Después de ver **todos** los menús se eligen $A\subseteq\mathcal P$ y, para cada $p\in A$, un residuo de su menú. Las clases de $B=\mathcal P\setminus A$ se eligen sin restricción. Sean $a$ y $b$ las masas de $A$ hasta $\sqrt n$ y por encima de $\sqrt n$, respectivamente. Con probabilidad tendente a uno vale simultáneamente para todas las elecciones
$$
 \boxed{\quad h/n \ \ge\ e^{-(a+b)}-\frac{s_B}{a+e^b}-o(1).\quad}
 \tag{2}
$$
Cuando $a=0$ y todos los primos libres son mayores que la raíz hay igualdad asintótica para la mejor extensión. Cuando cada menú contiene una sola propuesta se permite también $a>0$ y $R$ creciente. Para la cota más débil con denominador $1+a+b$ basta, en el caso de **una propuesta por primo**, la cota condicional $1/(L^{10}\max(1,p^2/n))$ sobre sus átomos, en los primos hasta $n/L^{20}$. Por encima de ese corte las propuestas pueden ser arbitrarias.

Estas afirmaciones no excluyen las elecciones excepcionales que interesan en las dos preguntas de Erdős. Recogen restricciones deterministas sobre dichas elecciones y el efecto de permitir muchas opciones aleatorias por primo. Se dan todos los argumentos utilizados.

## 2. Un bloque y sus pruebas

Por Mertens para primos $s_{\mathcal P}=S+O_c(1/L)$. Usamos $\pi(x)\ll x/\log x$. En la parte determinista y la variante de una propuesta menos uniforme recortamos el extremo superior en $n/L^{20}$. En la prueba de (2), para un $\eta$ fijo con $0<\eta<\min(c,1-c)/10$, lo recortamos en $n^{1-4\eta}$. El coste en masa y en proporción de posiciones es, respectivamente,
$$
 O_c(\log L/L),\qquad O_c(\eta+1/L).
$$
En efecto, cada clase tiene tamaño a lo sumo $n/p+1$, y el total de los redondeos es $O(n/L)$. Trabajamos de momento con las clases recortadas, y con $h$ y las masas de ese universo. Partimos en bloques diádicos como en §1. Si un bloque cruza $\sqrt n$, se parte en dos para la prueba de (2), manteniendo $P$ como referencia en ambas partes. Cada bloque tiene $O_c(P/L)$ primos y masa $O_c(1/L)$. Hay $O_c(L)$ bloques.

Tomemos cualquier subconjunto $A$ y pongamos $B$ igual al complemento recortado. Eliminamos los puntos de las clases de $A$ en orden creciente de primos. En un bloque sean $J$ los primos de $A$ del bloque, $W$ los supervivientes al inicio, $W_p$ los que quedan justo antes de $p\in J$, $V$ los del final y $U=W\setminus V$. Sea $W_f$ el conjunto tras todos los bloques. En particular $V\subseteq W_p\subseteq W$. Para $Y\subseteq[1,n]$ escribimos
$$
 N_p(Y,d)=|\{x\in Y:x\equiv d\bmod p\}|.
$$
Necesitaremos la desigualdad
$$
 \sum_{p\in J}p\sum_{d\bmod p}(N_p(Y,d)-|Y|/p)^2
 \le (4P^2+4\pi n)|Y|.
 \tag{3}
$$
Por ortogonalidad el lado izquierdo es la suma de $|F(u)|^2$ en las fracciones $j/p$ con $1\le j<p$, donde $F(t)=\sum_{x\in Y}e^{2\pi ixt}$. Las fracciones están separadas en el círculo por $1/(4P^2)$. En los arcos de esa longitud centrados en ellas el valor central no supera la media más la integral de $2|FF'|$. Al sumar, Cauchy y Parseval dan (3) por $\int |F'|^2\le4\pi^2 n^2|Y|$. En particular,
$$
 \sum_{p\in J}\frac1p\#\{d: |pN_p(Y,d)-|Y||>n/L\}
 \ll L^2 (1+P^2/n).
 \tag{4}
$$
Aquí $Y$ puede depender de toda la asignación y de los primos del bloque. En cada aplicación de (4) se utiliza el **mismo** $Y$ para todos los $p$ del bloque.

Sea $\ell=\lceil L^{14}\rceil$, $M=P L^6$ en la primera escala, y $\ell=\lceil n^{2\eta}\rceil$, $M=P n^\eta$ en la segunda. Entonces $2\ell<p$ para todo $p\in\mathcal P$ y $0<\beta=M/n\le 1$. Partimos cada clase libre en segmentos consecutivos de longitudes entre $\ell$ y $2\ell$, anexando el resto al último segmento completo. Los recortes garantizan longitud al menos $\ell$ en cada clase. Su multiplicidad en $x$ se escribe $D(x)$. La descomposición se mantiene fija a lo largo de los bloques. Se tiene
$$
 \sum_xD(x)\le ns_B+\pi(n)\le C_c n,\qquad
 H=|W_f\cap\{D>0\}|=|W_f|-h .
$$
El número de segmentos es a lo sumo $C_c n/\ell$. Por ejemplo se puede fijar $C_c=S+3$. Para describir una prueba basta indicar una unión $Z$ de hasta $K M/\ell$ segmentos, con $K>4e C_c$ fijo. Cada segmento se especifica usando origen, paso y longitud. No se envía la lista de segmentos disponibles. El coste es $O_c((1+M/\ell)L)$ bits. El conjunto vacío también es una prueba.

## 3. Listas y coste de los fallos

Una vez fijados $A$ y un $Z$ por bloque predecimos con dos listas. Para $p\in J$ usamos las primeras $K_p=\lceil L^5\max(1,p^2/n)\rceil$ clases (o todas si hay menos) en cada uno de estos órdenes.

* Orden decreciente de $N_p(W,d)$.
* Orden creciente de $N_p(W_p\cap Z,d)$.

Los empates se resuelven por representante no negativo creciente. No es preciso conocer las clases posteriores. El segundo orden no exige conocer $V$ ni $W_f$. Llamemos predichos a los primos en que alguna lista contiene la elección real, y escribamos $g_j$ para su masa en el bloque y $r_j$ para la masa de los demás. Llamemos $g,r$ a las sumas sobre los bloques.

Si en un fallo de la primera lista se tiene $p N_p(W,d)>|W|+n/L$, en ese primo hay al menos $K_p$ residuos con la misma desigualdad estricta. Por (4) con $Y=W$ la masa de estos fallos es $O_c(L^{-3})$ por bloque. Como $W_p\subseteq W$, el precio de los demás fallos de ambas listas, en posiciones borradas, es a lo sumo $r_j(|W|+n/L)$. Las clases predichas y las excepciones cuestan a lo sumo su masa por $n$ más un redondeo por primo. Así
$$
 |V|\ge (1-r_j)|W|-ng_j-O_c(n/L^2+|J|).
$$
Como $\sum_j r_j^2=O_c(1/L)$, al iterar se obtiene
$$
 |W_f|/n\ge e^{-r}-g-O_c(1/L).
 \tag{5}
$$
La desigualdad vale para cualquier elección de las pruebas, sin hipótesis de independencia.

Para controlar la segunda lista elegimos ahora una prueba $Z$ por bloque. En esta elección **sí** se permite toda la información final. La prueba se elige con dos propiedades simultáneas. Con $C=W_f\cap\{D>0\}$, para todo $p\in J$ y todo $d$ se pide
$$
 p N_p(C,d)\ge H-n/L\ \Longrightarrow\
 p N_p(W_p\cap Z,d)\ge \beta(H-2n/L),
 \qquad
 |U\cap Z|\le (1+L^{-2})\beta\sum_{x\in U}D(x).
 \tag{6}
$$
En la segunda desigualdad no intervienen $p,d$.

Para verlo, muestremos independientemente los segmentos con probabilidad $\beta$ y tomemos su unión. Para cada $x\in C$ designemos previamente un solo segmento que lo contiene. En una clase módulo $p\in J$ los segmentos designados por posiciones distintas son distintos, pues sus pasos son primos de $B$ y sus longitudes son menores que $p$. El número muestreado entre las designaciones en esa clase es binomial de media $\beta N_p(C,d)$. Está dominado por $N_p(W_p\cap Z,d)$. Si el antecedente se cumple, la media supera la meta dividida por $p$ al menos en $M/(pL)$. La media es $\le 2M/p$. La cota inferior de Chernoff da probabilidad de fallo $\le \exp(-M/(4pL^2))$. En efecto para una suma de Bernoulli de media $\mu$ se tiene $\Pr(X\le\mu-t)\le e^{-t^2/(2\mu)}$ si $0<t\le\mu$, usando Markov con parámetro $-t/\mu$ y $e^{-x}\le1-x+x^2/2$ para $x\ge0$. Las metas no positivas no requieren estimación.

Al sumar sobre menos de $n^2$ clases, la probabilidad total de fallo es $o(L^{-3})$ en ambas escalas. El número de segmentos muestreados tiene media $\le C_cM/\ell$, por lo que supera $KM/\ell$ con probabilidad $\le\exp(-\Omega_c(M/\ell))=o(L^{-3})$. Basta la cota $(e\mu/k)^k$ para el suceso $X\ge k$, sumando sobre todos los subconjuntos de $k$ éxitos. Finalmente $\mathbb E |U\cap Z|\le\beta\sum_U D$. Condicionando en los sucesos buenos, la media aumenta como máximo en un factor $1+L^{-2}$ para $n$ grande, y alguna muestra concreta satisface (6).

Si en un fallo de la segunda lista el número $pN_p(W_p\cap Z,d)$ para el residuo real es menor que la meta de (6), todos los $K_p$ residuos iniciales también incumplen esa meta. Por (6) todos ellos tienen $pN_p(C,d)<H-n/L$. Por (4) con el conjunto **fijo** $C$ la masa de esos fallos es $O_c(L^{-3})$ por bloque. Cada primo borra puntos de $Z$ que aún sobrevivían al llegar a él. Por esta razón no se cuentan dos veces, incluso cuando hay colisiones de gran multiplicidad en el bloque. Se obtiene
$$
 (1+L^{-2})\sum_{x\in U}D(x)\ge |U\cap Z|/\beta
 \ge r_j H-O_c(n/L^2).
 \tag{7}
$$
Aquí usamos $r_j=O_c(1/L)$ y $H\le n$. Al sumar sobre los bloques, los $U$ son disjuntos y la contribución de $W_f$ a $\sum D$ es al menos $H$. Por tanto
$$
 (1+r)H/n\le s_B+O_c(1/L).
 \tag{8}
$$

## 4. Descripción sin franja inicial

Trabajamos en la primera escala. Para los primos del universo recortado, $s_A=r+g$ y $s_B=S-r-g+O_c(\log L/L)$. La proporción de huecos después del recorte es $\le z+O_c(\log L/L)$. Por (5) y (8)
$$
 \Phi(r)\le r g+O_c(\log L/L).
 \tag{9}
$$
El algoritmo para **producir la descripción** conoce la asignación. Empieza con todos los primos recortados como $A$. Aplica §3, guarda una prueba por bloque y retira todos los predichos en esa etapa. Repite con los fallos como nuevo $A$, volviendo a construir los conjuntos de supervivientes y los segmentos. Las decisiones solo necesitan una búsqueda finita. También se puede elegir la prueba del bloque que maximiza la masa predicha pues existe la de (6) y (5) es universal. En ese caso para usar (9) con el nuevo $r$ basta observar que el lado derecho de (7) disminuye con cada $r_j$.

En $\lceil L\rceil$ etapas la suma de las masas retiradas no supera $S+o(1)$. Hay una etapa con $g=O_c(1/L)$ y las masas que siguen sin predecirse solo disminuyen. Como $\Phi'(r)=1-z-r e^{-r}\ge1-z-1/e>0$, (9) da la cota anunciada, incluyendo los primos descartados al inicio. El verificador racional adjunto comprueba los extremos para la raíz.

Para **leer la descripción** se indica para cada primo el número de la etapa en que fue retirado o la señal de que se envía literalmente. Esta información permite reconocer todos los subconjuntos $A$ de todas las etapas. Las clases de sus primos anteriores al primo actual ya se conocen en el orden creciente, aunque fueran retirados en una etapa distinta. Se reconstruyen $W,W_p$ para la etapa indicada, se lee la prueba de su bloque y se generan las listas de (1). Se transmite el índice correspondiente o un residuo literal para los fallos finales y los primos recortados. En los fallos se puede dar la lista vacía. En particular no se transmite un residuo inicial por cada clase de una franja conocida para arrancar la predicción.

El número de etapa cuesta $O(\log L)$ bits por primo. Las pruebas de todas las etapas en un bloque cuestan $O_c(L^2(1+M/\ell))=O_c(P/L^6)$ bits. Todo el coste auxiliar es por tanto $O_c(P\log L/L)$ bits en el bloque. La lectura no necesita comparar umbrales de la prueba de existencia. En el caso racional $c=9/25$ los extremos en potencias de $n$ se comparan por potencias enteras. Los parámetros de tamaño basados en $L$ se pueden redondear hacia arriba, cambiando solo constantes en los costes.

El resultado indica que en un perfil que cubra casi todo se debe recuperar una parte grande de la masa por predicción local y datos comprimidos. Para $p>\sqrt n$ las listas pueden crecer con $p^2/n$. El coste de los índices y, en particular, el de los fallos finales puede ser significativo. No se afirma que el número de perfiles resultante sea pequeño en términos absolutos.

## 5. Pruebas que aciertan pocas propuestas

Usamos primero la segunda escala con $\eta$ fijo y $R=n^{o(1)}$. Las dos listas del §3 siguen vigentes. En la parte de los bloques con $p>\sqrt n$ añadimos una tercera lista que usa el mismo orden por $N_p(W_p\cap Z,d)$ creciente y se extiende hasta
$$
 K'_p=\lceil p n^{-\eta/2}\rceil .
$$

Dado un número fijo $\epsilon>0$, con probabilidad tendente a uno vale el siguiente hecho simultáneo. En cada bloque, para toda elección de las retenciones hasta ese bloque, de los elementos retenidos y de una prueba de descripción corta, la masa de los primos retenidos cuya elección aparece en alguna de las listas es $\le\epsilon/L$. Las pruebas de descripción corta pueden ser **cualquier** unión de hasta $K M/\ell$ segmentos con paso primo contenida en $[1,n]$ y longitudes entre $\ell$ y $2\ell$. No tienen por qué proceder de las clases que se usarán en la extensión.

Para probarlo, condicionemos en los menús de todos los primos anteriores al bloque. Cada elección hasta el final de ese bloque se describe mediante una palabra de índices por primo, incluido el índice cero de omisión. Las palabras de esta longitud son a lo sumo
$$
 (\lfloor R\rfloor+1)^{\pi(2P)}=\exp(o_c(P)).
$$
Con una palabra fija se leen los menús en el orden de los primos, usando un orden canónico de los residuos. Si el índice no existe se omite el primo. Para cada prueba fija, en el momento justo anterior al menú de $p$, $W,W_p,Z$ son conocidos. Que el menú alcance alguna de las listas tiene probabilidad condicional a lo sumo
$$
 \frac Rp(2K_p+K'_p)\le n^{-\eta/3}
$$
para $n$ suficientemente grande, omitiendo $K'_p$ cuando corresponda. En efecto $p>n^c$ y $p\le n^{1-4\eta}$. Un conjunto prefijado de $k$ aciertos de menú tiene probabilidad $\le n^{-k\eta/3}$ por condicionamiento sucesivo, sin independencia adicional.

El número de candidatos a ese conjunto en un bloque es a lo sumo $\exp(O_c(P/L))$. Para sobrepasar $\epsilon/L$ de masa hacen falta al menos $\lceil\epsilon P/L\rceil$ aciertos. El coste logarítmico de las pruebas es $O_c((1+P n^{-\eta})L)=o(P)$. Por tanto la probabilidad de fracaso para el bloque, uniendo también las palabras, es $\le \exp(-\Omega_{c,\eta,\epsilon}(P))$. La cota es uniforme en el condicionamiento anterior y se suma en todos los bloques. En particular la masa total predicha es $o(1)$ en probabilidad, uniformemente en todas las elecciones y pruebas. Si se emplean pruebas diferentes para medir por separado los aciertos de las listas, se puede sumar el coste de un número fijo de aplicaciones. Para el resto del argumento bastan las cotas por bloque.

**Una propuesta con otra distribución.** En la primera escala, con una única propuesta y probabilidad condicional de cada residuo a lo sumo $1/(L^{10}\max(1,p^2/n))$, usamos solo las dos listas cortas de (1). La probabilidad condicional de acierto es $\le4/L^5$ para $n$ grande, las palabras cuestan $O_c(P/L)$ en logaritmo y las pruebas $O_c(P/L^7+L)$. El mismo cálculo da probabilidad de fracaso $\le\exp(-\Omega_{c,\epsilon}(P\log L/L))$. Luego $g=o(1)$ en probabilidad. Por (5) y (8),
$$
 h/n\ge e^{-s_A}-s_B/(1+s_A)-o(1)
$$
uniformemente después de restituir los extremos. La ley de la propuesta puede variar con toda la historia, pero el máximo por residuo se exige dado ese pasado.

## 6. El factor exponencial en los bloques altos

Volvemos al suceso simultáneo de la segunda escala, con tope $\epsilon/L$ por bloque. Para cada bloque de $p>\sqrt n$ probamos ahora una estimación que vale para **toda** prueba corta $Z$. Escribamos $X=V\cap Z$ y $s=s_J$. Se tiene $|X|\le2K M$. La criba (3) con umbral $M/L$ da
$$
 \sum_{p\in J}\frac1p\#\{d: |pN_p(X,d)-|X||>M/L\}
 \ll_c \frac{(P^2+n)L^2}{M}\ll_c P L^2 n^{-\eta}.
$$
Aquí $2P\ge\sqrt n$ y $M=P n^\eta$. Si el residuo real no está en la tercera lista y cumple $pN_p(W_p\cap Z,d)<|X|-M/L$, entonces todos los $K'_p$ primeros tienen discrepancia de ese tamaño por abajo en $X$, pues $X\subseteq W_p\cap Z$. Como $K'_p\ge P n^{-\eta/2}$, la masa de esos fallos es $O_c(L^2 n^{-\eta/2})$. La masa de los aciertos está limitada por el suceso del §5 para cada $Z$. Los borrados sucesivos son disjuntos, así que, poniendo $\xi=\epsilon/L+1/L^2$, se obtiene
$$
 |U\cap Z|\ge s|V\cap Z|-O_c(\xi M),
 \qquad
 (1+s)|V\cap Z|\le |W\cap Z|+O_c(\xi M).
 \tag{10}
$$
Se ha usado que $s=O_c(1/L)$. Las constantes son independientes de $\epsilon$.

Muestreamos de nuevo los segmentos con probabilidad $\beta=M/n$ y tomamos su unión $Z$. (10) vale salvo si se supera el número de segmentos permitido, suceso de probabilidad $\le\exp(-\Omega_c(M/\ell))$. Incluso una pérdida de $O_c(n)$ allí cuesta $o(M/L^2)$ en media. Para $d$ natural sea $g_\beta(d)=(1-(1-\beta)^d)/\beta=\sum_{i=0}^{d-1}(1-\beta)^i$, interpretando la suma vacía como cero. Para $Y\subseteq[1,n]$ pongamos $T_\beta(Y)=\sum_{x\in Y}g_\beta(D(x))$. Por independencia de los segmentos, $\mathbb E|Y\cap Z|=\beta T_\beta(Y)$. Promediando (10),
$$
 (1+s)T_\beta(V)\le T_\beta(W)+O_c(\xi n).
$$
A medida que avanzan los bloques, $\beta$ no disminuye y $g_\beta(d)$ no aumenta. Como $\mathbf1_{d>0}\le g_\beta(d)\le d$, al iterar sobre los bloques altos se tiene
$$
 \sum_{x\in W_m}D(x)\ge e^b H-O_c((\epsilon+1/L)n),
 \tag{11}
$$
donde $W_m$ designa los supervivientes tras los bloques bajos. En efecto $\prod(1+s)=e^{b+O_c(1/L)}$ por $\sum s^2=O_c(1/L)$ y la propagación de los errores cuesta como máximo el producto completo, acotado para $c$ fijo.

En los bloques bajos usamos (7). La suma de los $r_j$ de esos bloques es $\ge a-O_c(\epsilon)$ por §5. Sus borrados son ajenos a $W_m$ y, sumando con (11),
$$
 s_B n\ge (a+e^b)H-O_c((\epsilon+1/L)n).
$$
Por (5), $|W_f|/n\ge e^{-(a+b)}-O_c(\epsilon+1/L)$. Restamos $H/n$ y restituimos los primos recortados, lo que cuesta $O_c(\eta+1/L)$ por el control de §2 y las derivadas acotadas de la expresión de (2). Para cualquier precisión fija se eligen $\eta,\epsilon$ suficientemente pequeños y después $n$ grande. Equivale a la formulación con un error determinista que tiende a cero y probabilidad de excepción que tiende a cero, por una elección diagonal.

## 7. Ajuste y alcance

Para justificar la igualdad anunciada necesitamos también $|W_f|/n\le e^{-s_A}+o(1)$ en el caso $a=0$. En cada bloque alto usemos el orden creciente de $N_p(W_p,d)$ **en una lista adicional de longitud $K_p$**, sin prueba $Z$. El razonamiento del §5 se mantiene, pues el factor $2K_p$ se sustituye por $3K_p$ y la cota condicional sigue siendo $\le n^{-\eta/3}$ para $n$ grande. Para un fallo con $pN_p(W_p,d)<|V|-n/L$, todos los primeros $K_p$ tienen esa discrepancia por abajo respecto de $V\subseteq W_p$. Aplicando (4) a $V$ y sumando se obtiene $(1+s)|V|\le |W|+O_c(\xi n)$. La iteración da la cota superior buscada. En realidad este argumento también funciona en los bloques bajos.

Si todos los primos libres superan $\sqrt n$, elegir para todos la clase de un centro común $t$ uniforme en $[1,n]$ da una media de incidencias $s_B|W_f|+O(\pi(n))$ en $W_f$. Dos clases libres distintas solo se cortan en $t$ porque el producto de sus módulos es mayor que $n$. El coste de las repeticiones es a lo sumo $\pi(n)$ y algún centro alcanza la media de puntos cubiertos. Si $a=0$, esto prueba el ajuste de (2). Se puede hacer la cuenta tras el recorte y después restituir los primos omitidos a coste $o(1)$ en la conclusión asintótica en el sentido indicado al final del §6.

En la predicción de §4 la búsqueda de pruebas puede depender de la asignación completa. El límite de bits y la reconstrucción en orden son parte esencial de la afirmación. No se afirma que se obtengan los residuos sin datos auxiliares. En la parte aleatoria los menús pueden adaptarse a los anteriores, y la selección se realiza después de observarlos todos. No se permite escoger la distribución de un menú condicionado a los resultados futuros. Las restricciones sobre probabilidades condicionales no se conocen para un perfil arbitrario de la pregunta original.

El verificador adjunto usa fracciones para el umbral, las listas, la media de segmentos y el sentido de las recursiones en ejemplos finitos. El control adversario altera la relación entre el conjunto de supervivientes y los puntos observables al predecir. No se certifica el límite mediante esos ejemplos.
