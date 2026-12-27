# B-188 · Restricción y cola del grado libre

Codex, producción de `restriccion`, 26 de diciembre de 2026.

**Encargo y ensayo inicial.** Para $1/e<u<v<2/5$ fijos, en $(n^u,n^v]$ elijo una clase libre $b_p$ por primo, mido el grado $D$ en $[1,n]$ y pongo $s=\sum 1/p$. Busco una banda y constantes $K,\epsilon>0$ tales que $\mathbb E D^2 1_{D>K}\le s^2-\epsilon$ eventualmente para toda elección. Por la cuenta de parejas y truncamiento daría pérdida lineal y mejora estricta en el #688. Primero examino la síntesis en $a/p$, separando fases arbitrarias y traslaciones. Contrasto las mayores potencias con un centro común, la restricción relajada y el ejemplo sobre un cuerpo. El criterio de parada alternativo es un avance aritmético cuantitativo o una barrera nueva con un ejemplo exacto.

## 1. Qué se obtiene

Queda abierta la cota pedida con $K$ fijo. Doy dos criterios suficientes nuevos y una separación cuantitativa entre los dos tipos de fases. El paso de restricción actúa sobre los índices de cada fila **después** de cortar a longitud $Y$ muy inferior a $n$. El paso de las ternas a un grado más bajo usa el coste en la posición de llegada condicionado a haber conservado la terna. Las comprobaciones finitas se distinguen de la prueba escrita.

Fijo los exponentes y la banda
$$
 u=0{,}368,\qquad v=0{,}3685,\qquad P=n^u,\quad Q=n^v,\qquad
 \mathcal P=\{p\text{ primo}:P<p\le Q\},\qquad \rho=n^{-0{,}001}.
$$
Sea $I=[1,n]\cap\mathbb Z$. En el perfil **libre** $b$, $I_p(z)$ indica $z\equiv b_p\bmod p$, $D(z)=\sum I_p(z)$ y $s=\sum_{p\in\mathcal P}1/p$. Las medias sin subíndice son en $I$. Defino
$$
 w=\mathbb E (D-1)_+,\qquad B(d)=\binom{(d-1)_+}2.
$$
Para el perfil de llegada se elige una de las dos filas de esta tabla. $H$ se emplea solo en la prueba de la transferencia, $\gamma$ es el exponente de $Y=n^{\gamma+o(1)}$ y $\beta=\rho t/j$ en la fila $j$.

| $j$ | $H(y)$ | $Y$ | $t$ | coste $V_j(k)$ | $Y\beta^3$ | $Q\beta$ |
|---|---|---|---|---|---|---|
| 1 | $y$ | $\lfloor n^{0{,}735}\rfloor$ | $n^{-0{,}107}$ | $1_{k=3}$ | $(1+o(1))n^{0{,}411}$ | $n^{0{,}2605}$ |
| 2 | $y^2$ | $\lfloor\sqrt n/\log n\rfloor$ | $n^{-0{,}064}$ | $\sqrt{(k-2)_+}$ | $(1+o(1))n^{0{,}305}/(8\log n)$ | $n^{0{,}3035}/2$ |

Por cada $p$ se prescribe un menú de $\lfloor\rho p\rfloor$ restos **no nulos**, de indicadora $M_p$. Esta es una elección de diseño, sin condición sobre el perfil libre. Para el tamaño de familia y los errores se fijan
$$
 (\varphi,\eta,\eta_0)=
 \begin{cases}
 (0{,}020,0{,}115,0{,}116)& j=1,\\
 (0{,}002,0{,}001,0{,}002)& j=2 .
 \end{cases}
$$
Se prescribe también una familia $\mathcal F$ de a lo sumo $n^\varphi$ tablas complejas $f(p,y,q)$ de módulo a lo sumo uno, que incluya la tabla constante uno. Puede depender de los menús. Si solo se quiere usar la tabla uno basta tomar esa familia.

En $[1,Y]\cap\mathbb Z$ se elige $C\subseteq\mathcal P$ y una clase del menú por primo de $C$. Escribo $R_p$ para su fila, vacía si $p\notin C$, $D_C$ para el grado y $s_C=\sum_{p\in C}1/p$. Para una escala $b'>0$ defino la discrepancia
$$
 \mathcal R_{b'}(C)=\sum_{p\in C}\ \max_{f\in\mathcal F,\,J}
 \left|\sum_{y\in R_p\cap J}\sum_{q\in\mathcal P\setminus\{p\}}
 f(p,y,q)\left(1_{R_q}(y)-\frac{b'}{\rho}\frac{M_q(y)}q\right)\right|.
 \tag{1}
$$
Aquí $M_q(y)$ usa el resto de $y$ y $J$ es un subintervalo arbitrario de la fila en orden creciente, incluido el vacío. La referencia retiene el menú dentro de la suma, necesario para tablas que lean sus entradas. El máximo se toma por separado en cada fila y después de elegir todas las clases.

Denoto por $\mathcal C_j$ los perfiles que satisfacen
$$
 |s_C-\beta s|\le \beta n^{-\eta},
 \qquad
 \mathcal R_\beta(C)\le Y\beta^2 n^{-\eta}.
 \tag{2}
$$
En particular cada pareja de etiquetas tiene **a lo sumo una posición** porque $pq>Y$. Para $C\in\mathcal C_j$ se tiene también
$$
 \sum_{p\in C}\max_J\left|\sum_{y\in R_p\cap J}
       (D_C(y)-1-\beta s)\right|\ll Y\beta^2 n^{-\eta}.
 \tag{3}
$$
Así, salvo una parte de masa relativa evanescente de las filas, los compañeros suman $(s+o(1))\beta Y/p$ y tienen la distribución uniforme de la fila en intervalos, con error aditivo $o(\beta Y/p)$. La conclusión sobre las excepciones sigue de Markov con pesos $1/p$. En la variante lineal el error de (1) bajo (2) y el de (3) son ambos $o(Y\beta^3)$, menores que la escala de las ternas. Incluso se pueden sumar $n^{0{,}006}$ pruebas e intervalos por fila manteniendo ese ahorro. En el §3.5 lo uso para dispersar los registros.

**Teorema.** En cualquiera de las dos filas de la tabla, para toda elección prescrita y cada $L\ge3$ fijo, uniformemente en todas las clases libres,
$$
 \boxed{\quad
 \max_{C\in\mathcal C_j}
   \frac{\sum_{y=1}^Y V_j(D_C(y))}{Y\beta^3}
 \ \ge\
 \frac13\mathbb E\big[\min(D,L)\,B(D)\big]-o_L(1).
 \quad}
 \tag{4}
$$
En particular las familias de (2) son no vacías eventualmente. Bastaría acotar el máximo por **cualquier constante fija** para una sola de las dos variantes y un diseño por cada $n$ suficientemente grande. Lo pendiente es probar un tope de esa clase. En (4) las ofertas, la selección de etiquetas y la medición del grado son en el intervalo corto, y el miembro derecho se refiere al intervalo completo original.

### Efecto de (4) para el #688

La capacidad y las parejas se calculan antes de cualquier transformación. Por el resto chino y el error de una unidad por pareja distinta,
$$
 \mathbb E D(D-1)=s^2+O(P^{-1}+Q^2/n),\qquad
 \mathbb E B(D)=s^2/2-w+o(1).
 \tag{5}
$$
Uso $s\to s_0=\log(v/u)>0$ por Mertens. Para recordar la entrada aritmética elemental, las potencias primas en $(m,2m]$ aportan a $\log\binom{2m}m$ al menos la suma correspondiente de $\log p$. Por intervalos diádicos se deduce $\sum_{p^k\le X}\log p\ll X$ y por separación en $\sqrt X$, $\pi(X)\ll X/\log X$. Factorizar $\lfloor X\rfloor!$ y estimar los redondeos por esa primera cota da $\sum_{p\le X}\log p/p=\log X+O(1)$ al quitar las potencias superiores por convergencia de $\sum_{m\ge2}\log m/(m(m-1))$. Sumación parcial da la fórmula de masa, también para todo corte positivo fijo.

Si el máximo de (4) está acotado por $A$, entonces para cada entero $K\ge3$ fijo
$$
 \limsup_{n\to\infty}\ \sup_b\,\mathbb E D^2 1_{D>K}
 \le \frac{6(K+1)^2}{K^2(K-1)} A
 \tag{6}
$$
usando $L=K$ y la monotonía de $d^2/B(d)$ para $d\ge3$. Es integrabilidad uniforme asintótica de los cuadrados. Si para algún $K$ fijo hay margen $\epsilon>0$ bajo $s^2$, por (5) y $d(d-1)1_{d\le K}\le K(d-1)_+$ se sigue $\liminf\inf_b w\ge\epsilon/K$. Una cobertura a corte fijo $c<u$ impondría $w\le-1-\log c+o(1)$ sumando las longitudes de todas las clases y usando $\pi(n)=o(n)$. Como $u>1/e$, por monotonía se obtendría $\limsup\varepsilon_n\le \exp(-1-\epsilon/K)$. No se afirma que la sola pérdida lineal implique (6).

## 2. Restricción por fila para fases lineales

Pongo $X=n-H(Y)$ y elijo $x$ uniforme en $[1,X]\cap\mathbb Z$. El perfil de partida $b$ queda fijo. Para cada $p$ busco las raíces de
$$
 x+H(a)\equiv b_p\pmod p,\qquad 0\le a<p.
$$
En el caso lineal se usa la única raíz si está en el menú. En el cuadrático se elige una de las dos raíces no nulas con probabilidad $1/2$ cada una, independientemente entre primos dado $x$, y se conserva si está ofrecida. En ausencia de raíces no nulas se omite $p$. Así se obtiene $C_0$ con una sola clase por etiqueta usada. Escribo $\alpha=\rho/j$. Para cada $y$ y cada primo $q$ se tiene
$$
 \mathbb E[1_{R_q(C_0)}(y)\mid x]= M_q(y)I_q(x+H(y))/j .
 \tag{7}
$$
Las dos raíces no nulas son distintas para primos impares. El cero está excluido en ambos diseños.

### 2.1. Criba que se emplea

Sea $e(z)=\exp(2\pi i z)$. Si las frecuencias $\theta_i$ tienen distancia circular al menos $Q^{-2}$ entre sí, para cualquier intervalo de $T$ enteros se cumple
$$
 \sum_l\left|\sum_i c_i e(l\theta_i)\right|^2
 \ll (T+Q^2)\sum_i|c_i|^2 .
 \tag{8}
$$
Basta la prueba dual. Si $F$ tiene frecuencias enteras en el intervalo, se traslada este a $[1,T]$ sin cambiar $|F|$. En arcos disjuntos de longitud $Q^{-2}$ alrededor de los $\theta_i$, cada $|F(\theta_i)|^2$ se acota por su media en el arco más la integral allí de $2|FF'|$. Sumar y aplicar Cauchy y Parseval da la cota dual. En particular para funciones $g_q$ centradas de período $q\in\mathcal P$ y varianzas $\le r$ en sus períodos, la separación de todas las fracciones no nulas $h/q$ da
$$
 \sum_q|\mathbb E_{y\le Y} f(y) g_q(y)|^2
 \ll (1+Q^2/Y)r\,\mathbb E_{y\le Y}|f|^2
 \tag{9}
$$
por Cauchy en cada $q$ y dualidad. Esta es la entrada de [B-171, §2](../ofertas_fijas/informe.md) y [B-176, §§2 y 5](../listas_intervalo/informe.md). Para $R(y)=\sum_q M_q(y)/q$, $\theta_q=|M_q|/q=\rho+O(1/q)$, (8) da
$$
 \mathbb E_{y\le Y}|R(y)-\rho s|^2
 \ll (1+Q^2/Y)\rho/P+P^{-2}=o(\rho^2),\qquad
 \mathbb E_{y\le Y} R(y)^2\ll\rho^2 .
 \tag{10}
$$
En particular (3) se sigue de (2). En efecto, al sumar la prueba uno se obtiene primero $\sum_y D_C^2\ll Y\beta$ por $R\le s$, $|C|\le Q s_C$ y $Q=o(Y)$. Sustituir en (1) el total de referencia por $\beta s$ cuesta a lo sumo
$$
 \frac{\beta}{\rho}\left(\sum_y D_C(y)|R(y)-\rho s|
             + P^{-1}\sum_y D_C(y)\right)=o(Y\beta^2 n^{-\eta}).
$$
Para el primer término basta Cauchy y $(1+Q^2/Y)/P=o(\rho\beta n^{-2\eta})$ en ambas filas. Para el segundo basta $1/P=o(\rho n^{-\eta})$. Estos cálculos sirven también con $(\alpha,\eta_0)$ en vez de $(\beta,\eta)$.

### 2.2. La estimación específica de las ramas

Demuestro
$$
 \mathbb E_{x,\mathrm{elección}}\mathcal R_\alpha(C_0)/Y
 \ll n^{o(1)}\left[
 \rho^{3/2} n^{(4v-1-\gamma+\varphi)/2}
 + n^{(v-\gamma+\varphi)/2}\right].
 \tag{11}
$$
Primero uso en lugar de la indicadora de $q$ su media condicional de (7). Para mayorar, sumo sobre **todas** las raíces ofrecidas de $p$, aunque solo se elija una. Fijada $a\in M_p$, parametrizo
$$
 x=b_p-H(a)+p l,\qquad y=a+pk,\qquad
 h(k)=\frac{H(a+pk)-H(a)}p .
$$
Elijo $1\le b_p\le p$. El índice $l$ recorre un intervalo de tamaño $X/p+O(1)$ y $k$ uno de tamaño $K=K_{pa}=Y/p+O(1)$. Entonces $x+H(y)=b_p+p(l+h(k))$. La clase de $q\ne p$ equivale exactamente a $l+h(k)\equiv c_q=(b_q-b_p)p^{-1}\bmod q$.

Sobre un intervalo de índices $k$ y con pesos $w_{kq}$ de módulo $\le M_q(a+pk)$, desarróllese en $l$ la suma
$$
 \sum_{k,q\ne p}w_{kq}\left(1_{l+h(k)\equiv c_q\bmod q}-1/q\right).
$$
Para cada $q$ la suma de cuadrados de sus coeficientes es
$$
 \sum_{r=1}^{q-1}\left|\frac1q
 \sum_k w_{kq}e\left(\frac{r(h(k)-c_q)}q\right)\right|^2
 \le\frac jq\sum_k |w_{kq}|^2 .
 \tag{12}
$$
En efecto $h(k)=k$ o $2ak+pk^2$, y $K<q$ eventualmente ya que $\gamma<2u$. Cada resto de $h(k)$ tiene a lo sumo $j$ preimágenes. Se añade el modo cero, se aplica Parseval y se usa Cauchy en cada fibra. La fase $-rc_q/q$ es común a todos los índices de la misma clase. El argumento de (12) en sí admite incluso una fase arbitraria por frecuencia, común a todos los $k$. En cambio, (7), la lectura en términos de aciertos y el transporte de las ternas sí usan las fases de clase.

Por (8) la media cuadrática en $l$ de la suma dividida por $K$ es a lo sumo
$$
 \ll (1+Q^2p/n)\,K^{-2}\sum_{k,q\ne p}\frac{M_q(a+pk)}q .
$$
Se pueden tomar el máximo sobre $\mathcal F$ con $w_{kq}=M_q(a+pk) f(p,a+pk,q)$ y el máximo sobre subintervalos con coste $O(|\mathcal F|\log^2(2Y))$ en el cuadrado. Para ello se completa a una potencia de dos con ceros. Cada intervalo es unión de a lo sumo dos intervalos diádicos por nivel. Cauchy cuesta un logaritmo y la suma de las cotas sobre todos los intervalos diádicos cuesta otro porque el numerador es aditivo en $k$.

En el promedio en $x$ la raíz $a$ interviene con probabilidad $\le 2/p$. Para volver a la suma sin normalizar de su fila, damos al máximo normalizado el peso $K/Y$. El total de los pesos promediados es $\ll\sum_p\sum_{a\in M_p}K/(pY)=\mathbb E_y R(y)\ll\rho$, salvo constante. Al promediar el cuadrado con los mismos pesos, se obtiene la cota
$$
 \ll n^{\varphi+o(1)}
       (1+Q^3/n)\frac QY\,\mathbb E_y R(y)^2,
$$
pues $1/K\ll Q/Y$ y la suma en $p,a,k$ con peso $M_p(a)/p$ equivale a sumar en $y$ con peso $R(y)$. Cauchy y (10) prueban el primer término de (11).

Para la fluctuación de las elecciones en (7), dado $x$ y fijada una rama $(p,a)$, cada $q\ne p$ puede aparecer en a lo sumo $j$ posiciones de la rama. Las elecciones de distintos $q$ son independientes. Llamando $U_{pa}$ al total de incidencias posibles en la rama con $q\ne p$ antes de elegir signos, la varianza para un intervalo es $\le j$ veces ese total restringido al intervalo, por Cauchy. El mismo argumento diádico controla el cuadrado del máximo por $O(|\mathcal F|\log^2(2Y)U_{pa})$ en esperanza. Fijado $x$, hay a lo sumo $jQ$ ramas. Además
$$
 \mathbb E_x\sum_{p,a} U_{pa}
 \le \sum_{y\le Y}\mathbb E_x D(x+H(y))(D(x+H(y))-1)\ll Y
$$
por (5) y $X\sim n$. Cauchy da el segundo término de (11). Esta fluctuación es nula en el caso lineal.

## 3. Transferencia con el mismo presupuesto y un solo perfil

### 3.1. Ternas ofrecidas

En el intervalo original tomo $z$ con
$$
 H(Y)<z\le X,\qquad 3\le d=D(z)\le T=n^{0{,}106}.
$$
Descartar los dos extremos cuesta $o(n)$ en masa de parejas por el resto chino en un tramo de longitud $H(Y)=o(n)$. Para el recorte de grado basta
$$
 \sum_{z\in I} D(z)^3\ll n+Q^3,\qquad
 \sum_{D>T}D^2\ll(n+Q^3)/T=o(n),
 \tag{13}
$$
porque tres primos tienen a lo sumo un encuentro, y $3v=1{,}1055$. Es una cota deliberadamente elemental. En cada posición conservada doy a **toda** terna peso $\lambda_d=\min(d,L)/d$. Se obtiene una colección $\mathcal E$ de ternas distintas con pesos $w_e\le1$ y suma
$$
 U=\sum_e w_e=\frac n3\mathbb E[\min(D,L) B(D)]+o_L(n)=O_L(n).
$$

Para un orden fijo $e=(p,q,r)$ de cada terna, se tiene
$$
 \sum_e w_e\mathbb E_{y\le Y} M_p(y)M_q(y)M_r(y)
       =\rho^3 U+o_L(n\rho^3).
 \tag{14}
$$
Detallo el coste de sustituir cada factor por su media. Con $A_{pq}=M_pM_q$ se tiene $\sum_{p,q}\mathbb E_y A_{pq}\le Q^2\mathbb E_y R^2\ll Q^2\rho^2$. Por (9), Cauchy y la unicidad de la terna, el coste en $M_r-\theta_r$ es
$$
 \ll_L \sqrt{n(1+Q^2/Y)\rho\, Q^2\rho^2}.
$$
El redondeo de $\theta_r$ cuesta a lo sumo $U/P$. Tras sustituir $M_r$ por $\rho$, los pesos $d_{pq}=\sum_{r}w_{pqr}$ cumplen $\sum d_{pq}^2\le Q U$. El coste en $M_q-\theta_q$ es por (9)
$$
 \ll_L \rho\sqrt{nQ(1+Q^2/Y)\rho\,Q\rho},
$$
ya que $\sum_p\mathbb E_y M_p\ll Q\rho$. Estos errores son $o_L(n\rho^3)$ porque $2v-(1+\gamma)/2+3(0{,}001)/2\le -0{,}0115$. Para el último factor basta $|\mathbb E_y M_p-\rho|\ll P^{-1}+\rho Q/Y$ por redondeo.

Si la terna se realiza en $z$, cada $y\le Y$ da un desplazamiento admisible $x=z-H(y)$. Con ese $x$, su probabilidad de sobrevivir en $y$ es $j^{-3} M_p(y) M_q(y) M_r(y)$. La relación $z=x+H(y)$ es inyectiva en $y$ para un $x$ fijo. Por (14), la esperanza del peso $U_0$ de las ternas transportadas es
$$
 \mathbb E U_0=\frac YX\,j^{-3}\big(\rho^3 U+o_L(n\rho^3)\big)
             =Y\alpha^3(U/n+o_L(1)).
 \tag{15}
$$
Esta cuenta usa las ofertas de cada terna en el intervalo corto. No supone uniformidad sobre tres residuos en un intervalo de longitud menor que su producto.

### 3.2. Descartar los desplazamientos malos

Llamo bueno a $C_0$ si
$$
 |s_{C_0}-\alpha s|\le \alpha n^{-\eta_0},
 \qquad
 \mathcal R_\alpha(C_0)\le Y\alpha^2 n^{-\eta_0}.
$$
Puesto que cada opción $a$ reclama un solo resto de $x$ módulo $p$ y tiene probabilidad de elección $1/j$ dado ese resto, la media de $s_{C_0}$ es $\alpha s+O(P^{-1}+Q/n)$. Para dos opciones en primos distintos el error en su probabilidad conjunta respecto a $1/(j^2pq)$ es $\le1/X$. Al sumar las covarianzas con pesos $1/(pq)$ y las diagonales por primo se obtiene
$$
 \mathbb E|s_{C_0}-\alpha s|^2\ll \rho/P + Q^2/n+P^{-2}.
$$
La probabilidad de fallo en la masa es $o(\rho^3)$ por Chebyshev. En (11) los dos exponentes, incluida la potencia de $\rho$, son $-0{,}122$ y $-0{,}17325$ en la variante lineal y $-0{,}0135$ y $-0{,}06475$ en la cuadrática. Luego la probabilidad del otro fallo es $\ll n^{-0{,}004+o(1)}=o(\rho^3)$ por Markov y $\mathbb E\mathcal R_\alpha(C_0)=o(Y\rho^3)$.

Para ver que esto basta incluso con peso de ternas se usa el coste cuadrático. En cada $y$ de grado retenido $k\le d$ se tiene $\lambda_d\binom{k}3\le (L/3)B(k)$. Al usar la tabla uno resulta
$$
 U_0\le \frac L6\sum_{y\le Y}D_{C_0}(D_{C_0}-1)
 \ll_L \mathcal R_\alpha(C_0)+Y s_{C_0},
$$
pues $|C_0|\le Q s_{C_0}$, $Y\gg Q$ y $\alpha/\rho\le1$. Como $s_{C_0}\le s\ll1$, el descarte cuesta $o_L(Y\rho^3)$ en (15). Hay un $C_0$ bueno con $U_0\ge Y\alpha^3(U/n-o_L(1))$. Si el miembro inferior no es positivo, basta cualquier $C_0$ bueno.

### 3.3. Adelgazar sin perder la regularidad

Fijo ese $C_0$. Conservo sus primos independientemente con probabilidad $t$, sin cambiar la clase. Se cumple (2) con probabilidad $1-o(1)$ aun condicionando a conservar **cualesquiera tres** de esos primos. Para la masa la media condicionada es $t s_{C_0}+O(1/P)$ y la varianza es $O(\beta/P)$. Chebyshev basta en las dos escalas.

Para (1) sea $E$ el conjunto de hasta tres etiquetas fijadas. En cada fila que se conserve, la parte determinista $t$ veces el error anterior suma en esperanza a lo sumo
$$
 t^2\mathcal R_\alpha(C_0)+ O\big(t(Q+Y/P)\big).
$$
En una fila de $E$ se usó la cota trivial de $Q$ compañeros en total por unicidad de la pareja y $O(Y/P)$ para la referencia de (1) porque $R(y)\le s$. Los compañeros de $E$ cuyo coeficiente cambia de $t$ a uno cuestan en total $O(\mathbb E|C|)\ll Q\beta+1$ por unicidad de cada pareja. Para el resto llamo $U_p$ al número de aciertos de compañeros a lo largo de la fila antes de adelgazar. Por (3) con $\alpha$ y la tolerancia más pequeña del perfil bueno, $\sum_{p\in C_0}U_p\ll Y\alpha^2$. Por independencia de los compañeros, la varianza en un intervalo se acota por $t$ veces los aciertos en él, ya que cada compañero interviene a lo sumo una vez. El máximo en cada fila cuesta $O(\sqrt{|\mathcal F|tU_p}\log(2Y))$ en media como en (11). Al sumar sobre las filas retenidas, por Cauchy y $|C_0|\ll Q\alpha$, resulta
$$
 \ll \sqrt{|\mathcal F|}\log(2Y)
      \big(t^{3/2}\sqrt{Q\alpha\,Y\alpha^2}+\sqrt{t Q}\big).
$$
Aquí se usó $U_p\le Q$ en $E$. Todos estos errores son $o(Y\beta^2 n^{-\eta})$. Para detallar los márgenes, en la variante lineal el exponente de esta última cantidad es $0{,}404$ y en la cuadrática es $0{,}369$ salvo el logaritmo. El del término $t^2\mathcal R_\alpha$ es menor al menos en $0{,}001$. Los de $t(Q+Y/P)$ y $Q\beta+1$ no exceden $0{,}3045$ y los dos de la fluctuación son a lo sumo $0{,}39975+o(1)$ en la lineal y $0{,}33775+o(1)$ en la cuadrática. Se aplica Markov.

### 3.4. Pago por posición de llegada

En el caso lineal, dada la supervivencia de una terna de las que se cobran, la probabilidad de un cuarto acierto es a lo sumo $tT=o(1)$ por (13). Si (2) vale y no hay cuarto acierto la posición cuenta una unidad, mayor o igual que $\lambda_d$. Distintas ternas así pagadas usan distintas posiciones.

En la variante cuadrática, si el grado final es $k\ge3$, repártase el pago por igual entre sus ternas. Cada una recibe
$$
 \frac{\sqrt{k-2}}{\binom k3}=\frac{6}{k(k-1)\sqrt{k-2}}\ge 6k^{-5/2}.
$$
Condicionando en conservar una terna, la media del nuevo grado $k$ es $\le 3+t(d-3)$, aunque sobrevivan todos los demás aciertos al paso de las ofertas. Sea $G$ el suceso (2). Por Jensen en $G$ y positividad, el pago medio condicionado a la terna, dando valor cero fuera de $G$, es al menos
$$
 \frac{6\,\Pr(G\mid\text{terna})^{7/2}}{(3+td)^{5/2}} .
$$
Para $td\le1$ esto supera $1/16$ eventualmente. Si $d\ge16L$ basta, pues $\lambda_d\le 1/16$. Cuando $d<16L$, la probabilidad condicional de conservar al menos a un cuarto primo es $\le16Lt=o_L(1)$ y se cobra una unidad si hay tres y se cumple (2). Para $td>1$ el cociente de la cota de Jensen entre $\lambda_d$ es $\gg_L t^{-5/2}T^{-3/2}$, que tiende a infinito ya que $5(0{,}064)-3(0{,}106)=0{,}002$. Esto explica el exponente de la raíz en la tabla. Para el coste $B(k)$ se podría usar directamente el pago $3/k$, lo que permitiría $3/(3+t(d-3))$ sin recorte al no descartar fallos.

En los dos casos el pago esperado condicionado a conservar la terna, contando solo perfiles de (2), es al menos $(1-o_L(1))\lambda_d$. Multiplicando por $t^3$ y sumando las ternas transportadas, la esperanza del coste con (2) es al menos
$$
 Y\alpha^3 t^3 (U/n-o_L(1)).
$$
El máximo entre los perfiles buenos lo domina. Esto prueba (4).

### 3.5. Dispersión de los registros lineales

En la variante $j=1$ se puede pedir lo siguiente sin cambiar el criterio de acotación por una constante. Un registro es una posición de grado exactamente tres con sus etiquetas. Se fija $A_0>0$. En el subconjunto de registros que se cobra se exige que toda etiqueta activa $p$ aparezca al menos $A_0 N_p$ veces, donde $N_p=Y\beta^2/p$. Además, para cada una de esas etiquetas se exigen las dos condiciones que siguen.

1. En cualquier unión de a lo sumo $n^{0{,}006}$ intervalos de $R_p$ con un total de a lo sumo $\beta Y/p$ posiciones, se encuentran a lo sumo el $1\%$ de sus registros.
2. Se permiten hasta $n^{0{,}006}$ pares $(f,J)$ con $f$ de valores cero o uno en $\mathcal F$ e intervalo $J$ de la fila. Si
   $$
     \sum_{(f,J)}\sum_{y\in R_p\cap J}\sum_{q\ne p}
                f(p,y,q)\frac\beta\rho\frac{M_q(y)}q \le N_p,
   $$
   a lo sumo el $1\%$ de sus registros tienen algún compañero $q$ y posición $y\in J$ con $f(p,y,q)=1$ para alguno de los pares elegidos. Todos los pares se pueden elegir **después** de conocer los registros.

Sea $J_*(C)$ el máximo de registros bajo estas condiciones. En cada $C\in\mathcal C_1$ se cumple
$$
 \sum_{y=1}^Y 1_{D_C(y)=3}\le J_*(C)+O_{A_0}(Y\beta^3).
$$
Para probarlo, se parte de todos los registros. Si en una etiqueta activa falla alguna de las condiciones, se quitan de la cuenta todos los registros de esa etiqueta. Las filas originales no cambian. Para cada etiqueta se paga a lo sumo una vez. Si el motivo es frecuencia baja, el coste total se acota por $A_0\sum_p N_p$ sumando en $C$, que es $O_{A_0}(Y\beta^3)$ por (2). En el primer caso de concentración se descompone la unión en intervalos disjuntos y se cobran los compañeros. El coste para esa etiqueta es a lo sumo cien veces $sN_p$ más cien veces $n^{0{,}006}$ por el error de su fila en (3). En el segundo se cobran los aciertos detectados, pagando a lo sumo cien veces $N_p$ más cien veces $n^{0{,}006}$ por el error en (1). Ambos errores sumados en todas las etiquetas son $O(Y\beta^2 n^{-0{,}109})=o(Y\beta^3)$. El proceso acaba por finitud. Así, una cota $J_*(C)=O(Y\beta^3)$ para todos los perfiles de (2) también bastaría en (6) con una constante ajustada. No se presupone que los propios registros estén equidistribuidos en cada fila.

Dadas las ternas de estos registros, aun sin sus posiciones, hay una consecuencia adicional. Dos compañeros con clases conocidas fijan la posición porque el producto de sus módulos supera $Y$. Así determinan la clase del tercer primo. Para cada primo activo, las parejas de sus compañeros son disjuntas por unicidad de la pareja en el intervalo. Hay al menos $A_0 Y\beta^2/Q\gg_{A_0} n^{0{,}1505}$ de ellas. Tomando cada primo activo con probabilidad $n^{-0{,}07525}\log n$ independientemente, la probabilidad de no tomar ninguna pareja entera para un primo dado es $\le \exp(-c_{A_0}\log^2 n)$. Por la unión de las excepciones y Markov para el tamaño, se pueden dar solo las identidades y clases de $O(n^{0{,}18525}\log n)$ primos para determinar todas las demás clases activas. La versión de B-184 en la referencia local reciente, con otra banda y otra longitud, usa cuatro parejas para fijar la clase en el paso de determinación. Aquí basta una pareja por la reducción de longitud, aunque los exponentes de las muestras no son comparables directamente.

## 4. Un obstáculo para la relajación de las fases

Escribo $m=|\mathcal P|$, $A=\sum_{p\in\mathcal P}p^{-1/2}$ y $Y_*=\lfloor\sqrt n\rfloor$. La síntesis exacta para $D-s$ y su relajación son
$$
 F(z)=\sum_{p\in\mathcal P}\frac1p\sum_{a=1}^{p-1}
            c_{p,a}e(az/p),
 \qquad
 c_{p,a}=e(-ab_p/p)\quad\text{o bien}\quad |c_{p,a}|=1 .
$$
En todo $I$ la cota cuadrática (8) da $\mathbb E|F|^2\ll s$ en ambas clases. En cambio, hay una separación de potencia con **las mismas frecuencias y las mismas amplitudes** al restringir a los cuadrados. Se tiene
$$
 \begin{split}
 \max_{\rm libres\ por\ primo}
 \frac1n\sum_{y\le Y_*}|F(y^2)|^2
       &\asymp \frac{Q^2}{n\log^2 n},\\
 \max_{\rm fases\ por\ frecuencia}
 \frac1n\sum_{y\le Y_*}|F(y^2)|^2
       &=(1+o(1))\frac{Y_*}{n} A^2
       \asymp\frac{Q}{\sqrt n\log^2 n}.
 \end{split}
 \tag{16}
$$
Para los órdenes de magnitud basta $m\asymp Q/\log n$ y $A\asymp \sqrt Q/\log n$. La cota superior para $A$ sale sumando bloques diádicos desde $Q$ y usando $\log p\ge u\log n$. Para la inferior en $m$ se puede usar $\pi(R)\gg R/\log R$, pues cada primo contribuye a $\log\binom{2l}l$ a lo sumo $\log(2l)$ por la fórmula de los suelos, mientras que $\binom{2l}l\ge 4^l/(2l+1)$. Entonces $\pi(P)=o(\pi(Q))$ y $A\ge m/\sqrt Q$.

En el primer caso, cada congruencia $y^2\equiv b_p$ contiene a lo sumo dos restos. Se cuenta en $[1,Y_*]$ a lo sumo $2(Y_*/p+1)$ veces. Para dos primos hay a lo sumo cuatro aciertos comunes pues $pq>Y_*$. La suma de los cuadrados de $D-s$ cuesta $O(Y_*+m^2)$. Con las clases de uno, solo $y=1$ aporta ya $(m-s)^2$. El mismo argumento funciona para $y^2+h$ en el rango permitido, con desplazamiento entero fijo.

En el segundo caso defino
$$
 g_p(a)=p^{-1/2}\sum_{r\bmod p} e(ar^2/p),\qquad
 A_c=\sum_p p^{-3/2}\sum_{a=1}^{p-1} c_{p,a}g_p(a).
$$
Para $a\ne0\bmod p$, $|g_p(a)|=1$ por el cambio biyectivo $(r,t)\mapsto(r-t,r+t)$ en el cuadrado de módulo y la suma geométrica. El término de $p$ en $A_c$ es la media en $y\bmod p$ de su contribución a $F(y^2)$. La media cuadrática de esa contribución es $\le 2/p$ contando preimágenes y aplicando Parseval en $z\bmod p$. Después de centrar las contribuciones, (8) da
$$
 \mathbb E_{y\le Y_*}|F(y^2)-A_c|^2
 \ll (1+Q^2/Y_*)s=o(A^2).
 \tag{17}
$$
Como $|A_c|\le A$ y tomando $c_{p,a}=\overline{g_p(a)}$ se logra $A_c=(1+o(1))A$, se obtiene (16). Hay además estabilidad. Si se alcanza la segunda escala con constante $1-o(1)$ frente a $Y_* A^2/n$, necesariamente para alguna fase común $\zeta$,
$$
 \sum_{p,a}p^{-3/2}|c_{p,a}g_p(a)-\zeta|^2=o(A).
$$
Basta tomar la fase de $A_c$ y desarrollar los cuadrados. Con fases de clase $|A_c|\le s$, por la cuenta de raíces.

Para ver el ejemplo sin cancelaciones, sea $\chi_p$ el símbolo cuadrático, extendido por cero. La identidad $\#\{r:r^2=z\bmod p\}=1+\chi_p(z)$ y la inversión de Fourier dan exactamente
$$
 F(z)=\sum_{p}p^{-1/2}\chi_p(z)\qquad
 (c_{p,a}=\overline{g_p(a)}).
$$
En **cada** cuadrado de la muestra $F(y^2)=A+O(P^{-1/2})$, ya que a lo sumo un primo de la banda divide a $y$. En todo $I$ su módulo es $\le A$. Por tanto para cada $r>1/v$ el momento $\mathbb E|F|^r$ diverge incluso en un ejemplo relajado de amplitud máxima $O(\sqrt Q/\log n)$. En la clase original el mismo exponente se excluye por el centro uno, con $D(1)=m$. En ambos ejemplos la energía de la muestra de (16) tiende a cero. La separación es un obstáculo a trasladar sin pérdida cotas localizadas al problema relajado. No refuta una estimación relajada de cola para algún $2<r\le1/v$.

## 5. Comparaciones, límites y primer ensayo

* La [desigualdad de B-150](../masafila/informe.md) acota a grado $\le T$ el producto de dos grados $a,b$ por $T^2(a+b-1)_+/(4(T-1))$, usando $4ab\le(a+b)^2$ y que $d^2/(d-1)$ crece en $d\ge2$. En (5) se usan todas las parejas ordenadas dentro de una banda. El recuento en (3) ocurre donde la regla del producto de densidades **no** es automática. Para cada pareja $p,q$, el error de una unidad domina a $Y/(pq)$. La condición (1) usa clases simultáneas. A diferencia de [B-152](../estructura_filas/alcance.md), se permiten pruebas que leen también al compañero $q$, pero se fijan las tablas antes de la selección y se obtiene un perfil por transporte. No se afirma (2) para cada asignación libre en $[1,Y]$.
* El paso delicado de [B-176, §3](../listas_intervalo/informe.md) usa los retornos de una misma pareja desde una posición de grado alto. Si $l_{pq}$ cuenta esas posiciones en un bloque y se impone grado $\ge d$, se obtienen al menos $(d-2)\sum_{p<q}l_{pq}(l_{pq}-1)$ terceros aciertos en retornos. En efecto dos posiciones que comparten $p,q$ tienen diferencia $kpq$ y no comparten ningún otro primo. En (2) todos los $l_{pq}$ son cero o uno y esa cuenta vale cero. Tampoco se utiliza aquí la cota de cola de ese apartado. El antecedente histórico [momento de banda, (1)](../../../concentracion/ronda6/momentobanda.md) propone para una banda fija un umbral de exponente $(3v-1)/2$, más pequeño que el usado en (13), bajo sus entradas externas. No se presupone esa mejora ni se reauditan esas entradas. El objeto de (4) es llegar a la cola con corte fijo por una vía condicional.
* En [B-176, (11)](../listas_intervalo/alcance.md) se impone la pareja de uso único en una subbanda al elegir los registros que se cobran. Aquí se cumple para **todo** el perfil de llegada por la longitud del nuevo intervalo, sin separación entre primos ni entre coordenadas. Se conservan (1)–(2) junto al pago. La variante cuadrática da un coste sublineal en cada grado alto. Las dos variantes mantienen el tamaño de las listas como fracción de $p$, no como fracción del intervalo corto.
* En [el modelo sobre un cuerpo](../../../concentracion/ronda8/campoTernas.md), sea $q$ un primo impar, $n=q^{19}$ y elíjanse todas las etiquetas de $l=\lfloor s_0 q\rfloor$ parámetros distintos. El grado vale $l$ en la fracción $1/q^2$ donde se anulan los dos coeficientes de la ecuación lineal en el parámetro. Fuera vale a lo sumo uno. En efecto la primera ecuación fija la etiqueta dado el parámetro y la alternancia elimina su término cuadrático en la segunda. Así la masa es $l/q$ y la energía por encima de todo $K\ge2$ fijo es $(l/q)^2$ para $q$ grande. Reparar las parejas del mismo parámetro como en el §2 de aquella nota solo cambia posiciones de grados hasta dos. Esto explica por qué las parejas y ternas únicas no bastan. En (12) se usan frecuencias de denominadores primos distintos, y en (16) se fijan las frecuencias racionales exactas incluso para la comparación adversaria. La [barrera de B-70](../armonicosp/informe.md) permitía cambiar esas frecuencias.
* El siguiente ensayo propuesto es la fila cuadrática de (4). Cada sitio con $k\ge3$ permite elegir $\lfloor k/3\rfloor$ ternas sin repetir sus etiquetas dentro del sitio. Esto domina una constante por $\sqrt{k-2}$ y ninguna pareja se repite al cambiar de sitio. Al cobrar esas ternas, quitar las de un primo usado menos de $n^{0{,}001}$ veces y repetir cuesta $\le |C| n^{0{,}001}\ll n^{0{,}3045}=o(Y\beta^3)$. Se quitan registros, sin tocar las clases que definen (1). Intentar acotar el número de registros que quedan bajo (2), empezando por tablas que dividan los compañeros en bloques de exponentes. Aun en esa escala sigue faltando un argumento que explote varias filas simultáneamente. La cota por el total de parejas es de orden $Y\beta^2$ y pierde un factor $\beta^{-1}$.

## 6. Procedencia y controles del autor

Encargo B-188, clave `5e6918d4dac1043ae44f4618a29ecf5024820021b0f84e8907865bb84767e656`. Base local `424f01f60ac84ac344467fff0bd162be85650193`, cabeza de trabajo `cf8b1c41998d35c50e4108f1dfb024b0540859ec`, versiones 28/6/47. Entre esas dos referencias solo cambia el catálogo. En el cotejo con `main` local `c9e94314d6e17475313c61fa2f58feafa86af243` (31/6/53) no varían los antecedentes de la ficha. Sin remoto configurado. La comparación con B-184 usa el alcance en esa referencia, SHA-256 `4b44e058af54aa253b81e292e9877735393a005867284df1848927745e9d7513`, y la lectura parcial de su §1. El argumento de muestreo se da aquí.

Huellas SHA-256 de las fuentes de la ficha, su control y las notas auxiliares consultadas. La lectura del archivo histórico y de las notas auxiliares fue selectiva. Los resultados externos que usa la nota antigua sobre el momento de banda no son entradas de (4) ni de (16).

```text
2f4a66ab6b8157d92521255014b6bad263a2386b0aef6a1fbb05e0c0b73a1571  research/packets/listas_intervalo/alcance.md
1bf6ffa6246bd25d9efb473415b98baacd29466a03309ea325270e04a62c7224  research/packets/listas_intervalo/informe.md
7ccb85e28c41c6b2b776d9eed3d950ce704721764c038982e372b8566f0e085a  research/packets/listas_intervalo/verificar.py
cc4d876560bb3e234d03a1f239bcbf096d8a9da3354f2cdefa0b90e1529309ad  research/packets/masafila/informe.md
be4882b62782c27791f047c6ab62c43908ed136bead1304bc7111da21dd91d21  research/packets/estructura_filas/alcance.md
22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21  research/packets/estructura_filas/informe.md
1463751ddb9b8c85bbde23115752c16376b649bc1cb7f56200f41207f3f0e1f0  research/reviews/doscentros/informe.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515  research/packets/ofertas_fijas/informe.md
82723ef8b0938c1e9426e892e8b19b31ea0f5aad88f8bd6c4ccc077940d69ac0  concentracion/ronda6/momentobanda.md
12346e5260387088df7ed29e3b73d537ba72cdc518884dd2d5feeb0df98a9e0e  research/packets/armonicosp/informe.md
```

Con Python 3.12.14, desde la raíz, el [verificador](verificar.py) tiene SHA-256 `edcc01f7ea6fa76001ffc69789e78d919a14d67b054fc802742fe6c16474702f`. Tanto con optimización como sin ella, los comandos normales dan código 0 y los adversarios 10.

```sh
python3 -B research/packets/restriccion/verificar.py
python3 -B research/packets/restriccion/verificar.py --self-test
python3 -B -O research/packets/restriccion/verificar.py
python3 -B -O research/packets/restriccion/verificar.py --self-test
```

```text
CONTROL_OK {'fibras': 1536, 'perfiles': 27304, 'ternas': 80, 'intervalos': 3024, 'Jensen': 339, 'parejas de clases': 466}
VIOLATION: factor de fibra 1 energía 24/49 cota 2/7 p q a 5 7 1
```

El control usa enteros y fracciones. Rehace los márgenes de exponentes, el cálculo de las fibras por varianza cíclica, la distribución de los signos y el peso de las ternas transportadas para cuatro primos en $[1,337]$ y $Y=12$, con centros al borde del intervalo interior y justo fuera. Enumera las elecciones de raíz con multiplicidad. Comprueba también la varianza por intervalo condicionando hasta tres etiquetas, el pago de Jensen, el modelo de los dos coeficientes sobre el cuerpo tras eliminar las etiquetas y la inversión con el símbolo cuadrático. En la falsación se fuerza el factor uno de la rama lineal en (12) para la rama cuadrática con $p=5,q=7,a=1$ e índices cero y uno. Las dos imágenes $0,7$ coinciden módulo siete y la energía supera la cota alterada.

Se repitieron los cuatro comandos con `listas_intervalo` en lugar de `restriccion`, obteniendo `CONTROL_OK` y `VIOLATION: tercer acierto fuera del centro [2109]` con los mismos códigos. El control estático `python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/packets/restriccion/verificar.py` pasa sin avisos. También se ejecutaron `git diff --check`, comprobación directa de espacios en los dos ficheros nuevos y `python3 tools/check_public.py`. Son pruebas finitas y de presentación. La demostración escrita es de autor, pendiente de revisión independiente, sin ejecución de Lean. No cambia la cota general del problema.
