# B-380 · B. Una criba con signos para leer el mínimo con pocas clases

Codex, 28 de diciembre de 2026. **Resultado de autor.** Se recupera el mínimo de (L) con error $o(n/\log n)$ observando $O(\log^3 n)$ etiquetas de $P$ y una proporción $O_K(\log\log n/\log n)$ de $T$. El error vale simultáneamente para todas las columnas de $S$ en la escala correspondiente. Se permiten grados arbitrarios. El ahorro es en las clases que se consultan. **No se obtiene el límite inferior de (L).** El §3 explica un coste inevitable al quitar los signos.

## 1. Pregunta y estimador

Sigo (L) de `research/packets/contactos_consecutivos/informe.md`, SHA-256 `74a4c70d6a7d0cf1e69367fb26d2c8c555b2d0d84157030ee8823504b3629455`. En $I=[1,n]\cap\mathbb Z$, $P,T$ son las bandas de exponentes $(.368,.369]$, $(.490,.493]$ y $S$ los primos en $(n^{.4975},2n^{.4975}]$. Fijamos una clase por primo de $P,T$ antes del sorteo. $D_A$ es el grado y $s_A=\sum_{p\in A}1/p$. Con $K\ge2$ entero fijo escribo
$$
 F_r(b)=\sum_{x\in I,\ x\equiv b\ (r)}D_P(x)1_{\{D_T(x)\le K\}} .
$$
Se pide $\sum_{r\in S}\min_b F_r(b)\gg n/\log n$ si $\sum_I(D_P+D_T-1)_+\le\tau n$ para cierto $\tau>0$ en todas las potencias de cinco grandes. Mi ensayo conserva una sola clase por cada $r$ y usa las coincidencias en los sitios enteros. El teorema de aproximación vale para todo $n$ grande, sin premisa sobre la pérdida.

Pongo $u=2(K+3)\log\log n$, $t=200u/\log n$, $v=(1-t)/t$, suponiendo $0<t<1/2$. Se conserva cada primo de $T$ independientemente con probabilidad $t$, **con toda su clase**. Sea $X(x)$ su grado muestreado. Para $L$ de ley de Poisson de media $u$ defino la función determinista
$$
 G(h)=\sum_{j=0}^{\min(h,K)}
 \binom hj t^{-j}(-v)^{h-j}\Pr(L\ge h-j).
 \tag{B1}
$$
La idea de suavizar la inversión binomial procede del método de Good y Toulmin para especies no observadas y de su suavizado por Orlitsky, Suresh y Wu (*Optimal prediction of the number of unseen species*, 2016, referencia conceptual). A continuación doy la demostración necesaria para el umbral entero.

Se toman además $m=\lceil 64\log^3 n\rceil$ primos $p_i$ de $P$ con reemplazo, de forma independiente, de ley $1/(s_P p)$ y con sus clases verdaderas. Escribo $R(p,a;r,b)$ para los sitios de $I$ en ambas clases y $a_p$ para el residuo de $p$. El estimador es
$$
 Z_r(b)=\frac{n s_P}{r m}\sum_{i=1}^{m}\frac{p_i r}{n}
 \sum_{x\in R(p_i,a_{p_i};r,b)}G(X(x)).
$$

**Proposición.** Con probabilidad $1-o(1)$ se conservan a lo sumo $2t\,\#T$ primos de $T$ y
$$
 \max_{r\in S,\ b\bmod r}\frac{r}{n s_P}|Z_r(b)-F_r(b)|
 \le \frac{3}{\log n}.
 \tag{B2}
$$
La probabilidad de error es uniforme para cada entrada fijada. No se afirma que sirva un mismo sorteo para todas las entradas. Por Mertens y el teorema de los números primos, $s_P\asymp1$ y $s_S\asymp1/\log n$. Entonces incluso la suma de los errores máximos es $O(n/\log^2 n)$. Se puede minimizar después de consultar la muestra.

## 2. Prueba

Si $X$ es binomial de parámetros $d,t$, el sumando $j$ de (B1), entendido como cero si $X<j$, tiene esperanza cero para $d<j$ y uno para $d=j$. Para $d>j$, separando los $j$ aciertos y usando $\sum_{k\le l}(-1)^k\binom{d-j}k=(-1)^l\binom{d-j-1}l$, la esperanza es
$$
 \binom dj(1-t)^{d-j}e^{-u} L_{d-j-1}(u),\qquad
 L_a(u)=\sum_{l=0}^a\binom al\frac{(-u)^l}{l!}.
 \tag{B3}
$$
Para ver $|L_a(u)|\le e^{u/2}$, con $c=\sqrt u$ y $d\mu=e^{-|z|^2}dA(z)/\pi$ en el plano complejo se tiene
$$
 a! L_a(u)=\int\bar z^a(z-c)^a e^{cz}\,d\mu .
$$
Expandir y usar $\int\bar z^a z^h\,d\mu=1_{a=h}a!$ por polares. La integración término a término está dominada por un polinomio en $|z|$ por $e^{c|z|}$. Los dos factores de Cauchy tienen normas cuadradas $a!$ y $e^u a!$, la segunda trasladando por $c$. Como $\binom dj (1-t)^{d-j}\le t^{-j}$ por la probabilidad binomial, el sesgo absoluto de (B1) respecto de $1_{\{d\le K\}}$ es $O_K(t^{-K}e^{-u/2})=O_K(\log^{-3}n)$ uniformemente en $d$.

Además, $\binom hj\le2^h$ y $(2v)^k\Pr(L\ge k)\le E(2v)^L$ dan
$$
 \sup_h |G(h)|\le (K+1)(2/t)^K e^{u(2v-1)}\le n^{.02}
$$
eventualmente, pues $2u/t=(\log n)/100$.

**Paso aritmético.** Para cualesquiera $p,r,a,b$, el tamaño de $R=R(p,a;r,b)$ es $Y+O(1)$, $Y=n/(pr)\gg n^{.1335}$. Cada $q\in T$ acierta en **a lo sumo un** sitio de $R$, pues $pqr>n$. De ahí que los $X(x)$ para $x\in R$ sean independientes, aunque las clases de $T$ se hayan fijado con pleno conocimiento de las otras. Los sorteos usados por distintas progresiones pueden coincidir.

Para variables independientes en $[-A,A]$ la probabilidad de un error $z$ en la suma de $N$ términos es a lo sumo $2e^{-z^2/(8NA^2)}$. En efecto, para cada variable centrada, de módulo $\le2A$, la cuerda de la exponencial acota la media exponencial por $\cosh(2A\lambda)\le e^{2A^2\lambda^2}$. Se multiplica y optimiza para ambos signos. Con $z=Y/\log n$, $A=n^{.02}$, el exponente en módulo es $\gg n^{.0935}/\log^2 n$. Por unión sobre un número polinómico de progresiones y (B3), a la vez en **todos** $p,r,a,b$,
$$
 \left|\frac1Y\sum_{x\in R}\left(G(X(x))-1_{\{D_T(x)\le K\}}\right)\right|
 \le 2/\log n
 \tag{B4}
$$
con probabilidad $1-o(1)$. La cota del tamaño de la muestra de $T$ sale de Chebyshev porque $t\,\#T\to\infty$.

Queda muestrear en $P$ las cuentas verdaderas $Y^{-1}\sum_{x\in R}1_{\{D_T(x)\le K\}}$, que están en $[0,2]$. Su esperanza al elegir $p$ es $rF_r(b)/(n s_P)$. Restar uno las sitúa en $[-1,1]$. La misma cota con $N=m$, $A=1$ y $z=m/\log n$ deja error de probabilidad $\le2n^{-8}$ por columna. La unión sobre $r,b$ y (B4) dan (B2). En particular, los primos de $P$ solo se sortean para recuperar una media de cantidades acotadas.

**Varios cortes.** (B2) vale incluso simultáneamente para $2\le K\le K_*$ con $K_*=o(\log n/\log\log n)$, entero $\ge2$. En $t,u$ se usa $K_*$ y en (B1) se suma hasta el corte solicitado. En efecto $(K_*+1)(2/t)^{K_*}=n^{o(1)}$, y el sesgo queda acotado por $2t^{-K_*}e^{-u/2}\le2/\log^3 n$ al sumar la progresión geométrica. Ambas uniones de probabilidades toleran el factor extra $K_*$. Esto permite examinar grados de crecimiento lento. La interpretación de (L) mantiene el corte fijo.

## 3. Qué cuesta separar los signos

Vuelvo a $K$ fijo. Para cualquier función $A(h)$ cuya esperanza bajo $\mathrm{Bin}(d,t)$ aproxime $1_{\{d\le K\}}$ con error $o(1)$ en $0\le d\le K+1$, se tiene
$$
 t^{K+1} A(K+1)=-1+o(1).
 \tag{B5}
$$
En efecto, para $a_d=E A(\mathrm{Bin}(d,t))$ invertir el triángulo da
$t^l A(l)=\sum_{d=0}^l\binom ld (t-1)^{l-d}a_d$. Se comprueba sustituyendo y sumando el binomio. En $l=K+1$ la parte principal es $t^{K+1}-1$. En particular (B5) se aplica a (B1).

**Contraste con clases enteras.** Fijar primero clases cualesquiera de $P,T$ y subfamilias no vacías $P',S'$ con $\#P'\,\#S'\le n^{.35}$. Se pueden elegir los $b_r$ de $S'$, comunes para todos los $p$, y cambiar $o(n)$ incidencias de $T$ mediante clases genuinas para que en *cada* sitio de las trayectorias seleccionadas se tenga $D_T=d=\lfloor t^{-1/2}\rfloor$. La pérdida inicial cambia en $o(n)$, de modo que se preserva la hipótesis secuencial de pérdida $o(n)$ si se disponía de ella.

Para cada $r$ elegir $b_r$ con $\sum_{p\in P'}\sum_{x\in R(p,a_p;r,b_r)}D_T(x)$ a lo sumo su promedio. El promedio es $r^{-1}\sum_{p\in P'}((n/p)s_T+O(\#T))\ll \sum_{p\in P'} n/(pr)$ por el resto chino. La unión $V$ de sitios tiene tamaño $O(n^{.35+.1345})$ y al principio la tocan a lo sumo otros tantos primos. Asignar a cada $x\in V$ un grupo propio de $d$ primos de $T$ que no dividan ninguna diferencia $x-y$ para $y\in V$ distinto. Hay a lo sumo $2|V|$ exclusiones por sitio porque $n^{3(.490)}>n$. Se dispone de $\#T\asymp n^{.493}/\log n$ primos, suficientes incluso descontando $d|V|$ ya usados. Esas clases pasan por su propio sitio. Cada primo restante que tocaba $V$ se mueve a un residuo que lo evita, posible por $|V|<n^{.490}$. El coste es $O(d\,n^{.4845}n^{.510})=o(n)$.

En cada trayectoria la fracción con $X(x)=K+1$ se concentra en torno a
$$
 \binom d{K+1}t^{K+1}(1-t)^{d-K-1}\asymp_K t^{(K+1)/2}.
$$
El argumento de (B4) permite error inferior a la mitad de esa probabilidad simultáneamente. Por (B5) la media de la parte negativa de $G$ supera entonces un múltiplo de $t^{-(K+1)/2}$ en cada trayectoria, aunque la media firmada es $o(1)$ por (B4). Así los costes separados pueden divergir incluso en los enteros. Las parejas seleccionadas suman $O(n^{.4845})$ visitas. Este ejemplo local no refuta el objetivo a escala $n/\log n$.

## 4. Comprobaciones y límite

Base local `c1621ccf0ad643e8bd4fd43069f14e6a1e86197a`, versiones 179/16/370. Reserva `f3bd24f376a167c43ddcf30b71b60054d5637a16`, versiones 179/16/371. En esa copia común antes de integrar pasaron `git diff --check` y `python3 -B tools/check_public.py`, con 3373 archivos. No ejecuté Lean. El primer tanteo de listas por varianza coincidía en parte con B-196 §§1–2 y B-204 §2, relativos al pago de varias opciones de clase. El resultado que conservo reconstruye el perfil de cada opción con una muestra común. Las pruebas están aquí. La revisión de los antecedentes históricos fue parcial.

El control `control.py`, SHA-256 `337764c5ffe6d4f9f262f054ee41e38fa0edb1a2049b7700cef9fc54debd10e4`, contrasta (B3) separando los coeficientes de $1,e^{-5}$ y la inversión triangular exacta de (B5). En $n=420$, $P=\{3,5\}$, $T=\{7,11,13,17,19\}$ y $S=\{23,29\}$ verifica la ley conjunta en cada trayectoria enumerando las 32 muestras de $T$ con $t=1/3$. Es un caso finito externo a las bandas. Ejecuté `python3 control.py` y `python3 -O control.py`, con salida `CONTROL_OK identidades (57, 6) trayectorias (416, 1680)` y código 0. Añadir `--self-test` en ambos modos cambia el signo de la inversión y produce `VIOLATION: signo de la criba en (B3)`, código 10.

**Decisión.** (B2) admite minimizar la suma agregada con una muestra común, pero sigue pendiente estimar desde abajo su valor firmado. Una muestra arbitraria elegida por un adversario tampoco tiene la garantía probabilística. Faltaría controlar conjuntamente las cancelaciones en (B1) para una proporción positiva del peso de $S$ usando la pérdida pequeña. La sesión termina sin ese paso y sin cambio de la cota $1/e$.
