# B-77 · Coste de las traslaciones entre bloques

Codex-ritmo, 26 de diciembre de 2026. Argumento escrito para revisión. W sigue abierta.

**Resultado.** En bloques de baja pérdida, una traslación que evita la unión de destino para un grupo de masa grande respecto de la pérdida de los dos bloques obliga a la misma concentración en ambos. El grupo puede variar en cada enlace, incluso ser disjunto de los anteriores. El grafo no dirigido de todos estos enlaces admite componentes de a lo sumo $L$ vértices si la masa de la banda está separada por encima de $1/(L+1)$. Se admiten **todos los comienzos enteros**, bloques solapados y saltos del orden de $n$. El §3 da un coste lineal para recorridos que incumplan esta fragmentación. El §4 muestra que el tamaño límite se puede alcanzar en un modelo con una sola señal por etiqueta, todos los saltos y recuentos agregados a la precisión indicada allí. Falta la periodicidad individual. No deduzco que en el problema real tenga que existir un recorrido largo con estos enlaces.

## 1. Comparación de dos orígenes de observación

Fijamos una única clase $b_p$ por primo de la banda del encargo. Sean $Q=\max p$, $r=1/\min p$, $t=\sum 1/p$, $0<t\le1$, $\rho=Q^2/T$ y $R=4t^2\rho+2r+2/T$. Las conclusiones asintóticas se formulan con hipótesis explícita sobre $t$, sin necesitar una estimación de primos. Para $0\le i\le n-T$ y $1\le x\le T$ escribimos
$$
 D_i(x)=\sum_p1_{x\equiv b_p-i\pmod p},\quad U_i=1_{D_i>0},\quad
 g_i=D_i-U_i,\quad f_i=g_i/t,\quad w_i=\mathbb E g_i .
$$
Todas las medias, productos escalares y normas se toman en esos mismos $T$ índices. La diferencia de fases al pasar de $i$ a $j$ es siempre $i-j$ en cada primo. Para $A$ de masa $a>0$ escribo $d=D_{j,A}$, $g=(d-1)_+$ y
$$
 E_{ij}(A)=\langle U_i,d\rangle .
$$
Cuenta con multiplicidad los aciertos del grupo trasladado sobre la unión de destino. Por ejemplo, se puede escoger $A$ tras mirar ambos bloques, reteniendo solo los primos para los que la fracción de aciertos sobre la unión, normalizada por $T/p$, es a lo sumo $\eta$. Entonces $E_{ij}(A)\le\eta a$.

Para **todo** $i,j,A$ vale
$$
 \boxed{\|f_i-f_j\|^2\le16\rho+8r/t+
 \frac{4(w_i+w_j+E_{ij}(A))}{at}.} \tag{1}
$$
Dos clases de primos distintos tienen una solución cada producto de módulos, porque el paso de la primera es invertible en la segunda. El error de contar una clase en $T$ índices es a lo sumo uno. Como $|A|\le Qa$, los pares con primos distintos aportan $at-\sum_{p\in A}p^{-2}$ con error $\le at\rho$. En particular
$$
 \|g_i\|^2=t^2-\sum_p p^{-2}-w_i+e_i,\quad |e_i|\le t^2\rho,\qquad
 \|g\|^2\le a^2(1+\rho)
$$
por $g_i^2=D_i(D_i-1)-g_i$. En el origen $j$, $g_jd=(D_j-1)d$ y al pasar de $d$ a $g$ se pierde a lo sumo $w_j$ en media. En el destino $i$, de $D_i d$ se pierde $U_i d+g_i1_{d>0}$. Ignorar los pares del mismo primo da una cota inferior aun si su fase coincide. Así para $z=i,j$, con costes respectivos $c_i=E_{ij}(A),c_j=0$ cuando $i\ne j$,
$$
 \langle g_z,g\rangle\ge at(1-\rho)-ar-w_z-c_z,\qquad
 \|g-a f_z\|^2\le4a^2\rho+2a(ar+w_z+c_z)/t.
$$
Sumar las dos últimas cotas de distancia y multiplicar por $2/a^2$ prueba (1). Para $i=j$ es inmediata.

**Sentido inverso.** Escribo $P$ para la banda entera. Para $i\ne j$,
$$
 H=\langle D_i,D_j\rangle-\langle g_i,g_j\rangle,\qquad
 H\le E_{ij}(P)+E_{ji}(P)\le2H,\qquad
 \left|H-\frac{t^2\|f_i-f_j\|^2+w_i+w_j}{2}\right|\le R. \tag{2}
$$
La suma de los costes es $H+\langle U_i,U_j\rangle$ y $H$ contiene ese término y dos más no negativos. En el producto de grados los primos distintos dan $t^2-\sum p^{-2}$ con error $\le t^2\rho$. La diagonal añade a lo sumo $2r+2/T$, pues cada primo contribuyente divide $i-j$ y tres de ellos tendrían producto mayor que $n$. Al desarrollar la distancia se cancela la misma suma de inversos cuadrados. Así, con masas positivas fijas, la transferencia total en ambos sentidos equivale a proximidad y pérdidas pequeñas, con los errores de redondeo indicados. La utilidad de (1) es que basta una dirección y una fracción que puede tender a cero.

## 2. Componentes de tamaño acotado

Para cualesquiera $k$ comienzos distintos $i$,
$$
 \left\|\sum_i(D_i-t)\right\|^2\le kt+k^2R. \tag{3}
$$
En el cuadrado, los primos distintos cuestan a lo sumo $k^2t^2(1+\rho)$. En la diagonal de primo y bloque hay a lo sumo $k(t+tQ/T)$, y en primos iguales de bloques distintos a lo sumo $k(k-1)(2r+2/T)$. El centrado resta $k^2t^2$ salvo error $2k^2t^2Q/T$. Basta usar $tQ\ge1$. No se cuenta ningún intervalo más corto que $T$.

Fijemos $L\ge1$, $k=L+1$, $0<a_0\le t$, $\lambda,\eta>0$. Retenemos los comienzos con $w_i\le w_*=\lambda a_0$. Ponemos una arista si en **alguna orientación** existe $A$ con $a\ge a_0$ y $E_{ij}(A)\le\eta a$. Definamos
$$
 d_*^2=16\rho+8r/t+4(2\lambda+\eta)/t,\qquad
 b=t(1-\rho-r/t-w_*/t^2-L^2d_*^2/2)-w_*.
$$
Si $b>0$ y $kb^2>(1+\rho)(t+kR)$, cada componente tiene a lo sumo $L$ vértices. En efecto, una componente mayor contiene un conjunto conectado de $k$ vértices, añadiendo un vecino cada vez. Desde una raíz $z$ la distancia entre funciones hasta cualquier vértice es a lo sumo $Ld_*$ por (1). Por las normas del §1,
$$
 \langle f_z,D_i-t\rangle\ge t\langle f_z,f_i\rangle-w_z\ge b.
$$
Sumar y aplicar Cauchy con (3) da $k^2 b^2\le(1+\rho)(kt+k^2R)$, contradicción. La prueba permite aristas elegidas adaptativamente. Si $t\ge t_0>1/k$, existen $\lambda,\eta$ positivas fijas que sirven uniformemente para $n$ grande, pues al llevar los errores y ambas constantes a cero el margen tiende uniformemente a $t(kt-1)>0$ en ese compacto. Se permite $a_0$ decreciente. Con $t\to s>0$ sirve $L=\lfloor1/s\rfloor$.

## 3. Coste y limitación para el origen único

Construyamos primero el grafo con el criterio de arista, sin retirar vértices. Sea $\tau_L$ el mínimo número de vértices que hay que borrar para que ninguna componente exceda $L$. Si cada punto pertenece a lo sumo a $m$ bloques considerados, entonces
$$
 \boxed{ W\ge (T/m)\lambda a_0\,\tau_L . } \tag{4}
$$
En efecto, los vértices de pérdida superior al umbral bastan para esa poda y $T\sum w_i\le m W$. Para $B=\lfloor n/T\rfloor$ bloques contiguos se toma $m=1$. Si cada paso consecutivo tiene un enlace, se deben borrar al menos $\lfloor B/(L+1)\rfloor$ vértices por partición en caminos disjuntos. Incluso con $o(B)$ pasos fallidos se pierde a lo sumo ese número de caminos. Con $a_0$ fijo esto fuerza pérdida lineal. Para los comienzos deslizantes se puede tomar $m=T$.

Hay una condición aún más local. En cualquier árbol de $L+1$ comienzos distintos todos con pérdida $\le w$, alguna arista falla en ambas direcciones para **todos** los grupos de masa $\ge w/\lambda$ si $0<w\le\lambda t$. Por tanto cambiar de grupo a cada paso, o saltar entre comienzos no consecutivos, no evita el coste. La afirmación depende de la familia de enlaces exigida. En el problema original el giro obligatorio hace que la clase de $j$ en el primo $p$ sea una alternativa en $i$, salvo $p\mid j-i$. Nada obliga a esa alternativa a evitar $U_i$. Las clases que se repiten literalmente pesan a lo sumo $2r$ por salto. La pequeña pérdida propia no produce las aristas de (4).

## 4. Ejemplo contrario para el criterio de correlaciones

Doy una relajación que alcanza $L$ bloques mutuamente enlazados. También permite elegir todos los bloques aislados. Así, ni forzar enlaces ni excluir todas las repeticiones se deduce de los recuentos agregados siguientes. Se conserva un vector de indicadores por posición para todas las consultas. Se abandona la exigencia de que sea una órbita de las clases primas.

Supongamos $Lt\le1$, $t$ separado de cero y $L$ fijo. Si $t\to1/L$ por arriba, se puede retirar masa $o(1)$ hasta tener $Lt\le1$ para este ejemplo. Tomemos $m=\lceil\log n\rceil$ y $m\le\min p$. Partamos los bloques contiguos completos en lotes de $L$, permitiendo lotes finales menores y un bloque incompleto aislado. En cada lote y cada índice interior $x$ sorteamos una columna independiente. Si tiene $l$ posiciones, la distribución sobre los $l|P|$ indicadores es la siguiente.

* Con probabilidad $1/m^2$ activamos el caso de concentración. Cada indicador, independientemente de los demás en esa columna, vale uno con probabilidad $m/p$.
* Para cada pareja de posición y primo asignamos probabilidad incondicional $(1-1/m)/p$ al caso donde solo ese indicador vale uno.
* Queda toda la columna vacía con la masa restante, no negativa porque $lt\le1$.

Cada indicador tiene media $1/p$. Dos indicadores diferentes de la columna tienen producto medio $1/(pq)$, incluso para $p=q$ en posiciones diferentes. Dos columnas diferentes son independientes. En una posición la pérdida esperada es $\le t/m$ y entre dos posiciones distintas de la misma columna el coste de transferencia total es $\le t/m$, pues solo contribuye el caso de concentración. Entre columnas independientes ese coste es al menos $(1-1/m)t^2$, por los casos simples del destino. Los bloques de un lote comparten las columnas índice por índice. En consecuencia se obtienen componentes completas de tamaño $L$ para $a_0=t$ y cualquier umbral pequeño fijo $\eta<t/2$ separado de $t/2$, o ningún enlace entre bloques de la partición si se toman lotes unitarios.

**Precisión simultánea.** Para concretar tomemos $u=0{,}369$, $v=0{,}370$, $T=\lceil n^{0{,}75}\rceil$. Con probabilidad tendente a uno, las medias de grados, pérdidas, productos de grados y costes entre dos bloques de longitud $T$ cualesquiera están a distancia $O(n^{-0{,}05})$ de sus esperanzas, simultáneamente para todos los comienzos y subconjuntos de etiquetas en cada factor. También vale para productos de indicadores de unión o de excesos. En efecto, recortemos a cero la posición entera cuando el grado total supera $m^2$. En concentración, la esperanza de $2^D$ es $\prod_p(1+m/p)\le e^{mt}$. Por Markov la probabilidad de recortar una posición decrece más deprisa que cualquier potencia de $n^{-1}$. Ello controla la unión de todos los recortes y el error de esperanzas, pues los productos originales son $\le |P|^2$.

En cada suma recortada intervienen como máximo $2T$ columnas independientes. Modificar una cambia como máximo $2L$ sumandos, de magnitud a lo sumo $m^4$. Revelar columnas una a una da incrementos de esperanza condicional de media condicional cero y módulo $\le c=2Lm^4$, por comparación con todas las otras elecciones de esa columna. Para un incremento $X$, por la cuerda de la exponencial entre $\pm c$ se tiene $\mathbb E(e^{zX}\mid\text{pasado})\le\cosh(zc)\le e^{z^2c^2/2}$ por las series. Iterando y usando Markov con $z=n^{-0{,}05}/(2c^2)$ y ambos signos, la probabilidad de fallo por suma es $\le 2\exp(-Tn^{-0{,}1}/(4c^2))$. Esto absorbe $O(n^2 4^{|P|})$ consultas porque $|P|\le n^v$. La pérdida global también es $o(n)$ por Markov o por los bloques completos y el primer momento del resto.

Para grupos $A,B$ de masas $a,b$ la expectativa del producto de grados en orígenes diferentes vale $ab$. La fórmula prima antes de redondeos es
$$
 ab-\sum_{p\in A\cap B}p^{-2}
 +\sum_{p\in A\cap B,\ p\mid i-j}1/p .
$$
Difiere a lo sumo en $tr+2r$ para $i\ne j$. En el mismo origen la fórmula es exacta en esperanza. Así se cumple la comparación con la fórmula prima simultáneamente con error $o(|P|^2/T)$, ya que $|P|\ge t n^u$. Es la escala agregada de redondeo de la **banda entera**. No se garantiza el error de una clase por pareja individual ni el error proporcional al tamaño de cualquier subgrupo diminuto.

**Qué distingue a las clases.** En el salto $h=p<T$ los indicadores de ese primo en posiciones separadas por $p$ del modelo tienen producto medio $1/p^2$. En una órbita auténtica son idénticos y la media es $1/p$ salvo $1/T$. Más aún, para un primo fijado en cada $n$, por Markov la probabilidad de que el producto medio del modelo en ese salto alcance $1/(2p)$ es a lo sumo $2/p$. Esta separación coexiste con todos los controles anteriores. La diagonal se pierde al tolerar el error agregado. El ejemplo no proporciona residuos para W. Una mejora tendría que explotar, por ejemplo, la conservación de esa diagonal a escala individual al variar simultáneamente el salto y la etiqueta.

## 5. Verificación local

Desde este directorio, con Python 3, sin dependencias.

* `python3 -B verificar.py` dio código 0 y `CONTROL_OK comparaciones 13230 átomos 1600 margen 0.0624492268913`. El recibo local de `packet_gate.py run` registra 1,32 segundos, con límites de diez segundos y 2 GB.
* `python3 -B -O verificar.py --self-test` dio código 10 y `VIOLATION: diagonal 127 (0, 0, 0) 5 5 26/127 0` al suprimir el término del primo que divide el salto.

Se recorren $T=127,17,61$, primos $5,7,11$, todas las clases de los dos primeros y $0,1,10$ del tercero, comienzos $0,5,35,T$, las seis parejas en el orden de la lista y los siete grupos no vacíos. Se contrastan las cotas intermedias de (1), (2) y la varianza (3) sobre prefijos. El margen estricto se evalúa aparte con parámetros racionales abstractos, $t=1/4$, $k=5$, $a_0=t$, $\rho=r=\eta=\lambda=10^{-7}$ y $1/T$ mayorado por $r$. Para la ley se enumeran todos los átomos con primos $5,7$ y dos posiciones o $7,11$ y cuatro posiciones, y cada $m$ entre dos y el menor primo, ambos incluidos. Se prueban marginales, parejas y costes hacia la primera posición. Son controles finitos, sin certificación de los límites. No se ha ejecutado Lean, auditoría del proyecto ni revisión entre familias.
