# Productos métricos sin conmutatividad y cuarta traza

27 de diciembre de 2026. Se usan el [criterio de tetraedros](tetraedros.md) y la [fórmula de la cuarta traza](latentes.md). Este argumento aporta una cota para tablas modeladas en un grupo métrico, sin exigir que el grupo sea abeliano. La cota es sublineal en vez de uniforme. El último apartado distingue el alcance respecto al problema 810.

## 1. Enunciado

Sea $D$ una tabla parcial propia de orden $n$ con a lo sumo $Kn$ colores. Denotaremos por $T_D$ su operador de cruces normalizado por $1/n$, y por $p_a$ la biyección parcial de cada color $a$. Supóngase que todo rectángulo completo es arcoíris. Sean $X_x,Y_y,Z_a$ coordenadas de las filas, columnas y colores en un grupo $G$ con distancia biinvariante. Exigimos que las coordenadas de las filas sean inyectivas y $1$-separadas y lo mismo para los colores. Escribamos $g\sim_s h$ para $d(g,h)\le s\epsilon$, donde $0\le\epsilon\le10^{-4}$. En cada celda activa $(x,y)$ de color $a$ pedimos

$$
                        X_xY_y\sim_1 Z_a .                         \tag{1}
$$

**Proposición.** Uniformemente en estas condiciones, incluso si el grupo y la distancia dependen de $n$,

$$
                         \operatorname{tr}(T_D^4)=o_K(n).
$$

De forma equivalente, el número de parejas de rectángulos con matrices de etiquetas traspuestas entre sí es $o_K(n^5)$.

## 2. Coberturas de productos y conjugaciones

Usaremos la misma observación que en el apartado 2 de [tetraedros.md](tetraedros.md). Para cualquier tabla con (1) y densidad al menos $\delta>0$, existe una pareja de conjuntos de filas y columnas $R,S$ de tamaños lineales, con $\Omega_\delta(n^2)$ celdas y tal que $X_R Y_S$ se cubre por $O_{K,\delta}(n)$ bolas de radio $6\epsilon$. No hace falta la hipótesis arcoíris para este paso. En efecto, el camino $u,v,w,c$ de longitud tres proporciona el producto $Z_{D(u,v)} Z_{D(w,v)}^{-1} Z_{D(w,c)}\sim_3 X_uY_c$. El resto de la prueba con una pareja regular es idéntico. Si simultáneamente $Y_yX_x\sim_1 Z_{D(x,y)}$ en cada celda, la misma pareja sirve para cubrir $Y_S X_R$ con igual radio, pues se pueden invertir los caminos. La afirmación sirve para tablas rectangulares de lados y paleta $O(n)$ y $\Omega(n^2)$ celdas, completando con posiciones vacías.

Supongamos ahora que $U,V$ son dos conjuntos de elementos $1$-separados con $\Omega(n)$ y $O(n)$ elementos cada uno. Supongamos que $UV$ y $VU$ se cubren cada uno con $O(n)$ bolas de radio $24\epsilon$. Para cada $g\in U$ haya un subconjunto $V_g\subset V$ de tamaño $\Omega(n)$ con

$$
                        gv\sim_8 vg\quad(v\in V_g).
$$

**Afirmación.** Para cada $g\in U$ los dos conjuntos

$$
             \{u g u^{-1}:u\in U\},\qquad \{u^{-1}g u:u\in U\}
$$

admiten cada uno una cobertura por $O(1)$ bolas de radio $112\epsilon$.

En efecto, para cada $u\in U$ marcamos todas las bolas de la cobertura de $UV$ que tocan $uV_g$. Como el diámetro de cada bola es menor que uno y $uV_g$ está $1$-separado, se marcan $\Omega(n)$ bolas. Escogemos una familia maximal de $u_i$ con colecciones de marcas disjuntas, de modo que hay $O(1)$ índices. Para cualquier $u$ existen $i$ y $v,w\in V_g$ con $uv\sim_{48} u_i w$. Por biinvariancia, $u\sim_{48}u_i wv^{-1}$, y $wv^{-1}$ conmuta con $g$ salvo error $16\epsilon$. Por tanto $u g u^{-1}\sim_{112}u_i g u_i^{-1}$. Para las conjugaciones por inversos se emplean los conjuntos $V_g u$ y la cobertura de $VU$. Todas las constantes son uniformes en $g$.

## 3. Un centro común para muchas ternas

Para $A,H,B\in U$ definimos

$$
        J(A,H,B)=A H^{-1} B A^{-1} H B^{-1}.
$$

Si dos variables quedan fijas, el conjunto de valores al variar la tercera se cubre por $O(1)$ bolas de radio $224\epsilon$. En efecto, al variar $A$ se conjuga $H^{-1}B$ por $A$, seguido de un producto fijo. Al variar $B$ se conjuga $A^{-1}H$ por $B$, con un prefijo fijo. Al variar $H$ se conjuga $BA^{-1}$ por $H^{-1}$, con prefijo y sufijo fijos. En los tres casos se usan dos veces las coberturas del apartado anterior, invirtiendo una de las imágenes.

Sean ahora $w(A,H,B)\in[0,n]$ con suma $\Omega(n^4)$. **Afirmación.** Existe $J_0\in G$ tal que las ternas con $J(A,H,B)\sim_{1120}J_0$ tienen peso total $\Omega(n^4)$.

Para cada pareja de variables numeramos los centros de su cobertura y a cada terna le asignamos un índice válido en cada una de las tres listas. Por el número acotado de posibilidades, conservamos un peso $\Omega(n^4)$ donde los tres índices son fijos. Quedan tres funciones $\alpha(A,H)$, $\beta(H,B)$ y $\gamma(A,B)$ con valores en $G$, cada una a distancia a lo sumo $224\epsilon$ de $J$ en las ternas conservadas. Retiramos las parejas $A,B$ de peso conjunto menor que $c n^2$, para $c>0$ suficientemente pequeño. Quedan $\Omega(n^4)$ de peso y por tanto $\Omega(n^3)$ ternas.

Fijamos $H_0$ presente en $\Omega(n^2)$ parejas $A,B$ conservadas y hacemos el grafo bipartito de esas parejas. Tras retirar las $B$ de grado menor que $c'n$ para un $c'>0$ suficientemente pequeño, el grafo todavía tiene $\Omega(n^2)$ aristas. Existe $A_0$ de grado $\Omega(n)$ y tomamos $J_0=\alpha(A_0,H_0)$. Para toda $B$ vecina de $A_0$ se tiene $\beta(H_0,B)\sim_{448}J_0$. Para todas las $\Omega(n^2)$ parejas del grafo con $B$ en ese conjunto, se cumple $\gamma(A,B)\sim_{896}J_0$. Cada pareja cuenta con peso conjunto $\ge c n^2$ en las ternas conservadas, dejando variar $H$. En todas ellas $J\sim_{1120}J_0$, como se pedía. Obsérvese que no se ha supuesto ninguna cota sobre el número de bolas que toca una bola de radio comparable.

## 4. De la traza a un conjunto de colores

En caso contrario a la proposición habría $\Omega(n^5)$ parejas de rectángulos con matrices de colores

$$
            \begin{pmatrix}a&d\\b&c\end{pmatrix},\qquad
            \begin{pmatrix}a&b\\d&c\end{pmatrix}.
$$

Para $a,b,d$ dados se necesita

$$
     Z_b Z_a^{-1} Z_d\sim_4 Z_c,\qquad Z_d Z_a^{-1} Z_b\sim_4 Z_c.       \tag{2}
$$

Esto sigue aplicando (1) a los dos rectángulos. La separación determina $c$ de manera única. Para $a,b,c,d$ fijos cada rectángulo queda determinado por la posición de su color $b$, luego hay a lo sumo $n^2$ parejas. Podemos descartar los valores de $b$ que aparezcan en menos de $\eta n$ celdas, para $\eta>0$ suficientemente pequeño. Costaría a lo sumo $(Kn)^3 \eta n^2$ parejas. Quedan $\Omega(n^3)$ ternas distintas $a,b,d$ y podemos fijar $a=a_0$ con $\Omega(n^2)$ parejas $b,d$.

Sustituimos simultáneamente $X_x$ y $Z_z$ por sus traslaciones a la izquierda por $Z_{a_0}^{-1}$, manteniendo (1). En las coordenadas nuevas (2) da $Z_b Z_d\sim_4 Z_c$ y $Z_d Z_b\sim_4 Z_c$. Sobre las parejas obtenidas se forma por tanto una tabla auxiliar de coordenadas $Z_b,Z_d$ y etiqueta $c$. Es propia por la separación, pues igualar $b,c$ obligaría a que dos coordenadas $Z_d$ estuvieran a distancia $\le8\epsilon$, e igual intercambiando los factores. La cobertura del apartado 2 con error $4\epsilon$ da dos conjuntos $U,V$ de coordenadas de colores, cada uno de tamaño $\Omega(n)$, con $UV$ y $VU$ cubiertos por $O(n)$ bolas de radio $24\epsilon$. Cada $g\in U$ tiene $\Omega(n)$ vecinos en $V$ que conmutan con él salvo error $8\epsilon$, por los grados de la pareja regular después de la retirada de vértices malos. Además, por la criba inicial cada color de $U$ ocupa al menos $\eta n$ celdas en la tabla de partida.

## 5. Regreso a los tetraedros

En la tabla de partida restringimos los colores a los de $U$, conservando densidad positiva. Aplicamos la cobertura del apartado 2 con el error $\epsilon$ para obtener $R,S$ de tamaños lineales, con $\Omega(n^2)$ celdas y $X_R Y_S$ cubierto por $O(n)$ bolas de radio $6\epsilon$. Nos quedamos en esta subtabla. Por (4) de [tetraedros.md](tetraedros.md) hay $\Omega(n^4)$ elecciones de una celda activa $(x,y)$ de color $z$ y dos colores $a,b$ presentes en su fila y en su columna. Ponemos

$$
        c=p_a(x),\quad d=p_b(x),\quad u=p_b^{-1}(y),\quad v=p_a^{-1}(y),
        \qquad A=Z_a,\quad H=Z_z,\quad B=Z_b .
$$

Para cada $A,H,B$ hay a lo sumo $n$ elecciones por la propiedad de emparejamiento del color $z$. Aplicamos al número de elecciones el apartado 3 y retenemos $\Omega(n^4)$ con $J(A,H,B)\sim_{1120}J_0$. Tenemos

$$
         X_u Y_c\sim_3 B H^{-1} A,\qquad
         X_v Y_d\sim_3 A H^{-1} B=J(A,H,B) B H^{-1} A.
$$

Fijamos $t$ de la cobertura anterior con $X_uY_c\sim_6 t$ en $\Omega(n^3)$ elecciones. Para ellas

$$
      X_u\sim_6 tY_c^{-1},\qquad
      X_v\sim_{1132} J_0 t Y_d^{-1},\qquad
      H\sim_9 A t^{-1} B.
$$

La última aproximación usa $B H^{-1} A\sim_9 t$. Como $2\cdot1132\epsilon<1$, las condiciones determinan sendos mapas parciales $q(c)=u$, $r(d)=v$ y $s(a,b)=z$ tomando la única coordenada posible en cada caso. Resultan $\Omega(n^3)$ soluciones distintas de (1) de [tetraedros.md](tetraedros.md), pues $a,b,x$ determinan $y=p_{s(a,b)}(x)$. El criterio de eliminación da la contradicción. $\square$

## 6. Por qué las piezas de Gowers y Long no bastan de inmediato

El [teorema 1.9 de Gowers y Long](https://arxiv.org/abs/1904.08732) permite extraer de una tabla con muchos octaedros ordinarios una subtabla densa con modelo métrico a la precisión fijada. No garantiza que la subtabla mantenga muchos octaedros traspuestos. Un ejemplo que ilustra la dificultad, sin hipótesis arcoíris, está formado por dos bloques diagonales de orden $n$ con los mismos $n$ colores de un grupo cuya probabilidad de conmutación tienda a cero. En uno se escribe el producto en orden directo y en el otro en orden inverso. Cada pieza por separado tiene $o(n^5)$ octaedros traspuestos, pero entre las dos se obtienen $n^5$ en una orientación. En efecto, cada rectángulo de la primera admite $n$ copias traspuestas en la otra. Por ello, un argumento que sólo controle cada componente en su propio grupo no excluye una contribución mixta grande. Tampoco se sabe deducir, de la cota $o(n)$ de la proposición, la compacidad uniforme de modos que requiere la [iteración del equipo](../../../notes/block-iteration.md).
