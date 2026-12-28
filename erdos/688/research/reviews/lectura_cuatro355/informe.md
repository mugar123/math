# B-355 · Dictamen independiente sobre las cuatro posiciones

**Favorable como prueba escrita en los dominios de §§1–9 y (1)–(18).** El [anexo de B-350](../lectura_compartidas350/informe.md#anexo-del-lector) también pasa el contraste de (L1)–(L3). El corte inferior usa la longitud nominal antes de las podas. La construcción de §7 da una obstrucción en el problema relajado y queda enteramente fuera del original. En el régimen original sigue abierta la cota superior para la parte de (1) que escapa a las podas y a las curvas. **La cota general permanece en $1/e$.**

Codex, revisión `lectura_cuatro355`, lote 265. Prueba escrita de autor de Codex `cuatro_posiciones`, lote 257. Reviso [§§1–9 y (1)–(18)](../../packets/cuatro_posiciones/informe.md) y el [control de producción](../../packets/cuatro_posiciones/verificar.py), integrados en `8cf0fd6a8eca9f41d96323b87aecd0e205d1047c`.

**Pregunta y ensayo inicial.** Para clases verdaderas completas, una por primo, pregunto si toda sucesión con $\mathcal U\to0$ exigiría la constante de (6) para cada corte fijo de (28), incluso después de las podas propuestas. Empiezo por la diagonal con llegadas repetidas del [anexo de B-350](../lectura_compartidas350/informe.md#anexo-del-lector). Busco fallos al variar el testigo de una salida, al decidir por etiqueta en vez de por progresión y al sustituir la longitud nominal por el número entero de sitios. Compruebo por separado si la construcción del corte relajado satisface el original. Detengo la revisión al reconstruir la cadena completa y su aplicación al exponente del #688 o al identificar un primer paso inválido, con el enunciado aún válido y un caso de contraste.

## 1. Referencias y dominio del dictamen

Copia `r20/lectura_cuatro355` de 28 de diciembre de 2026 UTC, lote 265. Reserva en `6ad430db4f0f2f9aa1d852c66ef874a3665cebfb`, cabeza `a8147087973411d56e8c7c7f393af7c8da351ae0`. Entre ambas solo cambia la reserva. Estado, prioridad y catálogo **156/15/327**. El catálogo de la copia tiene SHA-256 `e259f514f2584376860baadf957e38599f6d61419b88fd3ee500e4b8382acc81`.

La producción partió de `70353a5e2da5198a0eebf759e484f8c6bdd8e2d5`, copia `ac7a56be30b236c4bec604d8f030e42d49816c45`, **153/15/319**. Reproduje el SHA-256 `8956cb7d8c0163d9c7afdd0d5c3e959278bf5a0b718302966ef983104247fbcd` de su catálogo. Coinciden la ficha salvo el estado de producción, las siete fuentes fijadas y los controles antecedentes entre esas versiones, la referencia `a1be87997d110dff04791b6c8919f98d3bea5866` de §9.1, la integración y mi copia. Los archivos revisados coinciden byte a byte con los integrados.

| Archivo | SHA-256 |
| --- | --- |
| [B-355, informe](../../packets/cuatro_posiciones/informe.md) | `c985a0eb2b517196dee93904cde30ffefe986a0d037fcd94963df5aeed9dba3a` |
| [B-355, verificador](../../packets/cuatro_posiciones/verificar.py) | `fd13f1c612544df4a81e048d777cf40453f33897038e3d6023de52306e978ebc` |
| [Obstáculo](../../../docs/research/bottleneck-brief.md) | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| [B-350, alcance](../../packets/filas_compartidas/alcance.md) | `e1cdc97cde1ef7f0f283dba0db5be006958c97b0e4cba6543eeec289bc381eb9` |
| [B-350, informe](../../packets/filas_compartidas/informe.md) | `f1d27be6682dbdff28ff1332208b26805d0373b51e4859824f4a04ed62c03eba` |
| [B-350, revisión y anexo](../lectura_compartidas350/informe.md) | `2e38a872829203a5833a8cfdc53123aaadc596bf89b4af14a98015f273a459e2` |
| [B-344, alcance](../../packets/ternas_bidireccionales/alcance.md) | `4cdc4ae0d88dbabe335ee366fbbeb11ad0d385cbdd44d3be41035421d1864005` |
| [B-342, alcance](../../packets/filas_desiguales/alcance.md) | `fc87374da07649457208c4112c795929147a73bf70a08757de699cc79f001897` |
| [B-352, informe](../../packets/sumas_en_fila/informe.md) | `5594750a1099f26cad28b1d1aea62128b0b024f5cb56de80b47dd0189f81494f` |

Leí completos los dos archivos de B-355 y las siete fuentes, las instrucciones del proyecto, el procedimiento y el estado. Contrasté asignaciones, relevos, huellas de evidencia y las entradas pertinentes del diario, los intentos y la ronda 31. Esta última consulta de contexto fue parcial. B-344 distingue el caso de ofertas y B-342 la predicción de etiquetas. En (17) de B-352 se conocen los dos primos y las matrices operan sobre los dos sitios. Aquí el rango se mide sobre residuos del producto $pr$. Ninguna de esas tres pruebas entra como premisa en B-355. En adelante la numeración sin otra indicación corresponde a B-355. Al final separo un ensayo propio que requiere otro cotejo.

## 2. Qué exige exactamente (28) de B-350

Uso una única clase entera por primo en $[1,n]$, compartida en todos sus usos. Con $u=0.3679$, $v=0.3682$, $a=0.583$, $b=0.590$, tomo los primos $n^u<p\le n^v$ y, dentro de la fila $L_p$ de longitud $M=M_p$, los visitantes $F_p$ dados por $M^a<q\le M^b$. Si $1\le r_p\le p$ es el primer sitio, $M=1+\lfloor(n-r_p)/p\rfloor$. La clase de $q$ en los índices desde cero es $(z_q-r_p)p^{-1}\bmod q$. Por ello la longitud efectiva $L_e$ de $e=(p,r)$, $r\in F_p$, está entre el piso y el techo de $K_e=M/r$. La consulta $p,q$ tiene longitud nominal $\Lambda=M/q$.

En el límite, $F_p\subset R_0=(n^\ell/2,2n^h]\cap\mathbb P$, con $\ell=a(1-v)=0.3683394>v$ y $h=b(1-u)=0.372939$. Por tanto $P$ y $R_0$ están separados, $N_e=pr<n$ y $prq>n$ para $q\ne r$. La primera posición $z_e$ es la única solución en $[1,pr]$. Una etiqueta distinta de $r$ puede marcar una sola posición de $e$. Dos enteros distintos comparten a lo sumo dos primos de las bandas, por $3u>1$.

Escribo $s_I=\sum_{q\in I}1/q$. La cota elemental $\pi(X)\ll X/\log X$ y la de franjas de B-350 §1 bastan. En efecto, por el binomio central y suma diádica, $\sum_{p\le X}\log p\ll X$. En $\log(\lfloor X\rfloor!)$ los pisos de las primeras potencias cuestan $O(X)$ y las superiores $O(X\sum_{j\ge2}\log(j)/(j(j-1)))$. Resulta $\sum_{p\le X}\log(p)/p=\log X+O(1)$. La suma por partes da uniformemente $s_{F_p}=\log(b/a)+o(1)=s_0+o(1)$ y $s_{R_0}=\tau+o(1)$, con $\tau=\log(h/\ell)<h/\ell-1<1/80$. Así
$$
 \sum_e K_e/n=\sum_{p,q}\Lambda/n=T+o(1),\qquad
 T=\sum_p s_{F_p}/p\to T_*=s_0\log(v/u)>0 .
$$
Se usan $n^{\kappa_-}\ll K_e,\Lambda\ll n^{\kappa_+}$ con $\kappa_-=0.259038$ y $\kappa_+=0.2637606$. Los redondeos son uniformes en la asignación.

**Orden de las elecciones.**

1. Fijo cualquier $Z\ge1$ constante. Dada la asignación, $H$ se calcula con **todos** los orígenes verdaderos de $R_0$ y umbral estricto $>n^{0.190}$. $\mathcal T_e$ contiene las marcas $(q,t)$ con $q\in F_p\setminus\{r\}$, $t\ge0$ entero y $z_e+tpr\in X_q\setminus H$ en $[1,n]$. Se mide $m_e=|\mathcal T_e|$ antes de seleccionar.
2. En cada bloque diádico $P_1<p\le 2P_1$, $R_1<r\le 2R_1$, uso $K=\lceil n/(P_1R_1)\rceil$ y $B^2=C_1 K(n/P_1)^b/\log n$. Las constantes $C_1,C_2$ son las fijas suficientemente grandes de B-350 §3. La condición es **$Z M/r<m_e\le C_2B$**. Quedan fuera las igualdades inferiores y se incluyen las superiores. Mantengo el tope de (28) para (18), aunque el tope explícito mayor de B-350 §7 también sirva para (31). La prueba finita de §9 da un caso con $m_e=L_e>K_e$.
3. En las parejas admitidas se permiten subconjuntos $S_e\subseteq\mathcal T_e$, incluida la igualdad o la selección vacía si se cumplen los cupos. En las demás $S_e=\varnothing$. Hay un único cupo de hasta $\lfloor\epsilon \Lambda\rfloor$ marcas, $\epsilon=1/16$, al sumar sobre todos los $r$ de la consulta $p,q$, incluso de bloques distintos. B-350 (29) solo exige ese cupo. Su anexo y B-355 añaden que las posiciones elegidas para **esa consulta** sean distintas. Por ello $\mathcal D_n^\circ(Z)\le\mathcal D_n(Z)$. La orientación $r<q$ se obtiene en la construcción creciente, sin imponerla al máximo.
4. Para una asignación dada, $\mathcal D_n^\circ(Z)$ y $\mathcal E_n(Z)$ maximizan respectivamente $D$ y $E$ de §3.1 de esta lectura sobre las selecciones con sitios distintos. Se usan todas las llegadas de $\mathcal T_e$ a distancia de índices $>h_*=\lfloor(\lfloor n^\omega\rfloor-1)/2\rfloor$, $\omega=0.145314$. En la necesidad de (6) bastarán las de $S_e$, incluso recortadas. El umbral inicial y el cupo no vuelven a calcularse al podar. Los caminos pesan $1/K_e=r/M$ y los pares de caminos se cuentan en orden.

## 3. Diagonal, primeras visitas y (L1)–(L3)

### 3.1. Reconstrucción de (1) y (2)

Para cualquier subfamilia de caminos, fijo $p,q$. Sea $a_{ys}$ la suma de pesos con llegada $(y,s)$ y $P_{pq}=\sum a_{ys}$. Con $\sigma_{pq}=s_{F_p\setminus\{q\}}$, Cauchy con pesos $1/s$ da
$$
 P_{pq}^2\le
 \underbrace{\sigma_{pq}\sum_s s\sum_{y\ne y'} a_{ys}a_{y's}}_{C_{pq}}
 +\sigma_{pq}\sum_s s\sum_y a_{ys}^2 .
$$
Sea $k$ el número de auxiliares elegidos para la consulta. Para $y\in L_p\setminus H$, $b_y$ cuenta los auxiliares iniciales cuyo sitio $x_r$ satisface $y\in X_r$ y $|y-x_r|>h_*pr$. Puede incluir caminos que ya no se usan. El grado $D_y$ en $F_p$ domina $b_y$, y $a_{ys}\le b_y M^{b-1}$.

* Para $b_y\le M^{0.22}$, $\sigma_{pq}s a_{ys}\le M^{0.40}\le M^{-0.01}\Lambda$ eventualmente. El coste es $\le M^{-0.01}\Lambda P_{pq}$.
* En los restantes $j$ sitios, pongo $d=\sum b_y$. El segundo momento del número de estos sitios por auxiliar es $\le d+j(j-1)$, pues dos de ellos comparten $p$ y a lo sumo otro primo. Para $k>0$ esto da $d^2/k\le d+d^2 M^{-0.44}$. Como $k\le M^{1-a}=M^{0.417}$, resulta $d\le 2k$ eventualmente. También vale si $k=0$. El coste es
$$
 \le M^{3b-2}\sum_y D_y b_y^2
 \le 2 M^{-0.23} n^{0.380} k
 \ll n^{-0.024352}\Lambda^2 ,
$$
donde la suma se restringe a esos $j$ sitios. Uso $k\le\Lambda$, $\Lambda\ge M^{0.41}$ y $0.64(1-v)-0.380=0.024352$.

Defino $D=n^{-1}\sum P_{pq}$ y $E=n^{-1}\sum C_{pq}/\Lambda$. Divido la desigualdad por $\Lambda$ y sumo. Con Cauchy entre consultas,
$$
 D^2\le (T_*+o(1))\big(E+O(n^{-0.01(1-v)}D+n^{-0.024352})\big).
$$
Este es (1) para los **mismos caminos** en los dos miembros. Para (L2) se puede elegir una familia que maximiza $D$ sin podas y después acotar su $E$ por $\mathcal E_n(Z)$. No se necesita un maximizador común.

Una llegada está fuera de $X_q$ por la unicidad en la progresión. Dos llegadas distintas con el mismo $s$ comparten $p,s$ y no comparten auxiliar. Así $p,q,r,r',s$ son distintos. Los sitios $x,x'$ de partida son distintos por la exigencia adicional y no pueden coincidir con ninguna de las llegadas $y,y'$. Dividir $y'-y=(x'-x)+(y'-x')-(y-x)$ por $p$ da $js=iq+d'r'-dr$, con $i,j\ne0$ y $|d|,|d'|>h_*$. La unicidad de $s$ para $y,y'$ fijados deja libre el número de parejas que contribuyen.

Hay un control adicional cuando **ambos extremos pertenecen a la misma selección**. Para $p,s$ las marcas de llegada de esa selección ya tienen sitios distintos al variar $r$. Por tanto cada $a_{ys}\le M^{b-1}$ para $p,q$ fijos. Solo queda el cuadrado de cada camino consigo mismo. La diagonal se acota por $M^{2b-1}P_{pq}\le M^{3b-2}\Lambda P_{pq}$. En esta variante el error dentro del paréntesis de (1) puede ser $O(n^{-\omega}D)$. Para (L2) con llegadas completas se necesita la estimación anterior.

### 3.2. Compras, centros y cola

En orden creciente, una compra añade al menos $(1-\epsilon)K_e-1\ge K_e/2$ sitios nuevos. Al sumar dentro de $U_p=L_p\cap\bigcup_{q\in F_p}X_q$ se obtiene (3), $\sum_{p,r\in C_p} K_e\le2n\mathcal U$ con $\mathcal U=n^{-1}\sum_p |U_p|$. Al rechazar $q$ hay más de $\epsilon\Lambda$ **sitios** ya cubiertos. Tomo el cupo con un único testigo comprado antes por sitio. Se tiene $r<q$ y el mismo $r$ no sirve en dos sitios de la consulta. El conjunto de compras crece, de modo que no hace falta volver a ensayar los rechazos.

Por doble cuenta de las etiquetas en $H$, su grado total $D_H$ satisface
$$
 D_H^2/|R_0|\le D_H+2|H|^2,\qquad
 |H|\le n^{-0.190}D_H .
$$
Como $2|R_0|n^{-0.380}=o(1)$, se obtiene $D_H\le2|R_0|$ y $|H|\ll n^{0.182939}$. Las filas con dos o más centros pesan $O(|H|^2n^{-u})=O(n^{-0.002022})$. Si solo hay uno, las clases de visitantes por él son disjuntas fuera de ese centro dentro de la fila. La suma de $\Lambda$ sobre consultas que tocan $H$ cuesta así $\le n\mathcal U+o(n)$, incluyendo $O(\sum_p|F_p|)=O(n^{v+h})$ de redondeos. Las compras cuestan $\le2n\mathcal U$ en la misma medida. Suprimir las dos familias de consultas consume a lo sumo $3\epsilon n\mathcal U+o(n)$ primeras marcas.

Volví a comprobar la entrada determinista de [B-350 §§3 y 6.5](../../packets/filas_compartidas/informe.md), pues las marcas descartadas pueden depender de todas las clases. El punto $(pr,z_e)$ recibe etiquetas $(q,t)$ en la recta $Y+tX=z_q\bmod q$, con $0\le t<K$. El origen común en las filas deja a lo sumo $B^2$ etiquetas por bloque.

* En grado $l\le B$ y rango completo $J$, las evaluaciones de monomios dan un menor no nulo de logaritmo en base $n$ de orden $O(lJ)$. El incremento de la dimensión por grado es $\le D_0=l+1$ en el plano o $\le D_0=d$ sobre un factor irreducible de grado $d\le l$. En este último caso la dimensión es $\binom{l+2}2-\binom{l-d+2}2$. Se tiene $D_0/J\le2/l$.
* Sobre el factor se quitan las rectas que lo dividen en la reducción. Para las demás, multiplicar por su forma lineal es inyectivo en el cociente homogéneo módulo $q$, incluso si hay otros factores repetidos. Adaptar una base a las potencias de esa forma, levantar con las divisibilidades y completar con múltiplos de la ecuación original da un cambio invertible en $\mathbb Z_{(q)}$. En $j$ filas con etiqueta común, cada menor de esas filas tiene valoración al menos $\sum_{i=0}^{j-1}\lfloor i/D_0\rfloor\ge j^2/(2D_0)-j/2$. Las filas para un mismo $q$ son disjuntas entre los $t$, así que se suman los costes por Laplace. Con $\log_n q>u$ aplicado a las valoraciones no negativas y Cauchy entre etiquetas, la media de marcas restantes es $O(B+B^2/l)$.
* Con más de $32d^2$ puntos en un factor no lineal, en grado $32d$ la razón entre rango y nulidad es $\le63/961$. Al comparar evaluaciones de coeficientes entre cero y $n^{10d}$ en filas independientes se obtiene una relación entera no nula de altura $\le n^{10d}$, pues $33\cdot63/961<10$. Bézout y Gauss la hacen múltiplo entero del factor primitivo. La estimación de altura de B-350 §3.2 usa dos veces la medida univariante $|c|\prod\max(1,|\alpha|)$ para $c\prod(X-\alpha)$. Es multiplicativa y está acotada por el máximo en el círculo al reflejar las raíces exteriores. Para $X$ unitario se acotan los productos de coeficientes en $Y$ por $2^{32d}\binom{32d+2}2 n^{10d}$. Aplicar la misma estimación en $X$ y usar medida al menos uno para un coeficiente entero no nulo del cofactor da altura $n^{O(d)}$ con constante absoluta. Salvo $O(d^2)$ puntos, la curvatura de §6 abajo limita las pérdidas modulares a $O(d)$ marcas por punto. En una recta con dos puntos, la ecuación entera de altura polinómica da $O(1)$ pérdidas por índice, salvo uno que cuesta $\le n^{0.190}$. Esto es $o(B)$ en total.
* A umbral $T'\ge C_2B$ se toma $l=\lceil C_3B^2/T'\rceil$, primero $C_3$ y después $C_2$ suficientemente grandes. Si hay puntos por encima, $B^2/T'\ge K$. Tanto la media en rango completo como la pérdida por punto no apartado quedan por debajo de $T'/3$. Falta rango en el plano y luego sobre cada factor de la ecuación obtenida. Por Bézout y $\sum d\le l$ quedan $O(l^2)$ puntos incluidos los excepcionales. Sumando la cola $O(B^4/(T')^2)$ sale $O(B^3)$ en marcas por bloque. Como $R_1\gg(n/P_1)^a$, dos sumas geométricas dan en total $O(n^{3(1-u)(1+b-a)/2}/(\log n)^{3/2})$, con exponente $0.95478705$.

### 3.3. Ventana y divergencia

La cola anterior cobra $o(n)$ marcas. La parte $m_e\le ZK_e$ entre las compras cobra $\le2Zn\mathcal U$ por (3). Para una parte regular de longitud $H_0=\lfloor n^\omega\rfloor$ se repite el cálculo con $B_0^2=C_1H_0(n/P_1)^b/\log n$. Las rectas cuestan $O(H_0+n^{0.190})=o(B_0)$. Se pagan las colas en **todas** las partes antes de escoger la ventana. En suma son
$$
 O\big((\log n)^2 n^{\kappa_++3h/2+\omega/2}\big)
 =O\big((\log n)^2 n^{0.8958261}\big).
$$
En las partes ligeras cualquier ventana corta a lo sumo dos partes y $B_0/K_e\ll n^{\omega/2}M^{3b/2-1}/\sqrt{\log n}\ll1/\sqrt{\log n}$. El coste total es $o(n)$. No intervienen sorteos ni multiplicadores de muestras.

Para $b_e$ igual al mínimo de primeras marcas que quedan tras borrar una ventana de $e$, obtengo (4),
$$
 \sum_e b_e/n\ge A_n=(\epsilon T-(3\epsilon+2Z)\mathcal U-o(1))_+ .
$$
La ventana de radio $h_*$ alrededor de cualquier salida cabe en una de longitud $H_0$, también si esta longitud es par o se recorta en un extremo. Por tanto hay al menos $b_e$ llegadas propias por salida. La cota usa una única peor ventana por $e$. Con $nD\ge \sum_e b_e^2/K_e$, Cauchy **solo sobre compras** da $A_n^2\le2\mathcal U D$. Esto demuestra (5) y por monotonía (L1), $A_n^2\le2\mathcal U\mathcal D_n^\circ(Z)$. Con el máximo mayor de B-350 se recupera su (31) con $T=T_{R_0}$ y $K_e=K_e^*$. Si $\mathcal U\to0$, entonces $D\to\infty$ y $\liminf\mathcal U D\ge\epsilon^2T_*^2/2$. Al dividir (1) por $D^2$ sale
$$
 \liminf\mathcal U^2 E\ \ge\ \epsilon^4T_*^3/4 .
$$
Es (6) y, pasando al máximo, (L3). El resultado para la elección creciente guarda los mismos testigos en ambos extremos. Las estimaciones valen para cualquier desempate permitido al rechazar.

## 4. Por qué las podas son simultáneas

Para las tablas de §4 tomo $0\le f(s,a)\le1$, una columna por resto $a$ de cada $s\in R_0$, con peso $1/s$. Restar la media $\bar f_s$ **en cada módulo** da $f^0$ de norma al cuadrado $\le\mu(f)=\sum_s\bar f_s$. Solo se señalan marcas con valor uno. Por unicidad de la marca de $s$,
$$
 \#\text{señaladas en }e
 \le\sum_s f(s,N_e\bmod s)
 =\mu(f)+\langle f^0,v_{N_e}\rangle
 \le\mu(f)+\sqrt{\mu(f)}\,\Delta_e ,
$$
con $v_X(s,a)=s\,1_{a=X\bmod s}-1$ y $\Delta_e$ la norma de su proyección para $X=N_e$ sobre el espacio centrado común $V$.

Cada vector unitario centrado da por Fourier en los módulos una suma de frecuencias $j/s$ no nulas con suma de cuadrados de coeficientes uno. Las frecuencias están separadas en el círculo por $\delta=1/(4n^{2h})$ al menos. Para $G(t)=\sum_{X=1}^N c_X e^{2\pi iXt}$ integro en arcos de longitud $\delta$ alrededor de las frecuencias. Por el teorema fundamental del cálculo, el valor de $|G|^2$ en el centro se acota por su media en el arco más la integral allí del módulo de la derivada de $|G|^2$. Los arcos solo pueden tocarse en sus extremos. La suma queda acotada por
$$
 \delta^{-1}\|G\|_2^2+2\|G\|_2\|G'\|_2
 \le(\delta^{-1}+4\pi N)\sum_X |c_X|^2 .
$$
Por dualidad vale la misma cota para la síntesis. Los productos $pr$ son distintos por la separación de las bandas y la factorización única, y $N=\lceil 2n^{v+h}\rceil=O(n^{2h})$ basta. Restringir a esos productos y sumar sobre una base ortonormal de $V$ da $\sum_e\Delta_e^2\ll n^{2h}\dim V$. Esto prueba (7) para todo espacio, incluso elegido después. No hay un factor por el número de tablas.

**Tres pagos distintos.** Fijo constantes $A,C$ y, en la tercera regla, $\alpha>0$. Las medias se limitan a $AK_e$ por prueba de $e$. Escribo $\rho=1-2h=0.254122$.

| Pruebas | Presupuesto total de rango centrado | Consecuencia |
| --- | --- | --- |
| Una de primeras por $e$ y una de llegadas por salida | $Cn^\rho$ en un solo espacio | Error $o(n)$ en la suma de mínimos si $\mathcal U\to0$ |
| Otra de llegadas por salida, agrupando por etiqueta $q$ | $\sum_q R_q\le Cn^{\rho+\kappa_-}=Cn^{0.513160}$ | Pérdida $O(1)$ en $D$ |
| Una por par ordenado $q,w$ de primeras en $e$ y regla de fracción $\alpha$ | $\sum_{q,w}R_{q,w}\le Cn^{\rho+2\kappa_-}=Cn^{0.772198}$ | Pérdida $O(1)$ en $D$ |

Para la primera regla **la misma** $\Delta_e$ sirve para cualquiera de las tablas de $e$. Su coste individual está acotado por $u_e=AK_e+\sqrt{AK_e}\Delta_e$. Por (3), (7) y $\rho+2h=1$,
$$
 \sum_{p,r\in C_p}u_e/n\le 2A\mathcal U+O(\sqrt{AC\mathcal U}).
$$
Las retiradas de primeras recortan también las llegadas propias. Cada salida restante tiene al menos $(b_e-2u_e)_+$ llegadas admisibles, y quedan al menos tantas salidas. Solo se descuenta una vez la peor pérdida de llegadas al pasar al mínimo. Esto prueba (8) y explica el $4A\mathcal U$ sustraído en (5). Una lista fija en la variable de resto tiene rango centrado cero. Se permiten $O(K_e)$ vetos por salida además de $O(K_e)$ por pareja, combinando las cotas con una constante mayor. Por $r<q$ se tiene $\Lambda<K_e$ en esta selección.

Para la segunda regla cada $(e,q)$ aparece una sola vez. Si $\mathcal I$ son las salidas restantes, $|\mathcal I|=O(n)$ por los cupos y
$$
 \sum_{(e,q)\in\mathcal I}\Delta_{e,q}^2/K_e
 \ll n^{2h-\kappa_-}\sum_q R_q .
$$
Es (8b). Cada salida cuesta ahora en el pago sin normalizar $\le A+\sqrt{A}\Delta_{e,q}/\sqrt{K_e}$. Cauchy, división por $n$ y (8a) dan $O(A+\sqrt{AC})$. Cabe $O(n^{0.140221})$ por etiqueta, incluyendo en su espacio todas las filas donde se usa.

En la tercera regla hay $l_e^2$ pares si $l_e>0$ primeras siguen presentes. El número de llegadas retiradas por $q$ está acotado por la suma de los aciertos de las $l_e$ pruebas dividida por $\alpha l_e$. El término medio suma $\le A\sum_e l_e/\alpha=O(n)$. Para las proyecciones, cada $(e,q,w)$ entra una sola vez y
$$
 \left(\sum_{e,q,w}\frac{\Delta_{e,q,w}}{l_e\sqrt{K_e}}\right)^2
 \ll n^{2h}\sum_{q,w}R_{q,w}\ \sum_{e:l_e>0}\frac1{K_e}
 \ll n^{2h+\rho+2\kappa_-} n^{1-2\kappa_-}=n^2 .
$$
Aquí $\sum 1/K_e\ll n^{-2\kappa_-}\sum K_e$. Se permiten $O(n^{0.026320})$ dimensiones por par. Escoger un solo $w$ favorable tras ver la llegada perdería el divisor $l_e$.

Así se aplica (5) con la masa recortada y $D+O(1)$, siendo $D$ el pago final. Al multiplicar por $\mathcal U\to0$ el error desaparece. Se usa (1) sobre los caminos finales. La constante de (6) sobrevive en las tres reglas juntas. El argumento admite que las decisiones se coordinen viendo toda la asignación. Exige los presupuestos conjuntos indicados y la regla de votación sobre las primeras restantes.

## 5. Qué parte de $E$ queda acotada

En §§5–6 se vuelve a **cualquier** selección admisible, con llegadas completas si se desea. Escribo $\gamma=(2b-1)(1-u)=0.113778$ y $\xi=\rho-\gamma=0.140344$. Fijado un camino de $q$ a $s$, el pago del otro en el término de $E$, antes del $1/n$, es a lo sumo
$$
 \frac{\sigma_{pq}s}{\Lambda}\sum_{y'}a_{y's}
 \le \frac{M^b}{\Lambda}\lfloor\epsilon\Lambda\rfloor M^{b-1}
 \ll n^\gamma .
$$
Esto usa todos los auxiliares iniciales entre los que se reparte **un** cupo y una sola llegada con etiqueta $s$ por auxiliar. Se puede incluir aquí la diagonal para mayorar. Por cada $e$ se pagan $\le m_e^2/K_e$ en primeros caminos. Si se restringe la salida $(e,q)$, se pagan $\le m_e/K_e$. Al permitir el otro orden basta un factor dos. Queda (9).

Si alguna tabla de media $\le AK_e$ señala $\ge\theta m_e$ marcas y $\theta>A/Z$, entonces $(\theta-A/Z)m_e\le\sqrt{AK_e}\Delta_e$ por (28). Para una familia de parejas se deduce (10) con cota $O_{A,\theta,Z}(R n^{-\xi})$. Para una de salidas se usa $m_e/K_e\le m_e^2/K_e^2$ y (8b), sin imponer (8a), y resulta (10a) con $O_{A,\theta,Z}(n^{-0.399382}\sum_qR_q)$. En particular el rango $O(n^{0.026443})$ por $q$ basta para acotar esa parte. Estos cálculos dejan libre el camino del otro lado. El supuesto estricto $\theta>A/Z$ evita dividir por cero.

## 6. Curvas comunes y curvas particulares

### 6.1. Asignación y especialización

Para $J$ curvas racionales comunes de grado total $\le d$ fijo elijo **un** testigo $(N_e,y)$ por pareja alcanzada y un factor irreducible racional que se anula en él. $y$ puede ser cualquier posición, incluso una de $H$. El argumento solo cobra marcas fuera de $H$. Hay a lo sumo $dJ$ factores. En los verticales cada abscisa racional determina a lo sumo una pareja. Los sustituyo por horizontales, al igual que los puntos de los factores no lineales de grado $d'$ con a lo sumo $(d')^2$ testigos.

En un factor restante la ecuación de grado $\le d'$ queda determinada salvo escala. De haber dos independientes, serían coprimas por irreducibilidad racional. La cota de Bézout de B-350 §3.1 se puede ver separando las abscisas por una transformación lineal racional y haciendo constantes los coeficientes principales en la segunda variable. El resultante de grados $d',k$ sería no nulo, de grado a lo sumo $d'k$ en la primera, insuficiente para esos puntos. Por menores de la matriz de evaluación se obtiene la ecuación primitiva $G$ de altura $n^{O_d(1)}$, sin hipótesis de altura inicial.

El numerador
$$
 \mathcal K=G_Y^2G_{XX}-2G_XG_YG_{XY}+G_X^2G_{YY}
$$
no tiene a $G$ como factor. $G_Y$ no es idénticamente nulo y a lo sumo $d'(d'-1)$ testigos lo anulan. En uno de los demás hay una gráfica local de segunda derivada $-\mathcal K/G_Y^3$. Si $G\mid\mathcal K$ la gráfica daría un segmento de su tangente racional y por tanto un factor lineal. Así se pasan a horizontales como máximo $3(d')^2$ puntos de curvatura nula. Quedan $O_d(J)$ ecuaciones. La referencia de B-355 §6.1 a la curvatura de B-350 §3.3 se localiza más precisamente en **B-350 §3.2**, líneas 208–212. Es una cuestión de ubicación.

En el bloque $T_1/2<K_e\le T_1$ de potencia de dos, los índices relativos al punto elegido forman un intervalo de $L_e$ enteros que contiene cero. Se tiene $|j|\le L_e-1<K_e$. Para cada ecuación y bloque se señala en $s$ la unión de raíces de las especializaciones (13) **no nulas** con $|j|\le T_1$. La media cuesta como máximo $d'(2T_1+1)s_{R_0}\le4.1d'\tau K_e$ eventualmente. El rango total es $O_d(J\log n)$, aun eligiendo las curvas y los testigos tras conocer las clases.

Si la especialización de la **marca considerada** es idénticamente nula, $Y+jX-z_s$ divide a $G$ módulo $s$ y el punto elegido está en esa recta módulo $s$. Se anulan en él las dos primeras derivadas en dirección $(1,-j)$. Sustituir $G_X=jG_Y$ en $\mathcal K$ muestra $s\mid\mathcal K(N_e,y)$, incluso con gradiente nulo. Para los factores no lineales restantes este entero es no nulo y de altura $n^{O_d(1)}$. Caben $O_d(1)$ primos así, con **una sola marca por primo**.

### 6.2. Rectas y umbral uno

En una recta con punto entero puedo escribir $DY=A+B'X$, $D>0$, $\gcd(B',D)=1$, reduciendo la pendiente y usando ese punto para el término independiente. Si hay un solo testigo tomo la horizontal. Si hay $m\ge2$ sus parámetros enteros de paso $(D,B')$ tienen amplitud al menos $m-1$. Así $|B'|\le n/(m-1)$ y $D\le2n^{v+h}/(m-1)$.

La especialización nula exige $s\mid B'+jD$. Para el único índice posible con entero cero se pagan $\le n^{0.190}=o(K_e)$ marcas. El coste allí es cero si el sitio pertenece a $H$. En los demás $0<|B'+jD|<n^{1.005}$ eventualmente, pues $v+h+\kappa_+=1.0048996$. Como $1.005<3\ell$ caben a lo sumo dos primos de $R_0$ por índice. Junto con (7) se obtiene
$$
 m_e\ll_d K_e+\sqrt{K_e}\Delta_e,\qquad
 \sum_{e\in\mathcal A}m_e^2/K_e
 \ll_d \sum_{e\in\mathcal A}K_e+J(\log n)n^{2h}.
$$
Es (11), sin necesidad de (28).

Si $m\ge n^{0.44}$, se tiene $|B'+jD|\le n^{0.566}$ eventualmente. Para (14) se multiplican los valores absolutos no nulos sobre el intervalo **efectivo**, no sobre toda la caja $|j|\le T_1$. Sin cero, para cualquier primo $\lambda\nmid D$ hay al menos $\lfloor L_e/\lambda^i\rfloor$ múltiplos de $\lambda^i$ por recuento en residuos. Por tanto los primos $\le L_e$ aportan en logaritmo al menos
$$
 \log(L_e!)-L_e\sum_{\lambda\mid D}\frac{\log\lambda}{\lambda-1},
$$
con suma sobre primos. Hasta $\sqrt{\log n}$ la suma es $O((\log\log n)^2)$, por encima cuesta $\le\log D/(\sqrt{\log n}-1)$. Si hay cero, $D=1$ y al omitirlo queda $i!(L_e-1-i)!$, cuyo logaritmo es al menos $\log((L_e-1)!)-(L_e-1)\log 2$. En ambos casos los primos pequeños consumen $(\kappa_--o(1))K_e\log n$ como mínimo.

Los primos de $R_0$ superan $L_e$ y cada uno cuesta al menos $\ell\log n-\log 2$ en logaritmo. El coeficiente restante es a lo sumo $(0.566-\kappa_-)/\ell+o(1)<0.84$. Sumando la media $<0.052 K_e$ y el cero posible se queda por debajo de $0.90 K_e$. En las no lineales de grado $\le18$, la media es $<0.95K_e$ y con las excepciones el total es $\le0.96K_e$. Por tanto $m_e>K_e$ implica $0.04m_e\le\sqrt{K_e}\Delta_e$ en ambos casos. Para las rectas cortas quedan $O_d(J n^{0.44})$ testigos y se guarda el término nominal de (11). Se obtiene (12) porque $0.44+\kappa_+<2h$. No se usó el corte superior en este paso.

### 6.3. Diferencia entre los dos tipos de curva

* **Comunes.** En (9) con (12), tocar una pareja cubierta cuesta en total $O_d(J(\log n)n^{-0.140344})$, que es $o(1)$ para $J\le n^{0.140}$. Para conservar (6) se admite más, $J=O(n^\rho/\log n)$ y grado fijo cualquiera. Entonces (11) da $O(n)$ y Cauchy con (3) limita a $O(n\sqrt{\mathcal U})$ las marcas de todas las compras cubiertas. Si, aun sin seleccionar, $\sum_{\mathcal A}K_e\ge\delta n$ con $\delta>0$ fijo, la suma de grados de esas parejas fuera de $H$ es $\ge \delta n-o(n)$. El error cuesta $O(|P|D_H+\sum_p|F_p|)=O(n^{v+h})$. La suma de los cuadrados es $O(n)$, pues los términos cruzados ordenados cuestan a lo sumo $\sum_{\mathcal A}m_e=O(n)$ por (11). El soporte en pares $(p,x)$ es $\le n\mathcal U$. Se fuerza $\mathcal U\gg_{d,C,\delta}1$.
* **Particulares de $q$.** Se vuelve a asignar un testigo por $(e,q)$, usando $J_q$ curvas propias de grado $\le18$. Puede variar el sitio de una misma progresión al cambiar $q$. El conjunto $\mathcal J$ que se cobra es de **salidas**. Por cada una el pago es $\le m_e/K_e$, acotado por $O(\Delta_{e,q}^2/K_e)$ salvo en rectas cortas, donde se añade $O(1)$. Hay $O(J_q n^{0.44})$ de estas últimas en $q$. Aplicar (8b) con rango $O(J_q\log n)$ y el coste del otro camino prueba (12a),
$$
 E_{\rm toca}(\mathcal J)\ll
 (n^{-0.399382}\log n+n^{-0.446222})\sum_q J_q .
$$
Para $J_q\le n^{0.026}$ el resultado es $o(1)$, pues $h+0.026=0.398939$. En la necesidad de (6), si $\sum_q J_q=O(n^{0.513160}/\log n)$, sale $\sum_{\mathcal J}m_e/K_e=O(n)$ antes del coste del otro camino. Esto usa $0.44+0.513160<1$. Si $u_e$ primeras de $e$ están así cubiertas, $\sum u_e^2/K_e\le\sum_{\mathcal J}m_e/K_e$. Cauchy con (3) da $\sum u_e=O(n\sqrt{\mathcal U})$. Pueden quitarse de ambas funciones, como primeras y como segundas propias.

Las dos clases de retiradas de primeras se descuentan juntas del mínimo de §3.3 de esta lectura. Si se hacen después de las pruebas de llegadas, basta mayorar el mismo conjunto de retiradas en la selección inicial y usar la votación con los $l_e$ de la etapa en que se decidió. Se mantiene la cota simultánea de §4. Una familia particular que cubra $(e,q)$ no permite cargar de oficio todas las salidas de $e$.

## 7. El ejemplo de §7 y los límites de (15)

### 7.1. Qué corte supera

Con $\beta=0.130$ y $B_0=2^{\lfloor\beta\log_2 n\rfloor}$ se tiene $n^\beta/2<B_0\le n^\beta$. Para $A$ impar entre $1$ y $B_0-1$, la congruencia $B_0x+A\equiv0\bmod t$ prescribe una sola clase por primo $t\in P\cup R_0$. Las demás clases del #688 pueden completarse arbitrariamente. El límite de tres etiquetas se refiere a **estas bandas**. En efecto $0<B_0x+A\ll n^{1+\beta}$ y $1+\beta<4u$. Se sigue $H=\varnothing$, cada sitio de $L_p$ lleva a lo sumo dos visitantes y cada sitio de $e$ a lo sumo una marca. Sumar las longitudes da $\mathcal U\ge T_*/2-o(1)$.

El único $c\equiv A(pr)^{-1}\bmod B_0$ en $[1,B_0-1]$ es impar. Como $pr>A$, $z_e=(cpr-A)/B_0$ está en $[1,pr)$. Allí otro visitante tendría que dividir $c<\min R_0$. Por tanto
$$
 m_e\le L_e-1<K_e .
$$
En particular **ninguna** pareja pasa (28) ni siquiera para $Z=1$. Tampoco hay dificultad con el tope alto, pues $B\gg n^{0.3136002}/\sqrt{\log n}\gg K_e$ por B-350 (8). Los $B_0/2$ valores de $c$ dan sendas rectas comunes. El argumento de §6.2 sobre el paso de $0.96K_e$ a $0.04m_e$ solo se aplica con $m_e>K_e$. La cota $D=O(1)$ en el problema relajado se deduce directamente del cupo y de $m_e/K_e\le1$.

Fijo $0\le Z_0<s_0/2$. La subfranja $((n/p+1)^a,(n/p-1)^b]$ es interior a $F_p$ para toda elección de $A$. Su masa es $s_0+o(1)$ uniformemente. Al promediar en $A$, para $r<q$ de ella cada impar $j\le B_0 n/(prq)$ da un solo $A$ por reducción de $jprq$. Son distintos porque $prq>n$ y el producto es invertible módulo $B_0$. El entero obtenido $(jprq-A)/B_0$ está en $[1,n]$. El tope de $j$ es $\gg n^{\beta+1-v-2h}=n^{0.015922}$, de modo que la probabilidad es $\ge(1-o(1))n/(prq)$. La suma sobre $r<q$ usa la mitad del cuadrado de la masa menos la diagonal, de tamaño $o(1)$ en cada fila. Hay así un $A$ común con al menos $(s_0T_*/2-o(1))n$ candidatos.

Descartar $m_e\le Z_0K_e$ elimina a lo sumo $(Z_0T_*+o(1))n$. Cada consulta tiene a lo sumo $\Lambda+1$ candidatos en sitios distintos por el límite de tres etiquetas. El cupo retiene al menos una fracción $\epsilon/2$ eventualmente. Esto prueba existencia de selecciones de masa fija para todo tamaño grande. La estricta desigualdad $Z_0<s_0/2$ deja el margen. La cota para **toda** selección de tamaño $\ge\eta n$ se entiende para cada $\eta>0$ fijo cuando haya tales selecciones.

### 7.2. Veto compartido y segundo momento

Parto de cualquier selección de ese tamaño, incluso sin $r<q$. Hay $O(n^{1-\kappa_-})$ parejas posibles porque $\sum K_e=O(n)$. Por Cauchy, (16) da $\sum |S_e|^2\gg_\eta n^{1+\kappa_-}$. Cada índice tiene a lo sumo una marca. Los pares cercanos entre primeras cuestan $O(n^{1+\omega})$ y se toman como llegadas solo las primeras alejadas.

Cada camino cumple (17) con $j,k$ positivos impares y $\ll n^{0.0254212}$, pues $B_0x+A=jprq$ y $B_0y+A=kprs$. Así $jq\equiv ks\bmod B_0$. Dados $q,s$, el determinante de dos soluciones es múltiplo de $B_0$ y de tamaño $O(n^{0.0508424})<B_0$. La razón reducida $j/k=c/d$ es única, con $j=ct$, $k=dt$ impares y $cq\equiv ds\bmod B_0$.

* Si $\max(c,d)\le n^{0.006}$, cada $q$ admite $O(n^{0.012}(1+n^h/B_0))=O(n^{0.254939})$ valores de $s$ porque $d$ es invertible. Cada uno cuesta una llegada por salida. Como $0.254939<\kappa_-$, se pueden perder todos.
* Si $c>n^{0.006}$, fijos $p,q,s$ y $R<r\le2R$, hay $O(B_0n/(pqR n^{0.006}))$ enteros $t$. Cada uno fija $r\bmod B_0$ mediante $jprq\equiv A$, con $O(R/B_0)$ posibilidades ya que $R\gg n^\ell$. Si $d>n^{0.006}$ se usa la segunda posición y $s$. Cada $r$ aporta un solo camino con esas etiquetas. Al sumar bloques salen $O(n^{\kappa_+-0.006}\log n)$ caminos por $p,q,s$.
* El máximo de vetos es $Cn^{0.001}\Lambda$ en **una lista por consulta**. Son $O_C(n^{1.001})$ ternas vetadas y el coste es $O_C(n^{1+0.2577606}\log n)=o(n^{1+\kappa_-})$. Una lista distinta por auxiliar no pagaría una sola vez cada terna. De hecho el veto individual de todas las $m_e\le K_e$ etiquetas destruiría el ejemplo.

Sobreviven $V\gg_\eta n^{1+\kappa_-}$ caminos. Para $p,r\bmod B_0$ fijados, $jq$ tiene un residuo fijo y tamaño $O(B_0 n^{\kappa_+})$. Hay $O(n^{\kappa_+})$ valores con a lo sumo un divisor primo en $R_0$, pues $\beta+\kappa_+<2\ell$. Lo mismo vale para $ks$. El número $G$ de grupos $(p,r\bmod B_0,q,s)$ es $O(n^{v+\beta+2\kappa_+})=O(n^{1.0257212})=o(V)$. De ahí por Cauchy al menos $V^2/G-V$ pares ordenados de caminos distintos dentro de esos grupos. El auxiliar cambia necesariamente y el límite de tres etiquetas impide coincidencias de salidas o de llegadas. Se satisfacen las cuatro diferencias de (2).

En $E$ cada par aporta
$$
 \frac{\sigma_{pq}s}{n\Lambda K_e K_{e'}}
 \gg n^{-1+\ell-3\kappa_+}
$$
por $\sigma_{pq}=s_0+o(1)$ uniformemente. El exponente de (15) es
$$
 2(1+\kappa_-)-(v+\beta+2\kappa_+)-1+\ell-3\kappa_+=0.0694124 .
$$
El ejemplo obliga a un segundo momento grande aun imponiendo la congruencia común de los auxiliares. **La relajación del umbral es indispensable para este ejemplo.** No refuta una cota para los máximos con (28) ni exhibe una sucesión con $\mathcal U\to0$.

## 8. El obstáculo de (18) y el efecto sobre el #688

En la selección creciente cada marca propia de $s$ tiene $r<s$. Para un bloque $R<r\le2R$, las casillas $(s,pr\bmod s)$ en una misma fila son distintas al variar $r$ para un $s$ dado. El número de casillas en ese $s$ es $\le\epsilon M/s$ por el cupo conjunto. El indicador de la unión en la fila tiene media
$$
 \le \epsilon M\sum_{s\in F_p,\ s>R}s^{-2}\le 2\epsilon s_{F_p}K_e .
$$
Con todas estas tablas se aciertan todas las primeras. Si $\mathcal U\to0$, el lado de aciertos de (8) queda separado de cero por (4). Usando el rango real $R'$ de esas tablas en (7), se obtiene $1\ll \mathcal U+\sqrt{\mathcal U R'n^{-\rho}}$ y por tanto $R'\gg n^\rho/\mathcal U$. El número disponible de tablas $O(n^v\log n)$ tiene una diferencia de exponentes $v-\rho=0.114078$.

Para un subconjunto de parejas y una sola prueba $f$, cada casilla señalada con valor uno cuesta al menos $1/(2n^h)$ en $\mu(f)$. Si se usa a lo sumo $D_0$ veces, $\sum c_e\le2 n^h D_0\mu(f)$. Como $c_e\le m_e\le C_2B_{\max}$ se obtiene (18), incluso con un subconjunto de marcas por pareja. La comparación con (7) usa $B_{\max}\ll n^{0.31826235}/\sqrt{\log n}$. Para $D_0\le n^{0.05467665}$ el exponente coincide con $2h$ y queda el ahorro de $\sqrt{\log n}$ en (18). La cota $D_0\le\#\text{filas}$ usa la orientación, no solo (28). Dos productos distintos no pueden coincidir en casillas propias de dos etiquetas distintas $s,s'$, pues ambos son positivos menores que $ss'$ y su diferencia sería divisible por $ss'$.

El primer paso sin justificar es una elección coordinada de testigos y grupos que permita señalar masa fija con ese coste y presupuesto de rango, o bien un control directo del resto de $E$. Una elección exitosa de podas de los §§4 y 6 para la selección creciente, con $E=O(1)$ para algún $Z\ge1$ fijo en todas las asignaciones de tamaño grande, bastaría por (6). Es suficiente excluir toda sucesión, incluidas subsucesiones, con $\mathcal U\to0$. Eso da $d>0$ uniforme eventualmente por contradicción con elecciones de $\mathcal U<1/j$ en tamaños crecientes.

En cualquier corte fijo $0<c<u$ todas las bandas están disponibles. Al incorporar primos en orden decreciente, cada sitio de $U_p$ ya está cubierto. Cada nueva incidencia allí añade uno a $W=\sum_x(D(x)-1)_+$, incluso si un sitio se repite en distintas filas. Así $\mathcal U\le W/n$ y el número de huecos por $n$ es $1+\log c+W/n+o(1)$ por la masa de primos y un coste $\le\pi(n)/n$ de redondeos. Con $d$ demostrado, $c=\exp(-1-d/2)<1/e<u$ dejaría al menos $(d/2-o(1))n$ huecos. Por monotonía para el extremo inferior estricto $n^c<p\le n$ se tendría $\limsup\varepsilon_n\le c$ sin suponer alcanzado el supremo. En el dominio de (28) **falta la exclusión uniforme**. No se obtiene $0.36$ ni se resuelve ninguna de las dos preguntas originales.

## 9. Controles de la prueba escrita

### 9.1. Reproducción y qué mide cada cálculo

Desde la raíz de la copia, Python 3.12.14 y Git 2.56.1, ejecuté cada programa en las cuatro modalidades siguientes.

~~~sh
python3 -B "$p"
python3 -B -O "$p"
python3 -B "$p" --self-test
python3 -B -O "$p" --self-test
~~~

Las 28 ejecuciones devolvieron los códigos 0 y 10 esperados, con los prefijos `CONTROL_OK` y `VIOLATION:` respectivamente. Sin salida de error. Para cada modo verifiqué igualdad de bytes con y sin optimización. Impuse por proceso siete segundos de CPU, siete de reloj y $2\,000\,000\,000$ bytes de espacio de direcciones. En la tanda registrada el máximo de reloj fue inferior a 2.72 s y el máximo de memoria residente de los hijos fue 97 720 KiB.

Los programas son `research/packets/<carpeta>/verificar.py` y, en las dos últimas filas, `research/reviews/<carpeta>/control.py`. Las columnas finales contienen los primeros dieciséis dígitos hexadecimales del SHA-256 de la salida completa, incluido el salto de línea.

| Carpeta | SHA-256 del programa | Ordinario | Mutación |
| --- | --- | --- | --- |
| `filas_compartidas` | `215187ca898cd364aa0303ad3e7a66b5cb4bb64e79ec520122501be8fc517122` | `71b83147470af576` | `5c0a6caeeb90002f` |
| `ternas_bidireccionales` | `8c19cb61706a7c686277ca3c8b69896256fa312cfabd6f66e2c9bedcd919eef4` | `8c086814db6f12fa` | `eed7543a6bbe45ca` |
| `filas_desiguales` | `72c17537d2d20e592c0ef9b82315aa29836a2e9e55cb7606b60afe998ee04b78` | `741b59da1d7a0e44` | `7ccfef3df95917db` |
| `sumas_en_fila` | `a229a7db4a27b16c28b172c990090b5c95df614c8ab92876d7825a9273b3fa74` | `a65710c6da4e1877` | `e6bf7916893e0166` |
| `cuatro_posiciones` | `fd13f1c612544df4a81e048d777cf40453f33897038e3d6023de52306e978ebc` | `27364c1fbdf25c19` | `154f0a329b0b1bd9` |
| `lectura_compartidas350` | `435c4a221130cbd84ef5ea661579ea7dabbe434e9ba95c948587eddda546871b` | `17527db62612b0ab` | `68311f7ccdb3a20c` |
| `lectura_cuatro355` | `167e68c791b75d721cc0b6d00e6d682e90069b506867f78bae5b79e77bb0c22b` | `4ae267c404901abf` | `1a25c22f717ef47d` |

Reproduje ambas salidas de B-355 §9.2, incluida la violación del cupo de 719. El SHA-256 ordinario `27364c1fbdf25c19572e59d160e1d45140583ddb3071e6e99d6ea783e2f7aaf9` coincide con el [recibo](../../packets/cuatro_posiciones/gate0_receipt.json). En el verificador de autor las 18 coincidencias de llegada y los dos pares con llegada distinta corresponden a segundas marcas completas entre las supervivientes del corte. El pago con segundas propias se calcula aparte. La ordenación que empieza por 607 y 613 reproduce el anexo y las franjas finitas son de prueba. En `rango()` se ensayan también vectores con signo y se resta la parte constante en la fórmula de energía. Eso comprueba una proyección lineal. La aplicación a recuentos en (7) mantiene $0\le f\le1$ y rango centrado.

### 9.2. Control independiente

El [programa de esta lectura](control.py) usa aritmética entera y racional. Las salidas son

~~~text
CONTROL_OK ('17543/125000', '173531/2500000') ((343005, 343005, 43293), (72, 12, 60), (60, 0, 60), (0, 50, 40)) ((3664, 3672), (154, 0, 924), (154, 0, 0)) (1155, 2310, 26, '37/15', 8, 16) (146, (78, 77), (52, 52), 14, 3) (3, 2898, 228)
VIOLATION: corte inferior (28) 54802481 343005 sitios
~~~

**Dos asignaciones en las bandas exactas de una fila.** Para $n=10^{21}$ verifico el primo $p=53\,198\,597$ y los extremos de $P$ por potencias enteras. Hay 729 296 primos en $F_p$, entre 54 802 481 y 67 876 399, calculados por raíces enteras y criba del intervalo. Todo $F_p$ supera $n^v$. La ventana mide 1126 índices y $h_*=562$. En este tamaño la franja auxiliar ampliada $R_0$ todavía se solapa con $P$. Uso directamente la separación de $p$ y $F_p$ y una cota local de grados, sin aplicar la separación asintótica de las franjas ampliadas.

1. Con la clase de $p$ por el 1, $M=18\,797\,488\,211\,955$. Para los dos primeros visitantes como auxiliares hago pasar ambas clases y un tercer visitante por el 1. Dejo libre el siguiente índice de cada progresión. Seis visitantes tienen una marca en cada una en dos sitios distintos, eligiendo $i,j$ con $(q-r)i=(q-r')j$. Los demás visitantes completan uno a uno los índices vacantes evitando la otra progresión por inversión modular. Hay 43 293 visitantes a los que se da una clase que evita ambas. Fuera de estos primos y del de la fila se toma la clase cero. En los sitios probados hay a lo sumo tres etiquetas adicionales de $R_0$, por el tamaño de su producto. Así no interviene $H$ allí. En los dos auxiliares $m_e=L_e=343\,005>K_e$ y se verifica el tope alto incluso con $C_1=C_2=1$ para estos datos. La mutación cambia el umbral nominal por $L_e$ y pierde la primera pareja. Es un caso exacto que distingue los cuantificadores.
2. En la misma instancia, las seis primeras en ambos auxiliares dan 60 caminos al usar segundas propias, sin llegadas repetidas entre caminos distintos y con 60 pares ordenados de llegadas distintas. Al admitir también el tercer visitante por el 1 aparecen 12 pares con llegada repetida. Se comprueba la descomposición del cuadrado con pesos y (2) en cada par. Una horizontal por la posición de una de las seis primeras de un auxiliar, fuera del centro, deja cero pares si se retira la progresión completa, 50 si se retira solo esa salida y 40 si se la quita también de la segunda función.
3. En una segunda asignación uso $512x+1\equiv0$ en todos los primos de las bandas. $M$ baja en uno y los extremos enteros de $F_p$ se conservan. Siete auxiliares congruentes a 49 módulo 512 tienen $c=93$ y de 3664 a 3672 marcas, contrastadas por etiquetas y por posiciones. Todos pasan $Z_0=1/200<s_0/2$ y ninguno pasa $Z=1$. Tomo once visitantes de multiplicador uno y once de multiplicador tres, mayores que los siete auxiliares. Cada salida tiene exactamente las once llegadas de la otra lista fuera del radio. Para $C=1/32768$ el veto de §7 permite exactamente diez por consulta. Una lista compartida deja al menos un destino común a los siete auxiliares. Se alcanza el mínimo en número de pares, $22\cdot7\cdot6=924$, con 154 caminos. Permitir diez vetos distintos en cada auxiliar conserva 154 caminos pero permite dejar **cero pares**, eligiendo destinos diferentes. Es un contraste de la regla de información en la misma geometría.

Estas pruebas fijan subfamilias de caminos en una fila. No extrapolan una densidad global a partir de esa fila ni exigen que la selección del primer ejemplo proceda de la compra creciente.

**Controles auxiliares.** En el periodo 1155 la inversión de una matriz de Gram centrada de orden dos da traza 2310 y se coteja la restricción a cuatro bloques. En otro ensayo de tablas hay 26 triples $(e,q,w)$ y 8 retiradas por fracción $1/2$ frente a 16 al aceptar un voto. Se verifica la desigualdad ponderada de §4.4. En una fila de prueba de 100 000 índices y franjas distintas de $F_p$, la compra creciente deja 146 compras y 144 rechazos con testigos prefijados entre las compras. Dos auxiliares con 78 y 77 marcas reciben 72 primeras cada uno. Tras la peor ventana de diez índices quedan 52 por auxiliar como mínimo. Se aplican conjuntamente retiradas de primeras, de llegadas por salida y por etiqueta, y por votación. En la matriz de casillas se observan 14 colisiones entre parejas de productos y multiplicidad máxima tres. Para ver por qué cuenta el orden, $11\cdot31\equiv11\cdot137\bmod53$ en una misma fila si se admite $137>53$.

Para (13) el programa encuentra dos rectas simples y una doble en las reducciones de dos parábolas. Para (14) recorre 2898 intervalos de formas primitivas, 228 de ellos con cero, incluidos ceros en los extremos. Estas instancias controlan pasos finitos de las demostraciones. La validez asintótica se evalúa en la prueba escrita. No se ha ejecutado Lean.

### 9.3. Comprobaciones locales

En la referencia local `main` observada en `7cda516692b8557231b4db38d80004b8e47dd8bc`, **158/15/328**, cotejé la ficha, reserva y relevo de B-355 con mi copia. Coinciden. El contraste de las siete fuentes, los dos archivos de producción y los controles anteriores no muestra diferencias. La base de mi revisión sigue siendo la de §1.

Ejecuté desde la raíz de la copia

~~~sh
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_cuatro355/informe.md
git diff --no-index --check /dev/null research/reviews/lectura_cuatro355/control.py
python3 tools/check_public.py
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/cuatro_posiciones --strict-warnings
python3 -B tools/verification/packet_gate.py check --packet-dir research/reviews/lectura_cuatro355 --allow-no-receipt --strict-warnings
~~~

El contraste de espacios no dio diagnósticos. Los dos usos de `--no-index` devuelven 1 por los archivos nuevos. El control local dio `3148 archivos, 531 módulos, 328 lemas y objetivos, 216 investigaciones y 4 reservas. Control local OK.` Las dos comprobaciones de paquetes pasaron sin errores ni avisos. Cubren la inspección estática de los programas y, solo en producción, el recibo. Esta lectura entrega únicamente el dictamen y su control. La reconstrucción matemática y la ejecución independiente figuran por separado.

## Anexo del lector

**Propuesta independiente, pendiente de otro cotejo.** Para comprobar la pérdida de rango bajo podas probé dos maneras de restringir las columnas de (7). La primera ahorra el logaritmo en las cotas de curvas. La segunda mejora la potencia de rango si basta una constante positiva más pequeña en (6). Ninguna da la cota superior de $E$.

### A.1. Dividir las columnas por tamaño del primo

Mantengo la familia de $J$ curvas y las pruebas de (13). Restrinjo los módulos a bloques diádicos $S/2<s\le S$ dentro de $R_0$. Para cada bloque sea $V_S$ el espacio de las mismas pruebas centradas restringidas a esas columnas. Es de dimensión $O_d(J\log n)$, aun tomando una tabla por cada ecuación e intervalo de $K_e$ como en §6.2 de B-355. Escribo $\Delta_{e,S}$ para la proyección en ese bloque. Con $N=\lceil 2n^{v+h}\rceil$, la separación de frecuencias en el bloque y la prueba de (7) dan
$$
 \sum_e\Delta_{e,S}^2\ll_d J(\log n)(S^2+N).
$$
La media de la prueba asignada a $e$ en ese bloque es $\ll_d K_e/\log n$. En efecto hay $O(S/\log n)$ primos posibles y $O_d(K_e)$ residuos por primo, cada uno de peso $\le 2/S$. Por tanto la suma de las discrepancias se acota por $O_d(\sqrt{K_e}\,W_e)$ con
$$
 W_e=(\log n)^{-1/2}\sum_S\Delta_{e,S},\qquad
 \left(\sum_e W_e^2\right)^{1/2}
 \ll_d \sqrt J\sum_S (S+\sqrt N)
 \ll_d \sqrt J n^h .
 \tag{A1}
$$
La segunda desigualdad es la triangular en la norma cuadrática, con los bloques sumados **después** de tomar la norma. La última usa la serie geométrica y $(\log n)\sqrt N=o(n^h)$ porque $v<h$.

Las medias de los bloques suman exactamente la media anterior. Se conservan el $0.96$ y el tratamiento de las especializaciones nulas. Así, con las hipótesis respectivas de (11), (12) y (12a), obtengo
$$
\begin{aligned}
 \sum_{e\in\mathcal A}m_e^2/K_e
   &\ll_d \sum_{e\in\mathcal A}K_e+J n^{2h},\\
 \sum_{e\in\mathcal A,\ (28)}m_e^2/K_e
   &\ll_d J n^{2h} \qquad(d\le18),\\
 E_{\rm toca}(\mathcal J)
   &\ll n^{-(\xi+\kappa_-)}\sum_q J_q \qquad(d\le18).
\end{aligned}
\tag{A2}
$$
En la segunda línea absorbo las rectas cortas por $0.44+\kappa_+<2h$. Para la tercera aplico (A1) en cada $q$ y uso $0.44+\rho+\kappa_-<1$ para las rectas cortas. Esto permite $J=O(n^\rho)$ en §6.4 de B-355, incluso para el cobro desde una masa fija de parejas cubiertas. También permite $J_q=O(n^{0.026443})$ por etiqueta para que la parte de $E$ de la tercera línea sea $o(1)$, pues $|R_0|\ll n^h/\log n$.

Para **retirar salidas** manteniendo (6), se admite además grado fijo cualquiera en la lista de cada $q$. En efecto $m_e/K_e\ll_d 1+W_{e,q}/\sqrt{K_e}$ por la prueba anterior a (14), donde se usa (A1) con las curvas propias de $q$. Si $\sum_q J_q=O(n^{\rho+\kappa_-})$ y $\mathcal J$ son las salidas cubiertas, Cauchy da
$$
 \sum_{\mathcal J}m_e/K_e
 \ll_d |\mathcal J|+
       \sqrt{|\mathcal J|\, n^{2h-\kappa_-}\sum_q J_q}
 =O(n).
$$
Se ha usado el cupo para $|\mathcal J|=O(n)$. Como en §6.3 de esta lectura se pierden $O(n\sqrt{\mathcal U})$ primeras y pueden retirarse en ambas funciones. Aquí basta que el coste en $D$ sea acotado. Para el coste en $E$ el factor $n^\gamma$ del otro camino impediría este último argumento.

### A.2. Conservar solo parte de la banda de las primeras

Parto de la **selección creciente** y de las reglas simultáneas de B-355. Sea $\ell<t\le h$ fijo. Para minorar los caminos supervivientes considero solo los que tienen ambos extremos en $S_e$ con etiquetas $q,s\le n^t$. Se mantienen las clases, $H$, $m_e$, (28), compras y cupos originales. Pongo
$$
 \rho_t=1-2t,\qquad k_t=\max\{\kappa_-,1-v-t\},\qquad
 T(t)=\int_u^v
 \left(\log\frac{\min\{b,t/(1-z)\}}{a}\right)_+\frac{dz}{z}.
$$
Se tiene $T(t)>0$ porque $t>a(1-v)$, y $T(h)=T_*$. En efecto, por la estimación de franjas, $s_{F_p\cap(1,n^t]}$ es el integrando sin el factor $1/z$ en $z=\log p/\log n$, salvo $o(1)$ uniforme, también en el punto donde se vacía la intersección. Se usan $\log M_p/\log n=1-z+o(1)$ y continuidad en un compacto. Por particiones fijas de $[u,v]$ y la misma estimación de franjas en $p$, $\sum_{p\in P}\sum_{q\in F_p,\ q\le n^t}\Lambda_{pq}/n\to T(t)$.

Afirmo que, para la misma asignación y si $\mathcal U\to0$, sigue siendo necesario
$$
 \liminf\mathcal U^2 E\ge \epsilon^4 T(t)^3/4
 \tag{A3}
$$
al permitir ahora, en el orden de las tres reglas de §4, rangos totales
$$
 O(n^{\rho_t}),\qquad O(n^{\rho_t+k_t}),\qquad O(n^{\rho_t+2k_t}).
$$
Las sumas de rangos son globales, incluida toda etiqueta $w$ a la que se consulte. Se admiten simultáneamente $O(n^{\rho_t})$ curvas comunes y $\sum_q J_q=O(n^{\rho_t+k_t})$ particulares de grado fijo.

Para verlo, la prueba de (4) restringida a esas primeras parte de $\epsilon T(t)$ en el límite. Los costes de centros, compras, cortes y peor ventana solo pueden bajar. Cada pareja con alguna primera restringida cumple $r<q\le n^t$, de modo que $N_e\le n^{v+t}$ y $K_e\gg n^{k_t}$. Esta es la razón para restringir primeras además de llegadas. En (7) se proyectan las tablas sobre las columnas de etiquetas $\le n^t$. El centrado conmuta con esta restricción, el rango y la media no aumentan y la criba cuesta $O(n^{2t})$ por dimensión ya que $v<t$. Para las curvas se aplica (A1) con $h$ sustituido por $t$ y $N\le\lceil n^{v+t}\rceil$, estimando **solo las marcas de etiquetas $\le n^t$**. Las cotas anteriores a (14) bastan para retirar las dos familias. El número de primeras restringidas que se quitan de cada pareja se acota por ese mismo número de marcas restringidas. No se afirma que el recuento restringido siga pasando el corte inferior.

Los pagos de §4 se repiten con $2t,k_t$ en vez de $2h,\kappa_-$. Si la votación utiliza $l_e$ primeras de la banda completa, solo se acotan las llegadas con etiqueta $\le n^t$, manteniendo el denominador $\alpha l_e$ original. Hay a lo sumo $l_e^2$ pares computados por pareja y $\sum_{e:\,r\le n^t}1/K_e\ll n^{1-2k_t}$. El coste es $O(1)$ en $D$. Queda la minoración de (5) para los caminos restringidos. En (1) se suma solo en las consultas de la restricción, con factor exterior $T(t)+o(1)$ y $\sigma_{pq}$ original. Esto prueba (A3) para la energía restringida y por positividad para $E$.

Por ejemplo, $t=0.369$ da $\rho_t=0.262$, $k_t=0.2628$, rangos totales de exponentes $0.262$, $0.5248$ y $0.7876$. Se pierde parte de la constante. En cambio, si se aumentan los presupuestos originales de rango por factores $n^{o(1)}$, se conserva incluso la constante completa de (6). Para cada $t<h$ fijo esos presupuestos caben eventualmente en los de (A3). Se toma primero el límite inferior en $n$, después $t\uparrow h$. En ningún paso se hace crecer $Z$.

### A.3. Primer ensayo concreto

En la agrupación de B-355 §8 empezaría por $t=0.369$. Basta que $O(n^{0.262})$ grupos de coste $O(K_G)$, $K_G=n/(P_1R)$ en cada bloque doble, acierten $\gg n$ primeras de esa subfranja con una única prueba por grupo y cada pareja acreditada una sola vez. Las tablas restringidas tendrían rango a lo sumo el número de grupos y (8) con el cálculo de A.2 limitaría los aciertos a $o(n)$ bajo $\mathcal U\to0$.

Se puede descartar una propuesta de agrupación sin calcular el rango. Si $L_G$ cuenta sus marcas acreditadas y $d_{G,s,a}$ las multiplicidades de las casillas, el coste de los indicadores limita las casillas usadas por grupo a $C n^t K_G$ para una constante fija $C$. Por Cauchy los choques ordenados dentro de los grupos deben satisfacer
$$
 \sum_{G,s,a}d_{G,s,a}(d_{G,s,a}-1)
 \ \ge\ \frac{(\sum_G L_G)^2}{C n^t\sum_G K_G}-\sum_G L_G
 \ \gg\ n^{1+t-\kappa_+}=n^{1.1052394}.
$$
Se usa $\sum_G L_G\asymp n$, $K_G\ll n^{\kappa_+}$ y el límite de grupos. Cada choque debe involucrar dos filas distintas y la misma pareja de productos no se repite por la observación final de B-355 §8. Buscaría primero si se pueden reunir esos choques dentro de los **mismos grupos** con la orientación creciente y los cupos originales. Esta condición necesaria no demuestra la agrupación ni el margen del #688.
