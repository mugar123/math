# Retorno por tipos de las marcas

28 de diciembre de 2026. Argumento candidato para el problema 810. Esta variante de [la normalización del retorno de fases](../../../notes/phase-return.md) permite alfabetos finitos arbitrarios y evita una hipótesis de ortogonalidad entre las frecuencias de las diagonales. No presupone que los colores tengan el mismo tamaño. El punto pendiente es construir particiones adecuadas para una tabla general.

## Enunciado

Sean $X,Y$ de tamaño $n$, $z$ con una ley finita, $p_z:X\to Y$ inyecciones parciales y $D_z$ subconjuntos de sus dominios. Una marca es $(x,p_z x)$ para $x\in D_z$. Supongamos
$$
     \mathbb E_z |D_z|/n\ge\delta>0,\qquad
     \Pr_z[x\in D_z,\ p_z x=y]\le C/n                            \tag{1}
$$
en toda posición $(x,y)$, con $C\ge1$. Las funciones en las celdas tendrán la medida uniforme. Usamos $A$ para una máscara binaria igual a uno en todas las marcas. Para $0\le W\le1$ escribimos
$$
     \Lambda(W)=\mathbb E_{z,x,u} 1_{x,u\in D_z}W(x,p_z u)W(u,p_z x).
$$
Sólo cuentan los términos definidos. Una tabla propia de $O(n)$ colores con densidad positiva y con todos los rectángulos completos arcoíris cumple (1) y $\Lambda(A)\le1/n$ tomando $z$ uniforme, $D_z$ las filas del color y $A$ el soporte.

Consideramos una sucesión de tales datos, sin exigir la cota para $\Lambda(A)$. Una partición finita del tablero se representa por una letra $H(x,y)$. Su número de letras será acotado al crecer $n$. Se permite cambiar los datos de las particiones con $n$.

**Condición de retorno.** Se admiten una segunda letra $h(x,y)$ que refina $H$, un tipo $d_z(x)$ para cada marca, ambos con alfabetos acotados, y un recorte $D'_z\subseteq D_z$ de masa $\mathbb E_z |D'_z|/n\ge3\delta/4$. Se pide que para $x,u\in D'_z$ del mismo tipo se cumpla
$$
     h(u,p_z x)=h(x,p_z x)
           \quad\Longleftrightarrow\quad h(x,p_z u)=h(u,p_z u)         \tag{2}
$$
salvo un conjunto de ternas de medida $o(1)$ en $(z,x,u)$. En particular sirve cualquier sistema en que el retorno de una letra en el primer cruce y el acuerdo de los tipos obligan al retorno de la misma letra en el cruce inverso.

**Teorema.** Hay $\eta=\eta(C,\delta)>0$ independiente del tamaño de los tres alfabetos, con esta propiedad. Si $H$ cumple la condición de retorno, $P=\mathbb E[A\mid H]$ y $\|W-P\|_1\le\eta$, entonces
$$
                       \liminf_n \Lambda(W)>0.                     \tag{3}
$$
El límite inferior positivo puede depender de la sucesión y de las particiones. La misma conclusión vale si $P$ es cualquier función de $H$ en $[0,1]$ y
$$
   \mathbb E_z n^{-1}\sum_{x\in D_z}1_{P(x,p_zx)<\kappa}\le\delta/8,
             \qquad \kappa=\delta/(8C).
$$
Para el promedio condicional esto se sigue de (1) y de $\mathbb E A1_{P<\kappa}\le\kappa$.

En particular, si una familia de particiones de retorno admite aproximar $A$ mismo con dicho error, no hay tablas arcoíris densas en ella. Más generalmente basta encontrar $W$ a esa distancia de $P$ tal que $\Lambda(W)=\Lambda(A)+o(1)$. Esta última variante permite que las particiones describan sólo la parte estructurada de la máscara.

## Primera partición de las filas

Supondremos por contradicción que $\Lambda(W)\to0$ en una subsucesión. Usamos la norma de corte de una función de dos variables con las medidas propias de estos datos, con multiplicadores reales de valor absoluto a lo sumo uno.

Necesitaremos el siguiente hecho de aproximación. Si $g_t$ son un número acotado de indicadores de letras sobre dos variables $x,y$, se pueden construir particiones encajadas $\mathcal I_j$ de la primera variable, con tamaños acotados para cada $j$, tales que los promedios $g_{j,t}=\mathbb E[g_t\mid\mathcal I_j(x),y]$ tienen $\|g_t-g_{j,t}\|_\square\le 1/j$. En efecto se refina por el signo de un multiplicador extremo en un test de corte fallido. El otro multiplicador depende de $y$ y se conserva entero. La energía de la proyección aumenta más de $1/j^2$ por Cauchy. La suma de energías sobre las letras vale a lo sumo uno.

Pasando a una subsucesión las energías para cada nivel tienen límites. Pasando a índices $j(n)\to\infty$ bastante despacio las energías en esos niveles tienden a los supremos de los respectivos límites. Por ortogonalidad de las proyecciones, escribiendo $g_t^*=g_{j(n),t}$, se tiene
$$
     \|g_t-g_t^*\|_\square=o(1),\qquad
     \lim_{j\to\infty}\limsup_n\sum_t\|g_t^*-g_{j,t}\|_1=0.        \tag{4}
$$
Para cualquier partición $\mathcal I$ de tamaño acotado que refine $\mathcal I_j$ se tiene además
$$
 \sum_t \|\mathbb E[g_t\mid\mathcal I(x),y]-g_{j,t}\|_1
             \le \sum_t\|g_t^*-g_{j,t}\|_1+o(1).                   \tag{5}
$$
En efecto la esperanza condicional aplicada al residuo $g_t-g_t^*$ tiene norma $L^1$ a lo sumo $|\mathcal I|$ veces la norma de corte, tomando en cada parte el signo de su media como multiplicador de $y$.

Sea $k$ una cota del número de letras de $h$ y sea $r_0$ una cota del número de tipos iniciales. Fijemos
$$
       a=\delta/(256 C k),\qquad r=r_0(1+\lceil1/a\rceil),\qquad
       b=\delta/(128r),\qquad \xi=\delta^2/1024.
$$
Aplicamos (4) a $h_t=1_{h=t}$ con la primera variable $x$. Elegimos una partición de la sucesión $\mathcal I_0$ suficientemente avanzada para que, escribiendo $p_{0,t}=\mathbb E[h_t\mid\mathcal I_0(x),y]$, se tenga para $n$ grande
$$
                    \sum_t\|h_t^*-p_{0,t}\|_1\le ab\xi/(4C).      \tag{6}
$$
Añadimos al tipo de una marca $(x,y)$ el intervalo de longitud $a$ que contiene $p_{0,h(x,y)}(x,y)$, con una regla fija en los extremos. La nueva letra de tipo, denotada otra vez $d_z(x)$, tiene a lo sumo $r$ valores. Se extiende arbitrariamente a todas las parejas $(x,z)$.

## Dos particiones de colores

Aplicamos (4) ahora a $d_s(x,z)=1_{d_z(x)=s}$, particionando la variable $z$. Escribimos $q_{j,s}(x,z)=\mathbb E[d_s\mid x,\mathcal Z_j(z)]$ y tomamos un nivel fijo $j$ con
$$
                     \sum_s \|q_s^*-q_{j,s}\|_1\le b\delta/512.
$$
Refinamos $\mathcal I_0$ a una partición $\mathcal I$ de las filas para que en cada parte $I$ las funciones $q_{j,s}(x,Z)$, para todos los tipos $s$ y todas las partes $Z$ de $\mathcal Z_j$, oscilen a lo sumo $b/2$. Basta registrar los intervalos de longitud $b/2$. La nueva partición tiene tamaño acotado. Sea $K$ una cota de dicho tamaño, $s_I=|I|/n$ y $s_*=\delta/(32K)$. Definimos
$$
       p_{I,t}(y)=|I|^{-1}\sum_{x\in I}h_t(x,y),\qquad
       r_{IZs}=|I|^{-1}\sum_{x\in I}q_{j,s}(x,Z).
$$
Sólo se usan partes de masa positiva. Por (5) y (6), si $p_t(x,y)=p_{I(x),t}(y)$, para $n$ grande se tiene
$$
    \sum_t\|p_t-p_{0,t}\|_1\le ab\xi/(2C),\qquad
    \sum_t\|h_t^*-p_t\|_1\le ab\xi/C.                            \tag{7}
$$

Finalmente tomamos un nivel **fijo** $j'\ge j$, después de conocer $K$, con
$$
             \sum_s\|q_s^*-q_{j',s}\|_1
                 \le\min(b\delta/512,\ ab s_*\xi).               \tag{8}
$$
Usaremos $q_{j',s}$ para descartar marcas y $q_s^*$ sólo dentro de una estimación de error. Esta distinción permite aplicar la norma de corte usando un número fijo de partes.

En cada $D'_z$ conservamos las marcas con $y=p_z x$, $I=I(x)$, $Z=\mathcal Z_j(z)$, $s=d_z(x)$, $t=h(x,y)$ que cumplan
$$
\begin{split}
 &P(x,y)\ge\kappa,\qquad s_I\ge s_*,\qquad p_{0,t}(x,y)\ge 2a,\qquad
        |p_{I,t}(y)-p_{0,t}(x,y)|\le a,\\
 & r_{IZs}\ge b,\qquad |q_{j',s}(x,z)-q_{j,s}(x,Z)|\le b/2 .
\end{split}
$$
Los costes son respectivamente a lo sumo $\delta/8$, $\delta/32$, $2Cka$, $b\xi/2$, $rb$ y $\delta/128$. Para la tercera condición se cuenta por columna y bloque inicial usando (1). Para la cuarta se usa (7) y la dispersión de marcas. Para las dos últimas se usan la media de $d_s$ en $I\times Z$ y (8) junto con la elección de $j$. Por tanto quedan conjuntos $M_z$ de masa al menos $\delta/2$.

## Un peso dirigido

Para una pareja ordenada $x,u\in M_z$ del mismo bloque $I$ y tipo $s$, con $y=p_z x$, $t=h(x,y)$, damos el peso
$$
                w_z(x,u)=
            \frac{h_t(u,y)}{s_I\,r_{IZs}\,p_{I,t}(y)}.             \tag{9}
$$
En las demás parejas el peso es cero. Está acotado por $1/(s_*ab)$. Por (2), salvo coste ponderado $o(1)$, el peso positivo obliga a que los dos cruces queden en las letras $H$ de las marcas de sus columnas. Además, $w_z(x,u)\le4w_z(u,x)$ fuera de las mismas excepciones. En efecto las frecuencias $p_{I,t}$ de las dos marcas, evaluadas en sus letras y columnas respectivas, son ambas al menos $a$ y difieren en a lo sumo $3a$ por la letra adicional del tipo.

La masa total del peso es al menos $\delta^2/4-\xi-o(1)$. Para verlo se sustituye $h_t(u,y)$ por $p_{I,t}(y)$. La sustitución por $h_t^*(u,y)$ cuesta $o(1)$, pues para cada $z,I,s,t$ se cambia $x$ por $y=p_z x$ y se aplica la cota de corte con un factor en $u$ y otro en $y$. Pasar después de $h_t^*$ a $p_t$ cuesta a lo sumo
$$
             \frac C{ab}\sum_t\|h_t^*-p_t\|_1\le \xi.
$$
En efecto, para cada $u,y$ del bloque correspondiente sólo se suma sobre $(z,x)$ con $x\in I$, $y=p_z x$ y $x$ marcado. Por (1) su masa en $z$ sumada sobre $x$ es a lo sumo $Cs_I$, que cancela el denominador $s_I$. Una vez cancelado $p_{I,t}$, escribiendo $M_{z,I,s}$ para las marcas conservadas de esa clase y tipo, la masa queda
$$
    \mathbb E_z\sum_{I,s}\frac{(|M_{z,I,s}|/n)^2}{s_I r_{IZs}}
       \ge (\mathbb E_z|M_z|/n)^2
$$
por Cauchy y $\sum_{I,s}s_I r_{IZs}=1$. Se omiten los denominadores cero, para los que no queda ninguna marca.

## Control de los dos cruces

Para cualquier $U\subseteq X\times Y$ se tiene
$$
     \mathbb E_{z,x,u} w_z(x,u)1_U(u,p_z x)
                      \le 2C\,|U|/n^2+\xi+o(1).                   \tag{10}
$$
Cambiemos $x$ por $y=p_z x$. Para cada $y,z$ el $x$ posible queda determinado. Mantenemos todas las condiciones sobre $x$. Para $u$ conservamos sólo su pertenencia a $I$, su tipo $s$ y la condición $|q_{j',s}(u,z)-q_{j,s}(u,Z)|\le b/2$.

Sustituimos ahora $d_s(u,z)$ por $q_s^*(u,z)$. El coste es $o(1)$, pues para cada $y,I,s,t$ y cada parte de $\mathcal Z_{j'}$ las demás ponderaciones son un factor de $u$ por otro de $z$, ambos acotados. La condición de cercanía de las dos medias se ha mantenido y en esa parte depende sólo de $u$. Sustituir después $q_s^*$ por $q_{j',s}$ cuesta a lo sumo $\xi$ por (8), usando para cada $y$ que el peso sin el indicador de tipo es a lo sumo $1/(s_*ab)$. La cercanía y la oscilación de las medias gruesas dan $q_{j',s}(u,z)\le r_{IZs}+b\le2r_{IZs}$.

Queda acotado el peso a $u,y$ fijos por
$$
        \frac{2C}{n s_I}\sum_{x\in I}
        \frac{1_{h(x,y)=h(u,y)}}{p_{I,h(x,y)}(y)}=2C .
$$
En efecto ya se puede sumar sobre todas las marcas de la columna $y$ usando (1). La igualdad sigue por la definición de la frecuencia, que para $h(u,y)$ es positiva. Esto prueba (10). Para el cruce inverso vale cuatro veces la cota de (10), salvo $o(1)$, por la comparación de los dos pesos.

Tomemos $U=\{P\ge\kappa,\ W<\kappa/2\}$. Su densidad es a lo sumo $2\eta/\kappa$. Escogemos $\eta>0$ con $20C\eta/\kappa\le\delta^2/16$. El coste de perder parejas con uno de los dos cruces en $U$ es a lo sumo $\delta^2/16+5\xi+o(1)$. Por tanto queda una masa acotada inferiormente de parejas con los dos valores de $W$ al menos $\kappa/2$. La cota puntual del peso contradice $\Lambda(W)\to0$ y termina la demostración.

## Un ejemplo de la condición de retorno

Para cada $z$ y cada fila marcada $u$ supongamos que se puede renombrar el alfabeto finito de $h$ mediante una permutación $\pi_{z,u}$, de modo que
$$
     J_z(x,u)=\pi_{z,u}(h(x,p_z u)),\qquad
     J_z(x,u)=\lambda_z(J_z(u,x))
$$
en las parejas marcadas, con $\lambda_z$ una involución del alfabeto. Entonces sirve el tipo $d_z(u)=J_z(u,u)$. En efecto los valores diagonales son fijos por $\lambda_z$. Un retorno en una columna equivale a que el valor de $J_z$ sea el diagonal en esa columna, lo que fuerza lo mismo en la otra al coincidir los tipos. También se permiten excepciones de medida $o(1)$ en las parejas si la condición de punto fijo de las diagonales se mantiene en las marcas retenidas. La ley de permutaciones de las letras puede variar arbitrariamente con las incidencias, sin homogeneidad algebraica ni hipótesis de que las letras aparezcan con frecuencias similares.

## Variante y comprobación

La [versión métrica](retorno_metrico.md) permite reemplazar la equivalencia de dos retornos exactos por la proximidad de dos distancias en un espacio fijo. Su [verificador común](verifica_retorno.py) se ejecuta con `python3 -B verifica_retorno.py`. En el caso del núcleo de igualdad comprueba con aritmética racional que la masa entrante después de sustituir un indicador de tipo por su frecuencia vale uno en los ejemplos cíclicos completos, incluso con frecuencias no uniformes de las letras de cada columna. Véase [la salida](verifica_retorno.out).
