# B-368 · Revisión de muchos cocientes de un mismo intervalo

**Dictamen favorable a los §§1–9, (1)–(20)** del [informe de autor](../../packets/cocientes_simultaneos/informe.md), como prueba escrita en sus dominios. La misma traslación se conserva al exigir abundancia en las cuatro componentes del peso y en la extensión a divisores lisos del §8. El límite común de las dos constantes es $K_*$. El §7.2 sobre el coeficiente dos está condicionado a la hipótesis (3) de Granville sobre ceros excepcionales.

En particular, si $E=\limsup_n\varepsilon_n=1/e$, entonces $\widehat C_{3/20}>1.16125$. Con $\widehat C_{1/80}\le1.009$ se tendría $E\le0.35998$ y con $\widehat C_{1/80}\le1$ se tendría $E\le0.35895$. En cada caso también vale la implicación formulada con $C_s$. **Falta probar una de las cotas superiores suficientes.** Las dos preguntas del #688 siguen abiertas.

## 1. Encargo y cuantificadores

Codex, revisión independiente `lectura_cocientes368`, lote 284, 28 de diciembre de 2026 UTC. Rama `r20/lectura_cocientes368`, base `c29dc1d6ac333611dc13920d9e6b4b01f064f4f7` y cabeza `403c6178f3b8d5f305c13ee5af3150232edb8797`, igual a `main` local al comenzar. Sin remoto configurado. [Catálogo](../../../docs/research/priority-state.json), reserva y [estado](../../../docs/STATE.md) en la copia asignada con versiones **164/15/350**. La única diferencia con la base es la reserva. Clave de alcance `bb2f8befd430c2ae5ccbe6f80519c882335adb6b601c4e210af3bb1e5363131f`.

Producción de Codex `cocientes_simultaneos`, lote 279, base `e41dc2a9e30c117f12242dc2d39a81b95dd5f677`, copia `24dacd6219c011b92f2abe2c123434f6e93cbb29`, versiones 164/15/343. Los números de ecuación sin otra indicación son de esa producción. Leí el informe completo y su [control](../../packets/cocientes_simultaneos/verificar.py), las fuentes fijadas, el relevo y las entradas pertinentes del diario y de la coordinación. El examen del historial y los trabajos colaterales fue parcial. Reconstruí las entradas de [B-367](../../packets/primos_cofactores/informe.md) que intervienen en (2), (3) y (6), sin presuponer el dictamen de esa investigación.

El primer intento de falsación de (11) consistió en incluir potencias de primos de ambos lados de $K$ y condicionar en $z\bmod dP_K$ para distintos $d$ en un único espacio de residuos. Si se perdiera el siguiente dígito al dividir por $d$, fallaría la transferencia de la densidad libre a los cocientes. El criterio de cierre fue localizar la primera inferencia inválida o reconstruir hasta (20), incluidas las constantes y la obstrucción de altura.

Escribo $P_y=\prod_{p\le y}p$, $\Pi(y)=\varphi(P_y)/P_y$, $L=\log M$, $[M]=\{1,\ldots,M\}$ y $R(d)=R_{M,z}(d)$, $b_d=dLR(d)/M$ para un solo entero $z\ge0$. Aquí $R(d)$ cuenta los $x\in[M]$ tales que $d\mid x+z$ y $\gcd((x+z)/d,P_M)=1$. Como $d\le M$, la condición de coprimalidad después de dividir fija todos los exponentes de primos hasta $M$. Cada sitio tiene una sola parte de este tipo, que puede exceder $M$ y quedar fuera de las cuentas. Los cocientes para cada $d$ forman una tupla admisible en a lo sumo $\lceil M/d\rceil$ enteros consecutivos. Para $p\le M$ evitan cero y para $p>M$ basta el cardinal. Recíprocamente, para $d=1$ una tupla admisible en $[M]$ está contenida en los sitios contados para algún $z$, eligiendo por el teorema chino de los restos (TCR) el negativo de una clase ausente por primo. Así $\max_z b_1=B^*(M)L/M$ en la notación de B-367, con $C=\limsup_M B^*(M)L/M$.

Para $0<s<1/2$ fijo y $D=\lfloor M^s\rfloor$, $C_s$ es el supremo de los $\lambda\ge0$ para los que, en alguna sucesión $M\to\infty$ con un centro por tamaño,
$$
 \sum_{d\le D} w_M(d)(\lambda-b_d)_+^2\to0,
 \qquad
 w_M(d)=\frac1{d^2}+\frac1{dH_D}+\frac1D+\frac{1_{d\ \mathrm{primo}}}{\pi(D)},
 \quad H_D=\sum_{i\le D}\frac1i .
$$
En $\widehat C_s$ se añade la misma suma de defectos con peso $\nu_M^*(d)=1/(dL)$ en los $d\le M/L^2$ cuyos factores primos son $\le M^s$. La masa de $w_M$ es a lo sumo $\zeta(2)+3<5$ para $D\ge2$. Por el peso $1/d^2$, cada $d$ fijo, incluido 1, da $b_d\ge\lambda-o(1)$. Un defecto mayor que $\epsilon$ cuesta al menos $\epsilon^2$ por unidad de peso en las otras tres medias. Así $C_s\le C$. Al disminuir $\lambda$ solo disminuyen los defectos. Para cualquiera de los requisitos, todo número no negativo menor que el supremo es realizable. En particular, el uso de $\lambda=1.16125$ en §8.2 queda justificado por la desigualdad estricta de (3). No se exige una estimación uniforme por divisor creciente ni una misma sucesión para todos los $s$.

## 2. La franja intermedia y la selección de la progresión

Para $0<c<1/2<a<1$, $Y=M^c$, sea $f$ la indicadora de ausencia de divisores primos en $(Y,M^a]$. En $[3M]$ la expansión por inclusión y exclusión es exacta con los $d$ de §2.1, incluido 1. Si $M\ge3$ hay a lo sumo $\lceil2/c\rceil$ factores. La medida de átomos $(\log p/L,1/p)$ en la franja converge por Mertens a $dv/v$, de masa acotada. Los productos de orden fijo tienen masa $o(1)$ en las repeticiones por $\sum_{p>Y}p^{-2}=o(1)$. Las fronteras de las cajas y del corte $\sum v_i=1$ son nulas en la medida límite. Esto da (5), con el factor $1/k!$ y el signo $(-1)^k$, incluso con el corte desplazado a $1+\log(3)/L$. Para $d>M^{1-\eta}$ la suma de $1/d$ es $O_c(\eta)+o(1)$, fijando todos menos el último exponente y acotando su densidad por $1/c$.

Para (4) centro primero cada $1_{d\mid m}$ en $1/d$. El cambio de la suma de centros a $J$ cuesta $o(M)$ uniformemente. La cola cuesta $\le6M\sum_{d>M^{1-\eta}}1/d$ con el mismo soporte. Fijo $0<\eta<c/2$. En el resto, $d=1$ contribuye cero. Para la aproximación reducida de Dirichlet $|\theta-k/r|\le 1/(rQ)$, $Q=\lceil2M^{1-\eta}\rceil$, se tiene $d|\theta-k/r|\le1/(2r)$.

* Si $r=1$ y $\|\theta\|\le M^{-1+\eta/2}$, las sumas parciales centradas tienen módulo $\le1$. Por partes se paga $O(1+M\|\theta\|)$ por divisor. En el resto de $r=1$, las dos series geométricas cuestan $O(1/(d\|\theta\|))$. Ambos totales son $O_c(M^{1-\eta/2})$.
* Para $r>1$ las partes constantes cuestan $O_c(r)$ por $\|\theta\|\ge1/(2r)$. Si $r\le M^{\eta/2}$, ningún primo de $d$ divide $r$ y $\|d\theta\|\ge1/(2r)$. Los múltiplos cuestan en total $O(M^{1-\eta/2})$.
* Para $r>M^{\eta/2}$ agrupo los $d$ en $P<d\le2P$, $P\gg M^c$. Cada tramo de hasta $r$ enteros dentro del corte da residuos distintos de $kd\bmod r$. La clase cero cuesta $O(M/P)$ y los restantes $O(r\log(2r))$ por la separación anterior. Tras multiplicar por $O(1+P/r)$ quedan $M/P,M/r,r\log(2r),P\log(2r)$, cada uno $o(M/\log M)$ para $\eta$ fijo.

Al sumar y hacer primero $M\to\infty$ y luego $\eta\downarrow0$ se obtiene (4). En particular $0\le J\le1$. En $(M,2M]$ también se tiene media $J+o(1)$ por el mismo recorte con error de un sitio por divisor retenido.

Sea $u=1-F_{a,1}$, límite superior de la máxima proporción libre en $[N]$ al elegir una clase para cada primo $N^a<p\le N$. Tomo una sucesión de longitudes $N$ que lo realiza y un $a'\in(a,1)$ fijo. El paso de §3.1 funciona incluso para $0<a<a'<1$. Al elegir una clase módulo $B_0=j!$ con exceso de densidad relativa $>1/(jB_0)$ se hacen a lo sumo $jB_0$ restricciones. Con $j$ fijo, $N$ puede ser tan grande que incluso $N/(2B_0)^{jB_0}$ supere $jB_0^2$ y $N^{a/a'}$. Así se justifican todos los redondeos por $1/(2B_0)$, y en la longitud final $M$ se tiene $M^{a'}\ge N^a>B_0$. Al parar, el déficit ponderado total es $\le1/(jB_0)$, luego el de cada clase, sin ponderar, es $\le2/j$. Como $k\mid j!$ para $1\le k\le j$, al agregar clases se conserva la cota. La longitud de una clase módulo $k$ es $M/k+O(1)$. Al aumentar $j$ y extraer densidades convergentes se obtiene (7) para $R$ de densidad límite $u'\ge u$. En concreto, $|R\cap(v+k\mathbb Z)|/M\to u'/k$ para cada $k$ y $v$ fijos.

La renumeración lleva $i$ a $x_0+t(i-1)$ con $t$ potencia de $B_0$. Para $M^{a'}<p\le M$, la clase omitida originalmente $v_p$ se convierte en $1+(v_p-x_0)t^{-1}$ módulo $p$. El inverso existe por el margen anterior. Si $u=1$, el complemento inicial ya tiene tamaño $o(N)$ y se puede prescindir de la restricción.

Uso ahora $f$ para $(M^c,M^{a'}]$ y escribo el supremo de (4) como $\epsilon_M M$. Para $T=R\cap(v+k\mathbb Z)$, Parseval en la convolución de $1_{-T}$ con $(f-J)1_{[3M]}$ acota la suma de cuadrados sobre $M\le h<2M$ por $|T|\epsilon_M^2 M^2$. Basta una lista de clases, incluidos todos los residuos de cada módulo fijo al final, de longitud $m_M\to\infty$ con $m_M\epsilon_M^2\to0$. Algún $h$ da error máximo $\le M\sqrt{m_M}\epsilon_M=o(M)$. Entonces $A=\{x\in R:f(x+h)=1\}$ cumple (7) y (8) con $\beta=u'J(a',c)$. Omite $-h$ en la franja intermedia y conserva las clases ausentes superiores.

## 3. Módulos compuestos, varianza y soporte largo

Escribo $\alpha_M=|A|/M$ y $T(\theta)=\sum_{x\in A}e(x\theta)$, con $e(t)=\exp(2\pi i t)$. Para $m=dB$ y $h_i=\#\{x\in A:x\equiv i\bmod m\}$, la ortogonalidad da
$$
 \frac1m\sum_{i\bmod m}\left(\frac{m h_i}M-\alpha_M\right)^2
 =\frac{m\sum_i h_i^2-|A|^2}{M^2}
 =\frac1{M^2}\sum_{j=1}^{m-1}|T(j/m)|^2 .
$$
Cada fracción reducida de denominador $q>1$ aparece una vez para cada $d$ con $q\mid dB$. Esto equivale a $q/(q,B)\mid d$ por comparación de exponentes primos, sin condición sobre $(d,B)$. Las fracciones fijas dan $o(1)$ tras normalizar, por (7).

Para puntos separados en el círculo por $\ell$, promediar en arcos de longitud $\ell$ y sumar las variaciones de $|T|^2$ da
$$
 \sum_\theta |T(\theta)|^2
 \le \ell^{-1}\int|T|^2+2\|T\|_2\|T'\|_2
 \le(\ell^{-1}+4\pi M)|A|.
$$
En (10) se puede tomar $\ell=1/M$ para $B$ fijo y $q\le BM^s$, pues $s<1/2$. Para $q>Q_0$, la mayor multiplicidad ponderada se acota por $\sup_{r>Q_0/B}\sum_{r\mid d}\nu_M(d)$. Por (9) su límite superior en $M$ tiende a cero al hacer $Q_0\to\infty$. Para $w_M$ las contribuciones de múltiplos de $r>1$ son a lo sumo $\zeta(2)/r^2,1/r,1/r,1/\pi(D)$. Los bloques ordinarios de extremo $D'\to\infty$ cuestan $O(1/r)$ y en un bloque de primos solo puede contribuir $d=r$, de peso decreciente por el teorema de los números primos. Entiendo los pesos adicionales de §6 en el dominio de §4, no negativos, de masa total acotada y soporte $d\le M^s$, fijados antes de $z$.

Como prueba de frontera en (10), tomo $s=1/4$, $M=q^4$ para primos $q\to\infty$ y $A$ igual a la unión de las primeras $(q-1)/2$ clases módulo $q$. Se cumple (7). En cada módulo fijo $k$, eventualmente coprimo con $q$, el error total del recuento por TCR es $O(q)$ aparte del redondeo de la densidad. Con peso uno en $d=q$ y $B=1$, la varianza anterior tiende a $1/4$. Ese peso incumple (9).

Para el sumando $\nu_M^*$ de §8, la masa de múltiplos de $r$ es $\le H_M/(rL)$ y la de cada frecuencia reducida es $O(B/q)$. En $Q<q\le2Q$ sirve $\ell=\min(1/M,1/(4Q^2))$. El coste normalizado es $O_B(1/Q+Q/M)$ y la suma diádica desde $Q_0$ hasta $BM/L^2$ es $O_B(1/Q_0+1/L^2)$. Esto cubre (10) para el peso añadido, aun cuando $d>\sqrt M$.

**Condicionamiento.** En los dos soportes $d\le M$ y todo primo de $d$ es $\le M^s<Y$. Para $Y<p\le M$ impongo como resto de $z$ el negativo de la clase ausente en $A$. Con $U_z(d)$ igual a $R(d)$ restringido a $x\in A$, solo quedan por imponer la divisibilidad por $d$ y la exclusión de los primos $\le Y$ en el cociente. Por el TCR, la elección aleatoria de §5 hace uniforme $z$ módulo
$$
 Z=\prod_{p\le Y}p^{1+\lfloor L/\log p\rfloor}.
$$
Para todos los $d$ a la vez se tiene $dP_Y\mid Z$. Fijo $K\ge2$ y tomo $M$ tan grande que $K\le Y$. Escribo $B=P_K$, $G=P_Y/B$, $P=\varphi(G)/G$. Para un sumando dado, $z_0=z\bmod dB$ es uniforme. Condicionado en él, $z=z_0+dB t$ módulo $dBG$ con $t$ uniforme módulo $G$. Incluso si $p\mid d$ y $p\mid G$, el cociente, cuando existe, cambia en $Bt$ y $p\nmid B$. Los restos de $t$ son independientes entre esos primos.

La cuenta inicial $U^0$ corresponde a $\varphi(B)$ clases distintas $-z_0+dv\bmod dB$, $(v,B)=1$. La distinción resulta de cancelar $d$ en la congruencia módulo $dB$. La cantidad $dU^0/(M\Pi(K))$ es la media de $m h_i/M$ en ellas. Por Jensen, promediando $z_0$, su error cuadrático respecto de $\alpha_M$ está acotado por la varianza de (10), lo que prueba (12).

Los índices de la fila antes de los recortes forman un intervalo de longitud $N\le M/d+1$. En el subconjunto dejado por la primera prueba, la media condicional de $U=U_z(d)$ es $PU^0$. Para dos índices distintos a distancia $j$, cada factor de la probabilidad conjunta dividida por $P^2$ es $p/(p-1)$ si $p\mid j$ y $1-1/(p-1)^2$ en otro caso. Al quitar los factores $\le1$ y restar uno, la cota es
$$
 \sum_{\substack{r\mid G,\ r>1\\r\mid j}}\frac1{\varphi(r)} .
$$
Hay a lo sumo $N(\lceil N/r\rceil-1)\le N^2/r$ pares ordenados distintos por $r$, incluso si $r>N$. En la diagonal el coste por índice es $1/P-1$. Se sigue (13) con cota
$$
 N/P+N^2\left(\prod_{p\mid G}(1+1/(p(p-1)))-1\right)
 \le N/P+N^2(e^{1/K}-1).
$$
El error cuadrático condicional de $dU/(M\Pi(Y))$ respecto de $\alpha_M$ es el error cuadrático de $dU^0/(M\Pi(K))$ más $(d/(M\Pi(K)))^2\operatorname{Var}(U/P\mid z_0)$. El término de la diagonal normalizado es $O_{K,c}(dL/M)$, uniforme incluso en $d\le M/L^2$. El segundo cuesta $O(1/(K\Pi(K)^2))$ por $dN/M\le2$. Tras sumar los pesos, tomar límite superior en $M$ y hacer crecer $K$, Mertens da (11) por $(\log K)^2/K\to0$. Se ha probado para ambos soportes
$$
 \mathbb E_z\sum_d\nu_M(d)
 \left(\frac{dU_z(d)}{M\Pi(Y)}-\alpha_M\right)^2\to0 .
$$

El condicionamiento era individual para calcular esperanzas bajo **una sola ley**. Se escoge un $z$ con error agregado a lo sumo su media. Como $R(d)\ge U_z(d)$, para $\lambda=\beta e^{-\gamma_{\rm E}}/c$ se tiene
$$
 (\lambda-b_d)_+\le
 |\lambda-\alpha_M L\Pi(Y)|+
 L\Pi(Y)\left|dU_z(d)/(M\Pi(Y))-\alpha_M\right|.
$$
Por Mertens y la masa acotada resulta (1), incluido el peso ampliado. En (8) se puede hacer $a'\downarrow a$ **después** de obtener cada cota para el supremo, por continuidad de (5) en $a$ con $c$ fijo. Así sale (14) sin pedir continuidad de $F_{a,1}$. Para todo $0<s<c<1/2<a<1$ se tiene
$$
 C_s\ge\widehat C_s\ge (1-F_{a,1})\,e^{-\gamma_{\rm E}}J(a,c)/c .
$$

## 4. Comprobación del perfil y de los tres cortes

Para (6) uso $c=(1-a)/H$ con $2\le H\le3$ y $1/2<a<1$. Si $M<m\le2M$ y $m=dq$, $d\le Y^H=M^{1-a}$ liso hasta $Y$ y $q$ primo, necesariamente $q>M^a$. Por tanto $f(m)=1$ y la representación es única, también en el extremo permitido para $d$. Se admite $q>M$. La cuenta por $d$ es $\pi(2M/d)-\pi(M/d)\sim M/(d\log(M/d))$ uniformemente, dado que $M/d\ge M^a$. Es (5) de B-367 con $x=1$.

Para verificar la suma de B-367 (6), parto de la medida armónica de los enteros hasta $Y^H$ en la variable $y=\log d/\log Y$, dividida por $\log Y$, de límite $dy$. Hay a lo sumo dos primos distintos $>Y$ por entero, incluso para $H=3$. Resto sus múltiplos y repongo los de los pares con factor $1/2$ en la suma ordenada. La diagonal añadida cuesta $O(\sum_{p>Y}p^{-2})$. Por Mertens y aproximación por cajas, la densidad resultante es
$$
 \rho(y)=1-\int_{1<t\le y}\frac{dt}t+
 \frac12\iint_{t,u>1,\ t+u\le y}\frac{dt\,du}{tu}.
$$
El último sumando tiene derivada $\log(y-1)/y$ entre 2 y 3. La densidad es no negativa por paso al límite contra funciones continuas no negativas. La prueba con $1/(1-cy)$, acotada por $1/a$, da proporción límite $c\int_0^H\rho(y)/(1-cy)\,dy$. Comparando con $J$ se obtiene (6) y de (14) resulta (2) para $0<s<c=(1-a)/H$,
$$
 \widehat C_s\ge (1-F_{a,1})D_H(a),\qquad
 D_H(a)=e^{-\gamma_{\rm E}}\int_0^H\frac{\rho(y)}{1-cy}\,dy .
$$

**Transferencia al #688.** Reconstruí el paso necesario de [B-356 §§1–2](../../packets/umbral_general_lean/informe.md) y B-367 §5. Para corte fijo $0<g<1/2$, una clase por primo $n^g<p\le n$, exceso $W$ y huecos $h_n$, el redondeo de las incidencias cuesta $\le\pi(n)$ y
$$
 h_n/n=1+\log g+W/n+o(1).
$$
En cada sitio cobro una vez por cada primo acertado salvo el mayor. Para $g\le u<v<1/2$, $n^u<p\le n^v$, $a=v/(1-v)$, prolongo la fila $r_p+p(i-1)$, $1\le r_p\le p$, hasta $M=\lfloor n/p\rfloor+1$. Como $p\le M^a$, todo primo $M^a<q\le M$ pertenece a la familia y supera a $p$. Induce exactamente $i\equiv1+(r_q-r_p)p^{-1}\bmod q$. Solo el índice final puede salir de $[1,n]$. Si $F_{a,1}\ge f(a)$, la unión cobra al menos $(f(a)-o(1))M-1$ por fila, uniformemente por $M\ge n^{1-v}$ y la definición de límite inferior. Al sumar, la contribución al límite inferior de $W/n$ es al menos $f(a)\log(v/u)$ por Mertens y $\pi(n)=o(n)$. Los socios múltiples de un mismo primo menor en un mismo sitio cuentan una sola vez.

Para $a=0.582$, $v=a/(1+a)>u=1/e$. Si $F_{a,1}>0$, el margen anterior permite tomar $g<u$ tan próximo a $u$ que el límite inferior de huecos relativos sea positivo. Esto excluye eventualmente $g$ y todo corte mayor, luego $E\le g$. Por tanto $E=1/e$ obliga a $F_{0.582,1}=0$. Con $H=8/3$, $c=0.15675$, el cálculo de abajo da $D_H(0.582)>1.16125$, válido en (2) para cada $0<s<c$.

Para los demás cortes, el mismo $s=1/80$ satisface (15) en ambos extremos $r=0.483,0.489$. Bajo $\widehat C_s\le C_0$, (2) da $F_{a,1}\ge1-C_0/D_3(a)$ para cada $a=x/(1-x)$, $g\le x\le r$. Para $w_v(y)=\sum_{j=0}^3(vy)^j$, Cauchy con medida $\rho\,dy$ mayoriza $1/D_3(a)$ por
$$
 \frac{\int_0^3(1-y/3+ay/3)w_v^2\rho}
 {0.561459\,(\int_0^3 w_v\rho)^2}.
$$
Se usan las dos cotas $A_i+B_i a$ de B-367 (8) en $(g,0.423]$ y $(0.423,r]$. Se suman primero las franjas de una partición fija, con primos menores disjuntos, y se afina después del límite inferior en $n$. Así basta la cota por cada exponente fijo. El margen para huecos es al menos
$$
 1+\log r-C_0\sum_{i=1}^2\left[
 A_i\log(y_i/x_i)+B_i\log((1-x_i)/(1-y_i))\right],
$$
donde $(x_i,y_i]$ son esos dos intervalos. Los tres valores positivos de la tabla del §7 de este dictamen dan (3) y la fila adicional de $0.36$. Conservar todos los primos para el corte $g$ solo facilita cubrir. La exclusión pasa al supremo aunque éste no se alcance.

## 5. Altura y separación del ejemplo de Granville

En §7.1 tomo como buenos los primos **hasta $M$** con $p\nmid b$ y $bz\equiv r\bmod p$. Los enteros $b\ge1,r$ pueden variar con $M$. Sean $\delta,\eta\ge0$ fijos con
$$
 bM+|r|\le M^{1+\delta+o(1)},\qquad
 \sum_{p\ \mathrm{malo}}\frac{\log p}p\le(\eta+o(1))L.
$$
La media de $V(x)=L^{-1}\sum_{p\ \mathrm{bueno},\ p\mid x+z}\log p$ es al menos $1-\eta-o(1)$. El error uniforme de redondeo es $\le\sum_{p\le M}\log p/(ML)=O(1/L)$. Salvo en la posible raíz entera de $bx+r$, el producto de los primos buenos que dividen $x+z$ divide $|bx+r|$, así que $V(x)\le1+\delta+o(1)$. La raíz contribuye a la media a lo sumo el mismo $O(1/L)$, incluso si todos los primos son buenos. En un grupo $d$ siempre se tiene $V(x)\le\log d/L$.

Con $\delta=\eta=0$ la proporción con $V(x)\le s$ tiende a cero. La suma de los $R(d)$ hasta $D$ es entonces $o(M)$ por disjunción. Como $H_D/L\to s>0$, esto da (16), $\sum_{d\le D}b_d/(dH_D)=o(1)$, incompatible con (1) para $\lambda>0$ por Jensen en la media armónica. En general, restando de $1+\delta$ la media de $V$, cualquier colección $\mathcal D$ de grupos distintos da
$$
 \delta+\eta+o(1)\ \ge\ \sum_{d\in\mathcal D}
   \frac{b_d}{dL}\left(1+\delta-\frac{\log d}L\right).
$$
Para $d\le D$ los factores entre paréntesis están entre cero y $1+\delta$. Cauchy con $1/(dH_D)$ permite reemplazar $b_d$ por $\lambda$ al minorar con error $o(1)$. Usando $\sum_{d\le D}\log(d)/d\sim(\log D)^2/2$ resulta (17).

Para el soporte de $\nu_M^*$ uso exclusivamente su peso en la sustitución anterior, sin duplicar grupos de $d\le D$. Para todos los lisos con primos $\le M^s$, sin cota de tamaño, las series geométricas dan
$$
 \sum_d 1/d=\Pi(M^s)^{-1},\qquad
 \sum_d(\log d)/d=\Pi(M^s)^{-1}\sum_{p\le M^s}\frac{\log p}{p-1}.
$$
La última suma en primos es $sL+O(1)$ por Mertens y la convergencia de $\sum_p\log p/(p(p-1))$. Así la suma de $(1-\log d/L)/(dL)$ tiende a $e^{\gamma_{\rm E}}s(1-s)$. Eliminar $d>M$ la aumenta y quitar $M/L^2<d\le M$ cuesta $O(\log L/L)$. En el resto $1+\delta-\log d/L\ge(1+\delta)(1-\log d/L)$. En consecuencia (17) y (18) exigen respectivamente
$$
 \delta+\eta\ge\lambda\big((1+\delta)s-s^2/2\big),\qquad
 \delta+\eta\ge\lambda e^{\gamma_{\rm E}}s(1-s)(1+\delta).
$$
Para $s=3/20,\lambda=1.16125$, el control da en (17) $\eta>0.161$ si $\delta=0$, o $\delta>0.195$ si $\eta=0$. En (18) los umbrales son respectivamente $0.263$ y $0.356$.

**Cotejo externo.** Consulté localmente [Andrew Granville, *Sieving intervals and Siegel zeros*, arXiv:2010.01211v1](https://arxiv.org/abs/2010.01211v1), 2 de octubre de 2020, pp. 5–7. En el corolario 3 se usa longitud $y$ en $[0,y]$, compatible con $M=\lfloor y\rfloor+1$ por traslación. Bajo su hipótesis se tiene $C\ge2$. Para reconstruir el ejemplo concreto usé el corolario 4 como entrada externa, sin auditar su prueba ni su bibliografía.

La hipótesis (3) de Granville permite escoger diagonalmente conductores crecientes con $\kappa_q=(1-\beta_q)\log q\to0$ para caracteres reales primitivos no principales. Existe $1\le r<q$ con $\chi(r)=-1$, necesariamente $(q,r)=1$. Con $M=\lfloor q^{1/\sqrt{\kappa_q}}\rfloor$ se tiene $M\ge q^A$ eventualmente para todo $A$ fijo y $(1-\beta_q)\log(qM)\le\sqrt{\kappa_q}+\kappa_q$. Por ello sirve una misma $\Delta\to0$ en (6) del artículo para $M,qM$. Uso la primera afirmación del corolario 4, que permite ese rango. La ecuación (7) del artículo da $\pi(X;q,r)=(2+O(\Delta))\pi(X)/\varphi(q)$ en ambos extremos. El extremo inferior cuesta una fracción $O(1/q)$ pues $\log(qM)\sim\log M$. Resultan $(2+o(1))qM/(\varphi(q)L)$ primos en $(M,qM]$ de la forma $qx+r$ con $1\le x<M$.

Imponer $qz\equiv r\bmod p$ para $p\le M$, $p\nmid q$, hace que $x+z$ evite esos primos en todos los sitios hallados. La supervivencia media al completar los $p\mid q$ es $\prod_{p\mid q}(1-1/p)=\varphi(q)/q$, también si el conductor contiene potencias. Alguna completación da $b_1\ge2-o(1)$. Todas caen bajo (16), pues $qM+|r|=M^{1+o(1)}$ y el coste de los primos malos es $\le\log q=o(L)$. La separación vale para esa construcción. No implica $C_s<2$ ni excluye centros de altura arbitraria. El ejemplo incondicional $z=M$ también es correcto. Para $d=1$ solo quedan los primos de $(M,2M]$, y para $2\le d\le D$ todo cociente entero está en $[2,M]$.

## 6. Identificación del límite

Cotejé la definición $C_*$ de [B-366 §11](../../packets/cola_logaritmica/informe.md) con $K_*=\sup_{0<a<1}K(a)$, $K(a)=e^{-\gamma_{\rm E}}(1-F_{a,1})/a$. Ningún otro resultado de B-366 interviene. Para $0<b<a<1$, completando las clases desde $M^a$ hasta el extremo estricto $M^b$ se salva en media la fracción $\Pi(M^a)/\Pi(M^b)\to b/a$ de los libres. Al maximizar y tomar límite superior se obtiene $K(b)\ge K(a)$. Completar hasta el 2 da directamente $K(a)\le C$.

La finitud de $C$ también se comprueba con la estimación de arcos del §3 de esta revisión. Para una tupla admisible $A$ escojo por TCR una clase ausente $r$ simultánea módulo cada primo hasta $\sqrt M$. Si $q\le\sqrt M$ es libre de cuadrados,
$$
 \sum_{\substack{j\bmod q\\(j,q)=1}} e(-jr/q)T(j/q)=\mu(q)|A|,
$$
pues por sitio cada factor primo da $-1$ al sumar los caracteres no triviales. Cauchy y los arcos de longitud $1/M$ dan $|A|^2\sum_{q\le\sqrt M}\mu^2(q)/\varphi(q)\le(1+4\pi)M|A|$, incluyendo $q=1$. La suma es al menos $(2-\zeta(2))H_{\lfloor\sqrt M\rfloor}$ por quitar los múltiplos de cuadrados de la serie armónica. Basta para $C<\infty$.

Para $K(s)\le\widehat C_s$ se empieza con los libres en el corte $s$, se elige $s<a'<1/2$ y se aplica solo la selección de progresión de §3.1 del autor. Se consigue densidad límite $\beta\ge1-F_{s,1}$ con las omisiones por encima de $M^{a'}$. Basta la prueba de varianza con $c=a'$ y luego $a'\downarrow s$. La desigualdad $\widehat C_s\le C_s$ se sigue del peso adicional no negativo.

En sentido inverso, fijo $0<v<s$ y una sucesión que verifica (1) para $\lambda$. Tomo los $d\le D$ lisos hasta $M^v$. Todos sus sitios evitan las mismas clases $-z$ en $M^v<p\le M$. Por disjunción, la suma de los $b_d/(dL)$ sobre esos $d$ está acotada por la máxima fracción libre del tamaño $M$. El límite superior de estas máximas sobre todos los tamaños domina el de la suma sobre la sucesión elegida. Por Cauchy en la parte armónica, la suma se minora con $\lambda$ en lugar de $b_d$, con pérdida $o(1)$. El peso $\big(1-\log d/(sL)\big)/(dL)$ es $\le0$ para todo entero $d>D$, aun con el suelo en $D$. Por las series anteriores con $v$ en lugar de $s$, su suma sobre todos los lisos hasta $M^v$ en factores primos tiende a $e^{\gamma_{\rm E}}v(1-v/s)$. Esto prueba (20), luego $K(v)\ge\lambda(1-v/s)$.

Se hace $v\downarrow0$ manteniendo $s$ fijo y se toma supremo en $\lambda$. Se obtiene $K(s)\le\widehat C_s\le C_s\le K_*\le C$. Al hacer $s\downarrow0$, la monotonía de $K$ da ambos límites de (19). No hace falta suponer monotonía de $C_s$ o de $\widehat C_s$ ni igualdad puntual con $K_*$.

## 7. Certificado numérico independiente

El [control de revisión](control.py) usa fracciones exactas. Para $\log x$ con $1\le x\le3$ evalúa $\sum_{j=1}^{150}u^j/j$, $u=1-1/x$, con resto entre cero y $u^{151}/(151(1-u))$. Con $n=1024$ uso
$$
 \frac1{2(n+1)}<H_n-\log n-\gamma_{\rm E}<\frac1{2n}.
$$
En efecto, cada sumando de la cola es la integral entre $j$ y $j+1$ de $(j+1-t)/(t(j+1))$. Los denominadores extremos dan $1/(2(j+1)^2)$ y $1/(2j(j+1))$ como cotas. La suma inferior se compara con su integral. Al comparar con los logaritmos correspondientes se certifican $e^{-\gamma_{\rm E}}>0.561459$, $e^{\gamma_{\rm E}}>1.78$ y $1+1/0.582<e$.

Para $H=8/3,3$ integro el último sumando de $\rho(H)$ con $u=3-w$. Si $A_j=\int_{3-H}^1u^j/(3-u)\,du$, entonces $A_0=\log(H/2)$ y $A_j=3A_{j-1}-(1-(3-H)^j)/j$. El desarrollo de $\log(2-u)$ da
$$
 \rho(H)=1-\log H+\log(2)A_0-\sum_{j=1}^{32}\frac{A_j}{j2^j}-R,
 \qquad 0\le R\le \frac{A_0}{33\cdot2^{32}}.
$$
Para $J_k=\int_0^H y^k\rho(y)\,dy$ y $m=k+1$, cambiando el orden de integración,
$$
 mJ_k=H^m\rho(H)+(H^m-1)/m-\int_2^H w^{m-1}\log(w-1)\,dw .
$$
El control expande $(1+(w-1))^{m-1}$ e integra las potencias por el logaritmo. La suma geométrica hasta grado 11, con los extremos inferiores de $J_k$, da $D_{8/3}(0.582)\ge1.161263101$. Para los coeficientes del mayorante afín se redondean **hacia arriba** las cotas comprobadas, separando las dos partes del numerador y minorando el denominador.

| $v$ | Cota del término constante | Cota de la pendiente |
|---|---:|---:|
| $1/8$ | $0.645784489$ | $0.376444902$ |
| $1/20$ | $0.669792856$ | $0.343717431$ |

Para la integración usé exactamente los coeficientes de B-367, $(0.6458,0.37645)$ y $(0.6698,0.34372)$. La última columna es una minoración redondeada hacia abajo de $10^9$ veces el límite inferior de huecos relativos.

| $C_0$ | $g$ | $r$ | Minoración |
|---:|---:|---:|---:|
| 1.009 | 0.35998 | 0.483 | 43161 |
| 1 | 0.35895 | 0.489 | 79726 |
| 1.009 | 0.36 | 0.483 | 91232 |

## 8. Ensayos adversarios y reproducción

El primer ensayo parte de un subconjunto de los libres al escoger cero para cada $N^{3/5}<p\le N$, $N=3^{10}$, concentrado en $11\bmod36$. Con $j=3$ se eligen dos veces clases módulo 6. Quedan $M=1640$ y 682 sitios. Se verifican los 122 primos entre $M^{9/10}$ y $M$, la inclusión y exclusión con 727 divisores en $[3M]$ y la elección de un solo $h=2155$ para los módulos 1, 2 y 3. Para el ensayo finito centro $f$ en su media de $[3M]$. Quedan 146 sitios. El segundo ensayo usa los 95 enteros lisos hasta 3 en $[65536]$, que omiten cero para todos los primos mayores que 5.

En ambos casos enumero los residuos de un solo centro módulo $P_Y\,\operatorname{mcm}\{d\}$ en el soporte ampliado. Su período divide $Z$. Integro los errores con pesos proporcionales a $1/d$, reúno las condiciones por $z_0$ y compruebo medias, segundos momentos, (13), Jensen y la descomposición exacta del error. El mínimo agregado es estrictamente mayor que la suma de mínimos separados e inferior a la media. En ambos ensayos la covarianza entre las cuentas para 1 y 2 es distinta de cero. Completo el centro escogido por TCR con las clases superiores y recalculo cada cuenta restringida mediante $\gcd$ con $P_M$.

| $M$ | $(s,c,K)$ | Máximo $d$ ensayado | Período | Divisores del soporte | Condicionamientos | Pares ordenados distintos |
|---:|---|---:|---:|---:|---:|---:|
| 1640 | $(1/5,1/4,2)$ | 27 | 12960 | 12 | 260 | 31698 |
| 65536 | $(1/16,5/32,3)$ | 512 | 15360 | 10 | 6138 | 44304 |

Los suelos de $M/L^2$ son 29 y 532. En la primera fila hay 198 condicionamientos con $(d,G)>1$, incluido $d=27$ con $3\mid G$. En la segunda, $512>\sqrt M$ y el módulo $dB$ llega a 3072. Para (10) se comparan los histogramas con las energías primitivas. Para una diferencia $h$, el factor por $p^k\parallel q$ es $p^k1_{p^k\mid h}-p^{k-1}1_{p^{k-1}\mid h}$ por ortogonalidad. Se cotejan 123 y 3071 frecuencias sobre 15 y 21 denominadores respectivamente. Además, 90 centros y 413 candidatos primos comprueban la parte aritmética de §7, incluidas tres raíces enteras. Hay 17 ensayos de la cola armónica de (20). Estos ensayos verifican identidades y casos de frontera. Los pasos de límite son los de la prueba escrita.

El modo negativo altera por separado la traslación de los índices, la reducción de los módulos, el dígito libre, la diagonal, el centro común, la meta para el perfil, la hipótesis del margen de huecos, el tratamiento de la raíz, los primos del conductor y el descuento de la cola. Comprueba qué prueba detectó cada perturbación.

Con Python 3.12.14 ejecuté 28 controles con límite individual de siete segundos y 2 000 000 000 bytes. En cada pareja comprobé el mismo código y salida estándar idéntica byte a byte, sin mensajes de error. Las ejecuciones positivas dieron `CONTROL_OK` y código 0, las negativas `VIOLATION:` y código 10. El máximo observado en ese lote fue 2.651 s redondeado hacia arriba y para el control propio fue 1.71 s. Comandos equivalentes desde la raíz de la copia

~~~bash
for archivo in research/packets/{cocientes_simultaneos,primos_cofactores,umbral_general_lean,denominadores_intervalos,franjadiv,centrodil}/verificar.py research/reviews/lectura_cocientes368/control.py
do
  python3 "$archivo"
  python3 -O "$archivo"
  python3 "$archivo" --self-test || test "$?" -eq 10
  python3 -O "$archivo" --self-test || test "$?" -eq 10
done
~~~

Salidas de este control y sus respectivas huellas SHA-256

~~~text
CONTROL_OK (682, 122, 727, 2155, 146) (12960, 12, 260, 198, 31698, 4403, 123, 15) (15360, 10, 6138, 0, 44304, 45, 3071, 21) (1161263101, (645784489, 376444902, 669792856, 343717431), (43161, 79726, 91232)) (90, 413, 2183, 3) 17
VIOLATION: paso, módulo, dígito, diagonal, centro, perfil, huecos, raíz, completar, cola
d559c1ab41deeb686a34b03360f2f1267b421724893aaec87f8a363b9dded431
7a763bd72d4df2953e924787b7963fc9597d8dd07bf2bd9b49e291e33aa95850
~~~

## 9. Fuentes, límites y primer paso siguiente

Coinciden las siete huellas de la ficha y las dos del relevo de autor. Se incluyen las entradas de contexto, los programas reproducidos y las copias locales de la referencia externa. Todas las huellas son SHA-256.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
a14b16fe087b9d08ee23eed6d2212e370516eadd24ff7bc9ae6c007f865c4af7  research/packets/primos_cofactores/informe.md
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  research/packets/umbral_general_lean/alcance.md
b1c4d1a5b3f5a513b3428a7fafaa1efe5154c32e717b6b1a4260cf0732367e30  research/packets/umbral_general_lean/informe.md
e3fa75d267b3f9a342da2abfdfc9e673795562f1f22e77e8bf60e30270d9e91d  research/packets/denominadores_intervalos/alcance.md
b850b273c4ef4a5660e9fb3ec1c3a84aaa5e41f9ea84c30dd060e357681665a4  research/packets/franjadiv/alcance.md
cd5241dbdf949786748446d0f9f5890e1e2daefe23c92003c1b5b81f61d693a8  research/packets/centrodil/alcance.md
99c4d2b209f6000e6b7974cb5d32ed64882d04234b594903712254c1585df2d0  research/packets/cocientes_simultaneos/informe.md
12dad0d3bd88af78b4c35d1add838ca8332b6ee5547fbb190d697fca823ea140  research/packets/cocientes_simultaneos/verificar.py
5cca51f99643bf671ea6cdd9cc921e58b40226c54b337b5449adc3e2fd06bb11  research/packets/primos_cofactores/verificar.py
2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221  research/packets/umbral_general_lean/verificar.py
2bb8a669247e71b851d1bc43d952b2ae706c59f7d5981254dd4ed7bef6ecf7e0  research/packets/denominadores_intervalos/verificar.py
ca68ae425f3a54ac25fbb90658dce30f92c91ce4e39bb7eab7d9d1e80e6bfd55  research/packets/franjadiv/verificar.py
4ab39f3d5fc3f37542b1731176dff9eae51c02bebbe09f2471848491543a841c  research/packets/centrodil/verificar.py
77cfa1636031b49c120a0b6b36430dc046ab986db8b065874f670939823527fc  research/packets/cola_logaritmica/informe.md
d5bcb28ef7eb6ccba3c7ccb84e365464e9492624536a340acf253c4dd2a6c0f1  research/reviews/lectura_cocientes368/control.py
35a6aa6a7dac4b1af9b6c66dd1dc564270649be763253bb9b5a1d0b9a78d79ac  Granville 2010.01211v1, gr.pdf
0be82b9f005fe2af45a0ec67f12c055388e2359e1f0a16c3f626f25246398288  Granville 2010.01211v1, gr.txt
~~~

En los cotejos con `main` local `4501007e680d27c6d070815bc4676b4b7b1e6bb6` (166/15/350) y `f4d07a30f102ef6d792d89043efa05cd45ffc7fb` (167/15/350) se conservan idénticos la ficha, reserva, relevo, evidencia y fuentes fijadas de B-368. Las nuevas notas de alcance de B-367 y B-366 dejan intactos los informes usados. Pasaron `git diff --check` y `python3 tools/check_public.py` en la copia asignada, con 3228 archivos, 540 módulos, 336 lemas y objetivos, 227 investigaciones y 5 reservas. También comprobé los espacios de los dos ficheros nuevos por separado.

El dictamen cubre las implicaciones de B-368, sujetas a Mertens, el teorema de los números primos, las herramientas elementales indicadas y, solo para el ejemplo condicional, Granville. No reevalúa las demás aplicaciones de B-367, el coste de B-366 ni las herramientas de uniformidad de orden superior de B-139 y B-140. No ejecuté Lean ni Lake. La revisión de la transferencia de B-356 se limita al argumento escrito que hace falta aquí.

**Primer paso siguiente.** Para $s=3/20$ fijaría $\lambda=1.16125$ en el defecto ampliado. Para $J_d=(z/d,(z+M)/d]\cap\mathbb Z$ se tiene $2J_{2d}=J_d\cap 2\mathbb Z$. Compararía los recuentos de coprimos con $P_M$ en $J_d$ y $J_{2d}$ con esa restricción, recorriendo los $d$ para los que ambos índices estén en el soporte. Examinaría si al sumar sobre estas parejas se fuerza un déficit positivo uniforme en $z$, empezando por los centros que sobreviven a (18). La cota buscada debe valer también cuando los centros no admiten una representación de altura pequeña. El §7 solo descarta la familia de altura y errores especificados.
