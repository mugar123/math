# B-88 · Precio de las predicciones en particiones

Codex, 26 de diciembre de 2026. Argumento escrito para revisión. Se usa el juego de [OR, §§2–3](../orden/informe.md) con sus [precisiones](../orden/alcance.md).

## Resultado

Sea $S=\sum_p |R_p|$ la masa real en posiciones, $E$ la masa de los turnos fallidos y $W=S-n+h$. Una sola regla determinista, sin datos de la asignación y con la respuesta real después de cada propuesta, da simultáneamente para $1\le j\le J$
$$
 j E\le (j+2)W+(2^{j+1}-j-2)h+\mathcal E_j. \tag{1}
$$
El error explícito se da abajo. Los primeros precios son $3W+h$, $2W+2h$ y $(5W+11h)/3$, más los errores correspondientes.
En particular, el segundo sustituye el término logarítmico de OR por $2h$ al mantener el coeficiente 2.

Para todos los primos $n^c<p\le n$, anunciados una vez cada uno en cualquier orden, sean $s=\log(1/c)$ y $z=h/n$. Si $c$ está separado de cero, la masa de errores en recíprocos de primos cumple
$$
 \sum_{p:\,\widehat a_p\ne a_p}\frac1p
 \le \min\left\{s,\inf_{j\ge1}
 \left[s-1+\frac{2}{j}(s-1+2^j z)\right]\right\}+o(1), \tag{2}
$$
con índices enteros. En particular, si $h=o(n)$ se acierta en masa al menos $1-o(1)$. Bajo cobertura y para **cada** $0<c\le1/e$ fijo, la fracción garantizada es al menos $1/\log(1/c)-o(1)$, también por debajo de $e^{-2}$. En $9/25$ la fracción límite inferior bajo cobertura supera el 97,88 % (por ejemplo, $\log(25/9)<1,021652$, por la serie $2\sum_{k\ge0}(8/17)^{2k+1}/(2k+1)$ y cola geométrica desde $k=10$). Para $c>1/e$ fijo la cobertura es imposible por recuento.

El lado derecho principal de (2), con $s=S/n$, es óptimo en el juego abstracto a escala $n$ cuando los errores auxiliares son despreciables. Las construcciones del final permiten forzar fallos frente a cualquier predictor, incluso de cálculo ilimitado. La optimalidad para clases primas queda abierta.

## Regla y prueba finita

Se conservan los supuestos (2) de OR sobre $r_p,m_p,r$ y su parámetro racional $0<\delta\le1/2$. Escojamos $1\le J\le n$. Usamos
$$
 C=\log(2n^2),\qquad B(m,t)=\frac{Cm/\delta+2\delta t}{1-\delta},
 \qquad \mathcal E_j=2^j B(r,n)+(j+2)2^J\sum_q B(m_q,r_q).
$$

En las posiciones $V$ aún libres contamos con $k(x)$ cuántas propuestas fallidas las incluían. Inicialmente $V=X$ y $k=0$. Para $a=\min(k,j)$ definimos
$$
 v_j(k)=2^a,\qquad w_j(k)=(j+2-a)2^a,\qquad
 d_j(k)=w_j(k+1)-w_j(k)=(j-a)2^a .
$$
Así $0\le d_j\le 2^j$ (pues $b\le 2^b$ para $b=j-a$),
$w_j-d_j=2v_j$, $w_j\le(j+2)v_J$ y $w_j\le2^{j+1}$.
Para una función $f$ escribimos $[f]_R=\sum_{x\in V\cap R}f(k(x))$ antes de la actualización.

Cada celda pendiente $T$ de etiqueta $q$ lleva $F_T=1/n^2$ al inicio, y hay $J$ pesos globales $G_j=1/J$. Al anunciarse $p$ se borran sus pesos y se propone una única celda que minimice, con desempate fijo,
$$
 L(R)=\sum_{T\text{ pendiente}} \frac{F_T[v_J]_{R\cap T}}{2^J m_{q(T)}}
       -\sum_{j=1}^J \frac{G_j[d_j]_R}{2^j r}.
$$
En fallo sean $A,B_*$ las partes libres de la propuesta y de la celda real, respectivamente. En acierto ambas son vacías. Multiplicamos $F_T$ y $G_j$ respectivamente por
$$
 1+\delta\frac{[v_J]_{A\cap T}-[v_J]_{B_*\cap T}}{2^Jm_{q(T)}},
 \qquad
 1+\delta\frac{[d_j]_{B_*}-[d_j]_A}{2^j r}.
$$
Luego se incrementa $k$ en $A$ y se retira de $V$ la celda real, también en acierto. Los factores están en $[1-\delta,1+\delta]$. La suma de los pesos nunca supera 2, pues tras el borrado su cambio es $\delta(L(\widehat R_p)-L(R_p))\le0$. Basta aritmética racional de longitud polinómica en $n$ y en la longitud de $\delta$, por los mismos productos y sumas de OR §3, con $J\le n$ y potencias de a lo sumo $J+1$ bits para $v_J$. La enumeración da tiempo polinómico en esos parámetros.

Aplicamos OR §4, (7), que admite cantidades reales no negativas y usa sólo la cota logarítmica del cociente de pesos, aquí $C$. Para $F_T$ dividimos las dos masas por $2^J$. Cada una queda acotada por $m_q$ y la suma de las segundas por $r_q$ porque los $B_*$ son disjuntos. El incremento de $[v_J]_T$ es a lo sumo $[v_J]_{A\cap T}-[v_J]_{B_*\cap T}$, pues subir un nivel a lo sumo duplica el peso y un acierto sólo retira. Por tanto, justo antes del turno de cualquier celda $T$,
$$
 [v_J]_T\le |T|+2^J B(m_q,r_q). \tag{3}
$$
Para $G_j$ dividimos por $2^j$ y usamos el signo de $G$ en OR, con las masas de $A,B_*$ en ese orden en la notación $a_i,b_i$ de OR. Las cotas son $r,n$ por la misma disjunción. Así
$$
 \sum_{\text{fallos}}([d_j]_{B_*}-[d_j]_A)\le 2^j B(r,n). \tag{4}
$$

El descenso de $[w_j]_X$ en un fallo es exactamente
$2[v_j]_{R_p}+[d_j]_{B_*}-[d_j]_A$. En acierto es a lo sumo $(j+2)[v_J]_{R_p}$. Sumando y aplicando (3) y (4),
$$
 (j+2)n-2^{j+1}h\le 2E+(j+2)(S-E)+\mathcal E_j .
$$
Esto prueba (1). La clave es limitar dentro de cada celda futura la masa libre ponderada, incluso si se concentra en pocas posiciones. Los pesos globales sólo pagan el incremento $d_j$ necesario en cada nivel.

## Primos y uniformidad

Usamos exactamente el recorte de OR §6 con $L=\lceil\log_2 n\rceil$, $\delta=1/L$, $J=\lfloor(\log_2 L)/2\rfloor$ para $n$ grande. A los primos sobre $n/L^4$ se responde cero, ignorando su respuesta. En los demás se usa la regla anterior. La coprimalidad da los parámetros de OR y su cálculo de Mertens y Chebyshev da $B(r,n)+\sum B(m_q,r_q)=O(n/L)$, también con nuestro $C$. La masa recortada y el incremento de $z$ son $O(\log L/L)$, y la redundancia sólo disminuye. Al pasar a recíprocos el redondeo cuesta $O(1/L)$. Sustituyendo $W/n=s-1+z+O(1/L)$, para cada $j\le J$ el error tras dividir por $jn$ es $O(2^J\log L/L)$, uniforme.

Para extender el mínimo a todos los índices, si $i>J\ge2$ entonces $2^i/i\ge 2^J/J$, y el término con $J$ excede al de $i$ a lo sumo en $2(s-1)_+/J$. Esto prueba (2) con error $O(1/\log L)$, conservando el error menor anterior si sólo se usan índices disponibles. Para $z=o(1)$ basta primero fijar $j$ y luego hacerlo arbitrariamente grande. La garantía es necesaria para toda trayectoria de cobertura. Tener pocos errores con retroalimentación no basta para cubrir ni para conocer por adelantado la asignación.

## Optimalidad en particiones

Ahora $s=S/n$, $z=h/n$, $u=W/n=s-1+z$. Sean
$$
 P_b=(z_b,s_b)=(2^{-b},b/2)\quad(b\ge0),\qquad Q=(0,1).
$$
En un bloque de tipo $P_b$ se fuerzan errores de masa $s_b$ por unidad de tamaño. En $Q$ se cubre todo con masa 1, sin exigir fallos.

**Realización finita.** Para mezclas racionales de denominador común $D$ tomamos
$X=[D]\times[N]^2\times([N]\times\{0,1\})^d$ con $d\ge1$ al menos el máximo número de capas. Cada valor de la primera coordenada es un bloque. En cada capa $l$ de un bloque binario hay $N$ etiquetas, una por índice $i$. Las dos celdas distinguidas de esa etiqueta son las posiciones del bloque con coordenada $l$ igual a $(i,0)$ o $(i,1)$. El resto de $X$ se particiona en singletes. Se escoge siempre una de las dos distinguidas distinta de la propuesta. Fijados todos los índices, cada capa deja exactamente un bit libre de cobertura, de modo que sobrevive una fracción $2^{-b}$ cualquiera que sea el historial. Cada capa cuesta medio bloque y falla completa. En $P_0$ no hay etiquetas. Para $Q$ se usa una capa de $N$ etiquetas con una única celda distinguida por índice, que incluye ambos bits, y se elige siempre ésta. Las respuestas pueden fijarse por simulación previa frente a una regla determinista y un orden dado.

Hay a lo sumo $DdN$ etiquetas. Sirven $r_p=n/N$ y $m_p=n/N^2$, pues las celdas grandes de etiquetas distintas son disjuntas o fijan dos índices distintos, y los singletes cuestan a lo sumo uno. Con $D,d$ fijos, $N=t^2$, $\delta=1/t$ para $t\ge2$ y $J=\lfloor(\log_2 t)/2\rfloor$ para $t$ grande, $\mathcal E_j/(jn)=O_{D,d}(\log t/\sqrt t)$ uniformemente hasta $J$. Se cumplen los límites del juego para $t$ grande.

**Ajuste de los parámetros.** Para $0<z<1$, $u\ge0$, elijamos $j\ge1$ tal que
$$
 t_j\le u/z\le t_{j+1},\qquad t_j=1+(j-2)2^{j-1}.
$$
Son las razones redundancia/huecos de $P_j$, con $t_1=0$ y salto $j2^{j-1}$. Tomemos
$$
 \theta=\frac{u/z-t_j}{j2^{j-1}},\quad
 a=2^j z(1-\theta),\quad b=2^{j+1}z\theta,\quad
 T=a+b=\frac2j(s-1+2^jz).
$$
Si $T\le1$, las proporciones $a,b,1-T$ de $P_j,P_{j+1},Q$ dan exactamente $z,u$ y fuerzan error al menos $s-1+T$. Esto alcanza (1) sin el error auxiliar para ese índice.

Si $T>1$, normalizar los dos bloques binarios por $T$ da huecos $z/T$ y redundancia $u/T$. Mezclando con $P_0$ se llega a $z$ con redundancia a lo sumo $u$. Por otro lado, con $P_0$ y $P_m$ en proporción de este último $(1-z)/(1-2^{-m})$ se llega a $z$ y masa arbitrariamente grande al crecer $m$. Interpolando ambas mezclas se obtiene $s$ y se fuerzan todos los errores. Para parámetros racionales las proporciones son racionales. Para reales se aproxima por racionales y se hace crecer $N$ después de fijar cada mezcla. La fórmula es continua localmente para $z>0$ pues los índices grandes dan términos crecientes sin cota uniformemente cerca del punto.

Si $z=0$, a una capa $Q$ en un bloque único se añaden capas binarias con coordenadas nuevas, usando todos o parte de los índices para aportar $\lfloor 2N(s-1)\rfloor$ etiquetas adicionales de tamaño $n/(2N)$. Se fuerza error $s-1+O(1/N)$ con cobertura completa. El extremo $z=1$ exacto sólo admite $s=0$ y juego vacío. Como límite con $s>0$ se aproxima por mezclas de $P_0,P_m$ con peso $2s/m$ en el segundo y $m\to\infty$.

Así se obtiene la frontera completa en el sentido de límites de parámetros con errores auxiliares despreciables. En particular $P_2$ obliga a pagar $2h$ si el coeficiente de $W$ es 2, y $P_1$ obliga a pagar $h$ incluso sin redundancia. La construcción usa particiones artificiales. No establece que una cobertura prima exista ni que en ella sean necesarios esos errores.

## Control local

Desde este directorio se ejecuta `python3 verificar.py` y para el fallo plantado `python3 verificar.py --self-test`. Se prueban las identidades para $1\le j\le64$, $0\le k<100$, todos los órdenes y respuestas de tres particiones de seis puntos y de las clases módulo 2, 3 y 5 sobre 13 puntos, la cota de la serie en $9/25$, todas las ramas binarias con $1\le N,b\le3$, 2080 pares racionales de la malla indicada en el código, 50 vértices y cuatro escalas de tamaños. El control negativo rebaja el precio local 2 a 1. Son pruebas finitas del cálculo, sin verificación Lean ni revisión independiente.
