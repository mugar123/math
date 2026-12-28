# A · Comparación para todas las entradas y recuperación desde la curva de cobertura

**B-384. Dos corolarios escritos de [D, §§1–3](../d/informe.md) y [A, §§1–3](informe.md).** Conservo la notación de D para $P,T,S$, los grados $d,s$, las listas deterministas, la marca $m$, el número $V$ de visitas y su ley $\mu$. La primera deducción cambia el límite de talla de la lista y la longitud de los caminos de la versión II. La segunda es también aplicable al resultado original de D.

## 1. Sorteo universal sin hipótesis sobre $M(P)$

Póngase $L=n^{.06}$. Usamos el sorteo común de D con este umbral para la talla de lista. Definimos $C_t(P,Z)$ con la versión II de A, cambiando la longitud de cada camino de siete a dieciséis. Por tanto los ciclos tienen 32 sitios, con saltos alternantes $kpr$ y $\ell q$ y los mismos límites de coeficientes que en II. Se pueden prefijar los representantes activos utilizados por cada visita marcada. Para un conjunto de sorteos de probabilidad $1-o(1)$,
$$
 1-C_t(P,Z)=\mu(u_t=0)+o(1)=\mathbb E_\mu e^{-tm}+o(1)             \tag{U1}
$$
uniformemente para **todas** las entradas $P,Z$ y todo $0\le t\le1$, sin exigir $M(P)=o(1)$. La primera igualdad vale en números absolutos, con error $o(V)$, al restringir visitas y grupos a cualquier subconjunto, incluso seleccionado tras el sorteo.

**Presupuesto sin coste mínimo.** Sea $y(x)$ el número de listas que contienen el residuo de $x$, $\beta=\sum |L_q|/q$, $U=1_{d>0}$ y $G=d-U$. Aquí $\mathbb E$ sin subíndice es la media en $[1,n]$. Por el resto chino
$$
 \mathbb Ey=(1+o(1))\beta,\qquad
 \mathbb E dy=(a+o(1))\beta,\qquad
 \operatorname{Var}y\le(1+o(1))\beta+o(1)\beta^2.
$$

Hay a lo sumo $n^{.493}\beta$ columnas. Para el segundo momento de $y$ las de un mismo primo son disjuntas y el error de redondeo entre primos distintos es $O(n^{-.014}\beta^2)$. Por la definición de lista y $U\le d/4$ en $d>3$,
$$
 \mathbb E U y\le .05a\beta+\tfrac14\mathbb E dy.
$$
Además $\mathbb E G\le\mathbb E d(d-1)/2=a^2/2+o(1)$ y $\mathbb E G^2\le a^2+o(1)$. Así
$$
 \operatorname{Cov}(G,y)\ge(.70a-a^2/2-o(1))\beta.
$$
El coeficiente se separa de cero por $a\to\log(369/368)$. Cauchy con la varianza anterior da $\beta=O(1)$. En particular este argumento no necesita $w_P=o(1)$.

**Omisión de listas grandes.** Por [(C3) de B-382](../../paso_exacto/c/informe.md), uniformemente en todas las clases, $\mu(d>n^{.054})=o(1)$. Se usa solo la cota de grados de su prueba, que depende de [B-253](../../copias_filas/informe.md) y el resto chino. Este último también da $\mu(s>d\log n)\le\sum s^2/(V\log n)=o(1)$. Sea $m_>$ la parte de $m$ con listas de talla mayor que $L$. Por la normalización dentro de cada lista,
$$
 \sum s m_>\ll n\sigma\sum_{|L_q|>L}1/q\ll n\sigma/L,\qquad
 \int\min(1,m_>)\,d\mu\le\mu(d>n^{.054})+O(n^{.054}/L)=o(1).
$$
Así, sustituir $m$ por $m_*=m-m_>$ dentro de la exponencial cuesta $o(1)$ en media para todos los $t$ indicados.

**Comparación con los grupos.** La primera prueba de concentración de D, con $h_x=1$, sigue siendo uniforme hasta $t=0$. El número de entradas de $P$ y la cota del peso de una columna son los mismos. El sorteo sigue activando a lo sumo una columna por primo y su probabilidad de activación conserva la derivada $e^{-t/l}\le1$ con el nuevo umbral. Esta prueba, el recorte de $d$ y la comparación anterior dan la segunda igualdad de (U1).

Para la primera, después de los dos recortes de $d,s$ del párrafo anterior se dispone de las hipótesis de II en toda visita marcada, salvo la nueva talla de listas. Los mismos bloques y copias dan $B_1\le n^{.88+o(1)}, B_2\le n^{.741+o(1)}$. Si quedasen $n^{-.0002}V$ visitas sin agrupar en el subconjunto elegido, extraer la selección compatible en cada bloque izquierdo costaría el factor $1+2n^{.06}$. Quedarían $\ge n^{.9398-o(1)}$ aristas. Con grado mínimo $\delta=n^{.059}$ la poda cuesta a lo sumo $n^{.939+o(1)}$. La prueba de la traza de A, §3, con caminos de longitud dieciséis da una fracción de recorridos defectuosos
$$
 \ll \delta^{-1}(2B_2/\delta)^{1/15}
 \le n^{-.059+(.741-.059)/15+o(1)}=n^{-.203/15+o(1)}=o(n^{-.009}).
$$
Hay otro grupo de $\lceil n^{.009}\rceil$ caminos, contradiciendo el fin de la retirada. No se ha supuesto divergencia de $m$ ni disponibilidad de un segundo primo de $P$ en el sitio. Queda probada (U1).

## 2. Aproximación con coeficientes reales de ambos signos

Para cualquier $\epsilon>0$ existen finitos $0<t_j\le1$ y $c_j\in\mathbb R$ independientes de las entradas y de $n$ tales que, en el alcance de (U1),
$$
 \left|\mathbb E_\mu\frac1{1+m}-\sum_j c_j(1-C_{t_j}(P,Z))\right|
 \le\epsilon+o_\epsilon(1).                                      \tag{U2}
$$
También vale con cualquiera de las versiones originales de D en su alcance $M(P)=o(1)$, pues los $t_j$ son fijos positivos.

Sea $\mathcal F$ el espacio generado por $x\mapsto e^{-tx}$, $0<t\le1$, y cerrado en norma uniforme sobre $x\ge0$. Si contiene esas funciones para todos los exponentes en $(0,A]$, contiene también $x^k e^{-Ax}$ para cada entero $k\ge0$. En efecto $e^{-Ax}((e^{hx}-1)/h)^k$ es combinación de las funciones con exponentes $A-jh$ para $0\le j\le k$, y converge uniformemente al tomar $h\downarrow0$. Para $k\ge1$ el error es a lo sumo $kh\,x^{k+1}e^{-Ax/2}$ cuando $kh\le A/2$, por $x\le(e^{hx}-1)/h\le xe^{hx}$.

El desarrollo de Taylor en $A$ da entonces $e^{-sx}\in\mathcal F$ para $|s-A|<A$, ya que $x^k e^{-Ax}/k!\le A^{-k}$. Iterar con $A=1,3/2,(3/2)^2,\ldots$ cubre todo $s>0$. Por tanto $\int_0^\infty e^{-s}e^{-sx}\,ds=1/(1+x)$ pertenece a $\mathcal F$. Fuera de $[\eta,R]$ se paga $\le\eta+e^{-R}$, y dentro las sumas de Riemann convergen uniformemente por acotación de $(1+x)e^{-\eta(1+x)}$. Integrar una aproximación uniforme de error $\epsilon$ respecto a $\mu$ y aplicar (U1) a sus finitos exponentes prueba (U2).

Al multiplicar la suma de (U2) por $V/(na\sigma)$, minimizar en $Z$ y añadir $M(P)$ se aproxima $\mathcal D_n(P)$ con el mismo error asintótico, pues $V/(na\sigma)=1+o(1)$ uniformemente. Se fija $\epsilon$ antes de hacer crecer $n$. El argumento no limita el tamaño de los coeficientes o el coste de hallar los repartos. No da una cota positiva de (D4).

**Comprobación de exponentes.** En diezmilésimas, la masa tras los conflictos tiene exponente inferior $10000-2-600=9398$, la poda tiene $8800+590=9390$ y el ahorro de traza tras pagar el tamaño de grupo tiene numerador $16\cdot590-7410-15\cdot90=680$ sobre $15\cdot10000$. Se trata de una deducción escrita, sin comprobación adicional de Lean.
