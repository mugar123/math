# Potencias cortas en una vecindad métrica de un conjunto de productos

27 de diciembre de 2026. Argumento de muestreo al estilo de Croot y Sisask para una conclusión del tipo de [Breuillard, Green y Tao, §5, en particular el teorema 5.3](https://arxiv.org/abs/1110.5008). La finalidad es que el error métrico dependa de la potencia deseada, sin depender de las constantes de recubrimiento. No se presupone que una bola admita un recubrimiento uniforme por bolas de la mitad de radio.

## Lema

Sean $G$ un grupo con métrica biinvariante $d$, $\epsilon\ge 0$, $m\ge 1$ un entero y $U,X$ dos conjuntos finitos no vacíos en $G$. Supóngase que los elementos de $U$ están a distancias mutuas estrictamente mayores que $2\epsilon$ y que existen cubiertas por bolas cerradas de radio $\epsilon$

* de $UX$ con conjunto de centros $P$, donde $|P|\le C_1|U|$,
* de $(XX^{-1})^m U$ con conjunto de centros $Z$, donde $|Z|\le C_2|U|$.

Podemos tomar $C_1,C_2\ge 1$. No hace falta separación en $X$. Sea $k=\lceil 16m^3 C_2^2\rceil$. Entonces hay $Y\subset X$ con $|Y|\ge |X|/(2 C_1^k)$ tal que

$$
 \forall\,g\in (YY^{-1})^m,\qquad d(g,U^{-1}U^2 U^{-1})\le 6m\epsilon .
 \tag{1}
$$

Las potencias de $XX^{-1}$ y $YY^{-1}$ incluyen todos los productos más cortos porque ambos conjuntos contienen la identidad.

## Demostración

Para una lista $\mathbf u=(u_1,\ldots,u_k)\in U^k$ y un radio $r\ge0$, ponemos

$$
 F_r(w)=\frac{1}{|U|}\sum_{u\in U}1[d(uw,U^2)\le r],
 \qquad
 F_r^{\mathbf u}(w)=\frac1k\sum_{i=1}^{k}1[d(u_iw,U^2)\le r].
$$

Tomamos los $2m$ radios $(6j+1)\epsilon,(6j+5)\epsilon$, $0\le j<m$, y los contamos con multiplicidad. Llamemos buena a una lista si

$$
 \mathcal E(\mathbf u)=\frac1{|U|}
  \sum_r\sum_{z\in Z}|F_r^{\mathbf u}(z)-F_r(z)|^2\le \frac{1}{16m^2 C_2}.
$$

Con entradas independientes y uniformes en $U$, cada sumando tiene esperanza a lo sumo $1/(4k)$ por la varianza de la media. Luego $\mathbb E\mathcal E\le m C_2/(2k)\le 1/(32m^2 C_2)$. Al menos la mitad de las listas son buenas.

Fijamos para cada punto de $UX$ un centro $p$ que lo cubre. A cada lista buena $\mathbf u$ y a cada $a\in X$ asociamos la lista de centros $(p(u_i a))_i$. Para $a$ fijo se recupera $\mathbf u$ por separación. Así, algún patrón de centros es producido por al menos $|X|/(2 C_1^k)$ elementos distintos de $X$. Sean $Y$ esos elementos y $\mathbf u(a)$ sus listas buenas. Para $h=a b^{-1}$ con $a,b\in Y$ tenemos

$$
                 d(u_i(a)h,u_i(b))\le 2\epsilon \quad(1\le i\le k).
 \tag{2}
$$

Para cada $w\in (XX^{-1})^m U$ fijamos un centro $z(w)\in Z$ que lo cubre. Sean $0\le j<m$, $r=6j\epsilon$, $h=a b^{-1}$ como antes, y $w\in (XX^{-1})^{m-1}U$. Por (2),

$$
 d(u_i(a)z(hw),u_i(b)z(w))\le4\epsilon.
$$

En particular

$$
 \begin{aligned}
 F_r(w)&\le F_{r+\epsilon}(z(w)),\\
 F_{r+\epsilon}^{\mathbf u(b)}(z(w))
    &\le F_{r+5\epsilon}^{\mathbf u(a)}(z(hw)),\\
 F_{r+5\epsilon}(z(hw))&\le F_{r+6\epsilon}(hw).
 \end{aligned}
$$

Para $s\ge0$ escribimos $e(\mathbf u,s,z)=|F_s^{\mathbf u}(z)-F_s(z)|$ y $E(\mathbf u,s)=|U|^{-1}\sum_{z\in Z}e(\mathbf u,s,z)$. Las tres desigualdades dan

$$
 F_r(w)-F_{r+6\epsilon}(hw)
 \le e(\mathbf u(b),r+\epsilon,z(w))+
     e(\mathbf u(a),r+5\epsilon,z(hw)).
 \tag{3}
$$

Al promediar (3) sobre cualquier traslación izquierda de $U$ dentro de $(XX^{-1})^{m-1}U$, los dos mapas $w\mapsto z(w)$ y $w\mapsto z(hw)$ son inyectivos por separación. Cada error medio está acotado por $E(\mathbf u,s)\le \sqrt{C_2\mathcal E(\mathbf u)}\le1/(4m)$ por Cauchy–Schwarz, para la lista y el radio correspondientes. Para $h_1,\ldots,h_m\in YY^{-1}$ promediamos sucesivamente sobre $h_j\cdots h_1 U$ empezando por $U$ para $j=0$. Como $F_0$ vale uno sobre $U$, queda

$$
  |U|^{-1}\sum_{w\in U}F_{6m\epsilon}(h_m\cdots h_1 w)\ge\tfrac12.
$$

Así, para $g=h_m\cdots h_1$, algunos $u,w\in U$ cumplen $d(ugw,U^2)\le6m\epsilon$. La biinvariancia da (1). $\square$

## Iteración

Supóngase que $A=A^{-1}$ contiene la identidad, $X\subset A$ tiene tamaño al menos $c n$ y sus puntos son mutuamente distantes más de $2\epsilon$. Si $A^{2m+2}$ admite una cubierta por $C n$ bolas de radio $\epsilon$, entonces para cualquier entero fijo $L$ se construyen $U_0,\ldots,U_L\subset A^2$ de tamaño $\Omega_{c,C,m,L}(n)$ y con la misma separación, tales que

$$
  (U_{i+1}\cup U_{i+1}^{-1}\cup\{1\})^m
   \subseteq \{g:d(g,U_i^{-1}U_i^2 U_i^{-1})\le6m\epsilon\}.
$$

En efecto tomamos $U_0=X$. En cada paso usamos el lema con $U=U_i$ y el mismo $X$, dado que $U_iX$ y $(XX^{-1})^m U_i$ están en $A^{2m+2}$. Elegimos $b\in Y$ y ponemos $U_{i+1}=Y b^{-1}\subseteq YY^{-1}\subset A^2$. La separación se hereda de $X$ y el lema da la inclusión. El error no se acumula en el paso de un nivel al consecutivo.
