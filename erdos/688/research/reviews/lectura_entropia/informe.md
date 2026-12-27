# B-292 · Revisión de la información que conserva un residuo

Codex, `lectura_entropia`, revisor independiente del [informe de `entropia_p`](../../packets/entropia_p/informe.md) y su [verificador](../../packets/entropia_p/verificar.py). Lote 167, 27 de diciembre de 2026 UTC. Base de reserva `aa5e229eb3a80de3216ef7a41a5bfba1030f3b05`, copia `7b94421edba4d378ae3673d38c1438de0be49f7d`, versiones 107/13/216.

**Dictamen favorable como prueba escrita de (1)–(22) en sus dominios.** Las dos precisiones principales atañen a la ley y al orden de las elecciones. En (17) se controla la proyección de la ley original incluso para un bloque elegido según la fila. Si el sorteo de módulo revela la fila, esa proyección puede diferir de la ley del dato condicionada al módulo sorteado. En (22) la fila ya está fijada cuando se pregunta por otra llegada. El peso de la posición de partida cuenta todos sus compañeros. La llegada se cobra una sola vez. No se ha probado que la probabilidad de esa llegada esté separada de cero.

| Afirmación | Veredicto y alcance |
|---|---|
| (1), (4) | Válidas uniformemente sobre subconjuntos, recalculando $s_A,w_A$. |
| (2), (3) | Válidas para $\sigma>0$ fijo y $v<1/2$. La equivalencia es entre existencias de sucesiones extremas. El coste es binario, una pregunta por primo. |
| (5)–(7) | Válidas para parejas ordenadas. Al invertir el sorteo desde $X$ se debe usar $D(D-1)$ y después elegir entre sus $D$ etiquetas. |
| (8)–(11) | Válidas con $\theta,C$ fijos, independencia condicional dada $p$ y la cota de átomos. (10) incluye orígenes sin compañero. |
| (12), (13) | Válidas. Se calcula cada solapamiento antes de promediar. Para $L=1$ la proyección en la fila es inyectiva. |
| (14)–(16) | Válidas para una ley de fila fijada antes de recorrer los módulos. El error absoluto medio en banda fija incluye $\lambda_r\log\lambda_r$. |
| (17)–(19) | Válidas en $1/e<u<v<3/8$. La cota aditiva de la prueba de (17) es uniforme en $p$. El reemplazo relativo por fila del anexo A se deja separado. |
| (20) | Válida para el mismo $r$ en todas las filas y las probabilidades $\pi_p$ originales. |
| (21), (22) | Válidas, incluidas las dos direcciones del criterio con algún $L$ fijo. El paso a $\limsup\varepsilon_n<1/e$ es condicional. |
| §§7.1–7.2, §8 | Ensayos válidos, con una única fila modificada en §7.2. Se reprodujeron las salidas. Las simulaciones no certifican los límites. |

## 1. Objetivo de la revisión y entradas

En $I=[1,n]\cap\mathbb Z$ hay una clase por primo $n^u<p\le n^v$, con $1/e<u<v<3/8$ fijos salvo la extensión explícita del §1 del autor. Llamo $I_p$ a la intersección de la clase con $I$ y $X_p$ a su indicadora. Escribo $E$ para la media en $I$, $D=\sum_p X_p$ para el grado, $U=1_{D>0}$, $g=D-U$, $w=Eg$, $Z=E[D(D-1)]$, $s=\sum_p1/p$, $\rho=n^{2v-1}+n^{-u}$. No supongo cobertura. Todos los logaritmos son naturales. El objetivo es descartar cualquier sucesión $n\to\infty$ con $w\to0$, lo que mejoraría $1/e$ en el #688.

Mi primer ensayo fue invertir el muestreo y comparar el peso real del suceso de ambigüedad con el de contar sitios múltiples uniformes. También busqué una elección de módulo que invalidara la mezcla con $\pi_p$. Un fallo de normalización o de uniformidad en las estimaciones habría obligado a aislar el primer paso inválido. El criterio de cierre fue reconstruir las dos equivalencias y el enlace con el corte, o dar un contraejemplo en el dominio declarado.

**Primos.** Para evitar una dependencia cuantitativa del teorema de los números primos detallo entradas suficientes. Si $\vartheta(y)=\sum_{p\le y}\log p$, dividir $\binom{2m}{m}$ por los primos de $(m,2m]$ y sumar por mitades da $\vartheta(y)\le y\log4+O(\log^2(2y))$. Se puede tomar $m=\lceil y/2\rceil$ y pagar a lo sumo un primo extra por etapa. A la inversa $\log\binom{2m}m\ge m\log4-\log(2m+1)$. Los primos hasta $\sqrt{2m}$ cuestan $O(\sqrt m\log m)$ porque cada potencia aporta a lo sumo una unidad de valoración, los demás hasta $2m/3$ cuestan a lo sumo $\vartheta(2m/3)$ y los de $(2m/3,m]$ no aportan para $m$ grande. Así $\#\{R<r\le2R\}\asymp R/\log R$ para primos $r$, también con $R$ real por redondeo. La suma de los recuentos en intervalos diádicos da $\pi(y)\ll y/\log y$.

En $\log(\lfloor y\rfloor!)$ sustituir los pisos por $y/p^j$ en las potencias $p^j\le y$ cuesta $O(y)$. Los términos con $j\ge2$ suman $O(y)$ por la convergencia de $\sum_{m\ge2}\log(m)/(m(m-1))$. Comparando con la integral de $\log t$ se obtiene $\sum_{p\le y}(\log p)/p=\log y+O(1)$. Por partes contra $1/\log t$, $s=\log(v/u)+O_u(1/\log n)$. Es la entrada elemental del [§1 de B-281](../../packets/tercero_recortado/informe.md). Para los bloques usados abajo $\log R\asymp\log n$.

## 2. La divergencia de una pregunta por primo

Cada clase tiene $n/p+O(1)$ sitios y la intersección de dos distintas, de módulos diferentes, tiene $n/(pq)+O(1)$. Al suprimir la diagonal el principal pierde $\sum p^{-2}\le n^{-u}s$. Esto da (1) para todas las subfamilias, pues $g^2+g=D(D-1)$ puntualmente.

Sea $Ef=1$, $f\ge0$, $E\Phi(f)=o(1)$ para $\Phi(t)=t\log t-t+1$ y $\|f-1\|_2\le\sigma+o(1)$. Se tiene $\Phi(t)-(\sqrt t-1)^2=2\sqrt t\,\Phi(\sqrt t)\ge0$ con las convenciones por continuidad. Cauchy da $\|f-1\|_1\le 2\sqrt{E\Phi(f)}$. Fijada cualquier elección de máximos de $pE(fX_p)$, pongo $h_p=pE(fX_p)-1$. Es no negativo por promedio en los residuos. En cualquier subfamilia $A$,
$$
 \sum_{p\in A} h_p/p
 = E[(f-1)D_A]+O(\rho)
 \le \|f-1\|_1+\|f-1\|_2\|g_A\|_2+O(\rho)
 \le \sigma s_A+o(1).
$$
El último error es uniforme aun para $s_A$ pequeño, usando $\|g_A\|_2\le s_A+O(\sqrt\rho)$. Esto rehace el argumento lineal del [§1 de B-266](../../packets/operador_filas/informe.md). La elección posterior $A=\{h_p>\sigma\}$ permite recortar los excesos en norma uno de pesos $1/p$.

Para $T=\sum h_p^2/p$, el segundo momento de $\sum h_p X_p$ es a lo sumo $(1+n^{v-1}+s+n^{2v-1})T$, usando Cauchy con $\sum p\le n^{2v}$ en el error de parejas. Como $E(f\sum h_pX_p)=T+\sum h_p/p$, resulta $T=O(1)$ y $h_p/(p-1)=O(p^{-1/2})$. La identidad exacta para la divergencia binaria por primo es
$$
 \frac1p\Phi(1+h_p)+\frac{p-1}p\Phi(1-h_p/(p-1)).
$$
El segundo sumando total cuesta $O(n^{-u}T)$. La suma del primero en $h_p>M\ge2$ cuesta $O(T\log M/M)$ y en $[0,M]$ es lícito recortar a $\sigma$ por (4) y la derivada acotada para $M>\sigma$. Tomar primero $n\to\infty$ y luego $M\to\infty$ da (2), es decir $B(f)\le s\Phi(1+\sigma)+o(1)$ al sumar las divergencias binarias. Sustituir en las mismas preguntas la referencia $1/p$ por $EX_p$ cuesta $O((2+h_p)/n)$ por primo al comparar ambos logaritmos. La suma es $o(1)$ por $\sum h_p\le\sqrt{T\sum p}$.

En igualdad asintótica, cada conjunto $h_p\le\sigma-\epsilon$ para $0<\epsilon<\sigma$ tiene masa recíproca $o(1)$ por el crecimiento estricto de $\Phi$ desde uno. Junto al recorte superior esto exige $\sum|h_p-\sigma|/p=o(1)$, luego $E[(f-1)g]=\sigma s+o(1)$. Al expandir,
$$
 0\le \|f-1-\sigma g/s\|_2^2+\sigma^2 w/s^2\le o(1).
$$
Vale para toda resolución de empates. Recíprocamente, con $w\to0$, $f=1+(\sigma/s)(g-w)$ es positiva eventualmente, $Ef=1$, $\|f-1\|_2^2=\sigma^2(Z-w-w^2)/s^2$ y $\|f-1\|_1\to0$. La cota en norma dos controla la cola de $\Phi(f)$ como arriba y en compactos basta la continuidad uniforme. En la clase dada $pE(gX_p)=s-1/p+O(n^{2v-1})$, por lo que todos los máximos satisfacen $h_p\ge\sigma-o(1)$. Así se alcanza (2). Ni la entropía de $f$ sola ni una aproximación cuadrática a la divergencia binaria establecen una separación estricta.

## 3. Sorteo, coste residual y solapamiento

Para (5) se cuentan $nZ$ ternas. Si pasa $p$ por $x$, hay $d(x)=D(x)-1$ opciones para el compañero. El total en esa fila es $K_p=(n/p)(s-1/p)+O(n^v)=M_p(s+O(\rho))$ con $M_p=n/p$. Así $\pi_p=K_p/(nZ)$ y $h^{(p)}(x)=1_{I_p}d(x)/K_p$. La ley de sitio $\mu(x)=D(x)g(x)/(nZ)$ es la mezcla de esas leyes. No se debe trasladar sin ajuste la ley proporcional a $D^2 1_{D\ge2}$ de [B-259](../../packets/espectro_farey/alcance.md).

**Inversión.** Desde $X\sim\mu$ se elige $P$ entre sus $D(X)$ aciertos uniformemente y, si hace falta, $Q$ entre los $d(X)$ restantes. Cada terna recupera peso $1/(nZ)$. Por tanto $H(P\mid X)=\mathbf E_\mu\log D$, $\mathbf E_\mu(1/D)=w/Z$ y
$$
 \mathbf E_\mu(1/d)=\frac{\sum_{D\ge2}D}{nZ}
 =\frac{nw+|\{D\ge2\}|}{nZ}\le2w/Z .
$$
Como $Z$ se mantiene separado de cero y $1/D$ es acotado en el soporte, de (6) se deduce $w\to0$ si y solo si $D(X)\to\infty$ en probabilidad. Jensen aplicado a $-\log(1/D)$ da solo una minoración de la media del logaritmo.

**Criba de (10).** Dados $p$ y las clases, $n^{v+\theta}\le R\le M_p$ con $0<\theta<1-2v$ fijo. El primo $r\in(R,2R]$ es independiente de $X$ dado $p$ y su probabilidad es $\le C\log n/R$ con $C$ fijo. Para cada $x\in I_p$ y $y\ne x$ de la misma proyección, $y=x+kpr$ con $0<|k|\le L_p=M_p/R\le n^{1-u-v-\theta}<n^u$ por $2u+v>1$. Para cada otro primo $q$ esto exige
$$
 r\equiv (a_q-x)(kp)^{-1}\pmod q
$$
si ha de acertar $q$ en $y$. La clase cero no contiene tales primos. Para cualquiera, con $Y=R/q\ge n^\theta$ y $z=\lfloor n^{\theta/8}\rfloor<q$, la cuenta por índices $j$ de $b+qj\in(R,2R]$ divisible por $l$ libre de factores $>z$ es $Y/l+O(1)$. Esta estimación se usa incluso para $l=[d,e]$ con $d,e\le z$.

En los libres de cuadrados hasta $z$, denoto por $\mathfrak m$ la función de Möbius, $G=\sum_l1/\varphi(l)$, $y_l=\mathfrak m(l)/(\varphi(l)G)$. La solución es $\lambda_d=d\sum_{d\mid l}\mathfrak m(l/d)y_l$. Por inversión $\sum_{l\mid d}\lambda_d/d=y_l$ al sumar en $d$, $\lambda_1=1$ y $|\lambda_d|\le d$. El cuadrado de $\sum_{d\mid b+qj}\lambda_d$ vale uno sobre los primos contados y es siempre no negativo. Al sumar, el coeficiente de $Y$ es $\sum_l\varphi(l)y_l^2=1/G$ por $\sum_{l\mid(d,e)}\varphi(l)=(d,e)$, con error $O((\sum|\lambda_d|)^2)=O(z^4)$. La parte armónica perdida por los múltiplos de cuadrados es a lo sumo la fracción $\sum_{j\ge2}j^{-2}<1$. Luego $G\gg\log z$ y $z^4\le n^{\theta/2}$, lo que prueba la mayoración $\ll_\theta R/(q\log n)$ sin presuponer distribución asintótica en estas progresiones.

Con $h=h^{(p)}$, $A=rh(x)$ y $B=r h_r(x\bmod r)$, se suma sobre ambos signos de $k$. El coste esperado por $k$ en compañeros es $O(s)$, aun al ignorar la condición de borde para mayorar la congruencia. El factor $r/K_p$ es $\le2R/K_p$, luego $\mathbf E_r(B-A)\ll R L_p s/K_p\ll1$. La prueba es puntual también en $x$ con $h(x)=0$.

**De (10) a (8), (9), (11)–(13).** Bajo $h$, $B\ge A>0$. Para $t\ge1$, la desviación positiva en (8) implica $B-A>e^t-1$ y se aplica Markov. La negativa requiere $A<1$ y $B<e^{-t}$. Para $r$ fijo hay a lo sumo $r$ residuos con masa individual menor que $e^{-t}/r$. Para $t<1$ basta la cota trivial. La integral de la cola da un error absoluto medio acotado. Al fijar $r$, se tiene
$$
 {\rm KL}(h_r\|u_r)=\mathbf E_h\log B,\qquad
 H(X\mid P=p,r,Y_r)=\mathbf E_h\log(B/A)
$$
donde en la segunda expresión se lee el valor para ese módulo y luego se promedia si $r$ es aleatorio. La probabilidad posterior del sitio sorteado es $A/B$ porque el sorteo es condicionalmente independiente. Usar $\log^+ A-\log A=\log^+(1/A)$ y $A\asymp d/L_p$ da (9). Para el coste que debe tender a cero hay que conservar $B-A$ y usar Jensen en $r$ con $x$ fijo en $\log(1+(B-A)/A)$, lo que da (11).

El solapamiento con $u_r$ es $\mathbf E_h\min(1,1/B)$. La cota superior resulta de $B\ge A$. Para la inferior, a $x$ fijo, con probabilidad al menos $1/2$ se tiene $B\le A+O(1)$ por (10). Se obtiene (12) en los dos sentidos. Con $R_p=M_p/L$ y $1\le L\le n^{1-2v-\theta}$, la media de $\min(1,L/d)$ bajo $\mu$ es exactamente $E[D\min(g,L)]/Z$, entre $w/Z$ y $2Lw/Z$. Esto da (13). Si $L=1$, los índices de dos sitios de la fila difieren en menos que $r$ y $r$ es coprimo con el paso $p$.

## 4. Entropía en una banda de módulos

En (14), $v+\theta\le a<b\le1-u$ son fijos y $h$ es una probabilidad arbitraria en $I_p$, elegida una vez para todos los $n^a<r\le n^b$ del tamaño $n$. El módulo puede superar $M_p$. Con $\lambda_r=\sum_{r h(x)\le1}h(x)$ se quiere que
$$
 \sum_{n^a<r\le n^b}\frac1r\left|
 {\rm KL}(h_r\|u_r)-\sum_{x:h(x)>0}h(x)\log^+(r h(x))-\lambda_r\log\lambda_r\right|\to0
$$
uniformemente en $h,p$, tomando solo primos $r$ y $0\log0=0$.

Para (15), al escribir la progresión con índices $0,\ldots,m-1$, la traslación multiplica cada transformada por una fase y el paso permuta los numeradores no nulos. Parseval discreto da en cada primo la suma de $|F(j/r)|^2$ con $1\le j<r$ para el polinomio trigonométrico de los pesos. La distancia circular entre dos fracciones es al menos $1/(4R^2)$. En los intervalos disjuntos de esa longitud alrededor de ellas se acota el valor central por la media más la variación. El total es a lo sumo
$$
 4R^2\|F\|_2^2+2\|F\|_2\|F'\|_2
 \le (4R^2+4\pi m)\sum |b_x|^2
$$
con norma en el círculo. Esto admite paso uno y pesos complejos. En filas $M_p+1=o(R^2)$ porque $2v+u>1$. Dos índices diferentes no pueden coincidir para dos primos del bloque. Multiplicar la probabilidad $O(\log n/R)$ de cada colisión por $2R$ y sumar los pesos da (16) para $x$ en la fila y $c$ fijada antes de sortear $r$. Incluso para $x\in I$ fuera de la fila bastan dos divisores posibles de $y-x$ por $R^3>n$.

Pongo $\ell=\log n$, $\delta=\ell^{-8}$ y separo en cada bloque completo $(R,2R]$ las masas pequeñas $h(x)\le\delta/R$, grandes $h(x)\ge1/(\delta R)$ y las restantes. Denoto por $\lambda$ y $m_0$ las masas pequeña e intermedia. Para una parte $c$ sea $J_r(c)=\sum_z c_r(z)\log(r c_r(z))$.

1. En la pequeña, (15) y $\sum c^2\le\delta\lambda/R$ dan $\mathbf E_r r\sum_z(c_r-\lambda/r)^2\ll\ell\delta\lambda$. Si $\lambda>0$, $J_r(c)-\lambda\log\lambda=\lambda\,{\rm KL}(c_r/\lambda\|u_r)$ está entre cero y el mismo cuadrado dividido por $\lambda$, antes de promediar. Para $\lambda=0$ la diferencia es nula.
2. En la grande, el coste adicional sobre la suma individual es $\sum_x c(x)\log(c_r(x\bmod r)/c(x))$ sobre el soporte. Es no negativo y su media es $O(\delta\ell)$ por $\log(1+t)\le t$, (16) y $r c(x)\ge1/\delta$. En la intermedia, $J_r(c)\ge m_0\log m_0$ y por Jensen en $r$ su media es $\le m_0\log(2/\delta+O(\ell))$. Al tomar valor absoluto se puede añadir a esta cota $2|m_0\log m_0|$ para cubrir la parte negativa. La suma individual con $\log^+$ cuesta $\le m_0\log(2/\delta)$.
3. La identidad exacta es $J_r(h)=\sum J_r(c)+H(\mathrm{parte}\mid Y_r)$ con signo positivo. Se predice grande al detectar algún sitio grande en el residuo y pequeña en otro caso. Los $\le\delta R$ sitios grandes cuestan $O(\delta\ell)$ en probabilidad media de falsa alarma sobre la parte pequeña. El error medio queda acotado por $m_0+O(\delta\ell)$. Codificar si se erró y, entonces, entre las otras dos partes cuesta $\le H_2(e)+e\log2$ para error $e$. Además $|\lambda_r-\lambda|\le m_0$, pues el umbral $1/r$ cae entre los dos cortes.
4. Cada sitio de masa positiva es intermedio en $O(1+\log(1/\delta))$ bloques. Por tanto $\sum_{\rm bloques}m_0=O(\log\ell)$. Pasar de una media uniforme a la suma con peso $1/r$ cuesta $O(1/\ell)$ por bloque para errores no negativos, incluso completando el último. Hay $O(\ell)$ bloques. Así hasta el coste con $m_0\log\ell$ es $o(1)$ al sumar. La concavidad de la entropía binaria y la continuidad uniforme de $t\log t$ controlan los otros costes tras promediar. Esto prueba (14), con el valor absoluto antes de la suma en $r$ y por ello también sobre cualquier subconjunto con los mismos pesos.

Un átomo de masa $1/2$ y el resto uniforme en los otros sitios da $\lambda_r=1/2$ en toda banda fija con $b<1-v$ para $n$ grande. Eliminar la corrección dejaría un error medio ponderado de límite $(\log2)\log(b/a)/2>0$. Es una ley de fila arbitraria.

## 5. Qué referencia se puede sustituir

**Recorte (18)–(19).** En la prueba finita de [B-253, (1)](../../packets/copias_filas/informe.md), para $s_0$ primos en $(P_0,2P_0]$, $P_0\ge2$ real y $n<P_0^3$, con $K=\lceil n/P_0^2\rceil$ y grado $d_0$, se tiene
$$
 \sum_I d_0(d_0-1)\min((d_0-2)_+,2K)\le24s_0^2\sqrt{s_0K}.
$$
Revisé el uso de la unicidad de la marca por tercer primo, las $K$ copias con índice $t-j$ y la elección de una sola copia por producto en el recuento final. Los bloques de factores trasladados se exigen a los factores no verticales del máximo común divisor, conforme al [dictamen previo](../lectura_copias/informe.md). La condición $s_0\le K^2$ de la variante sin mínimo no es necesaria aquí.

En los bloques descendentes de la banda $P_0\ge n^u/2$, luego $n<P_0^3$ para $n$ grande, y $K\ge n^{1-2v}$. Desde grado cuatro el sumando anterior domina $3d_0^2\min(d_0,H)/8$ para $H\le n^{1-2v}$. Los demás grados cuestan $O(1)$ en media. Con $s_0\le2P_0$ y $K\le2n/P_0^2$ resulta
$$
 E[d_0^2\min(d_0,H)]\ll 1+P_0^{3/2}/\sqrt n .
$$
Vale para el último bloque cortado. La razón $F(t)/t$ con $F(t)=(t^2\min(t,H))^{1/3}$ decrece débilmente, por lo que $F(x+y)\le F(x)+F(y)$. Minkowski en $L^3$ da $\|F(D)\|_3\ll\log n+n^{\beta/3}$ por suma geométrica, $\beta=(3v-1)/2>0$. El cubo es $O(n^\beta)$. Para $H=n^{1/7}$, $\mathbf E_\mu\min(D,H)\ll n^\beta$. Markov con umbral $C_0 n^\beta<H$ y $C_0$ fijo grande conserva masa al menos $1/2$ debajo de ese umbral. Por (6), $w\gg n^{-\beta}$.

**Proyección de la ley original.** Escribo $c=\mu1_{D\le H}$, $\lambda=\sum c$, $\tau=1-\lambda$. Así $\tau\ll n^\beta/H$ y $\sum c(x)^2\ll H n^{\beta-1}$ por $D^4\le H D^3$ en el recorte. Para
$$
 V_r=r\sum_z(c_r(z)-\lambda/r)^2
$$
la cota de átomos en el sorteo y (15) con paso uno y $m=n$ dan
$$
 \mathbf E_r V_r\ll \ell(1/R+R/n)Hn^\beta,\qquad
 \mathbf E_r\|\mu_r-u_r\|_{\rm TV}\le\tau+\tfrac12\sqrt{\mathbf E_r V_r}.
$$
Esto admite $n^{v+\theta}\le R\le n^{1-u}$, aun multiplicando extremos por constantes. Con $H=n^{1/7}$, $\beta<1/16$, $u>1/e$, los exponentes de ahorro, antes de logaritmos, son al menos $1/7-1/16$ y $(1/e-1/7-1/16)/2$, ambos mayores que $0{,}080$. Se obtiene $O(n^{-0{,}078})$ uniformemente, de modo que (17) se sigue con holgura y su error es $o(w)$. La sustitución en (13) usa que el solapamiento cambia a lo sumo la distancia en variación total.

**Precisión para la línea 201.** De una media en $p$ sola no se obtiene una comparación relativa para cada fila. La estimación de bloque sí da un error **aditivo** uniforme por cada $p$ antes de esa media, aunque $R$ y la ley se escojan según $p$. El anexo A prueba además un resultado relativo por fila usando otro recorte.

**Información mutua (20).** Para el mismo módulo fijo $r$ en todas las filas, $\mu_r=\sum_p\pi_p h^{(p)}_r$. Separar el logaritmo en el cociente por $\mu_r$ y el de $\mu_r/u_r$ da $\sum_p\pi_p{\rm KL}(h^{(p)}_r\|u_r)=I_r+{\rm KL}(\mu_r\|u_r)$. En la última divergencia se omite para mayorar la parte negativa. La derivada de $t\log t$ en $[1,r]$ da la cota $(1+\log r)\|\mu_r-u_r\|_{\rm TV}$. El error al sumar en bloques es $o(1)$ por el control precedente. Aplicar (14) por fila y promediar prueba (20).

Si $r$ se sorteó con ley $\nu_p$, la posterior de $P$ dado ese módulo es proporcional a $\pi_p\nu_p(r)$, cuando el denominador es positivo. La ley del dato se obtiene mezclando con esos nuevos pesos. El ensayo del §8 distingue esta ley de $\mu_r$. La afirmación uniforme del anexo conserva $\mu_r$ como referencia externa.

## 6. Adivinar el sitio y contar los éxitos de (22)

Para $L$ en el rango de (13), las clases son conocidas por el decodificador y $R_p=M_p/L$. Con $p,r$ fijos agrupo los sitios con $d>0$ en conjuntos $C_z$ de igual residuo y pongo $k_z=\sum_{x\in C_z}d(x)$. El error mínimo, la ambigüedad y dos sumas que la mayoran tienen los siguientes numeradores, con denominador común $K_p$ y omitiendo los grupos vacíos,
$$
 \sum_z(k_z-\max_{x\in C_z}d(x))
 \ \le\ \sum_{|C_z|\ge2} k_z
 \ \le\ \sum_z(|C_z|-1)k_z
 \ \le\ \sum_z\left(k_z^2-\sum_{x\in C_z}d(x)^2\right).
$$
El tercero cuenta todos los sitios alternativos, cada vez con el peso del origen. El cuarto pesa también la llegada. El segundo es exactamente el que da (22) tras mezclar. Si se comienza por $x$, hay que elegir $p$ entre sus aciertos antes de ver $r$. Cada origen y etiqueta tiene peso $d(x)/(nZ)$.

Por (11) y la fórmula de $\mathbf E_\mu(1/d)$, $H_L\ll Lw$. En cada posterior de máximo $a$, la entropía es al menos $-\log a\ge1-a$. Para $J_L$ se intercambian origen y llegada en el tercer numerador. Por cada posible llegada $y$ de grado al menos dos se paga en media
$$
 \mathbf E_{r\mid p}\sum_{x\ne y,\ x\equiv y\ (r)} h^{(p)}(x)
 =\mathbf E_{r\mid p}\frac{B_{p,r}(y)-A_{p,r}(y)}{r}
 \ll 1/R_p
$$
por (10). Si $m_p$ es el número de sitios de la fila con $d>0$, entonces $\sum_p m_p\le2nw$ y $\pi_p/R_p\ll L/n$. Así $J_L\ll Lw$. Para la cota inferior del error se dejan sin acertar al menos $(m_p-r)_+$ sitios, de peso individual $\ge1/K_p$. Usar $\pi_p/K_p=1/(nZ)$, $\sum m_p\ge nw$ y $\sum_p2M_p/L=2ns/L$ da la parte restante de (21). En conjunto
$$
 (w-2s/L)/Z\le e_L\le J_L\ll Lw,\qquad e_L\le H_L\ll Lw.
$$

Todo candidato alternativo es $y=x+kpr$ con $0<|k|\le L<n^u$, pues los pasos $p,r$ son coprimos. Ningún $q\ne p$ que acertó en $x$ divide $kpr$. Esto excluye repetirlo en $y$. Antes de consultar el grado hay entre $\lfloor n/(pr)\rfloor\ge L/2-1$ y $L+1$ posiciones en la clase simultánea. Si $w\to0$, toda sucesión admisible con $Lw\to0$ da $H_L,J_L,e_L\to0$. Se puede tomar $L\to\infty$, por ejemplo el mínimo de $w^{-1/2}$ y $n^{(1-2v-\theta)/2}$ para $n$ grande.

**Cuantificadores y corte.** Si para todas las elecciones y todo $n$ grande se tiene $w\ge\eta>0$, basta fijar $L$ con $2s/L\le\eta/2$ eventualmente para obtener una constante inferior en las tres cantidades. Recíprocamente, para un $L$ fijo, una cota positiva uniforme en cualquiera de ellas basta por (21), incluso si en cada elección se usa una ley admisible distinta con las mismas constantes. La exclusión de sucesiones extremas de (2) para algún $\sigma>0$ fijo también da ese margen, por contradicción en una subsucesión. Con $c=\exp(-1-\eta/2)$ se mantiene toda la franja. El total de incidencias es $\le(1+\eta/2+o(1))n$ por la suma de recíprocos y $\pi(n)=o(n)$. El exceso solo crece al añadir clases. Quedan al menos $(\eta/2-o(1))n$ huecos. Por monotonía $\limsup\varepsilon_n\le c<1/e$. La cota es condicional. Aquí $w\le Z/2$ y $\log(3e/8)<0{,}02$, de modo que aun el máximo de esta pérdida no bastaría por sí solo para el corte $0{,}36$.

## 7. Ensayos de falsación del autor

**Clase única y cuerpo finito.** Con clases cero el producto de tres primos distintos excede $n$ y no divide ningún sitio de $I$. Se tiene $w=Z/2$. La ley uniforme en una fila cuesta $\log(n/|I_p|)=\log p+o(1)$. Para la perturbación centrada de §7.1, $t_n\sim\sigma\sqrt p$, el mínimo de la densidad es $1-O(p^{-1/2})$, su distancia a uno en norma uno tiende a cero y la norma dos del contraste es $\sigma$. El pico $h_p\sim\sigma\sqrt p$ aporta $O((\log p)/\sqrt p)$ en divergencia binaria y $\sigma^2+o(1)$ en el cuadrado ponderado. Para $q\ne p$ la cuenta de cada intersección da $h_q\ll(1+\sqrt p)q/n$, con suma de cuadrados ponderados $O(n^{3v-2})$.

En la [versión afín de campoTernas](../../../concentracion/ronda8/campoTernas.md), al sustituir $u=U+tV+t^2W$ se anula $W\cdot AW$ por alternancia. Los dos residuos que definen $H$ se anulan conjuntamente con probabilidad $q^{-2}$. En cada etiqueta, fijados los parámetros libres distintos de $Z$, queda exactamente un valor de $Z$ de los $q$ posibles. Así la densidad de §7.1 tiene media uno, varianza $\sigma^2(1-q^{-2})$ y entropía $O_\sigma(\log q/q)$ al separar $H$ y su complemento. En cada etiqueta de masa $q^{-7}$ el factor de cambio es $1+\sigma(1-1/q)$. La identidad binaria del §2 y las $(q-1)q^6$ etiquetas dan $\Phi(1+\sigma)+o(1)$, o $c\Phi(1+\sigma)+o(1)$ reteniendo una fracción tendente a $c$. La construcción ilustra preguntas binarias en ese espacio.

**Fila artificial.** Para $0<\xi<3u-1$ y $B$ producto de los primos $\le\log\log n$, se tiene $B=n^{o(1)}\to\infty$ y $\varphi(B)/B\to0$ por el producto armónico. En cada bloque de $m_0\asymp M_p n^{-\xi}$ índices, los múltiplos de $B$ ocupan $c_0=m_0/B+O(1)$ lugares y los coprimos $a_0\le m_0\varphi(B)/B+O(B)=o(m_0)$. Ambos conjuntos son disjuntos eventualmente. Se tiene $n^v=o(m_0)$ por $2v+\xi<1$. Cada compañero acierta inicialmente $m_0/q+O(1)$ veces por bloque. Por tanto se reparten $k_0=(s+o(1))m_0$ usos, con a lo sumo $K=\lceil M_p/n^u\rceil+2$ por etiqueta en toda la fila.

El coste de reserva $F=100K^2B^2$ satisface $F/m_0\ll n^{1-3u+\xi}B^2=o(1)$. Una vez cubiertos los coprimos con un uso cada uno, el tamaño por múltiplo es $b_0=\lfloor(k_0-a_0-F)/c_0\rfloor\sim sB$ y está entre uno y $2B$ eventualmente. Al colocar una nueva etiqueta, las ya escogidas prohíben a lo sumo $2B(1+2BK)K<F$ usos, contando todas sus parejas anteriores, incluso en otros bloques. Antes del último puesto quedan más de $F$ usos. Al final quedan menos de $F+c_0=o(m_0)$ y hay suficientes índices vacíos para repartirlos de uno en uno. Así se conservan los recuentos por etiqueta y bloque, y no se repite ninguna pareja de compañeros. El soporte ocupa $o(m_0)$, con una fracción $1-o(1)$ de los **usos** en los múltiplos.

Pongo $m=|I_p|=M_p+O(1)$. Para cada primo $M_p/5<r\le2M_p/5$, los índices dan los mismos empates de residuo que los sitios porque $r\ne p$. Desde un múltiplo $i$ al menos uno de $i\pm r$ está dentro, y es coprimo con $B$. Dos múltiplos distintos no empatan porque $Br>m-1$. Así la ambigüedad tiende a uno uniformemente en esos primos, pero privilegiar el múltiplo único da error $o(1)$ y entropía $o(1)$ por el número acotado de candidatos. Con progresiones auténticas los usos en los múltiplos serían a lo sumo $\sum_{q\ne p}(M_p/(qB)+O(1))=o(M_p)$. El ensayo cambia las posiciones de los compañeros en una sola fila. La concentración modificada en los múltiplos de $B$ es imposible en una fila aritmética con las clases originales.

## 8. Reproducción, ensayo independiente y relevo

Al inicio `HEAD` y la referencia local `main` coincidían, sin remoto y con árbol limpio. Entre la reserva y la copia solo varió el registro de coordinación. Cotejé los ocho SHA-256 de la [ficha B-292](../../../docs/research/priority-state.json), los dos del relevo de producción y la reserva de revisión. La clave es `392c5aa300e999fd97f777c0e7d170e0f0c0d5de46308860d53db592f3a551d8`. En el cotejo con `main` en `fb396fbd54ae66382b35e933dddb0412941fee78`, versiones 107/13/218, coincidían la ficha, la reserva, el relevo y las fuentes de B-292.

Leí íntegramente el paquete, las fuentes de la ficha y la prueba de B-253 (1). De los demás antecedentes vinculados consulté las partes pertinentes, en particular §1 de B-266 y §§1–3 del dictamen de B-253. La consulta del diario y de los intentos fue parcial. Los resultados sobre sumas de B-266 y los de B-259, B-273 y B-277 son contexto. No se presupone la validez de otra investigación pendiente. El primer apartado de B-294 en la referencia local se consultó solo para distinguir su continuación del ensayo de este informe. No se revisa aquí B-294. No ejecuté Lean.

Huellas SHA-256 de la copia, del material revisado y de los antecedentes matemáticos directos.

~~~text
0814d3303a5d927b89b153c6280c9081c042fe674fcbd67b5ecc16ff85e3b9fb  docs/research/priority-state.json
bb12bf634b0bbd592351d5f340e7a928edf2c5b0a84b61e1884edf5a7b802b78  research/packets/entropia_p/informe.md
c56bd96953314556d0cefb8b714ebcbb29d8b6f0ab35b14de4ee885c51c621d0  research/packets/entropia_p/verificar.py
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334  research/reviews/lectura_copias/informe.md
f1154041c9fb0fe99ef83c8008ada28a1f07c9f5c26b39122228544ef7a89121  research/packets/operador_filas/informe.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
4bb189e5ffb3b6ef13b3f9c35a0852c2c0d1b18eb7cd2f9c3c74f77c8b76733a  research/packets/tercero_recortado/informe.md
14e11a189b6ff1ed6b2370ee35438d41cf1331ee6bade91726ccb35bcb94ab20  research/reviews/lectura_entropia/control.py
~~~

Con Python 3.12.14 ejecuté las cuatro variantes de cada programa desde la raíz de la copia. Para los siete `verificar.py` de `research/packets/` usé los nombres `entropia_p`, `operador_filas`, `cuadrado_uniforme`, `espectro_farey`, `copias_filas`, `energia_breve` y `tercero_recortado`. Los 28 procesos dieron códigos 0 y 10 según el signo, con `CONTROL_OK` y `VIOLATION:` respectivamente, salida idéntica con `-O` y sin ella y sin diagnósticos por error estándar. Apliqué `RLIMIT_AS` de 2 000 000 000 bytes y límite de diez segundos por proceso, ocho para [mi control](control.py). En ese control las cuatro ejecuciones duraron menos de dos segundos cada una y dieron también 0 y 10.

~~~sh
python3 research/reviews/lectura_entropia/control.py
python3 -O research/reviews/lectura_entropia/control.py
python3 research/reviews/lectura_entropia/control.py --self-test
python3 -O research/reviews/lectura_entropia/control.py --self-test
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_entropia/informe.md
git diff --no-index --check /dev/null research/reviews/lectura_entropia/control.py
python3 tools/check_public.py
~~~

**Salidas del autor y del revisor**, en ese orden.

~~~text
CONTROL_OK canales (936, 37, 3336) fila (140, 840, 117, 65520, 3710)
VIOLATION: muestreo de parejas 120 240
CONTROL_OK (955, 1942, 963) (874, 182, 40299, (26, 51, 59, 66, 333, 48, 328)) (12, 379, 1009, 240) (135, 810, 71)
VIOLATION: ley de X en la fila 379 1201 6/41 != 17/111
~~~

El verificador del autor calcula en cada cubo de residuo la entropía condicional con $\sum_x d(x)\log(k_z/d(x))$ y reconstruye la mezcla con el coste de las partes. La división entera del segundo solapamiento es exacta porque $\sum_{x\in C_z}d(x)=k_z$. Los 37 casos de desigualdades estrictas prueban los dos primeros signos de la cadena del §6. Los 65 520 y 3 710 de la fila artificial cuentan usos del núcleo con otra posición ocupada a distancia de un módulo. No se comparan como probabilidades.

**Ensayo independiente.** Tomé $n=10^7$, $(u,v,\theta)=(184,187,25)/500$, con toda la franja, y $L=23$. Los primos son $379,383,389,397,401,409$, sus clases $1,1,1,218,45,334$ respectivamente. Se verifican con potencias enteras los extremos y el rango de $L$. El conteo directo contrasta con recorrer las progresiones de paso producto. Hay 955 sitios con compañero, $nZ=1942$ y $nw=963$. Para las 874 combinaciones de fila y módulo admisible factorizo las diferencias de índices y comparo las llegadas con la partición de la fila en residuos. Se dan las tres desigualdades estrictas del §6 en 182 casos. El total 40 299 suma numeradores de ambigüedad, sin normalización de las filas.

En $p=379$, $r=1201$ los sitios $1,455180,910359$ comparten el residuo uno y llevan respectivamente $2,2,1$ compañeros. En toda esa fila se cuentan $26<51<59<66$ con denominador 333 para el error óptimo, la ambigüedad, el número de alternativas y el coste ponderando también cada llegada. El mutante mantiene una probabilidad normalizada pero sortea entre los 328 sitios múltiples de la fila de manera uniforme. Da $48/328=6/41$ en vez de $51/333=17/111$.

En el bloque común $(1000,2000]$ se resuelve por sustitución descendente la criba para $q=379$ y $z=17$ de ensayo, con doce índices y $G=1009/240$. Se comprueban todas las clases, incluido cero. Para los 135 módulos se verifica la cadena de (20) exponenciando con factor entero $nZ$ y comparando productos de enteros. Si solo la primera fila usa los primos hasta 1500 y las demás solo los mayores, en los 71 módulos inferiores la ley del dato condicionada al módulo es la de esa fila. Difiere de la proyección original en los 71 casos, y la información sobre $P$ que añade el residuo dado cada uno de esos módulos es cero. En el experimento original del mismo módulo es positiva.

Para el anexo A se prueban las desigualdades de los mínimos en 8 820 ternas de enteros y las cotas por Cauchy, Jensen y el soporte en 810 combinaciones de fila y módulo. Se prueba el coste cuadrático del núcleo y de la cola con corte de grado dos, que fuerza cola no vacía. Los cortes de la criba y de este ensayo se eligen para activar los términos finitos. Los controles no prueban los errores asintóticos. Las comparaciones de espacios terminaron sin diagnóstico, con código 1 por diferencia de contenido frente a `/dev/null`. El control de ficheros públicos dio `2648 archivos, 482 módulos, 279 lemas y objetivos, 153 investigaciones y 4 reservas. Control local OK.`

**Primer paso siguiente.** Mantener el sorteo de $p$ antes de observar $r$. Para $L$ fijo, separar en la última suma del §6 las llegadas a sitios de grado acotado y de grado grande. Si para algún $T$ fijo se retuviera una masa normalizada positiva con $1\le d(y)\le T$, cada origen contaría a lo sumo $T\lceil L\rceil$ en esas llegadas y se obtendría la minoración de (22). Un límite inferior sin ese recorte no basta. Esa retención está abierta. Controlar la proyección de la ley global en el anexo no la establece.

## Anexo A del revisor · Sustitución relativa y divergencia en cada fila

Propuesta adicional, separada del dictamen de B-292 y pendiente de su propia revisión. En todo el rango de (7) la sustitución en (12) admite un error relativo decreciente **para cada fila**, incluso con $L_p$ variable. Se puede hacer la sustitución en la divergencia de (9) con error absoluto decreciente. Con $h=h^{(p)}$, $\omega=\mathbf E_{r\mid p}{\rm ov}(h_r,u_r)$, $\delta_*=(3-8v)/4>0$ y $\ell=\log n$, obtengo
$$
 \begin{aligned}
 \mathbf E_{r\mid p}|{\rm ov}(h_r,\mu_r)-{\rm ov}(h_r,u_r)|
      &\ll \omega\sqrt{\ell}\, n^{-\delta_*},\\
 \mathbf E_{r\mid p}|{\rm KL}(h_r\|\mu_r)-{\rm KL}(h_r\|u_r)|
      &\ll \ell^{3/2} n^{-\delta_*}.
 \end{aligned} \tag{A1}
$$
El módulo y la fila se eligen como en (7), con las clases fijadas. Siempre proyecto la ley original $\mu$ por el módulo dado. No extiendo estas cotas a $R>M_p$ ni atribuyo a la referencia una interpretación condicional cuando la elección de módulo depende de $p$.

**Prueba.** Sean $M=M_p$ y $N=|\mathcal P|$. En este anexo $Q$ denota el momento
$$
 Q=\mathbf E_r r\sum_z h_r(z)^2=\mathbf E_{r,X\mid p} B_{p,r}(X).
$$
Por $3u>1$ dos compañeros distintos de $p$ no se vuelven a encontrar en su fila. Así $\sum_{I_p}d(d-1)\le(N-1)(N-2)$. Usar (10) para la parte sin diagonal y $K_p\asymp M$ para la diagonal da
$$
 Q\ll 1+\frac{R(K_p+N^2)}{K_p^2}\ll \frac{n^{2v}}M ,
 \qquad
 \omega\ge\mathbf E\frac1{1+B_{p,r}(X)}\ge\frac1{1+Q}.
$$
Aquí $R\le M$, $M\le n^{1-u}=o(n^{2v})$, $Q\ge1$ por Cauchy. La segunda desigualdad de la derecha usa convexidad. Así se dispone de una escala inferior para el solapamiento medio sin sustituir el momento de una fila por el de todas.

En el §5 se puede tomar $H=n^{v/2}$ porque $v/2\le1-2v$. Mantengo $c,\lambda,\tau,V_r$ con ese nuevo umbral. Ahora $1/R+R/n\le 2/p$ y $\beta+v/2=2v-1/2$. Se sigue
$$
 \tau\ll n^{v-1/2},\qquad \mathbf E_r V_r\ll \ell n^{2v-1/2}/p,
 \qquad Q(\tau+\mathbf E_r V_r)\ll \ell n^{4v-3/2}.
 \tag{A2}
$$
El último paso usa $M=n/p$ antes de acotar $p\le n^v$.

Para $a,b\ge0$ y $u_0>0$,
$$
 |\min(a,b)-\min(a,u_0)|\le \min(a/u_0,1)|b-u_0|.
$$
Si $a\ge u_0$ basta la propiedad de Lipschitz. Si $a<u_0$, solo queda $b<a$ y entonces $a-b\le a(1-b/u_0)$. Aplíquese con $a=h_r(z)$, $b=\mu_r(z)$ y $u_0=1/r$. Para $t_z=\min(rh_r(z),1)$ se tiene $\sum_z t_z^2/r\le{\rm ov}(h_r,u_r)$. La parte centrada del núcleo cuesta por Cauchy a lo sumo $\sqrt{{\rm ov}(h_r,u_r)V_r}$, y la cola centrada a lo sumo $2\tau$. Tras promediar y dividir por $\omega$, el coste relativo es
$$
 \le \sqrt{\mathbf E_r V_r/\omega}+2\tau/\omega
 \ll \sqrt{Q\mathbf E_r V_r}+Q\tau.
$$
Por (A2) y $4v-3/2=-2\delta_*$ esto prueba la primera línea de (A1).

Para la otra línea conviene medir el error con denominador $\mu_r(z)+1/r$. Si $b_r=\mu_r-c_r$, entonces $0\le b_r\le\mu_r$ y $\sum b_r=\tau$. Se tiene
$$
 T_r=\sum_z\frac{(\mu_r(z)-1/r)^2}{\mu_r(z)+1/r}
 \le 2V_r+2\sum_z |b_r(z)-\tau/r|
 \le 2V_r+4\tau
$$
al separar ambos términos centrados, pues $|b_r(z)-\tau/r|\le\mu_r(z)+1/r$. En el soporte de $h_r$ hay al menos una terna, luego $1/(nZ)\le\mu_r(z)\le1$. Para $t=r\mu_r(z)$ en ese soporte,
$$
 |\log t|\ll \ell\,\frac{|t-1|}{\sqrt{1+t}} .
$$
En $[1/2,2]$ sirve la derivada. Fuera de ese intervalo el cociente de la derecha está separado de cero y $|\log t|=O(\ell)$ porque $Z\asymp1$ y $r\le2n$. Al restar las divergencias, tomar valores absolutos y aplicar Cauchy a la vez en $r,z$ se obtiene
$$
 \mathbf E_r\sum_{z:h_r(z)>0}h_r(z)|\log(r\mu_r(z))|
 \ll \ell\sqrt{Q\,\mathbf E_r T_r}
 \ll \ell^{3/2}n^{-\delta_*}.
$$
Esto prueba (A1). El ahorro requiere la relación entre $p$ y $M_p$ en la elección del bloque. Ni (A1) ni la aproximación aditiva global en (17) fuerzan que dos sitios de una fila compartan el dato con probabilidad separada de cero.
