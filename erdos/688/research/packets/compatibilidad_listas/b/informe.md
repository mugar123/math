# B-381 · B · Elegir las clases de T con muestras pequeñas

**Autor B, Codex.** 28 de diciembre de 2026. Base `b99d929d7d7b7311aa58db19475d794e4d03b882`, estado 179, prioridad 16 y catálogo inicial 372. Reserva `217c7e88673d2677272378cbdd69d0415924cb1a`, catálogo 373. Uso la pregunta (L) y las listas de `research/packets/visitas_aritmeticas/{informe,listas}.md` (B-380). El argumento que sigue es una prueba escrita. **(L) sigue abierta.**

## 1. Resultado

En $I=[1,n]\cap\mathbb Z$, $n=5^j$, sean $P,T,S$ los primos en $(n^{.368},n^{.369}]$, $(n^{.490},n^{.493}]$, $(n^{.4975},2n^{.4975}]$, respectivamente. Las clases de $P$ y $S$ están fijadas y se consultan mediante muestras. Para $s_A=\sum_{p\in A}1/p$ y $D_A$ el número de aciertos de $A$, pongo
$$
 d=D_P,\quad e=D_S,\quad V_0=n s_P s_S,\quad
 \mu(x)=d(x)e(x)/V_0.
$$
El teorema de los números primos da $s_P,s_T\asymp1$ y $s_S\asymp1/\log n$. El resto chino da $\mu(I)=1+O(\#P\,\#S/V_0)=1+o(1)$, $\sum e^2\ll n s_S$ y $\sum d^2\ll n$.

Se fijan $Q\subseteq T$, un orden de $Q$ y listas no vacías $L_q$ de residuos para $q\in Q$. Se pueden usar todos los residuos, descartar primos o condicionar en las listas de una muestra anterior independiente de los nuevos sorteos. Escribo $Y_{q,b}=\{x\in I:x\equiv b\bmod q\}$, $\mu(g)=\sum_x\mu(x)g(x)$. Para una elección simultánea $\mathbf a$ con $a_q\in L_q$, sea $t_{\mathbf a}=\sum_{q\in Q}1_{Y_{q,a_q}}$.

**Proposición.** Con dos muestras independientes de Bernoulli de tasa $u=n^{-.023}$ en cada una de $P$ y $S$ y sin consultar las clases de $T$ se puede producir una elección $\mathbf a$ y un número $\widehat m$. Con probabilidad $1-o(1)$ se consultan $O(u\#A)$ clases en cada familia $A=P,S$ y, para $\epsilon=n^{-.001}$, existe una medida
$$
 0\le \nu\le \mu\,2^{-t_{\mathbf a}},\qquad
 m=\nu(I)=\widehat m+O(\epsilon)=\mu(2^{-t_{\mathbf a}})+O(\epsilon)
$$
tal que
$$
 C(\nu):=\sum_{q\in Q}\max_{b\in L_q}\nu(Y_{q,b})
 \le 2(\mu(I)-m)+O(\epsilon).                                      \tag{B1}
$$
La probabilidad es uniforme para cada entrada fijada antes de las cuatro muestras. Solo se acota el número de consultas adicionales. No se presupone que construir las listas o recorrer $I$ sea rápido.

Sea $\phi_*=\min_{\mathbf z}\mu(2^{-t_{\mathbf z}})$. Para toda elección permitida $\mathbf z$ y todo entero $k\ge0$,
$$
 \mu(t_{\mathbf z}\le k)\ \ge\ m-\frac{C(\nu)}{k+1},\qquad
 m\,2^{-C(\nu)/m}\ \le\ \phi_*\ \le\ m+O(\epsilon).                  \tag{B2}
$$
En efecto, $\nu(t_{\mathbf z})\le C(\nu)$ al sumar por clases. Aplicar Markov y después Jensen a $2^{-t}$ bajo $\nu/m$ da las dos cotas inferiores (cero si $m=0$). La superior se obtiene con $\mathbf a$. En particular $\phi_*\to0$ equivale a $\widehat m\to0$ en probabilidad. En ese caso el barrido encuentra elecciones con $\mu(t_{\mathbf a}\le k)\to0$ en probabilidad para cada $k$ fijo, pues esta masa es a lo sumo $2^k\mu(2^{-t_{\mathbf a}})$.

## 2. Un barrido por las listas

Sea $h=\#Q$ y $q_i$ el primo del paso $i$. Dada una medida $\lambda$, empezar con $f_0=1$, elegir una clase $Y_i=Y_{q_i,a_{q_i}}$ que maximice $\lambda(f_{i-1}1_{Y_i})$ en su lista y poner
$$
 f_i=f_{i-1}(1-1_{Y_i}/2).
$$
Como $f_h\le f_{i-1}$, el coste final $C(\lambda f_h)$ es a lo sumo la suma de esos máximos, que por telescopado es exactamente $2(\lambda(I)-\lambda(f_h))$. Esto ya prueba la versión con toda $\mu$ conocida. El problema al muestrear es que los pesos $f_i$ dependen de la muestra.

Usaré el mismo barrido con $\lambda=\widehat\mu$ estimada en §3. Dada la historia hasta el paso $i-1$, sorteo $a_{q_i}$ con probabilidades proporcionales a
$$
 \exp\big(\beta\,q_i\widehat\mu(f_{i-1}1_{Y_{q_i,b}})\big),
 \qquad b\in L_{q_i},\quad \beta=n^{.002}.                            \tag{B3}
$$
La probabilidad condicional de perder más de $4\log n/(\beta q_i)$ en el máximo es a lo sumo $|L_{q_i}|n^{-4}$ al comparar con un término máximo del denominador. Sumar en $i$ da, con probabilidad $1-o(1)$,
$$
 C(\widehat\mu f_h)\le 2(\widehat\mu(I)-\widehat m)+o(\epsilon),
 \qquad \widehat m=\widehat\mu(f_h),                                 \tag{B4}
$$
ya que $s_Q\le s_T=O(1)$. Esta aleatorización permite controlar la dependencia en §4.

## 3. Dos muestras por familia

Para monedas de Bernoulli independientes $\xi_p$ de media $u$, $0\le b_p\le B$ fijos, $A=\sum b_p$, $a>0$, se tiene
$$
 \Pr\bigg(\bigg|\sum b_p(\xi_p/u-1)\bigg|>\epsilon(A+a)\bigg)
 \le 2\exp(-\epsilon^2 u a/(2B)).                                    \tag{B5}
$$
En efecto, para $|\theta|\le1$, el logaritmo del momento exponencial de $\theta\sum(b_p/B)(\xi_p-u)$ es a lo sumo $u\theta^2 A/B$, por $e^v-1-v\le v^2$ en $[-1,1]$. Tomar $\theta=\pm\epsilon/2$ da (B5).

Sean $d_1,d_2$ y $e_1,e_2$ los grados de las muestras de $P$ y $S$, respectivamente, divididos por $u$, todos los sorteos independientes. Con probabilidad $1-o(1)$ sus tamaños son $O(u\#A)$ en cada familia $A$ por la varianza binomial. Pongo $H=n^{.026}$ y $R=n^{.028}$. Con la misma garantía,
$$
 |d_j(x)-d(x)|\le \epsilon(d(x)+H),\qquad
 |e_j(x)-e(x)|\le \epsilon(e(x)+H)\quad (x\in I,\ j=1,2)
$$
por (B5) con $B=1$, $a=H$ y $\epsilon^2uH=n^{.001}$. Las primeras muestras definen los conjuntos
$$
 J_1=\{\min(d_1,e_1)\ge H\},\qquad
 J_2=\{\max(d_1,e_1)\le R\}\setminus J_1,\qquad J=J_1\cup J_2.
$$
Uso las medidas
$$
 \bar\mu=1_J\mu,\qquad
 \widehat\mu=\frac{d_1e_1\,1_{J_1}+d_2e_2\,1_{J_2}}{V_0}.
$$
En $J_1$ ambos grados verdaderos son al menos $H/2$ y el error relativo es $O(\epsilon)$. En $J_2$ los grados verdaderos son a lo sumo $2R$ y los de las segundas muestras reescalados a lo sumo $3R$. En $J^c$ un grado verdadero es menor que $2H$ y el otro mayor que $R/2$. Luego
$$
 \mu(J^c)\le \frac{4H}{R V_0}\sum_x (e(x)^2+d(x)^2)\ll \frac HR\log n=o(\epsilon).
$$
Esta pérdida se cobra una vez en la masa de $\nu=\bar\mu f_h$. No se multiplica por el número de listas.

## 4. Desacoplar las segundas muestras

Probaré que, con probabilidad $1-o(1)$, simultáneamente para $0\le i\le h$, todos los $q\in Q$ y residuos $b$ y también $q=1$, $Y=I$, vale para $Y=Y_{q,b}$
$$
 |q(\widehat\mu-\bar\mu)(f_i1_Y)|\ll
 \epsilon\big(q\bar\mu(f_i1_Y)+1\big).                                \tag{B6}
$$
Fijo las primeras muestras en el suceso favorable de §3. En $J_2$ uso
$$
 d_2 e_2-de=e_2(d_2-d)+d(e_2-e).
$$
Para el primer sumando varío la segunda muestra de $P$, fijando la segunda de $S$ con $e_2\le3R$ en $J_2$. Para el segundo varío la de $S$, fijando la de $P$ con $d_2\le3R$ allí. En cada caso solo condiciono en la cota de la familia fijada. Los fallos de esas cotas cuestan $o(1)$ por §3.

Sea $A=P$ o $S$ la familia cuya segunda muestra varía y sea $l=e_2$ o $d$, respectivamente, el multiplicador del error. Divido $A$ de antemano en $g=\lceil\#A/U\rceil$ bloques de tamaño a lo sumo $U=\lfloor n^{.058}\rfloor$. Para una historia dada, el error de un bloque en el sumando considerado, con factor $q/V_0$ y peso $f_i1_Y1_{J_2}$, es $\sum b_p(\xi_p/u-1)$ sobre sus primos, con $\xi_p$ de la segunda muestra de $A$ y
$$
 b_p=\frac{q}{V_0}\sum_{x\in X_p\cap Y\cap J_2}l(x) f_i(x)
 \le B_A=C_0 n^{.028-\gamma_A}\log n,\qquad
 \gamma_P=.368,\quad\gamma_S=.4975.                                 \tag{B7}
$$
Aquí $X_p$ es la clase verdadera de $p\in A$. Basta una constante fija $C_0$ porque el resto chino da a lo sumo $n/(pq)+1$ sitios y $pq\le2n^{.9905}$. La misma cota vale para los coeficientes del **estimador** al variar estas monedas, donde se usa $e_2$ o $d_2$, respectivamente.

Fijo todas las monedas fuera de un bloque. Como referencia, genero la historia con las monedas del bloque reemplazadas por ceros **solo en (B3)**. Para medir el error conservo las monedas originales del bloque, independientes de esta historia. Bajo la referencia, condicionado en la historia, (B5) con $a=1/g$ da probabilidad a lo sumo $2\exp(-c n^{.004})$ de que el error del bloque exceda $\epsilon(\sum b_p+1/g)$ en módulo. En efecto $g B_A\ll n^{-.029}$ por $\#P\ll n^{.369}/\log n$, $\#S\ll n^{.4975}/\log n$.

Para transferir la cota a la historia real, fijo ahora también las monedas del bloque. En cualquier prefijo común, cada exponente de (B3) cambia en módulo a lo sumo
$$
 \Delta=\beta U B_A/u\ll n^{-.257}\log n
$$
por (B7), aplicado con el primo y las clases del paso en cuestión. Sea $Z_j$ el cociente entre las probabilidades condicionales real y de referencia de la elección en el paso $j$. Entonces $e^{-2\Delta}\le Z_j\le e^{2\Delta}$, contando también el cambio en el denominador. Bajo la referencia, condicionado en el pasado y las monedas, $Z_j$ tiene media uno y segundo momento $1+\mathbb E_0[(Z_j-1)^2\mid\text{pasado y monedas}]\le1+O(\Delta^2)$. Por iteración y luego promediando en las monedas del bloque,
$$
 \mathbb E_0\left[\left(\prod_{j=1}^h Z_j\right)^2\right]
 \le \exp(O(h\Delta^2))=1+o(1),\qquad h\le n^{.493}.                 \tag{B8}
$$
El producto es la razón de probabilidades conjuntas, pues las monedas conservan su distribución. Cauchy acota la probabilidad real del fallo de (B5) por la raíz cuadrada de su probabilidad de referencia multiplicada por $1+o(1)$. Esta cota permite tomar la unión sobre un número polinómico de bloques, pasos y columnas. Al sumar por bloques, el error de $d(e_2-e)$ es a lo sumo $\epsilon(M+1)$, con $M=q\mu(f_i1_Y1_{J_2})$. El de $e_2(d_2-d)$ es a lo sumo $\epsilon(M'+1)$ con $M'$ definido igual pero reemplazando $de$ por $de_2$. La primera cota da $|M'-M|\le\epsilon(M+1)$. Añadir el error relativo en $J_1$ prueba (B6).

En particular $\widehat\mu(I)=\mu(I)+O(\epsilon)$ y $\widehat m=m+O(\epsilon)$. Por (B6) en el paso final,
$$
 (1-O(\epsilon)) C(\nu)\le C(\widehat\mu f_h)+O(\epsilon s_Q).
$$
Aplicar (B4) termina (B1). El argumento controla la historia elegida. No da (B6) para todas las historias posibles a la vez.

## 5. Qué se puede deducir para las listas

Por (B2), si alguna elección permitida satisface $t\to\infty$ en probabilidad para $\mu/\mu(I)$, también el barrido encuentra una así, en probabilidad sobre sus sorteos. Se puede imponer desde el principio que se usen solo listas no vacías de B-380 y solo sus opciones. La hipótesis es entonces que los testigos **retenidos** basten. El §4 de A aporta esa transferencia en sus ventanas. Una omisión de masa recíproca pequeña no la justifica por sí sola para una sucesión local cualquiera.

Con listas universales y $Q=T$ se evita la cuestión de las omisiones. El barrido no impone que $W_{P\cup T}=\sum(d+D_T-1)_+$ sea pequeño. Si existe una elección con $W_{P\cup T}=o(n)$, la dilución de D §2 repara cualquier elección saturante. Conservar con probabilidad $H^{-1/2}$ cada clase del barrido y usar en el resto la elección barata, con $H\to\infty$ tan lento que $\mu(t_{\mathbf a}<H)=o(1)$. El peso recíproco esperado de las conservadas es $o(1)$ y en un sitio de grado al menos $H$ quedan en media al menos $\sqrt H$ aciertos independientes. Chebyshev y Markov dan una realización con pérdida $o(n)$ y saturación. Este argumento de existencia puede cambiar las listas. Falta una cota positiva uniforme para $\widehat m$ bajo la hipótesis de pérdida pequeña.

## 6. Corolario separado de A y D con acceso solo a P

En las ventanas de A bajo la hipótesis $\limsup\varepsilon_N=1/e$, **sin consultar ninguna clase de $T$ ni de $S$**, se pueden producir clases nuevas de ambas familias con $W_{P\cup T}/n\to0$ y $\mu(1/(1+D_T))\to0$ en probabilidad. Ahora $\mu$ usa la nueva $S$. Basta una muestra de $P$ de tasa $O(\log\log n/\log n)$ y $O(\log^3 n)$ extracciones adicionales. El resultado depende del criterio (D4)–(D5) de D y de la transferencia de A. Es distinto del barrido de §§1–4, que sirve para entradas locales arbitrarias con $S$ prescrita.

* **Costes y listas.** Estimar simultáneamente
$$
 u_q(b)=\frac qn\sum_{Y_{q,b}}1_{\{d>0\}},\qquad
 h_q(b)=\frac q{n s_P}\sum_{Y_{q,b}}d1_{\{d\le3\}}.
$$
Para ello uso los sumandos $G_j$ de (B1) de [B-380 B](../../visitas_aritmeticas/b/informe.md), $K=3$, sobre el grado muestreado de $P$ sin omitir ningún primo. Por (B3) de allí, $G_j$ estima $1_{\{d=j\}}$ con sesgo uniforme $O(\log^{-3}n)$ y módulo a lo sumo $n^{.02}$. Sustituir los integrandos por $1-G_0$ y $\sum_{j=1}^3 jG_j$. Cambiar una moneda de $p$ altera cada estimación en $O(n^{.02}/p)$ por el resto chino. La suma de los cuadrados de esas cotas es $O(n^{-.328})$ por $\sum_{p\in P}p^{-2}\le n^{-.368}s_P$. Las diferencias acotadas de la martingala al revelar monedas dan error $\le 2/\log n$ simultáneo con probabilidad $1-o(1)$, pues la cola por columna es $\ll\exp(-c n^{.328}/\log^2 n)$ por la cota exponencial condicional de B-380 B §2.

* **Selección.** Tomar para cada $q$ un minimizador del coste estimado $\widehat u_q$ y, aparte, $L_q=\{b:\widehat h_q(b)\le .05\}$. La primera selección es barata por D (D1), pues $M(P)=\sum q^{-1}\min_b u_q(b)=o(1)$ en esas ventanas y el error agregado es $o(1)$. Formar $m_L=\sum_{q:L_q\ne\varnothing}1_{\{x\bmod q\in L_q\}}/|L_q|$. Por D §4, aplicado a las listas entre los niveles $.025$ y $.1$, la suma de los mínimos por $r\in S$ de
$$
 B_r(z)=\frac{r}{n s_P}\sum_{Y_{r,z}}\frac{d}{1+m_L}
$$
con pesos $1/(r s_S)$ es $o(1)$. Con las listas fijas, estimar cada $B_r(z)$ por la media de $\lceil64\log^3 n\rceil$ extracciones independientes de $p$ con pesos $1/(p s_P)$ de la cantidad $(pr/n)\sum_{X_p\cap Y_{r,z}}(1+m_L)^{-1}$. Tiene media $B_r(z)$ y está en $[0,2]$, luego el error simultáneo es $\le1/\log n$ con probabilidad $1-o(1)$ como en B-380 B §2. Elegir los mínimos estimados para $S$. Sea $\delta$ la media ponderada de estos mínimos estimados más $1/\log n$. Entonces $\mu((1+m_L)^{-1})\le\delta=o(1)$.

* **Dilución calculable.** En cada lista no vacía, independientemente, con probabilidad $\rho=\min(1,\sqrt\delta)$ elegir una clase uniforme y en el resto usar la selección barata. Si $Z$ cuenta en $x$ los aciertos de las clases sorteadas uniformemente, entonces
$$
 \mathbb E[(1+D_T)^{-1}]\le\int_0^1\mathbb E[(1-z)^Z]\,dz
 \le\int_0^1 e^{-z\rho m_L(x)}\,dz\le\frac{2}{\rho(1+m_L(x))}.
$$
Integrar bajo $\mu$ cuesta a lo sumo $2\delta/\rho$. Cambiar las clases respecto de la selección barata añade a la pérdida normalizada en esperanza a lo sumo $\rho(s_T+\#T/n)=o(1)$. Markov demuestra las dos conclusiones. No se afirma que estas clases nuevas procedan de una cobertura crítica.

## 7. Control y límite

`control.py` comprueba los exponentes de §§3–4 y, en un ejemplo fuera de las bandas de $228$ sitios, el telescopado y (B2) para ocho elecciones y seis órdenes. Recorre 64 árboles de elecciones con pesos proporcionales a potencias enteras de dos, que permiten comprobar con fracciones la media de la razón de probabilidades y la cota del segundo momento. Al ejecutar `python3 control.py` y `python3 -O control.py` se obtiene `CONTROL_OK elecciones=8 órdenes=6 árboles=64 cambios=32`, código 0. Con `--self-test` en ambos modos se omite la normalización de la razón y se obtiene `VIOLATION: la razón conjunta pierde su media uno`, código 10. Estos ejemplos solo contrastan identidades finitas.

El paso aritmético pendiente para (L) es excluir $\widehat m\to0$ con listas universales a lo largo de entradas con $M(P)\to0$. El §6 reduce la información necesaria en las ventanas críticas. Para excluirlas faltaría impedir que el promedio de listas haga pequeños los mínimos de $B_r(z)$ en casi toda la masa de $S$. Ninguno de los dos argumentos da de por sí una mejora de $1/e$.
