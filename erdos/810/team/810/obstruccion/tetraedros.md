# Un criterio de eliminación por tetraedros y productos métricos con error constante

27 de diciembre de 2026. Argumento de trabajo para Erdős 810. El criterio combinatorio se aplica a tablas arbitrarias. Su aplicación a productos con error constante abarca el caso abeliano, sin hipótesis de dimensión ni de número de escalas. Falta deducir una condición del criterio, o alguna alternativa que fuerce el mismo resultado, en una tabla general.

## 1. Un test en cualquier tabla

Sea $T$ una tabla parcial propia de orden $n$ con a lo sumo $Kn$ colores. Se escribe $T(x,y)=a$ sólo para celdas ocupadas y $p_a(x)=y$ para la biyección parcial del color $a$. Supongamos que todo rectángulo completo es arcoíris. Dados mapas parciales arbitrarios $q,r$ de columnas en filas y $s$ de parejas de colores en colores, consideramos las identidades

$$
         p_b q p_a(x)=p_a r p_b(x)=p_{s(a,b)}(x).              \tag{1}
$$

Las composiciones se aplican de derecha a izquierda y se exige que todos los términos estén definidos. Ni $q,r$ ni $s$ han de ser inyectivos.

**Lema.** El número de ternas $(a,b,x)$ que cumplen (1) es $o_K(n^3)$, uniformemente en la tabla y los tres mapas.

**Prueba.** Se usa el lema de eliminación de tetraedros para hipergrafos de uniformidad tres. En cuatro partes $A,B,C,D$ ponemos dos copias de los colores y dos de las columnas. Cada solución de (1) da un tetraedro $(a,b,c,d)$ con $c=p_a(x)$ y $d=p_b(x)$. Escribimos $y=p_bq(c)=p_ar(d)$. Las cuatro caras cumplen las condiciones siguientes.

| Cara | Fila | Columna | Condición de la celda |
|---|---|---|---|
| $abc$ | $p_a^{-1}(c)$ | $p_b q(c)$ | activa de color $s(a,b)$ |
| $abd$ | $p_b^{-1}(d)$ | $p_a r(d)$ | activa de color $s(a,b)$ |
| $acd$ | $p_a^{-1}(c)$ | $p_a r(d)$ | activa |
| $bcd$ | $p_b^{-1}(d)$ | $p_b q(c)$ | activa |

En el tetraedro de una solución todas son la celda $(x,y)$. Las soluciones aportan tetraedros disjuntos por caras. Con $a,b,c$ se recupera $x$ y luego $d$. Con $a,b,d$ se recuperan $x,c$. Con $a,c,d$ se recupera $x$ y entonces $b=T(x,d)$. Con $b,c,d$ se recuperan $x$ y $a=T(x,c)$.

Tomamos como hiperaristas la unión de las caras aportadas por las soluciones. En cualquier tetraedro formado por ellas, las dos primeras filas de la tabla anterior dan celdas del mismo color y las otras dos los cruces activos. Por la propiedad arcoíris las dos primeras celdas tienen que coincidir, pues dos distintas con el mismo color difieren en ambas coordenadas. De aquí $p_a^{-1}(c)=p_b^{-1}(d)=x$ y $p_bq(c)=p_ar(d)=p_{s(a,b)}(x)$. El tetraedro procede de una solución. En particular hay a lo sumo $O_K(n^3)=o_K(n^4)$ tetraedros. Por eliminación pueden destruirse todos borrando $o_K(n^3)$ caras, pero los iniciales son disjuntos por caras. Esto da el lema. $\square$

Una referencia para la herramienta externa es [Gowers, Hypergraph regularity and the multidimensional Szemerédi theorem](https://doi.org/10.4007/annals.2007.166.897). Basta la versión cualitativa del lema de eliminación de $K_4^{(3)}$. Las partes pueden completarse con vértices aislados para igualar tamaños.

Una consecuencia directa es que para **cada** $q,r$, si $N_{abz}$ cuenta las filas en que $p_b q p_a(x)=p_a r p_b(x)=p_z(x)$, entonces

$$
               \sum_{a,b}\max_z N_{abz}=o_K(n^3),\qquad
               \sum_{a,b,z}N_{abz}^2=o_K(n^4).
$$

Para la primera desigualdad se toma el mejor $s$ por pareja. Para la segunda se usa $\sum_z N_{abz}\le n$ por unicidad del color.

## 2. Cobertura de sumas en una pareja regular

Sea $G$ un grupo métrico abeliano, escrito aditivamente, con distancia invariante por traslaciones. No se presupone que sea finito, localmente compacto ni de dimensión finita. Cada fila $x$ tiene una coordenada $X_x\in G$, cada columna $y$ una $Y_y\in G$ y cada color $z$ una $Z_z\in G$. Para las celdas ocupadas se pide

$$
                      d(X_x+Y_y,Z_{T(x,y)})\le\epsilon .            \tag{2}
$$

Si hay al menos $\delta n^2$ celdas ocupadas, existen conjuntos de filas $R$ y columnas $S$, cada uno de tamaño $\Omega_\delta(n)$, con $\Omega_\delta(n^2)$ celdas ocupadas entre ellos, tales que

$$
         \{X_u+Y_c:u\in R,c\in S\}
             \text{ se cubre por }O_{K,\delta}(n)
             \text{ bolas de radio }6\epsilon .                   \tag{3}
$$

En efecto, por regularidad bipartita se elige una pareja $R_0,S_0$ de tamaños lineales, densidad $\rho\ge\delta/2$, regular con parámetro $\eta<\delta/20$. Se retiran las filas y columnas de grado en la pareja inferior a $(\rho-\eta)$ por el tamaño del lado opuesto, a lo sumo $\eta$ de la proporción de cada lado. Quedan $R,S$ como se pide. Para $u\in R$ y $c\in S$, entre sus vecindades en la pareja original hay $\Omega_\delta(n^2)$ aristas $(w,v)$. Los caminos de longitud tres $u,v,w,c$ dan

$$
        d(X_u+Y_c,Z_{T(u,v)}-Z_{T(w,v)}+Z_{T(w,c)})\le3\epsilon .
$$

Para extremos fijos cada terna de colores determina el camino por propiedad de tabla propia. Dos sumas a distancia mayor que $6\epsilon$ usan ternas disjuntas. Una colección maximal de sumas separadas estrictamente por más de $6\epsilon$ tiene tamaño $O_{K,\delta}(n)$, pues hay a lo sumo $(Kn)^3$ ternas. Esto prueba (3), también para $\epsilon=0$.

## 3. Productos métricos abelianos

**Proposición.** Supóngase (2) con $0\le\epsilon\le1/100$ y que las coordenadas de las filas son inyectivas y $1$-separadas, al igual que las de los colores. Entonces, si todo rectángulo completo es arcoíris, $T$ tiene $o_K(n^2)$ celdas ocupadas. No se exige separación de las columnas. Se puede intercambiar el papel de filas y columnas.

**Prueba.** Supóngase la densidad al menos $\delta>0$ en una sucesión. Restrinjamos la tabla a $R\times S$ como en (3), conservando el nombre de los colores. Para una celda activa $(x,y)$ sea $I(x,y)$ el conjunto de colores presentes tanto en la fila $x$ como en la columna $y$ de la restricción. Se tiene

$$
     \sum_{(x,y)\text{ activa}} |I(x,y)|=\Omega_{K,\delta}(n^3),
     \qquad \sum_{(x,y)\text{ activa}} |I(x,y)|^2=\Omega_{K,\delta}(n^4).       \tag{4}
$$

Para la primera suma formamos el grafo tripartito de filas, columnas y colores con las tres proyecciones de las ternas activas. Tiene $\Omega_{K,\delta}(n^2)$ triángulos disjuntos por aristas, uno por celda, de modo que el lema de eliminación de triángulos da $\Omega_{K,\delta}(n^3)$ triángulos. La segunda estimación sigue por Cauchy–Schwarz.

Cada término en la segunda suma de (4) escoge $(x,y)$ de color $z$ y $a,b\in I(x,y)$. Se definen

$$
 c=p_a(x),\quad d=p_b(x),\quad u=p_b^{-1}(y),\quad v=p_a^{-1}(y).
$$

Por (2) y la conmutatividad se tiene

$$
 \begin{split}
       d(X_u+Y_c,Z_a+Z_b-Z_z)&\le3\epsilon,\\
       d(X_v+Y_d,Z_a+Z_b-Z_z)&\le3\epsilon.
 \end{split}                                                         \tag{5}
$$

Fijemos una bola de centro $t$ de (3) que contenga $X_u+Y_c$ para $\Omega_{K,\delta}(n^3)$ de las elecciones de (4). Para ellas se cumplen a la vez

$$
 d(X_u,t-Y_c)\le6\epsilon,\qquad
 d(X_v,t-Y_d)\le12\epsilon,\qquad
 d(Z_z,Z_a+Z_b-t)\le9\epsilon.
$$

Definimos $q(c)$ como la única fila de coordenada a distancia a lo sumo $12\epsilon$ de $t-Y_c$, si existe. Ponemos $r=q$. Se define $s(a,b)$ como el único color de coordenada a distancia a lo sumo $9\epsilon$ de $Z_a+Z_b-t$, si existe. Las dos unicidades se deben a la separación. Queda $u=q(c)$, $v=r(d)$ y $z=s(a,b)$. Por tanto se obtiene (1). Dos elecciones que dan la misma terna $(a,b,x)$ son iguales, pues $y=p_{s(a,b)}(x)$. Las $\Omega_{K,\delta}(n^3)$ soluciones contradicen el lema. $\square$

## 4. Alcance

El error métrico constante permite que las coordenadas perturbadas no den una tabla contenida exactamente en un grupo. El caso exacto abeliano es anterior, incluso dentro de la versión con grupo ambiente arbitrario de [Davis y Codex](https://github.com/1337isnot1337/solved-conjectures/blob/cec7d68be58efa8ac2991f955173f16606833b22/research/erdos-burr-graham-sos-rainbow-four-cycle/ARBITRARY-GROUPS.md). No se ha certificado prioridad para la variante de error constante.

El [teorema 1.9 de Gowers y Long](https://arxiv.org/abs/1904.08732) sobre tablas parciales con muchos octaedros produce una subtabla densa con coordenadas en un grupo métrico, con error tan pequeño como se desee a costa de la densidad. El grupo que proporciona no tiene por qué ser abeliano. En un grupo no conmutativo, las dos expresiones de (5) corresponden respectivamente a $Z_b Z_z^{-1} Z_a$ y $Z_a Z_z^{-1} Z_b$, que pueden necesitar centros independientes. Fijarlos por separado con la cobertura lineal cuesta un factor $n$ adicional y deja sólo $\Omega(n^2)$ soluciones de (1). Este paso es un obstáculo concreto para usar directamente el teorema de Gowers y Long.
