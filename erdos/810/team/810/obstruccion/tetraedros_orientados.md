# Las dos orientaciones sobreviven en toda proyección con un número acotado de clases

28 de diciembre de 2026. Argumento de investigación sobre Erdős 810. El resultado se refiere a las [esperanzas condicionales acotadas](orientaciones_acotadas.md). También da una restricción intrínseca para tablas propias cualesquiera, sin requisito de arcoíris.

## 1. Dos posiciones que caen cada una en el rectángulo de la otra

Sean $X,Y,I$ partes de tamaño $n$, tras añadir índices vacíos. En una tabla propia sobre $X\times Y$ de colores $I$ escribimos $H\subseteq X\times Y\times I$ para las ternas activas. Todo par de coordenadas determina la tercera si existe. Para cada $x$ escribimos $Y_x$ e $I_x$ para los dos conjuntos de vecinos en $Y$ e $I$, y $M_x\subseteq Y\times I$ para el emparejamiento de la fila. Ponemos
$$
          N(x,u)=|M_u\cap(Y_x\times I_x)|.
$$

**Proposición.** Para $\delta>0$ fijo, si $|H|\ge\delta n^2$ entonces
$$
          \sum_{x\ne u} N(x,u)N(u,x)\ge c_\delta n^4                 \tag{1}
$$
para $n$ suficientemente grande en función de $\delta$. En particular es imposible que todos los emparejamientos densos estén dirigidos por un único torneo de filas, en el sentido de que $N(x,u)>0$ con $x\ne u$ sólo se admita en el sentido $x\to u$ de ese torneo.

**Prueba.** Escribimos $T(y,i)=x$ si $(x,y,i)\in H$. Consideramos cuatro partes disjuntas, copias de $Y,I,Y,I$, con variables $y,i,z,j$ respectivamente. Se toman las caras de un hipergrafo tripartito por cara, de uniformidad tres, según las reglas de la tabla.

| Cara | Fila que determina | Condición |
|---|---|---|
| $yiz$ | $x=T(y,i)$ | $z\in Y_x$ |
| $yij$ | $x=T(y,i)$ | $j\in I_x$ |
| $zjy$ | $u=T(z,j)$ | $y\in Y_u$ |
| $zji$ | $u=T(z,j)$ | $i\in I_u$ |

En cada cara se exige que exista la fila indicada. Un tetraedro se identifica exactamente con una pareja de aristas $(y,i)\in M_x$ y $(z,j)\in M_u$ que caen cada una en el rectángulo de la otra. El número de tetraedros es por tanto $\sum_{x,u}N(x,u)N(u,x)$.

Los tetraedros con $x=u$ son disjuntos por caras. En efecto, $y,i$ determinan $x$ y, conocido $x$, cualquiera de $z,j$ determina al otro porque $M_x$ es un emparejamiento. Las otras dos caras se tratan partiendo de $z,j$. Hay
$$
           \sum_x |M_x|^2\ \ge\ |H|^2/n\ \ge\ \delta^2 n^3
$$
tetraedros de este tipo. Por el [lema de eliminación para hipergrafos de Gowers](https://doi.org/10.4007/annals.2007.166.897), el número total es al menos $c'_\delta n^4$. Las cuatro partes aseguran que toda copia de $K_4^{(3)}$ usa una de cada parte. Al restar los a lo sumo $n^3$ tetraedros con $x=u$ se obtiene (1). $\square$

La prueba vale eligiendo como filas cualquiera de las tres partes de la tabla. Para la aplicación siguiente se mantiene como fila la parte $X$ original.

## 2. Consecuencia para los dos sentidos bajo una partición arbitraria

Volvemos al tablero arcoíris de orden $n$, propio y de densidad al menos $\delta$. Para cada color $i$ se escribe $p_i$ para su biyección parcial de filas en columnas y $S_i$ para su dominio. Denotamos por $A$ la máscara de las celdas ocupadas y por
$$
             U_i(x,u)=1_{x,u\in S_i} A(x,p_i u)
$$
la orientación en ese color. Sea $\chi:X\times I\to[k]$ **cualquier** partición de las incidencias, que se puede extender arbitrariamente fuera de ellas. Como antes se define
$$
       B_i(x,u)=\mathbb E[U_j(x,u)\mid
            \chi(x,j)=\chi(x,i),\ \chi(u,j)=\chi(u,i)],
$$
con $j$ uniforme. En particular se permiten las particiones que distinguen la incidencia, en cuyo caso se conservan exactamente la diagonal y la desigualdad $B_i(x,u)+B_i(u,x)\le1$ fuera de ella.

**Corolario.** Para todo $k$ fijo hay $c_{\delta,k}>0$ tal que, para $n$ grande, se tiene
$$
       \mathbb E_{x,u,i} 1_{x\ne u} B_i(x,u) B_i(u,x)
                    \ \ge\ c_{\delta,k},\qquad
       \mathbb E_{x,u,i} |U_i(x,u)-B_i(x,u)|^2
                    \ \ge\ c_{\delta,k}.                          \tag{2}
$$

En efecto, se toma un valor $a$ que aparece en al menos $\delta n^2/k$ ternas de $H$ y se aplica (1) a la subtabla $H_a$ que forman esas ternas. Para cada pareja de filas $x,u$ ponemos
$$
            J_{xu}=\{i:\chi(x,i)=\chi(u,i)=a\}.
$$
Sea $N_a$ el conteo del apartado anterior en $H_a$. Si se cuenta $(z,j)\in M_u$ en $N_a(x,u)$, se tiene $j\in J_{xu}$ y $U_j(x,u)=1$. Aquí es esencial que en $H_a$ se hayan exigido tanto $z\in Y_x$ como $j\in I_x$. Por ello, si $J_{xu}$ no es vacío,
$$
     \sum_{i\in J_{xu}} B_i(x,u) B_i(u,x)
          \ \ge\ \frac{N_a(x,u)N_a(u,x)}{|J_{xu}|}
          \ \ge\ \frac{N_a(x,u)N_a(u,x)}{n}.
$$
Para $J_{xu}$ vacío los conteos son cero. Se obtiene la primera cota de (2) sumando (1).

Para la segunda, si $x\ne u$ la hipótesis arcoíris da $U_i(x,u)U_i(u,x)=0$ para todo $i$. Las dos orientaciones se condicionan sobre la misma partición de los colores. La esperanza del producto de los dos residuos, tras quitar la diagonal, es entonces
$$
 \mathbb E_{x,u,i}1_{x\ne u}
 (U_i(x,u)-B_i(x,u))(U_i(u,x)-B_i(u,x))
      = -\mathbb E_{x,u,i}1_{x\ne u} B_i(x,u)B_i(u,x).
$$
Cauchy–Schwarz y la simetría en $x,u$ dan la segunda cota de (2).

## 3. Alcance

Se trata de dos índices de color, que se pueden escoger independientemente dentro de una misma clase de la partición de la pareja de filas. Precisamente la exclusión original impide que se tome **el mismo** índice en los dos sentidos fuera de la diagonal. El argumento fuerza una covarianza negativa en el residuo para cada partición de tamaño fijo. No da una cota uniforme cuando $k$ tiende a infinito. La norma de caja pequeña de ese residuo no contradice una covarianza negativa entre los dos sentidos de una misma capa.

## 4. Control finito

En el programa [verifica_tetraedros_orientados.py](verifica_tetraedros_orientados.py) se construyen las cuatro familias de caras, se enumeran los tetraedros que forman y se comprueba la disjunción por caras de los canónicos. También se contrasta el cálculo por emparejamientos y la identidad de covarianzas, con fracciones exactas. Se usan restricciones y reetiquetados del ejemplo cíclico de orden siete, con semilla 81028250. La [salida](verificacion_tetraedros_orientados.txt) corresponde a *python3 -B verifica_tetraedros_orientados.py*. La prueba de una cota asintótica positiva emplea el lema de eliminación y no los conteos de estos órdenes pequeños.
