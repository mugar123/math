# A. Del recuento firmado a la cota de Erdős 688

**Sesión 1, 28 de diciembre de 2026. Prueba escrita de autor, para revisión independiente.** Codex, lectura de tuplas. Fuente `docs/estrategia-2026-12-28/ensayo.md`, revisión `3942057e286418fa33e8a103fe26bdd4561d9850`, versiones 179, 16 y 368. Las referencias parten de la raíz del proyecto. Esta nota demuestra el enlace condicional. Siguen abiertas las estimaciones (A) y (B) del ensayo.

## Resultado y alcance

* Los déficits del recuento con signos y del recuento de dos marcas son comparables con constantes explícitas, incluso después de maximizar. Para una fracción fija de ahorro, ambos equivalen a dejar una fracción fija de visitas sin marca al elegir el mejor residuo por primo. El criterio de una visita prescinde de los tramos. La dificultad de estimarlo permanece.
* Con (B) en el bloque prefijado se conseguiría una pérdida de orden al menos $n/\log n$ en las tres familias consideradas. Para deducir una pérdida proporcional a $n$ bastaría que la versión de (B) correspondiente a cada exponente fijo $t$ de un conjunto de medida positiva fuese cierta. **No se necesitan constantes uniformes en $t$** para la mejora estricta en $1/e$. El §5 da el alcance cuantitativo con umbrales conocidos y el §6 explica por qué no se puede sumar el ahorro de una sola escala mirando solo los déficits a una longitud dada. Las comparaciones entre longitudes distintas quedan fuera de esta nota.
* El paso de pérdida pequeña a concentración se puede reproducir con `OverlapSync.lean` o con la cuenta de `B-289`. El error uniforme es $o(n/\log n)$ en ambos casos. El término que contiene la pérdida observada depende de su tamaño real.

## 1. Datos, denominadores y órdenes de elección

Sean $I=[1,n]\cap\mathbb Z$ y $P,Q_1,Q_2$ las franjas de primos de exponentes $(.368,.369],(.490,.493],(.496,.499]$. Una franja $(u,v]$ significa $n^u<p\le n^v$. Escribo $s_A=\sum_{p\in A}1/p$, $D_A(x)$ para el número de aciertos de $A$ en $x$ y $W_A=\sum_I(D_A-1)_+$. Abrevio $s_i=s_{Q_i}$, $D_i=D_{Q_i}$ y $W_0=W_{P\cup Q_1}$. Por Mertens para primos,
$$
 s_P\to a=\log(369/368),\qquad s_1\to d=\log(493/490),\qquad
 s_2\to c=\log(499/496).
$$
Fijamos una clase por primo de $P,Q_1$, un entero $K\ge2$ y $H=\{D_1>K\}$. Tomamos cualquier subconjunto $B\subseteq Q_2$ y un vector $b=(b_r)_{r\in B}$ de clases. Cada $b_r$ es común a todos los $p$ y tramos. Para estas elecciones sean
$$
 \begin{split}
 W&=W_{P\cup Q_1\cup B},\qquad e_B=|P|\,|B|,\qquad M_B=n s_Ps_B,\\
 V_B(b)&=\sum_I D_P D_B,\qquad F_B(b)=\sum_{I\setminus H}D_PD_B .
 \end{split}
$$
$V_B$ cuenta las visitas $(p,r,x)$, incluidas todas las repeticiones por etiquetas en un mismo sitio. $F_B$ cuenta las visitas sin marca. El resto chino da $|V_B-M_B|\le e_B$, pues cada par fija una clase de paso $pr$ y su número de puntos en $I$ difiere de $n/(pr)$ en menos de uno.

Dividimos $I$ desde 1 en tramos completos de longitud $L=\lfloor n^{.863}\rfloor$ y un resto de longitud $\ell<L$. Para $r,b_r$ un tramo completo es bueno si contiene visitas de ese primo y al menos tres cuartas partes de ellas son marcadas. En la cadena creciente de sitios de un par $p,r$, un enlace va de $x$ a $y=x+pr$. Solo se admiten enlaces cuyos extremos estén en tramos completos buenos para $r,b_r$. Denoto por $C_B(b)$ los enlaces admitidos con ambos extremos en $H$ y por $U_B(b)$ la suma sobre **todos** los enlaces admitidos del producto $g_{p,J}(x)g_{p,J'}(y)$, con $J,J'$ sus tramos. Como en el ensayo, $h_{p,J}$ es la proporción de marcas en la clase de $p$ dentro de $J$ y
$$
 g_{p,J}(x)=\frac{1_H(x)-h_{p,J}}{1-h_{p,J}},\qquad
 \rho=\max_{p,J}\frac{h_{p,J}}{1-h_{p,J}} .
$$
En cada tramo hay al menos $L/p-1$ sitios de esa clase. Cada marca consume al menos $K+1$ visitas de $Q_1$. Usando el resto chino, para $n$ grande
$$
 h_{p,J}\le\frac{(L/p)s_1+|Q_1|}{(K+1)(L/p-1)}
 \le\frac{s_1+O(n^{-.001})}{K+1}.
$$
Aquí $p|Q_1|/L=O(n^{-.001})$. Como $d<3/490$, podemos usar $\rho\le1/400$ para todo $n$ suficientemente grande, uniformemente en clases y $K\ge2$. En particular $g=1$ en una marca y $-\rho\le g\le0$ fuera.

Pongo $C_B^*=\max_b C_B(b)$, $U_B^*=\max_b U_B(b)$ y $F_B^*=\min_b F_B(b)$. Cada extremo se separa como suma de extremos por $r$, porque las marcas y los pesos se fijan antes de elegir $b$, y la bondad de un tramo para un $r$ depende de su propio $b_r$. Los tres optimizadores pueden diferir. El máximo de cada $r$ sigue **fuera** de las sumas sobre $p$ y los tramos. Pongo $\Delta_B^Z=M_B-Z_B^*$ para $Z=C,U$. Estas cantidades y $F_B^*$ son aditivas en bloques disjuntos de $r$.

## 2. Comparación finita de los déficits

Para $n$ suficientemente grande en las condiciones anteriores,
$$
 (1-\rho^2)\Delta_B^C\le\Delta_B^U\le(1+\rho)\Delta_B^C,                       \tag{1}
$$
y con $\rho_C=0,\ \rho_U=\rho$,
$$
 (1-\rho_Z^2)F_B^*-e_B\le\Delta_B^Z\le R_B+8F_B^*,
 \qquad R_B=\ell s_Ps_B+2e_B .                                             \tag{2}
$$
Ambos déficits son no negativos. Las mismas desigualdades valen para un $b$ arbitrario sustituyendo los extremos por sus valores en $b$.

**Prueba de (1).** La cadena de $p,r$ tiene a lo sumo $\lceil n/(pr)\rceil$ sitios y a lo sumo $n/(pr)$ enlaces, incluso si es vacía. La suma de los números de enlaces es por tanto a lo sumo $M_B$, sin error de redondeo por arriba. Cada enlace contado por $C_B$ aporta uno a $U_B$. Cada otro enlace admitido aporta entre $-\rho$ y $\rho^2$. Hay a lo sumo $M_B-C_B$ enlaces de este segundo tipo. Esto da (1) para cada vector $b$. Al minimizar los dos déficits se mantiene el orden.

**Prueba de (2).** Cada visita tiene a lo sumo una salida. Una visita sin marca aporta a lo sumo $\rho_Z^2$ por esa salida, incluso si la salida falta. Una visita marcada aporta a lo sumo uno. Por tanto $Z_B(b)\le V_B(b)-(1-\rho_Z^2)F_B(b)$, lo cual da el extremo inferior.

Contemos ahora todos los enlaces en el prefijo formado por los tramos completos. Para cada pareja hay al menos $(n-\ell)/(pr)-2$ enlaces, por el error de una unidad al contar los sitios y la posible última visita. En conjunto faltan como máximo $R_B$ respecto de $M_B$. Separamos las visitas sin marca del prefijo en $F_{\rm mal}$ y $F_{\rm bien}$ según la bondad de su tramo para el $r$ y $b_r$ correspondientes. En tramos malos el total de visitas es a lo sumo $4F_{\rm mal}$, incluidos los vacíos. Borrar enlaces con algún extremo en tramo malo cuesta como máximo $8F_{\rm mal}$ unidades, porque cada visita incide a lo sumo en dos enlaces. Entre los enlaces restantes, los de dos marcas mantienen su valor uno. Cada otro pierde como máximo $1+\rho$ y tiene un extremo sin marca. El coste es a lo sumo $2(1+\rho)F_{\rm bien}$. Como $F_{\rm mal}+F_{\rm bien}\le F_B$, resulta el extremo superior para cada $b$. Evaluar en el minimizador de $F_B$ justifica el extremo superior para $\Delta_B^Z$. El inferior se mantiene por minimización.

El coste $R_B=O(n^{.868})$ es uniforme. Para $M_B\gg n/\log n$, (2) hace equivalentes **en existencia de constantes positivas** el ahorro de una fracción fija de $M_B$ en cualquiera de las dos sumas y una minoración de $F_B^*$ por una fracción fija de $M_B$. Esta última cantidad es
$$
 F_B^*=\sum_{r\in B}\min_{b\bmod r}
          \sum_{\substack{x\in I\\x\equiv b\bmod r\\D_1(x)\le K}}D_P(x).
                                                                         \tag{3}
$$
El contraste con una visita, sugerido también por el par C, distingue la necesidad de concentración de la prueba de su imposibilidad. (3) por sí sola no usa el orden de los tramos. Cualquier uso de ese orden para estimar la suma firmada necesita una estimación aritmética adicional.

## 3. Cuánto cuesta dejar visitas sin marca

Sean $S=P\cup B$, $T=Q_1$ y
$$
 \lambda=\frac{s_P+s_B}{s_1},\qquad m=|P|+|B|+\lambda |Q_1|,
 \qquad A_K(\lambda)=2\lambda K+\min\{3,\,2\max(1,\lambda^2)\}.
$$
Para todo $b$,
$$
 4F_B(b)\le m^2+A_K(\lambda)W.                                            \tag{4}
$$
La estimación sirve también si $s_B$ tiende a cero. Solo se divide por $s_1\to d>0$.

**Por las redundancias de la ronda 4.** Sean $G=(D_S-1)_+$, $G_1=(D_1-1)_+$. Al aplicar `Erdos688.Sync.finite_sync` de `OverlapSync.lean` al conjunto de primos $S\cup T$, con subfamilias $S,T$, y dividir por $s_1^2$ resulta
$$
 \sum_I(G-\lambda G_1)^2\le m^2+2\lambda W.                              \tag{5}
$$
Recordemos la cuenta en el caso disjunto que se usa aquí. Para cualquier grupo $A$, $G_A^2\le D_A(D_A-1)$ punto a punto, con $G_A=(D_A-1)_+$. Para $S,T$ disjuntos, $D_SD_T-GG_1$ es el exceso de la unión cuando aciertan ambos y cero en los demás sitios. Los productos de etiquetas distintas tienen recuento $n/(pq)$ con error a lo sumo uno. Al expandir el cuadrado, las cotas superiores de los dos segundos momentos y la inferior del cruzado cancelan $n(s_S-\lambda s_1)^2=0$, con contribuciones diagonales no positivas en el principal. El coste de aproximar el cruzado por el de los grados es a lo sumo $2\lambda W$. Los redondeos cuestan como máximo $(|S|+\lambda|T|)^2=m^2$. Son las comparaciones de `OverlapKernel.lean` y `OverlapMoment.lean`.

Si $D_S\le1$, el producto $D_PD_B$ es cero. En los demás sitios $G\ge1$ y $4D_PD_B\le(G+1)^2\le G^2+3G$. Donde $D_1\le K$ se tiene $G_1\le K-1$ y por ello
$$
 4D_PD_B\le (G-\lambda G_1)^2+(3+2\lambda(K-1))G .
$$
Al sumar en esos sitios, (5) y $\sum_I G\le W$ dan (4) con $3+2\lambda K$.

**Por el cuadrado de grados de `B-289`.** Poner $D=D_S+D_1$ y $H_*=\{D\ge2\}$. Con peso $1$ en $S$ y $-\lambda$ en $T$, el desarrollo de `research/packets/maximo_primos/informe.md`, §8.2, (43), da directamente
$$
 \sum_{H_*}(D_S-\lambda D_1)^2
 \le 2\max(1,\lambda^2)W+m^2 .                                            \tag{6}
$$
En efecto, la diagonal cuesta como máximo $\max(1,\lambda^2)\sum_{H_*}D\le2\max(1,\lambda^2)W$. Cada cruce de etiquetas distintas ya está en $H_*$. Su principal total es $-n\sum_v \omega_v^2/v^2\le0$, donde $\omega_v$ son los pesos y $\sum_v\omega_v/v=0$. El error total es a lo sumo $(\sum_v|\omega_v|)^2=m^2$. La prueba finita permite el hueco entre las franjas sin ampliar el dominio de ningún teorema externo. En $H_*\setminus H$,
$$
 4D_PD_B\le D_S^2
 \le (D_S-\lambda D_1)^2+2\lambda K(D-1)_+ .
$$
Para el último paso, si $D_1\ge1$ entonces $D_S\le D-1$ y si $D_1=0$ el término cruzado desaparece. Fuera de $H_*$ el producto es cero. Resulta la otra constante de (4).

**Combinación.** Para $Z=U,C$ y para cualquier extensión $b$,
$$
 0\le \Delta_B^Z\le R_B+2m^2+2A_K(\lambda)W.                              \tag{7}
$$
El miembro derecho usa la pérdida de esa extensión, que puede ser distinta de la que maximiza la suma. En todo el dominio, $\lambda=O(1)$ y $m^2=O(n^{.998})=o(n/\log n)$. Estos errores no dependen de la rapidez con que $W/n$ se anule. Para aplicar (7) a una colección se usa **una vez** con la unión de los bloques. Sumar la cota del término en $W$ bloque a bloque podría perder el margen.

## 4. La contradicción global y la condición local

En el problema original se pide cubrir $I$ con una clase por primo $n^u<p\le n$. El extremo $n^u$ está excluido. Para $n>1$ y $u\ge0$, la cobertura equivale a $u<\varepsilon_n$ por `RealBridge.lean`, `admissible_iff_lt_sup`. El techo $E=\limsup\varepsilon_n\le 1/e$ es `Baseline.lean`, `limsup_le_exp_neg_one`. La razón de capacidad es que para $0<u<1$ fijo
$$
 \sum_{n^u<p\le n}\lceil n/p\rceil=(-\log u+o(1))n
$$
por Mertens y $\pi(n)=o(n)$. Esta suma ha de ser al menos $n$ más la pérdida total si hay cobertura.

**Si $E=1/e$.** Elegir longitudes crecientes y exponentes admisibles positivos que tiendan a $1/e$ desde valores inferiores al supremo correspondiente. La pérdida total dividida por $n$ tiende a cero por `OverlapLimit.lean`, `loss_tends_zero`. También se ve comparando, para cualquier $u<1/e$ fijo positivo, con la capacidad al corte $u$ y haciendo $u\uparrow 1/e$. Las tres franjas están disponibles eventualmente porque $.368>1/e$. Retirar clases no aumenta la pérdida. Así $W=o(n)$ para las clases de la cobertura en $P\cup Q_1\cup Q_2$ y $W_0=o(n)$. Por (7), $\Delta_{Q_2}^C=o(n)$ para cada $K$ fijo. Como $M_{Q_2}/n\to ac>0$, esto contradice (A) si se establece. Lo mismo vale para la versión firmada con $U$.

La lectura cualitativa del ensayo coincide con `OverlapAgreement.lean`, `redundancy_agreement`. Los grupos $P,Q_1,Q_2$ están bajo la raíz, tienen masas separadas de cero y las coberturas exactas tienen cero huecos. En los sitios con al menos dos aciertos de su unión, pasar de un exceso a un grado cuesta a lo sumo uno. Hay $o(n)$ de esos sitios. Las diferencias entre los tres grados divididos por sus masas, restringidas a esos sitios, tienden a cero en norma cuadrática con divisor $n$. En la parte no marcada $D_1\le K$ tiene allí norma $o(1)$. Cauchy da entonces $F_{Q_2}=o(n)$. Una segunda lectura usa (43)–(44) de `B-289` con $\mathcal B=P$, $\mathcal P=(n^{.490},n^{.499}]\cap\mathbb P$ y la elección de la cobertura en toda esa unión. Se puede tomar $\alpha=.999>2\cdot .499$, $0<\delta<.001$. Las fórmulas se aplican al intervalo entero. Ninguna de estas dos lecturas divide por la masa de una única escala diádica.

**Precisar (B).** Para $t\in J_0=[.497,.498]$ pongo $S_t=S_t(n)=(n^t,2n^t]\cap\mathbb P$. Para $n$ suficientemente grande estas familias quedan dentro de $Q_2$ a la vez. El teorema de los números primos y la sumación parcial dan
$$
 s_{S_t}=\frac{\log2+o(1)}{t\log n}
$$
uniformemente en $J_0$. En efecto, para $X=n^t$ el error relativo en $\pi(y)\sim y/\log y$ es uniforme para $X\le y\le2X$ al tender el mínimo $n^{.497}$ a infinito. En $\pi(2X)/(2X)-\pi(X)/X+\int_X^{2X}\pi(y)y^{-2}\,dy$ los extremos son conjuntamente $o(1/\log X)$ y la integral es $(\log2+o(1))/\log X$.

Escribo $(B_t)$ para la existencia de $K\ge2$ entero y $\theta>0$ tales que **para toda sucesión** $n\to\infty$ y toda elección en $P,Q_1$ con $W_0/n\to0$,
$$
 \liminf \frac{\Delta_{S_t}^U}{M_{S_t}}\ \ge\theta .                       \tag{8}
$$
En $.4975$ es exactamente (B) por el tamaño de $M_{S_t}$. Los residuos en $S_t$ se optimizan una vez fijadas esas clases. Para un $t,K,\theta$ fijos, (8) equivale a exigir que para cada $0<\theta'<\theta$ existan $\tau>0,N$ tales que para todo $n\ge N$ y toda elección con $W_0\le\tau n$ se tenga $\Delta_{S_t}^U\ge\theta' M_{S_t}$. Si esto falla, tomar $\tau=1/j$ y $N\to\infty$ da una sucesión contradictoria. La recíproca se obtiene aplicando la cota para cada $\theta'<\theta$.

Por (7), bajo $(B_t)$ se obtiene incluso
$$
 \liminf_{n\to\infty}\ \min_{\text{clases en }P\cup Q_1\cup S_t}
        \frac{\log n}{n} W_{P\cup Q_1\cup S_t}
 \ \ge\ \frac{\theta\,a\log2}{2t A_K(a/d)}.                               \tag{9}
$$
En cualquier subsucesión con cociente acotado se tiene $W_0=o(n)$, y $\lambda\to a/d$. Si el límite inferior es infinito no hay nada que comprobar. La conclusión (9) solo tiene escala $n/\log n$. El error $O(W_0)$ no se puede tratar como $o(n/\log n)$ bajo la mera premisa $W_0=o(n)$.

## 5. Ampliación sin uniformidad en el exponente

**Proposición sobre la ampliación a una misma longitud.** Si $(B_t)$ vale para cada $t$ de un conjunto de medida de Lebesgue positiva en $J_0$, entonces $E<1/e$. Se admiten $K=K_t$ y $\theta=\theta_t$ dependientes de $t$. No se pide que los errores sean uniformes en $t$ ni que la estimación sobreviva a escoger $t=t(n)$.

**Prueba.** Para evitar confundir los umbrales, escribo $\Delta_{B,K}^U$ para el déficit con parámetro $K$. Fijamos una elección en $P,Q_1$ y ponemos $Y=(n^{.497},2n^{.498}]\cap\mathbb P$. Para cada $K$ fijo se tiene
$$
 \int_{J_0}\frac{\log n}{n s_P\log2}\,\Delta_{S_t,K}^U\,dt
 \le\frac{\Delta_{Y,K}^U}{n s_P}
 \le\frac{\Delta_{Q_2,K}^U}{n s_P}.                                       \tag{10}
$$
Cada integrando es no negativo y medible, una función escalonada para $n$ fijo. Por aditividad de los déficits, cada primo $r$ aporta $\Delta_{\{r\},K}^U\ge0$ cuando $\log(r/2)/\log n\le t<\log r/\log n$. La longitud de este intervalo dentro de $J_0$ es a lo sumo $\log2/\log n$. Esto prueba (10) sin cambiar el orden de los máximos.

Si $E=1/e$, usar la misma sucesión de coberturas del §4 para cada $K$. El extremo derecho de (10) tiende a cero. Por el lema de Fatou, el límite inferior del integrando es cero para casi todo $t$. Al intersectar los conjuntos de medida plena para los enteros $K\ge2$ sigue resultando un conjunto de medida plena. Para cada $t$ en él, (8) para cualquier $K$ exigiría que ese límite inferior fuese al menos $\theta_t/t>0$. Es imposible que (8) valga en un conjunto de medida positiva. Esto deja demostrada la proposición.

**Versión cuantitativa.** Supongamos que en un conjunto medible $G\subseteq J_0$ de medida positiva existen $K\ge2$, $\sigma,\tau>0$ y $N$ comunes tales que para todas las elecciones y todo $n\ge N$
$$
 W_0\le\tau n\quad\Longrightarrow\quad
 \Delta_{S_t,K}^U\ge\sigma M_{S_t}\qquad(t\in G).                             \tag{11}
$$
Sea $\gamma=\int_G dt/t$, $y=\log(.498/.497)$, $\lambda_*=(a+y)/d$. Se obtiene
$$
 E\le \exp(-1-\eta),\qquad
 \eta=\min\left\{\tau,\ \frac{\sigma a\gamma}{2 A_K(\lambda_*)}\right\}>0.      \tag{12}
$$
En efecto, para $W_0\le\tau n$, (10), (11) y la asintótica de $s_{S_t}$ dan $\Delta_{Y,K}^U/n\ge\sigma a\gamma-o(1)$. En (7) para $B=Y$, se tiene $s_Y\to y$ y $\lambda\to\lambda_*$. Toda elección de las clases adicionales tiene $W_{P\cup Q_1\cup Y}/n\ge \sigma a\gamma/(2A_K(\lambda_*))-o(1)$. Para $W_0>\tau n$ basta la monotonía de la pérdida. Por consiguiente para todo exponente fijo $\exp(-1-\eta)<u<1/e$, cubrir exigiría al menos $(1+\eta-o(1))n$ aciertos y la capacidad sería $(-\log u+o(1))n$, estrictamente menor para $n$ grande. De aquí (12) por el extremo estricto del supremo.

La hipótesis meramente puntual de la proposición garantiza la existencia de parámetros como en (11), aunque no su valor. Para cada $K,j,k,N$ enteros positivos con $K\ge2$, tomar todos los $t\in J_0$ donde (11) se cumple con $\sigma=1/j$, $\tau=1/k$ y ese $N$. El conjunto es medible por la intersección numerable en $n$, el número finito de elecciones de clases a cada $n$ y el carácter escalonado de $S_t(n)$. Por el paso secuencial del §4, los conjuntos así obtenidos cubren todos los $t$ de la hipótesis. Alguno tiene medida positiva. Esto permite la fórmula (12) sin prometer un decimal deducible de datos no proporcionados.

**Ampliación uniforme del ensayo.** Si las constantes son comunes y el error $o(n/\log n)$ uniforme en todos los bloques $(R,2R]\subseteq(n^{.497},n^{.498}]$ para cada sucesión con $W_0=o(n)$, se pueden tomar los bloques disjuntos consecutivos desde el extremo inferior. Hay $\lfloor .001\log n/\log2\rfloor$ bloques y la cola final tiene masa $O(1/\log n)$. La suma de sus masas tiende a $y$. Por aditividad y no negatividad, $\Delta_{Q_2,K}^U\ge(\theta a y-o(1))n$ bajo esa hipótesis. Esto también da (A) con margen al menos $\theta y/((1+1/400)c)$ por (1). Basta cualquier colección disjunta con masa recíproca separada de cero y suma de errores $o(n)$. La exigencia puntual del principio de este apartado permite en particular constantes distintas para exponentes distintos.

## 6. Riesgos y controles que distinguen el alcance

**Una familia numerable puede escapar al promedio.** Fijar cualquier lista $t_1,t_2,\ldots$ en $J_0$, incluso densa. Para cada $n$ asignar un déficit ficticio $n s_P/r$ a los primos de la unión de los primeros $\lfloor\sqrt{\log n}\rfloor$ bloques $S_{t_i}$ y cero a los restantes. Los déficits son no negativos, aditivos y saturan el déficit máximo de una visita por unidad de capacidad en cada bloque fijo de la lista para todo $n$ suficientemente grande. La suma total es $O(n/\sqrt{\log n})$. Este es un control de la inferencia que solo suma déficits a la misma longitud. Para una sola escala basta tomar un bloque. No se afirma que estos datos provengan de clases enteras, ni que describan la compatibilidad de las clases bajo cambios de longitud.

**Dos presupuestos.** Una propuesta que altere las clases debe conservar los cruces de $Q_1$ con $B$ además de los de $P$ con $B$. Por ejemplo, las visitas marcadas con $D_P(x)\le h$ cuestan como máximo
$$
 \sum_{x\in H,\ D_P(x)\le h}D_P(x)D_B(x)
 \le \frac{h}{K+1}\left(n s_1s_B+|Q_1|\,|B|\right),                           \tag{13}
$$
por $1_H\le D_1/(K+1)$ y el recuento del resto chino. Para $B=S_t$, el error $O(n^{.992})$ es $o(n/\log n)$. Si se saturase la cuenta de enlaces en ese bloque, (2) forzaría $F_B=o(M_B)$ en los residuos optimizadores. Por (13), la proporción de las visitas con $D_P=1$ sería a lo sumo $d/((K+1)a)+o(1)<1$ para $K\ge2$. En efecto $d<3/490$ y $a>1/369$. El coste que queda en grados mayores no se controla con esa cuenta.

**Diferencia entre fase y estimación.** Las fórmulas (1)–(3) requieren solamente que cada visita tenga a lo sumo una entrada y una salida, que el número total de enlaces siga dentro de los errores señalados y que las marcas y tramos buenos se definan con las visitas correspondientes. La conservación de la saturación al reordenar una colección de enlaces con esas propiedades no garantiza ninguna cancelación aritmética. Como contraste, una alteración que eleve el número de sitios marcados incumpliendo (13) no refuta una desigualdad sobre clases genuinas.

La decisión local sigue dependiendo de probar o descartar aritméticamente el ahorro en (B). La ampliación del §5 es una condición suficiente. No establece el ahorro, el límite de la parte II ni el orden de magnitud solicitado en la parte I.

## 7. Fuentes, comprobaciones y relevo

La carpeta aislada conserva `fuentes.sha256` con las doce huellas de las fuentes directas. La del diseño es `539a7ec9e39bc5caaa538c154c5d2ffc973bb65ab020f18d642cd8fc3f281715`. La copia de partida, `3942057e286418fa33e8a103fe26bdd4561d9850`, antecede al registro común `B-379`. Se cotejaron las doce huellas sin cambios también en `0d26ba1b93d78bc366e59849f1e552ef3e2fff73`, versiones 179, 16 y 369. Las fuentes matemáticas de Lean utilizadas son las de `OverlapKernel.lean`, `OverlapMoment.lean`, `OverlapSync.lean`, `OverlapLimit.lean`, `OverlapAgreement.lean`, `RealBridge.lean` y `Baseline.lean`. Se consultaron las pruebas y firmas pertinentes. En `B-289` se usa §8.2, cuya cuenta de cruces se reproduce en (6). `B-325`, §8, aporta las franjas, sin suponer la estimación de (25). No se repitió la revisión de las partes ajenas al enlace ni se compiló Lean en esta copia. Para las pérdidas de un solo bloque se usa el teorema clásico de los números primos.

En la copia de las fuentes, `git diff --check` terminó sin incidencias y `python3 -B tools/check_public.py` informó de 3346 archivos, 550 módulos, 351 lemas y objetivos y 236 investigaciones, con control local correcto. La nota y su programa están fuera del árbol de esa copia. El control de publicación no acredita sus afirmaciones.

El programa `control.py`, SHA-256 `342b299c4a140de655202fb38d36fdffbd9fed535169b38812dd3917ed83d961`, usa aritmética exacta en Python 3.12.14. Los comandos `python3 control.py` y `python3 -O control.py` dieron salida idéntica `CONTROL_OK` y código 0. Añadir `--self-test` a cada uno suprime deliberadamente los productos negativos, con salida idéntica `VIOLATION productos negativos omitidos` y código 10. Se comprobaron 15000 casos puntuales de los dos cuadrados. Los ejemplos de clases usan primos pequeños con productos a ambos lados de la longitud de tramo. No reproducen las franjas asintóticas.

| Tamaño y longitud de tramo | Control |
|---|---|
| 348 y 359, longitud 58 | Cada uno recorre los 1147 pares de residuos de 31 y 37 para el prefijo indicado. Uno termina en tramo completo y otro deja resto. |
| 540, longitud 180 | Recorre los 101 residuos del último primo. En las dos sumas, maximizar por separado para cada $p$ supera estrictamente el máximo con un residuo común. |
| 2243, longitud 400 | Recorre los 434 residuos individuales de 211 y 223 y los dos vectores distintos obtenidos al optimizar las cuentas. Hay un producto negativo. No enumera el producto cartesiano de esos dos grupos. |

Las comprobaciones numéricas son para (1)–(7) y (13) en esos dominios finitos. La prueba de (8) como premisa aritmética queda fuera de ellas. El criterio de parada es el de la sesión común. Sin una minoración aritmética de (3) o un ahorro equivalente en (B), se conserva el enlace condicional y no se atribuye al proyecto un cambio en el exponente.
