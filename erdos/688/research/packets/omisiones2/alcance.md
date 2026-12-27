# B-170 · Dónde hace falta controlar el grado de las clases libres

El [informe](informe.md) tiene huella `614dcbd44412aaf79406f4daa4d32c071781cca5f2723a6d07652bd97e49e076`. Se aceptan las conclusiones (1)–(13) con los límites del [dictamen independiente](../../reviews/tapado/informe.md). Se apoya en [B-163 y B-167](../poisson_altos/alcance.md).

Para cada primo mayor que $\sqrt n$ y hasta $n$, se permite ofrecer un conjunto de clases. En cada banda fija $(n^a,n^b]$ interior, la probabilidad condicional de ofrecer cada clase dada la historia de ofertas es a lo sumo $\beta_n n/p^2$ con $\beta_n\to0$ determinista. Tomamos una clase por primo usado. Los conjuntos $H$ de primos hasta la raíz, $B$ de primos altos con clase libre y $C$ de primos altos con clase ofrecida son disjuntos. Pueden elegirse junto con sus clases después de ver las ofertas. Sea $Y_0$ el conjunto de huecos de $H$ y sea $D_A$ el grado de las clases de $A$. Escribimos $s_A=\sum_{p\in A}1/p$.

**Criterio suficiente.** Con $E$ la media en $[1,n]$, se supone que hay un conjunto $R$ de a lo sumo $\sqrt n$ posiciones tal que
$$
 E\big[1_{Y_0\setminus R}1_{D_C>0}D_B\min(D_B,\log(2n))\big]\le K .
$$
Para cada $K$ fijo el número de huecos $h$ de la unión cumple, simultáneamente para todas esas elecciones,
$$
 h/n\ge e^{-s_C}(|Y_0|/n-s_B)-o_{\mathbb P}(1).
$$
La restricción sobre $D_B$ solo se usa en los huecos de las clases bajas que tocan al menos una clase ofrecida elegida. En $0{,}36$, tomando todos los primos permitidos, esto exige $s_C<0{,}021671686$ si $h\le n/50000$, con probabilidad tendente a uno. La escala $\log(2n)$ sustituye a la cuarta potencia del logaritmo en el control anterior. Más generalmente, en cada banda fija se permite el error explícito de (1)–(2) con constantes que pueden depender de los extremos y de la cota del segundo momento.

**Contrastes.** Los [controles del autor](verificar.py) y del [revisor](../../reviews/tapado/control.py) pasaron con Python ordinario y optimizado. El primero detectó la omisión del bloque actual al ocultar los aciertos. El segundo detectó el fallo al omitir el mismo recorte en la función común de la criba. Ambos ensayos devolvieron código 10 en la variante alterada. El ejemplo de §5 separa las hipótesis de momentos. No demuestra una separación frente a cualquier prueba anterior con recorte de extremos.

La condición de probabilidad restringe las listas. Para el problema original quedan sin justificar tanto el paso a clases altas libres como el control del grado en estas posiciones. La propuesta adicional de §7 del revisor está apartada hasta una segunda lectura.
