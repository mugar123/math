# Covarianza a lo largo de etiquetas de grupo y octaedros traspuestos

27 de diciembre de 2026. Argumento de obstrucción para 810. No se suponen prefijos en los apartados 1 a 4. En el último apartado se obtiene un criterio alternativo para la [iteración del equipo](../../../notes/block-iteration.md). La descomposición que pide ese criterio no se ha deducido de las solas hipótesis de 810.

## 1. Colisiones en los emparejamientos de vecinos

Sea $D$ una tabla parcial propia de orden $n$, con $m\le Cn$ colores. Para el color $z$ escribimos $p_z$ para la biyección parcial de filas en columnas y $M_z$ para su matriz, con $M_z(x,p_zx)=1$ en el dominio. Los gráficos son disjuntos. Su operador de cruces y su vecindad, incluidos los bucles, son

$$
 T_D W=\frac1n\sum_{z=1}^m M_z W^\top M_z,\qquad
 N_D(x,y)=\{(p_z^{-1}y,p_zx): x\in\operatorname{dom}p_z,\ y\in\operatorname{im}p_z\}.
$$

Las entradas de $T_D$ en la base de las $n^2$ posiciones valen $1/n$ en las vecindades y cero fuera. Es una contracción autoadjunta porque cada vecindad es un emparejamiento parcial y el grafo es simétrico. Para una etiqueta auxiliar $\ell$ de todas las posiciones, de valores arbitrarios, pongamos

$$
 N_{h,t}=|\{k\in N_D(h):\ell(k)=t\}|,\qquad
 \Xi(D,\ell)=\frac1{n^4}\sum_h\sum_t N_{h,t}^2.
$$

**Proposición.** Si todos los rectángulos completos de $D$ son arcoíris, entonces $\Xi(D,\ell)=o(1)$ uniformemente para todas las etiquetas

$$
                \ell(u,v)=r(u)c(v)
$$

con valores en un grupo arbitrario y tales que **una sola** de las dos funciones $r,c$ tiene fibras de tamaño acotado por una constante fija $B$. El grupo puede variar con $n$. Equivalentemente, $\sum_h\max_t N_{h,t}=o(n^3)$, por Cauchy–Schwarz y $\sum_tN_{h,t}\le n$.

**Prueba.** Por trasposición del tablero e inversión de la etiqueta, podemos suponer que $c$ tiene las fibras acotadas. En caso contrario a la conclusión habría $\Omega(n^4)$ elecciones de $x,y,z,w$ que contribuyen a una colisión. Es decir, las cuatro celdas que definen los dos vecinos están activas y

$$
 c(p_z x)c(p_w x)^{-1}=r(p_z^{-1}y)^{-1}r(p_w^{-1}y).       \tag{1}
$$

Hay un $w$ fijo y $\Omega(n)$ valores distintos de $z$ para los que hay $\Omega(n^2)$ parejas $x,y$. Para cada uno de esos $z$ fijamos un $y$ con al menos $\gamma n$ opciones de $x$, para una misma constante $\gamma>0$. El miembro derecho da una etiqueta $t_z$ y así

$$
                c(p_zx)=t_z c(p_wx)
$$

para esas $x$. Cada valor de $t_z$ aparece para a lo sumo $B/\gamma$ colores $z$, pues fijada $x$ sólo hay $B$ columnas posibles a la izquierda y una celda admite un solo color. Retenemos un color por valor, conservando $\Omega(n^2)$ celdas $(x,p_zx)$.

La función $x\mapsto c(p_wx)$ sobre las filas usadas y la función $c$ sobre las columnas tienen fibras de tamaño a lo sumo $B$. Escogiendo un representante uniforme independiente en cada fibra de cada lado se conservan en esperanza al menos $1/B^2$ de las celdas retenidas. Existe así una subtabla de densidad positiva donde las etiquetas de filas $a_x=c(p_w x)^{-1}$ y de columnas $b_v=c(v)$ son inyectivas y cada color tiene por etiqueta inyectiva $t_z=b_v a_x$. El [teorema de Davis y Codex sobre productos en grupos arbitrarios](https://github.com/1337isnot1337/solved-conjectures/blob/cec7d68be58efa8ac2991f955173f16606833b22/research/erdos-burr-graham-sos-rainbow-four-cycle/ARBITRARY-GROUPS.md) da el rectángulo prohibido, intercambiando los ejes. Este último paso es un resultado previo. La reducción a productos sólo usa la igualdad (1) en una fracción positiva de las elecciones. $\square$

## 2. Etiquetas sin ley de grupo

Escribamos $O(\ell)$ para el número de parejas ordenadas de rectángulos, permitiendo repeticiones de filas y columnas, con la misma matriz de cuatro etiquetas, punto por punto. Se tiene

$$
              O(\ell)=o(n^5)\quad\Longrightarrow\quad \Xi(D,\ell)=o(1)    \tag{2}
$$

para cualquier $D$ como arriba, incluso sin la hipótesis arcoíris. Esto es útil, por ejemplo, para tablas latinas auxiliares con pocos octaedros en el sentido de [Gowers y Long, definición 1.7](https://arxiv.org/abs/1904.08732).

**Prueba.** Si $\Xi$ se mantiene positivo se fija $w$ como en la prueba anterior. Se completa $p_w$ a una biyección y se reetiquetan las columnas por esa biyección, tanto en $D$ como en $\ell$. Escribimos $P_z$ para la nueva biyección parcial de $z$ y seguimos llamando $\ell$ a la etiqueta. Para $\Omega(n)$ valores de $z$ hay $\Omega(n^2)$ parejas $u,x$ en el dominio de $P_z$ con

$$
                 \ell(u,P_zx)=\ell(P_zu,x).                      \tag{3}
$$

En efecto, para cada colisión inicial se toma $u=p_z^{-1}y$ y ahora la columna antigua $y$ se llama $P_z u$. Para $z$ fijo, la relación (3), entre $u$ y $x$, contiene $\Omega(n^4)$ cuádruplas $(u,u',x,x')$ con las cuatro parejas presentes por dos aplicaciones de Cauchy–Schwarz. Esto da dos rectángulos con las mismas etiquetas, de filas $(u,u')$, columnas $(P_z x,P_z x')$, y de filas $(P_z u,P_z u')$, columnas $(x,x')$. Se recupera $z$ de $u,P_z u$ por la unicidad del color, y también se recuperan los otros índices. Por tanto se cuentan $\Omega(n^5)$ parejas distintas. $\square$

## 3. La cuarta traza cuenta una variante más restrictiva

Sea $R_D(a,b,c,d)=\operatorname{tr}(M_a M_b^\top M_c M_d^\top)$. Cuenta los rectángulos de $D$ con matriz de colores

$$
                   \begin{pmatrix}a&d\\b&c\end{pmatrix}.
$$

Multiplicando los operadores y usando que la traza de $W\mapsto P W Q$ es $\operatorname{tr}(P)\operatorname{tr}(Q)$ resulta

$$
       n^4\operatorname{tr}(T_D^4)
      =\sum_{a,b,c,d} R_D(a,b,c,d)R_D(a,d,c,b)
      \le \sum_{a,b,c,d}R_D(a,b,c,d)^2.                           \tag{4}
$$

La primera suma exige en la segunda copia la matriz **traspuesta** de la primera. El último miembro es el número ordinario de octaedros. Por ejemplo, si $D(x,y)=xy$ en un grupo finito de orden $n$, la traza cuarta es el número de clases de conjugación. En efecto $R_D(a,b,c,d)$ vale $n$ cuando $c=b a^{-1}d$ y cero en otro caso. Para que las dos copias contribuyan hacen falta y bastan dos elementos $a^{-1}b,a^{-1}d$ que conmuten. El número de parejas que conmutan es la suma sobre $g$ de los tamaños de sus centralizadores, igual a $n$ veces el número de clases. De ahí sale la identidad al sumar también sobre $a$ y dividir por $n^4$.

Para cualquier etiqueta $\ell$ con fibras de tamaño a lo sumo $Bn$ sobre las $n^2$ posiciones, la matriz $Q(k,l)=1_{\ell(k)=\ell(l)}$ satisface $\operatorname{tr}(Q^2)\le Bn^3$. Por Cauchy–Schwarz,

$$
 \Xi(D,\ell)^2=\left(n^{-2}\operatorname{tr}(T_D^2 Q)\right)^2
      \le \frac{B}{n}\operatorname{tr}(T_D^4).                     \tag{5}
$$

En particular, una correlación de este tipo que sobreviva exige a la vez muchos octaedros auxiliares y muchos octaedros traspuestos en la tabla de partida. Ambos conteos pueden alcanzar orden $n^5$ en tablas completas de grupos abelianos sin selección.

## 4. Sustitución de la igualdad por una relación dispersa

Si $J$ es una relación simétrica de grado máximo $b$ entre etiquetas, contando los bucles una vez, entonces

$$
 \frac1{n^4}\sum_h\sum_{k,l\in N_D(h)}1_{(\ell(k),\ell(l))\in J}
 \le b\,\Xi(D,\ell),
$$

pues $2N_{h,t}N_{h,t'}\le N_{h,t}^2+N_{h,t'}^2$. Así la conclusión $o(1)$ de los apartados 1 y 2 admite una unión finita de relaciones de grado acotado en sus respectivas etiquetas, con constantes uniformes. También admite coeficientes acotados de cualquier signo sobre esa unión.

## 5. Aplicación a la iteración de bloques

Este apartado utiliza las leyes y la notación de la [iteración de bloques](../../../notes/block-iteration.md). Sus hipótesis sobre la jerarquía se mantienen. Se puede sustituir la hipótesis sobre los rangos de los $L_D=T_D$ por la siguiente condición sobre las leyes de tipos utilizadas en los acoplamientos. Sólo se necesita su marginal activa.

Para cada precisión $\epsilon>0$, cada componente $\mu$ del acoplamiento a tamaño $n$, y $U\sim\mu$, supóngase una descomposición de sus indicadores activos como vectores en $L^2([n]^2)$ con medida uniforme,

$$
                 f_U=a_U+b_U+e_U.
$$

Se exige que $a_U$ tenga norma a lo sumo $C_\epsilon$ y pertenezca a un espacio de dimensión a lo sumo $C_\epsilon$ fijo en la componente. Se exige $\mathbb E_U\|e_U\|_2^2\le\epsilon^2$. La covarianza de $b_U$ en posiciones, sin el factor de normalización $1/n^2$, se pide acotada en valor absoluto por $C_\epsilon$ en una unión de a lo sumo $C_\epsilon$ relaciones del apartado 4 y por $o(1)$ uniforme fuera de ella. Los parámetros del apartado 4 se acotan también en términos de $\epsilon$, con los límites de (2) uniformes cuando se usa ese caso. Los objetos pueden depender del tamaño y de la componente. Basta pedir estas propiedades fuera de componentes de probabilidad total $o(1)$.

**Conclusión condicional.** En esas circunstancias se obtiene la contradicción de la iteración aunque los operadores individuales tengan un número creciente de modos grandes. En efecto, por los apartados anteriores, uniformemente en $D$ de la componente,

$$
 \mathbb E_U\|T_D(b_U-\mathbb E b_U)\|_2^2
    =\frac1{n^4}\sum_h\sum_{k,l\in N_D(h)}\operatorname{Cov}(b_U(k),b_U(l))
    =o(1).
$$

Partimos la bola de los $a_U$ en clases de diámetro $\epsilon$ en esa norma. Su número está acotado en términos de $\epsilon$, sin dependencia del tamaño. Sorteamos $D\sim\mu$ y, en el acoplamiento para $D$, condicionamos $U$ a la misma clase $C$ de $D$. El marginal de $U$ después de promediar en $D$ sigue siendo $\mu$. Dado $D$, el marginal de $U$ es $\mu(\cdot\mid C)$. Sea $m_C$ la media condicional de $f_U$. La contribución cuadrática de $a_U$ a $T_D(f_U-m_C)$ es a lo sumo $\epsilon^2$. En la de $b_U$ se puede sustituir la media condicional por la no condicionada para una cota superior, y condicionar a $C$ cuesta un factor $1/\mu(C)$. Al promediar en $D$ se paga sólo el número de clases, constante para la precisión dada. La contribución de $e_U$ está acotada en media cuadrática por $\epsilon^2$ debido al marginal de $U$ y a la contracción de $T_D$. Por tanto

$$
              \mathbb E_{D,U}\|T_D(f_U-m_C)\|_2^2\le 6\epsilon^2+o(1).
$$

En componentes excepcionales se toma una sola clase y se usa la cota trivial de la varianza. Esta estimación sustituye (9) de la nota de iteración, allí donde se aplica Markov en promedio para obtener (8). Las clases de masa menor que una constante elegida después de fijar la precisión siguen siendo descartables en términos de su número. El resto de la comparación y de la ganancia en bloques menores no cambia.

La posibilidad más sencilla descartada es una ocupación aleatoria común a todas las posiciones de cada etiqueta latente $r(x)c(y)$, con sorteos independientes entre etiquetas y fibras acotadas en una coordenada. Las etiquetas latinas con pocos octaedros se descartan de la misma manera. En el caso general, ni la descomposición de la covarianza ni la jerarquía se han justificado. En particular, una etiqueta latina arbitraria rica en octaedros no está cubierta por los apartados 1 y 2.

## Comprobación finita

El programa [verifica_latentes.py](verifica_latentes.py) comprueba por conteos enteros las identidades de traza de (4) y (5) en 144 tablas parciales, y el ejemplo de clases de conjugación en los grupos simétricos de grados dos, tres y cuatro. Usa la semilla `810271231`. La [salida](verificacion_latentes.txt) se obtiene con `python3 -B verifica_latentes.py`. Estas comprobaciones no intervienen en los pasos asintóticos.
