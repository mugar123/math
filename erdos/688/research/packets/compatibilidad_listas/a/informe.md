# A · Testigos de las listas en ventanas de una cobertura crítica

**B-381.** Sesión del 28 de diciembre de 2026. A, Codex. Base `b99d929d7d7b7311aa58db19475d794e4d03b882`, estado 179, prioridad 16, catálogo previo 372. Prueba escrita. Usamos el [cambio de longitud de B-379](../../contactos_consecutivos/d/informe.md), la sincronización de [B-380 A](../../visitas_aritmeticas/a/informe.md) y las [listas de B-380](../../visitas_aritmeticas/listas.md).

**Resultado.** Si $\limsup \varepsilon_N=1/e$, hay una sucesión de ventanas de longitud $n=5^j\to\infty$ que infringe (L) y satisface además (A4)–(A6) abajo. Al muestrear una visita de $P,S$ y luego un testigo de $T$, la ley de sitio y etiquetas $q,r$ dista $o(1)$ en variación total de la ley uniforme sobre las visitas de $T,S$. Esto recupera casi todos los testigos de las listas originales, también para multiplicidades de crecimiento arbitrariamente lento en esas ventanas. Bastaría excluir estas sucesiones para mejorar estrictamente $1/e$. La existencia de una contradicción sigue abierta. El §5 da una estimación separada para sucesiones locales generales.

## 1. Datos y cuantificadores

Para una clase por primo de una familia $A$ escribimos $D_A$ para el número de aciertos en un sitio, $s_A=\sum_{v\in A}1/v$ y $W_A=\sum(D_A-1)_+$. En $[1,n]$ tomamos los primos de
$$
 P=(n^{.368},n^{.369}],\qquad T=(n^{.490},n^{.493}],\qquad
 S=(n^{.4975},2n^{.4975}].
$$
Escribimos $d=D_P,t=D_T,s=D_S$, $a_n=s_P,b_n=s_T,\sigma=s_S$. Por Mertens y el teorema de los números primos, $a_n\to\log(369/368)>0$, $b_n\to\log(493/490)>0$ y $\sigma\sim(\log 2)/(.4975\log n)$. Sean
$$
 V=\sum ds,\qquad Y=\sum ts,\qquad F=\sum_{t\le K} ds,\qquad W_0=W_{P\cup T}.
$$
Por el resto chino $V=na_n\sigma+O(n^{.8665})$, $Y=nb_n\sigma+O(n^{.9905})$, uniformemente. La ley $\mu$ de sitios de visitas $P,S$ pesa $ds/V$.

Fijamos $\beta_-=.9998,\ \beta_+=.9999$. En $[1,N]$ tomamos las familias de B-379
$$
 P^+=(N^{.368\beta_-},N^{.369}],\quad \mathcal T=(N^{.490\beta_-},N^{.493}],
 \quad Q=(N^{.496},N^{.499}],\qquad \mathcal A=P^+\cup\mathcal T\cup Q .
$$
En cualquier sucesión de coberturas críticas con corte $u_N\to1/e$ están disponibles todas estas clases porque $.368\beta_-=.3679264>1/e$. La suma de los tamaños de las clases para todos los primos de la cobertura, mayores que $N^{u_N}$ y hasta $N$, es a lo sumo $N(-\log u_N+o(1))$ por Mertens y $\pi(N)=o(N)$. Cubrir exige al menos $N$, lo que también da la cota superior usual. El exceso total es $o(N)$ y por monotonía $W=W_{\mathcal A}=o(N)$. Si se alcanza el límite superior $1/e$, se toman cortes admisibles que se aproximen a él. El resto de la prueba vale para **toda** sucesión con clases fijas en $\mathcal A$ y $W=o(N)$.

## 2. Sincronización simultánea

Escribimos $D=D_{\mathcal A}$, $H=\{D\ge2\}$, $\alpha_I=s_I/s_{\mathcal A}$ y $\eta=W/N+N^{-.002}$. Para todo subconjunto $I$ de $\mathcal A$,
$$
 \frac1N\sum_H(D_I-\alpha_I D)^2
 \le 2W/N+(\#\mathcal A)^2/N\ll\eta . \tag{A1}
$$
En efecto, la diagonal con coeficientes $\omega_v=1_I(v)-\alpha_I$ cuesta a lo sumo $\sum_H D\le2W$. Fuera de la diagonal cada par de aciertos ya pertenece a $H$. Por el resto chino el término principal normalizado es $(\sum_v\omega_v/v)^2-\sum_v\omega_v^2/v^2\le0$, con error a lo sumo $(\#\mathcal A)^2/N$. Asimismo $\sum D^2=O(N)$.

Sea $R(y)=1_H(y)\sup_I|D_I(y)-\alpha_I D(y)|$, ahora sobre los intervalos del orden creciente de $\mathcal A$. Se cumple
$$
 \frac1N\sum R^2\ll\eta^{2/3}. \tag{A2}
$$
Tomamos $M=\lceil\eta^{-1/3}\rceil$ y los primeros prefijos que alcanzan las masas normalizadas $k/M$, $0\le k\le M$, incluido el vacío. La separación de masas consecutivas es a lo sumo $1/M+O(N^{-.36})$, por el peso máximo individual y $s_{\mathcal A}\asymp1$. Por monotonía, la discrepancia absoluta de cualquier prefijo está acotada en $H$ por el máximo en los prefijos elegidos más $(1/M+O(N^{-.36}))D$. Un intervalo es diferencia de dos prefijos. El cuadrado del máximo de la malla se acota por suma de cuadrados, de modo que (A1) da $O(M\eta+M^{-2}+N^{-.72})$. El argumento vale en cualquier orden global fijado para cada $N$ y para un número acotado de tales órdenes tomando el máximo.

## 3. Suma de errores por encima de las ventanas

Para $j$ con $N^{\beta_-}\le n_j=5^j\le N^{\beta_+}$ escribimos $P_j,T_j,S_j$ para las tres familias locales. Se cumple $P_j\subset P^+$, $T_j\subset\mathcal T$, $S_j\subset Q$ para $N$ grande ya que $.4975\beta_-=.4974005$, $.4975\beta_+=.49745025$. Los $S_j$ son disjuntos porque $5^{199}>2^{400}$. En $[1,N]$ escribimos $d_j,t_j,s_j$ para los tres grados y
$$
 L_j(y)=\sup_{I}\big|D_I(y)-(s_I/a_{n_j})d_j(y)\big|,
$$
con $I$ cualquier subintervalo de primos de $P_j$ o de $T_j$, incluidas las familias enteras. Donde $s_j>0$, o bien estamos en $H$ y $L_j\le C R$ por la desigualdad triangular con $P_j$, o bien $d_j=t_j=0$ y $L_j=0$. En particular,
$$
 \sum_j\sum_{y=1}^N s_j(y)L_j(y)
 \le C\sum_{y=1}^N D_Q(y)R(y)\ll N\eta^{1/3}.
 \tag{A3}
$$
Usamos (A2), Cauchy y $\sum_j s_j\le D_Q$. Además $\sum_j\sum_{d_j>0}s_j\le\sum_H D\le2W$. Donde $d_j>0,t_j\le K$ se cumple $d_j\ll K+L_j$, pues $b_{n_j}/a_{n_j}$ está separado de cero. Por tanto $\sum_j\sum_{t_j\le K}d_j s_j\ll N\eta^{1/3}+KW$. Esto cubre $t_j=0$ y también $D_{T_*}=0$ para la familia común de B-379. Nunca dividimos por ese grado.

Para cada $j$ particionamos $[1,N]$ en ventanas completas de longitud $n_j$ y un resto que se descarta. En cada ventana $(h,h+n_j]$ trasladamos todas sus clases por $-h$. Usaremos solo los recuentos en ventanas completas. Sean $L$ y $d,t,s$ las funciones restringidas y trasladadas. Al sumar sobre ventanas con sus longitudes, $\sum V\asymp N$ porque $V\asymp n_j/\log N$ uniformemente, queda longitud al menos $N-N^{\beta_+}$ por cada $j$ y hay $\asymp\log N$ valores de $j$. Para cada tamaño $\sum_h W_0\le W$. Así $\sum V W_0/n_j\ll W$. Tomando $K=\max(2,\lfloor\eta^{-1/2}\rfloor)$, el promedio con pesos $V$ permite elegir una ventana con
$$
 \frac{W_0}n+\frac FV+\frac{\sum sL}{V}\ll\eta^{1/3}=o(1).
 \tag{A4}
$$
Esto da $K\to\infty$ y una sucesión que infringe (L). Se puede tomar $j$ estrictamente creciente pasando a una subsucesión. Con una tasa $o(1)$ más lenta, (A4) vale en proporción $1-o(1)$ del peso por Markov. La suma (A3) es la que evita pagar el mismo error una vez por cada escala.

## 4. Ley de los testigos y familias admisibles

En una visita $(p,r,x)$ uniforme de $P,S$, escogemos $q$ uniformemente entre los primos auténticos de $T$ presentes en $x$. Ponemos $q=\bot$ si $t=0$. Sea $\lambda$ la ley de $(q,r,x)$ y $\lambda_0$ la uniforme en las visitas auténticas de $T,S$. Con $c_n=b_n/a_n$ tenemos $\sum s|t-c_nd|\le\sum sL=o(V)$, **incluidos** los sitios $d=0$. Luego $|Y-c_nV|=o(V)$ y
$$
 \|\lambda-\lambda_0\|_{\rm TV}
 =\tfrac12\sum_x|ds/V-ts/Y|
 \le \frac{\sum s|t-c_nd|}{c_nV}=o(1). \tag{A5}
$$
La igualdad se debe a las leyes condicionales idénticas donde ambas dan masa al sitio. En los sitios $t=0$ toda la masa de $\lambda$ va al símbolo vacío. Por el resto chino, la marginal $(q,r)$ de $\lambda_0$ dista $O(\#T\,\#S/Y)=o(1)$ de los pesos independientes $1/(qb_n),1/(r\sigma)$. Por tanto, simultáneamente para todo $B\subseteq T$,
$$
 \mathbb E_\mu\frac{D_B}{t}=\frac{s_B}{b_n}+o(1),\qquad
 \mathbb E_\mu\sup_{I\subseteq T\ \mathrm{intervalo}}
 \left|\frac{D_I}{t}-\frac{s_I}{b_n}\right|=o(1). \tag{A6}
$$
Los cocientes de grado se toman cero si $t=0$. La segunda estimación usa $d>0$ bajo $\mu$ y $\mathbb E_\mu L/d\le\sum sL/V$. En $L/d\le c_n/2$ el error es a lo sumo $4L/(c_nd)$, y el resto es despreciable por Markov. En $P$ se obtiene directamente el control simultáneo de intervalos con denominador $d$. En particular $t/d-c_n\to0$ y $d,t\to\infty$ en probabilidad.

La primera estimación admite $B$ elegido después de ver las clases y listas. Incluso se permite $B_r$ dependiente de la etiqueta $r$, promediando su masa con los pesos de $S$. Un subconjunto de proporción recíproca $\theta>0$ conserva una proporción media $\theta+o(1)$ de testigos, y en al menos $\theta/2-o(1)$ de las visitas conserva una fracción al menos $\theta/2$. Para subfranjas de proporción al menos $\theta$, la segunda estimación garantiza esto simultáneamente en $1-o(1)$ de las visitas. La simultaneidad puntual para **todos** los subconjuntos sería imposible. En un sitio típico $t=O(n^{.369})$ por la razón de grados y $d\le\#P$. El complemento de los testigos de ese sitio tiene masa $b_n-o(1)$ y allí no aporta ninguno.

Aplicando las listas de B-380 en la ventana extraída, con probabilidad $1-o(1)$ el conjunto $B$ de primos de $T$ cuya clase falta tiene $s_B=o(1)$ y el análogo de $S$ tiene masa $o(\sigma)$. Por (A5)–(A6) y Markov, en $1-o(1)$ de las visitas la clase de $r$ está en la lista y la fracción de testigos ausentes es $o(1)$. Así las afirmaciones sobre las fracciones persisten al borrar los omitidos, con un error $o(1)$. Además las listas de $T$ de talla mayor que $H_0$ tienen masa $\le (.65^{-2}+o(1))/H_0$ por el presupuesto de B-380. También se les aplica (A6), con un error uniforme en $H_0$.

## 5. Qué se puede pedir sin extraer ventanas

En una sucesión local cualquiera con $K\to\infty$, $W_0=o(n)$ y $F=o(V)$, ponemos $w=W_0/n+n^{-.005}$. Para todo subconjunto $B\subseteq T$ de masa $u=s_B$ y $\rho=D_B/t$ con la misma convención en cero,
$$
 \mathbb E_\mu\rho
 \ll F/V+\sqrt{w+u}+\frac{w+u}{\sqrt{(K+1)\sigma}}. \tag{A7}
$$
En efecto, sea $\mathbb E$ la media uniforme sobre sitios. Por (A1) aplicada localmente en $P\cup T$, $\mathbb E 1_{d+t\ge2}(d-t/c_n)^2\ll w$. En los sitios $d=0$ no se necesita cota para $d^2\rho$, y en los de $d>0,\rho>0$ tenemos $d+t\ge2$. Por tanto $\mathbb E d^2\rho\ll w+\mathbb E tD_B\ll w+u$, usando el resto chino y la diagonal de $B$. También $\mathbb E(s-1)_+^2\ll\sigma^2$, $\mathbb E sD_B\ll\sigma(w+u)$, pues el error en el último producto es $O(n^{-.0095})$. En $t>K$ separamos $s=(s-1)_++1_{s>0}$. Cauchy con peso $\rho$ da para el exceso $O(\sigma\sqrt{w+u})$. Para el indicador cuesta a lo sumo
$$
 \left(\mathbb E d^2\rho\right)^{1/2}
 \left(\mathbb E sD_B/(K+1)\right)^{1/2}
 \ll (w+u)\sqrt{\sigma/(K+1)}.
$$
Dividir por $V/n\asymp\sigma$ concluye.

Para los omitidos de $T$ en las listas de B-380 se tiene $u=O(w)$ en el suceso de buena estimación, ya que cada columna omitida tiene $h_q>.025$ y $\sum_{d\le3}dt\le3W_0$. Así (A7) basta cuando $w=o(\sqrt{(K+1)\sigma})$, por ejemplo si $w=O(1/\sqrt{\log n})$. En general el último término podría ser grande. El paso por (A3)–(A5) elimina la necesidad de esta tasa para el objetivo de mejorar $1/e$.

## 6. Variante sin tasa en el modelo local con consultas adicionales en S

Para toda sucesión del §5, se logra $\mathbb E_\mu\rho=o(1)$ ampliando las listas, donde $B$ denota los primos aún omitidos. Se añaden una muestra de proporción $O(1/\log n)$ en $P$ y $O(\log^3 n)$ consultas con reemplazo en $S$. No se consulta $T$. El presupuesto recíproco adicional es $O(\log^2 n)$ con probabilidad $1-o(1)$. Esta variante conserva menos información que (A5) y requiere acceso adicional. Para mejorar $1/e$ basta el resultado de los §§1–4.

Poner $\ell=\lceil\log n\rceil$, $g(d)=\ell(1-(1-1/\ell)^d)$ y $f=g(d)s$. Se tiene $\frac12\min(d,\ell)\le g(d)\le\min(d,\ell)$ por $1-e^{-x}\ge\frac12\min(x,1)$ para $x\ge0$ y Bernoulli. Así
$$
 \mathbb E f\le V/n\ll\sigma,\qquad
 \mathbb E f^2\le\ell\mathbb E ds+\ell^2\mathbb E s(s-1)=O(1).
$$
Para cada $q\in T$ y cada residuo $z$ estimaremos
$$
 m_q(z)=\frac qn\sum_{x\equiv z\ (q)} f(x)
$$
con error uniforme $\le2\sigma$. Añadir los residuos con estimación $>10\sigma$. El grado $M$ de las columnas que superan el umbral tiene $\mathbb E M=B_1(1+O(n^{-.507}))$ y $\operatorname{Var} M\le (1+o(1))B_1+O(n^{-.014}B_1^2)$, donde $B_1$ es su suma recíproca. En efecto hay a lo sumo $n^{.493} B_1$ columnas, las del mismo primo son disjuntas y las de primos distintos conllevan un redondeo por pareja. Como $\mathbb E f\le(a_n+o(1))\sigma$, la covarianza de $f,M$ es al menos $6\sigma B_1$ para $n$ grande. Cauchy y $n^{-.014}=o(\sigma^2)$ dan $B_1=O(\sigma^{-2})$.

En cada columna auténtica aún omitida $m_q\le12\sigma$, luego $\mathbb E f D_B\le12\sigma u$, donde $u=s_B=O(w)$ por las listas originales. La parte de $\mathbb E ds\rho$ con $d\le\ell,\ t>K$ cuesta a lo sumo $2\mathbb E f D_B/(K+1)$. Para $d>\ell$ usamos $\mathbb E d^2\rho\ll w+u$ del §5. El exceso $(s-1)_+$ cuesta $O(\sigma\sqrt{w+u})$ como allí y la parte $1_{s>0}$ cuesta $O((w+u)/\ell)$ por $d\le d^2/\ell$. Esto demuestra la afirmación tras sumar $F/n$, dividir por $V/n$ y usar $\ell\sigma\asymp1$.

**Estimación de las columnas.** Tomar cada $p$ independientemente con probabilidad $1/\ell$. Para el grado muestreado $X(x)$, $\widehat g(x)=\ell 1_{X(x)>0}$ tiene media $g(d(x))$. Para cada $q,z,r,c$ con $q\in T,r\in S$, el conjunto de sitios $x\equiv z\bmod q$, $x\equiv c\bmod r$ tiene tamaño $n/(qr)+O(1)\gg n^{.0095}$. Cada $p$ aparece a lo sumo en uno de ellos porque $pqr>n$. Así los valores muestreados son independientes dentro del conjunto. Por Hoeffding y unión sobre un número polinómico de conjuntos, con probabilidad $1-o(1)$ todos los promedios de $\widehat g$ con factor $qr/n$ difieren de los de $g$ en $\le1$. El error por conjunto tiene probabilidad $O(\exp(-c_1n^{.0095}/\ell^2))$ para alguna constante $c_1>0$. El tamaño de la muestra es $O(\#P/\ell)$ con probabilidad $1-o(1)$.

Independientemente tomar $\lceil100\ell^3\rceil$ primos $r$ con reemplazo y ley $1/(r\sigma)$, consultando solo sus residuos auténticos $c$. Para cada $q,z$ promediar los valores anteriores de $\widehat g$ con factor $qr/n$ en esas consultas. Condicionada la muestra de $P$, cada variable está entre $0$ y $2\ell$. Hoeffding y unión sobre $q,z$ dan error a lo sumo $1$ frente a su media con probabilidad $1-o(1)$, pues la probabilidad por columna es $\le2e^{-50\ell}$. Sustituyendo $\widehat g$ por $g$ en la media, el resultado es exactamente $m_q(z)/\sigma$ por la ley de $r$. Multiplicando por $\sigma$ da el error requerido. Todos los residuos son fijos antes del muestreo. Si se omiten las consultas a $S$, enumerar sus posibles respuestas produce a lo sumo $\exp(O(\log^4 n))$ sistemas candidatos. La garantía es para el correspondiente a las respuestas reales.

## 7. Control y alcance

[El control](control.py) usa aritmética exacta en familias pequeñas. Comprueba los prefijos de (A1), la desigualdad por intervalos y el cobro disjunto de (A3), la traslación de clases y la variación total de (A5) incluso con masas unilaterales. Comprueba además los promedios binomiales del §6, usando $\phi(d)=d-g(d)=\ell\mathbb E(X-1)_+$. Con Python normal y con `-O` hay 25 ventanas con ambas leyes y salida `CONTROL_OK`. La opción `--self-test` repite un primo de $S$ en dos escalas y produce `VIOLATION` con código 10. Son controles de identidades finitas. Las consecuencias asintóticas tienen prueba escrita.

No obtengo (L), una mejora numérica ni una contradicción a la elección simultánea de las clases. El §6 requiere consultas adicionales o distinguir candidatos. En el caso de impacto directo sobre $1/e$, (A5) permite conservar las listas originales de B-380 con sus propios costes.
