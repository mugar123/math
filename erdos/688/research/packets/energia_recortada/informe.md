# B-328 · Qué parte de la energía puede cobrar una clase por primo

Codex, producción `energia_recortada`, lote 217, 27 de diciembre de 2026 UTC. Prueba escrita de autor. La [ficha](../../../docs/research/priority-state.json) pregunta por la cota uniforme en (24)–(25) de [B-325, §8](../consistencia_local/informe.md), permitiendo cambiar las bandas y el recorte.

## Resultado

* La contribución **con signo** de las parejas que comparten etiquetas es despreciable incluso en dos bandas arbitrariamente próximas a $1/e$ por arriba (§1). Para el muestreo de dos aciertos exactos, (5) cuantifica la energía que añade la muestra a cualquier asignación.
* En la escala de $\asymp n^{0.36795}$ sitios de parejas, **todas** las asignaciones de la muestra tienen la misma energía de primer orden a masa dada, aun con recorte a grado dos. Crece como $n^{0.36795}/\log n$ (§4). Puede ocurrir con coste acotado al cobrar una sola clase por primo (§5).
* Para un margen fijo basta acotar (12). Es un test de fases con a lo sumo $n^{0.052025}$ etiquetas, restos pequeños **distintos**, y frecuencias sin repeticiones en los tres índices $p,q,r$. La separación en $q,r$ se fuerza por traslación y borrado de una fracción evanescente de parejas. Se permite retirar en cada clase los mayores $O(n^{0.36795}/p+\log n)$ sitios antes de medir el coste. Sin retirar siquiera el mayor, el test falla incluso con los tres filtros de frecuencias.

No obtengo la cota de (12), ni decido si $V(f_*)=O(1)$ en las familias completas. La cota general sigue en $1/e$. La falsación concierne al uso de la varianza completa tras reducir la muestra y al uso del máximo sin retirar los centros.

## 1. Recuperar las etiquetas compartidas

Sea $I=\{1,\ldots,n\}$, $E$ la media en $I$, $e(t)=\exp(2\pi i t)$, $e_m(t)=e(t/m)$. Tomo los primos
$$
 R=(n^u,n^v],\quad Q=(n^a,n^b],\qquad
 (u,v,a,b)=(0.3679,0.36795,0.368,0.36805),\quad L=n^v.
$$
Se tiene $1/e<u$ por la serie de la exponencial hasta $1/8!$. Cada primo tiene una clase arbitraria de indicador $X_p$. Para una familia $A$ pongo $d_A=\sum_{p\in A} X_p$, $s_A=\sum_{p\in A}1/p$, y $w=E(d_R+d_Q-1)_+$. Se admiten huecos.

Uso $s_R=\log(v/u)+o(1)$ y análogamente para $Q$, $|R|\asymp L/\log n$ y $\sum_{p\in R}p\asymp L^2/\log n$. En efecto, $\sum_{m<p\le 2m}\log p\le\log\binom{2m}m\le 2m\log2$, luego $\sum_{p\le x}\log p\ll x$ sumando en potencias de dos. Separando en $\sqrt x$ resulta $\pi(x)\ll x/\log x$. La cota inversa sale de $\binom{2m}m\ge 4^m/(2m+1)$, pues cada primo contribuye a su logaritmo a lo sumo $\log(2m)$ por las partes enteras de las valoraciones. Así ya hay $\gg L/\log n$ primos en $(L/C,L]$ con $C$ fijo suficientemente grande. En $\log(m!)$ sustituir la valoración de $p$ por $m/p$ cuesta en total $O(m)$, por la cota anterior de la suma de logaritmos y $\sum_{j\ge2}\log j/(j(j-1))<\infty$. Integración da $\sum_{p\le x}(\log p)/p=\log x+O(1)$ y sumación parcial contra $1/\log x$ da la fórmula de las masas.

Para $g$ real uso
$$
 V(g)=\sum_{p\in R}\frac1p\sum_{z\bmod p}|pE(g1_{x\equiv z\bmod p})-Eg|^2
 =\sum_{p\in R}\sum_{h=1}^{p-1}|E(g e_p(hx))|^2
 =\frac1{n^2}\sum_{p\in R}\sum_{x,y\in I}(p1_{p\mid x-y}-1)g(x)g(y). \tag{1}
$$
Las igualdades son ortogonalidad finita. Escribo $(d)_j$ para el factorial descendente. Por el resto chino, cada pareja de etiquetas distintas $q,r$ aporta $1/(qr)+O(1/n)$ a la media de sus aciertos simultáneos. Por tanto $E d_Rd_Q=s_Rs_Q+o(1)$, $E(d_Q)_2=s_Q^2+o(1)$, $E(d_Q^2+d_R^2)=O(1)$. Una terna se reúne a lo sumo una vez, luego $E d_Q^3\ll n^{3b-1}=n^{0.10415}$.

Con $d=d_Q$, $T=n^{0.115}$, $F=(d)_2 1_{d\le T}$, $A=E d_Rd1_{d\le T}$, $B=E d_R F$, $C=EF$, se recupera (24) de B-325,
$$
 A=s_Rs_Q+o(1),\qquad A^2\le w(A+B),\qquad (B-s_R C)^2\le s_R V(F). \tag{2}
$$
En efecto $E d^2 1_{d>T}\le E d^3/T=o(1)$, lo que basta para $A$ por Cauchy. En $1\le d\le T$ se tiene $d_R\le(d_R+d-1)_+$. Cauchy con peso $d_R$ da la segunda desigualdad. Para la tercera se escoge en cada $p$ uno de los sumandos en $z$ de (1) y se aplica Cauchy con pesos $1/p$.

**Restricción a una fila.** Para $g$ soportada en la clase de un $q\in Q$,
$$
 V(g)\ll \eta E|g|^2,\qquad \eta=n^{-a}+L^2/n. \tag{3}
$$
Escribiendo $x=x_0+qj$, $1\le j\le M\le n/q+1$, el polinomio $S(\theta)=\sum_j g(x_0+qj)e(j\theta)$ se evalúa en $qh/p$. Estos puntos, permutados en cada $p$, tienen separación circular al menos $L^{-2}$. En cada intervalo centrado de longitud $L^{-2}$ la evaluación de $|S|^2$ se acota por su media más $2\int |SS'|$. Sumando y usando Parseval se obtiene $(L^2+4\pi M)\sum_j |g(x_0+qj)|^2$. Se divide por $n^2$.

Para $f=\{q,r\}\subset Q$ defino $F_f=2X_qX_r1_{d\le T}$ y $F_q=\sum_{f\ni q}F_f$. En (1), con $F=\sum_f F_f$, la contribución con alguna etiqueta compartida es exactamente
$$
 \sum_q V(F_q)-\sum_f V(F_f).
$$
Se incluyen los dos órdenes de cada pareja y se descuenta una copia cuando se comparten ambas etiquetas. Por (3) el coste es $O(\eta T)$, pues $\sum_q E F_q^2\le4T E d^2$ y $\sum_f E F_f^2\le2E d^2$. La diagonal aún presente cuesta $O(L^2 T^2/n)$ por $E F^2\le T^2 E d^2$. Queda la versión de (25)
$$
 V(F)=\frac1{n^2}\sum_{p\in R}\sum_{x\ne y}
 (p1_{p\mid x-y}-1)\!
 \sum_{\substack{f,g\in\binom Q2\\ f\cap g=\varnothing}} F_f(x)F_g(y)+o(1). \tag{4}
$$
La estimación absoluta por $T n^{v-a}$ de B-325 aquí crece. El argumento con signo sigue valiendo al acercar más las bandas si $3b-1<0.115$, $2v+0.230<1$, $a>0.115$ y se mantienen $1/e<u<v<a<b$. Las potencias elegidas arriba se usan en el resto del informe.

## 2. Cuánto cuesta el muestreo

Retengo cada $q\in Q$ independientemente con probabilidad $\gamma=n^{-t}$, $t\ge0.110$ fijo. Escribo $Z$ para el grado retenido y $\mathbf E$ para esta esperanza. Entonces $G=2\gamma^{-2}1_{Z=2}$ tiene media $F_\gamma=(d)_2(1-\gamma)^{d-2}$, entendida como cero si $d<2$. Uniformemente en las clases,
$$
 \mathbf E V(G)=V(F_\gamma)+(2s_Q^2+o(1))\gamma^{-2}
                       \frac{\sum_{p\in R}p}{n}.                     \tag{5}
$$
En particular el ruido es $o(1)$ si $t\le 1/2-v$ y diverge si $t>1/2-v$. Una cota uniforme de $V(F_\gamma)$ basta en (2), reemplazando el indicador por el peso $(1-\gamma)^{(d-2)_+}$, pues la pérdida en el segundo momento es $\le\gamma E d^3=o(1)$.

Para probar (5), si $Y(x)$ depende solo de las monedas de etiquetas que aciertan en $x$, expandirlo en los productos de monedas centradas de varianza uno da
$$
 \mathbf E V(Y-\mathbf E Y)\ll \eta E\operatorname{Var}(Y).           \tag{6}
$$
En efecto los productos, incluido el vacío, forman una base ortonormal por independencia y dimensión. Cada coeficiente de producto no vacío está soportado en la clase de cualquiera de sus etiquetas, y (3) se suma por ortogonalidad en las monedas.

Aplíquese primero la expansión a $H=\gamma^{-2}(Z)_2$. Con $H_f=2X_qX_r$, $H_q=\sum_{f\ni q}H_f$, $\tau=(1-\gamma)/\gamma$, resulta exactamente
$$
 \mathbf E V(H-\mathbf E H)=\tau\sum_q V(H_q)+\tau^2\sum_f V(H_f).
$$
El primer término es $O(\gamma^{-1}\eta E d^3)=o(\gamma^{-2}\sum p/n)$. En el segundo, si $N_f=\sum_x X_qX_r$, entonces $n^2 V(H_f)=4\sum_p(pN_f-N_f^2)$, pues $pqr>n$ impide dos aciertos de $f$ en una misma clase de $p$. Usando $\sum_f N_f=n(s_Q^2+o(1))/2$ y $\max_{p,f}N_f/p=o(1)$ se obtiene el término de ruido de (5).

Para $Z$ binomial de media $\lambda=\gamma d$, se cumple $\operatorname{Var}((Z)_2 1_{Z\ge3})\ll\lambda^3$. Si $\lambda\le1$, se usa $(Z)_2^2 1_{Z\ge3}\le (Z)_4+6(Z)_3$. Si $\lambda>1$, se resta $2\,1_{Z=2}$ de $(Z)_2$, cuya varianza es a lo sumo $4\lambda^3+2\lambda^2$ por los momentos factoriales. Así (6) para $H-G$ cuesta también $O(\gamma^{-1}\eta E d^3)$. La desigualdad triangular en los coeficientes centrados y la separación exacta de la media prueban (5).

## 3. Una muestra con dos filtros en las etiquetas

Pongo
$$
 \beta=\sqrt{L/n}=n^{-0.316025},\quad \sigma=0.052025,\quad
 J=\lfloor n^{0.105}\rfloor,\quad D_0=n^{0.260}.
$$
Una muestra consta de $S\subset Q$ con restos $b_q$, y de una familia $\mathcal E$ de parejas no ordenadas de $S$. Pido
$$
 |S|\le n^\sigma,\quad \tfrac12\beta s_Q\le s_S\le2\beta s_Q,\quad
 \left|\binom S2\setminus\mathcal E\right|\le n^{0.1035}.             \tag{7}
$$
Para el test de primer orden impondré además las siguientes condiciones.

1. Los $b_q$ son distintos, $1\le b_q\le\lfloor\beta q\rfloor$.
2. Fijado $q$, los enteros
$$
 c_{q,r,h}=[h(b_q-b_r)r^{-1}]_q,\qquad
 \{q,r\}\in\mathcal E,\quad 0<|h|\le J,                              \tag{8}
$$
son todos diferentes y están entre $D_0$ y $q-D_0$. Los corchetes dan el resto en $[0,q)$.

Sean $Y_f(x)$ el indicador de los dos aciertos de $f$ con estos restos, $m_f=qr$ para $f=\{q,r\}$ y $W=\sum_{f\in\mathcal E}1/m_f$. Uniformemente $W=s_S^2/2+o(\beta^2)\asymp\beta^2$. En efecto la diagonal cuesta $\le n^{-a}s_S$ y lo borrado cuesta $\le n^{0.1035-2a}=o(\beta^2)$. Pongo $\phi(t)=(4t(1-t))^{193}$ en $[0,1]$ y cero fuera, $\phi_i=\int_{\mathbb R}\phi^i$ para $i=1,2$,
$$
 N(x)=\phi(x/n)\sum_{f\in\mathcal E}Y_f(x),\qquad
 U(x)=N(x)1_{d_S(x)=2}.
$$
Aquí $d_S$ cuenta todas las etiquetas de $S$ con los restos nuevos. En $X=\{x:d_S(x)\ge3\}$,
$\sum_X\binom{d_S}2\le3\sum_X\binom{d_S}3\le |S|^3$ por el resto chino. Sumando en cada progresión de paso $m_f$ con error $O(1)$ por variación acotada,
$$
 \sum_{x\in I}U(x)=n W\phi_1+O(|S|^3+|S|^2)\asymp L.
$$

**Transferencia con peso inverso.** Para toda elección completa existen una muestra con (7), condiciones 1 y 2, y clases $z_p$ en $R$ de grado conjunto $\Delta(x)=\sum_{p\in R}1_{x\equiv z_p\bmod p}$ tales que
$$
 \sum_{x\in I}\frac{U(x)}{1+\Delta(x)}\ll L(w+n^{-0.001}).           \tag{9}
$$
En particular, si $w\to0$, para todo $M$ fijo queda masa $o(L)$ de $U$ en $\Delta<M$.

Primero sea $A_2=\{x:d_R+d_Q\ge2\}$ en la asignación original. Se tiene
$$
 E1_{A_2}(d_R/s_R-d_Q/s_Q)^2=O(w+n^{-u}+n^{2b-1}).
$$
Los términos de etiquetas distintas son los mismos que sin $1_{A_2}$ y suman $1+1-2+O(n^{-u}+n^{2b-1})$ por el resto chino. Los lineales cuestan $O(w)$ por $1_{A_2}(d_R+d_Q)\le 2(d_R+d_Q-1)_+$. Por tanto
$$
 E\frac{\binom{d_Q}2}{1+d_R}
 \le s_Q^2 E1_{A_2}\left((d_R/s_R-d_Q/s_Q)^2+
                          \frac{d_R^2}{s_R^2(1+d_R)}\right)
 \ll w+n^{-u}+n^{2b-1}.
$$

Traslado todas las clases por el mismo entero $t$ uniforme en $[0,H)$, $H=\lfloor n^{0.999}\rfloor$. Conservo provisionalmente un $q$ si su nuevo resto $b_q$ pertenece a $[1,\lfloor\beta q\rfloor]$. Para un primo o dos distintos las probabilidades son respectivamente $(1+o(1))\beta$ y $(1+o(1))\beta^2$, por conteo de periodos completos con error relativo $O(n^{2b}/H+1/(\beta n^a))$. Por el segundo momento la masa es $(1+o(1))\beta s_Q$ con probabilidad tendente a uno, pues la diagonal cuesta $O(n^{-a}\beta s_Q)$. Por la esperanza del tamaño $O(\beta n^b/\log n)$, también se cumple el tope de (7). Para los $z_p$ trasladados, la esperanza del lado izquierdo de (9), incluso contando todas las parejas retenidas sin tope de grado, es $O(L(w+n^{-0.001}))$. En efecto, para cada punto original $y=x-t\in I$ se cuenta su peso inverso fijo multiplicado por el número de parejas retenidas, omitiendo la restricción $y+t\le n$ en la mayoración. Para $y\in[-H,0]$ se acota el peso por uno, con coste esperado $O(\beta^2(Hs_Q^2+|Q|^2))=O(Ln^{-0.001})$.

Si se quitan las etiquetas con resto repetido, la masa esperada que se quita es a lo sumo
$$
 (1+o(1))\sum_{q\ne r}\frac{\beta}{q\max(q,r)}
 \le (1+o(1))\beta s_Q^2.
$$
En efecto hay $\le\beta\min(q,r)$ valores comunes. Como $s_Q<1/100$ eventualmente, con probabilidad al menos $9/10$ se quita menos de $\beta s_Q/4$.

**Contar las frecuencias prohibidas antes de elegir el traslado.** Ya con restos distintos, una colisión en (8) para $r\ne l$ exige
$$
 q\mid h(b_q-b_r)l-k(b_q-b_l)r .
$$
El entero es no nulo, pues $0<|h(b_q-b_r)|<r$. Su tamaño es $O(n^{0.105+\sigma+b})< n^{2a}$ eventualmente. Fijados $r,l$, los tres valores enteros de los restos y $h,k$, queda a lo sumo un $q$ posible. Fijado este, queda a lo sumo un $t$, pues $qrl>H$. El número esperado de colisiones es
$$
 \ll n^{2b+3\sigma+2(0.105)-0.999}=n^{0.103175}.
$$
Para el mismo $r$ dos $h$ distintos no colisionan. Para un resto bajo o cercano a $q$ se tendría $q\mid h(b_q-b_r)-j r$ con $|j|\le D_0$. Tampoco se anula este entero y su tamaño es $<n^{2a}$. Fijados $r$, los dos restos, $h$ y $j$, vuelve a quedar a lo sumo un $q$, y ahora $O(H n^{-2a})$ traslados. El coste esperado es
$$
 \ll n^{b+2\sigma+0.105+0.260-2a}=n^{0.1011}.
$$
Borro toda pareja implicada en alguno de estos fallos. Por Markov se satisface el tope de (7) con probabilidad tendente a uno. Se puede imponer a la vez (9), por Markov con cuatro veces la cota de su esperanza, y las condiciones de masa y tamaño. Los $z_p$ son los restos trasladados. Esto prueba la transferencia. La selección que asegura (7) y los filtros, sin exigir (9), funciona para cualquier asignación inicial.

## 4. Qué ve el primo que cobra

Para $A=N,U$ escribo $A_p(z)=\sum_{x\equiv z\bmod p} A(x)$ en $I$. Defino
$$
 \mu_p=L/p,\quad a_{p,f}=n/(p m_f),\qquad
 n^{0.1039}\le a_{p,f}^{-1}\le n^{0.10405}.
$$
En las fórmulas siguientes basta (7) salvo cuando se exigen expresamente los filtros del §3. La correspondencia de frecuencias es
$$
 (f,h)\longmapsto h m_f^{-1}\pmod p,\qquad 0<|h|\le J.
$$
Conservo solo las fibras de tamaño uno y las denoto por $\mathcal H_p$. Escribo $y_f\in[0,m_f)$ para el resto de la progresión de $f$ y $K_{f,h}=[h y_f]_{m_f}$. Bajo las dos condiciones del §3 hay una fórmula sin el resto chino de la pareja,
$$
 K_{f,h}=c_{q,r,h}r+h b_r=c_{r,q,h}q+h b_q.                          \tag{10}
$$
En efecto cada expresión tiene los dos restos correctos y está en $[0,m_f)$, ya que $|h b_r|\le n^{0.157025}<q,r$ y los $c$ son interiores. En particular las dos fracciones $c_{q,r,h}/q$ y $c_{r,q,h}/r$ distan a lo sumo $n^{0.157025}/m_f$.

Con $\widehat\phi(\xi)=\int\phi(t)e(-t\xi)\,dt$, pongo
$$
 P_p(z)=\sum_{(f,h)\in\mathcal H_p} a_{p,f}\widehat\phi(h a_{p,f})
   e\left(\frac{K_{f,h}}{p m_f}\right)
   e_p\left((h z-K_{f,h})m_f^{-1}\right).
$$
La suma es real por simetría. Se tiene, uniformemente en todas las clases,
$$
 \frac1L\sum_{p\in R}\max_z\left|
 N_p(z)-\phi_1\frac{nW}{p}-P_p(z)\right|=o(1).                         \tag{11}
$$

En efecto, para una pareja $f$ y el resto $y$ conjunto módulo $p m_f$, la periodización de $\phi$ da
$$
 \sum_{j\in\mathbb Z}\phi((y+j p m_f)/n)
   =a_{p,f}\sum_{h\in\mathbb Z}\widehat\phi(h a_{p,f})e(h y/(p m_f)).
$$
Se obtiene calculando los coeficientes de Fourier de la suma continua de la izquierda en $y/(p m_f)$. Son absolutamente sumables por 193 integraciones por partes y la serie representa la función por convergencia de las medias de Fejér. En efecto su núcleo $m^{-1}|\sum_{j=0}^{m-1} e(jt)|^2$ es positivo de integral uno y $O_\delta(1/m)$ a distancia $\ge\delta$ de los enteros, lo que basta por continuidad uniforme. La fase es la de $P_p$ porque $hy\equiv K_{f,h}\pmod {m_f}$ y $hy\equiv hz\pmod p$. La cola $|h|>J$ por $p$, sumada sobre las parejas, cuesta
$$
 \ll n^{0.10405}(n^{0.10405}/J)^{192}\ll n^{-0.07835}.
$$
Para $f\ne g$, una colisión exige $p\mid h m_g-k m_f$. El entero es no nulo por un primo de $f\setminus g$ mayor que $|h|$, y de tamaño $O(n^{0.105+2b})$, con a lo sumo dos divisores primos en $R$. Dentro de una pareja no hay colisión ya que $2J<p$. En todos los $p$ juntos hay $O(n^{2(0.10405)+2(0.105)})=O(n^{0.4181})$ parejas ordenadas de modos distintos en colisión. Descartar sus modos cuesta en (11) a lo sumo $O(n^{0.4181-0.1039-v})=o(1)$. Esta cuenta incluye las parejas de productos que comparten un factor.

**Test suficiente.** Fijar $k_p\ge1$ enteros con $\sum_p k_p=O(L)$, por ejemplo $k_p=\lceil 100(\mu_p+\log n)\rceil$. Sea $D_p(z)$ la suma de las $k_p$ mayores cargas $N(x)$ de la clase $z$, completando con ceros. Bastaría probar, uniformemente para las muestras de (7) que cumplen las dos condiciones de §3,
$$
 \boxed{\quad \frac1L\sum_{p\in R}\max_{z\bmod p}\{P_p(z)-D_p(z)\}\ll 1.\quad} \tag{12}
$$
En efecto $N_p-D_p\ge U_p-k_p$. A la inversa, $N_p-D_p\le U_p$ más la suma de las cargas de los sitios de $X$ de la clase salvo la mayor de esas cargas. El precio de este último error sumando máximos sobre $p$ es $O(|S|^6)=o(L)$. Se carga cada sitio sobrante de $X$ a otro distinto de $X$ en la misma clase. Cada diferencia no nula tiene a lo sumo dos divisores primos de $R$, y $|X|,\sum_X N\le |S|^3$. Por tanto (11) da
$$
 \left|\frac1L\sum_p\max_z(P_p-D_p)
 -\left(\frac1L\sum_p\max_z U_p(z)-\phi_1 s_R W/\beta^2\right)\right|
 \le L^{-1}\sum_p k_p+o(1).                                         \tag{13}
$$
Para $k_p=1$ el error total es $o(1)$. Si $\Lambda_n$ es el supremo de la expresión de (12) en las muestras indicadas y $K_n=L^{-1}\sum_p k_p$, resulta
$$
 (w+n^{-0.001})(1+K_n+\max(0,\Lambda_n))\gg 1.
$$
Basta aplicar Cauchy a la muestra de (9),
$$
 L^2\ll \left(\sum_x U(x)\right)^2
 \le \left(\sum_x \frac{U(x)}{1+\Delta(x)}\right)
      \left(\sum_x U(x)+\sum_p U_p(z_p)\right),
$$
y acotar el último factor por (13). Así (12) daría $w\ge\delta>0$ uniforme para $n$ grande, lo mismo que por (2) si se acotara $V(F)$. En el corte $c=\exp(-1-\delta/2)$ están las dos bandas, la capacidad por sitio es $\le1+\delta/2+o(1)$ por la masa y $\pi(n)=o(n)$, y añadir clases no disminuye el exceso. Quedarían al menos $(\delta/2-o(1))n$ huecos, luego $\limsup\varepsilon_n\le c<1/e$. Estas dos bandas por sí solas tienen masa total menor que $0.001$, insuficiente para pagar el exceso $\log(25/9)-1$ del corte $0.36$.

**Por qué medir todos los residuos falla en esta escala.** Con solo (7) y cualesquiera restos, para $A=N$ y también para $A=U$ se tiene
$$
 V(\beta^{-2} A)
 =\left(\phi_2\, W/\beta^2+o(1)\right)\sum_{p\in R}\frac pL
 \asymp L/\log n.                                                      \tag{14}
$$
La normalización exacta en (1) es $\sum_p(p/L)^2\operatorname{Var}_{z\bmod p} A_p(z)$. En particular no se puede sustituir $p$ por $L$ en cada fila. Para una sola pareja, como $p m_f>n$, los sitios aportan en residuos diferentes. Sumando $\phi,\phi^2$ en su progresión, la varianza es
$$
 a_{p,f}\phi_2+O(1/p+a_{p,f}^2).
$$
Sumando sobre $f$, los errores por $p$ son $O(n^{0.10405-u}+n^{0.10405-2(0.1039)})=o(1)$. La suma principal multiplicada por $(p/L)^2$ es **$\phi_2(W/\beta^2)p/L$**, también para $p$ cerca del extremo inferior.

Justifico la suma de varianzas. En la norma cuadrática de las filas centradas, con pesos $(p/L)^2\le1$, se pueden borrar las colas y las frecuencias repetidas con coste cuadrático $o(L/\log n)$, tanto en el perfil total como en la suma de normas por pareja. Para las colas basta el cuadrado de la cota absoluta anterior sumado en $p$. Para las repeticiones se agrupa por frecuencia y se usa Parseval. Una fibra de longitud $j\ge2$ cuesta a lo sumo $O(j^2 n^{-2(0.1039)})$ y $j^2\le2j(j-1)$. El total es $O(n^{0.4181-2(0.1039)})$. Las frecuencias restantes son disjuntas, así que las dos normas coinciden tras los borrados. La desigualdad triangular recupera (14) para $N$. El paso a $U$ cuesta a lo sumo $|S|^6/p=o(1)$ por fila en media cuadrática por la masa total retirada. Esto demuestra (14) sin postular independencia de productos disjuntos.

## 5. Falsaciones y paso siguiente

**Sin retirar el mayor sitio.** Pónganse todas las clases de $Q$ en $x_0=\lfloor n/2\rfloor$. Aplíquese la selección de §3 sin (9). Cada pareja conservada pasa por $x_0+t$, con $\phi((x_0+t)/n)=1-o(1)$. Por la masa de (7), $|\mathcal E|\ge n^{2a} W\gg n^{0.10395}$. Por tanto $\sum_p\max_z N_p(z)/L\gg n^{0.10395}/\log n$. Por (11) ocurre lo mismo con $P_p$ pese a las tres separaciones. Ni siquiera la ausencia de repeticiones de las frecuencias en cada índice permite omitir $D_p$.

**Energía grande con máximo recortado acotado.** En el dominio más amplio de (7), sin las condiciones 1 y 2, uso el mismo centro y tomo $S$ por monedas independientes de parámetro $\beta$ con todas sus parejas. Se cumple (7) con probabilidad tendente a uno por los mismos dos momentos. En la clase de $x_0$ no queda ninguna pareja a grado dos, pues $pqr>n$. Para cada otro $z$ construyo el grafo en $Q$ de parejas que llegan a esa clase. En cada sitio distinto de $x_0$ hay a lo sumo dos etiquetas porque $x-x_0$ es divisible por ellas. El grafo tiene a lo sumo $n/p+1$ aristas y grado máximo $\le n/(p n^a)+1$.

La probabilidad de que un vértice tenga al menos 40 vecinos retenidos está acotada por $(2\beta n^{1-u-a})^{40}=O(n^{-40(0.051925)})$, de modo que el coste total sobre los $O(n^{2v+b})$ triples $p,z,q$ tiende a cero. Si el grado es menor que 40, una elección voraz de aristas disjuntas recupera al menos la fracción $1/80$ de las aristas. La probabilidad de retener los extremos de algún emparejamiento de tamaño $k=\lceil20(\mu_p+\log n)\rceil$ es a lo sumo
$$
 \binom{\lfloor n/p\rfloor+1}{k}\beta^{2k}\le(2e\mu_p/k)^k.
$$
La suma de estas cotas sobre $p,z$ tiende a cero. Hay así asignaciones y muestras reales con $\max_z U_p(z)\ll\mu_p+\log n$ para todos los $p$, luego $\sum_p\max_z U_p(z)=O(L)$, con (14) divergente y con máximo sin retirar de orden al menos $|\mathcal E|\,|R|$. Este ejemplo no decide la uniformidad de la energía densa.

**Obstáculo preciso.** (14) controla las magnitudes de los coeficientes sin colisión. El problema restante es su suma en un solo $z_p$ por primo después de pagar los centros. Un ensayo sería separar en (12) los casos en que las parejas incidentes en la clase elegida tienen un emparejamiento grande y los que tienen muchos vecinos en una etiqueta $q$. En el segundo, para $q$ fijo y $z$ fijado módulo $p$, las fases son
$$
 e_q(c_{q,r,h}\,\overline p)\,
 e_p(h(z-b_r)\,\overline{qr})\,
 e\big(h b_r/(pqr)\big)
$$
por (10) y reciprocidad, con la barra indicando inversa en el módulo del carácter. La primera coordenada tiene frecuencias distintas y $p\mapsto\overline p\bmod q$ es inyectiva. La segunda coordenada depende del mismo $z$ para todos los vecinos. Usar ortogonalidad en la primera tratando la segunda como coeficiente fijo no está justificado. El ejemplo del centro obliga a conservar simultáneamente la sustracción. En la asignación general tampoco valen las cotas de grado del grafo del ejemplo.

## 6. Procedencia y controles

Reserva B-328, clave `5f2110300a462546de01deec322a7e2c1acbc22f5e64d90038ac765816181575`. Base `d00521354a9a9856f689f09437e179d62ff0095a`, copia `2d5d738d7db04812e3a5122f4889d8427d32f655`, versiones 130/14/268, rama `r20/energia_recortada`, sin remoto. Cotejo con `main` en `7c8e2d5c3f035fb7072c89c251b244f12fa906dc`, versiones 134/15/272. Se mantienen la reserva, la ficha y las fuentes de la ficha. En la referencia se añadió el alcance revisado de B-325. El anexo B de su revisión propone ya el máximo sobre clases de los grados dos en una muestra. Aquí obtengo (5), (9), la separación de modos tras el traslado y (14) en otra escala.

De B-325 reconstruyo §8 para clases reales. B-287 motiva conservar el centrado y B-291 el cambio de índice de las fases. B-98, B-227, B-264 y B-286 son contrastes sobre progresiones, energía y centros. También consulté parcialmente los ensayos de listas y muestreo de B-176, B-184, B-189, B-190, la separación de B-241 y el ensayo de fracciones de ronda 3. No se usan sin prueba resultados de esos textos. Lectura parcial de anexos, controles y registros históricos, sin auditoría de las construcciones de leyes locales. SHA-256 de las entradas, con los nombres cortos para `research/packets/NOMBRE/informe.md`

```text
4e444e4c839788702df69f0fa3d509b4a770ecee2706449ebe82c0d29c0a7b5a  docs/research/priority-state.json
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
65dc0984d159525dc15df5cac4e2e5ade603e01db53f76bb3ddd2096c85deaff  consistencia_local
7a3e76539c3eec393d70289fbc9d06f149cba536a4481acde2f382e63400570d  consultas_distintas
530b1f144e2071182d9af805f6574c36135a2a492ca57e2779add1dd7f8fcdd8  pendiente_alta
6f362236a0885a197bb27144f229b6ddaf0d1d0bf2ebfa2b0c325810e139a4e3  agrupacion_filas
fd64ac59745224ce4933bf19c892d485482f90b14ab300244dc242b8d03acda8  celda
fa7d324835c5c89586995b8dbdcc66cc2d918e0123e03bb34acbb3f493a2aa17  traza_filas
8d28340b3f9d4c1fe9a4a9799368034782ec1a564a18ab371f1c9b944b4a3b03  energia_espectral
27bb5a376acae9a6b558f6d5645fc2bb1603085739306e1b252a4c870da64f90  main:research/reviews/lectura_local325/informe.md
1bf6ffa6246bd25d9efb473415b98baacd29466a03309ea325270e04a62c7224  listas_intervalo
c0d9b3140d50f30bc10238ca6797b41be07dfcc31259f53b6ec009a062e22b07  emparejadas
8f9f72932fe03030b313ce84c184f164663a51807f5cc942c5e13ed23e602598  soporte_critico
1a88f46f2fe5c97eca7925aaaaa3d65d51a578b88f9fa541a1b952d0ed502cab  recuperacion
a099d78eda8fa4035fe03f360f10eaf70337dac47993683ee3377fc98796d5a6  curvatura
c200d9255f734e8f2d628803e7dc0fa8b67eba788b07bcd0325f289880325340  concentracion/ronda3/fracciones.md
```

Ejecuté en Python 3.12.14 los cuatro `verificar.py` de `consistencia_local`, `consultas_distintas`, `pendiente_alta` y `energia_recortada`, con `python3 -B` y `python3 -B -O`, tanto sin argumentos como con `--self-test`. Cada par dio salidas idénticas, sin errores en el canal de diagnóstico, códigos 0 y 10 respectivamente. SHA-256 de los programas en ese orden

```text
0cdf887c4c6dbcd8464f07e1c702b067017af12698a0f739a49ed4a2b2a97faf
4b7bf7edf8182d4feca800d671cc5a83dcd30da343860105d2ece7608fd3aff6
b05e1ac9493e27c315d0783ed491286889c1baf5852ae3b0b16669fa9306af33
3af0bbe190f111da28ccf0ccd86581d58a0f50d5b402c86f9ca371ad6aa4af56
```

Salidas de este paquete

```text
CONTROL_OK (103900, 104050, -725) ((2752, 240, -152), 22600) (548, 25) (2136, (0, 0, 16)) (1806000, 152774, 292190)
VIOLATION: rechazadas ventana centrado compartida ruido dos peso periodo angulo inversa parseval retiro escala
```

El primer grupo da extremos y peor margen en millonésimas de exponente. En $n=601$ con cinco etiquetas, cuatro configuraciones y recorte a grado cuatro, los términos del núcleo por etiqueta compartida, diagonal restante y parejas disjuntas fuera de la diagonal suman $2752,240,-152$ antes de normalizar. Se enumeran las 32 muestras en cada caso, se comprueba la descomposición exacta del ruido de parejas y la media para dos aciertos. Se ensayan los pesos inversos, 2147 traslados, la condición divisoria de (8), 2136 fases enteras, sus colisiones y Parseval en fibras únicas. El último grupo contrasta los máximos con y sin recorte y la escala $p/L$ mediante histogramas con pesos enteros. Cada mutación debe fallar por su causa. Estos tamaños sirven para identidades finitas, fuera del régimen de bandas asintóticas.

```sh
git diff --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/energia_recortada --allow-no-receipt --strict-warnings
```

Los tres controles dieron código 0, además del cotejo de espacios de ambos ficheros nuevos contra `/dev/null`. El control público contó 2918 archivos, 515 módulos y 302 lemas y objetivos. La compuerta revisó el programa sin avisos, sin recibo. No se ejecutó Lean. Quedan pendientes la revisión matemática independiente y la cota de (12).
