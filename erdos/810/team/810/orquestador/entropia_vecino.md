# Información que queda oculta en un vecino del cubo

28 de diciembre de 2026. Argumento de investigación motivado por la intersección privada de dos perfiles en Erdős 810. El resultado usa eliminación de triángulos y el tamaño mínimo de un subgrafo del cubo con grado mínimo prefijado. La [distribución de Csirmaz, §5](https://arxiv.org/abs/2612.21228) para grafos de Ruzsa–Szemerédi motivó la elección de las variables. Todos los logaritmos tienen base dos.

## Un enunciado independiente de la tabla

Sean $A$ uniforme en $\{0,1\}^n$, $X$ uniforme en $[n]$ e independiente de $A$, y $B=A\oplus e_X$, donde $e_x$ cambia el bit $x$. Sean $C,D$ variables finitas arbitrarias en el mismo espacio de probabilidad. No se suponen funciones deterministas ni cotas para los tamaños de sus alfabetos.

**Proposición.** Fijemos $K<\infty$. Si cada una de las cinco cantidades

$$
 I(C;D\mid A),\quad I(B;C\mid A),\quad I(B;D\mid A),\quad
 I(A;C\mid B),\quad I(A;D\mid B)                                      \tag{1}
$$

es a lo sumo $K$, se tiene $H(A\mid C,D)\ge c_K n$ para $n$ suficientemente grande. Más precisamente, para todo $0<\epsilon<1$ hay $\eta=\eta(K,\epsilon)>0$ tal que, para $n$ suficientemente grande,

$$
 \Pr\big[-\log \Pr(A\mid C,D)\le \eta n\big]<\epsilon.                \tag{2}
$$

Aquí se evalúa la probabilidad condicional en el valor aleatorio efectivamente tomado por las variables. La misma conclusión vale para $H(A\mid X,C,D)$ cambiando la constante, pues $H(X)\le\log n$.

## Cocientes de probabilidades

Escribimos $p_w(c)=\Pr(C=c\mid A=w)$ y $q_v(c)=\Pr(C=c\mid B=v)$, con la misma notación para $d$. Los pares $(A,X)$ y $(B,X)$ son uniformes. Escribamos $p_{w,x}(c)=\Pr(C=c\mid A=w,X=x)$, que coincide con la probabilidad condicional dados $B=v,X=x$ cuando $v=w\oplus e_x$.

Para dos leyes $P,Q$ con divergencia relativa $D(P\Vert Q)\le K$, el suceso $P>LQ$ tiene probabilidad bajo $P$ a lo sumo $(K+1)/\log L$. Basta aplicar procesamiento de datos a su indicador, pues el suceso tiene probabilidad bajo $Q$ a lo sumo $1/L$. El suceso $P<Q/L$ tiene masa bajo $P$ a lo sumo $1/L$. En adelante los cocientes sólo se usan sobre el soporte de la ley real.

Tomemos $L=L(K,\epsilon)>1$ suficientemente grande. Por (1), salvo una probabilidad total inferior a $\epsilon/2$, se cumplen simultáneamente en $(w,x,c,d)$

$$
 \Pr(C=c,D=d\mid A=w)\le L p_w(c)p_w(d),                              \tag{3}
$$

$$
 L^{-1}\le\frac{p_{w,x}(c)}{p_w(c)},\ \frac{p_{w,x}(c)}{q_v(c)},\
              \frac{p_{w,x}(d)}{p_w(d)},\ \frac{p_{w,x}(d)}{q_v(d)}\le L,
 \qquad v=w\oplus e_x.                                                \tag{4}
$$

En (4) se acotan los cuatro cocientes por ambos lados. En efecto $A,X$ y $A,B$ se determinan mutuamente y también $B,X$ y $A,B$. Por ejemplo el segundo cociente se controla aplicando la observación a la ley de $B,X,C$ y a la ley donde $X,C$ se hacen independientes condicionando a $B$.

Si (2) falla, retengamos las realizaciones en su suceso que cumplen (3) y (4). Su probabilidad es al menos $\epsilon/2$. Llamemos $\mathcal T_w$ al soporte retenido de ternas $(x,c,d)$ dado $A=w$. Para una fracción al menos $\epsilon/4$ de los $w$ la probabilidad condicional retenida es al menos $\epsilon/4$.

## Triángulos con el primer vértice cambiado

Para cada $w$ formamos el grafo tripartito de las tres proyecciones de $\mathcal T_w$. Las medidas de las tres partes son la uniforme en $[n]$, $p_w$ en los valores de $C$ y $p_w$ en los de $D$, respectivamente. Cada pareja retenida tiene masa condicional a lo sumo $L$ veces el producto de las masas de sus dos vértices. Para $c,d$ es (3) y para las dos parejas que incluyen $x$ se usa (4).

Para los $w$ de probabilidad retenida al menos $\epsilon/4$, destruir todos los triángulos cuesta al menos $\epsilon/(4L)$ en la suma de las medidas producto de las parejas eliminadas. De otro modo alguna terna retenida conservaría sus tres proyecciones. Por el lema de eliminación de triángulos, con medidas en los vértices, la medida producto de los triángulos es al menos $\gamma(\epsilon,L)>0$. La forma ponderada se obtiene para medidas racionales replicando vértices en cada parte hasta darle el mismo tamaño a las tres partes, y eligiendo luego una réplica uniforme por vértice para proyectar el borrado. El coste medio proyectado es el coste normalizado del borrado. Para medidas reales se aproxima en variación total, usando por ejemplo la mitad del umbral de borrado y después la mitad de la constante de triángulos.

Una terna $(u,c,d)$ que forma triángulo puede no haber sido retenida. De su proyección $c,d$ se deduce que

$$
                  \Pr(A=w\mid C=c,D=d)\ge 2^{-\eta n}.              \tag{5}
$$

De las proyecciones $u,c$ y $u,d$ y de (4) con $v=w\oplus e_u$ se deduce

$$
                         p_w(c)p_w(d)\le L^4 q_v(c)q_v(d).            \tag{6}
$$

Las dos proyecciones pueden proceder de realizaciones diferentes. Precisamente (6) permite usar la misma palabra $v$ en ambas comparaciones.

## Grado en el cubo

Formemos un grafo bipartito. A la izquierda está $(w,c,d)$ con peso $2^{-n}p_w(c)p_w(d)$. A la derecha está $(v,c,d)$ con peso $2^{-n}q_v(c)q_v(d)$. Se omiten los vértices de peso cero. Se traza la arista de dirección $u$ entre esos vértices cuando $(u,c,d)$ forma triángulo para $w$ y $v=w\oplus e_u$. Cada vértice tiene a lo sumo una arista por dirección. Al dar a cada arista el peso de su extremo izquierdo, el peso total es al menos $a n$ con $a=\epsilon\gamma/4$, pues el peso de los triángulos usaba $1/n$ en la primera parte.

Tomemos $\rho=a/(2(1+L^4))$. Suprimamos sucesivamente vértices de grado menor que $\rho n$ en el grafo restante. El coste total de la supresión es a lo sumo $\rho n$ para los vértices izquierdos y a lo sumo $L^4\rho n$ para los derechos por (6). Los pesos de los vértices de cada parte suman a lo sumo uno. Queda por tanto un grafo no vacío de grado mínimo al menos $\rho n$.

En un grafo así, un subgrafo no vacío de grado mínimo entero $k\ge1$ contiene al menos $2^{k-1}$ vértices izquierdos con los mismos valores $c,d$. Para comprobarlo se restringe a un par $c,d$ presente y se procede por inducción en $k$. El caso $k=1$ es inmediato. Se escoge cualquier arista y se separan los vértices según el bit que cambia en ella. Quedan dos grupos no vacíos y el grado mínimo en cada uno es al menos $k-1$, pues cada dirección se usa a lo sumo una vez en cada vértice. Sumando las dos cotas inductivas se obtiene la afirmación.

Así hay al menos $2^{\lceil\rho n\rceil-1}$ palabras distintas que cumplen (5) para los mismos $c,d$. No puede haber más de $2^{\eta n}$ palabras así. Tomar $\eta=\rho/2$ da la contradicción para $n>2/\rho$. Esto demuestra (2), y con $\epsilon=1/2$ se obtiene la afirmación de entropía.

El mismo razonamiento da una estimación finita para $h\ge0$. Si se retienen únicamente las realizaciones que cumplen (4) y cuya probabilidad condicional de la palabra dados $c,d$ es al menos $2^{-h}$, la medida producto de los triángulos, promediada en $w$, está acotada por
$$
                  (1+L^4)(\lfloor h\rfloor+1)/n.                    \tag{6a}
$$
En efecto la cota de tamaño impide todo subgrafo de grado mínimo $\lfloor h\rfloor+2$. Por tanto la poda con ese umbral suprime todas las aristas con coste a lo sumo $(1+L^4)(\lfloor h\rfloor+1)$. Esta estimación superior no requiere (3).

## Lectura en términos de una tabla

Sea $(X,Y,I)$ una arista uniforme de una tabla propia sobre tres partes de tamaño $n$, con al menos $\delta n^2$ ternas. Aquí $X$ podría tener distribución no uniforme, pero el resultado siguiente se mantiene. Sea $A$ una palabra binaria uniforme independiente de la arista y pongamos $B=A\oplus e_X$. Sean $C_0,D_0$ mensajes de alfabetos finitos cualesquiera, posiblemente aleatorios, con las cuatro cotas

$$
 H(C_0\mid Y,A),\quad H(C_0\mid Y,B),\quad
 H(D_0\mid I,A),\quad H(D_0\mid I,B)\le K.
$$

Entonces, para $n$ suficientemente grande en función de $\delta$ y $K$,

$$
                 H(A\mid X,Y,I,C_0,D_0)\ge c_{\delta,K} n.          \tag{7}
$$

Si $X$ es uniforme, aplicar la proposición con $C=(Y,C_0)$ y $D=(I,D_0)$. Cualquier par de etiquetas originales tiene información mutua a lo sumo $\log(1/\delta)$ por la propiedad de tabla propia. La terna original es independiente de $A$ y también de $B$ por la uniformidad de $A$. Así, por ejemplo, $I(B;C\mid A)\le I(X;Y)+K$ y $I(C;D\mid A)\le I(Y;I)+2K$. La coordenada $X$ ya se determina por $Y,I$.

Para $X$ no uniforme se puede aplicar la misma prueba sin modificar las variables. En efecto $\Pr(X=x)\le1/(\delta n)$. Los cocientes de (4) conservan las mismas cotas de divergencia porque $X$ es independiente de $A$ y también de $B$. En la eliminación se siguen usando vértices de masa $1/n$ para la primera parte. Se sustituye $L$ por $L/\delta$ en la cota superior del coste por pareja. Nada más cambia.

## Relación con la intersección privada

En una tabla arcoíris sea $N(y)$ la vecindad de $y$ y, para $p_i x=y$, sea $E_{ix}=\{u:A_{\rm tab}(x,p_i u)=1\}$, omitiendo los términos no definidos. Por la condición exacta se tiene $N(y)\cap E_{ix}=\{x\}$. Así, los mensajes formados por las restricciones de la palabra fuera de esos dos conjuntos permiten recuperar todos sus bits salvo el de $x$ si se conocen las etiquetas. El primer mensaje es función de $Y,A$ y también de $Y,B$. El segundo depende de $I,X,A$, o equivalentemente de $I,X,B$. Por (7) no se puede comprimir el segundo mensaje a entropía condicional acotada tanto dados $I,A$ como dados $I,B$, ni sustituyendo la lectura literal por una codificación no lineal con error de recuperación $o(n)$ en entropía. Se permite que el primer mensaje también se cambie dentro del presupuesto indicado.

Para comparar con la distribución de Csirmaz, en cualquier ley de estas cuatro variables se tiene la identidad

$$
 I(A;B)-I(A;B\mid C)-I(A;B\mid D)-I(C;D)
 = H(A\mid B)-H(A\mid C,D)-I(C;D\mid A)
   -I(A;C\mid B)-I(A;D\mid B).
$$

En la proposición $H(A\mid B)=\log n$, así que el lado izquierdo es negativo de orden lineal si las cinco cantidades de (1) están acotadas. Esto no cubre los ejemplos de emparejamientos inducidos con razón $n/r$ creciente de la referencia. En ellos algunas cantidades de (1) divergen. La estimación cualitativa (7) no contradice por sí sola la existencia de una tabla arcoíris densa.

## Comprobaciones finitas

El [verificador](verifica_entropia_vecino.py) y su [salida](verifica_entropia_vecino.out) comprueban con enteros los cocientes relevantes para (5), (6), la poda completa y (6a), con 800 elecciones de umbral y ley aleatoria, además de casos de la [tabla cíclica de orden siete](../../../notes/operator.md) y dos variantes. En el caso de la tabla de cuatro desplazamientos, el mensaje fuera del dominio completo deja una entropía residual de 2,5 bits. El mensaje de intersección privada la reduce a un bit, pero tres de las cinco informaciones mutuas pasan de 0,807 a 2,198 bits. Para estas cifras, cada palabra recortada se rellena con ceros en las posiciones borradas, sin adjuntar los índices borrados. Los logaritmos sólo se usan en la salida de entropías y para comprobar la identidad de la última sección dentro de tolerancia numérica. Para repetirlo desde la carpeta de la nota basta ejecutar `python3 -B verifica_entropia_vecino.py`.
