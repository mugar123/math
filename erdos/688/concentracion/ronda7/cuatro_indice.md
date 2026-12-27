# Cuatro clases con tolerancia proporcional al módulo mayor

Con las hipótesis de `cuatro_fusiones.md`, $c=9/25$, tolerancia $B\max(p,q)$, $B=n^b$ y $b=219/1000$, aleatorizamos independientemente las fases hasta $\sqrt n$. Con probabilidad $1-o(1)$ se tiene
$$
 W_A/n>\log(25/9)-1+0,0002
$$
uniformemente respecto de las demás fases y de los conjuntos de llegada.

En cada fila $q$ de exponente $x\in[c,0,56]$ usamos los testigos menores con exponentes entre
$$
 a=\max(c,(5b+x)/4,x/2+3b/4)+\epsilon,\qquad v=\min(x,1-x),
$$
si $a<v$. La meta es la cuenta salvo traslación de `cuatro_fusiones.md` §2, con cuatro escalas $P_i$, $V=\prod P_i$, $R=\min P_i$, $D=2Bq$. Exigimos las seis tolerancias individuales respecto a un lugar común y, como antes, excluimos la concurrencia total. Las escalas satisfacen $D=o(R^2)$ pues $2a-x-b\ge b/2$. La concurrencia parcial y el rango dos cuestan $\ll n^{o(1)}D^3/R$, absorbido en $V n^{-\eta}$ para cierto $\eta>0$ pues $3(x+b)-(x+4a)\le-4\epsilon$.

En rango tres ordenamos $P_1\le P_2\le P_3\le P_4$ y conservamos la notación de los menores $D_i=g p_i$ de `cuatro_anclas.md`. Por las seis tolerancias:
$$
 |j_3|\ll BP_3/P_1,\quad |j_4|\ll BP_4/P_1,\quad
 |k_3|\ll BP_3/P_2,\quad |k_4|\ll BP_4/P_2,\quad
 |m_3|,|m_4|,|b_{34}|\ll B,\quad |a_{34}|\ll BP_4/P_3,
$$
donde $a_{34},b_{34}$ son los coeficientes del encuentro 34 llamados $a,b$ en aquella nota. En ambas familias de menores $U_iX-V_iY=g p_i$ tenemos
$$
 |U_i|\ll B^2P_4/P_3,\qquad |V_i|\ll B^2.
$$
Para $i=1,2$ sea $l=3-i$. Los radios del rectángulo de $X,Y$ son, salvo constantes, $H=BP_3/P_l$, $J=BP_4/P_l$, y $A_i=HJ$. Sea $h_i=\gcd(U_i,V_i)$ y $M_i=\max(H|U_i|,J|V_i|)$. Por la misma suma por divisor común de `cuatro_relativa.md` §3,
$$
 \sum_{a_{34},b_{34},m_3,m_4} h_i/M_i
 \ll n^{o(1)}\sqrt{B^4P_4/(P_3 A_i)}
 = n^{o(1)} B P_l/P_3.
$$
La estimación cuadrática del número de vectores por retículo, sumando en los cuatro coeficientes y en $g$ dentro de una franja diádica, queda por tanto
$$
 \ll n^{o(1)}\left(A_i^2 P_i B P_l/P_3 + A_i B^4P_4/P_3\right).
$$
El primer sumando se obtiene al sumar el cuadrado de la cota de área $(h_i/G) A_i\min(1,GP_i/M_i)$ sobre los múltiplos de $h_i$ con $G\le|g|<2G$, usando el mínimo una sola vez. El segundo cuenta los pares colineales. La razón del segundo al primero es $B P_l/(P_i P_3)\ll B/R=o(1)$.

Aplicando Cauchy a ambos menores y sumando en las franjas, el coste dividido por $V$ queda
$$
 \ll n^{o(1)}\frac{A_1 A_2 B P_1 P_2}{P_3 V}
 =n^{o(1)}\frac{B^5 P_4}{P_1^2 P_2^2}
 \le n^{5b+x-4a+o(1)}\le n^{-4\epsilon+o(1)}.
$$
Esto prueba el ahorro requerido.

Ahora usamos exactamente las dos marcas por índice de `cuatro_relativa.md` §4, con las tolerancias presentes y los nuevos extremos del intervalo testigo. La probabilidad de cero testigos por posición es $a/v+o(1)$ y la de uno es $(a/v)\log(v/a)+o(1)$. La estimación de expectativas de las ternas prohibidas y la concentración son idénticas. Haciendo $\epsilon$ arbitrariamente pequeño, obtenemos en probabilidad
$$
 W_A/n\ge\int_{c}^{0,56}
 1_{a<v}\left[1-\frac a v\left(1+\tfrac12\log(v/a)\right)\right]\frac{dx}x-o(1)
$$
con $a$ tomado en $\epsilon=0$. El certificado `verificar_indice.py` toma 5000 subintervalos con el máximo de $a$, el mínimo de $v$ y el mínimo de $1/x$ en cada uno. Usa la monotonía de la expresión entre corchetes en $v/a\ge1$ y la cota logarítmica de `cuatro_relativa.md`, obteniendo más de $0,0218918$ para la integral.
