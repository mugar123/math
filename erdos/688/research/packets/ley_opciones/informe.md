# B-284 · Leyes casi uniformes y regularidad de las opciones por centro

Codex, producción `ley_opciones`, lote 151, 27 de diciembre de 2026 UTC. Base `c7661cb6323ab7c059497b52005558fba257c9fd`, copia `2e514ffaf7a617939c7cf4b6c0e5b4791b030ea2`, versiones de la copia **100/13/197**. Clave de reserva `d20d9e9db8bfeeb7d769bbfc7a84a66d7226633bcb53c2ebbc185c7d14d47ca6`. Prueba escrita de autor, para revisión independiente.

**Resultado parcial.** Para el prefijo fijo de [B-280 §1.1](../ofertas_reales/informe.md) la energía de cualquier ley tiene una descomposición en cuadrados que impide obtener el déficit buscado por minimización sola. Un precio recíproco óptimo da algo más. Con una ley que conserva una proporción $1-o(1)$ de la uniforme en **cada** opción, casi todo primo del prefijo satisface en **todas** sus opciones una prueba común por cada primo bajo, salvo una masa pequeña de estos últimos. La ley uniforme sirve directamente para listas pequeñas o unitarias. Hay una sola palabra de longitud $n^{0{,}371+o(1)}$ para la prueba de un compañero, o $n^{0{,}436+o(1)}$ para la de dos. No se pierde una potencia al consultar todas las opciones. Preciso el orden de las excepciones en §4.

En §5 obtengo el segundo momento que se pedía en B-280 §7.3 para centros enteros de módulo $O(n^{1+\xi})$, $0\le\xi<0{,}0004$, usando **toda** $P$. También funciona para centros racionales de la altura indicada en §5. Con una subbanda de masa fija se admite cualquier $\xi<0{,}0016$ para excluir opciones. El orden de los primos asignados a cada centro es libre. Hay una versión para máscaras y uniones adaptativas de intervalos de índices. Esta última excluye, sin tasa de pérdida, catálogos de tamaño potencia en los que los aciertos se pueden localizar en pocos intervalos cortos. Sigue faltando controlar las listas con centros e índices sin restricciones. **No se obtiene un margen sobre $1/e$.**

## 1. Hipótesis y cuestión de la ficha

Escribo $I=[1,n]\cap\mathbb Z$, $\mathbb E f=n^{-1}\sum_{x\in I}f(x)$, $\ell=\log n$. Se usan todos los primos de las bandas
$$
 S=(n^{0{,}368},n^{0{,}369}],\qquad
 P=(n^{0{,}4992},n^{0{,}4998}],\qquad
 Q=(n^a,n^b],\quad a=0{,}501,\quad b=0{,}502.
$$
Para un conjunto de primos $C$ sean $s_C=\sum_{p\in C}1/p$, $C_p=I\cap(a_p+p\mathbb Z)$ con **una** clase $a_p$ por primo, $D_C=\sum_{p\in C}1_{C_p}$, $U_C=1_{D_C>0}$ y $w_C=\mathbb E(D_C-U_C)$. Fijo las clases en $P\cup S$. Los primos altos se consultan mediante $K_q=n/q$, $X_{qz}=I\cap(z+q\mathbb Z)$ y $T_q f(z)=K_q^{-1}\sum_{x\in X_{qz}} f(x)$, $1\le z\le q$ usando $q$ para cero.

Las masas de las bandas de exponentes fijos $0<u<v$ tienden a $\log(v/u)$. Para recordar la precisión necesaria, la divisibilidad de $\binom{2k}{k}\le4^k$ por los primos de $(k,2k]$ y la suma en escalas de dos dan $\sum_{p\le t}\log p=O(t)$ y $\pi(t)\ll t/\log t$. En $\log(\lfloor t\rfloor!)=t\log t+O(t)$ las potencias $p^j$, $j\ge2$, cuestan $O(t\sum_{m\ge2}\log(m)/m^2)=O(t)$ y los redondeos para los primos cuestan $O(t)$. Así $\sum_{p\le t}(\log p)/p=\log t+O(1)$ y se concluye por sumación parcial.

Supongo $\rho\to0$, $\rho\ge\ell^{-1/100}$, $w_{P\cup S}=o(\rho^{10})$. Sean
$$
 \mathcal A_q=\{z:T_qU_P(z)\le\rho\},\qquad
 \mathcal B_q=\{z\in\mathcal A_q:T_q U_S(z)\le\rho^{10}\},\qquad
 M(x)=\sum_{q\in Q}1_{\{x\bmod q\in\mathcal A_q\}}.
 \tag{1}
$$
Se usan las listas completas, con las pruebas antes de todo borrado. Para §§2–4 supongo además $s_G=s-o(1)$ con $s=s_Q$, $G=\{q\in Q:\mathcal B_q\ne\varnothing\}$. Tomo los primeros primos de $G$ en orden creciente hasta alcanzar masa $\sigma=\sqrt{\rho s}$ y llamo $F$ a ese prefijo. Entonces $s_F=\sigma+O(n^{-a})$ y $\max F,|F|=n^{a+o(1)}$. Cada segmento hasta $n^{a+\theta}$ con $0<\theta<b-a$ fijo contiene masa separada de cero y $|F|\ge n^a s_F$. Fijo también
$$
 L=n^{0{,}064},\quad \alpha=n^{-0{,}249},\quad \gamma=\alpha\sigma,\quad
 H\subset I,\quad |H|\le n^{0{,}880},\quad
 E_{qz}\subset X_{qz},\quad |E_{qz}|\le n^{-0{,}061}K_q,\quad
 I_{qz}=1_{X_{qz}\setminus E_{qz}}.
$$
Para una ley $\pi_q$ en cada $\mathcal B_q$ del prefijo defino
$$
 Z_q=\sum_z\pi_{qz} I_{qz},\quad Z=\sum_{q\in F}Z_q,\qquad
 W=\{x\notin H:M\le L,\ D_S\ge\rho^{-9},\ Z\ge\rho^{-9}\}.
 \tag{2}
$$
Así $Z_q\le1$ y $Z\le M$. Las leyes y borrados se fijan antes del sorteo de clases independientes. Cuando se muestreen etiquetas se hará independientemente de las clases y entre sí. Las afirmaciones de §§2–4 valen también con $S$ sola, $w_S=o(\rho^{10})$ y $\mathcal A_q=\mathcal B_q=\{z:T_q U_S(z)\le\rho^{10}\}$, recalculando $M,G,F$.

**Ensayo y falsación.** Busqué una ley que hiciese fallar la segunda línea de B-280 (1b) incluso sin prohibiciones de parejas. Primero separé por tamaño de lista. Luego probé variaciones en un solo primo para minimizar el coste en los sitios donde el grado de $S$ es alto. La pregunta comprobable es si al imponer además la prueba individual en cada progresión $C_p\cap X_{qz}$ se pierde la posibilidad de consultar todas las opciones con una sola palabra. Distingo abajo lo probado para todas las leyes de lo que exige escoger una. Como contraste uso el caso de una opción y el patrón de B-280 §§2–6. En §5 pruebo otra obstrucción con $P$ solamente, para la que los tamaños individuales pueden ser arbitrarios. El criterio de parada parcial era aislar una obstrucción efectiva con orden libre y cuantificar por qué la selección general puede escapar.

**Relación con el objetivo.** Si hubiera elecciones con $w=w_{P\cup S\cup Q}\to0$, se tomaría $\rho=\max(w^{1/11},\ell^{-1/100})$. Para las clases altas originales $\mathbb E D_Q U_C\le w$, $C=P,S$, punto a punto antes de promediar el exceso conjunto. Como $1/(qK_q)=1/n$, Markov da masa ausente en $G$ a lo sumo $w/\rho+w/\rho^{10}=o(1)$. Excluir esta sucesión implicaría por extracción $w\ge\eta>0$ para toda elección y todo $n$ grande. En $\tau=\exp(-1-\eta/2)<1/e<0{,}368$ se incluirían las tres bandas. Todas las clases de los primos $n^\tau<p\le n$ sumarían $(1+\eta/2+o(1))n$ incidencias por las masas y el error $\le\pi(n)$. Restando el exceso quedarían al menos $(\eta/2-o(1))n$ huecos. Por monotonía, $\limsup \varepsilon_n\le\tau$. Esta deducción es condicional.

## 2. Cortes y minimización de la energía

Doy los controles que uso de B-280 §1. Para frecuencias distintas del círculo separadas por $\Delta$ y coeficientes en un intervalo de $N$ enteros se tiene
$$
 \sum_\theta\left|\sum_j c_j e^{2\pi i j\theta}\right|^2
       \le(\Delta^{-1}+13N)\sum_j|c_j|^2.
 \tag{3}
$$
Tras trasladar el intervalo a $[1,N]$, se acota el valor de $|f|^2$ en cada centro por la media en su arco de longitud $\Delta$ más la integral allí de $2|ff'|$. Los arcos tienen interiores disjuntos y Parseval y Cauchy dan $4\pi N\sum|c_j|^2$ para las integrales. La adjunta tiene la misma cota para el cuadrado de su norma, por dualidad del producto escalar.

Por el resto chino y la cuenta de clases simples, con $D=D_S$, $U=U_S$, se cumple uniformemente
$$
 T_qD(z)=s_S+O(|S|/K_q),\qquad
 \mathbb E D(D-1)=s_S^2+O(|S|^2/n+\textstyle\sum_{p\in S}p^{-2}).
 \tag{4}
$$
La segunda cuenta vale asimismo para $P$. Para cualquier grado $Y$ de a lo sumo una clase alta por primo, incluso con borrados o mezclas convexas, $\mathbb EY^2\ll n^{0{,}004}$, pues $qr>n$ para dos primos altos distintos. Para $M$ vale $\mathbb EM^2\ll n^{0{,}008}$. En efecto, $\mathbb E U_P\ge s_P-s_P^2+o(1)$ separa las clases de $\mathcal A_q$ de la media. En la variante de una banda se usa $U_S$. Con $f$ la indicadora correspondiente y $\widehat f(\theta)=n^{-1}\sum_{x\in I} f(x)e^{-2\pi i x\theta}$, Parseval en $z$ da
$$
 \frac1q\sum_z |T_q f(z)-\mathbb E f|^2
    =\sum_{h=1}^{q-1}|\widehat f(h/q)|^2 .
$$
En (3) se toma $\Delta=n^{-2b}$ y se obtiene $v_0=\sum_q|\mathcal A_q|/q\ll n^{0{,}004}$. Los coeficientes de $M-v_0$ en esas frecuencias tienen suma de cuadrados $\le v_0$ por el mismo Parseval. Aplicar la adjunta da el segundo momento anunciado y $\#\{M>L\}\ll n^{0{,}880}$.

Para la cola de $D$ uso [B-253 (1) y su alcance](../copias_filas/alcance.md), con [revisión escrita](../../reviews/lectura_copias/informe.md). Para $m$ primos en $(R,2R]$, $R\ge2$, $n<R^3$, una clase por primo, grado $d$ y $k=\lceil n/R^2\rceil$, el lema da
$$
 \sum_{x\in I} d(d-1)\min((d-2)_+,2k)\le24m^2\sqrt{mk}.
$$
En las franjas diádicas de $S$ desde $n^{0{,}368}$ se tiene $k\ge n^{0{,}262}$ y el segundo miembro es $O(n^{1/2}R^{3/2})\ll n^{1{,}0535}$. Sea $D_*=D1_{D\le n^{0{,}0576}}$. En la parte baja el cubo de cada grado parcial es a lo sumo un múltiplo constante de la suma de su término truncado y el grado. En la alta un bloque de grado $\gg D/\ell$ aporta $\gg D^2n^{0{,}0576}/\ell^3$ al término truncado. Sumando y usando Hölder en los $O(\ell)$ bloques,
$$
 \mathbb E D_*^3\le n^{0{,}0535+o(1)},\qquad
 \mathbb E(D-D_*)^2\le n^{-0{,}0041+o(1)}.
$$
Cruzar la cola con $Y$ cuesta $\le n^{-0{,}00005+o(1)}$. Para $H$ y $M>L$ la media de $D_*Y$ restringida se acota por Hölder con exponente $(2\cdot0{,}0535+3\cdot0{,}004-0{,}120)/6<0$. Para $D_*^2$ es $(2\cdot0{,}0535-0{,}120)/3<0$. Los borrados locales cuestan en $D_*$ a lo sumo $n^{0{,}0576-0{,}061}$ por fila normalizada. Las cotas de media con $Y$ valen para la suma de los costes máximos por primo ponderados por $1/q$, eligiendo una opción de coste máximo.

Escribo
$$
 B=\{x\notin H:M\le L,\ D\ge\rho^{-9}\},\qquad
 g_0=1_B(D-U)/s_S .
$$
Entonces $\mathbb E g_0^2=1+o(1)$. En efecto, $(D-U)^2=D(D-1)-(D-U)$, y en $D<\rho^{-9}$ la media del cuadrado es $\le\rho^{-9} w_S$. Los demás costes acaban de estimarse. Para toda ley $\mathbb E g_0Z=(1+o(1))\sigma$ por (4) y los cortes, ya que $\mathbb E U Z\le\rho^{10}s_F$ y el coste de $D<\rho^{-9}$ es $\le\rho s_F$. Al quitar $Z<\rho^{-9}$ de $\mathbb E1_B Z^2$ se pierde $\le\rho s_F=o(\sigma^2)$ y la diagonal por etiqueta en $W$ cuesta $\le\mathbb E U Z$. Por expansión del cuadrado,
$$
 \boxed{\quad \mathbb E1_W\sum_{q\ne r} Z_q Z_r
   =\sigma^2+\mathbb E(1_B Z-\sigma g_0)^2+o(\sigma^2).\quad}
 \tag{5}
$$
El error es uniforme en las leyes y borrados. En particular una ley que apenas pague la cuota debe aproximar en norma cuadrática el **mismo** perfil $\sigma g_0$.

Minimizar $\mathbb E1_B Z^2$ sobre los símplices da en el soporte de cada primo el mínimo, entre sus opciones, de $T_q(1_B I_{qz}Z)(z)$, por la derivada al mover masa de una opción a otra. La condición basta por convexidad. Aunque se use el funcional original con su corte variable en $W$, (5) impide que su ínfimo ahorre una proporción fija. Tampoco se gana recurriendo a leyes degeneradas ni dejando que los borrados dependan de la ley antes de sortear.

Para comprobar el paso al muestreo de B-280 (1b) sin prohibiciones, tras elegir las clases según las leyes incluyo cada etiqueta de $F$ con probabilidad $\alpha$. El número de parejas no ordenadas en $W$ tiene media $m\ge(1-o(1))n\gamma^2/2$ por (5). Cada pareja aporta a lo sumo uno, parejas disjuntas son independientes y dos distintas con un extremo común requieren tres etiquetas. La varianza es $\le m+O((\alpha|F|)^3)=o(m^2)$ por $3(a-0{,}249)<2b$. Condicionadas las dos filas, una tercera en el sitio tiene probabilidad $\le\alpha L=o(1)$. Chebyshev y Markov dejan $(1-o(1))m$ parejas en sitios distintos de grado exacto dos con probabilidad $1-o(1)$. La masa y el cardinal se concentran en $(1+o(1))\gamma$ y $(1+o(1))\alpha|F|$ por independencia, con varianza de la masa $\le n^{-a}\alpha s_F$. No uso la extensión a prohibiciones posteriores.

## 3. Precio exacto para todas las opciones del prefijo

Sea $R\to\infty$ con $R\le\rho^{-1/5}$ y escribamos
$$
 c=\rho^{-10}/R,\quad V=B\cap\{c\le D\le n^{0{,}0576}\},\quad
 g=1_V(D-U)/s_S,\quad
 V_0=V\cap\bigcup_{q\in F,z\in\mathcal B_q}\{I_{qz}=1\},
 \qquad h=\mathbb E1_{V_0}g^2\le1+o(1).
$$
A partir de ahora $n$ es suficientemente grande para tener $c\ge\rho^{-9}$. La masa $D$ descartada por $D<c$ vale a lo sumo $K_q/R$ en cada opción. Por los demás controles de §2 y (4),
$$
 \sum_{q\in F}\frac1q\max_{z\in\mathcal B_q}
 T_q\left(D(1-I_{qz}1_{V_0})\right)(z)=o(\sigma).
 \tag{6}
$$
La elección del peor residuo en cada primo es lícita porque los controles de cortes se aplican a cualquier familia de una clase por primo.

Para $Z>0$ en $V_0$ defino el coste de precios
$$
 \mathcal P(Z)=\sum_{q\in F}\frac1q
 \max_{z\in\mathcal B_q}T_q(I_{qz}g^2/Z)(z),
$$
tomando el cociente cero fuera de $V_0$. Se cumple exactamente
$$
                 \min_\pi \mathcal P(Z)=h .
 \tag{7}
$$
En efecto, cada máximo domina la media con $\pi_q$ y la suma ponderada de las medias es $h$. Para la otra dirección maximizo $\mathbb E1_{V_0}g^2\log Z$ sobre los símplices, con valor $-\infty$ al anularse $Z$ en un punto de $V_0$. La ley uniforme es factible y la semicontinuidad superior y compacidad dan un máximo finito. Si $V_0$ es vacío se toma la función objetivo cero. En el máximo, mover infinitesimalmente probabilidad de una coordenada positiva a otra del mismo primo da derivada no positiva. Por $1/(qK_q)=1/n$ esto dice que toda coordenada positiva alcanza el máximo del precio de su primo. Se da igualdad en la primera comparación. Denoto la ley resultante por $\pi^*$, su carga por $Z^*$.

Ahora tomo
$$
 \pi=(1-R^{-1/2})\pi^{\rm u}+R^{-1/2}\pi^*,
 \qquad \pi^{\rm u}_{qz}=1/|\mathcal B_q|.
 \tag{8}
$$
Así $Z\ge R^{-1/2}Z^*$ y $\mathcal P(Z)\le R^{1/2}h=o(R)$. Toda opción tiene probabilidad al menos $(1-R^{-1/2})/|\mathcal B_q|$. También basta cualquier otra ley positiva sobre $V_0$ con $\mathcal P(Z)=o(R)$.

**Separación por cardinal.** Para la uniforme, en $V_0$ escribo $b_q=\sum_z I_{qz}\in\{0,1\}$, $m_q=|\mathcal B_q|$. Cambiando cada máximo por la suma y agrupando cardinales,
$$
 \mathcal P(Z^{\rm u})
 \le\mathbb E1_{V_0}g^2
    \frac{\sum_q b_q}{\sum_q b_q/m_q}.
 \tag{9}
$$
La fracción es la media armónica de los cardinales incidentes y se interpreta como cero fuera de $V_0$. Si $N_i$ cuenta los $b_q=1$ con $2^i\le m_q<2^{i+1}$, es a lo sumo $2\sum_i N_i/\sum_i 2^{-i}N_i$. Es suficiente que el segundo miembro de (9) sea $o(R)$. En particular sirve la uniforme si $\max_F m_q=o(\rho^{-1/5})$ tomando $R=\rho^{-1/5}$, incluso con una sola opción por primo. En este último caso el precio es exactamente $h$. La ley (8) evita toda condición de cardinalidad para la conclusión que sigue.

Defino
$$
                  W'=\{x\in V_0: Z(x)\ge \sigma g(x)/R\}.
 \tag{10}
$$
En $W'$ se tiene $Z\gg\rho^{-19/2}/R^2\gg\rho^{-91/10}$, luego $W'\subset W$ y $Z-Z_q\ge\rho^{-9}$ para todo $q$ y $n$ grande. En $V_0\setminus W'$, $g\le(\sigma/R)g^2/Z$ y $D\le2s_S g$. Por (6) y (7)–(9),
$$
 \sum_{q\in F}\frac1q\max_{z\in\mathcal B_q}
 T_q\left(D(1-I_{qz}1_{W'})\right)(z)
 \le o(\sigma)+2s_S\sigma \mathcal P(Z)/R=o(\sigma).
 \tag{11}
$$
Aquí el $o(\sigma)$ de la derecha anterior al precio incluye (6). El argumento no asigna masa entre primos. Conserva el prefijo original, a diferencia del intercambio entre etiquetas de B-280 §1.2. La novedad respecto de ese intercambio es el precio (7), el control relativo a $D$ en (10) y la compatibilidad con una ley que conserva casi toda la uniforme. La necesidad de $S$ de masa fija entra, entre otros lugares, al convertir $D$ en $g$ y al descartar $D<c$ respecto de $s_S$.

## 4. Prueba por progresión y una palabra común

Por Markov en (11), salvo un conjunto de $q\in F$ de masa $o(\sigma)$, **en toda** $z\in\mathcal B_q$ la fila retiene $(s_S+o(1))K_q$ incidencias de $D$ en los sitios con $I_{qz}1_{W'}=1$. Para cada una de esas opciones y salvo primos $p\in S$ de masa $o(1)$ se tiene
$$
 J_{p q z}=C_p\cap X_{qz}\cap W'\cap\{I_{qz}=1\},
 \qquad |J_{p q z}|=(1+o(1))\,\frac n{pq}.
 \tag{12}
$$
En efecto, $\#(C_p\cap X_{qz})=n/(pq)+O(1)$, con $n/(pq)\ge n^{0{,}129}$. El número omitido, sumado en $p$, es $o(K_q)$. Se divide cada sumando por $K_q/p$ y se aplica Markov con pesos $1/p$. Se pueden tomar los umbrales de los dos Markov como raíces cuadradas de las cotas medias respectivas para garantizar uniformidad. **Las excepciones de $p$ pueden depender de $q,z$**, las clases $a_p$ son las mismas para todos.

Con $d=\rho^{-9}$, $t=n/(n^{0{,}369}\max F)=n^{0{,}130+o(1)}$, fijo $j=1$ o $2$ y tomo
$$
              \beta_j=t^{-1/j}\ell^2 .
$$
Elijo las clases en $F$ con la ley de §3 y, independientemente, retengo cada etiqueta con probabilidad $\beta_j$. Sea $T$ la palabra con las etiquetas retenidas y sus clases $y_r$. Con probabilidad $1-o(1)$,
$$
 \begin{split}
 |T|&=(1+o(1))\beta_j |F|,\qquad s_T=(1+o(1))\beta_j\sigma,\\
 \#\left\{x\in J_{p q z}:
       \sum_{r\in T\setminus\{q\}} I_{r y_r}(x)=j\right\}
    &\ge (1-o(1))\,\frac{(\beta_j d)^j}{j!}\,\frac n{pq}
                \qquad\text{para todos los triples de (12)} .
 \end{split}
 \tag{13}
$$
Para $j=1$ la longitud es $n^{0{,}371+o(1)}$ y para $j=2$ es $n^{0{,}436+o(1)}$. Las dos palabras se pueden tomar por separado. La segunda línea sigue dando una prueba necesaria si se quitan las restricciones $W'$ y $I_{qz}$ del conjunto de consulta y se conserva la definición de los compañeros. No se condiciona a que los primos consultados estén ausentes. Si solo interesan consultas ajenas a $T$, la masa de los primos de $T$ es $o(\sigma)$.

**Prueba.** La masa y el cardinal se tratan como en §2, ahora con $\beta_j$ en lugar de $\alpha$. Fijado un triple, en cada $x\in J_{p q z}$ el número de compañeros es suma de variables independientes de probabilidades $u_r=\beta_j Z_r(x)$, $r\ne q$. Su media $v=\sum u_r$ satisface $\beta_j d\le v\le\beta_j L=o(1)$, ya que el mayor de ambos $\beta_j$ es $n^{-0{,}065+o(1)}$. El número esperado de subconjuntos de $j$ aciertos es $v$ para $j=1$ y $(v^2-\sum u_r^2)/2$ para $j=2$. Se tiene $\max u_r\le v/d$. Al exigir exactamente esos aciertos se conserva una proporción al menos $1-v$ por independencia. Por tanto
$$
 \Pr(\text{al menos }j)=(1+o(1))v^j/j!,
 \qquad \Pr(\text{al menos }j+1)\le v^{j+1}/(j+1)! .
 \tag{14}
$$

Para cada $r\ne q$ el vector de aciertos en los distintos sitios de $J_{p q z}$ tiene a lo sumo un uno, pues $rq>n$. Para funciones crecientes en grupos disjuntos de sus coordenadas, la covarianza es no positiva. Al sustraer el valor de cada función en el vector cero se obtienen incrementos no negativos cuyo producto es cero. La propiedad se conserva al concatenar familias independientes, condicionando primero a una y aplicándola luego a las esperanzas condicionales crecientes en grupos disjuntos de la otra. También se conserva al tomar funciones crecientes de grupos disjuntos. Por tanto los indicadores de alcanzar un umbral de compañeros en distintos sitios tienen esta propiedad. Vale asimismo para funciones decrecientes por cambio de signo. Por inducción, la esperanza del producto de exponenciales con el mismo signo de parámetro se acota superiormente por el producto de esperanzas.

Si $N_i$ es el número de sitios que alcanzan $i$ compañeros y $\mu_i$ su media, resulta $\mathbb E_{\rm sorteo}\exp(uN_i)\le\exp((e^u-1)\mu_i)$ para todo $u$ real. Aquí $\mu_j\gg \ell^{2j}$ por (12) y (14), y $\mu_{j+1}\ll\beta_j L\mu_j$. Para $\epsilon=\ell^{-1/4}$, usando $u=-\epsilon$ y $e^{-\epsilon}\le1-\epsilon+\epsilon^2/2$, el fallo de $N_j\ge(1-\epsilon)\mu_j$ cuesta $\le e^{-\epsilon^2\mu_j/2}$. Con $u=1$ el fallo de $N_{j+1}\le\epsilon\mu_j$ cuesta $\le e^{-\epsilon\mu_j/2}$ para $n$ grande. Ambos son sumables sobre el número polinómico de triples. Restar da (13). La prueba de dependencia es pertinente porque para clases aleatorias un primo puede **elegir** qué sitio visitar en una fila. Suprimir el propio $q$ es esencial para el argumento.

**Con la longitud de (1b).** Muestreando con $\alpha$ en vez de $\beta_j$ se obtiene simultáneamente el recuento global de §2 y, para cada $q,z$ bueno de (11),
$$
 \#\left\{x\in W': I_{qz}(x)=1,\
             \sum_{r\in T\setminus\{q\}} I_{r y_r}(x)=2\right\}
 \ \ge (1-o(1))\,\frac{\alpha^2 K_q\sigma^2 c}{2 R^2 s_S}.
 \tag{15}
$$
En efecto $Z-Z_q\ge(1-o(1))\sigma g/R$ en $W'$ y
$\sum I_{qz}1_{W'}g^2\ge(1-o(1))K_q c/s_S$ por $D\ge c$ y (11) en la fila buena. Así (14) da la media inferior de (15). Ahora $\alpha^2 K_q\ge n^{0{,}001-o(1)}$ en $F$, suficiente para la misma prueba exponencial sobre todas las filas. Los sitios contados en (15) tienen grado exacto dos en la palabra completa si $q\notin T$. No se afirma que un subconjunto de tamaño prefijado de esos sitios conserve todas las cuotas ni que se cumpla (13) con $\alpha$. En ese tamaño $\alpha^2 n/(pq)$ puede tender a cero.

**Contrastes.** Con listas unitarias la carga $Z$ es entera. En (12) deben quedar, salvo las excepciones dichas, casi todos los puntos de la progresión con al menos $d$ compañeros **de las filas forzadas**. En particular para cada $p,q,z$ bueno se necesitan $(1-o(1))d\,n/(pq)$ etiquetas distintas antes del sorteo por la unicidad del encuentro. Así se impone distribución por progresión incluso sin opciones alternativas. El control finito de §6 muestra dos listas unitarias con una coincidencia forzada y una tercera con tres opciones. No decide la cuestión asintótica.

En el patrón adelgazado de B-280 (2), (14) y §6, las cotas $m_q\ge(R_0-2)/2$ y $M\le R_0+2$ con $R_0\to\infty$ bastan por sí solas para que $Z^{\rm u}\le2(R_0+2)/(R_0-2)$ y $W$ sea vacío. Esta comparación es condicional solo a las dos cotas de ese patrón. En él $s_{S_0}\sim\rho^{12}$, $s_{P_0}\sim\rho$, $w_{P_0}\sim\rho^2/2$. En (6) la pérdida $1/R$ por fila ya no es pequeña respecto de $s_{S_0}$. La comparación ilustra por qué ni el corte de $M$ ni quitar la masa fija de $S$ permiten deducir (13).

## 5. Segundo momento por centro, con $P$ solamente

Aquí no supongo $s_G=s-o(1)$. Fijo $0{,}4992<v\le0{,}4998$, $P'=(n^{0{,}4992},n^v]\cap P$, $0\le\xi<1-2v$ y $C_0$ constante. Uso un centro racional $-A/B_0$ con $A,B_0$ enteros coprimos, $B_0>0$ y
$$
          \max(|A|,n B_0)\le C_0 n^{1+\xi}.
$$
En particular $B_0<p,q$ en las bandas. Sean $P_A=\{p\in P':p\mid B_0 a_p+A\}$, $P^-=P'\setminus P_A$, $s^-=s_{P^-}$, $z_A(q)=-A/B_0\bmod q$ y
$$
 J_q=\left\{j\in\mathbb Z:
       \frac{A+B_0}{q}\le j\le\frac{A+B_0 n}{q},\
       jq\equiv A\bmod B_0\right\}.
$$
Así $j\longleftrightarrow x=(jq-A)/B_0$ es una biyección de $J_q$ en $X_{q z_A(q)}$, y $|J_q|=K_q+O(1)$. Para $p\in P^-$ pongo $b_p=B_0 a_p+A\not\equiv0\bmod p$. La condición de acierto es $jq\equiv b_p\bmod p$. Para $B_0=1$, $v=0{,}4998$, la siguiente fórmula coincide con el $B_A(q)$ de B-280 §7.3.
$$
 B_A(q)=\sum_{p\in P^-}\sum_{j\in J_q}1_{jq\equiv b_p\bmod p}.
$$
En efecto $pq>n$ garantiza a lo sumo un acierto por $p$. Escribo $d_v=1-2v-\xi>0$. Probaré
$$
          \boxed{\quad\sum_{q\in Q}\frac1q
          |B_A(q)/K_q-s^-|^2\ll \ell^3 n^{-d_v}.\quad}
 \tag{16}
$$
La constante admite dependencia de los parámetros fijos. No se restringen las clases bajas ni el orden de los subconjuntos de $Q$. No hace falta pérdida pequeña para (16).

### 5.1. Versión maximal

Para cualquier matriz real $|c_{pj}|\le1$ común a los $q$ y $m\ge1$ sea
$$
 \Delta_m(q)=\max_{J}
 \frac1{K_q}\left|
 \sum_{p\in P^-}\sum_{j\in J}
  c_{pj}\left(1_{jq\equiv b_p\bmod p}-\frac1p\right)\right|.
$$
El máximo abarca las uniones de hasta $m$ intervalos disjuntos en el orden de $J_q$, incluidos el vacío y $J_q$. La unión puede depender enteramente de $q$. Se cumple
$$
                \sum_{q\in Q}\frac{\Delta_m(q)^2}q
                         \ll m\ell^3 n^{-d_v}.
 \tag{17}
$$

**Prueba.** En un bloque diádico $Q_1<q\le2Q_1$ recortado a $Q$ pongo $K=n/Q_1$. Se cumple $K_q\asymp K$ y $K+2<\min P'$ para $n$ grande, pues $Q_1\ge n^a/2$. Los posibles $j$ están en un intervalo de $O(n^\xi K)$ enteros. Lo parto en clases módulo $B_0$ y dentro de cada una ordeno los índices consecutivamente. Cada $J_q$ ocupa un intervalo de una de esas clases. Toda unión admisible se descompone en $O(m\ell)$ bloques diádicos alineados en esos órdenes, de longitud en número de términos $\le K+2$. Basta tomar los bloques maximales contenidos en cada intervalo de la unión tras numerar desde cero. Hay a lo sumo dos por escala y por intervalo, pues dos bloques hermanos se fundirían.

Fijo uno de los bloques posibles $J_0$ de una de las clases y **extiendo** la variable $q$ a todos los enteros $y$ del bloque alto. Para un primo bajo uso la función de período $p$
$$
 F_{p,J_0}(y)=\sum_{\substack{j\in J_0\\p\nmid j}}
 c_{pj}\left(1_{yj\equiv b_p\bmod p}-\frac1p\right).
$$
Los índices incluidos son distintos módulo $p$ por la longitud y $p\nmid B_0$, y dan residuos distintos de $y$ porque $p\nmid b_p$. Luego la función tiene media cero y media cuadrática $\le |J_0|/p$ en un período. Por Parseval y la adjunta de (3) en las frecuencias no nulas $h/p$, separadas por $n^{-2v}$,
$$
 \sum_{Q_1<y\le2Q_1}\left|\sum_{p\in P^-} F_{p,J_0}(y)\right|^2
       \ll (n^{2v}+Q_1)|J_0|s^- .
 \tag{18}
$$
No se pide que $J_0\subset J_y$ al estimar este cuadrado. Esa extensión por positividad evita estimar sumas sobre primos con módulo $pr$.

Para cada $q$ se aplica Cauchy a los $O(m\ell)$ bloques de su máximo y se amplía la suma de cuadrados a **todos** los bloques posibles. A cada escala la suma de longitudes es $O(n^\xi K)$, sumadas ya todas las clases módulo $B_0$. Se suman $O(\ell)$ escalas. Los términos $p\mid j$ omitidos solo aportan $-c_{pj}/p$, con a lo sumo uno por $p$ en todo $J_q$. Su coste es $\le s^-/K_q$ en el máximo normalizado. Por (18) el coste en el bloque alto es
$$
 \sum_{q\in Q\cap(Q_1,2Q_1]}\frac{\Delta_m(q)^2}q
 \ll \frac{m\ell^2(n^{2v}+Q_1)n^\xi K}{Q_1 K^2}+K^{-2}
 \ll m\ell^2 n^{-d_v}.
$$
He usado $Q_1 K=n$ y $b<2v$. Tras sumar los bloques altos sale (17). Tomar $m=1$, $c_{pj}=1$, $J=J_q$ y corregir $|J_q|-K_q=O(1)$ prueba (16).

La estimación periódica elemental se inspira en [B-96 §1](../centroslibres/informe.md) para índices fijos en otra banda. Aquí se necesita que el intervalo de índices dependa de la etiqueta, se suman los costes de sus partes y se permite una máscara distinta para cada primo bajo. Para el antecedente con criba multiplicativa y centros racionales véase [Treinta centros §2](../../../concentracion/ronda3/treinta.md). En el régimen de (16) no se utilizan sumas incompletas de inversos ni resultados externos sobre primos en progresiones.

### 5.2. Precio por sitio para las opciones

Supongo ahora $w_P=o(1)$, sin tasa. Fuera del posible sitio $B_0 x+A=0$ a lo sumo dos etiquetas de $P_A$ pueden acertar en $x$, porque tres dividirían un entero no nulo de módulo $\le2 C_0 n^{1+\xi}$ y $3\cdot0{,}4992>1+\xi$. Por (4) en esa subfamilia y descontando el único sitio excepcional a coste $O(n^{2v-1})$,
$$
 s_{P_A}^2\le2w_P+O(n^{2v-1}),\qquad
 s^-\longrightarrow \log(v/0{,}4992)>0.
 \tag{19}
$$
La diagonal de las masas recíprocas es $O(n^{-0{,}4992})$. Por (16) salvo masa $O(\ell^3 n^{-d_v})$ se cumple $B_A(q)/K_q\ge s^-/2$. Si además $z_A(q)\in\mathcal A_q$, se deduce
$$
 T_q (D_{P^-}-U_{P^-})(z_A(q))\ge s^-/2-\rho .
$$
En el sitio excepcional el sumando es cero por la definición de $P^-$. Fuera de él, los sitios de estas filas son disjuntos entre primos altos distintos, pues $2a>1+\xi$ y $qr\mid B_0 x+A$ sería imposible. Por tanto
$$
 G_A=\{q\in Q:z_A(q)\in\mathcal A_q\},\qquad
                  s_{G_A}\ll w_P+\ell^3 n^{-d_v}.
 \tag{20}
$$
Se cobra una sola vez por sitio. Este resultado con $P$ sola pasa a $\mathcal B_q$ por inclusión.

Para un catálogo finito de centros admisibles y $F_0\subset Q$, dejo que cada $q\in F_0$ elija una distribución $\lambda_{qA}$ soportada en centros con $q\in G_A$, de suma uno. Se puede imponer además que representen opciones de $\mathcal B_q$ o de una sublista designada, redefiniendo $G_A$ por esa prueba más fuerte. Los pesos se suman si dos centros dan la misma clase. Pongo
$$
      C=\sum_A\sup_{q\in F_0}\lambda_{qA}.
$$
Al intercambiar las sumas se obtiene
$$
                 s_{F_0}\ll C(w_P+\ell^3n^{-d_v}).
 \tag{21}
$$
El mínimo de $C$ coincide con el coste mínimo de una cobertura fraccionaria por los $G_A$. En un sentido, los supremos dan pesos que cubren cada $q$ con suma al menos uno. En el otro, dados tales pesos $c_A$ se toman en cada $q$ proporcionales a $c_A$ entre los centros que lo cubren, con lo que $\lambda_{qA}\le c_A$. También se admiten distribuciones puntuales, con $C$ a lo sumo el número de centros utilizados. La elección puede cambiar en cada primo sin pagar el número de tramos de B-280 (20). Para excluir el prefijo $F$ se necesita que el segundo miembro sea $o(\sigma)$, y para excluir masa fija basta $o(1)$.

### 5.3. Un criterio sin multiplicar la pérdida por el catálogo

Sigo suponiendo $w_P=o(1)$ solo para (19). Sea $0<\delta<1$ fija. Supongo que se pretende explicar una etiqueta por un centro de modo que **todos** los aciertos de $P^-$ en la fila de ese centro estén en una unión de hasta $m$ intervalos de $J_q$ con a lo sumo $(1-\delta)K_q$ índices en total. También se puede pedir la condición para todos los aciertos de $P$. En el complemento, unión de a lo sumo $m+1$ intervalos, la suma observada se anula y la esperada vale al menos $(\delta-O(1/K_q))K_q s^-$. Por (17) con $c_{pj}=1$ la masa de etiquetas así explicadas por **cada centro** es
$$
                         \ll_\delta (m+1)\ell^3 n^{-d_v}.
 \tag{22}
$$
La misma prueba funciona si en el complemento quedan $\le\delta K_q s^-/2$ incidencias con multiplicidad. El argumento de (21) permite un catálogo con coste fraccionario $C$ y multiplica solo el segundo miembro de (22) por $C$. Por ejemplo, en centros de módulo $\le n$ enteros, con $v=0{,}49921$, se excluye masa fija aun con $C(m+1)\le n^{0{,}0015}$. Esta afirmación permite elegir **después** de conocer todos los residuos tanto los centros como los intervalos y su asignación. El mismo $P$ debe regir todas las filas.

Hay otra versión que no mide intervalos. Para cada centro se permite un catálogo de matrices $0\le c_{pj}\le1$ independientes del primo consultado una vez fijado el catálogo. En una consulta se admite cualquier matriz de él con
$$
 \sum_{p\in P^-,\,j\in J_q}\frac{c_{pj}}p\ge\delta K_q,\qquad
 \sum_{p\in P^-,\,j\in J_q}c_{pj}1_{jq\equiv b_p\bmod p}\le\delta K_q/2.
 \tag{23}
$$
Por (17) con $m=1$, la masa por pareja de centro y matriz es $\ll_\delta\ell^3 n^{-d_v}$. Sirve otra vez el coste fraccionario, esta vez de cobertura por esas parejas. Esta versión permite índices arbitrariamente dispersos, a condición de pagar sus matrices comunes.

**Primer fallo.** Una opción de $\mathcal A_q$ tiene a lo sumo $\rho K_q$ índices ocupados, pero pueden formar $\asymp\rho K_q$ intervalos. Tampoco hay razón aquí para que la matriz que anula esos índices sirva para otra etiqueta. Incluso para una opción única por primo, representar $z$ por el centro entero $-A=z$ puede costar un centro nuevo por etiqueta. (16) no cubre la altura $2n^{1{,}004}$ de B-280 §7.2. En la prueba se paga el rango total $n^\xi K$ de índices y se pierde la potencia si $\xi\ge1-2v$.

**Siguiente ensayo.** Para evitar pagar un centro por etiqueta propondría fijar primero la palabra de (13) con $j=1$ y, para cada $q,z$, formar el conjunto $Y_{qz}$ de sus sitios visitados por exactamente un compañero de $T\setminus\{q\}$, sin consultar $S$. En la coordenada $y=(x-z)/q$ formar para cada $p\in S$ la lista de residuos $u$ con al menos $\beta_1 d\,n/(2pq)$ puntos de $Y_{qz}$ en $y\equiv u\bmod p$. La condición (13) exige que $a_p$ pertenezca a las listas trasladadas $z+q u$ en casi toda la masa de $p$, en todas las opciones de casi todo $q$ del prefijo. La primera cuenta sería el segundo momento en $p$ del número de consultas **distintas** que admiten un mismo residuo trasladado, separando las coincidencias que usan el mismo sitio de la palabra. Contar una sola lista por cardinal da como máximo $\min(p,2|T|pq/(\beta_1 d n))$ residuos, pues cada compañero visita a lo sumo un sitio. La segunda entrada dividida por $p$ vale $n^{0{,}002+o(1)}$ en el prefijo. Esa primera cota es vacía incluso para consultas unitarias. No he controlado el momento entre consultas.

## 6. Fuentes, controles y entrega

Revisé las instrucciones de la copia, el procedimiento, el estado, el resumen, la ficha B-284 y los relevos pertinentes. Leí las fuentes de la ficha y la prueba, la precisión de alcance y el dictamen de B-253. Consulté antecedentes de concentración y centros, entre ellos B-96 y `concentracion/ronda3/treinta.md`. La consulta del diario, el registro de intentos y otros antecedentes de navegación fue parcial. El único lema de los paquetes que uso sin demostrar aquí es B-253 (1) en el alcance revisado. Reconstruí las estimaciones de B-280 de §§1–2 de este informe. Los datos adelgazados se usan solo como contraste de sus parámetros. No se presupone que los criterios pendientes de B-276 o B-280 estén resueltos.

Sin remoto Git. Cotejé `main` primero en la referencia de la copia y después en `f6f47ac20909f225f3c2eb99ec34a9f85ef79a3b`, versiones 102/13/200. Los cambios de estado y catálogo, las revisiones de B-277 y B-282 y la aportación sobre filas recortadas no modifican las fuentes directas. Vi parcialmente la entrada de esta última, que no es premisa. No cambié la base ni los ficheros de coordinación. No consulté servicios externos.

Huellas SHA-256 de las fuentes directas y de los antecedentes citados, en la copia

```text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
4a1e30b28157466a7f1b7f5a93e762b0ea8695833591592fa7be0dab86076fd3  research/packets/ofertas_reales/informe.md
d5ba6d2e038cdd6253ddabbf02b3337b239639c1c8f3398464e341fff463c3c1  research/packets/muestra_comun/informe.md
d4cf918adff7de16d4c12544fc0793f8e22c27e2a797ac5a10764497da460072  research/packets/vecinos_altos/informe.md
dff492e3b4f02d6d8c24541c4175d200f35cfed3e834b2485460f49cb17c12eb  research/packets/rectas_altas/informe.md
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334  research/reviews/lectura_copias/informe.md
80c8dd4efd42c78e141c1247eed3a811d900bcf9c5cebabcc7e872beef8f0051  research/packets/centroslibres/informe.md
b0dbdf7071505c98e0d32d6aa744c0e29ffc7df1ff6dd6249fabdee215859a09  concentracion/ronda3/treinta.md
aec9ecfb4a242830dda25921c1702fd06c7a351f61b700d2ef2b52ef37920ccd  research/packets/ley_opciones/verificar.py
```

**Control local exacto.** Linux x86_64, Python 3.12.14 y Git 2.56.1. Para cada nombre salvo el último usé `research/packets/NOMBRE/verificar.py`. El último corresponde a `research/reviews/lectura_copias/control.py`. Ejecuté los cuatro modos siguientes, con `PYTHONDONTWRITEBYTECODE=1`, límite de 8 segundos por invocación por `subprocess.run` y `RLIMIT_AS` de 2 000 000 000 bytes. Exigí código 0 y presencia de `CONTROL_OK` en normal, código 10 y `VIOLATION:` en negativo, error estándar vacío y salida estándar idéntica byte a byte entre intérpretes. Los 32 modos se comportaron como se esperaba. El mayor tiempo fue inferior a 2,6 s y los cuatro tiempos propios fueron aproximadamente 0,102, 0,033, 0,132 y 0,099 s.

```sh
python3 "$f"
python3 "$f" --self-test
python3 -O "$f"
python3 -O "$f" --self-test
```

Primeros 16 dígitos hexadecimales del SHA-256 de la salida estándar

| Control | Normal | Negativo |
|---|---|---|
| ofertas_reales | `8f3bf92667f8b441` | `6fecfd4ec61d79c2` |
| muestra_comun | `3f3fa5ab38abc546` | `9c070db951e07562` |
| vecinos_altos | `b724c39d0b41a9df` | `756ac80605335996` |
| rectas_altas | `77da50b8988e11fb` | `105ebb75537f209b` |
| copias_filas | `1254aac3751c27b0` | `227bf642a4298f74` |
| centroslibres | `e5e3066cd1cbfe66` | `9e606b1c7b6bfcad` |
| ley_opciones | `0fa19b8a63d30db6` | `378fc8eafcace513` |
| lectura_copias | `73cd97886c681e71` | `424d98d535cb5934` |

Salidas propias

```text
CONTROL_OK centros (220, 425, 220, 3, 40, 21, 59, 203, 15) listas (91, 25, (0, 6, 6), 6) ocupación (256, 9, 9) diádicos (1340, 9) potencias ((100, 1000, 3400, 248000, 1000, 2000, 200, 400, 80, 400, 496000), (252000, 371000, 436000))
VIOLATION: signo del centro -237 1 29 [(11, 5)] [(11, 92)]
```

Para centros se recalculan 220 filas racionales de dos formas y se comprueban 425 períodos, la separación de los sitios cobrados y la cuenta con máscara, con ceros, índices negativos, extremos, alineaciones y aciertos múltiples. El negativo cambia $B_0a_p+A$ por $B_0a_p-A$ en la congruencia del índice y obtiene $5$ en lugar de $92$ ya para $p=11$, $q=29$, $A=-237$, $B_0=1$.

En el modelo de listas se toma $n=100$, una banda baja de prueba con clases $0,1,2$ módulo $3,5,7$ respectivamente y umbral $T_q U\le23/100$. Entre los primos altos desde 11 hasta 31 las listas no vacías son las de 17, 19 y 23 con opciones $(17)$, $(13)$ y $(5,13,20)$. Las dos forzadas coinciden en 51. Los pesos $(D-U)^2$ en los sitios consultados de grado al menos dos son $1,4,1$ en $36,51,66$. Se recorren las 91 leyes en doceavos de la tercera lista, 25 con algún sitio sin cubrir. La ley $(0,1/2,1/2)$ alcanza la igualdad de precios con coste 6, omitiendo los factores comunes de normalización. También se comprueba la expansión en cuadrados. El ensayo de dependencia enumera 256 palabras de cuatro etiquetas con ausencia y tres sitios. Se contrasta el producto de momentos exponenciales para tres bases y tres umbrales, con desigualdad estricta en los nueve casos. Se ensayan asimismo 1340 descomposiciones de intervalos y las holguras de exponentes en millonésimas. Son controles finitos, con datos de prueba distintos de las bandas asintóticas.

```sh
git diff --check
git diff --no-index --check /dev/null research/packets/ley_opciones/informe.md
git diff --no-index --check /dev/null research/packets/ley_opciones/verificar.py
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/ley_opciones --allow-no-receipt --strict-warnings
```

Sin diagnósticos de espacios en los tres primeros, con el código 1 por diferencia en los dos ficheros nuevos comparados con `/dev/null`. El control público de la copia indicó `2597 archivos, 482 módulos, 272 lemas y objetivos, 142 investigaciones y 3 reservas. Control local OK.` La comprobación estática del paquete pasó con cero errores y cero avisos. Se omitieron recibo y constantes. No se realizó formalización Lean ni revisión independiente en esta producción. Queda abierta la exclusión de una sucesión de pérdida decreciente, con el siguiente ensayo delimitado al final de §5.
