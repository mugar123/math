# B-168 · De una subfamilia aleatoria a la banda entera

Dictamen independiente de Codex, `dictamen_inversa`, 26 de diciembre de 2026. Revisión de [B-166](../../packets/poisson_minimo/informe.md), de `poisson_minimo`, §§5.1–5.4 y 6.

**Dictamen favorable** a (3), (17)–(21) y (22)–(24) con las hipótesis precisadas abajo. La pérdida libre sublineal en una banda equivale a detectarla con probabilidad separada de cero en una subfamilia de ley producto a una sola densidad fija. La equivalencia se conserva para el umbral de las reglas con marcas y relleno independiente. La estimación uniforme de §6 del autor permite que la selección sin marcas vea todos los menús. Su error es demasiado grande para obtener una mejora de $1/e$. No encontré una errata que afecte a esas conclusiones. En §7 separo un refuerzo de la constante que propongo como revisor y que requiere otro dictamen.

**Pregunta y prueba adversa.** ¿Se pierde la inversa al cambiar la masa de los perfiles, al condicionar en su descripción o al acumular las discrepancias de los prefijos? Empecé por dos perfiles con la misma muestra y masas distintas. Busqué invalidar el paso a una clase por primo, la factorización sobre las posiciones sin marca y el intercambio de un máximo con una esperanza. Mi criterio de parada era reconstruir todos los errores uniformes de las fórmulas indicadas o aislar el primer fallo y conservar la afirmación que sí se pudiera probar.

## 1. Hipótesis y recuentos

Fijos $1/e<u<v<1/2$ y $0<\alpha<1$, sea $P$ el conjunto de primos de $(n^u,n^v]$ e $I=[1,n]\cap\mathbb Z$. Denoto por $E$ la media sobre $I$ y por $\mathbb E$ la de los sorteos. Un perfil sobre $J\subseteq P$ elige una clase por cada $p\in J$. Con $X_{p,z}=1_{x\equiv z\bmod p}$ y $I_p$ la indicadora elegida, cero si falta $p$, pongo
$$
 D=\sum_p I_p,\qquad U=1_{D>0},\qquad g=D-U,\qquad w_D=Eg,\qquad
 s_J=\sum_{p\in J}1/p.
$$
$w_*(J)$ es el mínimo libre de $w_D$ en $J$, $w_*=w_*(P)$, $N=|P|$, $s_n=s_P$, $s=\log(v/u)$ y $G(t)=t-1+e^{-t}$. La pérdida en incidencias es $nw_D$. La proporción de huecos es $1-ED+w_D$.

Reproduje la cuenta de [B-162, §1](../ley_grado/informe.md). Para cada potencia de primo en $(l,2l]$ se cuenta su $\log p$ en la factorización de $\binom{2l}l$, que tiene logaritmo $\le2l\log 2$. Sumando para $l$ diádicos se obtiene $\sum_{p^k\le y}\log p=O(y)$. La factorización de $\lfloor y\rfloor!$ y la comparación integral de la suma de logaritmos dan $\sum_{p^k\le y}(\log p)/p^k=\log y+O(1)$. El coste de los suelos antes de dividir por $y$ es $O(y)$. Las potencias con $k\ge2$ cuestan $O(1)$ por comparación con $\sum_{j\ge2}(\log j)/(j(j-1))$. Sumación parcial contra $1/\log y$ da masa $\log(b/a)+O(1/\log n)$ en $(n^a,n^b]$ para exponentes en un compacto de $(0,\infty)$. En particular $s_n\to s<1/3$.

Pongo $R=N^2/n+\sum_{p\in P}p^{-2}=O(n^{2v-1}+n^{-u})=o(1)$. Cada clase aporta $1/p$ con error $\le1/n$. Dos clases de primos distintos aportan $1/(pr)$ con igual error por el teorema chino del resto. Para perfiles $D,D'$ sobre $J,J'$ de masas $t,t'$, $C_0=\sum_p I_pI'_p$ cuenta sus clases comunes activas. Incluso cuando cambian las omisiones,
$$
 ED=t+O(N/n),\qquad
 \left|E(DD'-C_0)-tt'+\sum_{p\in J\cap J'}p^{-2}\right|
 \le\frac{|J||J'|-|J\cap J'|}{n}. \tag{A}
$$
La corrección de la masa usa todos los primos compartidos, incluidos los de residuos distintos. Con $D=D'$ queda $ED(D-1)=t^2+O(R)$.

## 2. Qué permite el relleno en (17)–(18)

Los menús $M_p$ son subconjuntos uniformes de $m_p=\lfloor\alpha p\rfloor$ clases sin reposición, independientes entre primos. Son no vacíos para $n$ grande. En (3) solo se exige que las inclusiones en $T$ sean independientes con probabilidades $\lambda_p=m_p/p$. En (17) se observan **todos** los menús antes de marcar $T$ y elegir una clase ofrecida por cada primo marcado. Se permiten monedas auxiliares y dependencia entre $T$ y los menús, conservando la ley sin condicionar de $T$. Después se toma un elemento uniforme de cada menú restante con monedas nuevas independientes entre sí y de todo lo anterior. $B_n(\alpha)$ minimiza la pérdida esperada sobre estas reglas. Hay un mínimo porque el conjunto de distribuciones de las decisiones dadas las ofertas es un producto finito de símplices, la restricción de ley es cerrada y es factible marcar las apariciones de una clase prefijada por primo.

Sea $S=P\setminus T$ y $k=|S|$. Condiciono en todo lo anterior al relleno. En cada posición, la probabilidad de evitarlo es $\prod_{p\in S}(1-V_p)$ con $V_p=1_{x\bmod p\in M_p}/m_p$. Para $V=\sum_{p\in S}V_p$, promediar el error de cada clase o pareja de clases conserva la cota $1/n$. Por $V_p^2=V_p/m_p$,
$$
 E[(V-s_S)^2]\le
 \sum_{p\in S}\frac{1/p+1/n}{m_p}+\frac{k(k-1)+2ks_S}{n}=o(1).
$$
La estimación es determinista y uniforme. Por telescopado y $0\le e^{-z}-(1-z)\le z^2/2$ para $0\le z\le1$,
$$
 E\left|\prod_{p\in S}(1-V_p)-e^{-s_S}\right|
 \le \tfrac12\sum_{p\in S}m_p^{-2}+\sqrt{E[(V-s_S)^2]}=o(1).
$$
Por ello se puede multiplicar por la indicadora de **cualquier** conjunto de huecos de las marcas, aunque su elección conozca los menús de $S$. Si dos menús de cuatro opciones para $17,19$ empiezan por la clase de uno y se sortea un mismo índice para ambos, en $x=1$ la probabilidad de evitarlos es $3/4$, frente a $9/16$ con los dos índices independientes. Las marginales uniformes por sí solas no justifican el producto.

Al cambiar una moneda solo se tocan dos filas del mismo primo. Las diferencias de esperanzas sucesivas al revelar las monedas son ortogonales y de módulo $\le2(1/p+1/n)$. La varianza condicional de la pérdida es $O(\sum p^{-2})=o(1)$. La media del grado final es $s_n+O(N/n)$ para cada resultado. Si $w_T$ es la pérdida de lo marcado, queda
$$
 w_{\rm final}=s_n-1+e^{-s_S}(1-s_T+w_T)+o_{\mathbb P}(1).
$$
La ley de $T$ da $\mathbb E s_T=\alpha s_n+O(\sum p^{-2})$ y varianza $\le\sum p^{-2}$. Así se obtiene (18), con $q=1-\alpha$ y $L^{(1)}_\alpha=s-1+(1-\alpha s)e^{-qs}$,
$$
 w_{\rm final}=L^{(1)}_\alpha+e^{-qs}w_T+o_{\mathbb P}(1). \tag{B}
$$
El error tiende a cero también en media porque todas las pérdidas están acotadas. Esto vale para cada sucesión de reglas, con cotas de fallo uniformes. No se toma un suceso simultáneo sobre las reglas con acceso a las monedas futuras.

Para la cota superior de (17) fijo un óptimo libre y marco sus clases cuando se ofrecen. En una posición con $d$ aciertos de partida, la pérdida tras retenerlos está acotada por el número de retenidos entre los últimos $(d-1)_+$ aciertos en un orden fijo. Su media es $\le\alpha(d-1)_+$. Por diferencias acotadas sobre las inclusiones, $w_T\le\alpha w_*+o_{\mathbb P}(1)$. Esto basta en (B) y evita necesitar la ley completa de §2 del autor. Para la cota inferior se usará $w_T\ge w_*(T)$.

## 3. Construcción de (19) y transferencia con masas variables

El antecedente de [B-102, §§1–3](../../packets/distancia/informe.md) compara excesos en una franja fija con pérdida pequeña. Aquí hay que preservar el factor de la pérdida y permitir omisiones diferentes. Para cada perfil con $t\ge t_0=\alpha s/2$, tomo dos listas independientes de $m$ extracciones independientes con probabilidad $1/(tp)$ entre sus primos presentes. Registro cada primo con su clase verdadera, permitiendo repeticiones. Uso las cantidades del §5.2 del autor,
$$
 B=n^{3v-1},\quad L=\lceil10\log(2n)\rceil,\quad
 m=\lceil\sqrt B L^3\rceil,\quad \delta=L^{-1},\quad
 F=m^{-2}\sum_{i,j:\,p_i\ne r_j}p_i r_j I_{p_i} I_{r_j}.
$$
$F^{(-\ell)}$ omite cada término que usa $\ell$, sin cambiar el divisor $m^2$. En cocientes sobre grados nulos se toma $0/0=0$.

La media de $F$ sobre las muestras es $D(D-1)/t^2$. Por (A) las medias de $EF$ y $t^2 E(F/D)$ son $1+O(R/t_0^2)$ y $w_D$. Cada entrada de las dos medias finitas antes del factor $t^2$ está entre cero y $1+n^{2v-1}\le2$, contando la fila doble. Solo las entradas con el mismo índice de la primera lista o el mismo índice de la segunda pueden tener covarianza no nula. Hay a lo sumo $2m^3$ parejas ordenadas de ese tipo, incluso con muestreo con reposición. Resulta varianza $O(1/m)$ y probabilidad de error a escala $\delta$ de orden $O(1/(m\delta^2))=o(1)$.

Para cada consulta $(\ell,z)$ pongo $H(p,r)=pr\ell E(I_p I_r X_{\ell,z}/D)$ si las tres etiquetas son distintas y cero en otro caso. La unicidad del encuentro por $3u>1$ da $H\le B$. Para $p\ne\ell$ la media sobre $r$ es
$$
 \frac{p\ell}t E\left(I_p X_{\ell,z}\frac{\sum_{r\ne p,\ell} I_r}{D}\right)
 \le \frac{1+p\ell/n}t\le C=2/t_0.
$$
Para $p=\ell$ es cero. La misma cota vale para las columnas. La media conjunta $\mu$ satisface $t^2\mu\le\ell E(X_{\ell,z}g)$ por positividad. La media sobre las dos listas realizadas es precisamente $\ell E(X_{\ell,z}F^{(-\ell)}/D)$.

Reproduzco el control de colas porque los $m^2$ términos de esta última media pueden depender entre sí. Para $0\le X\le M$ de media $b$, la convexidad de la exponencial entre los extremos da $\mathbb E e^{y(X-b)/M}\le\exp(by^2/M)$ si $0\le y\le1/2$, usando $e^y-1-y\le y^2$. Para $m$ copias independientes, Markov con $y=h/(2(b+h))$ da probabilidad $\le\exp(-mh^2/[4M(b+h)])$ de superar $b+h$ en promedio.

1. En la primera lista se aplica a las medias por fila, con $M=C$ y $h=\delta$. Se supera $\mu+\delta$ con probabilidad $\le e^{-L}$ eventualmente.
2. En la misma lista, para cada columna, $M=B$ y $h=C+8BL/m\ge b$ dan exponente en módulo al menos $mh/(8B)\ge L$. Se obtiene una cota $M'=2C+8BL/m$ por columna salvo ese fallo.
3. Dada la primera lista con esos éxitos, la segunda sigue siendo independiente. Las medias muestreadas por columna tienen ahora media $\le\mu+\delta$ y tope $M'$. Con $h=\delta$ el exponente en módulo es $\gg_{t_0} L^3$, pues $M'\sim8\sqrt B/L^2$ y $m\delta^2\sim\sqrt B L$.

Hay a lo sumo $O(n^3)$ pruebas al incluir las columnas y $n^3e^{-L}=o(1)$. Por tanto para cada perfil existe una palabra con las tres cotas de (19), con error común $\epsilon_n=O_{t_0}(\delta+R)$, y en la tercera incluso con $t^2\mu$ en el lado derecho. Para la misma palabra se cumple
$$
 |EF-1|\le\epsilon_n,\qquad
 |t^2 E(F/D)-w_D|\le\epsilon_n,\qquad
 t^2\ell E(X_{\ell,z}F^{(-\ell)}/D)\le t^2\mu+\epsilon_n\le \ell E(X_{\ell,z}g)+\epsilon_n .
$$
Las probabilidades solo prueban existencia para un perfil a la vez. La cota del error es la misma para todos y no exige unir los sucesos sobre perfiles.

### Dos perfiles con la misma palabra

$F$ y todas sus omisiones son idénticas para los dos perfiles. En cada ocurrencia activa de una pareja de etiquetas distintas $p,r$, las dos clases figuran y aciertan también en $D'$. Luego
$$
 \sum_{\ell\in J'} I'_\ell F^{(-\ell)}=F(D'-2).
$$
La identidad cuenta dos etiquetas por ocurrencia, aunque una etiqueta aparezca muchas veces en la palabra. Sumar la tercera parte de (19) en las clases de $D'$ con peso $1/\ell$ da
$$
 E(gD')\ge t^2 E\big(F(D'-2)/D\big)-t'\epsilon_n.
$$
Intercambio los perfiles y sumo. Sobre $F>0$ los dos grados son $\ge2$ y
$$
 t^2 D'/D+(t')^2 D/D'-2tt'
 =\big(t\sqrt{D'/D}-t'\sqrt{D/D'}\big)^2\ge0.
$$
No hace falta fijar $t$ por palabra. Sustituir $2tt'$ por $t^2+(t')^2$ puede fallar, como comprueba la falsación de §8. Usando las dos primeras partes de (19),
$$
 2E(gg')+w_D+w_{D'}\ \ge\ E(gD'+g'D)
 \ \ge\ 2tt'-2w_D-2w_{D'}-O(\epsilon_n).
$$
La primera desigualdad usa $gD'+g'D-2gg'=gU'+g'U$. Por (A) queda exactamente
$$
 0\le E(DD'-gg'-C_0)\le \tfrac32(w_D+w_{D'})+O(R+\epsilon_n). \tag{C}
$$
La no negatividad es puntual. Si ambos aciertan se tiene $DD'-gg'=D+D'-1\ge C_0$, y si alguno falla todo vale cero. Esta prueba de (20) funciona también para perfiles iguales.

## 4. Las celdas que se conservan y el paso al mínimo libre

Para cada $T$ con $s_T\ge t_0$ fijo un perfil minimizante y una palabra con (19) por desempate determinista. Se pierde probabilidad $o(1)$ en los demás $T$ por §2. El logaritmo del número de palabras es $\le 2m\log(\sum_{p\in P}p)=O(n^{(3v-1)/2}\log^4 n)$. Dividir además según intervalos de pérdida de longitud $\delta$ multiplica por $O(1/\delta)$ porque la pérdida es acotada. Para $(3v-1)/2<d<u$ hay $\exp(o(n^d))$ celdas, de modo que las de probabilidad menor que $e^{-n^d}$ tienen masa probabilística conjunta $o(1)$.

Sea $\mathcal C$ una de las restantes, $\rho_p=\mathbb P(p\in T\mid\mathcal C)$, $\eta=n^{-(u-d)/4}$ y $\beta=\alpha-\eta>0$ eventualmente. Verifiqué la cuenta del autor. Si $J=\{p:\rho_p<\beta\}$ pesa $r\ge\eta$, el peso de $J\cap T$ tiene sin condicionar media $\ge(\alpha-\eta/4)r$ por $\lambda_p\ge\alpha-n^{-u}$. La probabilidad de bajar de $(\alpha-\eta/2)r$ es $\le\exp(-\eta^2 r n^u/8)$ por diferencias de rango $1/p$ y $\sum_{p\in J}p^{-2}\le n^{-u}r$. Tras dividir por $\mathbb P(\mathcal C)$ queda $o(\eta)$, ya que $n^u\eta^3/n^d=n^{(u-d)/4}$. Por no negatividad la media condicional excedería $\beta r$. En esa prueba $J$ se fija conociendo la ley de la celda, antes de calcular la probabilidad sin condicionar.

**Comprobación alternativa.** Para $Y_p=1_{p\in T}$ y cualquier vector real $c$, independencia y el rango uno dan
$$
 \mathbb E e^{\sum c_p(Y_p-\lambda_p)}\le e^{\sum c_p^2/8}.
$$
En una coordenada basta integrar dos veces la segunda derivada del logaritmo del momento exponencial, una varianza bajo cambio de pesos acotada por $1/4$. Restringiendo la esperanza a $\mathcal C$ y usando Jensen por abajo se obtiene, con $c_p=4(\rho_p-\lambda_p)$,
$$
 2\sum_p(\rho_p-\lambda_p)^2\le\log(1/\mathbb P(\mathcal C))\le n^d. \tag{D}
$$
Entonces $\sum_{p:\rho_p<\beta}1/p\le 2 n^{d-u}/\eta^2=2\eta^2$ para $n$ grande, pues en cada uno la desviación supera $\eta/2$. La cota es uniforme en la celda, aunque las inclusiones dentro de ella sean dependientes. Sin ley producto las marginales no aseguran siquiera la concentración inicial. Por ejemplo, usar un mismo uniforme $V$ y retener cuando $V\le\lambda_p$ deja vacío $T$ con probabilidad $\ge1-\alpha$.

### Completar todos los primos

En la ley de la celda, para cada posición escribo $m_p(x)=\mathbb E_{\mathcal C} I_p$ y $r_p(x)$ para la probabilidad de que $p$ sea el primer acierto en orden creciente. Aquí $m_p(x)$ es una probabilidad, distinta del tamaño $m_p$ del menú. Sean $a=\sum r_p=\mathbb E_{\mathcal C} U$, $b=\sum m_p=\mathbb E_{\mathcal C}D$ y $W=\mathbb E_{\mathcal C} w_*(T)=E(b-a)$. En dos copias independientes la media puntual de la expresión de (C) es
$$
 \Phi=b^2-(b-a)^2-\sum_p m_p(x)^2\ge a^2-\sum_p r_p(x)^2.
$$
En efecto $r_p(x)\le m_p(x)\le a$, luego $\sum(m_p(x)^2-r_p(x)^2)\le2a(b-a)$. La diagonal es exactamente $\sum m_p(x)^2$, porque si dos clases del mismo primo aciertan en $x$ coinciden como residuos. Por (C), $E\Phi\le3W+o(1)$. Queda reconstruida (21).

Para cada primo con $\rho_p\ge\beta$ sorteo **una copia propia** de la celda condicionada a contenerlo, independientemente entre primos. Tomo su clase una sola vez para todo $I$. Para estimar el coste en $x$ los aciertos que eran primeros en sus respectivas copias tienen indicadores independientes de medias $r_p(x)/\rho_p$. Su exceso es a lo sumo el número de parejas no ordenadas, de media $\le(a^2-\sum r_p(x)^2)/(2\beta^2)$. Los demás aciertos cuestan a lo sumo $(b-a)/\beta$ en media. Esta contabilidad por posición no cambia ninguna clase. Añadir arbitrariamente una fila por primo excepcional cuesta $\le\eta+N/n$. Por comparación del mínimo libre con esta media,
$$
 w_*\le (1/\beta+3/(2\beta^2))W+o(1).
$$
Cada pérdida $w_*(T)$ en la celda difiere de $W$ a lo sumo en $\delta$. Como $\beta\to\alpha>0$, esto prueba (3) fuera de un conjunto de probabilidad $o(1)$, con $c_\alpha=\alpha^2/(\alpha+3/2)$. Una comprobación distinta omite los intervalos de pérdida, promedia la misma desigualdad sobre las celdas grandes y usa la concentración de $w_*(T)$. Cambiar una inclusión varía el mínimo en $\le1/p+1/n$ por restricción o extensión de un óptimo.

## 5. Qué equivalencia se obtiene para el #688

Con (B) y el resultado anterior se obtiene (17),
$$
 L^{(1)}_\alpha+e^{-qs}c_\alpha w_*-o(1)
 \ \le\ B_n(\alpha)\ \le\
 L^{(1)}_\alpha+e^{-qs}\alpha w_*+o(1).
$$
A lo largo de una misma sucesión de tamaños y para **una sola** $\alpha$ fija, son equivalentes las siguientes afirmaciones.

* $w_*\to0$.
* Existe una sucesión $\zeta_n\to0$ con $\liminf\mathbb P(w_*(T)\le\zeta_n)>0$.
* $w_*(T)\to0$ en probabilidad.
* $B_n(\alpha)\to L^{(1)}_\alpha$.

En efecto, $w_*(T)\le w_*$ para todo $T$, y si $w_*$ quedase separado de cero a lo largo de una subsucesión, (3) impediría la segunda afirmación en esa subsucesión. Las dos desigualdades para la media prueban la equivalencia con la cuarta. Con solo probabilidad positiva en un límite superior se obtiene la conclusión libre en una subsucesión. La versión probabilística de la cota inferior de (17) se refiere a la pérdida de cada sucesión de reglas admisibles.

Para el mínimo $m_\alpha$ entre selecciones ofrecidas sin marcas se tiene $w_*\le m_\alpha$ y $\mathbb E m_\alpha\le B_n(\alpha)$. La segunda desigualdad no transfiere una cota inferior de $B_n$ a $m_\alpha$. Para excluir coberturas del #688 cerca de $1/e$ bastaría obtener $\liminf_n w_*>0$ en una banda fija. En efecto para $0<c<u$ las clases de todos los primos $n^c<p\le n$ suman a lo sumo $(-\log c+o(1))n$ incidencias por §1 y $\pi(n)=O(n/\log n)$, que se sigue de la cota diádica separando en $\sqrt n$. Con $o(n)$ huecos deben sumar al menos $(1+w_*-o(1))n$, porque añadir filas no reduce el exceso. Así, si $\liminf_n w_*\ge w_0>0$, la monotonía respecto del corte implicaría $\limsup\varepsilon_n\le e^{-1-w_0}$. Sigue faltando esa positividad para clases libres. La pérdida pequeña en una única banda tampoco construye una cobertura.

## 6. Criba, prefijos y acumulación en (22)–(24)

### Constante y normalización de (23)

Para $f$ real en $I$, $\Delta_{p,z}=p E(fX_{p,z})-E f$, $Q=\lceil n^v\rceil$ y $H=Q^2$, Parseval en cada ciclo de residuos da
$$
 \sum_{p\in P}\frac1p\sum_z\Delta_{p,z}^2
 =\sum_{\theta}|E_x f(x)e(x\theta)|^2,
 \quad \theta=j/p,\quad 0<j<p,\quad e(y)=e^{2\pi i y}.
$$
Se excluye el modo constante. Las fracciones reducidas distan al menos $1/H$ en el círculo. En los enteros $V=1_{[1-H,n+H]}*1_{[-H,H]}/(2H+1)$ es no negativa, vale uno en $I$ y tiene masa $n+2H$. Por dos sumas geométricas su transformada sin normalizar en $y\notin\mathbb Z$ tiene módulo $\le1/(4(2H+1)\|y\|^2)$, con distancia al entero más próximo. Desde una frecuencia fija, la suma fuera de la diagonal se acota en los dos sentidos hasta media vuelta por
$$
 \frac{2H^2}{4(2H+1)}\sum_{k\ge1} k^{-2}\le\frac{H^2}{2H+1}<H.
$$
Basta la comparación integral $\sum k^{-2}\le2$. Al expandir la norma cuadrática de una combinación con coeficientes $c_\theta$ contra $V$ y aplicar $2|c_i c_j|\le |c_i|^2+|c_j|^2$, queda $\le(n+3H)\sum |c_\theta|^2$. Esta cota mayoriza el cuadrado de la norma euclídea en $I$. Aplicar Cauchy a la combinación con $f$ y dividir por $n^2$ da por dualidad precisamente $(1+3H/n)Ef^2$ en (23).

### Qué se fija al aplicar (24)

Sean $A$ la parte final de un prefijo de primos $\le n^a$ y $B$ un grupo posterior de primos $>n^d$, con $a<d$ fijos. Fijada la asignación del prefijo, $D_0$ es el grado antes de $A$ y $f=(D_0+D_A-1)_+-(D_0-1)_+$. Si $D_0>0$, $f=D_A$. Si $D_0=0$, $f=(D_A-1)_+$. Por tanto $0\le f\le D_A$ y
$$
 f^2\le D_A D_0+D_A(D_A-1),\qquad E f^2\le s_A s_n+O(R)
$$
por (A). Para $p\in B$, la cota $p E(D_A X_{p,z})\le s_A+p|A|/n$ y el primer momento dan $|\Delta_{p,z}|=O(1)$ uniformemente, sin requerir un tope puntual para $D_A$.

Sea $Z_p=\max_{z\in M_p}|\Delta_{p,z}|$. Como $\lambda_p\le\alpha$,
$$
 \left(\mathbb E\sum_{p\in B}Z_p/p\right)^2
 \le s_B \sum_{p\in B} \mathbb E Z_p^2/p
 \le \alpha s_B(1+3Q^2/n)E f^2. \tag{E}
$$
La segunda desigualdad acota el cuadrado del máximo por la suma sobre el menú y aplica (23). Con ello se obtiene (24), incluido el caso de masas pequeñas al usar $\sqrt{x+y}\le\sqrt x+\sqrt y$ para errores positivos.

**Vía alternativa para (24).** Para $\tau>0$ tomo $a_{p,z}=\Delta_{p,z}1_{|\Delta_{p,z}|\ge\tau}$ en $B$ y escribo
$$
 T=\sum a_{p,z}^2/p,\quad M=\sum|a_{p,z}|\le QT/\tau,\quad
 Y=\sum a_{p,z}(X_{p,z}-1/p).
$$
Entonces $E(fY)=T$ exactamente. Las filas distintas de un mismo primo son disjuntas. Al expandir el cuadrado de $\sum a_{p,z}X_{p,z}$ el error de diagonales y cruces de primos distintos es $\le M^2/n$. Al centrar se añaden a lo sumo $2M^2/n$. El término principal de $EY^2$ es $T-\sum_p(\sum_z a_{p,z}/p)^2$. Luego
$$
 T^2\le Ef^2\left(T+\frac{3Q^2}{n\tau^2}T^2\right).
$$
Tomando $\tau=(Q^2/n)^{1/4}$ y usando $Ef^2=O(1)$ se obtiene $T\le(1+o(1))Ef^2$, incluyendo $T=0$. En la suma de máximos, quitar las desviaciones de módulo $<\tau$ cuesta $\le\tau s_B$. Esto reproduce (24) sin la estimación de Fourier, para las funciones acotadas en norma cuadrática que se necesitan aquí.

**Paso al supremo.** Para un prefijo fijo, $Z_p/p$ son independientes, con longitudes de rango $O(1/p)$ y suma de sus cuadrados $O(n^{-d})$. La misma estimación exponencial de §4 con distancia $n^{-(d-a)/4}$ da probabilidad $\le\exp(-\Omega(n^{(d+a)/2}))$ de exceder la media más esa distancia. Esto domina la unión sobre los $(n+1)^{n^a}$ posibles prefijos literales, incluso con omisiones. Se forma la colección de prefijos antes del sorteo. Para cada uno se acotan de golpe todas las opciones de $B$ por sus máximos. Así, simultáneamente,
$$
 \sum_{p\in B} Z_p/p\le\sqrt{\alpha s_A s_B s_n}+o(1)
$$
con probabilidad tendente a uno. La elección final del prefijo puede depender de $B$. Sustituir este paso por el intercambio de máximo y esperanza en (E) carecería de justificación.

### Cuenta finita de los errores

Sean $m=2^L$ con $L\ge0$ fijo y $J_j$ los grupos consecutivos que se han conservado tras el recorte, $t_j=s_{J_j}$, $P'=\bigcup J_j$. Para añadir $J_j$ a un prefijo $K$ con grado $D_0$, masa $r$ y pérdida $w_0=E g_0$, defino
$$
 C_j=E(g_0(D_j-t_j)),\quad e_j=E(D_0D_j)-rt_j,\quad
 R_j=E(1_{D_0=0}(D_j-1)_+).
$$
El incremento de la pérdida es $E((D_0-g_0)D_j)+R_j=t_j(r-w_0)-C_j+e_j+R_j$. Por (A),
$$
 |e_j|\le |K||J_j|/n,\qquad
 0\le R_j\le t_j^2/2+\binom{|J_j|}2/n .
$$
El incremento de $G$ es $t_j(r-G(r))+e^{-r}G(t_j)$, cuyo último sumando está en $[0,t_j^2/2]$. Al restar, el error anterior queda multiplicado por $1-t_j\in[0,1]$ eventualmente. La diferencia de los dos últimos costes no negativos cuesta a lo sumo el mayor de sus topes. Cada pareja de primos distintos se cuenta una vez en los redondeos, dentro de una hoja o al cruzar el prefijo. Se deduce la cota finita
$$
 |w_{P'}-G(s_{P'})|
 \le\tfrac12\sum_j t_j^2+\sum_j|C_j|+\binom{|P'|}2/n, \tag{F}
$$
donde $w_{P'}$ corresponde a la asignación realizada.

En cada nodo del árbol diádico tomo sus dos mitades $A,B$ y $f_A$ como el incremento del exceso en $A$ dado **todo el prefijo anterior a $A$**. Si $h_i$ es el incremento al añadir la hoja $i$, entonces $f_A=\sum_{i\in A}h_i$. Para una hoja $j$, cada $i<j$ aparece en una única mitad izquierda cuyo hermano derecho contiene a $j$, en el primer nodo que separa ambas hojas. La suma de esos $f_A$ es $g_{<j}$. Por desigualdad triangular
$$
 \sum_j |C_j|\le
 \sum_{(A,B)}\sum_{j\in B}|E(f_A(D_j-t_j))|
 \le\sum_{(A,B)}\sum_{p\in B} Z_p(f_A)/p.
$$
Se usa la misma función $f_A$ para **todos** los primos de $B$. No hay un factor por el número de hojas de $B$. En cada nivel, $\sum_{(A,B)}\sqrt{s_A s_B}\le\sum_{(A,B)}(s_A+s_B)/2\le s_n/2$. Aplicar (24) con la unión anterior sobre los $m-1$ nodos cuesta a lo sumo $Ls_n^{3/2}\sqrt\alpha/2+o_{\mathbb P}(1)$. Si $L=0$ la suma es vacía.

Los extremos de las subbandas son $u\exp(js/m)$, respetando los extremos abiertos a izquierda. Retirar al inicio de cada una una anchura $\gamma>0$ menor que la mínima longitud separa todas las mitades hermanas por un margen fijo. Por §1, $t_j\le s/m+o(1)$ y se retira masa $\le m\gamma/u+o(1)$. Reponer los primos cambia la pérdida por a lo sumo esa masa más $N/n$, y cambiar el argumento de $G$ cuesta a lo sumo la masa más $|s_n-s|$ por Lipschitz. Dada cualquier tolerancia, primero se elige $\gamma$ pequeña y después $n$ grande, con $m$ fijo. (F) da (22),
$$
 \sup_{b_p\in M_p}|w_b-G(s)|
 \le \frac{s^2}{2m}+\frac L2 s^{3/2}\sqrt\alpha+o_{\mathbb P}(1).
$$
Vale para el supremo sobre todas las asignaciones completas. Tomar $L=\lceil\log_2(1/\sqrt\alpha)\rceil$ da el orden indicado si primero se hace $n\to\infty$ con $\alpha$ fija. El argumento no requiere, ni proporciona tal como está, uniformidad respecto de $L$ creciente con $n$.

## 7. Observación adicional del revisor, pendiente de revisión independiente

Propongo sustituir $c_\alpha$ en (3) y en la cota inferior de (17) por
$$
 \widetilde c_\alpha=\frac{\alpha^2}{1+\alpha}.
$$
Este apartado es una propuesta nueva, separada del dictamen de la fuente. La ganancia proviene de registrar la parte de la media de $H$ que se descarta al excluir la etiqueta consultada.

En §3, para cada $\ell,z$ y cada perfil, el número de parejas ordenadas de aciertos con etiquetas distintas y ajenas a $\ell$ es $(D-I_\ell)(D-I_\ell-1)$. Por la definición de la ley de muestreo,
$$
 t^2\mu=\ell E\left(X_{\ell,z}\frac{(D-I_\ell)(D-I_\ell-1)}D\right)
 =\ell E\left(X_{\ell,z}\left(g-2I_\ell g/D\right)\right).
$$
También se cumple en $D=0$ con la convención anterior. Se elige para cada perfil una palabra con la tercera estimación reforzada de §3 y se rehacen con ellas las celdas del §4. Se requiere este paso porque la formulación abreviada de (19) solo impone una cota superior más débil. Para dos perfiles de la misma palabra,
$$
 E(gD')-2E(C_0g/D)\ge t^2 E\big(F(D'-2)/D\big)-o(1).
$$
Intercambio los perfiles y aplico la misma desigualdad de las masas de §3. Ahora promedio sobre dos perfiles independientes de la celda. Denoto por $\bar t$ su masa media individual y conservo $a,b,m_p(x),W$ de §4. Para esta sección doy a cada acierto la misma probabilidad de ser testigo entre los $D$ aciertos de su perfil, de modo que
$$
 r_p=\mathbb E_{\mathcal C}(I_p/D),\qquad h_p=m_p(x)-r_p=\mathbb E_{\mathcal C}(I_p g/D),
 \qquad \sum r_p=a,\qquad \sum h_p=b-a .
$$
Por independencia, la media de $tt'$ es $\bar t^2$, la de $gD'$ en cada posición es $(b-a)b$ y la de $C_0g/D$ es $\sum_p m_p(x)h_p$. Tras dividir la suma simétrica por dos,
$$
 E\left((b-a)b-2\sum_p m_p(x)h_p\right)\ge \bar t^2-2W-o(1).
$$
Por (A), $E(b^2-\sum m_p(x)^2)=\bar t^2+O(R)$. Restando y completando cuadrados resulta
$$
 E\left(a^2-\sum_p r_p^2+a(b-a)+\sum_p h_p^2\right)\le 2W+o(1). \tag{G}
$$
Todos los sumandos son no negativos, agrupando $a^2-\sum r_p^2$ como uno solo.

Para cada primo bueno se sortean independientemente la copia condicionada y una permutación uniforme de sus primos. Se sigue eligiendo la clase de esa copia para todo $I$. En cada posición el primer acierto en el orden de su propia permutación tiene exactamente la probabilidad $r_p/\rho_p$ de ser el acierto de $p$. El argumento de §4 da coste $\le W/\beta$ al reponer los no primeros y $\le W/\beta^2+o(1)$ para los primeros por (G). Los primos excepcionales conservan su coste $o(1)$. En consecuencia
$$
 w_*\le (1/\beta+1/\beta^2)W+o(1).
$$
El mismo paso de las celdas a (3) y de (B) a (17) da el coeficiente propuesto. Este cambio no afecta a (22), ni da una cota inferior para la pérdida libre sin hipótesis nuevas.

**Obstrucción a una mejora puntual.** Para aspirar a $\alpha^2$ en (3) sería tentador pagar todo el coste de redondeo en una posición con el integrando de (G) dividido por $2\beta^2$. Esto ya falla para una ley abstracta de tres etiquetas con inclusiones independientes de probabilidad $\beta=1/2$. En la posición de prueba se ordena que acierten las tres si están todas presentes y que no acierte ninguna en los demás casos. Se tiene $a=1/8$, $b=3/8$ y, para cada etiqueta, $m_p(x)=1/8$, $r_p=1/24$, $h_p=1/12$. El integrando de (G) es $1/16$. Al redondear por copias independientes cada etiqueta acierta con probabilidad $1/4$ y el exceso esperado es $3/4-1+(3/4)^3=11/64>1/8$. El ejemplo separa las desigualdades puntuales. No afirma que esas incidencias procedan de una celda de óptimos aritméticos.

## 8. Evidencia, límites y relevo

**Procedencia.** Encargo B-168 como revisor, clave `79d87093968022160d18faee7bfc30ecee2889579c5fd830f3fa18461caeb240`. Reserva `07a4a2ed254f2a726314e54029237d89d8158cef`. Copia local `8f6c652773b4512d6e80e8ec29862980a5a2583f`, rama `r20/dictamen_inversa`, versiones de estado, prioridades y catálogo 19/5/28. Sin remoto. Al inicio `main` coincidía con la copia y desde la reserva solo había cambiado el catálogo. Cotejé los SHA-256 de las fuentes y el recibo de la producción.

| Fuente | SHA-256 |
|---|---|
| [B-166, informe](../../packets/poisson_minimo/informe.md) | `9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c` |
| [B-166, verificador](../../packets/poisson_minimo/verificar.py) | `07a4dd814cc9152aae02a7637a0ccf583e78b3cb8facdee4f63f70fc4e17112b` |
| [B-166, recibo](../../packets/poisson_minimo/gate0_receipt.json) | `105a862be29f04a9548e138d3baca125a56581e58dc6b01ad00024d9c18686c6` |
| [B-102, comparación y muestreo](../../packets/distancia/informe.md) | `b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9` |
| [B-162, recuentos y antecedentes](../ley_grado/informe.md) | `d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1` |
| [B-162, control](../ley_grado/control.py) | `87e7f458b464be7a9aa718780f80887dabd1dc3fb3f0ada00c5015bbb75508c1` |
| [B-161, informe](../../packets/marcas_exactas/informe.md) | `e1ad53ddf9806c306e6b7d940b0a5b40ea15d0bc18258c38cf7b43c270383a0d` |
| [B-162, alcance](../../packets/marcas_exactas/ley.md) | `93a8a4da7c1987ad51e3f64f160e8926fde1e4829fd73d5e02d1bf54915abcc6` |
| [B-79, menús](../../packets/menus/informe.md) | `74aaed4a3720994891678a88c74c7f2460a8fcd12f1d5a0f9b24098db7e1e812` |
| [B-73, extensión](../../packets/extension/informe.md) | `ef6ef531045768bb2ede68c7ce419a9ccbdea89203d5ff13370ce6dd761de3df` |

Leí completos los ficheros de la tabla. El dictamen se circunscribe a las fórmulas indicadas al comienzo. B-166 §§1–4, 5.5 y 7 tienen un examen separado. El muestreo remite a [B-52, §1](../../packets/global/logaritmica.md), huella `dcc2d0fd2c3e2e9dd4901bc8152748d430cc1f2f79c3384c014b0062302e7390`. El cálculo de masa se cotejó también con [B-72, §1](../../packets/adversaria/informe.md), huella `ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1`. La lectura de estos dos antecedentes, el diario, los intentos y el catálogo fue selectiva. B-73 presupone una familia previa fija y B-79 estudia otros tamaños de menús. En las fórmulas revisadas bastan las pruebas reconstruidas aquí. No se da por válida ninguna conclusión pendiente de esas investigaciones.

**Cálculo reproducible.** Desde la raíz de la copia en Python 3.12.14 ejecuté estos comandos y repetí cada uno con `-O` después de `-B`.

~~~sh
python3 -B research/reviews/ley_grado/control.py
python3 -B research/reviews/ley_grado/control.py --self-test
python3 -B research/packets/poisson_minimo/verificar.py
python3 -B research/packets/poisson_minimo/verificar.py --self-test
python3 -B research/reviews/inversa/control.py
python3 -B research/reviews/inversa/control.py --self-test
~~~

En ambos modos los códigos fueron 0, 10, 0, 10, 0 y 10. En cada pareja se obtuvo el fallo deliberado por la salida estándar y el canal de errores quedó vacío.

~~~text
CONTROL_OK evitaciones=174 covarianzas_ampliadas=108 cobros=11628 reselecciones=10395 convoluciones=6912 centros=325 subfamilias=16
VIOLATION: evitación con idénticas marginales 5 0 1/10
CONTROL_OK grados=205 menús=17325 grupos=54 rellenos=64 traslaciones=216 colisiones=120 palabras=243 redondeos=1239 mitades=243
VIOLATION: igualdad cúbica en grado 4 7/16 3/8
CONTROL_OK perfiles=768 masas=124 mínimo=17 riesgo=750060/1062347 celdas=138 rellenos=1800 redondeos=3892 menores=83 máximos=13,717/68 recurrencias=24 mitades=66 sin_prefijo=12
VIOLATION: comparación de masas 1 551/2431 15104/55913 3 4 1155714052/9378790707 388735745/3126263569
~~~

El SHA-256 de la salida positiva de B-166 coincide con el recibo, `7fdbf6f0e478f83b0ba02d538ab501bc0c2f40f2e2128de91e385ab18a7d01c6`. El [control independiente](control.py) tiene huella `d0dd7cb573652690c383020846205134c4673e0d3f4e409cc19d9f54484fe3c4` y su salida positiva `9a426e3582a836ec8ba9870e253f2bc021d3e1ce3060fb6081d4bcda9f301fd1`. Solo usa aritmética entera y racional de Python y no importa código de las fuentes.

**Qué distingue el cálculo.**

* Para $u=37/100$, $v=99/200$, $\alpha=1/4$ y $n=605$ la banda exacta es $11,13,17,19,23$. Al enumerar las $1451520$ asignaciones con omisiones se obtiene $nw_*=17$. La probabilidad de $w_*(T)<w_*/28$ es $750060/1062347$. Esto descarta una versión determinista y sin error de (3). Se comprueba (D) en 138 sucesos mediante la serie de la exponencial con resto mayorado por una serie geométrica. Los 1800 rellenos con menús fijados se contrastan con el producto que evita las clases, el segundo momento de $V$ y la varianza condicional.
* Con centros $1,0,n$ se ensayan palabras de etiquetas $(11,11,13)$ y $(11,13,17)$, con sus clases verdaderas. En 768 parejas de perfiles se miden los errores reales de (19), se conserva el divisor al suprimir etiquetas y se comprueba (C) arrastrando los errores finitos. Con una ley ponderada adicional sobre esos perfiles se prueba (G) con los errores de la media exacta de $H$. La falsación exige indebidamente $t^2D'/D+(t')^2D/D'\ge t^2+(t')^2$. Falla en 124 comparaciones puntuales, incluida $x=1$ con grados 3 y 4. En otras tres leyes condicionadas se enumeran 3892 elecciones de copias para el redondeo, incluyendo casos de exclusión parcial.
* Para $n=605$ se certifica (23) para toda función real del intervalo por dualidad y eliminación entera. La matriz diagonal de entradas $p(n+3\cdot23^2)$ menos la matriz de Gram de las 83 columnas $pX_{p,z}-1$ tiene todos los menores principales iniciales positivos. Omitir el error en (23) falla con $f=X_{13,1}-X_{13,2}$, pues las dos filas tienen 47 puntos y $13\cdot47>605$. Para el exceso de los primos $11,13$ y un menú de cuatro clases de $17$ se enumeran los 143 prefijos y los 2380 menús. En unidades de $n Z_{17}$ la esperanza del máximo en el prefijo es $13$ y el máximo de las esperanzas es $717/68$.
* Para $n=605,4609$ con 1, 2, 4 y 8 hojas ordenadas por número de primos, incluidas hojas vacías, se verifican (F), los 66 pares de mitades, los máximos por subniveles y la vía truncada a (24). Se encierra $G$ mediante dos sumas alternadas. En 12 de las 24 reconstrucciones cambian los términos $C_j$ si se usa $(D_A-1)_+$ omitiendo el prefijo real. Estos tamaños prueban identidades y errores finitos. Las separaciones de exponentes, la pequeña probabilidad de fallo y los límites se justifican en la prueba escrita.

**Comprobación de entrega.** Pasaron `git diff --check` y `python3 -B tools/check_public.py` con «1642 archivos, 322 módulos, 157 lemas y objetivos, 28 investigaciones y 5 reservas. Control local OK.» En el cotejo de `main` con `c61dc0d98a6a49634b8290fa09ce8ef635b4b799`, versiones 19/5/29, se mantenían el encargo y todas las fuentes revisadas. Los controles se ejecutaron sobre la copia asignada. Se entregan solo este informe y el programa de control, sin ejecución de Lean ni verificación global. Las dos preguntas originales siguen abiertas.

**Primer paso siguiente.** Revisar por separado la media exacta de $H$ y (G). Para acercar el coeficiente a $\alpha^2$ conviene comprobar si las identidades de parejas en todo el intervalo permiten compensar el déficit de la prueba puntual de §7 en otras posiciones de la misma celda. La cota independiente para la selección sin marcas sigue siendo (22).
