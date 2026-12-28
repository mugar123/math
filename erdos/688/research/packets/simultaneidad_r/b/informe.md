# B-383 · B · Cuánta información sobre el segundo primo necesita un salto marcado

**B, Codex.** 28 de diciembre de 2026. Base `2b01329c7f35657ca8dfefb637ff585ea6e7baf6`, versiones 179/16/376. Reserva `1b1542245f5d6f8db1987da85793dd2dec110593`, catálogo 377. Prueba escrita.

**Resultado.** Mantengo el sitio, un primo $p$ que pasa por él y el mismo $r$ para todos los $p$ de ese sitio en la fila estudiada. La diferencia $h=p'-p$ con otro primo incidente da un salto $k(p+h)r$ casi siempre marcado si falla (D4). Si se intercambia $h$ entre visitas de la misma fila, incluso conservando un color de la visita entre $n^{.0009}$ posibles en la forma precisa de §1, la probabilidad de superar $L$ baja a lo sumo a $b/L+o(1)$. Hay un ahorro de potencia para los errores de dispersión. **El intercambio puede perder la incidencia de $p'$ y no demuestra (D4)**. La idea de ensayar la diferencia de dos primos incidentes sobre mi estimación de desplazamientos la sugirió D.

## 1. Dos leyes con la misma fila, sitio y primer primo

Tomo el [criterio de B-381 D, §4](../../compatibilidad_listas/d/informe.md) y el [balance de B-382](../../paso_exacto/informe.md). Para $n=5^j$ grande, $P,T,S$ son los primos en $(n^{.368},n^{.369}]$, $(n^{.490},n^{.493}]$ y $(n^{.4975},2n^{.4975}]$. Sus masas recíprocas son $a,b,\sigma$, de órdenes $1,1,1/\log n$. Elegida una clase por primo de $P$, sea $d(x)$ su grado en $[1,n]$. Para $q\in T$, $L_q$ contiene los residuos con suma de $d1_{d\le3}$ en esa clase a lo sumo $.05 na/q$. La marca
$$
 m(x)=\sum_{q\in T:\,L_q\ne\varnothing}\frac{1_{x\bmod q\in L_q}}{|L_q|}
$$
se calcula en todos los enteros. Por el resto chino, para cada $r\in S$, cada entero $v$ y cualquier intervalo entero $I$,
$$
 \sum_{i\in I}m(v+ir)\le b|I|+\#T.                                      \tag{B1}
$$
En efecto cada opción cuesta $\le |I|/q+1$ antes de dividir por el número de opciones.

Se elige una clase por cada $r$ y se sortean uniformemente las visitas $(r,x,p)$, con $1\le x\le n$ en las clases de ambos primos. Escribo $s(x)$ para el grado de las clases de $S$. Entonces $V=\sum ds=na\sigma+O(\#P\#S)\sim na\sigma$. Para cada visita escojo $p'$ uniforme entre los **otros** primos de $P$ que pasan por $x$, y pongo $h=p'-p$. Si $d(x)=1$, pongo $p'=p$, $h=0$. El entero $k$ se sortea independientemente, uniforme entre $1$ y $J=\lfloor n^{.12}\rfloor$.

Para cada $r$, colorear arbitrariamente las visitas de su fila con a lo sumo $n^{.0009}$ colores. Se exige que, para cada color y $p$ fijos, las visitas de ese color sean consecutivas entre las de $p$ en la fila, admitiendo el vacío. Por ejemplo se pueden reconocer grupos de etiquetas y tramos distintos para cada etiqueta. Se permite elegir los colores a partir de todas las clases. Denoto por $\widetilde h$ una nueva muestra con la misma ley de $h$ condicionada en $r$ y el color, independiente de la visita y los demás sorteos dados esos dos datos.

**Teorema.** Para cualesquiera clases y colores anteriores y todo $L\ge1$,
$$
 \Pr(m(x+k(p+\widetilde h)r)\ge L)
 \le b/L+\Pr(d(x)=1)+O(n^{-.0001}).                                  \tag{B2}
$$
En cambio, si $\mathcal D_n(P)\to0$ y se escogen las clases minimizadoras de $S$, entonces $\Pr(d(x)=1)=o(1)$ y para todo $L$ fijo
$$
 \Pr(m(x+k(p+h)r)\ge L)=1-o(1).                                      \tag{B3}
$$
En particular los primos auxiliares verdaderos y las diferencias intercambiadas se distinguen con probabilidad tendente a uno tomando $L\to\infty$ suficientemente despacio. Para cada $r$ fijo se conserva la distribución de las diferencias dentro de cada color. La afirmación no pide que un mismo $r$ sirva para todos los sitios.

Para (B3), el segundo término de (D4) implica $\mathbb E_{\rm visitas}(1+m(x))^{-1}=o(1)$ al usar $V/(na\sigma)\to1$. Por (B1) la masa de visitas con $d=1$ y $m\ge L$ es $O(1/L)$, así que los grados uno tienen masa $o(1)$ tomando límites sucesivos. Condicionado en $(r,x)$ el primo $p'$ es uniforme entre todos los incidentes por simetría. Para $k$ fijo, la traslación de cada fila de $(p',r)$ por $kp'r$ conserva la visita salvo a lo sumo $J$ destinos exteriores. La masa de estos últimos es $O(J\#P\#S/V)=O(n^{-.0135})$. La inyectividad sobre el resto prueba (B3).

## 2. Una estimación simultánea para todos los subconjuntos de etiquetas

Fijar cualquier $r$ y escribir su fila $x_i=v+ir$, $0\le i<N$, con $1\le v\le r$ y $N\asymp n^{.5025}$. Sea $X_p(i)$ el indicador de la clase de $p$ en esos índices, extendido periódicamente. Para cada $p$ fijo un intervalo $I_p\subset[0,N)$ que puede depender de $p$. Escribo $e(t)=\exp(2\pi it)$ y
$$
 A_p(t)=\sum_{i\in I_p}(X_p(i)-1/p)e(it).
$$
Una versión de [(D7) de B-382 D](../../paso_exacto/d/informe.md), con los módulos antes de sumar y distintos intervalos, da
$$
 \sup_t\sum_p|A_p(t)|\ll n^{.369}\log n.                               \tag{B4}
$$
Para comprobarlo tomar $Q=n^{.369}$, $U=\lceil 2Q\rceil$ y $c/l$ reducida con $1\le l\le U$, $|t-c/l|\le1/(lU)$ por el palomar. Si $l>1$, para $l\nmid p$ se tiene $\|pt\|\ge\|pc/l\|/2$. La progresión cuesta a lo sumo $1/\|pc/l\|$. Sumando incluso sobre todos los enteros hasta $Q$ no divisibles por $l$ cuesta $O((Q/l+1)l\log(2l))$, al permutar los residuos. Hay a lo sumo un primo con $l\mid p$ y su progresión cuesta $O(N/p+1)$. Los términos de media cuestan en total $O(al)$ porque $\|t\|\ge1/(2l)$. Si $l=1$, poner $\alpha=t-c$. Comparar la clase con cada una de las otras en su propio intervalo. Al igualar longitudes se pierde a lo sumo un término. La fase inicial cambia en módulo a lo sumo $2\pi p|\alpha|$, y para $\alpha\ne0$ la progresión geométrica cuesta $\le1/(2p|\alpha|)$. En cero basta contar. Al promediar en las otras clases y en la propia se paga $O(1)$ por $p$. Esto prueba (B4).

Sea $B$ cualquier conjunto de enteros $0<|h|\le Q$, $D_J(t)=J^{-1}\sum_{k\le J}e(kt)$. En el círculo con medida de probabilidad,
$$
 \left\|\sum_{h\in B}|D_J(ht)|\right\|_2
 \le n^{o(1)}\left(|B|/J+\sqrt{|B|/J}\right).                          \tag{B5}
$$
En efecto, para $F_m(t)=m^{-1}|\sum_{j=0}^{m-1} e(jt)|^2$ se tiene
$$
 |D_J(t)|\le \frac5J\sum_{m=1,2,4,\ldots,\ m\le J} F_m(t).
$$
Escoger la mayor potencia de dos $m\le\min(J,1/(2\|t\|))$, entendiendo infinito en cero. Entonces $F_m(t)\ge4m/\pi^2$ por la fórmula de senos y el mínimo es menor que $2m$. Tras sumar los mayorantes para $ht$, la frecuencia cero tiene coeficiente $O(|B|\log(2J)/J)$. Las demás proceden de productos $uh$ con $0<|u|<J$ y sus coeficientes son no negativos, de máximo $J^{-1}n^{o(1)}$ por divisores. En detalle, para cada $\epsilon>0$ el número de divisores de $l$ es $O_\epsilon(l^\epsilon)$ al absorber $a+1\le2^a$ por $p^{a\epsilon}$ en cada primo grande, y pagar una constante para cada primo restante. Aquí $|uh|\le n^{.489}$. La suma de los coeficientes se evalúa en cero y es $O(|B|)$ por la serie geométrica. Parseval prueba (B5).

Para una función $0\le F\le1$ soportada en $[-N,2N]$ sea
$$
 T_p(h)=\sum_{i\in I_p}(X_p(i)-1/p)\frac1J\sum_{k\le J}F(i+kh).
$$
Aplicando Fourier, (B4), (B5) y Cauchy con $\|\widehat F\|_2\ll\sqrt N$, resulta
$$
 \frac1N\sum_{h\in B}\sum_p |T_p(h)|
 \le n^{.11775+o(1)}\left(|B|/J+\sqrt{|B|/J}\right),                    \tag{B6}
$$
pues $.369-.5025/2=.11775$. En particular,
$$
 \#\left\{0<|h|\le Q:\sum_p |T_p(h)|>N n^{-.001}\right\}
 \le n^{.1175+o(1)}.                                                     \tag{B7}
$$
En efecto se toma ese conjunto en (B6). El primer término se absorbe porque $.11775-.12<-.001$, y el segundo deja $2(.11775+.001)-.12=.1175$. Los valores absolutos permiten restringir los $p$ después de ver $h$, incluso exigiendo que $p+h$ sea primo y pertenezca a $P$.

## 3. Por qué las diferencias excepcionales cuestan poco incluso en la ley original

Aplicar (B7) en cada color de la fila. Tomo por $I_p$ el intervalo desde la primera hasta la última visita de ese color de $p$, incluidos ambos extremos, o el vacío. Para cada $p$ son disjuntos entre colores. Uso $F(i)=1_{m(v+ir)\ge L}$ recortado a $[-N,2N]$. Todos los índices que usaremos caen ahí porque $2JQ=o(N)$.

La unión de excepciones no nulas tiene cardinal $\le n^{.1184+o(1)}$. **Un mismo $h\ne0$ solo puede venir de $\#P$ parejas ordenadas de visitas incidentes en esta fila**. En efecto $p'=p+h$ queda fijado al dar $p$, y sus dos clases de índices coinciden a lo sumo una vez porque $pp'>N$. El número de visitas es $V_r=Na+O(\#P)\asymp N$. Así la probabilidad condicional en $r$ de las excepciones no nulas es
$$
 O(n^{.369+.1184-.5025+o(1)})=O(n^{-.0151+o(1)}).                       \tag{B8}
$$
Esta cuenta ya incorpora la incidencia simultánea con un mismo $r$. Cada pareja cuenta a lo sumo una vez antes de dividir por $V_r$. No se supone que $h$ sea uniforme. Al intercambiar $h$ entre visitas del mismo color se conserva exactamente la probabilidad de esa unión y también la de $h=0$.

Para un color y $h$ fuera de la unión y de cero, la suma de éxitos en ese color, antes de dividir por $V_r$ y promediando en $k$, satisface
$$
\begin{aligned}
 \sum_p\sum_{i\in I_p}X_p(i)\frac1J\sum_{k\le J}F(i+k(p+h))
 &\le \sum_p\frac1p\sum_{i\in I_p}\frac1J\sum_{k\le J} F(i+kh)
       +N n^{-.001}+O(J\#P)\\
 &\le \frac bL\sum_p |I_p|/p+\frac{a\#T}{L}
       +N n^{-.001}+O(J\#P).
\end{aligned}                                                          \tag{B9}
$$
En la primera línea se cambia $i$ por $i+kp$, lo que conserva $X_p$ y cuesta a lo sumo $2k$ aciertos de borde por primo. Se aplica (B7). La segunda usa (B1) sobre cada intervalo trasladado. Esta es la entrada de las columnas reales de $T$.

Promediar (B9) con la probabilidad de $\widetilde h$ dado el color y $r$, sumar en colores y dividir por $V_r$. Los términos principales suman a lo sumo $bNa/(LV_r)$ porque los intervalos son disjuntos para cada $p$. Los errores se cobran una vez por color y son en total
$$
 O\left(n^{.0009}(n^{-.0095}+n^{-.001}+n^{-.0135})\right)=O(n^{-.0001}).
$$
Sumando (B8), el caso cero y promediando en $r$ con pesos $V_r/V$ queda (B2).

**Coste de concentrar la ley de $h$.** Sea $\rho$ cualquier ley condicional de la diferencia dada la visita, con la misma marginal por color y fila que la verdadera. Si fuera de cero y las excepciones $\rho(h\mid r,x,p)\le A\,\Pr(\widetilde h=h\mid r,\text{color})$, el mismo cálculo mayorando antes de (B9) da cota
$$
 \Pr(d(x)=1)+O(n^{-.0151+o(1)})+A\big(b/L+O(n^{-.0001})\big).              \tag{B10}
$$
Bajo el supuesto de (B3), para la ley verdadera ningún $A$ fijo basta, incluso si se tolera una masa total de excepción $o(1)$ bajo esa ley. Tomar primero $n\to\infty$ y luego $L\to\infty$.

## 4. Qué testigos se pierden al cambiar la diferencia

Hay una separación simultánea más precisa que usa los residuos de llegada de cada $q$ y el **mismo** $r$ para todos los incidentes. Escribo $P_x$ para los $p$ que aciertan en $x$. Antes de sortear $\widetilde h$, señalar para cada $p_0\in P_x$ y $1\le k_0\le\lfloor n^{.02}\rfloor$ a lo sumo un $q\in T$ no vacío. Puede ser cualquier testigo de la marca en $x+k_0p_0r$, con su opción $z\in L_q$. Esto da una lista de a lo sumo $d(x)n^{.02}$ registros. Se permiten repeticiones e incluso señalar otras opciones. Las decisiones no ven el nuevo sorteo, que usa solo $r$ y el color de la visita.

Usar **un único** $\widetilde h$ para el conjunto de destinos
$$
 x+k_1(p_1+\widetilde h)r,\qquad p_1\in P_x,\quad 1\le k_1\le J.
$$
Para cada registro y destino contar uno si se alcanza su opción exacta módulo $q$. Alternativamente, contar $1/|L_q|$ por alcanzar cualquier opción de esa lista. En cualquiera de los dos casos, para la suma total $Z$ y
$$
 A=\{d(x)\le n^{.054},\ \widetilde h\ne0,\ -\widetilde h\notin P_x\}
$$
se tiene
$$
 \mathbb E[1_A Z]\le n^{-.0046+o(1)},\qquad
 \Pr(d(x)\le n^{.054},\ -\widetilde h\in P_x)\ll n^{-.0786}.             \tag{B11}
$$

En efecto, para cada fila y color $c$ con $V_{r,c}>0$ visitas, cada valor **no nulo** del nuevo sorteo tiene probabilidad a lo sumo $\#P/V_{r,c}$ por el recuento de (B8), sin exigir que el valor sea excepcional. Al fijar una opción del registro, el entero $D=k_1(p_1+\widetilde h)$ queda determinado por $x+rD\equiv z\bmod q$, porque $r$ es unidad y $|D|\le2JQ$ con $4JQ<q$ para $n$ grande. En $A$, $D\ne0$. Fijado $p_1$, cada divisor positivo $k_1$ de $|D|$ determina $\widetilde h$. Quedan $n^{o(1)}$ posibilidades uniformemente. Promediar en las opciones no aumenta el coste. Así cada registro y $p_1$ cuestan a lo sumo $n^{o(1)}\#P/V_{r,c}$ en esperanza restringida. Al integrar en la visita original, el peso $V_{r,c}/V_r$ cancela el denominador. La suma en colores y en los a lo sumo $n^{.02+.108}$ pares de registro y primo cuesta
$$
 n^{.0009+.02+.108+.369-.5025+o(1)}=n^{-.0046+o(1)}.
$$
Para el segundo suceso basta considerar $d(x)\le n^{.054}$ valores no nulos, lo que deja $.0009+.054+.369-.5025=-.0786$.

Bajo el supuesto de (B3), $A$ tiene probabilidad $1-o(1)$. Para $\widetilde h=0$ ya se vio en §1. El corte en $d$ es [(C3) de B-382](../../paso_exacto/c/informe.md), que [revisé allí](../../paso_exacto/b/revision_c.md). En concreto, $\sum_{d>n^{.054}}d^2\ll n^{.9995}\log^4 n$ y $\sum s^2=O(n\sigma)$ implican la pérdida $o(1)$ por Cauchy. En la alternativa de opción exacta, con probabilidad $1-o(1)$ ni una sola de las elegidas se vuelve a ver entre todos los destinos del ensayo. La segunda alternativa controla el peso, sin excluir cada coincidencia por separado.

## 5. Alcance, control y paso pendiente

El argumento hasta (B10) solo necesita el presupuesto de intervalo (B1) sobre las marcas. (B11) requiere que una llegada a una columna de $T$ sea una congruencia con la misma opción en todos los saltos. En las [modificaciones de B-382 A](../../paso_exacto/a/informe.md) se conserva el recorrido de $P,S$ pero puede fallar la recuperación de $D$ por esa congruencia. Esta observación delimita la prueba. No prueba que cada modificación tenga que infringir (B11).

La asociación de la diferencia al sitio explica por qué el intercambio no da una contradicción. En el ensayo verdadero $p+h$ vuelve a pasar por $x$. Ni siquiera se exige que $p+\widetilde h$ sea primo en el ensayo cambiado. La cota (B10) por sí sola tampoco discrimina bien esta dependencia. Por ejemplo, sin colores, cada diferencia no nula tiene probabilidad $\ll n^{-.1335}$ después del cambio, y en un sitio de grado entre dos y $n^{.054}$ las diferencias originales posibles para un $p$ fijo son a lo sumo $n^{.054}$. El siguiente paso sería acotar las **nuevas** opciones que se pueden captar al restituir la segunda incidencia, comparando el salto con el de otra etiqueta que siga pasando por el mismo sitio. La concentración de (B3) y la dispersión de (B2) corresponden a leyes diferentes. La cota para $E_{C,K}$ y la positividad de (D4) quedan abiertas.

[Control finito](control.py), SHA-256 `96bbacb1c3f273a50d1098e363dc2bb8c58bbc4eacfa730da3f3e4e0f1223750`. En dos filas fuera de las bandas y con listas unitarias libres verifica el recuento de diferencias, los bordes de (B9), la unicidad del producto de (B11) y el promedio intercambiado por dos sumas exactas. No comprueba las estimaciones asintóticas. Con `python3 -B -I control.py` y con `-O` obtuve `CONTROL_OK 252 cortes 115 visitas 76/345 10711/53475`, código 0. Con `--self-test` en ambos modos se reemplaza el intercambio por la ley original y se detecta `VIOLATION: intercambio dentro del color`, código 10. En la reserva pasaron `git diff --check`, `python3 -B tools/check_public.py` (3444 archivos) y `python3 -B research/packets/paso_exacto/comprobar.py` (cinco programas en cuatro modos). Sin ejecución de Lean.
