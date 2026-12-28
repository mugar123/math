# Dispersión de celdas frente a un emparejamiento

28-XII-2026. Argumento candidato para 810. El [teorema de dispersión de colores](../orquestador/dispersion_colores.md) del orquestador impide que dos muestras independientes de una misma ley suficientemente dispersa eviten casi siempre los dos cruces. En esta versión una de las muestras puede proceder de un único color. La otra muestra no tiene que formar un emparejamiento ni evitar conflictos consigo misma.

## Enunciado

Sea $A$ una matriz binaria de orden $n$. Sean $(Q,R)$ matrices aleatorias no negativas, apoyadas en los unos de $A$. Las dos matrices pueden estar correlacionadas. Supóngase para una constante $C\ge1$ que

$$
 \mathbb E Q(x,y),\ \mathbb E R(x,y)\le C/n^2,\qquad
 \sum_y Q(x,y),\ \sum_y R(x,y),\ \sum_y R(y,x)\le C/n           \tag{1}
$$

para todos los índices, las tres últimas cotas en cada realización. Sean $q_x,r_x$ sus sumas por filas. Para $L>0$ fijo,

$$
 \mathbb E\operatorname{tr}(Q A^{\mathsf T}R A^{\mathsf T})=o(1)
      \quad\Longrightarrow\quad
 \mathbb E\left[1_{n\|Q\|_{S_4}\le L}
                     \sum_x\min(q_x,r_x)\right]=o(1).             \tag{2}
$$

La norma de Schatten está sin normalizar. La traza suma los productos $Q(x,y)R(u,v)A(x,v)A(u,y)$, incluyendo las coincidencias de fila o de columna.

## Prueba

De fallar (2), pasar a una subsucesión y poner $Q=R=0$ cuando $n\|Q\|_{S_4}>L$. Recortar la masa en cada fila de ambas matrices a la menor de las dos sumas, escalando la fila si se necesita. Esto conserva las cotas, incluida la de Schatten cuatro porque se multiplica a la izquierda por una contracción diagonal. La traza con $A$ no aumenta. Podemos pues suponer $q_x=r_x$ y $\mathbb E \sum q_x\ge\delta>0$.

Usamos las particiones de filas del [argumento de dispersión](../orquestador/dispersion_colores.md). Sea $P$ la media de $A$ en una partición con a lo sumo $k$ clases de filas, por separado en cada columna. Escribamos $s_I=|I|/n$. Son grandes las clases con $s_I\ge \eta/k$, donde $\eta=\delta/(4C)$. Para una matriz $F$ con valores en $[0,1]$ definamos

$$
   T(F)=\mathbb E\sum_{I\text{ grande}}\frac1{s_I}
          \sum_{x,u\in I}\sum_{y,v}
                    Q(x,y)R(u,v)F(x,v)F(u,y).
$$

### Cota inferior en la partición

Para $I$ grande sea $m_I=\sum_{x\in I}q_x$ y

$$
       a_I=\sum_{x\in I,y} Q(x,y)1_{P(x,y)\ge\tau},\qquad
       b_I=\sum_{x\in I,y} R(x,y)1_{P(x,y)\ge\tau},
                \qquad \tau=\delta/(8C).
$$

Las clases pequeñas pesan a lo sumo $\delta/4$. La masa esperada en las posiciones con $P<\tau$ es a lo sumo $C\tau$ en cada matriz, por (1) y porque hay a lo sumo $\tau n^2$ unos de $A$ allí. Así,

$$
       \mathbb E\sum_{I\text{ grande}}\min(a_I,b_I)\ge\delta/2,
$$

usando $\min(a_I,b_I)\ge m_I-(m_I-a_I)-(m_I-b_I)$. Como $P$ no cambia al intercambiar dos filas de $I$, Cauchy y Jensen dan

$$
        T(P)\ge\tau^2 \mathbb E\sum_{I\text{ grande}}
                     \frac{a_I b_I}{s_I}\ge\tau^2\delta^2/4=:c.     \tag{3}
$$

Además con $\|D\|_1=n^{-2}\sum|D(x,y)|$,

$$
                   |T(F)-T(G)|\le2C^2\|F-G\|_1.                 \tag{4}
$$

Por ejemplo para el factor $(x,v)$ en una clase $I$ el coeficiente de su cambio en valor absoluto es a lo sumo $C/(ns_I)$ veces $\sum_{u\in I}\mathbb E R(u,v)\le s_I C/n$, y se procede igual para el segundo factor.

### Uso de una única norma de Schatten cuatro

Sea $P'$ la media sobre una partición más fina con $\|D\|_{\rm op}\le\epsilon n$ para $D=A-P'$. Entonces $\|D\|_{S_4}\le\sqrt\epsilon n$, pues $\|D\|_F\le n$. Se cumple $\|R\|_{\rm op}\le C/n$ por las cotas de filas y columnas. Para las dos sustituciones en la traza sin pesos,

$$
 \begin{aligned}
  |\operatorname{tr}(Q D^{\mathsf T} R A^{\mathsf T})|
      &\le \|Q D^{\mathsf T}\|_F\|R A^{\mathsf T}\|_F
          \le LC\sqrt\epsilon,\\
  |\operatorname{tr}(Q P'^{\mathsf T} R D^{\mathsf T})|
      &\le \|D^{\mathsf T} Q\|_F\|P'^{\mathsf T}R\|_F
          \le LC\sqrt\epsilon .
 \end{aligned}
$$

Usamos $\|UV\|_F\le\|U\|_{S_4}\|V\|_{S_4}$, que se sigue de Cauchy en la traza. La posibilidad de agrupar ambos errores con $Q$ permite que $R$ sea un único emparejamiento con peso $1/n$ por celda. Por no negatividad podemos quitar el peso en $T(P')$ pagando $k/\eta$, con lo que

$$
      T(P')\le\frac{k}{\eta}
         \left(\mathbb E\operatorname{tr}(Q A^{\mathsf T} R A^{\mathsf T})
                         +2LC\sqrt\epsilon\right).               \tag{5}
$$

Empezando con una sola clase, para cada cota $k$ se fija $\epsilon$ de modo que $(2k/\eta)LC\sqrt\epsilon\le c/4$. Se pasa a una partición más fina con el control de operador anterior y con número de clases acotado en función de $k,\epsilon$, mediante el incremento de energía detallado en [dispersión de colores](../orquestador/dispersion_colores.md). Repetir un número suficientemente grande pero fijo de veces. Las diferencias entre medias consecutivas son ortogonales dos a dos en Frobenius y la suma de sus normas de Frobenius al cuadrado es a lo sumo $n^2$. Por tanto se obtienen dos niveles consecutivos $P,P'$ con $2C^2\|P-P'\|_1\le c/4$. Las desigualdades (3) y (4) dan $T(P')\ge3c/4$, pero (5) da $T(P')\le c/4+o(1)$ porque todas las cotas para $k$ son fijas. Esto prueba (2). $\square$

## Conflictos con un color en filas cubiertas

Sea $A$ el soporte de una tabla propia de orden $n$ con a lo sumo $C_0 n$ colores. Para cada color $z$ sea $M_z$ su matriz de permutación parcial, con $p_z$ la aplicación de sus filas $X_z$ a las columnas. Para una celda $e=(x,y)$ sea

$$
       d_z(e)=(A M_z^{\mathsf T} A)(x,y)
              =\sum_{u\in X_z} A(x,p_z u)A(u,y).
$$

Para cada sucesión $\tau_n\ge0$ con $\tau_n\to0$ se cumple

$$
        \sum_z \#\{(x,y):x\in X_z,\ A(x,y)=1,\ d_z(x,y)\le\tau_n n\}
                            =o(n^3).                              \tag{6}
$$

No se requiere la condición arcoíris. Se puede sustituir la cobertura de fila por la de columna, usando la tabla traspuesta.

Para demostrarlo se completa la paleta con colores vacíos hasta $m\ge n$ y $m\le (C_0+1)n$. Tomar $z$ uniforme, $R=M_z/n$ y $Q$ igual al indicador de las posiciones contadas en el sumando de (6) dividido por $n^2$. Las condiciones (1) se cumplen con $C=1$, pues cada posición tiene un solo color y $Q$ está acotada puntualmente por $1/n^2$. Se tiene $n\|Q\|_{S_4}\le n\|Q\|_F\le1$, $q_x\le r_x$ y la traza es a lo sumo $\tau_n$. Entonces (2) da (6).

## Recuento de rectángulos de alternativas

Supongamos ahora que para cada color se escogen posiciones $B_z$ dentro del conjunto contado en (6). Sean $k=k_n\ge1$ y $D$ fijo. Supongamos que en cada $B_z$ hay a lo sumo $Dk$ posiciones por fila y que cada posición pertenece a lo sumo a $Dk$ de los $B_z$. Denotando por $C_4(B)$ el número de rectángulos ordenados enteramente contenidos en $B$, con repeticiones de filas o columnas permitidas, (2) aplicado con $L^{1/4}$ da para todo $L>0$ fijo

$$
        \sum_{z:\ C_4(B_z)\le Lk^4}|B_z|=o(kn^2).               \tag{7}
$$

Basta elegir $Q=1_{B_z}/(kn)$ y el mismo $R$ de antes. Ahora $\min(q_x,r_x)\ge q_x/\max(D,1)$, la traza es a lo sumo $D\tau_n$ y $n^4\|Q\|_{S_4}^4=C_4(B_z)/k^4$.

Cuando la tabla es arcoíris, $d_z(e)=1$ para cada marca del propio color $z$, pero la traza de (2) para ese solo color es pequeña precisamente porque sus posiciones forman un único emparejamiento compatible. En general no se ha construido una familia $B_z$ que contradiga (7). Para $k=o(\sqrt n)$ y $|B_z|$ comparable con $kn$, sólo los rectángulos con fila repetida ya aportan $\Omega(nk^2)$, por lo que tampoco cabe esperar $C_4(B_z)=O(k^4)$ en esa escala.

## Verificación complementaria

El [verificador](verifica_mixta.py) usa aritmética entera para las dos sustituciones distintas en la traza, las cotas por Frobenius y Schatten y la desigualdad por clases antes de tomar esperanzas en (3). También verifica el recuento de conflictos y de rectángulos sobre la tabla cíclica de [orden siete](../../../notes/operator.md) y sobre una restricción de una tabla de suma de orden nueve. La [salida](verifica_mixta.txt) se obtiene con `python3 -B verifica_mixta.py` en este directorio. La semilla es 8102901.
