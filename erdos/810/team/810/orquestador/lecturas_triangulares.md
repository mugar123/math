# Lecturas triangulares y coincidencias de rectángulos

28 de diciembre de 2026. Argumento candidato para Erdős 810. La parte cuantitativa caracteriza las coincidencias ordinarias por la probabilidad de acertar una terna mediante tres lecturas de pares de variables independientes. La segunda parte permite leyes no uniformes y aplica la caracterización a métodos de eliminación sobre potencias. A diferencia del [criterio de tetraedros](tetraedros_ponderados.md), la conclusión intermedia identifica una subtabla con muchas coincidencias sin suponer que la tabla evita los rectángulos de color repetido.

## Una caracterización sin la condición arcoíris

Sea $H\subseteq X\times Y\times Z$ una tabla parcial propia. Cualesquiera dos coordenadas determinan la tercera en cada terna de $H$. Para conjuntos finitos, contando también degeneraciones, escribimos
$$
 O(H)=\#\big\{(x_{jk},y_{ik},z_{ij})_{i,j,k\in\{0,1\}}:
       (x_{jk},y_{ik},z_{ij})\in H\text{ para todos }i,j,k\big\}.
$$
Hay doce etiquetas. Fijar $k=0,1$ corresponde a tomar dos rectángulos con idéntica matriz de símbolos. El recuento no cambia al permutar las partes.

Sean $a,b,c$ variables independientes con valores en cualesquiera conjuntos finitos y sean
$$
              x=f(b,c),\qquad y=g(a,c),\qquad z=h(a,b) .          \tag{1}
$$
Cada función puede usar una variable aleatoria privada de valores en un conjunto finito, independiente de las tres variables y de las otras dos privadas. Puede estar indefinida, en cuyo caso se cuenta fallo. Para un entero $n\ge1$, supongamos que en cada una de las seis elecciones de lectura y argumento fijado la probabilidad condicional de obtener **cada etiqueta concreta** es a lo sumo $1/n$. Sólo se exige para argumentos de masa positiva. Sea $\beta_n(H)$ el supremo, sobre estas elecciones, de la probabilidad de que $(x,y,z)\in H$.

**Teorema 1.** Si las tres partes tienen a lo sumo $n$ elementos y $H$ no es vacía,
$$
          \beta_n(H)^8\ \le\ \frac{O(H)}{n^5}
            \ \le\ \frac{O(H)}{|H|n^3}\ \le\ \beta_n(H).        \tag{2}
$$
En la primera desigualdad no hace falta acotar el tamaño de las partes. Si para una lectura como (1) las cotas puntuales para $x$ dado $b$, para $x$ dado $c$ y para $y$ dado $c$, cada una por separado, son todas $L/s$, y se acierta con probabilidad $p$, basta esa información para obtener
$$
                        p^8\le (L/s)^5 O(H).                      \tag{3}
$$

**Demostración.** Duplicamos $a,b,c$ independientemente. Escribimos $x_{jk}=f(b_j,c_k)$, $y_{ik}=g(a_i,c_k)$, $z_{ij}=h(a_i,b_j)$ y usamos monedas privadas independientes en cada una de esas doce lecturas. El suceso de que las ocho ternas resultantes sean de $H$ tiene probabilidad al menos $p^8$. En efecto duplicar $a$ y las monedas en que interviene da el segundo momento de la probabilidad condicional de acierto dados $b,c$ y la moneda de $x$. El segundo momento es al menos el cuadrado de la media. Se hace lo mismo con $b$ y sus monedas en la pareja obtenida, y finalmente con $c$ y sus monedas en las cuatro ternas obtenidas.

Fijado $c_0$, las cuatro lecturas $x_{00},x_{10},y_{00},y_{10}$ son independientes y cada valor tiene probabilidad a lo sumo $L/s$. Revelados todos los argumentos y monedas usados para ellas, $x_{01}$ tiene todavía probabilidad a lo sumo $L/s$ de tomar un valor dado, pues $b_0$ ya está fijado y $c_1$ y la moneda de esa lectura son nuevos. Así cada posible octaedro tiene probabilidad a lo sumo $(L/s)^5$, lo que prueba (3) y la primera desigualdad de (2).

En sentido contrario, fijemos una terna $(x_{00},y_{00},z_{00})\in H$ en la esquina $000$ de al menos $O(H)/|H|$ octaedros. Elegimos $a,b,c$ independientes uniformes en listas de longitud $n$ de las tres ternas vecinas posibles
$$
       (x_{00},y_{10},z_{10}),\qquad
       (x_{10},y_{00},z_{01}),\qquad
       (x_{01},y_{01},z_{00}),
$$
respectivamente. Cada lista contiene todas las opciones sin repetición, y se rellena con símbolos de fallo. Por propiedad de la tabla, en cada lista tampoco se repite ninguna de las dos coordenadas que varían entre las opciones válidas. Calculamos
$$
 \begin{array}{ll}
  f(b,c)=x_{11} & \text{tal que }(x_{11},y_{01},z_{01})\in H,\\
  g(a,c)=y_{11} & \text{tal que }(x_{01},y_{11},z_{10})\in H,\\
  h(a,b)=z_{11} & \text{tal que }(x_{10},y_{10},z_{11})\in H .
 \end{array}
$$
Si falta una entrada o no existe la terna correspondiente, la función queda indefinida. Con un argumento fijado, cada posible salida determina a lo sumo una opción válida del otro, por ser propia la tabla. La última esquina debe cumplir $(f,g,h)\in H$. Los aciertos son exactamente los octaedros en la esquina fijada, cada uno con probabilidad $1/n^3$. Esto termina (2). $\square$

## Condiciones de información en lugar de cotas puntuales

Usaremos logaritmos naturales. La divergencia $D(P\Vert Q)$ es la esperanza bajo $P$ del logaritmo de la razón de probabilidades. La información mutua $I_P(U;V)$ es la divergencia entre la ley conjunta y el producto de las marginales bajo $P$.

**Teorema 2.** En una sucesión de tablas propias $H$, sea $Q$ una ley producto sobre $a,b,c$ y las tres monedas privadas de (1), y sea $P$ otra ley en el mismo espacio. Supongamos que $P$ sólo da masa a aciertos y que
$$
   D(P\Vert Q),\ I_P(x;b),\ I_P(x;c),\ I_P(y;a),\ I_P(y;c)\le K    \tag{4}
$$
para una constante fija $K$. Si la mayor masa bajo $P$ de una terna de salida tiende a cero, hay enteros $s\to\infty$ y restricciones $H'$ de $H$ con a lo sumo $s$ elementos en cada parte tales que
$$
                             O(H')\ge c_K s^5                     \tag{5}
$$
con $c_K>0$. No se pide que las lecturas tengan distribución uniforme bajo $Q$.

**Demostración.** Denotemos por $\mu_x,\mu_y,\mu_z$ las leyes marginales de las salidas bajo $P$. Se cumple
$$
          I_P(x;y),\ I_P(x;z),\ I_P(y;z)\le 2K.                    \tag{6}
$$
Por ejemplo $I_P(x;y)\le I_P(x;c)+I_P(x;y\mid c)$. Bajo $Q$ las dos lecturas son independientes dado $c$. La regla de la cadena para la divergencia y el procesamiento de datos acotan $I_P(x;y\mid c)$ por $D(P\Vert Q)$. Se usan $b$ para $x,z$ y $a$ para $y,z$.

Recordemos que para leyes $P',Q'$ con divergencia a lo sumo $B$, un suceso de probabilidad $q$ bajo $Q'$ tiene probabilidad a lo sumo $(B+\log 2)/\log(1/q)$ bajo $P'$ si $0<q<1$. Basta pasar al indicador del suceso. Si $q=0$ la probabilidad bajo $P'$ también es cero.

Fijemos $L\ge2$ suficientemente grande en función de $K$. Con probabilidad al menos $9/10$ bajo $P$ se cumplen a la vez estas condiciones.

* Cada una de las tres razones $P_{xy}(x,y)/(\mu_x(x)\mu_y(y))$ y sus análogas para $x,z$ e $y,z$ está entre $1/L$ y $L$.
* Para cada una de las cuatro parejas de (4) se cumple la cota condicional correspondiente, por ejemplo $Q(x\mid b)\le L\mu_x(x)$.

En el primer punto la pérdida por debajo es a lo sumo $1/L$ por pareja, y por encima se usa (6) con $q\le 1/L$. En el segundo, la ley $P_{xb}$ tiene divergencia a lo sumo $2K$ respecto de $\mu_x\otimes Q_b$ por (4). Para cada $b$, los $x$ en que falla la cota tienen masa total bajo $\mu_x$ a lo sumo $1/L$ por suma de $Q(x\mid b)$. El argumento es idéntico en las demás parejas.

En toda terna buena las tres probabilidades de pareja de (6) coinciden con la probabilidad de la terna, por unicidad en la tabla. Por tanto las tres masas marginales de esas letras están a razón entre $L^{-2}$ y $L^2$. Vamos a escoger una única escala que conserve masa. Para cada letra $x$ de masa positiva sea $J_x$ el intervalo $[\mu_x(x)/L^2,L^2\mu_x(x)]$. Si las letras $y$ con $\mu_y(y)\in J_x$ tienen en total masa menor que $1/(10L)$, la contribución buena de ese $x$ es a lo sumo $\mu_x(x)/10$ por el primer punto. Se pierden a lo sumo $1/10$ en total. Las letras $x$ restantes ocupan un número acotado de intervalos
$$
                     2^{-h-1}<\mu_x(x)\le2^{-h},\qquad h\ge0 .
$$
En efecto, para cada intervalo ocupado las letras $y$ de masa en $[2^{-h-1}/L^2,L^2 2^{-h}]$ tienen masa conjunta al menos $1/(10L)$, y cada masa positiva de $y$ está en un número $O(1+\log L)$ de tales intervalos. Así algún $h$ concentra probabilidad buena al menos $a_K>0$ bajo $P$.

Pongamos $t=2^h$. Retenemos en cada alfabeto sólo las letras de masa en $[1/(2L^2t),L^2/t]$. Quedan a lo sumo $s=\lceil 2L^2t\rceil$ letras por parte. Además $t\to\infty$, pues cada terna buena de la escala elegida tiene probabilidad al menos $1/(4L^5t^2)$ bajo $P$. La restricción a esas letras da $H'$. Declaramos indefinida cada lectura que salga de las letras retenidas. También declaramos indefinidas $x$ e $y$ si falla alguna de sus dos cotas condicionales. Estos filtros son locales, pues se refieren a los argumentos de la lectura respectiva y a su salida. Bajo $P$ la probabilidad de acierto sigue siendo al menos $a_K$, y bajo $Q$ es entonces al menos $\exp(-(K+\log2)/a_K)$. Las cotas puntuales para (3) son a lo sumo $L^3/t=O_K(1/s)$. Se obtiene (5). $\square$

## Cuatro caras de una potencia arbitraria

Precisamos una barrera para ciertas aplicaciones directas de la eliminación de hipergrafos. Se permite que cada coordenada tenga un alfabeto finito arbitrario, por ejemplo una potencia finita de las filas, columnas o símbolos. Partimos de cuatro listas finitas de coordenadas $F_1,F_2,F_3,F_4$ con los solapamientos que se quieran. Sea $W$ la tupla que pertenece a las cuatro listas a la vez. A cada coordenada se le asigna una medida de referencia y $Q$ es el producto de todas ellas. Sean $P$ una ley conjunta y $x,x',y,y',z$ lecturas deterministas que sólo usan coordenadas de las intersecciones indicadas.

| Lectura | Intersección |
|---|---|
| $x$ | $F_1\cap F_3$ |
| $x'$ | $F_2\cap F_4$ |
| $y$ | $F_1\cap F_4$ |
| $y'$ | $F_2\cap F_3$ |
| $z$ | $F_1\cap F_2$ |

Suponemos que bajo $P$ siempre se tiene $x=x'$, $y=y'$ y $(x,y,z)\in H$. Así la cara 1 puede comprobar la primera terna, la 2 la segunda, y las caras 3 y 4 la ocupación de los dos cruces. Suponemos
$$
                D(P_{F_i}\Vert Q_{F_i})\le K\qquad(i=1,2,3,4).     \tag{7}
$$

**Corolario.** Si $H$ tiene todos los rectángulos completos arcoíris, para cada $\eta>0$ hay $C=C(K,\eta)$ y listas $L_w$ de a lo sumo $C$ celdas por valor de $W$ tales que
$$
                       P\big((x,y)\in L_W\big)\ge 1-\eta .
$$
De hecho la misma conclusión, con posible dependencia de la velocidad de convergencia, vale para cualquier sucesión de tablas en que $O(H')/s^5\to0$ uniformemente para las restricciones con a lo sumo $s$ filas, $s$ columnas y $s$ símbolos cuando $s\to\infty$. La condición arcoíris da esta última propiedad por [la cota de octaedros](../../../notes/octahedra.md), completando las tres partes a tamaño $s$ con índices sin uso.

**Demostración.** Supongamos primero $W$ constante. Agrupar las coordenadas según el conjunto exacto de caras en que aparecen. Sean $a,b,c$ las tuplas que aparecen en todas las caras salvo la 3, la 4 y la 2 respectivamente. Las monedas privadas de $x,y,z$ son las tuplas que aparecen sólo en las parejas de caras $13,14,12$, respectivamente. Las lecturas de la cara 1 tienen precisamente la forma (1), permitiendo que ignoren parte de sus entradas. Por (7) la divergencia respecto del producto de estas seis tuplas es a lo sumo $K$. Para acotar $I_P(x;b)$ usamos $x=x'$ y que $b$ y los argumentos de $x'$ son disjuntos y están todos en la cara 2. Se aplica (7) y procesamiento de datos. Para $I_P(x;c)$ se usa la cara 4 del mismo modo. Para $I_P(y;a)$ e $I_P(y;c)$ se sustituye $y$ por $y'$ y se usan las caras 2 y 3 respectivamente. Se obtiene (4).

Si hay una sucesión en que ni siquiera las $l\to\infty$ celdas más probables concentran probabilidad $1-\eta$, condicionamos $P$ a quedar fuera de ellas. Cada una de las divergencias de (7) queda acotada por $(K+\log2)/\eta$, pues al añadir el indicador de ese suceso el coste medio adicional en divergencia es a lo sumo $\log2$ si se usa como referencia el indicador con su marginal independiente. La mayor masa de celda de la nueva ley es a lo sumo $1/(l\eta)$. El teorema 2 fuerza (5), una contradicción. La lista se puede por tanto escoger con tamaño uniforme.

Finalmente, si $W$ varía, condicionamos en $W=w$ y omitimos esas coordenadas de todas las caras. Las cuatro divergencias condicionales suman en promedio a lo sumo $4K$ respecto de los productos en las coordenadas restantes. Salvo un conjunto de masa $\eta/2$, las cuatro están acotadas por $8K/\eta$. Se aplica el caso anterior con tolerancia $\eta/2$ en cada valor restante de $w$. $\square$

La barrera exige que cada lectura compartida sea la misma función en las caras correspondientes. No se aplica a una prueba en que distintas lecturas sólo se acoplen mediante otras condiciones, o en que se fuerce alguna infracción entre muchas sin asignar de antemano estas cuatro caras. Tampoco proporciona por sí sola las lecturas (1) en una tabla densa cualquiera.

## Comprobaciones finitas

El [verificador](verifica_lecturas.py) compara el recuento directo por parejas de rectángulos con el de vértices fijados en las 530 restricciones de tablas de suma de órdenes hasta tres. También usa órdenes de cuatro a siete con algunas alteraciones de las ternas. Para seis sistemas de lecturas, dos de ellos con monedas privadas, calcula exactamente la probabilidad en el cubo, compara con la octava potencia del acierto y verifica el coste de cada asignación. La [salida](verifica_lecturas.out) se reproduce con `python3 -B verifica_lecturas.py` en este directorio. La [versión de entropía](entropia_triangular.md) permite usar potencias con pérdida de información.
