# B-163 y B-167 · Qué se acepta para los primos por encima de la raíz

Los dos dictámenes cubren el [informe](informe.md) de huella `64ca29e0b7791f6f7235b0c9855a1445427f892a34943caa4929231247cbb5b0` y su [verificador](verificar.py), `af6abbe044b7ec15a804b6f4e3812f50fa6c9fef22553a0a721bdee79cbc61b9`. Se aceptan como pruebas escritas los argumentos de [criba y listas](../../reviews/criba_altos/informe.md) y, con ellos, las conclusiones de la [revisión de la ley y las omisiones](../../reviews/ley_altos/informe.md) en los alcances siguientes.

**Banda fija.** Sean $1/2<a<b<1$ fijos. En los primos $n^a<p\le n^b$ se ofrecen conjuntos $M_p$ de clases. Dada la historia de ofertas previas en un orden fijo, la probabilidad condicional de inclusión de cada clase es a lo sumo $\beta_n n/p^2$ con $\beta_n\to0$ determinista. Se pueden usar ofertas uniformes independientes de tamaño $\lfloor n/(p\log\log n)\rfloor$. La versión que supone únicamente la cota marginal falla incluso con un centro común uniforme.

Tras ver todas las ofertas se elige cualquier subfamilia $C$ de la banda, una clase ofrecida por primo seleccionado y cualquier perfil $H$ de clases libres para un subconjunto de primos hasta $n^a$. Para un entero uniforme en $[1,n]$ sean $D_C,D_H$ sus números de aciertos y $s_C=\sum_{p\in C}1/p$. Entonces
$$
 \|\mathcal L(D_H,D_C)-\mathcal L(D_H)\otimes\operatorname{Pois}(s_C)\|_1=o_{\mathbb P}(1),
 \qquad E D_C^2=s_C+s_C^2+o_{\mathbb P}(1).
$$
Los errores máximos sobre las elecciones tienden a cero en probabilidad. El primer término es la suma de las diferencias absolutas entre masas. Se agrega un error de redondeo en la media. La pérdida de $C$ por entero es $s_C-1+\exp(-s_C)+o_{\mathbb P}(1)$.

**Extremos y huecos.** Si la hipótesis se mantiene en toda banda interior fija, al recortar extremos se conserva la ley conjunta para $C$ en $(\sqrt n,n]$ y $H$ hasta la raíz. El mismo recorte no controla el segundo momento en toda la banda. En $c=0{,}36$, sea $C$ el conjunto de primos altos para los que la clase elegida está en la oferta, y sea $B$ el resto de los altos. Con probabilidad tendente a uno, toda asignación con $h\le n/50000$ tiene $s_C<0{,}062107466$ por (14). Cuando $c\to1/e$ y $h=o(n)$ se exige $s_C=o(1)$.

**Con una condición sobre las demás clases.** En toda la banda alta, si $T=\log^4(2n)$ y $R_*$ recoge las $\lfloor\sqrt n\rfloor$ posiciones con mayor $D_B$, se acepta además (15) bajo
$$
 \frac1n\sum_{x\notin R_*}D_B(x)\min(D_B(x),T)=O(1).
$$
Para cada constante fija en esa cota, con las mismas restricciones a $0{,}36$ resulta $s_C<0{,}021671686$ con probabilidad tendente a uno, uniformemente en la elección. La condición puede fallar. Queda abierta la extensión de (15) sin ella.

En el #688 todas las clases se admiten. La hipótesis de probabilidad permite estudiar las elecciones tras ver las ofertas y no se satisface ofreciendo todo a todos. Esta decisión excluye las observaciones nuevas del §6 de la primera revisión y del §7 de la segunda, que requieren otra revisión. La cota universal permanece en $1/e$.
