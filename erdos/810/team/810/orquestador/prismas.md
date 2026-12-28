# Dispersión de los colores que llegan a un hueco

28 de diciembre de 2026. Consecuencia de la [cota rectangular de octaedros](../../../notes/unbalanced-octahedra.md) para el caso sin hipótesis de producto. Las tablas de prueba pueden ser distintas de la original.

## Cuenta de colisiones

Sean $H$ y $G$ dos tablas en el mismo rectángulo $X\times Y$. La primera es propia y arcoíris en cada rectángulo completo. La segunda sólo asigna una etiqueta a cada posición de un subconjunto del rectángulo. Se permiten repeticiones en filas y columnas. Sean $M_i$ las matrices de los emparejamientos de $H$ y $N_j$ los indicadores de las partes disjuntas de $G$. Pongamos
$$
     D_H=\sum_i |M_i|^2,\qquad D_G=\sum_j |N_j|^2,
$$
donde las barras indican número de celdas. La tabla $H$ usa a lo sumo $s$ colores. No hay restricción sobre el número de colores de $G$ ni sobre $X,Y$.

Para una posición $e=(x,y)$, sea $R_i e=(p_i^{-1}y,p_i x)$ cuando está definida, usando la aplicación parcial $p_i$ de la clase $M_i$. Ponemos
$$
        P(e,j)=\#\{i:G(R_i e)=j\}.
$$
Se cuentan sólo las celdas ocupadas de $G$. Entonces
$$
             \sum_{e,j} P(e,j)^2
                  \le \sqrt{O(H)D_G}
                  \le o_{s\to\infty}(1)\,s\sqrt{D_H D_G},           \tag{1}
$$
con $O(H)$ el número de octaedros ordinarios de $H$.

**Prueba.** En el espacio de matrices $X\times Y$ con producto de Frobenius usemos el operador autoadjunto
$$
             L(B)=\sum_i M_i B^t M_i.
$$
Así $P(\cdot,j)=L(N_j)$. Si $K(B)=\sum_j\langle N_j,B\rangle N_j$, se tiene $\|K\|_{\mathrm{HS}}^2=D_G$ por la ortogonalidad de los $N_j$. Por Cauchy,
$$
               \sum_{e,j}P(e,j)^2=\operatorname{tr}(L^2 K)
                        \le\sqrt{\operatorname{tr}(L^4)D_G}.
$$
Escribamos $r(a,b,c,d)=\operatorname{tr}(M_a M_b^t M_c M_d^t)$. Este número cuenta los rectángulos con patrón de colores $(a,d;b,c)$, incluidas las degeneraciones. Por la identidad $L^2(B)=\sum_{a,b}M_a M_b^t B M_b^t M_a$ y el cálculo de la traza de $B\mapsto U B V$,
$$
             \operatorname{tr}(L^4)
                =\sum_{a,b,c,d}r(a,b,c,d)r(a,d,c,b)
                \le\sum_{a,b,c,d}r(a,b,c,d)^2=O(H).
$$
El segundo patrón está traspuesto, por lo que se usa una desigualdad. La estimación rectangular da la segunda cota de (1).

En particular, si $D_H>0$, $D_G\le C D_H$ y se toma una pareja $(e,i)$ uniforme entre las $D_H$ que tienen $R_i e$ definida, la probabilidad de que $G(R_i e)$ esté definida y coincida con $G(R_k e)$ para un índice $k$ uniforme independiente entre los $s$ posibles es $o(1)$ al crecer $s$. Se completa la paleta con colores vacíos si hace falta y se permite $k=i$. Esta conclusión incluye $G=H$ aun con $|X|,|Y|$ mucho mayores que $s$.

## Tablas densas y listas

En el caso cuadrado de lado $n$ con $s=O(n)$ y $D_G=O(n^3)$ resulta
$$
                   \sum_{e,j} P(e,j)^2=o(n^4),
$$
pues $D_H\le n^3$. Basta, por ejemplo, que cada parte de $G$ tenga tamaño $O(n)$, lo cual incluye cualquier tabla propia y cualquier partición del tablero en bloques de $n$ posiciones. Si $s$ es acotado se puede usar igualmente la cota con el límite superior de paleta $s'=\max(s,n)$. Así para cualquier sistema de listas $B(e)$ con $\sum_e |B(e)|=O(n^2)$, incluso escogido después de ver las dos tablas, se cumple
$$
                    \sum_e\sum_{j\in B(e)}P(e,j)=o(n^3).
$$

Supongamos $G=H$ y $|H|\ge\delta n^2$. Entonces $\sum_{e,j} P(e,j)=\Omega(n^3)$. En efecto es el número de triángulos en el grafo tripartito de las tres proyecciones binarias de $H$. Para una posición ocupada $(u,v)$ y un color $i$ incidente en la fila $u$ y la columna $v$, la posición $e=R_i(u,v)$ aporta una unidad con $j=H(u,v)$. El recuento de triángulos tiene el orden indicado por eliminación, pues las propias ternas de $H$ dan triángulos disjuntos en aristas. La condición arcoíris implica que si $e$ está ocupada sólo hay un sumando, el de su propio color y su lazo. Luego una proporción positiva de los huecos recibe al menos $c n$ pasos desde posiciones ocupadas. Salvo $o(n^2)$ excepciones entre esos huecos, las listas de tamaño fijo captan una fracción evanescente de dichos pasos en media. De forma más precisa, para cualquier $\epsilon>0$ y cualquier tamaño fijo de lista, los huecos con lista que capta al menos $\epsilon n$ pasos son $o(n^2)$.

La denominación de prismas procede del desarrollo de $P(e,j)^2$ para $G=H$. Cada sumando de $P((x,y),j)$ representa las tres ternas $(x,v,i),(u,y,i),(u,v,j)$. Dos de estas configuraciones con los mismos $x,y,j$ tienen como patrón de intersecciones un prisma triangular antes de posibles identificaciones adicionales. La estimación no prueba que cada hueco reciba una proporción lineal de colores distintos. Tampoco da un segundo cruce ocupado para el propio color de una arista.

## Comprobación

El [verificador](verifica_prismas.py) cuenta por dos métodos las multiplicidades y la traza cuarta. Usa 600 tablas propias rectangulares aleatorias, con cada una de ellas como su propia tabla de prueba y con otra tabla propia. Para estas identidades finitas no se necesita la propiedad arcoíris. Se incluye el ejemplo cíclico arcoíris de orden siete. La [salida](verifica_prismas.out) se obtiene con `python3 -B verifica_prismas.py`.
