# Un grafo de dos proyecciones y una reducción del problema general

27 de diciembre de 2026. La sugerencia de usar las dos proyecciones cruzadas proviene del equipo principal. Se utiliza [el criterio de tetraedros](tetraedros.md), el argumento de [conjugaciones aproximadas](conmutacion.md) y el [teorema 1.9 de Gowers y Long](https://arxiv.org/abs/1904.08732).

## 1. Grafo auxiliar y conclusión

Sea $D$ una tabla parcial propia de orden $n$, con a lo sumo $Kn$ colores. Escribamos $p_a$ para la inyección parcial de filas en columnas del color $a$. Para una posición cualquiera $h=(x,y)$, no necesariamente activa, escribimos

$$
  I_h=\{a:x\in\operatorname{dom}p_a,\ y\in\operatorname{im}p_a\},
  \qquad N_D(h)=\{(p_a^{-1}y,p_ax):a\in I_h\}.
$$

Para cada $h$ y cada par $a,b\in I_h$ trazamos una arista ordenada entre las posiciones $(u,c)$ y $(v,d)$ dadas por

$$
        c=p_ax,\qquad d=p_bx,\qquad u=p_b^{-1}y,\qquad v=p_a^{-1}y.
$$

Se admiten multiplicidades y bucles. La matriz de pesos $W$ es simétrica por intercambio de $a,b$ y satisface

$$
  W((u,c),(v,d))=|N_D(v,c)\cap N_D(u,d)|.
$$

Esto sigue de la simetría de las vecindades y de la unicidad del color que proporciona cada vecino. La masa total es $\sum_h|I_h|^2$, de orden $n^4$ para densidad positiva, pues $\sum_h |I_h|=\sum_a |p_a|^2$ y hay a lo sumo $Kn$ colores. Cada peso es a lo sumo $n$ y cada grado ponderado a lo sumo $n^2$, pues fijando $u,c,a,b$ se determinan $x,y,v,d$ y en $u,c$ hay a lo sumo $n$ elecciones de cada color.

Dados mapas parciales $q,r$ de columnas en filas, la masa entre sus dos gráficos es

$$
 J_D(q,r)=\sum_{c,d}W((q(c),c),(r(d),d))
  =\sum_{a,b}\#\{x:p_b q p_a(x)=p_a r p_b(x)\},                     \tag{1}
$$

donde sólo se cuentan expresiones definidas. La cota trivial es $n^3$.

**Proposición.** Supóngase que existe una sucesión de tablas $D$ de densidad al menos $\delta>0$ con todos los rectángulos completos arcoíris y $n\to\infty$. Tras pasar a una subsucesión, existen subtablas $E\subseteq D$ de densidad inferiormente acotada por una constante positiva y tales que

$$
              \max_{q,r\text{ mapas parciales}} J_E(q,r)=o(n^3).          \tag{2}
$$

Las subtablas mantienen el orden $n$ y la paleta, pudiendo dejar filas y columnas vacías. La estimación queda también para toda subtabla de $E$ por monotonía.

Basta probar (2) para permutaciones. En efecto, para mapas arbitrarios se descartan los valores de $q$ y $r$ con más de $L$ preimágenes. Hay a lo sumo $n/L$ de ellos en cada mapa. Para $b,x$ fijos, cada valor de $q(p_ax)$ determina $a$ en (1) porque la derecha de la igualdad se evalúa en una misma fila para todos los colores $a$. Lo mismo vale para $a,x$ fijos y los valores de $r(p_bx)$. El descarte cuesta a lo sumo $2K n^3/L$ soluciones. Las partes restantes de ambos gráficos se dividen en $L$ inyecciones parciales cada una, que se pueden extender a permutaciones. La pérdida se hace arbitrariamente pequeña fijando primero $L$ grande, y luego pasando al límite en $n$ con ese $L$ fijo.

También se permite sustituir cada gráfico por una matriz de pesos no negativos cuya suma en cada columna sea a lo sumo uno. Basta sortear un mapa parcial para cada matriz de forma independiente, asignando en cada columna una fila con las probabilidades especificadas y dejando la columna sin imagen con la probabilidad restante. La misma cota para la masa ponderada sigue por esperanza.

## 2. Pocos octaedros ordinarios

Sea $O(D)$ el número de parejas ordenadas de rectángulos con las mismas matrices de colores punto por punto. Se permiten repeticiones de coordenadas. Cada primera matriz fija cuatro etiquetas y una posición de la segunda copia determina las demás, por lo que $O(D)\le n^5$. En una subsucesión $O(D)/n^5$ tiene límite. Si éste es cero, sirve $E=D$.

En efecto, si para algunas permutaciones $q,r$ hubiera $\Omega(n^3)$ soluciones en (1), habría $\Omega(n)$ valores de $a$ que aportan cada uno $\Omega(n^2)$ soluciones. Fijado uno de ellos, pongamos $d=p_bx$. La celda $(x,d)$ lleva el mismo color $b$ que

$$
                        (q p_a x,\ p_a r d).                        \tag{3}
$$

La relación de estas parejas $(x,d)$ tiene densidad positiva. Contiene $\Omega(n^4)$ rectángulos por dos aplicaciones de Cauchy–Schwarz. Al aplicar (3) a sus cuatro celdas obtenemos otra copia con las mismas etiquetas, pues se transforma la fila en función de la fila y la columna en función de la columna. Se recupera $a$ del par $x,q p_a x$ por inyectividad de $q$ y unicidad de la etiqueta de una posición ocupada. Esto da $\Omega(n^5)$ octaedros ordinarios distintos. Si la definición excluye repeticiones en alguna de las coordenadas del rectángulo, basta omitir $O(n^3)$ rectángulos degenerados por cada $a$. Las posibles coincidencias adicionales entre copias tienen coste $O_K(n^4)$ para el conteo ordinario de una tabla parcial propia, pues fijado el primer rectángulo, hacer coincidir alguna fila o columna de las dos copias fija la segunda salvo un número acotado de opciones.

## 3. Muchos octaedros y cobertura de productos cortos

Supongamos ahora que $O(D)=\Omega(n^5)$. Por el teorema 1.9 de Gowers y Long con $b=10^6$, tras igualar los tamaños de las partes mediante índices vacíos, se obtiene una subtabla densa en un grupo métrico biinvariante. En concreto hay coordenadas $X_x,Y_y,Z_a$ de las filas, columnas y colores, inyectivas y $1$-separadas en cada familia, y una distancia $d$ tal que, al escribir $g\sim_s h$ para $d(g,h)\le s\epsilon$ con $\epsilon=10^{-6}$, se tiene

$$
                X_xY_y\sim_1 Z_a\quad\text{si }p_a x=y.            \tag{4}
$$

La separación de índices distintos se ve también directamente en la construcción del grupo libre de su proposición 6.1. La constante de densidad de la subtabla puede ser muy pequeña. No se necesitará elegir $b$ de nuevo en función de ella.

Como en el apartado 2 de [conmutacion.md](conmutacion.md), por regularidad y caminos de longitud tres restringimos a una pareja de tamaños lineales, con grado mínimo de las columnas $\Omega(n)$ y con el producto $XY$ cubierto por $O(n)$ bolas de radio $6\epsilon$. Aquí $X$ y $Y$ son los conjuntos de coordenadas de las filas y columnas retenidas, respectivamente. Damos el detalle de una restricción adicional para que estén controlados productos de longitud cuatro, en línea con el apéndice A de Gowers y Long.

* El conjunto $Y^{-1}Y$ se cubre por $O(n)$ bolas de radio $24\epsilon$. Para cada $y,z\in Y$, al variar $x\in X$ elegimos centros de la cobertura anterior para $xy,xz$. Las $\Omega(n)$ parejas de centros son distintas por separación de $X$ y proporcionan cocientes a distancia a lo sumo $12\epsilon$ de $y^{-1}z$. Los conjuntos de parejas para cocientes que distan más de $24\epsilon$ son disjuntos, y en total sólo hay $O(n^2)$ parejas. Basta tomar una familia maximal de cocientes separados.
* Por Cauchy–Schwarz, hay $\Omega(n^3)$ cuádruplas en $Y$ con $a^{-1}b\sim_{48} c^{-1}d$, o equivalentemente $ca^{-1}\sim_{48}db^{-1}$. Para $a,c$ fijos hay a lo sumo $n$ elecciones de $b,d$, pues $b$ determina $d$. Se obtiene una constante $\eta>0$ con $\Omega(n^2)$ parejas $c,a$ tales que $ca^{-1}$ pertenece al conjunto simétrico

$$
         P=\{g\in YY^{-1}: \#\{(d,b)\in Y^2:db^{-1}\sim_{48} g\}\ge\eta n\}.
$$

* El producto $P^4$ se cubre por $O(n)$ bolas de radio $624\epsilon$. Para un producto $g_1 g_2 g_3 g_4$ elijamos testigos $d_i b_i^{-1}\sim_{48}g_i$ de las cuatro condiciones de popularidad. Fijado $y_*\in Y$, consideremos los cinco factores

$$
           (y_*^{-1}d_1)(b_1^{-1}d_2)(b_2^{-1}d_3)(b_3^{-1}d_4)(b_4^{-1}y_*).
$$

Se sustituye cada uno por un centro de la cobertura de $Y^{-1}Y$. Su producto aproxima $y_*^{-1} g_1g_2g_3g_4 y_*$ con error $(4\cdot48+5\cdot24)\epsilon=312\epsilon$. Para los $g_i$ fijados, la lista de centros determina todos los testigos, pues el primer centro determina $d_1$, luego $g_1$ determina $b_1$ y así sucesivamente por separación. Cada producto tiene pues $\Omega(n^4)$ listas entre $O(n^5)$ posibles. Las listas no se comparten para distancias mayores que $624\epsilon$, lo que prueba la cobertura.

Fijamos $a_0\in Y$ con $\Omega(n)$ valores de $c\in Y$ tales que $c a_0^{-1}\in P$. Nos restringimos a sus columnas y multiplicamos todas las coordenadas de columnas y colores a la derecha por $a_0^{-1}$. Denotamos por $E$ la tabla que queda, manteniendo las otras posiciones en blanco. La densidad sigue siendo positiva por el grado mínimo de las columnas. La propiedad (4) se mantiene y las nuevas coordenadas de columnas pertenecen a $P$. Además $XY$ para los conjuntos nuevos sigue cubierto por $O(n)$ bolas de radio $6\epsilon$.

## 4. De mucha masa entre dos gráficos a conjugaciones concentradas

Si en $E$ la conclusión falla para ciertos mapas parciales arbitrarios $q,r$, fijamos una fila $x$ con $\Omega(n^2)$ soluciones de (1). Sus columnas $c=p_a x,d=p_b x$ determinan $a,b$ y, al ser $p_b q(c)=p_a r(d)=y$, la aproximación (4) da

$$
                Y_c Y_d^{-1}\sim_4 X_x^{-1}X_{r(d)} X_{q(c)}^{-1}X_x.
$$

En efecto $X_{q(c)} Y_y\sim_2 X_x Y_d$ y $X_{r(d)} Y_y\sim_2 X_x Y_c$. El miembro derecho es de la forma $F_d G_c$. Este cambio del orden de los factores será decisivo.

La relación de parejas $c,d$ tiene $\Omega(n^4)$ rectángulos. Fijamos una esquina $c_0,d_0$ para la que existen $\Omega(n^2)$ parejas $c,d$ con las cuatro parejas presentes. Para ellas

$$
   Y_c (Y_d^{-1}Y_{d_0}) Y_c^{-1}\sim_8 F_d F_{d_0}^{-1}
                     \sim_8 Y_{c_0}(Y_d^{-1}Y_{d_0}) Y_{c_0}^{-1}.
$$

Por tanto $u=Y_{c_0}^{-1} Y_c$ y $v=Y_d^{-1} Y_{d_0}$ satisfacen $uv\sim_{16} vu$. Retiramos las $c$ que cuentan con menos de $\eta' n$ vecinos $d$, para una constante $\eta'>0$ pequeña. Quedan $\Omega(n)$ valores de $c$. Sean $U$ los elementos $u$ correspondientes y $V$ los posibles $v$. Son conjuntos de cardinalidades lineales y $1$-separados. Están ambos en $P^2$, por lo que $UV$ y $VU$ están cubiertos por $O(n)$ bolas de radio $624\epsilon$.

Podemos aplicar el apartado 2 de [conmutacion.md](conmutacion.md) con parámetro $\epsilon'=26\epsilon$, ya que $24\epsilon'=624\epsilon$ y $8\epsilon'\ge16\epsilon$. Para cada $g\in U$ las conjugaciones por $U$ en ambos sentidos se cubren por $O(1)$ bolas de radio $112\epsilon'$. La misma propiedad vale para $U^{-1}$ por inversión. El apartado 3 de la misma nota se aplica por tanto a ternas en $U^{-1}$.

## 5. El tetraedro se cierra con coordenadas de columnas

Restringimos $E$ a las columnas retenidas del apartado anterior, todavía de grado $\Omega(n)$. Sustituimos $Y_y$ por $Y_{c_0}^{-1} Y_y$ en cada columna y $X_x$ por $X_x Y_{c_0}$ en cada fila. Así (4) y la cobertura de $XY$ se conservan, y las coordenadas de las columnas ahora pertenecen a $U$. Usamos de nuevo los nombres $a,b,x,y,c,d,u,v$ para variables que **no tienen que satisfacer (1)** con los mapas del paso anterior.

Contamos posiciones activas $(x,y)$ de color $z$ con dos colores $a,b$ presentes a la vez en la fila $x$ y en la columna $y$ de esta restricción. Por (4) de [tetraedros.md](tetraedros.md) hay $\Omega(n^4)$ elecciones. Ponemos

$$
      c=p_ax,\qquad d=p_bx,\qquad u=p_b^{-1}y,\qquad v=p_a^{-1}y,
      \qquad C=Y_c,\quad H=Y_y,\quad D'=Y_d.
$$

Para una terna dada $C,H,D'$ hay a lo sumo $n$ elecciones, pues queda por determinar sólo $x$. El apartado 3 de [conmutacion.md](conmutacion.md), con esos pesos en las ternas $(C^{-1},H^{-1},(D')^{-1})$ de $U^{-1}$, proporciona un $J_0$ fijo y $\Omega(n^4)$ elecciones con

$$
              C^{-1} H (D')^{-1} C H^{-1} D'\sim_{29120}J_0,
$$

pues $1120\epsilon'=29120\epsilon$. La expresión de la izquierda es $W_1^{-1}W_2$ para

$$
            W_1=X_x D' H^{-1} C,\qquad W_2=X_x C H^{-1} D'.
$$

Por las coincidencias de los colores $a,b$ de los brazos,

$$
           X_uY_c\sim_2 W_1,\qquad X_vY_d\sim_2 W_2.
$$

Usando la cobertura de $XY$ fijamos $t$ con $X_uY_c\sim_6 t$ en $\Omega(n^3)$ elecciones. De lo anterior y de $X_uY_c\sim_3 Z_b Z_z^{-1} Z_a$ resulta

$$
         X_u\sim_6 tY_c^{-1},\qquad X_v\sim_{29130} t J_0 Y_d^{-1},
           \qquad Z_z\sim_9 Z_a t^{-1} Z_b.
$$

Como $2\cdot29130\epsilon<1$, las condiciones determinan sendos mapas parciales $q'(c)=u$, $r'(d)=v$ y $s(a,b)=z$ tomando la única coordenada posible en cada caso. Resultan $\Omega(n^3)$ soluciones distintas de

$$
         p_b q' p_a(x)=p_a r' p_b(x)=p_{s(a,b)}(x),
$$

pues $a,b,x$ determinan $y=p_{s(a,b)}(x)$. El criterio de tetraedros da la contradicción. Esto concluye la demostración de (2). $\square$

## 6. Alcance

Para comparar, el promedio de $J_D(q,r)$ entre dos permutaciones uniformes independientes es del orden de $n^2$ en cualquier tabla densa, pues cada arista ponderada entra con probabilidad $1/n^2$. La proposición excluye que incluso la pareja óptima capture una proporción fija de $n^3$ después de la restricción. Ambos órdenes siguen separados por un factor que puede crecer. Queda por ver si esa pérdida uniforme de masa se puede usar para forzar la mezcla de los dos cruces, o bien obtener otra contradicción.

## Comprobación finita

El programa [verifica_proyecciones.py](verifica_proyecciones.py) usa la semilla `810271232`. Comprueba la definición de $W$ por los dos conteos, la igualdad de (1) y la disjunción de caras de los tetraedros en 72 tablas parciales, con 396 ternas de mapas. En las 49 tablas arcoíris examina además que todas las combinaciones de caras que forman tetraedro proceden de soluciones. Incluye dos pruebas en grupos simétricos de órdenes dos y seis. La [salida](verificacion_proyecciones.txt) se obtiene con `python3 -B verifica_proyecciones.py`. La reducción asintótica no depende de la experimentación.
