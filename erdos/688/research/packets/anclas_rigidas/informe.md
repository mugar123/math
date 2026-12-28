# B-353 · Ternas de anclas en grupos rígidos

Codex, producción `anclas_rigidas`, lote 255. Prueba escrita de autor. La revisión independiente queda pendiente.

## Pregunta inicial

En la franja fija $1/(e-1)<a<b<3/5$ de B-337 §§1–2, quiero excluir que una masa proporcional a $M$ de las incidencias de una unión escasa proceda de grupos de dimensión tres. Mi primer ensayo es acotar el peso de (32) de B-337 con las tres congruencias simultáneas del visitante sobre la cuádrica (20). Como prueba adversa considero los contactos concurrentes, varias visitas a un mismo sitio y el caso de las pendientes iguales. Una exclusión dejaría por resolver la dimensión dos antes de inferir una mejora estricta en $1/e$ por (4) de B-337. Mi criterio de cierre es una exclusión, una reducción sustancial o una obstrucción demostrada a la vía elegida.

**Resultado propuesto.** En esa franja, para $M$ suficientemente grande no hay **ningún** grupo final de dimensión tres de B-337 §§2 y 9. Basta que el mínimo de grados de los sitios marcados del grupo tienda a infinito y que se conserven las demás garantías de la selección. Por tanto, si $|U|=o(M)$, se puede exigir que **todos** los grupos seleccionados tengan dimensión dos. En §10 demuestro además que en esos grupos la afinidad en muchos pares concretos se certifica con un número acotado de ecuaciones y con muchas realizaciones disjuntas por par. El §10.6 impone la misma condición al restringir las clases ya elegidas a muchas subprogresiones a la vez. Esto deja abierta la exclusión de la dimensión dos y la mejora de $1/e$.

La prueba cambia el orden de la cuenta. En una terna dada de anclas, el visitante está representado por la misma recta en sus tres contactos. Conservo esa recta al variar **todas** las anclas. En el plano dual cada contacto da una congruencia de dos puntos, con un módulo que depende del par. Pruebo una desigualdad de determinantes para sumar esas congruencias y una cota por inducción en el número de puntos. Las curvas de grado acotado necesitan un tratamiento aparte. En particular una concurrencia de muchas filas en un solo sitio puede dar todas las parejas sin aportar muchas incidencias por fila.

La estimación decisiva es (17). Para $m$ filas con una solución de altura polinómica que satisfaga (2) y tenga pendientes distintas, tras perder $o(K_i)$ sitios por fila, el número de marcas en sitios de grado superior a una constante es $O(mM^{0{,}38})$. Las longitudes de las filas son al menos del orden de $M^{1-b}$ y $1-b>0{,}4$. El §8 obtiene una parte suficientemente grande de un grupo de dimensión tres en la que se dispone de esa solución.

## 1. Objetos y antecedente utilizado

Sea $1/(e-1)<a<b<3/5$ fijo. En $[1,M]\cap\mathbb Z$ se elige una clase por cada primo $M^a<p_i\le M^b$. Uso
\[
 X_i=\{c_i+p_i t:0\le t<K_i,\ t\in\mathbb Z\},\qquad
 1\le c_i\le p_i,\qquad K_i=1+\lfloor(M-c_i)/p_i\rfloor,\qquad
 k_i=M/p_i .
\]
Escribo $U=\bigcup X_i$, $K=\lfloor M^{1-b}/100\rfloor$ y $K^+=\max K_i$. En particular $K_i=k_i+O(1)\ge90K$ y $K^+<\min p_i$ eventualmente. Dos filas comparten a lo sumo un sitio ya que $p_i p_j>M$. Los primos son distintos. Por la estimación elemental de [B-333, §1](../rectas_digitos/informe.md) la masa $S=\sum K_i$ es $(\log(b/a)+o(1))M$.

Para el §8 uso la [proposición de B-337, §§2–4 y 9](../nucleo_rigido/informe.md) con su [dictamen](../../reviews/lectura_rigidez337/informe.md). Para precisar la entrada, si $|U|=o(M)$, hay grupos disjuntos en filas con marcas en sus sitios. Reúnen $S-o(M)$ marcas. Cada fila seleccionada conserva $(1-o(1))K_i$ marcas y en cada sitio marcado de cada grupo hay al menos $L_0\to\infty$ etiquetas marcadas de ese grupo, con ambos límites uniformes. En un grupo de $n$ etiquetas el sistema
\[
 f_i(t_i(x))=f_j(t_j(x)),\qquad
 t_i(x)=(x-c_i)/p_i,\qquad f_i(t)=u_i+v_i t                             \tag{1}
\]
usa todas las parejas de marcas en cada sitio. Tiene dimensión dos o tres sobre $\mathbb Q$. Contiene el plano de soluciones $u_i=A+B c_i,\ v_i=B p_i$. Se aplica la **segunda selección** del §9.4 de B-337. Para dimensión tres utilizo las siguientes propiedades antes de cualquier borrado opcional.

* Para cada $q$ primo $>K^+$, (1) tiene dimensión tres sobre $\mathbb F_q$. En $q=p_i$ hay una solución vertical, es decir, con $v_i\ne0$. Se conservan los índices originales, aun en esa característica.
* Existen dos etiquetas desde las que se alcanza todo el grupo por rondas de interpolación. En cada ronda se incorporan las filas que tocan las ya alcanzadas en dos sitios marcados distintos. El conjunto $P$ alcanzado tras cuatro rondas contiene al menos $K$ etiquetas y el sistema restringido a $P$ tiene dimensión a lo sumo tres sobre $\mathbb Q$.

Para la segunda propiedad se toma una arista del grafo $H$ de B-337 §3. Allí se demuestra la existencia de una arista y la propagación completa bajo (7) de ese trabajo, con $n^2/K^3\ll M^{5b-3}$ y $n\ge10K$. Su (8) da las dos conclusiones sobre $P$. Al volver a seleccionar en §9.4 se recuperan los mismos cortes. La inyectividad al restringir al par, por interpolación, muestra que la dimensión en $P$ es exactamente tres y que todo estado local se prolonga al grupo original.

En el §8 explico por qué estas propiedades bastan aun cuando se desconozca una cota polinómica para la altura en el grupo entero. Los §§2–7 son independientes de la prueba de selección. El §10 da una segunda vía, que solo usa la primera selección de B-337 §2.1 para la aplicación a uniones escasas. En ellos fijo
\[
                              \epsilon=1/100.
\]
Los exponentes de altura que aparecen son constantes, por grandes que sean. Se usan logaritmos naturales.

## 2. El módulo de un contacto

Considero $m\le M^b$ etiquetas de la franja, con una selección de marcas y una solución racional de (1) entre ellas. Supongo de momento que
\[
 f_i(t)=(U_i+V_i t)/d_i,\qquad d_i>0,\qquad
 \gcd(U_i,V_i,d_i)=1,\qquad p_i\nmid d_i V_i ,                         \tag{2}
\]
con $U_i,V_i,d_i$ enteros de altura polinómica en $M$. Exijo que las pendientes en $x$ sean distintas dos a dos. Defino el punto dual
\[
 P_i=(X_i':Y_i':Z_i)=(V_i:p_i U_i-c_i V_i:p_i d_i),\qquad
 (B_i,A_i)=(X_i'/Z_i,Y_i'/Z_i).
\]
Es un representante entero primitivo por (2). Fijo $A_0\ge1$ tal que todas las alturas de (2) y de estos representantes son $\le M^{A_0}$. Como función de la abscisa, el valor de la fila es $A_i+x B_i$. En cada sitio común marcado $x$ los puntos duales de las filas marcadas están en una misma recta $Y+xX=yZ$ con $y$ el valor común.

Para una marca de $i$ pongo
\[
 e_i(x)=\gcd(d_i,U_i+V_i t_i(x)).
\]
La llamo regular si $e_i(x)\le M^\epsilon$. Incluso en la fila completa se pierden al quitar las demás a lo sumo
\[
             \tau(d_i)(K_i M^{-\epsilon}+1)\ll_{A_0} K_i M^{-\epsilon/2}. \tag{3}
\]
En efecto, para cada divisor $l>M^\epsilon$ de $d_i$ la condición de divisibilidad por $l$ en el numerador exige una sola clase de índices o es imposible. Un factor primo de $l$ que divida a $V_i$ no divide a $U_i$. Uso $\tau(h)=M^{o(1)}$ para $1\le h\le M^{O(1)}$, uniformemente para cada exponente fijo. Para todo $\xi>0$, $j+1\le q^{\xi j}$ en cada primo $q\ge2^{1/\xi}$ y en los demás el cociente está acotado por una constante por primo, lo que prueba la estimación.

Sea $g_{ij}$ el contenido, o máximo común divisor positivo de las tres coordenadas, del producto vectorial de $P_i,P_j$. No se anula. En un contacto marcado en $x$, el menor
\[
 W_{ij}=V_i d_j p_j-V_j d_i p_i
\]
y los otros dos menores son, salvo signos, $W_{ij},xW_{ij},yW_{ij}$. El denominador reducido de $y$ es $d_i/e_i(x)=d_j/e_j(x)$. En consecuencia
\[
 \boxed{\quad g_{ij}=\big|V_i e_j(x)p_j-V_j e_i(x)p_i\big| .\quad}     \tag{4}
\]
El factor del denominador de $y$ importa. La igualdad con $|W_{ij}|$ en general sería falsa.

De (4) salen dos restricciones simultáneas.

1. Fijada $i$ y un valor positivo $g$ de $g_{ij}$, si la marca de $j$ es regular, hay a lo sumo $2 M^\epsilon(1+M^{b-a})$ posibilidades para $j$. Para cada signo y cada $e_j\le M^\epsilon$, la clase de $p_j$ módulo $p_i$ queda fijada pues $V_i e_j$ es invertible. Se ha usado la etiqueta prima y que solo hay una fila por primo.
2. Si $q^v\mid g_{ij}$, con $q$ primo y $q\nmid Z_i$, también $q\nmid Z_j$ por primitividad. Entonces las dos coordenadas afines de $P_i,P_j$ coinciden módulo $q^v$. Aquí y en lo que sigue la reducción de un racional usa el inverso de su denominador cuando éste es unidad. Para una forma entera homogénea $G$ de grado positivo que se anula en $P_j$ tenemos además $g_{ij}\mid G(P_i)$, **incluidos** los primos de $Z_i$. En cada $q^v$ basta usar como denominador una coordenada de $P_i$ no divisible por $q$. Los menores dan proporcionalidad por una unidad módulo $q^v$.

La segunda restricción permite sumar incluso módulos que cambian de par en par. Primero doy la desigualdad necesaria para puntos racionales generales.

## 3. Interpolación de puntos del plano

Sea $F$ un conjunto de $m\le M$ puntos afines racionales distintos, con representantes enteros primitivos de altura $\le M^{A_0}$. Para todo subconjunto $B$ llamo $r_j(B)$ al rango de la evaluación de los polinomios de grado total $\le j$ en esos puntos. Pongo
\[
                       N(B)=\sum_{j\ge0}(|B|-r_j(B)).                \tag{5}
\]
Se interpola en $|B|-1$ si $B\ne\varnothing$ multiplicando ecuaciones de rectas, luego la suma es finita. Es el mínimo de la suma de grados de una base de evaluación formada por monomios. Para verlo se recorre la lista por grado creciente reteniendo cada monomio que aumente el rango. Para toda base hay al menos $|B|-r_j(B)$ elementos de grado $>j$. La prueba vale también después de trasladar las coordenadas.

La función $N$ es superaditiva en reuniones disjuntas, por la subaditividad del rango. En particular es monótona. Vale cero en conjuntos de tamaño cero o uno. Si $m\ge2$, se tiene
\[
 N(F)\gg m^{3/2},\qquad N(F)\ge m-1,\qquad N(F)\le m^2.                \tag{6}
\]
La primera desigualdad usa $r_j\le H(j)=\binom{j+2}2$ hasta una constante pequeña por $\sqrt m$. Tomo $H(j)=0$ para $j<0$. En $h$ puntos de una curva de grado $d$ se tiene $r_j\le H(j)-H(j-d)\le d(j+1)$ por los múltiplos de la ecuación. En particular estos puntos aportan por sí solos $\gg h^2/d$ a (5) si $h\ge 4d$.

### 3.1. Tres hechos de interpolación

Usaré Bézout para curvas planas sin componente común, en la forma de a lo sumo el producto de los grados de puntos comunes distintos sobre $\mathbb C$. También sale del argumento de Sylvester de [B-241, §3.1](../curvatura/informe.md), aplicando el cambio lineal genérico y el determinante sobre $\mathbb C$. Al interpolar en puntos racionales da el mismo rango trabajar sobre $\mathbb Q$ o sobre $\mathbb C$.

**Dos ecuaciones.** En un conjunto de puntos comunes de dos curvas sin componente común de grados $d,l\ge1$ se interpola en grado $d+l-2$. Elijo una recta en el infinito que evite todos los puntos comunes proyectivos. En esta carta los términos superiores de las dos ecuaciones son formas binarias coprimas. Todos los homogéneos de grado $j\ge d+l-1$ en dos variables son combinación de esas dos formas, con coeficientes homogéneos de grados $j-d,j-l$. En efecto la dimensión de la imagen es
\[
 (j-d+1)+(j-l+1)-\max(0,j-d-l+1)=j+1
\]
por coprimalidad. Se reduce así el término superior de un polinomio de interpolación restando múltiplos de las ecuaciones completas hasta el grado indicado. El rango en grado fijo se conserva al volver a la carta original, por homogeneización y multiplicación de cada fila de evaluación por una constante no nula.

**Una curva.** En $h$ puntos de una curva irreducible de grado $d$ se interpola en grado $O(d+h/d+1)$. Tomo $l=d+\lceil 2h/d\rceil$, con $H(l)-H(l-d)>h$. Hay otra ecuación de grado $\le l$ que se anula en esos puntos sin contener la primera como factor. Se aplica el hecho anterior, con el caso vacío inmediato.

**Ninguna curva muy poblada.** Si $T\ge 8\sqrt m$ y ninguna curva irreducible de grado $d$ contiene más de $dT$ puntos de $F$, se interpola en grado $O(T)$. Por dimensión hay una ecuación de grado $\le 2\sqrt m+1$ que los contiene. Tomo su producto de factores distintos $G$. Para cada factor $G_i$ obtengo por la misma cuenta del párrafo anterior una ecuación $H_i$ de grado $O(T)$ que se anula en los puntos de $F$ sobre $G_i$ sin ser múltiplo de $G_i$. Una combinación lineal genérica de $(G/G_i)H_i$ se anula en todo $F$ y es coprima con $G$, pues al reducir en $G_i$ solo sobrevive el sumando de ese índice. Esto permite aplicar el primer hecho.

Usaré también la regla siguiente. Si en partes disjuntas $B_i$ se interpola en grados $D_i$, en su reunión se interpola en grado a lo sumo $\sum_i(D_i+1)$. Para separar un punto $z$ ajeno a $B_i$ de esa parte basta grado $D_i+1$. En efecto, con una base de indicadores de los puntos de $B_i$, si ninguno vale distinto de cero en $z$ sirve uno menos la suma de los indicadores. Si alguno vale distinto de cero en $z$, se multiplica ese indicador por una recta que anule el punto correspondiente y evite $z$. Para cada $z$ de la reunión se multiplica su indicador en su propia parte por separadores de las otras.

### 3.2. Altura de una curva muy poblada

Si una curva irreducible de grado $d$ sobre $\mathbb C$ contiene $h> 16d^2$ puntos de $F$, tiene ecuación entera primitiva de altura
\[
                            M^{O_{A_0}(d)}.                           \tag{7}
\]
En grado $d$ las ecuaciones sobre esos puntos son proporcionales por Bézout. Así hay una sobre $\mathbb Q$. Detallo la dependencia lineal en $d$, adaptando [B-241, §3.2](../curvatura/informe.md) a los dos denominadores. Pongo $l=4d$, $J=H(l)$, y $s$ el rango de evaluación en esos puntos. Se tiene $s\le J-H(3d)$, así que $s/(J-s)\le 7/9$. En $s$ filas independientes evalúo monomios homogeneizados en grado $l$ con las tres coordenadas primitivas. Sus entradas enteras tienen módulo $\le M^{A_0 l}$. Para $B=\lceil M^{10(A_0+1)d}\rceil$ y $M$ grande se tiene
\[
            (B+1)^J>(2JB M^{A_0 l}+1)^s
\]
pues $d\le\sqrt m$, $3J\le M^3$ eventualmente y $(4A_0+3)7/9<10(A_0+1)$. La diferencia de dos listas de coeficientes en $\{0,\ldots,B\}^J$ da una ecuación entera no nula de grado $\le l$ y altura $\le B$ en todos los puntos. La ecuación primitiva $G$ de la curva la divide por Bézout y el lema de Gauss, dando un producto $G C$ entero.

Para la cota del factor recuerdo el paso de B-241. La medida univariada $\mathcal M(c\prod (Z-a))=|c|\prod\max(1,|a|)$, con medida cero para el cero, es multiplicativa. Por las sumas simétricas acota cada coeficiente tras multiplicarla por dos elevado al grado. Es a su vez a lo sumo el máximo del módulo sobre la circunferencia unidad, cambiando cada factor de raíz exterior por $|a|(Z-1/\bar a)$ y recuperando el coeficiente principal por media discreta en raíces de la unidad. Escribo $G_i(X),C_j(X)$ para los coeficientes en $Y$. Para $|z|=1$ resulta $|G_i(z)C_j(z)|\le 2^l JB$ aplicando esas cotas en $Y$. Con $C_j$ no nulo su medida es al menos uno, luego aplicándolas en $X$ se tiene $\mathcal M(G_i)\le\mathcal M(G_i C_j)\le2^l JB$. Por tanto la altura de $G$ es a lo sumo $2^{d+l}JB$, como se requería.

### 3.3. Reparto por grados de interpolación

Fijo $m\ge2$ y $T=8\lceil\sqrt m\rceil$. Mientras haya una curva irreducible de grado $d$ que contenga más de $dT$ puntos **restantes**, retiro todos los puntos restantes de esa curva como una parte. Si retiro $h$ puntos se tiene $d<m/T$ y $h>16d^2$. Así (7) rige para todas las curvas retiradas y la suma de sus grados es $\le m/T$.

Sea $T_j=2^j T$ para $j=0,1,\ldots$. Reúno en $F_j$ las partes retiradas con $T_j\le h/d<2T_j$, y añado los puntos restantes al final a $F_0$. Con una constante absoluta $C_0$ se obtiene
\[
 \text{en cada } F_j\text{ se interpola en grado }\le C_0 T_j,\qquad
                      \sum_j |F_j|T_j\ll N(F).                       \tag{8}
\]
En efecto, en una parte sola o en los puntos restantes valen los grados indicados por §3.1. Para interpolar en todo un $F_j$ sigo el orden de retirada. En cada parte se corrigen los valores multiplicando el polinomio corrector por las ecuaciones de las curvas precedentes en ese $F_j$. No se anulan en los puntos actuales y la suma de sus grados no supera $T$. La última corrección, si hay puntos restantes, se hace igual. La segunda afirmación de (8) resulta de (6) para el coste $mT$ y de la cota $\gg h^2/d$ para cada parte retirada, sumando por superaditividad.

## 4. Una desigualdad para todas las congruencias en el plano

Sea $F$ como en §3, de tamaño $m\ge2$. Para cada primo $q$ y entero $v\ge1$ agrupo por igualdad de las dos coordenadas afines módulo $q^v$ los puntos de $F$ con última coordenada primitiva no divisible por $q$. Denoto por $\mathcal C(q,v)$ las clases de **al menos dos** puntos. Voy a probar
\[
 \boxed{\quad
 \sum_{q,v}\sum_{C\in\mathcal C(q,v)}
       \frac{N(C)\log q}{1+\log(N(F)/N(C))}
 \ll_{A_0} N(F)\log M\log(2+\log M) .\quad}                          \tag{9}
\]
El grado de interpolación de $F$ puede ser mucho mayor que $N(F)/m$. El reparto (8) evita cobrar el grado máximo en cada uno de los $m$ puntos. Hace falta recuperar las coincidencias que separó el reparto.

### 4.1. Los menores de una parte

En cada $F_j$ no vacío elijo una base de evaluación de monomios de grado $\le D_j=\lceil C_0 T_j\rceil$. Al homogeneizarlos todos en grado $D_j$ y evaluar en los representantes primitivos se obtiene un determinante entero $\Delta_j\ne0$ de logaritmo en valor absoluto $O_{A_0}(|F_j|T_j\log M)$, por la altura y $|F_j|\le M$.

Para un $q,v$ fijo tomo un menor cualquiera en las filas de $C\cap F_j$ usando tantas columnas como filas. Se pueden dividir las filas por la potencia $D_j$ de su última coordenada sin cambiar la valoración en $q$. Los monomios afines se desarrollan en potencias de las coordenadas trasladadas por un representante entero del par de residuos de $C$. Cada término de grado $d$ da entonces al menos $vd$ factores $q$ en esa columna. En la expansión multilineal del menor, cualquier término no nulo usa monomios trasladados independientes en $C\cap F_j$. Por (5) la suma de sus grados es al menos $N(C\cap F_j)$. Por tanto, por Laplace en los distintos grupos de filas, todos disjuntos para $q,v$ fijo,
\[
                 \operatorname{ord}_q \Delta_j
                    \ge v\sum_{C\in\mathcal C(q,v)} N(C\cap F_j).     \tag{10}
\]
Este argumento de menores usa la separación de grupos de [B-218, §2](../incidencias_altas/informe.md). Aquí se usa la independencia sobre los racionales dentro de cada menor.

Una clase no trivial requiere $q^v\le 2M^{2A_0}$ por un menor no nulo de las coordenadas de dos puntos distintos. Al sumar (10) en $v$ tras dividir por $v$, el coste armónico es $O_{A_0}(\log(2+\log M))$. Multiplico por $\log q$, sumo sobre los primos y aplico la cota de altura de cada $\Delta_j$. Por (8),
\[
 \sum_{q,v,C}\left(\sum_j N(C\cap F_j)\right)\log q
               \ll_{A_0}N(F)\log M\log(2+\log M).                     \tag{11}
\]

### 4.2. Clases que cruzan varias partes

También se puede añadir $|C|$ dentro del paréntesis en (11). Si todos los puntos de $C$ están en un mismo $F_j$, basta $|C|\le 2N(C)$. En otro caso tomo la primera curva retirada que tocó $C$. Existe porque el resto se reunió en $F_0$. Sea $G$ su ecuación primitiva, $d$ su grado y $h_C$ el número de puntos de $C$ que se retiraron en ese paso. Si $h_C\ge2$, la parte correspondiente de (11) ya paga $h_C$ salvo un factor dos, porque $h_C$ puntos estuvieron juntos en un mismo $F_j$. Si $h_C=1$ basta duplicar el coste de los puntos posteriores de la clase.

Para cada punto posterior $P$ de $C$, la forma homogeneizada de $G$ en $P$ da un entero **no nulo**, pues se retiraron todos los puntos de la curva que quedaban. Por la congruencia, $q^v$ lo divide. Para $G,P$ fijados hay a lo sumo una clase de $P$ por $q,v$, luego la suma de $\log q$ de esos cargos es a lo sumo el logaritmo del módulo del entero. Por (7) es $O_{A_0}(d\log M)$. Al sumar sobre los $P$ y las curvas el coste es $O_{A_0}(m(m/T)\log M)\ll_{A_0}N(F)\log M$. Se demuestra la ampliación de (11).

### 4.3. Reunir los rangos sin perder un factor $\log M$

Para todo $C\subseteq F$ de tamaño al menos dos escribo $C_j=C\cap F_j$. Afirmo que, para $R\ge2$,
\[
 N(C)\ll (1+\log R)\left(|C|+\sum_j N(C_j)\right)+N(F)/R .          \tag{12}
\]
Fijo un grado entero $l$ y separo las partes por sus $T_j$.

* En las de $T_j\le l/(8(C_0+1))$ se puede interpolar en la reunión en grado $\le l/4$. Se aplica la regla final de §3.1 y se suma una progresión geométrica.
* Las de $l/(8(C_0+1))<T_j\le Rl$ son a lo sumo $k=\lceil\log_2(8(C_0+1)R)\rceil+2$. Para $l\ge4k$ en cada una escojo $r_s(C_j)$ puntos que admiten interpolación en grado $s=\lfloor l/(2k)\rfloor-1$. Junto con las anteriores, todos los puntos escogidos admiten interpolación en grado $\le l$, por la misma regla. Su número minora $r_l(C)$.
* De las de $T_j>Rl$ no exijo ningún punto.

Así, para $l\ge4k$,
\[
 |C|-r_l(C)\le
       \sum_j (|C_j|-r_s(C_j))+\sum_{T_j>Rl}|C_j|.
\]
Al sumar en $l$, cada $s$ aparece a lo sumo $2k$ veces. El segundo sumando cuesta $\le R^{-1}\sum_j |C_j|T_j\ll N(F)/R$ por (8). Los $l<4k$ cuestan $\le4k|C|$. Queda (12).

Tomo $R$ igual a una constante absoluta suficientemente grande por $N(F)/N(C)$, que es al menos uno antes del factor constante. Se absorbe en la izquierda de (12) el término de coste $O(N(F)/R)$. Al aplicar la ampliación de (11) se obtiene (9). Esta elección, que se hace por clase solo en (12), permitirá distinguir las clases grandes por el valor de $N$, sin una hipótesis de posición general en las pequeñas.

## 5. Cuenta de parejas regulares por inducción

Vuelvo a §2. Para cualquier subconjunto $F$ de esos puntos duales, sea $E(F)$ la cantidad de parejas **no ordenadas** que comparten sitio marcado y son regulares ambas en ese sitio. La regularidad se calcula una sola vez. Demuestro, para todo $M$ suficientemente grande en función de $A_0,a,b$,
\[
                 E(F)\ll M^{b-a+3\epsilon}N(F)^{1+\epsilon}.          \tag{13}
\]
Las constantes de la inducción serán uniformes en el subconjunto. Más adelante aplicaré (13) después de separar ciertas curvas. En una recta, $N(F)$ puede ser del orden del cuadrado del número de puntos.

### 5.1. Módulos con pocos primos posibles

Tomo $\ell=\log M$, y $B_0=2A_0+1$, de modo que $g_{ij}\le M^{B_0}$. Fijo $0<\theta<\min(1/10,\epsilon/(6 B_0))$ y pongo $L=\ell^\theta$. Para $|F|\ge2$ llamo grandes a las clases de (9) con $N(C)\ge N(F)/L$. El número de primos que intervienen en alguna clase grande es por (9) a lo sumo
\[
        O_{A_0}\big(L(1+\log L)\ell\log(2+\ell)\big).
\]
Para cada $i$ reúno esos primos con los divisores primos de $Z_i$ en una lista $\mathcal Q_i$. Tiene a lo sumo $\ell^{1+2\theta}$ miembros para $M$ suficientemente grande. Es importante incluir los últimos primos para poder trabajar en la carta afín.

Hay a lo sumo $M^\epsilon$ enteros positivos $\le M^{B_0}$ compuestos solo de primos de una lista de ese tamaño, incluida la unidad. En efecto, con $\sigma=3\theta$ su número es a lo sumo
\[
 M^{B_0\sigma}\prod_{q\in\mathcal Q_i}(1-q^{-\sigma})^{-1}.
\]
Ordenando la lista, el logaritmo del producto es
$O_\sigma(\sum_{j\le\ell^{1+2\theta}}(j+1)^{-\sigma})=o(\ell)$, pues $(1+2\theta)(1-3\theta)<1$. La elección de $\theta$ deja margen en el primer factor.

Para cobrar una pareja elijo por $i$ su primera etiqueta en un orden fijo. Separo $g_{ij}$ en el producto de su parte con primos de $\mathcal Q_i$ y la parte restante. Si la segunda es $\le M^\epsilon$, hay a lo sumo $M^{2\epsilon}$ posibilidades para $g_{ij}$ con $i$ fijo. Por (4) el número de parejas de este tipo en $F$ es a lo sumo
\[
                     4|F|M^{b-a+3\epsilon}.                           \tag{14}
\]

### 5.2. Módulos con mucha contribución de clases pequeñas

En cualquier otra pareja la suma de $\log q$ sobre las potencias $q^v$ que dividen la parte restante es mayor que $\epsilon\ell$, contando cada $v\ge1$ una vez. Para cada una de ellas $i,j$ están en una clase $C$ con $N(C)< N(F)/L$, por (4) y la definición de $\mathcal Q_i$. Por tanto
\[
 E(F)\le 4|F|M^{b-a+3\epsilon}
       +\frac1{\epsilon\ell}
            \sum_{\substack{q,v,C\\N(C)<N(F)/L}} E(C)\log q.         \tag{15}
\]
La regla para cobrar una pareja dentro de $C$ se puede volver a elegir. Las marcas que definen $E(C)$ son las mismas que en $E(F)$.

Procedo por inducción sobre $|F|$, siendo inmediato el caso $|F|\le1$. Todas las clases de (15) son propias. Supongo (13) en ellas con constante $D$. Por (9) la contribución del segundo sumando de (15), dividida por $D M^{b-a+3\epsilon} N(F)^{1+\epsilon}$, es a lo sumo
\[
       O_{A_0,\epsilon}\left(\log(2+\ell)
                   \sup_{t\ge L}\frac{1+\log t}{t^\epsilon}\right)
                 =o(1).                                               \tag{16}
\]
El término tiende a cero por ser $L$ una potencia fija positiva de $\ell$. Para $M$ suficientemente grande vale a lo sumo $1/2$ en **todos** los subconjuntos a la vez. Como $|F|\le2N(F)$, basta $D=16$ para cerrar la inducción. Queda (13).

El uso de $N(C)$ en el umbral evita suponer que un conjunto con muchos puntos sobre una misma curva tenga determinante bivariado de grado comparable con la raíz de su cardinal. Tampoco se ha supuesto independencia entre los módulos de las distintas parejas.

## 6. Pasar de parejas a incidencias de grado grande

Con las hipótesis de §2 hay un entero fijo $d_0=d_0(A_0,\epsilon)\ge2$ tal que, si $D(x)$ es el número de marcas **regulares** en $x$,
\[
              \sum_{x:\ D(x)>d_0} D(x)\ll_{A_0,a,b} m M^{19/50}.      \tag{17}
\]
El exponente $19/50=0{,}38$ es menor que $1-b$. Esta es la cota que usaré contra la exigencia de muchos vecinos en cada fila. No se afirma una cota del mismo tamaño para todas las parejas, que pueden concentrarse en un solo sitio.

### 6.1. Grados grandes y alturas racionales

Uso el [apéndice de B-218](../incidencias_altas/informe.md) con la [revisión de su recuento en §3.1](../../reviews/lectura_incidencias/informe.md). Una curva irreducible sobre $\mathbb C$ de grado $d>d_0$ contiene
\[
                        O_{A_0,\epsilon}(d^2 M^\epsilon)             \tag{18}
\]
de nuestros puntos racionales, tomando $12A_0/(d_0+3)<\epsilon$. La altura de cada coordenada afín es a lo sumo $H=M^{A_0}$. Recuerdo el argumento para precisar la uniformidad en la curva.

Si la curva difiere de su conjugada se aplica Bézout. En otro caso se toma una ecuación real $G$. Para $k=d_0$ fijo y $l=\binom{k+2}2$, fuera de $G_Y=0$ se consideran gráficas analíticas $Y=f(X)$ en la caja $[-H,H]^2$. Se corta en el borde, en $G_Y=0$ y en los ceros de los wronskianos iniciales de la lista de monomios hasta grado $k$ y de las derivadas $f^{(j)}$ de órdenes $1$ a $l$ que no se anulan idénticamente. Por derivación implícita, usando $\partial_X-(G_X/G_Y)\partial_Y$, los numeradores tienen grado $O_k(d)$ y los denominadores son potencias de $G_Y$. Ningún wronskiano inicial se anula idénticamente en un arco. Una relación entre monomios contradice Bézout, y al escalonar sus series se obtienen órdenes iniciales distintos y coeficiente inicial del wronskiano proporcional a su Vandermonde.

Hay $O_k(d^2)$ cortes por Bézout y también $O_k(d^2)$ arcos. En un corte de multiplicidad $m_0$ en la fibra vertical llegan a lo sumo $m_0$ ramas por cada lado por continuidad de las raíces. El resultante en $Y$ de $G,G_Y$, no nulo y de grado $O(d^2)$ en $X$, se anula en cada abscisa de corte en orden al menos la suma de $m_0-1$ en esa fibra. Es la pérdida de rango de la matriz de Sylvester por los factores comunes especializados, aun si cae el grado. Esto paga las multiplicidades. Los arcos maximales son gráficos por $G_Y\ne0$, con extremos en los cortes por monotonía y continuación implícita.

En un arco ninguna combinación no trivial de los $l$ monomios tiene $l$ ceros. Se divide por la primera función y se aplica Rolle inductivamente a las derivadas de los demás cocientes. Sus wronskianos iniciales son los anteriores divididos por potencias de la primera función. A distancia al menos $h$ de los extremos del intervalo de la gráfica, $|f^{(j)}|\ll_k H h^{-j}$ para $1\le j<l$. Basta una diferencia de orden $j$ con paso de módulo $h/(2j)$ en el sentido de módulo creciente de esa derivada, usando signo fijo en la fórmula integral. Para los monomios la cota correspondiente es $O_k(H^k h^{-j})$.

Se quitan dos puntas de longitud $H^{-2}$ con $O(1)$ abscisas racionales admisibles por separación. En cada uno de $O(\log(2H))$ tramos diádicos restantes, de longitud a lo sumo $h$ y distancia a extremos al menos $h$, el determinante de los $l$ monomios en $l$ puntos de un subintervalo de longitud $w$ tiene módulo $O_k(H^{kl}(w/h)^{l(l-1)/2})$ por diferencias divididas. Limpiar denominadores cuesta a lo sumo $H^{2k}$ por fila. Si $w/h\le c_k H^{-6k/(l-1)}$ con $c_k$ suficientemente pequeño, el entero resultante tendría módulo menor que uno y se anularía, contra la cota de ceros. Así salen $O_k(d^2 H^{12/(k+3)}\log(2H))$ puntos, que da (18).

### 6.2. Curvas de grado acotado

Para $m\ge2$ hago una primera separación, **previa** a usar (13). Con $T=8\lceil\sqrt m\rceil$ quito una curva irreducible de grado $d\le d_0$ que contenga más de $dT$ puntos restantes, retirando todos esos puntos, y repito mientras se pueda. La suma de los grados es a lo sumo $m/T$. Por (7) las ecuaciones tienen altura $M^{O_{A_0,d_0}(1)}$.

Cuento las parejas regulares entre una parte así retirada y un punto posterior $P_i$. Por (4), para cada punto $P_j$ de esa parte con el que hay contacto, $g_{ij}$ divide el valor de la ecuación homogeneizada en $P_i$. Es un **único** entero no nulo de altura polinómica con $i$ y la curva fijos. Por los divisores y la cuenta de etiquetas tras (4), hay a lo sumo $O(M^{b-a+\epsilon+o(1)})$ de tales $j$. El total de parejas entre partes distintas, incluido el resto como última parte, es
\[
                        O(m^{3/2}M^{b-a+\epsilon+o(1)}).             \tag{19}
\]

### 6.3. El resto y el umbral

En el conjunto restante $F$ se tiene
\[
                       N(F)\ll_{A_0,\epsilon} m^{3/2} M^\epsilon.    \tag{20}
\]
En efecto, para toda curva de grado $d$ el número de puntos de $F$ en ella es $O(dT M^\epsilon)$. Hasta $d_0$ es la condición de parada, para $d_0<d\le\sqrt m$ uso (18) y para $d>\sqrt m$ basta $m$. El tercer hecho de §3.1 permite interpolar en grado $O(T M^\epsilon)$ y da (20). Por (13) el coste de todas las parejas regulares internas del resto es
\[
                  O\left(M^{b-a+3\epsilon}
                       (m^{3/2}M^\epsilon)^{1+\epsilon}\right).      \tag{21}
\]

En un sitio con $D(x)>d_0$, si hay dos o más partes presentes, las parejas entre partes son al menos $D(x)-1$. Si solo aparece el resto se cuentan todas las parejas regulares. Si todas las marcas regulares pertenecen a una misma parte retirada, la curva de esa parte contiene más de $d_0$ puntos de la recta $Y+xX=yZ$. Por irreducibilidad y Bézout, la curva es esa recta. Esto puede suceder en **un solo sitio** para cada parte, pues la recta determina $x$. El coste agregado de este último caso es $\le m$. Cada pareja cobrada en los otros dos casos solo corresponde a un sitio, por $p_i p_j>M$. Así la izquierda de (17) se acota por $m$ más dos veces las cuentas de (19) y (21).

Para ver el margen, $e<11/4$ da $a>4/7$ y $b-a<1/35$. Tras dividir (21) por $m$, usando $m\le M^b$ el exponente es a lo sumo
\[
 b-a+3\epsilon+\epsilon(1+\epsilon)
            +b(1/2+3\epsilon/2)
  < 1/35+3/100+101/10000+(3/5)(1/2+3/200)<19/50 .                    \tag{22}
\]
En (19) es aún menor. Los casos $m\le1$ son inmediatos. Esto demuestra (17).

## 7. Qué evita esta cuenta en el ensayo de las ternas

En una terna de anclas con contactos distintos $x,y,z$ de un visitante de paso $p_r$, escribo $y-x=p_r h$, $z-x=p_r l$. Al restar la función afín de la primera ancla, las otras dos valen $A+By,C+Dz$. La condición de colinealidad es
\[
         (A+Bx)l-(C+Dx)h+(B-D)p_r h l=0.                             \tag{23}
\]
Es la cuádrica del §10 de B-337. Para $h=g u,\ l=g v$ con $g>0$ y $\gcd(u,v)=1$ da $u\mid A+Bx$ y $v\mid C+Dx$ tras limpiar denominadores, como señaló el dictamen de B-337. Aun acotando por divisores las parejas $y,z$ para $x$ dado, el coste de una terna en el extremo $k_i\asymp k_j\asymp k_k\asymp K$ puede quedar en $M^{o(1)}/K$ para el peso $k_r^{-2}$, frente a la escala $K^3/M^2$ de la comparación independiente. El cociente $M^2/K^4$ crece como potencia. Ese ensayo no da la exclusión buscada.

En cambio, la ecuación (4) retiene al propio visitante como una de las dos filas del contacto. En sus tres contactos, y al recorrer todas sus ternas, **el punto dual del visitante es el mismo**. De ahí que una congruencia entre dos puntos contribuya a un único sistema de evaluaciones y a la inducción (15). No he usado que las tres anclas formen un triángulo. Si son concurrentes no se descarta la terna por ese motivo. La excepción de una parte lineal en §6.3 se cobra en incidencias en su único sitio posible. En el siguiente paso uso (17) directamente sobre las marcas, sin una cota puntual nueva para (23).

## 8. Exclusión de la dimensión tres

Supongo que para tamaños $M$ arbitrariamente grandes hay un grupo de dimensión tres como en §1, con el mínimo $L_0$ tendiendo a infinito. Tomo tal sucesión de grupos. Primero obtengo la escala de alturas en la que se puede aplicar (17).

### 8.1. Una solución adicional válida en los primos propios

Tomo las dos etiquetas de §1 y el conjunto $P$ tras cuatro rondas. En las cuatro coordenadas de las dos semillas, la imagen de las soluciones en $P$ tiene dimensión tres. Hay una ecuación lineal no nula que la define, con coeficientes enteros de altura $M^{O(1)}$. En efecto, para cada fila al entrar se eligen dos contactos con filas anteriores. Sus dos coordenadas se calculan linealmente desde las semillas mediante un árbol de profundidad a lo sumo cuatro, con divisiones por diferencias de índices de valor absoluto entre $1$ y $K^+$. Al sustituir en las ecuaciones internas de $P$, el sistema en las semillas tiene rango uno y basta una ecuación no nula, de la altura indicada al quitar sus denominadores.

Con un pivote de esa ecuación se obtienen tres vectores enteros independientes de altura polinómica, luego alguno está fuera del plano afín de las semillas. Elijo su prolongación al grupo, que existe por §1, y la llamo $f$. Sobre **todo** el grupo $u_i,v_i$ son racionales de denominadores primos a cada $q>K^+$, por la propagación completa dividiendo solo por diferencias de índices. Las pendientes en abscisa son distintas por (25) de B-337.

En las semillas hay un menor de orden tres no nulo de las columnas dadas por la constante, la abscisa y $f$. Es entero de altura polinómica. Excluyo los $O_{a,b}(1)$ primos propios que dividan ese menor. En cualquier otro primo propio $p_i$, la reducción de $f$ queda fuera del plano afín, ya en las semillas. Como el sistema modular completo tiene dimensión tres y hay una solución vertical en $p_i$, esa reducción tiene $v_i\ne0$. En efecto el núcleo de la forma $v_i$ en el espacio de soluciones es exactamente el plano afín en esa característica. Para esas filas, al escribir $f_i$ con denominador común positivo y quitar el contenido, se obtiene $p_i\nmid d_i V_i$ en (2). El hecho de tener pendientes racionales distintas por sí solo no habría dado esa conclusión.

### 8.2. Dónde se conservan muchos contactos con altura polinómica

Desde $\mathcal A_0=P$ tomo $100$ rondas adicionales. Cada $\mathcal A_{j+1}$ contiene a $\mathcal A_j$ y a todas las filas del grupo con contactos con $\mathcal A_j$ en al menos dos sitios marcados distintos. Fijo las rondas antes de imponer la regularidad de §2 y sin quitar todavía las filas excepcionales del menor. En $\mathcal A_{100}$ todas las alturas de (2) y de los representantes duales son $\le M^{A_0}$ para una constante $A_0$. Se hacen a lo sumo $104$ rondas de operaciones de interpolación desde las semillas de altura polinómica. Para una coordenada basta un árbol de tamaño acotado independientemente de $M$. No hace falta un denominador común para todas las filas.

Pongo $T_j=\sum_{i\in \mathcal A_j}K_i$. Se tiene $T_0\ge90 K^2\gg M^{2(1-b)}$ y $T_{100}\le S=O(M)$. En algún paso $0\le j<100$ se cumple
\[
                             T_{j+1}\le M^{\epsilon/4} T_j.            \tag{24}
\]
De lo contrario el exponente final superaría $2(1-b)+100\epsilon/4>1$. Esta elección permite pagar las marcas irregulares en toda la capa siguiente.

En $\mathcal A_{j+1}$ quito las filas excepcionales de §8.1 y dejo solo las marcas regulares. El número total de incidencias perdidas en la operación es
\[
        O_{A_0,a,b}(K^++M^{-\epsilon/2}T_{j+1})=o(T_j)               \tag{25}
\]
por (3), (24) y $K^+\ll M^{1-a}=o(K^2)$. Sea $D(x)$ el grado que queda. En las filas de $\mathcal A_j$ sobreviven $(1-o(1))T_j$ marcas porque inicialmente cada una tenía proporción $1-o(1)$. Si en un sitio de esas marcas queda $D(x)\le d_0$ para el entero fijo de (17), ha de haber una marca perdida en (25) o una etiqueta del grupo fuera de $\mathcal A_{j+1}$ que marcaba ese sitio, pues $L_0>d_0$ eventualmente.

Hay a lo sumo $n$ sitios del segundo tipo. Una fila exterior solo toca $\mathcal A_j$ en un sitio, por definición de la ronda. El número de marcas supervivientes de $\mathcal A_j$ en todos los sitios de grado $\le d_0$ es así a lo sumo $d_0(o(T_j)+n)=o(T_j)$, pues $n\le M^b=o(K^2)$. En esta cuenta se paga el número de sitios perdidos con el grado **después** del descarte. No se ha supuesto que un sitio de grado inicial grande pierda pocas incidencias. Resulta
\[
                        \sum_{D(x)>d_0}D(x)\ge(1-o(1))T_j.            \tag{26}
\]

Por otra parte, (17) en las etiquetas no excepcionales de $\mathcal A_{j+1}$ acota la misma cantidad por
\[
   O\big(|\mathcal A_{j+1}|M^{19/50}\big)
       \ll T_{j+1} M^{19/50-(1-b)}
       \le T_j M^{19/50+\epsilon/4-(1-b)}=o(T_j),                    \tag{27}
\]
dado que $19/50+1/400<2/5<1-b$. La contradicción con (26) excluye la sucesión. Se han usado solo las marcas originales comunes en (1). No se añaden contactos entre sitios no marcados ni se elige una clase nueva para ninguna fila.

## 9. Alcance para la pérdida y para la dimensión dos

En (32) de B-337 la contribución de los grupos finales de dimensión tres es por tanto **cero eventualmente** a lo largo de toda hipotética sucesión de unión escasa. Es más fuerte que excluir que su masa sea una fracción fija. La afirmación se refiere a los grupos con las propiedades de §1, tras la selección. No excluye subsistemas de dimensión tres con pocos sitios múltiples.

La cuenta con el peso exacto sigue en pie para la otra alternativa. En los grupos de dimensión dos quedan $S-o(M)$ marcas. Cada visitante $r$ conserva $(1-o(1))k_r$ sitios, de los que se eligen ternas **ordenadas y distintas**. En cada uno hay al menos $L_0-1$ opciones de ancla. Una misma ancla no puede elegirse en dos de los sitios por la unicidad del encuentro, y dadas las tres etiquetas y el visitante se recuperan los sitios. El peso por visita es $k_r^{-2}=(p_r/M)^2$, de modo que
\[
       \sum_{\text{grupos de dimensión dos}}\sum_{i,j,k}T_{ijk}
             \ge (1-o(1))(L_0-1)^3\!\sum_{r\ \mathrm{conservado}} k_r
             \gg L_0^3 M .                                           \tag{28}
\]
El número de anclas en un sitio solo se usa como multiplicidad de opciones. En dimensión dos todas las soluciones racionales son del plano afín. Los puntos duales coinciden, $W_{ij}=0$ y (4) no da un entero positivo. La selección de B-337 garantiza asimismo rango de dimensión dos en todos los primos propios. Por ello no se deduce (17) para esa alternativa. El ejemplo de clases independientes de B-337 §8 tiene dimensión dos resistente y una proporción positiva de sitios simples por fila. No cumple la hipótesis $L_0\to\infty$ con las marcas de §1.

Para trasladar una exclusión de **ambas** alternativas bastaría una franja fija del dominio. En efecto, la inexistencia de una sucesión con unión $o(M)$ implicaría una minoración uniforme $|U|\ge(\delta-o(1))M$ con $\delta>0$ por el mínimo finito en cada tamaño. En el intervalo original $[1,N]$ con corte fijo $\tau<1/e$ ordeno los primos admitidos de mayor a menor, como en [B-337 §1.1](../nucleo_rigido/informe.md). Tomo $1/e<c<d<a/(1+a)$. En cada fila de $N^c<r\le N^d$, de tamaño $M_r=N/r+O(1)$ y primer término $z_r$, los primos $M_r^a<p\le M_r^b$ son anteriores, porque $a(1-d)>d$. Cada uno cubre en sus índices $1\le s\le M_r$ la clase $1+(z_p-z_r)r^{-1}\pmod p$ de su verdadero resto $z_p$ en $[1,N]$.

Cobrar en cada fila la unión de los contactos anteriores suma exactamente el exceso $W$ del intervalo original. Por la estimación de recíprocos de B-337 §1.1, la minoración de la unión auxiliar daría $W/N\ge\delta\log(d/c)-o(1)$. La capacidad total es $(-\log\tau+o(1))N$ y por ello se excluirían todos los cortes fijos $\exp(-1-\delta\log(d/c))<\tau<1/e$. Extender coberturas de cortes mayores preserva el extremo inferior estricto. Así se obtendría $\limsup\varepsilon_N\le\exp(-1-\delta\log(d/c))<1/e$. La deducción sigue siendo **condicional** y por el límite cuantitativo de B-337 §1.1 ni el máximo descuento de esta sola franja alcanzaría $0{,}36$. La [hipótesis en cubos de B-336](../umbral_filas/alcance.md) tiene otros exponentes y otro umbral. No la he demostrado.

A la inversa, con cortes tendiendo a $1/e$ y $o(N)$ huecos la capacidad sería $(1+o(1))N$ y por ello $W=o(N)$. Si $U_r$ es la unión de las filas anteriores de la subfranja en los índices de $r$, se tendría $\sum_{N^c<r\le N^d} (|U_r|/M_r)/r=o(1)$ sobre primos, por el mismo descuento y el error $O(N^{d-1})$. Fuera de una masa recíproca $o(1)$ de esos primos se tendría $|U_r|/M_r=o(1)$ uniformemente, tomando como umbral la raíz cuadrada de la suma más $1/N$. Por ello en todas esas filas se pueden exigir las consecuencias de dimensión dos de este informe. No se afirma un recíproco desde una selección rígida hacia una cobertura.

## 10. Refuerzo local que queda en dimensión dos

El argumento de §8 basta para B-353. Hay una segunda aplicación de (17) que evita usar la segunda selección y el rango modular como hipótesis. Obtengo certificados con un número **acotado** de ecuaciones, para pares especificados y con muchas realizaciones disjuntas. Esta parte sirve también de otra prueba de la exclusión de dimensión tres.

### 10.1. Enunciado local

Considero un grupo cualquiera de a lo sumo $n\le M^b$ etiquetas, con las filas y marcas de §1, al menos $3K_i/4$ marcas por fila y al menos $L_0\to\infty$ etiquetas por sitio marcado. En esta sección $n$ puede ser una cota superior conservada al borrar etiquetas. No exijo cortes ni hipótesis de dimensión. Uso el sistema (1) sobre las marcas del grupo. Pongo
\[
 h=\lfloor K^2/n\rfloor,\quad
 \xi=\min\{1/1000,(3-5b)/4\},\quad s=2\lceil 1/\xi\rceil .
\]
En particular $h\to\infty$ y
\[
             M^{2\xi}n^2/K^3=o(1),\qquad M^\xi n/K=o(\sqrt K).       \tag{29}
\]

Sean $i,j$ dos semillas con al menos $h/10$ visitantes distintos que toquen a ambas en sitios marcados distintos. Pido que entre esos visitantes los contactos con $i$ sean todos en sitios distintos y también los contactos con $j$. Denoto por $V(B)$ el espacio de soluciones racionales de (1) restringido a las etiquetas de $B$, y por $\mathcal P_l$ las etiquetas alcanzadas desde las dos semillas en $l$ rondas de interpolación de §1, incluidas las ya alcanzadas. Usando **todas** las ecuaciones internas de $\mathcal P_{s+2}$ se obtiene
\[
             \dim_{\mathbb Q} V(\mathcal P_{s+2})=2 .                \tag{30}
\]
En particular, en estos grupos con las marcas de §1 esto vale para **toda** arista del $H$ de B-337 §3. De los $h$ destinos de esa definición se pueden retener $h/3$ con las separaciones requeridas, pues se usan dos flechas por sitio y escoger uno impide a lo sumo otros dos.

### 10.2. Una solución local y el control de repeticiones

Si (30) falla, tomo una solución adicional $f$ en $\mathcal P_{s+2}$, racional, normalizada con cuatro coordenadas enteras de altura polinómica en las semillas. La sustitución por árboles de §8.1 funciona igual. En las cuatro variables queda a lo sumo una ecuación independiente y el plano afín siempre está en el núcleo. Si no queda ninguna ecuación basta uno de los vectores coordenados que esté fuera del plano. El número de rondas es fijo en función de $b$. Por tanto los denominadores $d_i$ de la forma primitiva de §2 son primos a todo $q>K^+$, y tanto los datos como los representantes duales tienen altura $\le M^{A_0}$ con $A_0$ fijo. Todo el argumento de aquí en adelante se limita a ese conjunto local para los valores de $f$.

Llamo vertical a una etiqueta si $p_i\nmid V_i$ y no vertical en otro caso, **para esta solución**. Para una no vertical se divide la terna de §2 por $p_i$ para obtener el representante primitivo. Las verticales tienen pendientes distintas dos a dos, pues $V_i/(p_i d_i)=V_j/(p_j d_j)$ con $i\ne j$ exigiría $p_i\mid V_i$ ya que $p_i\nmid p_jd_j$. En particular se aplica (17) a cualquier subconjunto de las verticales. Entre las demás puede haber muchas etiquetas con el mismo punto dual. Doy una regla para mantenerlas bajo control.

Tomo $\lambda=L_0-1$, redondeando primero $L_0$ a entero. En cada sitio del grupo ordeno cíclicamente las marcas y trazo desde cada etiqueta flechas a las $\lambda$ siguientes. Cada marca envía y recibe $\lambda$ flechas. No se repite una flecha entre etiquetas porque el encuentro es único.

Sea $S_0$ el conjunto de visitantes designados en §10.1, contenido en $\mathcal P_1$. Sus puntos duales son distintos. De lo contrario una misma función afín en $x$ coincidiría en dos abscisas con la primera semilla y en dos con la segunda. Entonces $f$ sería afín en las semillas y por interpolación en todo el conjunto local.

Desde $S_r$ de tamaño $m_r$ formo $S_{r+1}$ conservando $S_r$ y agregando todas las etiquetas que reciben de $S_r$ al menos
\[
                         \lambda M^{-\xi}m_r K/n                     \tag{31}
\]
flechas. Lo hago para $0\le r\le s$. La cota dividida por $\lambda$ tiende a infinito ya en $r=0$, por $m_0\ge h/10$ y (29). Cada destino agregado recibe por tanto en dos sitios diferentes, de modo que $S_r\subseteq\mathcal P_{r+1}$. Se pierden a lo sumo $\lambda M^{-\xi}m_r K$ flechas de $S_r$ hacia destinos fuera de $S_{r+1}$. Cada etiqueta de origen envía al menos $3\lambda K_i/4\ge 67\lambda K$ flechas, de modo que alguna envía al menos $K$ a destinos retenidos, todos distintos. Así $m_r\ge K$ para $r\ge1$.

Sea $B_r$ el máximo de la multiplicidad de un punto dual en $S_r$. Entonces
\[
               B_r\le 1+2r M^\xi n/K=o(\sqrt K).                    \tag{32}
\]
En efecto, $B_0=1$. Fijado un punto dual, cada origen con un punto diferente solo envía hacia ese punto en un sitio como máximo, por intersección de las dos funciones afines. Los orígenes iguales envían a lo sumo $B_r$ flechas a cada destino concreto. Si hay $g$ destinos nuevos con ese punto, resulta
\[
                    g(\lambda M^{-\xi}m_r K/n-B_r)\le\lambda m_r .
\]
En el primer paso basta que (31) tienda a infinito. En los demás pasos, suponiendo (32), el cociente de $B_r$ por (31) es $o(1)$ por $m_r\ge K$, (29) y $s$ fijo. Así $g\le2M^\xi n/K$, que da la inducción. Es importante conservar $S_r$ en el paso a $S_{r+1}$ para que la masa no pueda decrecer.

### 10.3. Muchas etiquetas no verticales en torno a muchos puntos distintos

Pongo $T_r=\sum_{i\in S_r} K_i$. Entre los $s$ pasos desde $S_1$ a $S_{s+1}$ hay dos consecutivos con
\[
                   T_j\le M^{\xi/4}T_{j-1},\qquad
                   T_{j+1}\le M^{\xi/4}T_j                            \tag{33}
\]
para algún $2\le j\le s$. Si no, al menos $s/2$ pasos superarían ese factor y los demás no bajarían la masa. Como $T_1\ge90K^2$ y $(s/2)(\xi/4)\ge1/4$, se violaría $T_{s+1}\le S=O(M)$.

En $S_{j+1}$ separo en cada sitio las marcas verticales regulares, las verticales irregulares y las no verticales, de cantidades $D_v(x),I(x),D_n(x)$. Por (3) y (17),
\[
 \sum_x I(x)\ll M^{-1/200}T_{j+1},\qquad
 \sum_{D_v(x)>d_0}D_v(x)\ll M^{-1/50}T_{j+1}.
\]
Llamo pobres a los sitios con $D_n(x)\le\lambda/4$. En ellos cada marca de $S_j$ envía a lo sumo $\lambda/4$ flechas a esas no verticales. Si $D_v(x)\le d_0$, envía también a lo sumo $d_0\le\lambda/4$ a las verticales regulares. En los demás casos cobro todas las entradas a las verticales regulares usando la cota anterior, con $\lambda$ por marca. Cobro igual las irregulares y añado las flechas perdidas tras (31). Si $E$ es el número de marcas de $S_j$ en sitios pobres, queda
\[
 \tfrac12\lambda E\ \le\ \lambda M^{-\xi}m_j K
        + O\big(\lambda (M^{-1/200}+M^{-1/50})T_{j+1}\big).
\]
Por (33), $E\ll M^{-\xi}T_j$.

Llamo buena a una etiqueta de $S_j$ con al menos $K_i/2$ marcas en sitios que no son pobres. Las demás tienen masa total $\le4E=o(T_{j-1})$. Así las flechas de $S_{j-1}$ que van a las demás cuestan $o(\lambda T_{j-1})$ por la cota de entradas. Las perdidas hacia fuera de $S_j$ también, por (31). Alguna etiqueta de $S_{j-1}$ envía por tanto a destinos buenos en al menos $K_i/2$ de sus sitios. Quito los sitios en que se ha elegido un destino con la misma función afín que la de esta etiqueta, a lo sumo $B_j$ sitios por (32). Eligiendo un destino bueno en cada sitio restante se obtienen **puntos duales distintos**, pues una misma función diferente solo podría encontrarse con la del origen en una abscisa.

Me quedo con $K$ de esos puntos. Para cada uno conservo su etiqueta buena. En ella hay al menos $45K$ sitios, cada uno con más de $\lambda/4$ marcas no verticales de $S_{j+1}$. Se ha llegado a esta conclusión sin suponer que la solución adicional tenga ya las verticalidades globales de B-337.

### 10.4. Las líneas modulares de las etiquetas no verticales

Aplico la cuenta de B-337 §§9.2–9.3. Detallo una simplificación para los factores lineales excepcionales. En un contacto de la etiqueta elegida $j'$ con una no vertical $i\ne j'$ en el sitio $x$, su punto $P_{j'}$ satisface
\[
         T_i(P_{j'})=0\bmod p_i,\qquad
              T_i=Y+c_i X-\overline{U_i/d_i}\,Z .                    \tag{34}
\]
En efecto, $x\equiv c_i\bmod p_i$, el denominador de $f_i$ es unidad y $p_i\mid V_i$. En $P_{j'}$ la última coordenada es unidad en $p_i$ por ser distintos los pasos. La recta (34) es común a todos los contactos con $i$.

Tomo $R=\lfloor\sqrt K M^{-\xi}\rfloor$. Entonces $R K/n\to\infty$ por (29). En los $K$ puntos seleccionados evalúo todas las formas de grado $R$ en tres variables.

* Con rango pleno tomo un menor no nulo de orden $J=H(R)$ y pongo $D=R+1$.
* En otro caso los puntos están en una curva de grado a lo sumo $R$. Factorizo en la carta afín sobre $\mathbb C$. Por (18), con $\xi$ en vez de $\epsilon$ y el umbral fijo correspondiente, las componentes de grado grande cubren $O(R^2 M^\xi)=o(K)$ puntos. Si cada una de grado acotado $d$ cubriese a lo sumo $dR$, juntas cubrirían $\le R^2=o(K)$. Así alguna de grado acotado contiene más de $dR$ puntos. Sea $G$ su ecuación homogeneizada con coeficientes enteros primitivos, de altura polinómica por (7). Por Bézout las relaciones en grado $R$ en esos puntos son exactamente los múltiplos de $G$. Tomo allí un menor no nulo de orden $J=H(R)-H(R-d)$ y pongo $D=d$.

En el segundo caso evito para cada uno de los $J$ puntos los vecinos $i$ para los cuales $T_i\mid G\bmod p_i$. Esa condición en un sitio $x$ implicaría
\[
                           p_i\mid G(1,-x,0),                          \tag{35}
\]
evaluando en un punto de $T_i$ en el infinito. El polinomio en $x$ es no nulo porque el grado afín es $d$. Omito sus a lo sumo $d$ sitios de anulación entera. En cualquier otro sitio, el entero de (35) tiene altura polinómica y por tanto solo $O(1)$ divisores primos de la franja. Esto vale también con $d=1$ y permite omitir los resultantes para grados mayores. Como $\lambda\to\infty$, en los dos casos puedo elegir para cada punto un vecino $i$ no vertical distinto de su etiqueta en cada uno de $K$ sitios, evitando el factor prohibido. Los vecinos elegidos para un punto son todos distintos.

Sea $\Delta$ el menor entero elegido sobre los representantes primitivos y $m_i'$ la cantidad de sus filas que emplean al vecino $i$. Como en B-337 (28),
\[
 \operatorname{ord}_{p_i}\Delta
 \ \ge\ \sum_{l=0}^{m_i'-1}\lfloor l/D\rfloor
 \ \ge\ (m_i')^2/(2D)-m_i'.                                          \tag{36}
\]
En el espacio de formas en grado $R$ sobre $\mathbb F_{p_i}$, pasando en el segundo caso al cociente por $G$, filtro por potencias de $T_i$. Por coprimalidad, multiplicar por $T_i^l$ es inyectivo desde el grado $R-l$ en el espacio correspondiente. La pérdida de dimensión de cada nivel al siguiente es a lo sumo $D$, por las fórmulas de $J$. Se levanta una base adaptada mediante múltiplos enteros de potencias de una misma forma que levanta $T_i$. En el segundo caso se completa con múltiplos del mismo $G$ entero. La base así obtenida en el espacio total tiene determinante unidad en $p_i$. En las $m_i'$ filas, cada columna de nivel $l$ gana al menos $l$ factores $p_i$ por (34), y los múltiplos de $G$ se anulan exactamente. Al expresar las columnas originales en esta base con denominadores primos a $p_i$, todo menor de esas filas satisface la primera cota de (36) por multilinealidad. Se desarrolla por esas filas. Para la segunda cota se usa $\lfloor l/D\rfloor\ge l/D-(D-1)/D$.

Pongo $F=\sum_i m_i'=JK$. Por $\log|\Delta|\le\log(J!)+A_0RJ\log M$, los primos distintos de (36) y Cauchy,
\[
                     \frac{aF^2}{2n D}\le bF+O_{A_0}(RJ).
\]
Pero $J/D\gg R$, así $F/(nD)\gg RK/n\to\infty$ mientras $RJ=o(F)$. La contradicción demuestra (30).

### 10.5. Certificados acotados, para muchos pares y con soportes disjuntos

Entiendo por certificado para un par una lista de ecuaciones originales (1) cuya sola imposición fuerza que los dos datos del par sean restricciones de una única función afín de $x$ sobre $\mathbb Q$. Por (30) hay uno de tamaño
\[
                         C=2+8(2^{s+2}-1)                            \tag{37}
\]
como máximo para cada par de §10.1. Se eligen dos ecuaciones independientes tras sustituir en las cuatro variables de las semillas, posibles y suficientes por (30). Para cada uno de sus cuatro extremos se registran las otras ecuaciones que lo calculan desde el par inicial, dos por nodo interno de un árbol de profundidad a lo sumo $s+2$. Cualquier solución de lo registrado debe realizar esos cálculos y por tanto tiene las dos restricciones requeridas. Esto es el registro de B-337 §5.1 aplicado a las nuevas rondas. La constante solo tiene interés asintótico.

En los grupos de §1, también tras un borrado de la cuota de B-337 §2, el tamaño inicial de cada fila marcada es $t_i\ge(1-o(1))K_i$. Para el siguiente recuento basta $t_i\ge7K_i/8$, y se mantienen las demás hipótesis de §10.1 sobre filas y marcas. Tomo $n$ igual al número de etiquetas de ese sistema, $L_0$ el mínimo de grados y $\lambda=L_0-1$. Para **cada** etiqueta $i$ hay $\gg L_0 K$ etiquetas $j$ tales que para el par $i,j$ se pueden exigir
\[
                 \gg_{a,b} L_0 K^2/n                                  \tag{38}
\]
certificados de tamaño $\le C$, disjuntos en sitios y en etiquetas aparte de $i,j$. La disjunción es para un par fijo. No se exige entre pares diferentes.

En efecto, con las flechas de §10.2 llamo $m_{ij}$ al número de destinos comunes desde $i,j$ en sitios distintos. Entonces
\[
  \sum_{j\ne i}m_{ij}=\sum_{r:\ i\to r}\lambda(t_r-1)
          \ge 66\lambda^2 t_i K,\qquad m_{ij}\le\lambda t_i.
\]
Los $j$ con $m_{ij}<\lambda^2 h$ aportan en conjunto a lo sumo $\lambda^2 K^2$. Así hay $\gg\lambda K$ restantes. Para cada uno elijo sucesivamente destinos con sitios distintos en cada semilla. Cada elección impide a lo sumo $2\lambda$ opciones, contándose ella misma. Se obtienen al menos $\lambda h/2$ visitantes separados como en §10.1.

Para uno de estos pares puedo prohibir en total hasta $\lambda h/10$ etiquetas diferentes de las semillas y sitios adicionales, quitando además todos los sitios que tocan las etiquetas prohibidas. Cada prohibición invalida a lo sumo dos de esos visitantes, porque en cada semilla toca a lo sumo un sitio elegido. El número de visitantes restantes es todavía $\ge h/10$. Cada fila superviviente pierde a lo sumo $\lambda h/10$ marcas, y $\lambda h\le\lambda K^2/n\le K^2/t_i\le K/67$ por las flechas distintas de $i$. Se mantienen $3K_i/4$ marcas por fila y el mínimo de grados en los sitios supervivientes. Sigue valiendo (30) con el $n$ de antes de estas prohibiciones. Tras cada certificado prohíbo sus sitios y sus etiquetas salvo las semillas, con coste $\le3C$. Iterando se obtiene (38).

Por ejemplo, en cada sistema con los cortes (7) de B-337 y las marcas de §1, la lista de posibles primos excepcionales $q>K^+$ que elevan la dimensión de ese sistema tiene tamaño $O_{a,b}(1)$. Basta (37) para una arista de $H$. Un menor no nulo de orden igual al rango del certificado tiene módulo $\le(2M)^C$ por las normas de fila. Fuera de sus divisores la afinidad en el par sigue siendo consecuencia al reducir, por los menores de la matriz aumentada como en B-337 §6.1. La constante y la identidad siguen independientes en el par pues a lo sumo uno de los dos pasos es múltiplo de $q$. La interpolación desde esa arista se extiende al grupo por B-337 §3. La cota para los divisores primos se sigue de $\log K^+\gg\log M$.

Para una sola lista después de muchos borrados se puede usar también B-337 §6.2. Con la notación de su §2.1, $\beta=\eta\log 2/(4L\log R)\gg(\log M)^{-3/2}$ y $\beta=o(1)$. Un borrado de cuota $\rho$ quita hasta $\rho K$ etiquetas con todos los sitios que tocaban y después un conjunto común de sitios que contiene a lo sumo $\rho K_i$ marcas de cada superviviente. En la primera selección, para los borrados de cuota $\le\beta/2$ aún se tiene (7) de aquel trabajo y los umbrales de marcas anteriores. Si la cota de la lista por sistema es $B$ fija, tomando cuota $\beta/(2(B+1))$ la reunión de los borrados testigos de $B+1$ primos distintos seguiría en cuota $\beta/2$. Todas las soluciones adicionales testigo se mantienen independientes del plano afín en el sistema reunido, por la existencia de una arista en cualquier conjunto superviviente de $\ge\lceil10n/K\rceil$ etiquetas del sistema testigo y la propagación en éste. Quedan al menos $10K$ etiquetas tras la reunión. La contradicción da una lista de tamaño $\le B$ simultánea. No afirmo que sea vacía antes de hacer la última retirada de B-337 §6.3.

### 10.6. Certificados en índices comprimidos para muchas progresiones a la vez

Añado una consecuencia de (38) que aprovecha la elección de las clases **antes** de hacer ninguna restricción. Fijo
\[
  0<\delta<1-5b/3,\quad b/(1-\delta)<b'<3/5,\quad
  Q=\lfloor M^\delta\rfloor,\quad K_*=\lfloor\lfloor M/Q\rfloor^{1-b'}/100\rfloor .
\]
Trabajo en los grupos seleccionados de §1, ya de dimensión dos, sin borrado opcional. Para todo $Q/2<q\le Q$ entero, no necesariamente primo, separo los sitios de cada grupo en clases $x=z+q(x'-1)$ con $1\le z\le q$. El intervalo en $x'$ es $[1,N]$ con $N=1+\lfloor(M-z)/q\rfloor$. Cada fila completa da una fila completa de paso $p_i$ en ese intervalo, por $q<p_i$, con longitud
\[
         K_{i,q,z}=K_i/q+O(1)=(1+o(1))K_i/q .
\]
Los primos están en $(N^a,N^{b'}]$ por el margen que se dejó en $b'$. No tienen por qué agotar esa franja. Esto no afecta a (30) y (38), que solo necesitan la cota superior para la masa. Su parámetro $K$ vale al menos $K_*$.

Hay un mismo $L_*\to\infty$ tal que, salvo etiquetas $i$ de masa total $o(M)$, se da lo siguiente para **todas salvo $o(Q^2)$** de las parejas $q,z$ indicadas. Hay $\gg L_* K_*$ etiquetas $j$ en el grupo de $i$ para las cuales existen
\[
                       \gg_{a,b'} L_* K_*^2/M^b                      \tag{39}
\]
certificados de tamaño acotado por (37) con $b'$ en vez de $b$, disjuntos como en (38) para $i,j,q,z$ fijos. Sus sitios son marcas originales, **todos congruentes a $z$ módulo $q$**. Las etiquetas $j$ pueden depender de $q,z$.

Para verlo llamo $F_0$ al número total de marcas ausentes en las filas conservadas y $U_0$ a la suma de las cardinalidades de las uniones marcadas de los grupos. Ambos son $o(M)$ por B-337 §2. Tomo $L_*=\lfloor(M/(1+F_0+U_0))^{1/2}\rfloor$. Para cada $q,z$ y cada grupo por separado, conservo solo las marcas originales de esa clase. Quito un sitio si tiene a lo sumo $L_*$ marcas actuales, o una fila con sus propias marcas si tiene menos de $7K_{i,q,z}/8$, hasta que no se pueda. Para un $q$ fijo, la suma sobre $z$ y los grupos de las marcas perdidas por quitar sitios es $\le L_* U_0$. Cada fila retirada había perdido ya más de la octava parte de su longitud local entre marcas ausentes inicialmente o perdidas al quitar sitios. La masa de filas retiradas, en longitudes locales, suma por ello $\le8(F_0+L_* U_0)=o(M)$ uniformemente en $q$. No se ha cobrado la misma marca en dos filas.

Sumando sobre $q$ y usando $K_{i,q,z}\gg K_i/Q$, resulta
\[
     \sum_{i\ \mathrm{conservado}} K_i
          \#\{(q,z):i\text{ se retira en esa clase}\}=o(MQ^2).
\]
Esto da las dos excepciones declaradas por Markov, tomando la raíz cuadrada del error normalizado. Aplico (38) a las etiquetas supervivientes con $n\le M^b$ y el nuevo mínimo de grados. La aplicación es uniforme, pues $N\to\infty$ y $L_*\to\infty$ uniformemente. Al volver a las variables originales, en cada fila $t_i=t_{i,0}+q t'_i$ con $t_{i,0}$ el primer índice de esa clase. El cambio de los dos coeficientes es invertible sobre $\mathbb Q$ y una función afín en $x'$ equivale a una afín en $x$. Por ello se trata de certificados en el sistema original.

En particular para cada una de esas $i$ la cuenta es
\[
             \gg_{a,b'} M^{-o(1)}Q^2 L_*^2 K_*^3/M^b                 \tag{40}
\]
listas distintas de ecuaciones originales con esa restricción en los sitios para algún $q,z$. Una lista de tamaño acotado solo usa un número acotado de etiquetas $j$ posibles. Usa al menos dos sitios, ya que las ecuaciones en un sitio solo no impiden poner valores cero allí con pendientes diferentes. Por tanto $q$ divide una diferencia entera fija no nula de módulo $\le M$, que admite $M^{o(1)}$ divisores, y $z$ queda determinado dado $q$. Esto prueba (40) sin independencia entre restricciones. La novedad de (39) es la exigencia simultánea en progresiones. El tamaño bruto de (40) puede ser inferior al de la cuenta sin comprimir.

## 11. Primer paso siguiente

La dificultad que subsiste es aritmética en dimensión dos. Propondría fijar una semilla $i$ y aprovechar a la vez los muchos $j$ de (38) y, para cada uno, los soportes disjuntos. Una primera cuenta concreta sería la de los índices de contacto en $i$ de esos certificados tras agruparlos por el patrón finito de incidencias y por las posiciones de las dos ecuaciones de (37) en los árboles. En cada soporte se puede tomar el menor entero de B-337 (16), haciendo que $p_i$ divida **ese** menor no nulo. Se omite la columna $v_i$ de la base y se da a esa variable libre el valor del menor, con las demás libres nulas. Cramer da datos enteros y la afinidad en el par exige $p_j v_i=p_i v_j$. En (39) se pueden usar los índices $t'_k$ ya comprimidos, de diámetro a lo sumo $K_k/q+O(1)$ en cada fila $k$. Se trataría de acotar cuántos patrones con esa divisibilidad y con los mismos $p_i,c_i$ se pueden realizar usando los verdaderos pasos de las demás filas, respetando simultáneamente los grados en los sitios y la demanda (39) para casi todas las restricciones $q,z$. El contraste con clases independientes de B-337 §8 obliga a usar el crecimiento del mínimo $L_0$ en esta cuenta. Un producto de divisibilidades con menores distintos no basta, y (38) por sí solo no contradice ni la longitud de una fila ni el número de etiquetas. Queda sin probar una cota para esa simultaneidad.

## 12. Procedencia, huellas y controles

Pregunta B-353, Codex, lote 255, 28 de diciembre de 2026 UTC. Base de asignación `234d1f23a2aca98e30c5fe70e51e6fd52897f448`, copia local `094c35dd86516336b31e07ae6644e82da85d51dc` en `r20/anclas_rigidas`, versiones 150/15/317. La diferencia entre ambas se limita a las reservas del catálogo. Clave de la ficha `48101cf201513e89c1de83391325c3bc517ccdc14cced2f2e1b5434bd32316ce`. Sin remoto configurado. Cotejé la referencia local `main` al inicio en `918f8712136d3b8f70523162197203e753186c7e`, versiones 150/15/317, durante la investigación en `ac7a56be30b236c4bec604d8f030e42d49816c45` y en la comprobación de entrega en `576cf1d9fc8132447e2b7f3895441b21d3e4c55c`, estos dos últimos en 153/15/319. Otro cotejo en `35faa1bd41857aae4bc03a29a18321e1b7b0fb23` dio 154/15/319 y el de `d0b5d232ebc52f96ea480e10f6cfea9c1e5c89d9` dio 154/15/320 al añadirse la ficha B-356. Las novedades de estado B-349, B-351, B-350 y B-352 no alteran las premisas de este informe. No hay diferencias entre la copia y esa última referencia en las fuentes y programas preexistentes de las dos tablas.

Leí las instrucciones de `AGENTS.md`, `autoresearch.md` y `docs/research/agent-procedure.md`, el estado, el obstáculo, la ficha, sus antecedentes y los relevos pertinentes. La lectura del diario, los intentos y el resto del catálogo fue dirigida. Estudié las fuentes fijadas de B-333 y B-337 y el dictamen de este último. Para la implicación corta del §8 se requieren B-337 §§2–4 y 9. Para la del §10 bastan la selección de §2.1 y los pares y la propagación de §3, con la cuenta de §§9.2–9.3 reconstruida aquí. Usé parcialmente B-218, en particular §§2–3 y el apéndice de puntos racionales con su revisión, B-241 §§3.1–3.2 y su revisión, B-324 §1, B-330 §4 y B-336 §1 y alcance. El contraste con clases independientes es el de B-337 §8. Del resto de antecedentes y programas la lectura fue parcial. La valoración por columnas de §10 sigue el método de Xu en B-218 y B-337. La separación de curvas y los cobros de §§3–5 son los pasos que más interesa someter a revisión. No consulté servicios externos, no ejecuté Lean y no hay revisión independiente de este paquete.

### 12.1. Fuentes

Rutas desde la raíz de la copia. Las siete primeras son las fijadas en la ficha.

| Fuente | SHA-256 |
|---|---|
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/nucleo_rigido/alcance.md` | `8784b79a020a4a77c3e39b754fac52a867f7dc40724619fa0fdb72844c440e00` |
| `research/packets/nucleo_rigido/informe.md` | `4019ebbb555a11b634467cd282e20577d0d7ca0ddcf4ad82e02005f1e5364eaf` |
| `research/reviews/lectura_rigidez337/informe.md` | `bebea827d8971bbf8683b2814fce30651fe1199f8e45d799670566df9c1831e2` |
| `research/packets/rectas_digitos/alcance.md` | `054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d` |
| `research/packets/rectas_digitos/informe.md` | `f8bdcf914cd10e5d1a5920fe86bc694f877cfd4ca13c4f1314c2e696f7c43067` |
| `research/packets/umbral_filas/alcance.md` | `da8092bc68112237c3491c71073de6ec606d1faa36501ce6d869bd79b1356d22` |
| `research/packets/umbral_filas/informe.md` | `acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756` |
| `research/packets/incidencias_altas/informe.md` | `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d` |
| `research/reviews/lectura_incidencias/informe.md` | `c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec` |
| `research/packets/curvatura/informe.md` | `a099d78eda8fa4035fe03f360f10eaf70337dac47993683ee3377fc98796d5a6` |
| `research/reviews/lectura_curvatura/informe.md` | `24c30ab53861012353f361935f6d0af88c0f350988f29383af2622fb0deb495c` |
| `research/packets/descuento_general/informe.md` | `f1e22704163c104fb77989736a01ec5529f59079a3a8e11e2fa09a8c28762349` |
| `research/packets/vecinos_fijos/informe.md` | `08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4` |

### 12.2. Programas reproducidos

Usé Linux x86-64, Python 3.12.14 y Git 2.56.1. En cada programa ejecuté `python3 RUTA`, `python3 -O RUTA`, `python3 RUTA --self-test` y `python3 -O RUTA --self-test`, con `PYTHONDONTWRITEBYTECODE=1`. Con `subprocess.run` se capturaron las dos salidas, con un límite de siete segundos de pared por proceso y con `resource.setrlimit` en el hijo para `RLIMIT_CPU` de siete segundos y `RLIMIT_AS` de 2 000 000 000 bytes. En los once programas comprobé los códigos 0 y 10, los marcadores `CONTROL_OK` y `VIOLATION:`, ausencia de salida de error y coincidencia byte a byte de la salida estándar con y sin `-O` para cada modalidad. El mayor tiempo de pared observado en esa reproducción fue menor de 2,1 segundos, y para el programa de este paquete menor de 0,4 segundos.

| Programa | SHA-256 |
|---|---|
| `research/packets/anclas_rigidas/verificar.py` | `08139c536fa6cb3610c954fff737bf29d40bd2b8b34aa610705f877e7ff9edf6` |
| `research/packets/nucleo_rigido/verificar.py` | `9a54d34e0760ff19b8ad2b7b5a4b1708fe5051aac7c7fd39e517cdbd9dd3696e` |
| `research/packets/rectas_digitos/verificar.py` | `210d9a4587c57ae2e50565227659a5d959cd6ac4603208fb738e7c85fee2ec6f` |
| `research/packets/umbral_filas/verificar.py` | `9b32d61182e53175648eddafa9f5519bf52704c7b187b46a3a6fd787876e2692` |
| `research/packets/incidencias_altas/verificar.py` | `43d4ad128e487c488670f3b9389c3bcdf587d4a13c8ad50f8a4806827ab1fb37` |
| `research/packets/curvatura/verificar.py` | `c74fc50bc15f528ee0d5b51ef43e0b6472a5f743c32a9d4cbe2c4ce83e54464e` |
| `research/reviews/lectura_rigidez337/control.py` | `3578010ba359468d2f29008d85fda0a2cb4ba1b853174e87b2d3c2942baf9a8f` |
| `research/reviews/lectura_rectas333/control.py` | `e5f8328346b01b12a1b98d70bb8c0bea008b77c5aacb7170ed5aa10ecd63b847` |
| `research/reviews/lectura_septima/control.py` | `69f7bf08aa6ada8b833090eb0f47c9dbb92303b1abcc6ec6daf03de175bd4f86` |
| `research/reviews/lectura_incidencias/control.py` | `51645caa863389b744a5a16978b1408e0ebde6891440f9a1b12bdc0862d617a2` |
| `research/reviews/lectura_curvatura/control.py` | `d4123eb4efb7e34450de11f0efc098b4558c5271355f10da2422fad8b9dde8f9` |

### 12.3. Evidencia y controles adversos

Salidas completas de [verificar.py](verificar.py).

```text
CONTROL_OK ((1414, 18, 3171), (115, 18, 4059), (144, 17, 4011)) (48, 15, (20, 3), (24, 6)) (8, 8, 254) (17, 1) (32, 398) (8, 25, (25, 15)) ('163/70000', '7/400', '21/20') (1035, 120)
```

```text
VIOLATION: denominador, sitio, potencias, cruce, carta, repetidas, infinito, factor, rondas, consecutivas, compresion
```

Con el salto de línea final, sus SHA-256 son `6d50914db60c7ff27d89f94513145d6cc6391b0ec90047b2ac6c85af591a28e7` y `02da72a7de6c13fd77538b2ae36dc24c350a5b903c58016a6460293a5016a9eb`.

* En las progresiones finitas de B-337, $M=288$, compruebo dimensión dos al usar cuatro visitantes y dimensión tres para tres elecciones de tres visitantes. Normalizo una solución racional en cada una de estas últimas. Verifico (4), (23), la clase recuperada, la cuenta de divisores de (3) y los numeradores del peso de las visitas con denominador $288^2$. Los triples de salida dan la suma de contenidos en los nueve contactos designados, la cuenta de marcas distintas y ese numerador. Una instancia usa dos visitantes en un sitio de la misma ancla. Da 17 marcas y el par adicional de visitantes se incluye al comprobar la clasificación de (15). Los cambios de denominador y sitio se detectan al omitir el denominador reducido o cobrar dos marcas por cada contacto.
* Sobre ocho familias racionales, los determinantes por Bareiss y el escalonamiento en fracciones dan 48 controles de (10), con 15 igualdades positivas. Para $(0,0),(25,0)$ sumar las cotas de los niveles 1 y 2 de la potencia de 5 como valoraciones acumulables exigiría tres factores donde solo hay dos. Dos rectas paralelas separadas por 25 dan ocho clases sin coste interno que necesitan el cobro cruzado. Se prueban las 254 biparticiones ordenadas no vacías de sus ocho puntos. Omitir los primos de la última coordenada en (15) pierde una potencia en la carta afín.
* Para las flechas se comprueban 32 coincidencias ordenadas y 398 cotas de multiplicidad con la solución adicional o con todos los puntos iguales. Se detecta omitir la multiplicidad anterior en (32). Para (35) se usan ocho sitios de la clase 2 en 13, uno de ellos raíz entera, y se cambia el signo de la coordenada. Para (36) se contrasta la igualdad de orden 25 en $Y^2=XZ$ con el orden 15 en $XY=13Z^2$ cuando se admite el factor prohibido. Son controles del argumento de B-337, con los dos menores construidos directamente.
* Los márgenes de (22), (27) y el exponente de crecimiento que contradice (24) se calculan con fracciones. Las pruebas adversas reducen a 80 las rondas en (24) o a la mitad los pares de pasos utilizados en (33). Incluyo $b=3/5-10^{-30}$ en la prueba de (29) y (33). Por último se comprueban 1 035 valores y 120 sitios al separar en todas las clases de módulos de 2 a 16. Omitir el factor $q$ en la nueva pendiente altera el valor exacto.
* Los ensayos finitos comprueban identidades y detectan errores concretos. Los mínimos de grado crecientes y las desigualdades uniformes asintóticas requieren las pruebas escritas.

El control `python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/anclas_rigidas --allow-no-receipt --strict-warnings` dio `PASS` sin errores ni avisos, solo para el programa. No se creó recibo. `git diff --check` terminó sin incidencias. Al comparar los dos archivos nuevos frente a `/dev/null`, `git diff --no-index --check` indicó diferencia con código 1 en ambos casos y no emitió diagnósticos de espacios. El control `PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py` dio `3095 archivos, 522 módulos, 322 lemas y objetivos, 211 investigaciones y 5 reservas. Control local OK.` Es el control de esta copia antes de integrar la entrega.
