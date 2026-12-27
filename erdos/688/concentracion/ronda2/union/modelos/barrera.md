# B-13 · Barrera de las longitudes, las intersecciones y las proyecciones modulares

Esta nota estudia dos recuentos de uniones de clases de primos. La información retenida
incluye las longitudes exactas, que dos filas distintas comparten a lo sumo un punto y
los recuentos de cada fila en una partición espacial y modular. Se determina el orden
del mínimo en este modelo. Las cotas inferiores valen también para las clases de residuos
reales. Las construcciones superiores pertenecen al modelo y no refutan las hipótesis
del proyecto.

Todos los límites son cuando $L$ tiende a infinito. Se usan el teorema de los números
primos, el teorema de Mertens para primos y el postulado de Bertrand. La nota contiene
demostraciones escritas. El archivo `verificar.py` comprueba ejemplos finitos por aritmética
entera.

## 1. LocalUnion

Sean $L$ entero, $p=L^{\alpha+o(1)}$, con $1/2<\alpha<2/3$ fijo, y $K=L/p$.
Para cada primo $p<q\le L$ se fija arbitrariamente una clase módulo $q$ y se toma la fila
$E_q$ de todos sus puntos en $[1,L]$. Escribimos $k_q=|E_q|$, que vale $\lfloor L/q\rfloor$
o $\lceil L/q\rceil$. Tomemos enteros positivos $B,W$ con
$$ BW\sqrt L=o(K^2). $$
La partición espacial será $I_j=\{x\in\mathbb Z:jL/B<x\le(j+1)L/B\}$, para $0\le j<B$.
Cada celda es un $I_j$ intersectado con una clase módulo $W$.

Consideremos familias $E'_q\subset[1,L]\cap\mathbb Z$ indexadas por **todos los mismos primos**,
con las dos restricciones

1. $|E'_q\cap E'_{q'}|\le 1$ si $q\ne q'$.
2. En cada celda $C$ se cumple $|E'_q\cap C|=|E_q\cap C|$ para cada $q$.

Entonces, uniformemente en todas las clases iniciales,
$$ \min_{(E'_q)}\left|\bigcup_q E'_q\right|=(1+o(1))K^2. $$

Las filas originales satisfacen ambas restricciones porque $p^2>L$. Esto da la cota inferior
incondicional $(1-o(1))(L/p)^2$ para las uniones reales. La cota superior se refiere al
modelo relajado. Si $\alpha=9/16$ y $L^9<p^{16}$, vale cualquier $BW\le L^{3/8-\eta}$
con $\eta>0$ fijo. El mínimo del modelo es $L^{7/8+o(1)}$.
En cambio, por Mertens para primos,
$F(L,p)=(\log(1/\alpha)+o(1))L$. El coste de redondeo es a lo sumo $\pi(L)=o(L)$.
El lado derecho de LocalUnion es lineal en todo el rango expuesto.

### Cota inferior

Fijemos $\delta>0$. En $(p,(1+\delta)p]$ hay $s\sim\delta p/\log p$ primos por el teorema
de los números primos. Conservamos exactamente $k=\lfloor K/(1+\delta)\rfloor$ puntos
de cada fila en esta franja. Sean $d_x$ las multiplicidades tras este recorte. Para
$U=|\bigcup_q E'_q|$ se tiene
$$
s^2k^2=(\sum_x d_x)^2\le U\sum_x d_x^2\le U(sk+s(s-1)).
$$
El último paso cuenta las intersecciones de pares distintos. Por tanto
$U\ge sk^2/(k+s-1)$. Esta desigualdad finita vale para cualquier franja con $s\ge1$
y $k\ge1$. Como $k/s\to0$, el límite inferior de $U/K^2$ es al menos
$(1+\delta)^{-2}$. Se deja tender $\delta$ a cero.

### Construcción

Para un grupo de primos $q>Q$ de cardinal $s_Q$, pongamos
$$
J_Q=\left\lceil\frac{L}{QBW}\right\rceil,\qquad R_Q=BWJ_Q.
$$
Para $L$ grande, $W<p$, pues $K^2/\sqrt L=o(p)$ por $\alpha>1/2$.
Cada celda contiene a lo sumo $J_Q$ puntos de $E_q$, ya que al fijar un residuo
módulo $W$ los puntos de la fila quedan separados por $qW$.
La desigualdad usa que $I_j$ es abierto por la izquierda.

Escojamos un primo $m_Q\ge\max(R_Q,\sqrt{s_Q})$. En $\mathbb F_{m_Q}^2$ tomamos
$s_Q$ rectas distintas $y=u_q x+v_q$, una por primo, entre las $m_Q^2$ posibles.
Solo se usan $R_Q$ abscisas, repartidas en $BW$ paquetes de $J_Q$ abscisas, uno
por celda. Para cada $q$ y cada celda $C$ escogemos $|E_q\cap C|$ abscisas distintas
del paquete de $C$ y marcamos los puntos correspondientes de la recta. Dos rectas
de un grupo tienen a lo sumo un punto común. Grupos diferentes usan planos disjuntos.
El número de puntos disponibles del plano restringido es $R_Qm_Q$, con el mismo
número en cada celda.

* Grupo inicial. Tomamos $Q=p$ y $m=m_p$ el menor primo $\ge R_p$.
  Como $BW=o(K)$ y $K\to\infty$, el teorema de los números primos da
  $R_p\sim m\sim K$. Ponemos en este grupo todos los $q$ con $p<q\le m^2$.
  Caben en las $m^2$ rectas y el coste es $(1+o(1))K^2$.
  Se tiene $p=o(m^2)$ por $\alpha<2/3$, y $m^2=o(L)$ por $\alpha>1/2$.
* Cola. Para $Q=2^i m^2<L$, $i\ge0$, agrupamos los $Q<q\le\min(2Q,L)$.
  Como $s_Q\le Q$, por Bertrand podemos tomar
  $m_Q\ll R_Q+\sqrt Q$. Aquí $L/Q\le\sqrt Q$ para $L$ suficientemente grande
  porque $m^3\ge L$ y de hecho $m^3/L\to\infty$. Además $BW=o(K)=o(m)$.
  Así $m_Q\ll\sqrt Q$ y el coste de cada plano es
  $O(L/\sqrt Q+BW\sqrt Q)$. Las dos sumas geométricas dan
  $O(L/m+BW\sqrt L)=o(K^2)$.

Se dispone en total de $U_*=(1+o(1))K^2=o(L)$ puntos, exactamente $U_* /(BW)$
por celda. En $[1,L]$ cada celda tiene al menos $\lfloor L/(BW)\rfloor$ enteros.
Asignamos inyectivamente etiquetas enteras de la celda adecuada a todos los puntos.
Las etiquetas de las marcas de cada recta forman $E'_q$. Se cumplen las dos condiciones
y la unión tiene a lo sumo $U_*$ puntos.

## 2. OneEighth, primos entre las potencias 0,75 y 0,99

Sean $P=L^{3/4}$, $X=L^{99/100}$, $A_L=L/\sqrt{P\log P}$ y $R=BW$.
Tomamos ahora exactamente los primos $P<q\le X$ y aplicamos las mismas dos
restricciones de la sección 1. Llamemos $U$ al mínimo de la unión en este modelo.

Si $R\le L^{13/100}$ se cumple
$$ U\asymp A_L\asymp L^{5/8}/\sqrt{\log L}. $$
Si $R=o(L^{13/100})$ podemos dar constantes explícitas
$$ (1-o(1))A_L\le U\le (2\sqrt 3+o(1))A_L. $$
Incluso para $R\le L^{1/2-\eta}$ y $\eta>0$ fijo se tiene $U=o(L)$.
El valor exigido en OneEighth es $L/8$.

### Cota inferior para las filas reales y para el modelo

Un par ordenado de puntos distintos puede aparecer en una sola fila. Así
$$
U(U-1)\ge\sum_{P<q\le X} k_q(k_q-1)
=L^2\sum_{P<q\le X}q^{-2}+O\left(\sum_{P<q\le X}L/q\right).
$$
Todas las sumas sobre $q$ recorren primos. El error es $O(L)$ por Mertens.
Por sumación parcial y el teorema de los números primos,
$$
\sum_{q>P}q^{-2}
=-\frac{\pi(P)}{P^2}+2\int_P^\infty\frac{\pi(t)}{t^3}\,dt
=\frac{1+o(1)}{P\log P}.
$$
En efecto, la integral de $1/(t^2\log t)$ entre $P$ e infinito es
$(1+O(1/\log P))/(P\log P)$ por integración por partes. La cola desde $X$
es despreciable y $L=o(A_L^2)$. Esto prueba la cota inferior.

### Construcción en planos por franjas

Partimos en franjas $Q<q\le\min(4Q,X)$, con $Q=4^i P<X$ y $i\ge0$.
En cada una usamos la construcción de la sección 1. Se cumple
$$ R_Q=R\left\lceil L/(QR)\right\rceil \le L/Q+R,\qquad
s_Q\le\pi(4Q)-\pi(Q)=(3+o(1))Q/\log Q. $$
El error es uniforme para $Q\ge P$, pues $P\to\infty$. Si $R\le L^{13/100}$,
entonces $R_Q\le L^{1/4}+L^{13/100}=o(\sqrt{P/\log P})$.
Tomando el primer primo mayor o igual que $\sqrt{\pi(4Q)-\pi(Q)}$ se tiene
$$ m_Q=(\sqrt 3+o(1))\sqrt{Q/\log Q} $$
uniformemente. Esta elección cubre también la última franja incompleta. Así
$$
\sum_Q R_Qm_Q
\le (\sqrt3+o(1))\left(
L\sum_Q \frac1{\sqrt{Q\log Q}}+R\sum_Q\sqrt{Q/\log Q}\right)
\le(2\sqrt3+o(1))\left(A_L+R\sqrt{X/\log P}\right).
$$
En la última desigualdad se suman dos progresiones geométricas de razón $1/2$,
en sentidos opuestos. La razón entre el segundo término y el primero es
$R\sqrt{PX}/L=R/L^{13/100}$. Esto demuestra las afirmaciones más precisas.

Si $R\le L^{1/2-\eta}$ puede ocurrir que $R_Q>\sqrt{s_Q}$. Por Bertrand
escogemos $m_Q\ll R_Q+\sqrt{Q/\log Q}$. El coste adicional total es
$$ O\bigg(\sum_Q R_Q^2\bigg)
=O\big((L/P)^2+R^2\log L\big)=o(L). $$
También $R\sqrt{X/\log P}=o(L)$. En ambos regímenes, cada celda recibe
la misma cantidad de puntos disponibles y se puede etiquetar como en la
sección 1. La condición $W<P$ se cumple en todo el rango.

## 3. Significado y limitación

Las proyecciones de cada fila a los divisores de $W$ y las sumas de Fourier de la fila
a frecuencias $h/W$ se conservan exactamente, incluso en cada $I_j$ por separado.
Para frecuencias $h/W+\theta$ la diferencia entre las sumas de Fourier correspondientes
sobre toda una fila está acotada por $2\pi |\theta|L k_q/B$, emparejando los términos
en su propia celda. Este hecho solo afecta a las sumas de las filas, no a las de la unión.

Por tanto, para forzar una cota lineal se necesita información que no se deduzca solo
de los recuentos en estas celdas y de la unicidad de la intersección de dos filas.
Las etiquetas del modelo no tienen por qué estar separadas por $q$ en la recta de $q$.
No se conservan todos los módulos simultáneamente ni los espectros completos.
La construcción es compatible con que tanto LocalUnion como OneEighth sean verdaderas.

## 4. Certificados finitos del modelo

Ejecutar `python3 verificar.py` con las comprobaciones de Python activas. La criba
cuenta $\pi(v)$ en los cocientes $v=\lfloor L/i\rfloor$. Al tratar un primo $d$, se
eliminan los enteros compuestos de menor factor $d$ restando de la cuenta en $v$
la cuenta en $\lfloor v/d\rfloor$ menos la cuenta en $d-1$. El orden decreciente
de $v$ emplea los recuentos de la etapa anterior. El conjunto de cocientes es
estable bajo la operación $v\mapsto\lfloor v/d\rfloor$ cuando $v\ge d^2$.

* En LocalUnion, $L=10^9$, $p=115499$, $B=10$, $W=30$. La identidad
  $F=\sum_{i=1}^{\lfloor L/p\rfloor}(\pi(\lfloor L/i\rfloor)-\pi(p))$
  da $553515712$. Un solo plano de orden $8707$ con $8700$ abscisas basta para
  los $50836621$ primos. La unión del modelo ocupa a lo sumo $75750900$ enteros,
  frente al objetivo de $122325973$.
* En OneEighth, $L=2^{28}$, $P=2^{21}$, $B=3$, $W=30$. Se usan cuatro planos de
  órdenes $641,1229,2357,2657$ con $180,90,90,90$ abscisas, respectivamente.
  La última franja incluye incluso los primos entre $X$ y $L$ para obtener una
  cota superior. El mínimo del modelo está entre $45399$ y $677250$ enteros,
  frente al objetivo de $33554432$. La cota inferior usa
  $\sum_{k=2}^{\lfloor L/P\rfloor} 2(k-1)(\pi(\lfloor L/k\rfloor)-\pi(P))$
  pares ordenados. El extremo superior $X$ no afecta a esta expresión porque
  $X>L/2$ en el ejemplo.

Los certificados comprueban las dimensiones y las capacidades de la construcción,
sin enumerar una por una sus marcas. La barrera asintótica se obtiene de las pruebas
de las secciones 1 y 2, independientemente de los ejemplos.
