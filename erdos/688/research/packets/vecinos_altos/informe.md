# B-271 · Una clase por compañero alto y precios por incidencia

Codex, producción `vecinos_altos`, lote 132, 27 de diciembre de 2026 UTC. Base `36533c35658615a88cc3760e948bb99e0db76ffc`, copia `aea81612d90dfa628c2693065158a0b9334f56f4`, versiones 92/13/170. Prueba escrita de autor, pendiente de revisión independiente.

**Resultado.** En la banda alta completa de [B-268, (22)–(24)](../rectas_altas/informe.md), una cobertura de $n-o(n)$ sitios a corte tendente a $1/e$ fuerza $w\to0$ por el recuento de incidencias del §6. Una misma elección de filas deficientes debe entonces satisfacer las condiciones siguientes.

* Para toda subfamilia de masa recíproca $s$, dentro de ella quedan al menos $(s^2-o(1))n$ parejas ordenadas de compañeros. Se impone el lugar exacto de encuentro. Se puede reducir a un peso que tiende a cero el valor de cada encuentro donde el grado de la banda $P$ sea pequeño. Incluso así la desigualdad sobrevive a los borrados locales y a quitar las parejas que satisfacen juntas alguna de hasta $n^{0{,}498}$ condiciones polinómicas. Hay una versión con signos y vectores.
* Para cualquier cuota fija $\gamma n/q$ se pierde como máximo $(\gamma^2/4+o(1))n$ de las cuotas sumadas. Además hay una subfamilia de masa al menos $s_Q-2\gamma-o(1)$ que satisface **todas** las cuotas con compañeros de la propia subfamilia.
* Con solo $O(n^{0{,}253}/\log n)$ filas altas se forma un conjunto de sitios que reciben exactamente dos de esas filas. Casi toda la masa de los primos altos tiene que elegir una clase donde la densidad de esos sitios supere por un factor divergente su densidad en el intervalo. La condición (13b) conserva el sitio y las incidencias de los dos compañeros.
* Para comprobar la suma recortada con un coste adicional por cruces, bastan palabras de $n^{0{,}004+o(1)}$ clases altas y, por cada palabra, un programa lineal. La pérdida de la reducción en cualquiera de los dos sentidos es $o(n)$. El dual permite cobrar juntos en cada compañero los precios procedentes de consultas distintas. Una variante con $o(|Q|)$ clases reveladas permite exigir también que la pérdida interna de los altos sea pequeña.

El §3.6 recupera las cuotas sin pesos y la muestra de sitios bajo la hipótesis $\delta=o(\rho)$ de B-268, incluso sin suponer pérdida pequeña dentro de las bandas. La cota superior uniforme para las clases libres de $P$ **sigue abierta**. El §7 prueba una separación de orden de magnitud en un ensayo aritmético con listas adicionales. En una variante el máximo local llega hasta la escala $|Q|$ y toda elección simultánea solo consigue $O(n/\log n)$ parejas fuera de un centro. En otra, el máximo local pasa incluso dentro de cada subfamilia de masa fija, y toda elección de pérdida pequeña falla en el recuento recíproco. En el §8 las listas de un ejemplo finito son exactamente las filas que evitan la banda inferior. Un certificado por incidencias baja de seis a cinco el máximo de parejas sin ordenar.

**Pregunta y regla de parada.** Ensayé si una cota por compañero, con el mismo residuo en todas sus apariciones, descartaba una fracción fija de las cuotas de (24). La falsación exigía distinguir la masa de parejas de la de los sitios, probar alineaciones y comparar óptimos exactos. El objetivo era una pérdida de proporción fija o eliminar una hipótesis crucial. Se elimina aquí la necesidad de adivinar casi todas las clases altas o de suponer que un óptimo fraccional respeta las elecciones enteras. Identifico en §7 el primer fallo al intentar obtener la cota superior a partir del tamaño de las listas.

## 1. Filas, opciones y lugar de encuentro

Todos los exponentes decimales son racionales exactos. En $I=[1,n]\cap\mathbb Z$ escribo $\mathbb E$ para la media. Se toma una clase por primo de las bandas
$$
 S=(n^{0{,}368},n^{0{,}369}],\qquad
 P=(n^{0{,}4992},n^{0{,}4998}],\qquad
 Q=(n^{a},n^{b}],\qquad a=0{,}501 .
$$
Se admiten las dos filas de la tabla. Pongo $\kappa=2b-1$ y $L=n^\ell$.

| Uso | $b$ | $\kappa$ | $\ell$ |
|---|---:|---:|---:|
| Banda de B-268 | $0{,}502$ | $0{,}004$ | $0{,}064$ |
| Borrados incluso tras el redondeo del §5 | $0{,}5012$ | $0{,}0024$ | $0{,}05975$ |

Para una familia $A$ escribo $D_A$ para su grado, $U_A=1_{D_A>0}$, $w_A=\mathbb E(D_A-1)_+$ y $s_A=\sum_{p\in A}1/p$. Abrevio $w=w_{S\cup P\cup Q}$ y $N=|Q|$. Toda excepción de masa pequeña entre primos se mide con los pesos $1/p$, salvo indicación explícita de cardinalidad. Para $1\le z\le q$ pongo
$$
 X_{q,z}=\{z+jq:0\le j\le\lfloor(n-z)/q\rfloor\},\quad
 K_q=n/q,\quad T_q f(z)=K_q^{-1}\sum_{x\in X_{q,z}}f(x).
$$
Elijo $\rho\to0$, $\rho\ge1/\log n$. En las implicaciones de pérdida pequeña supondré $w=o(\rho^4)$. Si $w\to0$ siempre se puede tomar, por ejemplo, $\rho=\max(w^{1/5},1/\log n)$. En §3.2 indico cómo obtener (3) con $w=o(\rho)$.

Dadas **solo las clases de $P$**, las opciones y el peso de sitio son
$$
 \mathcal A_q=\{z:T_q U_P(z)\le\rho\},\qquad
 M(x)=\sum_{q\in Q}1_{\{x\bmod q\in\mathcal A_q\}},\qquad
 \omega(x)=
 \begin{cases}
 1 & D_P(x)\ge\rho^{-2},\\
 \rho^2 & D_P(x)<\rho^{-2}.
 \end{cases}                                                     \tag{1}
$$
Siempre se usa el representante positivo. El indicador de unión refuerza el de color único de B-268. Se permite una opción inactiva $\bot$ de fila vacía, que no entra en $M$.

Se fijan un conjunto $H$ de a lo sumo $n^{0{,}880}$ sitios y, para cada fila, $E_{q,z}\subset X_{q,z}$ de cardinal $\le n^{-0{,}061}K_q$. Se permite además una lista $\mathcal F$ de a lo sumo $n^{1-b}$ polinomios enteros primitivos, irreducibles sobre $\mathbb Q$, distintos salvo signo, de grado positivo $\le d$ y altura $\le n^h$, con $d,h$ fijos. En la necesidad los borrados y la lista pueden elegirse **después** de fijar las clases.

Para $q\ne r$ el coeficiente $A_{qz,ry}$ vale cero si falta alguna fila. En otro caso se toma el menor $j\ge0$ con $j\equiv(y-z)q^{-1}\pmod r$ y se pone $x=z+jq$. Como $qr>n$, el único encuentro posible es $x$ y lo hay precisamente si $x\le n$. El coeficiente vale $\omega(x)$ cuando hay encuentro y
$$
 x\notin H\cup E_{q,z}\cup E_{r,y},\qquad
 \rho^{-1}\le M(x)\le L,\qquad
 qr\nmid f(x)\quad(f\in\mathcal F).                               \tag{2}
$$
En los demás casos vale cero. Es simétrico. La última condición descarta exactamente los encuentros en que algún **mismo** polinomio cumple $q\mid f(z)$ y $r\mid f(y)$. La diagonal por primo es siempre cero.

**Teorema.** Si $w=o(\rho^4)$, retengo las clases altas originales $z_q$ que están en $\mathcal A_q$ y dejo las demás inactivas. Se pierde masa recíproca $o(1)$. Para esa misma elección, simultáneamente para todas las operaciones de (2) y todos los vectores reales $v_q$ de norma euclídea $\le1$ en cualquier dimensión finita,
$$
 \boxed{\quad
 \frac1n\sum_{q\ne r} A_{qz_q,rz_r}\langle v_q,v_r\rangle
 \ \ge\ \left\|\sum_{q\in Q}\frac{v_q}q\right\|^2-o(1).
 \quad}                                                         \tag{3}
$$
En el lado derecho se pueden conservar incluso los primos inactivos. La constante que multiplica el cuadrado es uno. No se multiplican entre sí dos máximos locales.

## 2. Cuentas previas y recorte del número de opciones

### 2.1. Primeros momentos

Para una banda de exponentes fijos $0<u<v\le1$ se tiene $s_A=\log(v/u)+O(1/\log n)$. Recuerdo la prueba empleada en [B-268, §2.1](../rectas_altas/informe.md). La suma de $\log p$ sobre las potencias $p^j$ en $(m,2m]$ está acotada por $\log\binom{2m}{m}\le m\log4$, por la valuación del binomial. Sumando intervalos diádicos se obtiene $\sum_{p^j\le X}\log p=O(X)$ y $\pi(X)\ll X/\log X$ separando en $\sqrt X$. En $\log(\lfloor X\rfloor!)$ se cambian los suelos a coste $O(X)$ y las potencias con $j\ge2$ cuestan $O(X)$ por la convergencia de $\sum_{m\ge2}\log(m)/(m(m-1))$. Por comparación con la integral de $\log t$ resulta $\sum_{p\le X}(\log p)/p=\log X+O(1)$ y por suma parcial la fórmula anunciada. Se tiene también $N\asymp n^b/\log n$. Para la cota inferior basta restar esta última suma con logaritmos en $n^b$ y $n^b/C$ para $C$ fijo suficientemente grande.

La cuenta por clase da $\mathbb E D_A=s_A+O(|A|/n)$. Por el resto chino cada pareja de primos distintos aporta $n/(pq)+O(1)$ en el intervalo. En particular, para $A=S,P$,
$$
 \mathbb E D_A(D_A-1)=s_A^2+O(n^{-0{,}0004}),\qquad
 \mathbb E D_SD_P=s_Ss_P+O(n^{-0{,}0004}).                         \tag{4}
$$
Se pagó también $\sum_{p\in A}1/p^2$. Uniformemente en $q,z$,
$$
 T_qD_S(z)=s_S+O(|S|/K_q)=s_S+o(1).
$$
Para cualquier elección alta parcial de grado $Y$, la unicidad del encuentro da $\mathbb EY^2\ll1+N^2/n\ll n^\kappa$. No se supone un segundo momento alto acotado.

### 2.2. Doble uso de la criba aditiva

Para cualquier función $f$ en $I$ se tiene
$$
 \sum_{q\in Q}\frac1q\sum_{z=1}^q |T_q f(z)-\mathbb E f|^2
       \le (n^\kappa+13)\mathbb E |f|^2.                          \tag{5}
$$
En efecto las fracciones $h/q$, $1\le h<q$, tienen separación circular $\ge n^{-2b}$. Para $G(t)=\sum_{x\in I}f(x)e^{2\pi ixt}$ se acota su cuadrado de módulo en cada centro por la media de $|G|^2$ en el intervalo centrado de longitud $n^{-2b}$ más la integral allí de $2|GG'|$. Por disjunción, Cauchy y Parseval, la suma es $\le(n^{2b}+4\pi n)\sum |f(x)|^2$. Parseval en cada grupo de residuos y división por $n^2$ dan (5).

Se sigue de (4) que $\mathbb E U_P\ge s_P-s_P^2+o(1)$ queda separado de cero. Aplicando (5) a $U_P$,
$$
 v=\sum_q|\mathcal A_q|/q\ll n^\kappa .
$$
Por dualidad de la estimación de $G$ recién probada, para coeficientes $c_{q,h}$ en esas frecuencias,
$$
 \mathbb E\left|\sum_{q,h}c_{q,h}e^{2\pi ixh/q}\right|^2
      \le(n^\kappa+13)\sum_{q,h}|c_{q,h}|^2 .
$$
Basta tomar producto escalar con una función unitaria y usar Cauchy. Al expandir las indicadoras de $\mathcal A_q$ y omitir la frecuencia cero, el lado izquierdo es $\mathbb E(M-v)^2$ y la suma de cuadrados de coeficientes es $\le v$. Por tanto
$$
 \mathbb EM^2\ll n^{2\kappa},\qquad
 |\{M>L\}|\ll n^{1+2\kappa-2\ell}.                                \tag{6}
$$
Esto es uniforme en las clases de $P$ aun sin hipótesis de pérdida pequeña.

### 2.3. Por qué se puede borrar el extremo superior de $M$

Pongo $D=D_S$. Uso la desigualdad truncada [B-253, (1)](../copias_filas/informe.md), con su [dictamen](../../reviews/lectura_copias/informe.md). Para $m$ primos en $(U,2U]$, $U\ge2$, $n<U^3$, una clase por primo, grado local $d_x$ y $k=\lceil n/U^2\rceil$, da
$$
 \sum_{x\in I}d_x(d_x-1)\min((d_x-2)_+,2k)\le24m^2\sqrt{mk}.
$$
Divido $S$ en $J=O(\log n)$ bandas de razón dos empezando en $n^{0{,}368}$, con la última recortada. En cada una $n<U^3$, $k\ge n^{0{,}262}$ y el lado derecho es $O(n^{1/2}U^{3/2})\ll n^{1{,}0535}$. Para $D_*=D1_{D\le n^{0{,}060}}$ resulta
$$
 \mathbb E D_*^3\le n^{0{,}0535+o(1)},\qquad
 \mathbb E(D-D_*)^2\le n^{-0{,}0065+o(1)}.                          \tag{7}
$$
En la primera cota se usa el cubo de la suma acotado por $J^2$ veces la suma de cubos, y cada cubo bajo el corte se controla por el sumando truncado más el grado, salvo una constante. En la segunda, si $D>n^{0{,}060}$, el grado máximo de banda $d_x\ge D/J$ da un sumando $\gg D^2n^{0{,}060}/J^3$.

Por Cauchy, $\mathbb E(D-D_*)Y\le n^{(-0{,}0065+\kappa)/2+o(1)}=o(1)$. Sobre $H\cup\{M>L\}$ el coste en $\mathbb E D_*Y$ es por Hölder de exponentes $3,2,6$ a lo sumo
$$
 n^{(2\cdot0{,}0535+3\kappa+\max(-0{,}120,2\kappa-2\ell))/6+o(1)}
       =o(1).                                                     \tag{8}
$$
El numerador del exponente vale $-0{,}001$ o $-0{,}0005$, respectivamente. Borrar las incidencias de $E_{q,z_q}$ cuesta $\le n^{0{,}060-0{,}061}s_Q$ al usar $D_*$. Esta es una estimación por **incidencias**. En la banda completa no se aplica el límite $L$ a la pérdida de parejas de un borrado local.

## 3. Prueba de la condición recíproca

### 3.1. Un peso de sitio que solo consulta $P$

Pongo $g_A=(D_A-1)_+/s_A$ para $A=S,P$. De (4),
$$
 \mathbb E g_A^2=1+O(w+n^{-0{,}0004}),\qquad
 \mathbb E(g_S-g_P)^2=O(w+n^{-0{,}0004}).
$$
En efecto $D_A(D_A-1)-(D_A-1)_+^2=(D_A-1)_+$, y la diferencia entre $D_SD_P$ y el producto de los dos excesos sin normalizar vale cero si falta una banda y $D_S+D_P-1$ en caso contrario. Así,
$$
 \mathbb E\frac{g_S^2}{\omega}
 \le \mathbb E g_S^2+
 \frac2{\rho^2}\left(\mathbb E(g_S-g_P)^2+
             \mathbb E g_P^2 1_{D_P<\rho^{-2}}\right)
 \le 1+o(1),                                                      \tag{9}
$$
pues el último término entre paréntesis es $O(w/\rho^2)$. De esta forma se evita multiplicar el error de aproximar $g_S$ por $g_P$ por el segundo momento, potencialmente grande, de los altos.

La masa recíproca de las clases altas originales que faltan en (1) es $\le\mathbb E D_Q U_P/\rho\le w/\rho$. Análogamente $\mathbb E D_Q U_S\le w$. Antes de los borrados, para las filas activas se sigue que
$$
 \mathbb E g_S\sum_{q\ \mathrm{activo}}v_q1_{X_{q,z_q}}
       =\sum_{q\in Q}v_q/q+o(1)
$$
en norma, por la cuenta de $T_q D_S$. Al restringir cada fila según (2), por ahora sin la condición polinómica, sea $V(x)$ la suma vectorial que queda. Sigue valiendo
$$
 \mathbb E g_S V=\sum_{q\in Q}v_q/q+o(1).
$$
En efecto los errores de §2.3 se pagan en norma porque $\|v_q\|\le1$. En $M<1/\rho$ hay como máximo $1/\rho$ filas simultáneas y se pierde a lo sumo $\mathbb E g_S/\rho=O(w/\rho)$. Aplicando Cauchy y (9),
$$
 \mathbb E\,\omega\|V\|^2
       \ge \left\|\sum_{q\in Q}v_q/q\right\|^2-o(1).
$$
La diagonal cuesta $o(1)$. En **cada** opción de (1) se tiene
$$
 \sum_{x\in X_{q,z}}\omega(x)
      \le \rho K_q+\rho^2(K_q+1).                                 \tag{10}
$$
Queda (3) con lista vacía. Esta prueba, hasta aquí, solo requiere $w_{S\cup P}=o(\rho^4)$, que falte masa $o(1)$ en las opciones activas y que $\mathbb E Y U_S=o(1)$ para su grado $Y$. No es necesario que se eviten entre sí las filas altas. Por eso el §4 incorpora también su coste interno.

### 3.2. Borrar parejas de una lista polinómica

De hecho, **para cualquier elección** entre las opciones de (1) el peso total que las condiciones polinómicas quitan a las parejas que pasan las demás pruebas de (2) es $o(n)$. Adapto la cuenta de resultantes de [B-262, §2](../momento_filas/informe.md) al coste por sitio de (10).

Las raíces enteras aportan a lo sumo $d|\mathcal F| L^2=o(n)$ por (2). Fuera de ellas, cada $f$ admite en un sitio $x$ a lo sumo $C$ primos incidentes $q$ con $q\mid f(z_q)$, ya que cada uno divide $0<|f(x)|\le(d+1)n^{h+d}$ y $q>n^a$. Aquí y en lo que sigue las constantes dependen solo de $d,h,a$.

Dos condiciones distintas de la lista tienen a lo sumo $C_0$ primos activos en común. Para verlo, el determinante de la aplicación $(U,V)\mapsto Uf+Vg$, con $\deg U<\deg g,\ \deg V<\deg f$ y salida de grado $<\deg f+\deg g$, es un entero no nulo por coprimalidad sobre $\mathbb Q$. Su módulo es $\le(2d)!\,n^{2dh}$. Si $q\mid f(z_q),g(z_q)$, la evaluación en $z_q$ módulo $q$ anula toda la imagen y es una forma no nula en la salida. Por tanto $q$ divide el determinante, incluso con descenso de grado.

Divido $Q$ en bloques diádicos $B$ y escribo $N_B=|B|$. Llamo grande en $B$ a $f$ si el número $N_{fB}$ de primos activos del bloque que cumplen su condición supera $2\sqrt{C_0 N_B}$, con $C_0\ge1$. Sean $k$ las condiciones grandes del bloque y $m_q$ el número de ellas que cumple $q$. Se tiene
$$
 \sum_{q\in B}m_q
 \le N_B+\sqrt{N_B\sum_{q\in B}m_q(m_q-1)}
 \le N_B+k\sqrt{C_0 N_B}.
$$
Por el umbral la suma es $\le2N_B$. Usando la razón dos en cada bloque, $\sum m_q/q\le4s_Q$. Así el peso de parejas fuera de raíces donde la condición común es grande en al menos un extremo es, en ambos órdenes juntos,
$$
 \le 2C\sum_q m_q\big(\rho K_q+\rho^2(K_q+1)\big)=o(n).
$$
Las demás parejas cuestan, por unicidad del lugar de encuentro, a lo sumo
$$
 4 C_0|\mathcal F|\left(\sum_B\sqrt{N_B}\right)^2
 \ll |\mathcal F|\,n^b/\log n=o(n).
$$
Aquí $\pi(X)\ll X/\log X$ y una suma geométrica dan la cota aun recortando el último bloque. Todo el argumento es uniforme tras ver las clases. El coste en valor absoluto controla también los productos escalares negativos. Termina la prueba de (3).

**Precisiones sobre los parámetros.** La misma demostración permite $|\mathcal F|=o(n^{1-b}\log n)$, con un control uniforme de ese pequeño orden. No se afirma que se puedan borrar todos los primos que satisfagan una condición de la lista. Se borran parejas con una condición común. Si se supone solo $w=o(\rho)$, en (1) se puede usar el umbral $\rho^{-1/2}$ y peso $\rho^{1/2}$ por debajo de él. En (9) el error adicional es entonces $O(w/\rho+n^{-0{,}0004}/\sqrt\rho)=o(1)$ y en (10) basta sustituir el segundo peso. Con estos cambios se conservan (3), (11) y (12).

### 3.3. Compañeros recíprocos y número de sitios

Para $F\subset Q$, pongo $d_q(F)=\sum_{r\in F}A_{qz_q,rz_r}$ y $d_q=d_q(Q)$. Tomando $v_q=1_F(q)$ en (3),
$$
 \sum_{q\in F}d_q(F)\ge n(s_F^2-o(1)).                            \tag{11}
$$
En particular, con $F=\{q:d_q<\gamma K_q\}$ y $\gamma>0$ fijo,
$$
 \sum_q(\gamma K_q-d_q)_+
      \le n(\gamma s_F-s_F^2+o(1))
      \le n(\gamma^2/4+o(1)).                                     \tag{12}
$$
El mismo argumento da $s_F\le\gamma+o(1)$. Si se eliminan uno a uno los primos cuyo grado interno actual es $<\gamma K_q$, en el conjunto final de **eliminados** $R$ cada pareja se cobra en su primer extremo eliminado. Luego $s_R^2\le2\gamma s_R+o(1)$ por (11). Quedan primos de masa al menos $s_Q-2\gamma-o(1)$ con cuota recíproca mínima, útil por ejemplo con $0<\gamma<\log(b/a)/4$. Cada unidad de grado exige un primo distinto. Se pueden usar borrados adversos a ambos extremos incluso si se coordinan tras ver la elección común. El conjunto que supera las cuotas puede depender del borrado.

El hecho de que $M$ mida opciones y no aciertos reales exige otra comprobación. Para **toda** elección de grado $Y$ entre las opciones, los encuentros con $Y\le1/\rho$ pesan en total $o(n)$. Fuera de $D_P\ge\rho^{-2}$ cuestan $\le\rho\sum_xY(x)=O(\rho n)$. Dentro, (4) da $O(\rho^4 n)$ sitios y el coste es $O(\rho^2 n)$. Así se pueden añadir a (11)–(12) las condiciones $Y>1/\rho$ y, en la elección original de pérdida pequeña, pertenencia a un conjunto de a lo sumo $2\rho wn$ sitios, pues $\sum(Y-1)_+\le nw$. Para una elección arbitraria con puntuación lineal el mismo umbral de $Y$ solo garantiza aquí $O(\rho n)$ sitios. Estas precisiones usan los pesos originales de (1).

En la segunda fila de la tabla hay una ventaja adicional. Aun si se elige primero cualquier solución entre las opciones, se pierden al aplicar después los borrados globales y locales a lo sumo
$$
 |H|L^2+2L\sum_q |E_{q,z_q}|
 \ll n^{0{,}9995}+n^{0{,}99875}=o(n)                              \tag{13}
$$
parejas ordenadas que pasaban los cortes de $M$. Junto con §3.2, esto preserva el valor de cualquier suma recortada del §4 hasta $o(n)$ después de elegir los borrados y la lista. No asegura la cuota individual de cada fila tras un borrado dirigido contra ella.

### 3.4. Una muestra común que produce muchos sitios distintos en cada fila

En la banda completa, con las hipótesis originales de (1)–(3), se obtiene la condición siguiente. Para cualesquiera borrados y lista polinómica, existe **una misma** palabra $T$ de $O(n^{0{,}253}/\log n)$ filas altas reales tal que, salvo para primos $q$ de masa recíproca $o(1)$, en la fila $X_{q,z_q}$ hay por lo menos
$$
 \rho^{-1} n^{0{,}502}/q                                          \tag{13a}
$$
**sitios distintos** que reciben cada uno dos compañeros distintos de $T$ cuyas incidencias con $q$ pasan (2). El conjunto de sitios que hay que consultar se puede obtener antes de considerar las opciones de $q$. Es la unión de los encuentros de dos filas de $T$ y contiene a lo sumo $\binom{|T|}{2}=O(n^{0{,}506}/\log^2 n)$ enteros. Luego se comprueban las incidencias con la opción de $q$. El conjunto y la palabra pueden depender de los borrados.

En general se pueden pedir $k$ compañeros de la misma palabra por sitio para $2\le k\le7$, cambiando el límite de longitud de la palabra a $3\alpha N+1$, donde $\alpha=n^{-(1-b)/k}$. En la banda estrecha se admite también $k=8$ y se reemplaza $0{,}502$ por $b$ en (13a). En todos estos casos $\alpha L=o(1)$.

Para probarlo, por (11) aplicado a los primos con $d_q<\rho K_q$, estos tienen masa $o(1)$, pues su masa $s$ cumple $s^2\le\rho s+o(1)$. Fijado un primo de los demás, sea $m_x$ el número de compañeros de $q$ en $x$ que pasan (2). Se tiene $A=\sum_x m_x\ge\rho K_q$ y $m_x\le L$. El número $e_q$ de sitios con $m_x>0$ cumple $\sum_q e_q\le2wn$ al sumar sobre todos los primos, por el exceso en los sitios de grado alto al menos dos. Salvo masa $o(1)$ podemos exigir $e_q\le\rho^4 K_q$. Los sitios con $m_x<2k$ gastan entonces $\le2ke_q=o(A)$ aciertos. Por convexidad en los demás,
$$
 \sum_x\binom{m_x}{k}\gg_k A^k/e_q^{k-1}
       \ge \rho^{4-3k}K_q\quad\text{salvo una constante fija}.
$$

Incluyo cada fila activa en $T$ con probabilidad $\alpha$, independientemente. En un sitio la probabilidad de recibir al menos $k$ compañeros es $\ge\frac12\alpha^k\binom{m_x}{k}$ para $n$ grande, contando exactamente $k$ y usando $(1-\alpha)^L\to1$. Para el mismo $q$, los conjuntos de compañeros de **sitios distintos** son disjuntos por $qr>n$. Los sucesos por sitio son por tanto independientes. La media del número de sitios logrados es $\gg_k\rho^{4-3k} n^b/q$ y su varianza no supera su media. Por Chebyshev la probabilidad de no llegar a (13a) es $o(1)$ uniformemente, dado que $k\ge2$ y $q\le n^b$. La masa recíproca esperada de los fallos es $o(1)$. Por Markov se puede respetar a la vez el límite de longitud y tener masa de fallos $o(1)$.

En particular, para excluir $w\to0$ bastaría que en toda palabra de la longitud indicada con $k=2$ hubiera una masa fija de primeros primos para los cuales ninguna opción alcanzase (13a). Se puede incluso omitir la prueba adicional de la incidencia con $q$ al buscar una cota superior. La condición local de (23) de B-268 no imponía que dos de los compañeros de cada sitio pertenecieran a una muestra corta común a casi todos los primos.

### 3.5. Concentración respecto de la propia densidad de la muestra

Se puede reforzar (13a) en el caso de dos compañeros. Este paso usa probabilidades de inclusión **distintas según el primo**, para evitar que las filas con muchísimos compañeros fijen por sí solas la densidad de referencia.

Sea $\alpha=n^{-(1-b)/2}$. Para una palabra $T$ llamo $V_T$ al conjunto de encuentros de exactamente dos filas suyas, recortadas por sus $E_{r,y}$, en sitios fuera de $H$ con $1/\rho\le M\le L$. El conjunto se calcula con $T$ y los datos de las opciones, sin usar las filas restantes. En la definición de $V_T$ se conservan los sitios aun cuando los dos compañeros entre sí satisfagan una condición polinómica. Hay una palabra de a lo sumo $\lceil4\alpha N\rceil$ clases, con $\rho^2 n^b/8\le |V_T|\ll n^{3b-1}/\log^2 n$, para la cual, salvo primos de masa $o(1)$, la fila alta elegida de $q$ recibe al menos
$$
 \boxed{\quad
 \max\left(\frac{n^b}{\rho q},\ \frac{K_q}{256\rho^4}\frac{|V_T|}{n}\right)
 \quad}                                                         \tag{13b}
$$
sitios distintos de $V_T$, cada uno con dos compañeros de $T$ que pasan todas las comprobaciones de (2) al emparejarlos con $q$. Así, incluso si hay muchos encuentros dentro de la muestra, la densidad de esos sitios en la opción de casi cada primo supera por un factor divergente su densidad en el intervalo entero.

**Recorte previo y energía.** Quito de las filas activas aquellas que tienen más de $\rho^4 K_q$ sitios de encuentro con alguna otra activa, contando ahora incluso encuentros que no pasan (2). El conjunto $G$ restante tiene masa $s_Q-o(1)$, por la misma suma $\le2wn$ de §3.4. Sea $I'_q$ el indicador de la fila de $q\in G$ quitando su $E_{q,z_q}$. Pongo
$$
 W=\{x\notin H:1/\rho\le M(x)\le L,\ \sum_{q\in G}I'_q(x)\ge2\}.
$$
En $W$ el número de parejas que quitan las condiciones polinómicas es $o(n)$ **incluso sin pesos**. La prueba de §3.2 se repite con $\rho^4 K_q$ en lugar de (10), pues en cada fila de $G$ solo se consideran sitios de encuentro. Sea $\delta_n=o(1)$ un mayorante común, uniforme en los borrados y la lista, de este coste dividido por $n$ y del error de (3).

Tomo $\sigma=\max(\rho,\delta_n^{1/4})$ y minimizo
$$
 B=\mathbb E\,1_W Z^2,\qquad
 Z=\sum_{q\in G} u_q I'_q,\quad
 0\le u_q\le1,\qquad \sum_{q\in G}u_q/q=\sigma .
$$
El conjunto de pesos es compacto y no vacío para $n$ grande. En un minimizador $B\ge\sigma^2-\delta_n\ge\sigma^2/2$ por (3) con $v_q=u_q$ en $G$ y cero fuera, dado que el cuadrado incluye la diagonal y domina todas esas parejas con pesos no negativos.

Para $q$ con $u_q<1$ se tiene
$$
 P_q=K_q^{-1}\sum_x1_W(x)I'_q(x) Z(x)\ \ge\ B/\sigma .
$$
En efecto, si $u_r>0$, trasladar masa infinitesimal de $r$ a $q$ aumenta $u_q$ en $q\,dt$ y disminuye $u_r$ en $r\,dt$. La derivada es $2(P_q-P_r)\ge0$ para primos distintos. Tomo la media con pesos $u_r/(r\sigma)$, que da $B/\sigma$ al otro lado. Las coordenadas saturadas tienen masa a lo sumo $\sigma=o(1)$.

**Muestreo.** Al calcular $P_q$, el aporte propio es $\le\rho^4$. Las parejas polinómicas cuestan $\le\sigma/8$ en esa media salvo primos de masa $\le8\delta_n/\sigma=o(1)$. Así para todos los demás $q$ no saturados, si $m_x$ denota la suma de $u_r$ en los compañeros $r\in G$ de $q$ que pasan (2) en $x$, se tiene
$$
 D'=\sum_x m_x\ge K_q B/(2\sigma),\qquad
 \sum_x(m_x^2-m_x)\ge (D')^2/(2\rho^4 K_q).
$$
La segunda cuenta usa Cauchy sobre a lo sumo $\rho^4 K_q$ sitios y $D'/(\rho^4 K_q)\to\infty$ uniformemente.

Incluyo cada fila de $G$ con probabilidad $\alpha u_r$ independientemente. Como $V_T\subset W$, la esperanza de $|V_T|/n$ es $\le\alpha^2 B/2$ por unión sobre parejas. Condicionado a $q\notin T$, para un sitio de la fila de $q$ la probabilidad de exactamente dos compañeros admisibles y ninguna otra fila muestreada en el sitio es al menos
$$
 \alpha^2(1-\alpha)^L\sum_{r<s}u_ru_s
 \ \ge\ \alpha^2(m_x^2-m_x)/4
$$
donde se suma solo sobre los compañeros admisibles del sitio y se usa $\sum u_r^2\le m_x$. Si el lado derecho es negativo basta la no negatividad de la probabilidad. El número de sitios logrados tiene media al menos $\alpha^2 K_q B^2/(32\sigma^2\rho^4)$ y varianza a lo sumo su media por la independencia entre sitios de §3.4. La media tiende a infinito uniformemente por $B\ge\sigma^2/2$, $\sigma\ge\rho$ y $\alpha^2 K_q=n^b/q\ge1$. Los primos de la propia muestra tienen masa esperada $\le\alpha s_Q=o(1)$. Fuera de ellos, salvo masa esperada $o(1)$ se consigue al menos la mitad de la media, que es $\ge\alpha^2 K_q B/(128\rho^4)$.

**Tamaño de $V_T$.** Denoto por $Y'_T$ el grado de las filas recortadas de la muestra. Para $C_T=\sum_{x\in W}\binom{Y'_T(x)}2$,
$$
 \mathbb E_T C_T=\frac{\alpha^2}2
 \left(nB-\sum_{q\in G}u_q^2\sum_{x\in W}I'_q(x)\right)
 =(1+o(1))\frac{\alpha^2 nB}2.
$$
La diagonal es $\le\rho^4 n s_Q=o(nB)$. Cada pareja aparece a lo sumo una vez. Dos indicadores de pareja con etiquetas disjuntas son independientes y dos parejas distintas que comparten un primo tienen probabilidad conjunta a lo sumo $\alpha^3$. Por tanto
$$
 \operatorname{Var}_T C_T\le\mathbb E_T C_T+O(\alpha^3 N^3)
                   =o((\mathbb E_T C_T)^2).
$$
En efecto $\alpha^3 N^3\ll n^{(9b-3)/2}$ y la media es $\gg \rho^2 n^b$, con $\rho\ge1/\log n$ y $5b<3$. Además $\mathbb E_T(C_T-|V_T|)\le\alpha L\mathbb E_T C_T$ al pedir una tercera fila en el sitio de cada pareja muestreada. Por Chebyshev y Markov, $|V_T|=(1+o(1))\alpha^2 nB/2$ con probabilidad $1-o(1)$.

Así se puede garantizar a la vez la longitud anunciada, $\alpha^2 B/4\le |V_T|/n\le2\alpha^2 B$ y masa real de fallos $o(1)$. Como $B\ge\rho^2/2$, se deducen las dos cotas de (13b) y el mínimo de sitios anunciado para $n$ grande. El máximo usa $|V_T|\le\binom{|T|}{2}$.

Por ejemplo, fijado $H$ de orden $o(n^{0{,}880})$ y sin cambiar las opciones, se puede repetir esta afirmación agregando los $V_T$ obtenidos al conjunto de borrado global hasta cubrir al menos $n^{0{,}880}/2$ sitios nuevos. El incremento es positivo y a lo sumo $O(n^{3b-1}/\log^2 n)=o(n^{0{,}880})$. Resultan $\gg n^{1{,}880-3b}\log^2 n$ conjuntos disjuntos, cada uno con (13b) para las mismas filas originales. Se permite que los primos excepcionales dependan del conjunto.

### 3.6. Hipótesis original de B-268, sin suponer pérdida pequeña en $P$ ni en $S$

Para comparar directamente con (24) de ese trabajo, supongamos ahora solo
$$
 B_0=1_{D_P=1},\qquad
 \delta=\sum_q\frac1q\min_z T_q 1_{\{D_S>0\}\cup\{B_0=1\}}(z)
           =o(\rho),\qquad 1/\log n\le\rho\to0 .
$$
En (1) se definen las opciones y $M$ con $B_0$ en lugar de $U_P$. Entonces (11) y (12) sobreviven con **peso uno**, todas las pruebas de (2) y una misma elección de clases. Se conserva (13a) sustituyendo el factor $\rho^{-1}$ de su umbral por $\rho^{-1/4}$, sin cambiar el corte $M\ge1/\rho$. Estas condiciones de comprobación solo consultan $P$. Con $\delta=o(\rho^4)$ se conserva el propio factor $\rho^{-1}$ de (13a).

En efecto, fijo simultáneamente un minimizador en cada primo. Retengo los que cumplen tanto la prueba de $B_0$ como $T_q U_S\le\rho$. Los demás tienen masa $\le\delta/\rho$. Para el grado $Y$ de los retenidos se cumple $\mathbb E Y U_S\le\delta$. Se puede repetir §2 porque $\mathbb E B_0\ge s_P-s_P^2+o(1)>0$ por (4).

Sustituyo $\omega$ por $U_S$ para demostrar primero (3). El propio $g_S$ está soportado allí y $\mathbb E g_S^2\le1+o(1)$ por (4), sin hipótesis de pérdida, porque $(D_S-1)_+^2\le D_S(D_S-1)$. Así se aplica Cauchy en ese soporte sin usar (9). Para el borrado $M<1/\rho$, en lugar de acotar $\mathbb E g_S$ se usa
$$
 \mathbb E\,g_SY1_{M<1/\rho}
 \le\sqrt{\mathbb E g_S^2\ \mathbb E(Y^2 U_S1_{M<1/\rho})}
 \ll\sqrt{\delta/\rho}=o(1).
$$
El resto de §3.1 sigue igual con $\delta$ en la intersección con $U_S$. Para (10) se tiene directamente $\sum_{x\in X_{q,z_q}}U_S(x)\le\rho K_q$ en las filas retenidas, suficiente para la diagonal y §3.2. Esto prueba (3) con $U_S$. Solo para los recuentos no negativos se aumenta luego el peso a uno, lo que da (11) y (12).

Para la muestra de §3.4 se sigue contando en $U_S=1$, donde ahora $\sum_q e_q\le\delta n$. Se elige $\eta=\rho^{1/4}$, o $\eta=\rho$ si $\delta=o(\rho^4)$. Salvo masa $o(1)$ el grado con ese peso es $\ge\eta K_q$ y $e_q\le\eta^4K_q$. La misma prueba da el umbral $\eta^{-1}n^b/q$ en sitios de $U_S=1$, que después se pueden contar sin consultar $S$. También §3.5 funciona con $\eta$ en los umbrales de masa y con $W,V_T$ **ambos intersectados** con $\{D_S>0\}$, pues las filas solo necesitan el recorte de encuentros en ese conjunto. Esta última normalización sí consulta $S$. No se deduce de esta variante que el tamaño de $V_T$ sin esa intersección sea comparable, ni que $w_Q$ sea pequeño.

## 4. Qué se puede cobrar por la pérdida entre altos

Hasta ahora el recuento es una condición necesaria. Para convertirlo en una prueba de incompatibilidad, una vez dados $P$, los borrados y la lista, se consideran todas las elecciones $z_q\in\mathcal A_q\cup\{\bot\}$. Se fijan coeficientes simétricos $0\le C_{qz,ry}\le1$ nulos para el propio primo o una opción inactiva, y costes $h_{q,z}\ge0$ con $h_{q,\bot}=0$. Escribo $c_q=\sum_r C_{qz_q,rz_r}$. Para $\lambda>0$ y $\gamma>0$ fijos la puntuación que se intenta maximizar es
$$
 J(\mathbf z)=\sum_q\left[\min(\gamma K_q,d_q)-\lambda(c_q+h_{q,z_q})\right].
                                                                    \tag{14}
$$
Se permiten $C,h$ nulos. Hay dos elecciones útiles que **no** omiten los cruces al haber pagado ya los borrados de (2).

**A. Coste fijado por las opciones.** En cualquier encuentro en $x$ tomo $C_{qz,ry}=\min(1,1/(\rho M(x)))$, y cero si no hay encuentro. Pongo $h=0$. En una elección de grado $Y$ se paga
$$
 \sum_q c_q=\sum_{x:Y(x)\ge2}Y(x)(Y(x)-1)\min(1,1/(\rho M(x)))
           \le\rho^{-1}\sum_x(Y(x)-1)_+ .
$$
En la elección del teorema es $o(n)$. El coste limita también las parejas que solo se encontrarían en sitios de pocas opciones. Si $M$ es muy grande comparado con $Y$, una cota pequeña de este coste no basta para deducir una pérdida interna pequeña.

**B. Un conjunto de marcas para medir la pérdida real.** Dado un conjunto $Z\subset I$, pongo $h_{q,z}=|Z\cap X_{q,z}|$ y $C_{qz,ry}=1$ si hay encuentro fuera de $Z$, cero en los demás casos. Para cualquier elección,
$$
 B_Z=\sum_q(c_q+h_{q,z_q})
     =\sum_{x\in Z}Y(x)+\sum_{x\notin Z}Y(x)(Y(x)-1)
     \ge \sum_x (Y(x)-1)_+.                                      \tag{15}
$$
Se probarán como $Z$ las uniones de hasta $\lceil3pN\rceil$ filas, una por primo usado, con $0<p<1$. Si se parte de una elección dada y se marcan independientemente sus filas con probabilidad $p$, en un sitio de grado $k$ el coste esperado es
$$
 k[1-(1-p)^k]+k(k-1)(1-p)^k\le pk+(k-1)_+/p .
$$
Para $k=0,1$ es inmediato. Para $k\ge2$ se resta $pk$ a la izquierda y se multiplica por $p/(k-1)$. Queda a lo sumo $2p(1-p)+pk(1-p)^k\le1/2+1/e<1$. Por Markov hay una realización de tamaño permitido y con $B_Z\le3(p\sum Y+p^{-1}\sum(Y-1)_+)$. Usando $p=\rho$ en la elección del teorema se consigue $B_Z=o(n)$. Para deducir (15) en otra elección no hace falta que coincidan sus filas con las que dieron $Z$. Esta segunda prueba permite revelar $o(N)$ clases adicionales, sin afirmar un ahorro de potencia para esa cantidad.

Por (12), con cualquiera de A y B y también sin coste,
$$
 \max J/n\ \ge\ \gamma s_Q-\gamma^2/4-o(1)                          \tag{16}
$$
bajo las hipótesis del teorema. En B se maximiza también sobre $Z$. Recíprocamente en B, si se alcanza $J/n\ge\gamma s_Q-e$, la masa inactiva es $\le e/\gamma$ y la pérdida interna por entero de las filas elegidas es $\le e/\lambda$. Completar las filas inactivas aumenta la pérdida a lo sumo en $e/\gamma+O(N/n)$. Esto distingue el significado de una cuota con error fijo del de una pérdida tendente a cero.

### 4.1. Un primer certificado sin revelar clases

Para cada opción escojo $0\le t_{q,z}\le1$ y números reales $l_{qz,r}$ tales que para toda pareja de opciones de primos distintos
$$
 l_{qz,r}+l_{ry,q}\ \ge\ (t_{q,z}+t_{r,y}) A_{qz,ry}-2\lambda C_{qz,ry}.
$$
Entonces
$$
 \max_{\mathbf z} J(\mathbf z)\ \le\
 \sum_q\max_z\left((1-t_{q,z})\gamma K_q-\lambda h_{q,z}
                                  +\sum_{r\ne q}l_{qz,r}\right).    \tag{17}
$$
En efecto, para cada mínimo de (14) uso la combinación convexa de las dos entradas con pesos $1-t,t$. Sumo por parejas sin ordenar y aplico la condición anterior. En cada máximo se paga el total de incidencias de **una sola opción**. El ínfimo se calcula mediante desigualdades lineales introduciendo un techo por primo. El §8 da un caso donde este certificado es exacto. En general no se ha supuesto que lo sea.

## 5. Una reducción con error aditivo $o(n)$ en ambos sentidos

Para las opciones dadas y los datos de (14), pongo $J_*=\max_{\mathbf z}J(\mathbf z)$. La reducción que sigue vale para cualquier matriz $A$ con las mismas restricciones de signo, cota uno y diagonal que $C$. No requiere la hipótesis $w\to0$.

Sea $m=\lceil\log_2(2n)\rceil$, $\epsilon=1/m$ y $\theta=m^4/n^{1-b}$ para $n$ suficientemente grande. Se puede cambiar el denominador por su parte entera para usar números racionales. Se prueban las palabras $T$ formadas por a lo sumo $\lceil3\theta N\rceil$ primos distintos y una opción, incluida la inactiva, en cada uno. Hay a lo sumo $\exp(n^{\kappa+o(1)})$ palabras. No se afirma tiempo polinómico para recorrerlas. Para **todas** las consultas $(q,z)$, incluso las no utilizadas,
$$
 \widehat d_{q,z}=\theta^{-1}\sum_{(r,y)\in T} A_{qz,ry},
 \qquad
 \widehat c_{q,z}=\theta^{-1}\sum_{(r,y)\in T} C_{qz,ry}.
$$
En cada primo $r$ tomo una distribución $u_{r,y}$ sobre sus opciones, fijada a la opción indicada si aparece en $T$. Defino
$$
 D_{q,z}(u)=\sum_{r,y}A_{qz,ry}u_{r,y},\qquad
 C_{q,z}(u)=\sum_{r,y}C_{qz,ry}u_{r,y}.
$$
Es esencial usar la misma distribución en todas las consultas. Para esta palabra se maximiza
$$
 \begin{split}
 \sum_{q,z}u_{q,z}B_{q,z},\qquad
 B_{q,z}&=\min(\gamma K_q,\widehat d_{q,z})
                          -\lambda(\widehat c_{q,z}+h_{q,z}),\\
 (1+\epsilon)D_{q,z}(u)&\ge \widehat d_{q,z}-\epsilon K_q,\\
 (1-\epsilon)C_{q,z}(u)&\le \widehat c_{q,z}+\epsilon K_q .
 \end{split}                                                      \tag{18}
$$
Es un programa lineal, con número de variables y restricciones polinómico en $n$ por palabra. Las palabras inviables se valoran en $-\infty$. Si $U$ es el máximo de los valores,
$$
 \boxed{\quad |U-J_*|\ll_{\gamma,\lambda}
                 \epsilon n+N^{3/2}=o(n).\quad}                   \tag{19}
$$
Esto permite prescindir de una hipótesis de realizabilidad de los óptimos fraccionales. El error no depende de la elección de las listas, de la matriz de encuentros ni de $Z$.

**De clases a palabras.** Para una elección integral fija, incluyo independientemente cada primo con probabilidad $\theta$ y guardo su opción. Si $d$ es la suma real de una consulta de pesos en $[0,1]$ e $\widehat d$ su estimación, se tiene simultáneamente
$$
 |\widehat d-d|\le\epsilon(K_q+d)
$$
con probabilidad $1-o(1)$ para todas las consultas de ambas matrices. En efecto para los sumandos $a_i\xi_i$ con $0\le a_i\le1$ e indicadoras independientes de media $\theta$, el logaritmo de la función generadora exponencial de la suma centrada es $\le\theta d t^2$ para $|t|\le1$, por $e^v\le1+v+v^2$ en ese intervalo y $\log(1+u)\le u$. Tomando $t=\pm\epsilon/2$ las dos colas cuestan juntas $\le2\exp(-\theta\epsilon^2 K_q/4)$. Basta la unión sobre un número polinómico de consultas. Por Markov se puede cumplir a la vez el límite de longitud.

La distribución puntual de la elección es admisible en (18). El mínimo recortado varía en $O_\gamma(\epsilon K_q)$. Para la cota inferior basta usar $\widehat d\ge(1-\epsilon)d-\epsilon K_q$ y truncar $d$ antes de ese lado derecho, y para la superior se usa la otra desigualdad cuando $d<\gamma K_q$. Para la elección óptima $\lambda\sum c_q\le\gamma ns_Q$ porque la elección vacía vale cero. Por tanto el coste total estimado difiere del real en $O_{\gamma,\lambda}(\epsilon n)$, y resulta $U\ge J_*-O_{\gamma,\lambda}(\epsilon n)$.

**De palabras a clases.** Basta considerar un óptimo no negativo de (18), ya que la palabra vacía con todas las filas inactivas da cero. Por tanto $\lambda\sum u_{q,z}\widehat c_{q,z}\le\gamma ns_Q$. Las dos restricciones de (18) dan
$$
 \sum_{q,z} u_{q,z}\big[\min(\gamma K_q,D_{q,z}(u))
                 -\lambda(C_{q,z}(u)+h_{q,z})\big]
 \ \ge\ U-O_{\gamma,\lambda}(\epsilon n)
$$
para una palabra ganadora. Para el segundo coste se usó $C_{q,z}(u)-\widehat c_{q,z}\le\epsilon(K_q+\widehat c_{q,z})/(1-\epsilon)$.

Elijo independientemente **una** opción por primo con esas distribuciones. Condicionado a la propia opción $z$ en $q$, la media del grado es $D_{q,z}(u)$ y su varianza es $\le N$ por independencia en los otros primos. La media del coste de parejas es exactamente $C_{q,z}(u)$. Al aplicar el mínimo al grado se pierde respecto del mínimo de la media a lo sumo $\sqrt N$ por Cauchy. Sumando resulta la otra mitad de (19). Si se quiere obtener una elección determinista, se sustituye cada mínimo por la cota inferior
$$
 \min(\gamma K_q,D_{q,z}(u))
       -\frac{(d_q-D_{q,z}(u))^2+t^2}{2t},
 \qquad t=\lceil\sqrt N\rceil .
$$
Su pérdida media es $O(\sqrt N)$. Se fija cada opción conservando o aumentando la media condicional de la suma de las cotas menos los costes. Solo intervienen momentos de orden a lo sumo dos de sumas de variables independientes tras fijar la opción propia.

### 5.1. Precios por consulta

Pongo $d^0_{q,z}=\widehat d_{q,z}-\epsilon K_q$, $c^0_{q,z}=\widehat c_{q,z}+\epsilon K_q$. Para cada palabra se puede sustituir el óptimo de (18) por el ínfimo, sobre precios $\xi_{q,z},\nu_{q,z}\ge0$, de
$$
 \begin{split}
 -\sum_{q,z}\xi_{q,z}d^0_{q,z}+\sum_{q,z}\nu_{q,z}c^0_{q,z}
 +\sum_r\max_{y\ \mathrm{permitido\ por}\ T}\Big[
 B_{r,y}
 &+(1+\epsilon)\sum_{q,z}\xi_{q,z}A_{qz,ry}\\
 &-(1-\epsilon)\sum_{q,z}\nu_{q,z}C_{qz,ry}\Big] .
 \end{split}                                                      \tag{20}
$$
Cada valor es una cota superior por suma de las holguras de (18) con estos precios. Para ver la igualdad, en el producto de símplices con $T$ fijada tomo la imagen que registra el objetivo y todas las holguras con signo de admisibilidad positivo. Resto el ortante no negativo. El conjunto es convexo y cerrado, al ser suma de un compacto y un cerrado. Si hay viabilidad, un punto $(t,0,\ldots,0)$ con $t$ estrictamente mayor que el óptimo se separa estrictamente por el vector que va de su punto más próximo en el conjunto a él. El vector es no negativo por la estabilidad al restar el ortante. La primera coordenada es positiva por viabilidad. Normalizándola a uno se obtienen precios con valor $<t$. Si no hay viabilidad, se separa análogamente el cero usando solo las holguras. Multiplicando esos precios por constantes crecientes se da valor $-\infty$ al ínfimo. El paso al máximo por primo usa que se maximiza una función lineal en cada símplex.

El orden es máximo en la palabra, ínfimo en precios y por último un máximo en **una** clase de $r$ para el total de los cobros recibidos por ese $r$. Si se cambia ese último máximo por la suma de máximos para cada consulta, se pierde la garantía (19).

## 6. Margen que bastaría

Por ejemplo, fije cualquiera de las dos bandas, $0<\gamma<\log(b/a)/4$ y $\lambda=1$. Bastaría que, para toda sucesión de clases de $P$ con $w_P\to0$ y todo $\rho\to0$ con $\rho\ge1/\log n$ y $w_P=o(\rho^4)$, se pudieran elegir $H,E,\mathcal F$ de modo que, con el coste A, en alguna subsucesión
$$
 U/n\le \gamma s_Q-\gamma^2/4-\Delta
 \quad\text{con alguna constante }\Delta>0.                       \tag{21}
$$
También bastaría el coste B maximizando $U$ sobre las marcas permitidas. Se pueden usar directamente precios de (20) para todas las palabras. El margen debe ser frente al lado derecho de (16). Ahorrar solo una potencia en la cota bruta $N^2$ y seguir por encima de esa escala no sirve.

En efecto una sucesión con $w\to0$ permite la elección de $\rho$ del §1 y da (16), contradiciendo (19) y (21). De no haber tal sucesión, por contradicción existe $c_0>0$ con $w\ge c_0$ para toda elección en las tres bandas y todo $n$ grande. A corte $\tau=\exp(-1-c_0/2)<1/e$ están incluidas las tres bandas. Para todos los primos $\tau<\log p/\log n\le1$ la media de incidencias es $\log(1/\tau)+o(1)$ por §2.1, incluido el coste $O(\pi(n)/n)$ de los suelos. La pérdida total domina la de las bandas y quedan al menos $(c_0/2-o(1))n$ huecos. Por monotonía $\limsup\varepsilon_n\le\tau$. Esta última conclusión es condicional. No he probado (21).

## 7. Falsación del paso de lo local a lo simultáneo

Aquí cambio explícitamente dos hipótesis. Mantengo $Q$ con $b=0{,}502$, reduzco $P$ a cualquier $P_0\subset P$ de a lo sumo $n^{0{,}497}$ primos y permito sublistas de las filas deficientes. No interviene $S$. Pongo $\rho=(\log n)^{-1/5}$. Todas las filas son deficientes para $P_0$, pues cada $p\in P_0$ acierta a lo sumo una vez en cada fila y $K_q\ge n^{0{,}498}$. Recalculo $M$ con las sublistas. En este ensayo uso **peso uno** en los encuentros, para que la reducción de $P$ no cause automáticamente la desaparición de la puntuación.

Se pueden fijar sublistas no vacías con las tres propiedades siguientes.

1. Salvo en el entero $1$, $M(x)\asymp n^{0{,}004}$ uniformemente. Se pasan ambos cortes de (2).
2. Dados cualesquiera borrados y lista polinómica del §1, dentro de **cada** $F\subset Q$ de masa recíproca $\ge\eta>0$ fija, salvo primos $q\in F$ de masa $o(1)$, la primera clase $1$ reúne por separado $\gg_\eta n^a$ compañeros distintos de $F$ en (2). Dentro de $Q$ se llega a $\gg N$ compañeros, incluso permitiendo borrados en ambos extremos. La puntuación normalizada de (23) de B-268 llega así a $\gg qN/n$, que en la franja final de anchura fija $\delta\in(0,b-a)$ es $\gg n^{0{,}004-\delta}/\log n$.
3. Hay elecciones con $w_{P_0\cup Q}=o(\rho^4)$. Sin embargo **toda** elección de pérdida interna alta $w_Q=o(1)$ produce solo $o(n)$ parejas de altos fuera de $1$. El propio sitio $1$ excede $L$. Por tanto la cuota simultánea en una masa fija se excluye incluso sin reducir el peso de los encuentros.

El §7.3 da además una variante para la cual **todas** las selecciones tienen $w_{P_0\cup Q}=o(\rho^4)$ y solo $O(n/\log n)$ parejas fuera de $1$.

### 7.1. Construcción y máximos locales

Ofrezco en cada $q$ el residuo $1$ y una sublista uniforme de $m=\lceil n^{0{,}004}\rceil$ residuos entre $2$ y $q$. Las sublistas aleatorias son independientes para primos distintos. Su masa $\sum_q(m+1)/q$ cumple la cota de §2.2. Fijo también $R=Q\cap(n^b/C,n^b]$ con la constante $C$ de §2.1, de modo que $|R|\asymp N$ pero $s_R=O(1/\log n)$.

Para cada $x\ne1$, a lo sumo un primo de $Q$ divide $x-1$. Salvo esa posible excepción la probabilidad de inclusión de $x\bmod r$ entre las opciones aleatorias es $m/(r-1)$. El número de estas ofertas que aciertan en $x$ tiene media $\asymp m$ en $Q$ y $\asymp m/\log n$ en $R$. Simultáneamente en todos los sitios ambos números quedan entre la mitad y el doble de sus medias, con probabilidad $1-o(1)$. En efecto para indicadoras independientes de medias posiblemente distintas y suma de medias $\mu$ el argumento exponencial de §5 da coste $2e^{-\mu/16}$ para apartarse de la media en $\mu/2$. Basta sumar en $x$. El sitio $1$ excede $L$.

Fijado $q$ y $r\ne q$, los sitios de $X_{q,1}\setminus\{1\}$ tienen residuos distintos y diferentes de $1$ módulo $r$. Hay al menos $K_q-1$ de ellos. La probabilidad de no ofrecer ninguno es
$$
 \le (1-(K_q-1)/(r-1))^m\le \exp(-n^b/(2r)).
$$
Por independencia en $r$ y la misma cota exponencial, simultáneamente todo $q$ tiene $\gg N$ compañeros ofrecidos en $R$, con probabilidad $1-o(1)$. Más aún, para $r\le n^b/\log^2 n$, la unión sobre todos los $q,r$ de la probabilidad de no ofrecer ninguno cuesta $o(1)$. Esos $r$ omiten masa recíproca $o(1)$ por §2.1 o por suma diádica con $\pi(X)\ll X/\log X$. Así para todo $F$ como en 2 hay al menos $(\eta/2)n^a-1$ compañeros disponibles en $F$ por primer primo.

Los borrados fuera de $1$ por $H$ cuestan $O(n^{0{,}880}m^2)=o(n)$ parejas de opciones, y los de todos los $E_{q,z}$ cuestan
$$
 O\left(m n^{-0{,}061}\sum_q K_q(m+1)\right)=o(n).
$$
Si se pierden al menos $c n^a$ compañeros en una familia de primeros primos, su masa recíproca es $o(n)/(c n^{2a})=o(1)$ para cada $c>0$ fijo. Para las condiciones polinómicas, si $f(1)=0$ entonces $f=\pm(X-1)$ y ninguna oferta aleatoria satisface la condición. Si $f(1)\ne0$, solo $O_{d,h}(1)$ primeros primos pueden dividirlo. Toda la lista afecta a masa $O(n^{1-b-a})=o(1)$. Esto prueba 1 y 2 con probabilidad $1-o(1)$.

### 7.2. Ocho momentos para todas las elecciones de las opciones aleatorias

Demuestro la estimación que controla las elecciones simultáneas. Escribo $(y)_j=y(y-1)\cdots(y-j+1)$. Con probabilidad $1-o(1)$, para toda subfamilia $F\subset Q$ y una elección en cada $q\in F$ de una de las $m$ opciones **distintas de $1$**, de grado $Y$,
$$
 \mathbb E(Y)_j=s_F^j+O(1/\log n),\qquad 1\le j\le8.                \tag{22}
$$
El antecedente [B-163/167](../poisson_altos/alcance.md) da una ley de Poisson y control del segundo momento en un régimen más general de ofertas condicionales. Una aproximación de leyes en variación total por sí sola no controla los momentos altos. Aquí la prueba es directa.

Pongo $\alpha=n^{-0{,}029}$, $u=\lceil n^{0{,}4735}\rceil$ y $L_0=C_2 n^{0{,}004}$ con $C_2$ fijo suficientemente grande para la cota de §7.1 en las ofertas distintas de $1$. Para cualquier palabra $T$ de a lo sumo $\lceil3\alpha N\rceil$ clases altas distintas de $1$, sin repetir primos, sea $Y_T$ su grado. Considero solo palabras con $\max Y_T\le L_0$, condición sobre la palabra misma. Para $1\le l\le7$ escribo
$$
 f_{T,l}=\alpha^{-l}(Y_T)_l.
$$
Para cada palabra prefijada, aun si usa clases ajenas a las ofertas, se tiene $\|f_{T,l}\|_\infty\ll n^{0{,}033l}$. Por (5) las clases $z$ tales que $|T_q f_{T,l}(z)-\mathbb E f_{T,l}|>1/\log n$ tienen suma de cardinales divididos por los primos respectivos $\ll n^{0{,}004+0{,}066l}\log^2 n$. Por ello el número de primos que ofrecen entre sus $m$ opciones aleatorias alguna de esas clases tiene media
$$
 \ll n^{0{,}008+0{,}066l}\log^2 n\le n^{0{,}470+o(1)} .
$$
Es suma de indicadoras independientes para la palabra fija. La probabilidad de alcanzar $u$ es a lo sumo la potencia $u$ de la media dividida por $u!$, sumando sobre subconjuntos de $u$ primos. Como $\log(u!)\ge u\log u-u$, su logaritmo es $\le-c u\log n$ para cierto $c>0$. Hay a lo sumo $\exp(O(n^{0{,}473}\log n))$ palabras. La unión sobre todas ellas y todos los $l$ cuesta $o(1)$. Fijo ofertas con esta propiedad y las de §7.1.

Para verificar (22) procedo por inducción en $j$. El primer momento se conoce por la longitud de las filas. Fijada una elección en $F$ y $l=j-1\ge1$, sea
$$
 b_q=\sum_{x\in X_{q,z_q}}(Y(x)-1)_l,\qquad
 \sum_{q\in F}b_q=n\mathbb E(Y)_{l+1}.
$$
Muestreo independientemente con probabilidad $\alpha$ las filas elegidas en $F$ y llamo $T$ a la palabra resultante. Para evitar la contribución propia del primo consultado, pongo
$$
 \widehat b_q=\alpha^{-l}\sum_{x\in X_{q,z_q}}(Y_{T\setminus\{q\}}(x))_l,
 \qquad f=f_{T,l}.
$$
Aquí $T\setminus\{q\}$ omite la clase si se tomó. La esperanza $\mathbb E_T$ respecto del muestreo da $\mathbb E_T\widehat b_q=b_q$ y $\mathbb E_T\mathbb E f=\mathbb E(Y)_l$, pues cada $l$-tupla ordenada sobrevive con probabilidad $\alpha^l$.

Cambiar el indicador de muestreo de $r\ne q$ afecta a lo sumo un término de $\widehat b_q$ por la unicidad del encuentro. El cambio es $O_l(\alpha^{-l}L_0^{l-1})$. Al revelar los indicadores independientes sucesivamente, las diferencias de las medias condicionales sucesivas están acotadas por esta misma cantidad y son ortogonales dos a dos al condicionar en la historia anterior. Sumando sus segundos momentos y aplicando Cauchy,
$$
 \mathbb E_T\sum_{q\in F}|\widehat b_q-b_q|
 \ll N^{3/2}\alpha^{-l}L_0^{l-1}
 \ll n^{0{,}753+0{,}029l+0{,}004(l-1)}\le n^{0{,}980}
 \quad\text{salvo constante}.                                   \tag{23}
$$
No se necesitará simultaneidad de la concentración en todas las consultas.

Salvo probabilidad $\exp(-c_3\alpha N)$ se tiene $|T|\le\lceil3\alpha N\rceil$, por comparación con una binomial de parámetros $N,\alpha$ y la estimación exponencial de §5. El suceso complementario es despreciable incluso para momentos polinómicos. En toda palabra corta así obtenida, salvo menos de $u$ primos excepcionales, para $q\in F\setminus T$ tenemos
$$
 \widehat b_q=K_q T_q f(z_q)=K_q(\mathbb E f+O(1/\log n)).
$$
Entre los excepcionales se acota $b_q\le N L_0^{l-1}$, porque $\sum_{x\in X_{q,z_q}}(Y(x)-1)\le N$. En total cuestan $\le uN L_0^{l-1}\ll n^{0{,}9995}$ incluso para $l=7$. Al pasar de los buenos a todos los primos en la suma de $K_q\mathbb E f$, se pagan los excepcionales y los de $T$ a coste $\le n(u+|T|)n^{-a}\mathbb E f$, de media $o(n/\log n)$ por la hipótesis inductiva. Por (23) se puede cambiar $\widehat b_q$ por $b_q$ en los buenos con error medio $o(n/\log n)$. Por consiguiente,
$$
 (1-\alpha)\mathbb E(Y)_{l+1}
  =\frac1n\mathbb E_T\sum_{q\in F\setminus T} b_q
  =s_F\mathbb E(Y)_l+O(1/\log n).
$$
Esto prueba (22) uniformemente. La selección de las ofertas con la propiedad de discrepancia para todas las palabras se hizo antes de fijar la elección en $F$.

### 7.3. Concentraciones, muchos centros y primer fallo

En una asignación arbitraria, llamo $F$ a los primos que usan una opción distinta de $1$. Fuera de $1$ la parte restante añade grado a lo sumo uno. Por (22), $\mathbb E D_Q^3 1_{x\ne1}=O(1)$ uniformemente. Luego
$$
 \mathbb E D_Q(D_Q-1)1_{x\ne1}
 \le\sqrt{w_Q\,\mathbb E D_Q^3 1_{x\ne1}} .
$$
Esto da 3, ya que eligiendo siempre $1$ se pierde en $Q$ a lo sumo $N/n$ por entero y añadir $P_0$ cuesta $O(n^{0{,}497-0{,}4992})$.

Se puede exigir una pérdida pequeña en **todas** las elecciones si fuera de $R$ se ofrece solo el residuo $1$. Se sigue teniendo $M(x)\asymp n^{0{,}004}/\log n$ fuera de $1$ por §7.1. En $Q$ se siguen reuniendo por separado $\gg N$ compañeros para masa $s_Q-o(1)$, esta vez sin la garantía dentro de cada $F$. Ahora los primos que usan opciones distintas de $1$ pertenecen a $R$. Su masa es $O(1/\log n)$, con lo que (22) da $O(n/\log n)$ parejas fuera de $1$ incluso contando las que tocan un primo de clase $1$, pues estas últimas cuestan a lo sumo dos veces la suma de las longitudes de las filas no centradas. Agregar $R$ y $P_0$ a las filas fijas aumenta la pérdida por entero en $O(1/\log n)$.

Hasta en esta variante se pueden elegir muchos centros tras ver las ofertas. En cualesquiera $\lfloor n^{0{,}003}\rfloor$ sitios distintos de $1$ se pueden asignar a cada sitio $\lfloor c_4 n^{0{,}001}/\log n\rfloor$ primos de $R$ distintos, sin repetirlos entre sitios. Basta escogerlos sucesivamente, pues el total usado es inferior al mínimo de ofertas de $R$ en un sitio si $c_4>0$ es suficientemente pequeño. La cota de parejas para todas las elecciones sigue siendo la misma.

**Primer fallo.** El número de opciones y los cortes de $M$ no permiten decidir la compatibilidad. Incluso los máximos locales dentro de cada subfamilia de masa fija pueden pasar mientras toda elección de pérdida pequeña falla en el recuento recíproco. En la variante final, una familia de compañeros de masa recíproca $o(1)$ abastece por separado la escala bruta $N$ en cada primer primo de masa casi completa. Al exigir una elección común se reduce la cota bruta $O(N^2)$ a $O(n/\log n)$ fuera de $1$. Para listas genuinas de (1) con $P$ de masa fija falta el paso de la criba a una cota simultánea para las palabras. No se dispone de la probabilidad de ofrecer una clase de discrepancia alta. La lista se calcula con el mismo $P$ para todos los primos. Tampoco se ha impuesto la evasión de $S$ en el ensayo. Si en una elección de pérdida pequeña se exigiese además $\mathbb E D_Q U_S=o(1)$, se podría conservar en §3.6 el peso $U_S$ y aplicar la prueba de (11) a las sublistas del ensayo. La única entrada allí que necesita la masa positiva de $P$ es (6), y aquí (6) vale directamente por §7.1 y $M(1)=N$. Se usaría un umbral de evasión de $S$ que tienda a cero suficientemente despacio y, si hiciera falta, se bajaría el límite inferior de $M$ a una escala más lenta. Fuera de $1$ el recuento seguiría siendo $o(n)$, en contradicción con (11).

## 8. Ejemplo aritmético finito con precios exactos

Tomo $n=257$, clases $1$ módulo $11$ y $13$, y los primos altos $29,31,37,41$. Exijo que cada fila evite por completo la unión de las dos clases inferiores. Esta vez no se retiran opciones de esas listas. Contando directamente los sitios se obtienen

| $q$ | Todas las opciones | Opciones que alcanzan individualmente a los otros tres primos |
|---|---|---|
| 29 | 4, 26 | 4 |
| 31 | 8, 19, 21 | 21 |
| 37 | 2, 6, 17, 28 | 2 |
| 41 | 3, 9, 11, 20, 22, 28, 31, 33, 39, 41 | 9, 31 |

Se cuenta cada encuentro con peso uno. Todos tienen $2\le M\le3$. El máximo local es tres para cada primo. Si se permite retirar un sitio de la primera fila antes de contar los compañeros, el máximo del mínimo es dos en los cuatro casos.

**Certificado.** En el triángulo de los tres primeros primos, la pareja $29,31$ requiere el residuo $4$ del primero. Con él, la pareja $29,37$ requiere $17$ en el tercero, incompatible con $31,37$. Hay a lo sumo dos parejas dentro del triángulo. También se certifica con (17) para la suma de grados sin recortar y sin costes, dividiendo por dos para contar parejas sin ordenar. Se carga un precio uno por cada una de las incidencias siguientes, y cero en las demás.

* A $29$ en clase $4$ por el vecino $31$, y en clase $26$ por $37$.
* A $37$ en clase $17$ por $29$, y en clase $2$ o $28$ por $31$.
* A $41$ en cualquier clase por cada uno de los otros tres.

Toda pareja posible queda pagada. La suma de los máximos de los precios por primo es $1+0+1+3=5$. La elección $(4,19,17,9)$ alcanza cinco parejas, con grados $(3,2,2,3)$. Sus cinco encuentros ocupan tres sitios distintos, $50,91,236$. Es el único óptimo de las 240 elecciones. Con las cuotas proporcionales $\gamma=1/3$, cada una estrictamente entre dos y tres, la suma recortada local es $13804498/1363783$ y el óptimo conjunto es $32258/3567$. Estas dos últimas cifras se obtienen por enumeración. El ejemplo verifica el conflicto de los cuantificadores y no modela las densidades asintóticas.

## 9. Relevo, cobertura de lectura y comprobaciones

**Antecedentes y alcance.** Ficha B-271 en `docs/research/priority-state.json`, clave `78473c8b35844e1548bfe6db0bea39218b0d921c48f6043c2e2a5f8ff0548763`. Verifiqué los cinco SHA-256 de `sources` en la base y copia citadas y en la referencia local `main` en `174ae6abacddb877d7142f188890aa69c1f349da`, versiones 94/13/177. Coinciden con los cinco de la ficha. Las nuevas entradas de estado sobre B-261 y B-270 no cambian estas fuentes. Sin remoto configurado. No se integraron cambios de otras copias.

Leí las instrucciones de la ronda, el estado, el documento del obstáculo, la ficha y los relevos pertinentes. Leí [B-268](../rectas_altas/informe.md) y [B-262](../momento_filas/informe.md) como antecedentes de autor. Se ha vuelto a probar lo necesario de la criba aditiva, la condición de compañeros y la cuenta de resultantes. La criba por sí sola no autoriza a intercambiar el orden de los máximos. En particular, el paso de (22) a (24) de B-268 no equivale a una cota conjunta. El recorte de (7) usa solo la entrada de [B-253](../copias_filas/informe.md) identificada en §2.3. Comprobé sus hipótesis con [el alcance](../copias_filas/alcance.md) y el [dictamen independiente](../../reviews/lectura_copias/informe.md). Los tres SHA-256 son, en ese orden, `3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1`, `58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f` y `60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334`.

Leí las decisiones de [B-256](../opus_particion/alcance.md), [B-259](../espectro_farey/alcance.md) y [B-163/167](../poisson_altos/alcance.md). La concentración en sitios compartidos de §3 no se deduce de la ley de una ventana ni de intercambiar un desplazamiento con una suma. La estimación (22) de esta nota tampoco aplica una hipótesis de aleatoriedad a las listas reales de $P$. Entre los antecedentes históricos consulté `concentracion/ronda3/{dispersion,dispersion_bloques,treinta,listas,fracciones}.md` y `concentracion/ronda5/pendientes.md`. La lectura del diario, el archivo de intentos, los anexos ajenos a la desigualdad truncada y los demás trabajos históricos fue parcial. No se usa un resultado externo de esos materiales.

**Reproducción.** Python 3.12.14, biblioteca estándar, sin archivos de datos. Ejecuté desde la raíz con `PYTHONDONTWRITEBYTECODE=1`, límite de 8 segundos por proceso y espacio de direcciones de $2\cdot10^9$ bytes. El [control propio](verificar.py) tiene SHA-256 `aa16b6c0d20b287c11728c1b900313d3f00a1a21f14c390e8ece621e1c96759e`.

```sh
python3 research/packets/vecinos_altos/verificar.py
python3 research/packets/vecinos_altos/verificar.py --self-test
python3 -O research/packets/vecinos_altos/verificar.py
python3 -O research/packets/vecinos_altos/verificar.py --self-test
```

Salida ordinaria, código 0, idéntica en los dos modos.

```text
CONTROL_OK índices (7096, 6, 6, 5554) cuotas (240, (3, 3, 3, 3), (2, 2, 2, 2), 10, 2, 5, 1, (4, 19, 17, 9), 3, '32258/3567', '13804498/1363783') marcas (660, 10560, 9726) precios (8, 113, 2, 4294) muestras (4864, 734, 117, 3) equilibrio (48, 16, 13, 4) potencias (((400, -12000, -250, -100, 7), (240, -11470, -410, -50, 8)), (47000, 47300, 98000, 99950))
```

La mutación sustituye el segundo residuo por uno optimizado para cada par dirigido, manteniendo el primero. Se compara con la enumeración por sitios de las asignaciones comunes. Sale por la salida estándar con código 10 en ambos modos.

```text
VIOLATION: una clase común por compañero, sitios 10 máximos 12
```

El control compara los 7096 índices por el resto chino y por intersección, incluidos ambos extremos del intervalo y la clase cero. Para §8 contrasta también borrados y dos polinomios lineales, uno con centro fuera del intervalo. Verifica la media de (15) en 10560 elecciones con marcas. Para (18) y (20) usa ocho palabras con $29,37$ fijados, probabilidad $1/2$, $\epsilon=1/7$, $\gamma=1/3$, coste A con $1/\rho=2$ y peso unitario de los encuentros. Prueba precios de una sola restricción por vez, escalando por ocho el objetivo y por siete la holgura. Hay 113 prolongaciones integrales factibles. En dos palabras factibles se mejora la cota sin precio.

Para §§3.4 y 7.2 se recorren 4864 muestras y se contrastan los factoriales con y sin la fila propia y la independencia por sitio. Se agregan dos familias de nueve primos, una concentrada en $91$ y otra en $91,236$, para alcanzar el orden ocho y tener varios sitios útiles. En §3.5 se verifican transferencias de masa en tres minimizadores racionales con $\sigma=1/20,1/15,1/10$ en el perfil óptimo del §8. Se recorren sus 48 muestras con $\alpha=1/5$, comprobando la diagonal, el cómputo de exactamente dos compañeros y los costes de varianza y ternas. Las potencias se expresan en unidades de $10^{-5}$ antes de las divisiones de (7)–(8). Los controles finitos no demuestran las estimaciones uniformes ni la dualidad general.

Repetí en los cuatro modos, con las mismas restricciones y sustituyendo la ruta, `research/packets/{rectas_altas,espectro_farey,momento_filas,copias_filas}/verificar.py` y `research/reviews/lectura_copias/control.py`. Cada ordinario dio `CONTROL_OK` y código 0, cada mutación dio `VIOLATION:` y código 10, con igualdad byte a byte entre ejecuciones sin y con `-O`. Los primeros contrastes negativos fueron respectivamente el término de doble coincidencia, el traslado de un arco, el término retirado en (14) de B-262, el signo de una copia y la valuación por déficit de rango.

```sh
python3 tools/verification/packet_gate.py check --packet-dir research/packets/vecinos_altos --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
```

La compuerta local pasó sin avisos ni errores, sin recibo. El control público y el de espacios pasaron. Comprobé también los dos archivos nuevos frente a `/dev/null`. No se ejecutó Lean ni se modificaron fuentes de otros encargos.

**Primer ensayo siguiente.** En (13b), para cada palabra con $\rho^2 n^b/8\le |V_T|\le\binom{|T|}{2}$ probaría primero la cota aun permitiendo contar todos los sitios de $V_T$ que caen en una opción, sin comprobar de nuevo sus dos incidencias. Bastaría que para toda elección baja de pérdida pequeña se pudiesen fijar borrados tales que, en cada palabra, una masa fija de primos careciera de opción que alcanzase el máximo de (13b). El conjunto de primos puede depender de la palabra. Si la relajación falla, se puede conservar la comprobación de las dos incidencias y usar los precios de (20) para cobrar a un mismo compañero los residuos incompatibles. Falta la cota uniforme para una masa fija, tanto en esta prueba como en (21).
