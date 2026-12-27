# Un mismo núcleo para las incidencias, las progresiones y los ciclos

Refuerzo de [nucleo](nucleo.md). El enunciado entero de esa nota se mantiene y además las parejas usadas en **cada contacto de cada familia elegida** tienen allí las dos progresiones requeridas. De hecho se obtiene una relación de incidencias que se sostiene por sí misma. Esta propiedad permite concatenar las dos operaciones aritméticas en cualquier orden.

## 1. Enunciado

Conservamos las hipótesis, exponentes $\gamma,Z,\theta$ y parámetros $k,T,m,h,K$ de nucleo §1. Escribimos $L=\log n$ y $K=\lceil CmL^4\rceil$ con $2\le m\le n^\theta$ y $h=\lceil L\rceil$. Hay una familia $\mathcal I$ de $\gg n$ incidencias $(x,e)$ entre posiciones $x$ y parejas **no ordenadas** $e=\{p,q\}$ de producto $P_e=pq\le n^Z$ que aciertan en ellas. Su soporte $H$ contiene más de $n^\gamma$ posiciones y cada una tiene al menos los siete u ocho aciertos pequeños que correspondan a la fila. Para **toda** $(x,e)\in\mathcal I$:

1. Existen dos progresiones de longitud $k$ que contienen $x$ y tienen todos sus términos $y$ con $(y,e)\in\mathcal I$. Para sus diferencias $d_1,d_2$ se cumple $P_e\mid d_i$, $0<d_1\le BP_e$, $d_2>Td_1$, $d_2>n/B$. La constante $B$ depende solo de la fila y de $k$. El umbral para $n$ puede depender también de $T$.
2. Existe una familia de $m$ caminos simultáneos de longitud exacta $h$ como en nucleo §1 que usa $(x,e)$, en el sentido de que en el contacto $x$ una de las dos parejas adyacentes es $e$. Todas las incidencias entre cada contacto de la familia y sus dos parejas adyacentes pertenecen a $\mathcal I$.

En particular, en cada $x\in H$ hay dos parejas **disjuntas** que satisfacen 1, tomando las dos adyacentes al contacto $x$ en 2. Si $T\ge k$, las dos progresiones de una misma pareja solo se cortan en $x$ pues tienen diámetros respectivos $(k-1)d_1<d_2$ y $(k-1)d_2$. Hay además más de $n^\gamma$ posiciones de $H$ en las que alguna pareja tiene las dos progresiones de 1 **empezando** en $x$. El diámetro y las identidades de ciclos son los mismos que en nucleo, con todas las etiquetas distintas entre parejas distintas y sin incidencias adicionales.

## 2. Una sola familia de parejas dentro del dominio original

Usamos $M_x,H_0,d,\xi$ de nucleo §2 y los parámetros $X,Y$ de [combinado](combinado.md). Así
$$
 \sum_{x\in H_0} M_x\ge\xi n,\qquad
 |E|\le n^\gamma\ \Longrightarrow\ \sum_{x\in E} M_x=o(n).
$$
La familia no orientada de parejas que aportan a $M_x$ consta de una clique en los primos de exponentes $\le X$, los cruces desde estos hasta los demás pequeños y los cruces con los altos permitidos por $y\le Y(u)$, donde $u$ es el exponente del menor primo. No hay altos permitidos desde $u>X$ porque ambas rectas de $Y$ están allí por debajo de $1/2$. El conjunto por encima de $X$ es independiente. Las vecindades son segmentos iniciales y disminuyen al aumentar $u$. Se cuentan las dos orientaciones en los pares de pequeños y solo una en los cruces con altos.

Hacemos una malla fija con $X$ y $1/2$ como cortes, de anchura máxima $\lambda>0$ pequeña. Conservamos una caja de cruces con altos si el extremo superior de la segunda coordenada está por debajo o sobre la frontera permitida en el extremo superior de la primera, es decir, si $y_{\max}\le Y(u_{\max})$. Cada pareja descartada queda en una banda de ancho $O(\lambda)$ de la frontera. El coste total es $O(\lambda n)+o(n)$ por CRT y Mertens, pues todos los productos son $\le n^{Z_0}$ con $Z_0<1$. No se modifica la clique ni los cruces entre pequeños.

En cada punto de $H_0$ había al menos $M_x/2$ aristas no orientadas. Si la clique tiene menos de cuatro vértices se omiten sus a lo sumo tres aristas. En los cruces se omiten las aristas que usan el primer primo de cualquiera de los dos lados en ese punto, a coste $\le t_x-1$. El coste combinado de esas omisiones es $\le t_x+2\le 3(t_x-1)/2\le M_x/4$, porque $t_x\ge7$ y $d\ge6$. Luego, para $\lambda$ pequeña según $\xi$, tras todas las omisiones y el coste de la malla sobreviven $\gg n$ aristas con posición.

Cada cruce conservado pertenece al rectángulo de las dos partes hasta los dos extremos superiores de su caja. Cada parte tiene al menos dos aciertos en ese punto y el rectángulo completo es admisible por monotonía. Por palomar en las cajas fijas y la clique hay un conjunto de posiciones $S\subset H_0$ y una única familia fija de parejas de uno de estos tipos:

* Todas las parejas de una familia de primos, con $j_x\ge4$ aciertos y $N_x=\binom{j_x}2$ parejas que aciertan en $x$.
* Todas las parejas cruzadas de dos familias fijas disjuntas, con $j_x,l_x\ge2$ aciertos y $N_x=j_x l_x$ parejas que aciertan en $x$.

Llamamos $\mathcal I_0$ al conjunto de **todas** esas incidencias en $S$. Entonces
$$
 W_0=|\mathcal I_0|=\sum_{x\in S}N_x\ge\eta n,\qquad N_x\le M_x
$$
para una constante fija $\eta>0$. No se retira de $\mathcal I_0$ ninguna arista que tuviera como extremo el primer primo de una parte. Esa omisión solo sirvió para localizar la caja.

## 3. Robustez al retirar incidencias

Existe una constante absoluta $\varepsilon>0$ tal que cada $\mathcal J\subset\mathcal I_0$ con $|\mathcal I_0\setminus\mathcal J|\le\varepsilon W_0$ contiene todas las incidencias de alguna familia de $m$ caminos del enunciado. El valor de $C$ se fija para esta afirmación y es uniforme en $\mathcal J$.

En efecto, formamos ventanas y pesos antes de retirar incidencias como en nucleo §3. Cada contacto $x$ aporta peso dirigido $\ge N_x/6$ y cada incidencia tiene peso saliente $\le1$. Eliminamos en ese contacto las transiciones que usen alguna de las incidencias retiradas, manteniendo el denominador original $N_x$. El peso dirigido perdido es $\le2\varepsilon W_0$. Con $\varepsilon=1/48$ queda al menos $W_0/8$. Ahora separamos los contactos por los niveles diádicos de $j_x$ y, en su caso, $l_x$ **originales**. Al retener un nivel o par de niveles tenemos peso dirigido $\gg_\eta n/L^2$.

Hay $O(n/K)$ ventanas porque $\theta+Z<1$. Se elimina sucesivamente cada ventana de grado ponderado menor que $c_0K/L^2$, con $c_0$ pequeño según $\eta$, a coste total en peso dirigido $\le2c_0(K/L^2)O(n/K)$. Queda peso positivo. La prueba de nucleo §3 aplica literalmente desde la normalización por grado ponderado. En particular una transición que termina usando el primo $r$ desde una ventana sin él requiere un único contacto posible, y su peso total antes de normalizar es $\le2/j_x$ o $\le1/j_x,\ 1/l_x$ según la familia. Los borrados solo reducen esos numeradores. La estimación de las incidencias adicionales cuenta todos los primos de la familia original en cada contacto, aun cuando alguna arista se haya borrado. La cancelación de escalas por Cauchy sigue siendo válida. Así la fracción de peso de paseos defectuosos es $O_\eta(L^4/K)$ y [traza §4](traza.md) proporciona $m$ rutas simultáneas al elegir $C$ grande. Cada paso usa dos incidencias vivas de $\mathcal J$, como se requería.

## 4. Dos reglas de eliminación

Fijamos una densidad $\rho>0$ suficientemente pequeña en función de $\varepsilon,\eta$ y elegimos $B$ por Szemerédi para esa densidad y longitud $k$. Para cada pareja $e$ las dos escalas de índices son
$$
 R_1(e)=1,\qquad
 R_2(e)=\lfloor n/(BP_e)\rfloor+1+\lceil T\rceil B.
$$
Las diferencias permitidas en cada escala son $aR_i(e)P_e$ para $1\le a\le B$. Una familia de índices de la clase común sin progresión de esa escala tiene tamaño $\le\rho(n/P_e+1+B R_i(e))$ por la partición en bloques de nucleo §4. La suma de esas cotas sobre parejas y escalas es $O(\rho n)+o(n)$, pues $BR_i(e)\le n/P_e+O_{B,T}(1)$, $\sum_e1/P_e=O(1)$ y $\#\{e\}=O(n^Z L)$. Exigimos que el total sea menor que $\varepsilon\eta n/4$ para $n$ grande.

Partimos de $\mathcal I_0$. Hasta que no sea posible, borramos de una en una las incidencias por cualquiera de las siguientes reglas:

* Si la incidencia no está en una progresión admisible de alguna escala usando incidencias vivas de esa pareja, borrarla y asignarle una escala fallida.
* Si la incidencia no se usa en ninguna familia de $m$ caminos cuyas incidencias de contacto estén vivas, borrarla.

El conjunto de incidencias borradas por la primera regla para una pareja y escala fijas no contiene una progresión de esa escala. Si la contuviera, cuando se retiró la primera de sus incidencias aún estaban vivas todas las demás. El coste de la regla es por tanto menor que $\varepsilon W_0/4$. El conjunto borrado por la segunda regla no contiene todas las incidencias de una familia de caminos, por el mismo argumento del primer borrado. **Es crucial aplicar §3 al conjunto de incidencias borradas por la segunda regla**. Su cardinal es menor que $(1-\varepsilon)W_0$.

Por tanto sobreviven más de $3\varepsilon W_0/4$ incidencias. Como ninguna regla es ya posible, satisfacen 1 y 2 simultáneamente y su soporte supera $n^\gamma$ por $N_x\le M_x$. Si ahora se descartan, una única vez, las incidencias que no pueden empezar una progresión en alguna escala con los términos posteriores vivos en la relación final, el coste es de nuevo menor que $\varepsilon W_0/4$. En efecto el menor término de cualquier progresión sí puede empezarla. Este último filtro conserva masa lineal y más de $n^\gamma$ posiciones. No se exige que los términos posteriores sean ellos mismos comienzos.

## 5. Alternativa con malla exterior

También es válido el redondeo hacia fuera propuesto por el orquestador en nucleo §3. Sea $N'_x$ el total de aristas no orientadas ampliadas y $N_x$ el recuento en la caja que se elija. Se tiene $\sum N'_x=O(n)$ por CRT, Mertens y el corte $n^Z$. Antes de elegir la caja se retiran los puntos de $H_0$ con $M_x<\delta N'_x$, de coste $O(\delta n)$ en peso $M$ para $\delta$ fijo pequeño. La extracción de caja se hace entonces sin pérdida de borde. En lugar de $N_x\le M_x$ se usa $N_x\le N'_x\le M_x/\delta$, suficiente para las dos aplicaciones al soporte. La variante interior tiene la ventaja de usar solo parejas del presupuesto original.
