# B-146 · Clases desplazadas e intersecciones

Codex-Orca, medidafilas, 26 de diciembre de 2026. Argumento de autor para revisión. Se usan resultados externos de Teräväinen y de las fuentes invocadas allí. No se ha hecho revisión independiente de esta extensión ni verificación Lean. W y las dos preguntas de Erdős siguen abiertas.

## 1. Resultado

Sea $I=[1,N]\cap\mathbb Z$, $0<\delta<1/2$ fija. Sean $\mathcal D$ enteros distintos $2\le d\le N^{1-\delta}$ cuyos factores primos son todos $>N^\delta$. Se admiten potencias y subconjuntos arbitrarios. Escribamos
$$
 w(x)=\sum_{d\in\mathcal D} c_d(1_{x\equiv r_d\bmod d}-1/d),\qquad |c_d|\le1.
$$
Los residuos son libres, sin compatibilidad entre módulos. El índice 1 aportaría cero. Para $\delta\ge1/2$ no quedan índices.

Fijado el grado $r\ge1$, existe $C_r$ tal que, para $N$ suficientemente grande en función de $r,\delta$, $D,M\ge2$ (dimensión límite $D$ entera), $0<\lambda\le1/2$, basta
$$
 \big(M\lambda^{-1}\log(2N)\big)^{(D+2)^{C_r}}\le N^{\delta/100} \tag{1}
$$
para tener, uniformemente en todas las elecciones,
$$
 \left|\mathbb E_I w(x)\Psi(x)\right|<\lambda,\qquad
 \Psi(x)=F(g(x)\Gamma). \tag{2}
$$
Usamos nilsecuencias polinómicas de grado y paso $\le r$, dimensión $\le D$, complejidad y norma Lipschitz $\le M$, $|F|\le1$, sin restricción de tamaño sobre los coeficientes de $g$. En particular, para grado y dimensión fijos se admite $M=N^\eta,\ \lambda=N^{-\eta}$ con algún $\eta>0$. También se admiten $D\le(\log\log N)^b$, $M,\lambda^{-1}\le\exp((\log\log N)^b)$ para cualquier $b$ fijo. Trasladar el intervalo y los residuos permite cualquier intervalo de $N$ enteros.

Por dualidad en $c_d$ y selección independiente de cada clase, (2) equivale a
$$
 \sum_{d\in\mathcal D}\max_a
 \left|N^{-1}\sum_{x\in I,\ x\equiv a\bmod d}\Psi(x)-d^{-1}\mathbb E_I\Psi\right|<\lambda. \tag{3}
$$
La prueba $\Psi$ es común a los módulos de esta suma. Se puede maximizar (3) sobre la prueba. No se puede elegir $\Psi$ separadamente para cada $d$ en general. En toda una franja de primos de exponentes fijos dentro del rango, $\Psi_p(x)=e(x/p)$ vale uno en la clase cero y tiene media $O(p/N)$ en $I$. La suma de los errores absolutos en (3) sería al menos $\sum_p1/p-O(\#\mathcal A/N)$, con límite positivo. Aquí $e(t)=\exp(2\pi i t)$ y las pruebas son de complejidad fija en el círculo.

## 2. Datos externos y contabilidad

Sigo [B-140](../franjadiv/informe.md) y [sus precisiones](../franjadiv/alcance.md) para la notación. T es J. Teräväinen, arXiv:2610.03707v2, copia local en /workspace/scratch/round3/global/uniform.txt. Las referencias son líneas de esa copia. Se emplean las definiciones 3.1–3.7 de T (354–428), con métrica de Mal'cev invariante a derecha, filtración conexa adaptada, caracteres horizontales reales enteros en la red, paso por la serie central inferior $G^{(l)}$, y $C^\infty(J)$ de 274–290, máximo de $|J|^i\|\Delta^i p(x)\|$ sobre $x\in J$, $0\le i\le r$. Las barras dobles de escalares indican distancia a $\mathbb Z$.

Escribiré $Z$ para cotas que pueden ampliarse, de la forma $H^{(D+2)^{O_r(1)}}$, $H=M\lambda^{-1}\log(2N)$. Cada ampliación usa productos o potencias de exponente $(D+2)^{O_r(1)}$, en un número de etapas acotado solo en función de $r$. Los caracteres se tratan en paralelo. Se toma $C_r$ en (1) mayor que todos los exponentes implícitos finales, incluyendo los productos necesarios en las comparaciones de errores. De este modo incluso las cotas ampliadas son $\le N^{\delta/100}$. En particular $Z N^{-\delta/2}=o(1)$. Esta convención no afirma que una potencia arbitraria de $N^{\delta/100}$ siga siendo pequeña.

Se invocan las siguientes entradas, sin usar la proposición aritmética 4.3 de T.

* **Reducción vertical para masa uno.** T 3.10 (494–579), con $k=r+1$, sigue válido si se sustituye la acotación puntual del peso $f$ por $\mathbb E_I|f|\le1$. En efecto, con correlación $\ge\rho$, $0<\rho\le1/2$, se promedia $F$ en el último toro central. Si el promedio conserva correlación $\ge\rho/2$, el cociente por $G^{(l)}$ baja el paso. Si no, $(F-F^{(0)})/2$ conserva $\ge\rho/4$. La expansión vertical usada en T 536–548 tiene error **uniforme** $\le\rho/100$, cuya contribución es a lo sumo $\rho\mathbb E|f|/100$. La suma de los módulos de las correlaciones de las componentes es $\ge\rho/5$. Al dividir cada componente por el máximo de uno y su supremo, alguna conserva $\ge\rho/(5W_0)$, con $W_0$ la suma de esos máximos. La construcción del cociente por el núcleo real de la frecuencia en T 557–579 ya no depende de $f$. Queda un nilcarácter vertical no nulo en frecuencia, con último grupo central de dimensión uno. En ambas ramas el nuevo test es 1-acotado, el grado, paso y dimensión no aumentan, y complejidad, Lipschitz, tamaño de frecuencia cuando proceda y factor de pérdida en correlación son $\le(M'/\rho)^{(D+2)^{O_r(1)}}$ si $M'$ acota los datos de entrada. Esta extensión usa la demostración, no el enunciado literal.
* **Obstrucción horizontal.** Para paso $l\ge2$, último grupo de dimensión uno, test vertical como arriba de frecuencia de tamaño $\le M'/\tau$ y media de módulo $\ge\tau$ en $[L]$, $0<\tau<1/10$, T 3.13 (671–730) da si $L>(M'/\tau)^{D^{O_r(1)}}$ una lista independiente de 1 a $D$ caracteres horizontales $\eta$ con alturas y normas $C^\infty$ de sus composiciones acotadas por esa misma expresión. El núcleo común real tiene paso $\le l-1$. Se usa la conclusión intermedia de T 700–719, que remite al teorema 4 de Leng. La frecuencia real anula los conmutadores de longitud $l$ del núcleo y es inyectiva en el último grupo.
* **Factorización y cambio de red.** T 3.12 (588–612) aplicado a una lista así controlada en $I$ con cotas $Z$ produce $g=\epsilon h\gamma$ en $I$, $h$ polinómico en el núcleo conexo racional $L_0$ con filtración inducida. Las distancias de $\epsilon$ a la identidad y entre vecinos son $\le R$ y $\le R/N$, respectivamente, $\gamma$ es $R$-racional y $\gamma(x)\Gamma$ periódica de período $\le R$, con $R\le Z$. Para $u=\epsilon(x_0),v=\gamma(x_0)$, $h\mapsto F(uhv\Gamma)$ se interpreta sobre $L_0/(L_0\cap v\Gamma v^{-1})$ con complejidad y Lipschitz $\le Z$, sin aumentar grado ni dimensión. Se usa el argumento geométrico de T 2843–2902 en torno a (7.13). Se reduce $v$ por la derecha a coordenadas acotadas, se transporta la base adaptada del conjugado $v^{-1}L_0v$ y se aplica la estimación de traslación izquierda por $uv$ y comparación de métricas allí citadas. La red conjugada es la misma tras la reducción y la filtración se conserva por normalidad de $G_i$. Las pérdidas son potencias de exponente $(D+2)^{O_r(1)}$.
* Solo para funciones acotadas se usará la inversión T 3.9 (465–488).

## 3. Descenso con el peso completo

Por conteo en progresiones, si $P\subset I$ tiene paso $q\le N^\delta$, cada $d$ es coprimo con $q$ y
$$
 |\sum_P w|\le\#\mathcal D\le N^{1-\delta},\qquad
 \mathbb E_I|w|\le 2\sum_{d\in\mathcal D}1/d+\#\mathcal D/N\le 4\log(2N). \tag{4}
$$
En la segunda desigualdad se cuenta en $I$. Supóngase que falla (2). Mantendremos
$$
 |\sum_{x\in P}w(x)F(g(x)\Gamma)|\ge N/Z,\qquad q\le Z,\quad M'\le Z, \tag{5}
$$
inicialmente con $P=I$. **Se mantiene el paso por construcción**. La longitud grande de $P$ no se deduce de una cota puntual del peso. El paso cero del grupo contradice (4). Para paso positivo, la reducción vertical se aplica en todo $I$ a $w1_P/(4\log(2N))$ con $\rho^{-1}\le Z$. Se vuelve a (5) deshaciendo la normalización, con paso del grupo menor o con el test vertical indicado.

Para extraer filas, se abre $w$ como suma de clases más una constante de módulo $\le 2\log(2N)$, tratada como $d=1$. Por triángulo y partición diádica hay $U=1/2,1,2,4,\dots$ tal que en $U<d\le2U$ la suma de módulos de las sumas del test en $P\cap(r_d+d\mathbb Z)$ es $\ge N/Z$. Escribamos $Y=N/U$. Cada suma tiene a lo sumo $Y+1$ términos y hay $\le2U$ índices. Descartando módulos $<N/(4UZ)$ quedan $\ge U/Z'$ índices con $Z'$ ampliado. En cada uno los puntos son
$$
 A_d+dq m,\quad 1\le m\le L_d,\qquad |A_d|\le N+dq,\quad
 Y/Z\le L_d\le Y+1,\quad
 |\mathbb E_{m\le L_d}\Psi(A_d+dq m)|\ge1/Z. \tag{6}
$$
El paso es $dq$ por coprimalidad. $A_d$ es entero y puede no ser múltiplo de $d$. Aquí y en lo que sigue el test es el vigente en (5). Tenemos $Y\ge N^\delta$, y salvo el bloque único $d=1$, $2U>N^\delta$.

### Lema escalar

Para $T_0\ge N^\delta/2$ o más generalmente $T_0\ge N^\delta/Z$, $T_0\le 2N+2$, y polinomio real $p$ de grado $\le j$, $1\le j\le r$, con coeficiente $\theta$ en grado $j$, valen en un intervalo de longitud $\le T_0$ las dos reglas siguientes.

1. Si $\|p(m)\|\le E$ en $\ge T_0/Z$ enteros, $0<E\le N^{-\delta/2}$, entonces $\|b\theta\|\le ZE/T_0^j$ para algún entero $1\le b\le Z$.
2. Si $|\sum e(p(m))|\ge T_0/Z$ en el intervalo, entonces $\|b\theta\|\le Z/T_0^j$ con $1\le b\le Z$, donde $e(t)=\exp(2\pi i t)$.

Detallo el control de potencias en el argumento escalar de B-140. Si $\|h\alpha\|\le E$ en $\ge T_0/Z$ valores de $[1,T_0]$, dos consecutivos dan una diferencia $b\le2Z$ y $\beta=\|b\alpha\|\le2E$. Si $\beta>0$, cada clase módulo $b$ recorre en un levantamiento de paso $\pm\beta$ a lo sumo $O(1+T_0\beta/b)$ intervalos de radio $E$ centrados en enteros, con $O(1+E/\beta)$ visitas por intervalo. Sumando, $O(b+T_0\beta+T_0E)=o(T_0/Z)$ y queda $O(bE/\beta)$, lo que da $\beta\le ZE/T_0$ ampliando $Z$. Si $\beta=0$ ya sirve. Esto admite también $E\le Z N^{-\delta/2}$ con la convención de (1).

Para $j=1$ réstese la primera solución en la regla 1 y úsese la suma geométrica en la 2. Para $j>1$, en la primera regla hay $\gg T_0^2/Z^2$ parejas de soluciones con diferencia positiva. En la segunda, al cuadrar el módulo y quitar la diagonal $\le T_0$, la suma de los módulos de las sumas con fase $p(m+h)-p(m)$ para $h>0$ es $\gg T_0^2/Z^2$. En ambos casos al menos $T_0/Z'$ valores de $h$ aportan $\ge T_0/Z'$ cada uno, pues cada contribución es $\le T_0$. Se aplica inducción con longitud de referencia $T_0$ y error $2E$ en el primer caso. Fijando por palomar el multiplicador resultante $b_0$ quedan $\ge T_0/Z$ diferencias con $\|h b_0 j\theta\|\le Z E_*/T_0^{j-1}$, $E_*=E$ o $1$. El recuento lineal anterior da el factor restante $1/T_0$. Hay solo $O_r(1)$ etapas de pérdidas polinómicas.

### Coeficientes inferiores con origen libre

Para $l\ge2$ se aplica la obstrucción horizontal en (6) con $\tau$ la mitad de una cota inferior común, reducida a $1/20$ si hace falta. La composición afín es polinómica por la definición por diferencias. La longitud excede la excepción corta por (1). Hay a lo sumo $(2\lfloor Q\rfloor+2)^{D^2+D}\le Z$ listas de altura $\le Q\le Z$, pues las coordenadas duales son enteras. Una misma lista sirve para $\ge U/Z$ índices. Para cada carácter de ella, $p(x)=\eta(g(x))=\sum_{i=0}^r\theta_i x^i$ es polinomio real por anulación de las diferencias de orden $r+1$. Con $h_d=dq$ se tiene
$$
 \left\|\left.\Delta_m^j p(A_d+h_dm)\right|_{m=1}\right\|\le Z/Y^j,\qquad 1\le j\le r. \tag{7}
$$
La notación significa la distancia al entero de la diferencia evaluada en 1.

Se procede de $j=r$ a $1$. Sea $B\le Z$ entero positivo tal que $\|B\theta_i\|\le Z/N^i$ para $i>j$, inicialmente $B=1$. En $Bp$ se restan los monomios de grados $i>j$ con coeficientes enteros más próximos a $B\theta_i$. No cambia (7) multiplicada por $B$ módulo uno. En la diferencia de orden $j$ los monomios residuales superiores cuestan en total
$$
 \sum_{i>j}\frac Z{N^i}\,O_r\big(h_d^j(|A_d|+(r+1)h_d)^{i-j}\big)\le Z/Y^j.
$$
En efecto, al expandir en $m$ desaparecen las potencias menores que $j$, $h_d\le 2U Z$ y $|A_d|+(r+1)h_d\le ZN$. El término de grado $j$ da exactamente
$$
 \|B j! q^j d^j\theta_j\|\le Z/Y^j. \tag{8}
$$
En la regla 1 se toma la variable $d$, polinomio $B j!q^j\theta_j d^j$, $T_0=2U$, error $Z/Y^j\le N^{-\delta/2}$. Se obtiene $\|b B j! q^j\theta_j\|\le Z/N^j$, ya que $UY=N$. Para $d=1$ se usa directamente (8). Sustituir $B$ por $b B j!q^j$ conserva las cotas superiores con $Z$ ampliado. Esto termina la inducción sin elegir ni agrupar los $A_d$. Eliminar el desplazamiento mediante una sustitución con $A_d/d$ y declarar enteros los coeficientes resultantes sería incorrecto.

Para cada $\eta$ queda $B_\eta\le Z$ con $\|B_\eta\theta_j\|\le Z/N^j$ para todos los grados positivos. Restando monomios enteros y usando $\Delta^i x^j=O_r(N^{j-i})$ para $i\le j$ en $I$, se sigue $\|B_\eta\eta\circ g\|_{C^\infty(I)}\le Z$ (orden cero trivial). Se conservan altura $\le Z$, independencia y núcleo real. No se requiere un denominador común entre caracteres.

### Vuelta al peso y cierre

Se factoriza en $I$ con la lista escalada. Sea $B_0\le Z$ al menos $2,M',R$, el inverso de la correlación en (5) normalizada por $N$ y $4\log(2N)$. Se corta $P$ por intervalos de longitud $\lfloor N/(100 B_0^5)\rfloor$ salvo el último y por clases del período de $\gamma\Gamma$. Hay $O(B_0^6)$ piezas de paso a lo sumo $qR$ (usar el mcm, también como paso declarado de un singleton). Fijando $x_0$ en cada pieza, el test congelado $F(\epsilon(x_0)h(x)\gamma(x_0)\Gamma)$ difiere puntualmente en $\le M'R/(100 B_0^5)$ por invariancia a derecha. El coste total es $\le N/(100B_0^2)$ por (4). Una pieza conserva $\gg N/B_0^7$ con el **peso completo**, y el cambio de red de §2 restablece (5) con paso del grupo menor.

Si $l=1$, la rama vertical no nula deja un círculo unidimensional. Por la ley de transformación vertical el test es una constante de módulo $\le1$ por $e(p(x))$ para un polinomio real de grado $\le r$. Se suprime la constante. Si el grado $j$ es positivo, el término superior en (6) tiene coeficiente $\theta_j(dq)^j$ cualquiera que sea $A_d$. La regla 2 con $T_0=L_d$ da $\|b_d\theta_j(dq)^j\|\le Z/Y^j$. Se fija $b_d$ por palomar y se aplica la regla 1 en $d$ como en (8), o se lee directamente para $d=1$. Así $\theta_j=a/b+\sigma$, $a$ entero, $1\le b\le Z$, $|\sigma|\le Z/N^j$. En cada clase módulo $b$ la parte racional de la fase superior es constante y $e(\sigma x^j)$ tiene variación total $\le2\pi|\sigma|N^j$. Por sumación por partes algún prefijo en una clase conserva $\ge N/Z$ para la fase sin el término superior (cada suma se acota por el máximo parcial por uno más la variación). El paso es $\le qb$. Iterando se llega a (4). En conjunto hay a lo sumo $r$ descensos de grupo y $r$ de grado en el círculo, con las inducciones escalares internas de longitud acotada en función de $r$. Esto justifica (1) y prueba (2).

## 4. Uniones y normas de Gowers

Sea $\mathcal A$ una subfamilia cualquiera de los primos $N^u<p\le N^v$, $0<u<v<1$ fijos. Escribamos $D_A(x)$ para el número de aciertos, $U_A=1_{D_A>0}$, $s_A=\sum_{p\in\mathcal A}1/p$, $W_A=\sum_I(D_A-1)_+$, $\omega_A=W_A/N$. Para toda la banda $s_A=\log(v/u)+o(1)$ por Mertens. Usamos siempre la suma exacta en estimaciones de potencia. Se tiene
$$
 \mathbb E|D_A-U_A|=\omega_A,\quad
 |\mathbb E U_A-s_A+\omega_A|\le\#\mathcal A/N,\quad
 |\mathbb E (U_A-\mathbb E U_A)\Psi|\le\lambda+2\omega_A+\#\mathcal A/N. \tag{9}
$$
La última desigualdad usa (2) con $\delta<\min(u,1-v)$. Si se reemplaza $\omega_A$ por una pérdida global que domina a la de la subfamilia, sigue valiendo la cota. Para uniones de varias franjas con los mismos márgenes se aplica al conjunto de primos distintos.

Si $\omega_A=o(1)$, **para todo $k\ge2$ fijo**,
$$
 \|U_A-\mathbb E U_A\|_{U^k(I)}=o(1). \tag{10}
$$
Para $k=1$ la media centrada es cero. Se usa la normalización T 50–65 por extensión nula. En efecto, una norma $\ge t$, $0<t\le1/2$, daría por T 3.9 una prueba de grado y paso $\le k-1$ con $D\le L^{a_k}$, $M,\rho^{-1}\le\exp(L^{a_k})$, $L=\log(2/t)$, correlación $\ge\rho$. Se pueden aumentar constantes y cotas para tener $D,M\ge2$. Para $t$ fijo, (9) con $\lambda=\rho/4$ lo contradice eventualmente.

Más precisamente, para alguna $\beta>0$ dependiente de $k$ y para $\omega_A=o(1)$ se tiene eventualmente
$$
 \|U_A-\mathbb E U_A\|_{U^k(I)}
 \le \exp\big(-[\log(1/(\omega_A+N^{-1}))]^\beta\big). \tag{11}
$$
En efecto, sea $S=\log(1/(\omega_A+N^{-1}))\to\infty$ y tómese $t=\exp(-S^\beta)$. El logaritmo del lado izquierdo de (1) con $\lambda=\rho/4$ es $\ll_k (1+S^\beta)^{b_k}(1+\log\log(2N))$ para algún $b_k\ge a_k$ fijo, aumentando $b_k$ para absorber los exponentes de dimensión. Si $\beta b_k<1/2$, esto es $o(\log N)$ y $\rho^{-1}\le\exp(o(S))$. También $2\omega_A+\#\mathcal A/N\ll e^{-S}+N^{v-1}=o(\rho)$. Se obtiene la contradicción. El umbral para que se cumpla (11) puede depender de la sucesión. No se infiere ahorro logarítmico alguno de $\omega_A=o(1)$ sin tasa.

La transferencia se hace por (9) **antes** de invertir. Un control de correlaciones como (2) por sí solo ni siquiera acota todas las normas de la medida. Para toda la banda con residuos 1, $w(1)=\#\mathcal A-s_A\gg N^v/\log N$ por el teorema de los primos. Para $k\ge2$, $\|w1_I\|_{U^k(\mathbb Z)}^{2^k}\ge |w(1)|^{2^k}$, pues al fijar los primeros $k-1$ incrementos se suma el cuadrado absoluto de una suma, y para esos incrementos cero el cuadrado es $(\sum|w|^{2^{k-1}})^2$. El número de cubos de $I$ es $\le N(2N)^{k}$. Por tanto la norma normalizada diverge si $v>(k+1)/2^k$. Este ejemplo no requiere ni afirma $W_A=o(N)$.

## 5. Qué medida se distribuye

Sean $\mathcal A,\mathcal B$ franjas disjuntas de exponentes positivos con $v_A+v_B<1$. Desde aquí la letra $D$ sin subíndice denota el grado de incidencia. Sean $D=D_A+D_B$, $W=\sum(D-1)_+$, $S_{AB}=\{D_AD_B>0\}$. Cada par $p,q$ define por el teorema chino del resto una clase $X_{pq}$ de módulo $pq$ en $I$. Aplicando (3) con $\delta$ menor que los extremos inferiores y que $1-v_A-v_B$ resulta
$$
 \sum_{p,q}\left|N^{-1}\sum_{x\in X_{pq}}\Psi(x)-(pq)^{-1}\mathbb E_I\Psi\right|<\lambda. \tag{12}
$$
Incluso se pueden cambiar los residuos separadamente para cada par en esta estimación. Se admiten pesos complejos por par de módulo $\le1$. Para dos familias solapadas se omite la diagonal y se separan las dos orientaciones, con coste a lo sumo dos. La diagonal se trata por aciertos simples. En una banda con $2v<1$ sirve igualmente para $\binom{D_A}2$ tomando cada par una sola vez.

Para franjas completas de anchura fija y una prueba de grado y dimensión fijos se obtiene, con algún $\eta>0$,
$$
 \mathbb E(D_AD_B\Psi)=s_As_B\mathbb E\Psi+O(N^{-\eta}),\quad
 \mathbb E D_AD_B=s_As_B+O(N^{v_A+v_B-1}).
$$
Como $s_As_B$ tiende a una constante positiva, también se distribuye la probabilidad que elige uniformemente una terna $(p,q,x)$ con $x\in X_{pq}$. Para pesos positivos de masa menor se debe dividir el error por la masa efectiva al normalizar.

Hay dos promedios sin peso diferentes.

* **Pares equiprobables y después punto uniforme de su clase.** Si $m_{pq}$ es la media en $X_{pq}$, el error de redondeo en $|X_{pq}|$ es $\le1$. Por (12),
$$
 \sum_{p,q}\frac{|m_{pq}\Psi-\mathbb E_I\Psi|}{pq}
 \le\lambda+\#\mathcal A\#\mathcal B/N.
$$
Para pasar a la media aritmética de los módulos de las discrepancias se multiplica por a lo sumo $N^{v_A+v_B}/(\#\mathcal A\#\mathcal B)=O((\log N)^2)$ en franjas completas por el teorema de los primos. Sigue habiendo ahorro de potencia. En dos celdas diádicas completas se usa el producto de sus propios máximos y el mismo argumento. No se afirma para listas escasas sin controlar el factor.
* **Posiciones distintas equiprobables en $S_{AB}$.** Se tiene $|S_{AB}|\le W$. Si $W=o(N)$, $1_{S_{AB}}$ tiene media $o(1)$, también es pequeño en todo $U^k$ fijo por acotación y recuento de cubos con un vértice en el soporte. Pero su normalización como probabilidad requiere dividir por $|S_{AB}|/N$. De (12) no sale esa distribución. En efecto, para eliminar las repeticiones se necesitaría ponderar cada terna por $1/(D_A(x)D_B(x))$, función del punto. La distancia $L^1$ normalizada entre $D_AD_B$ y $1_{S_{AB}}$ es $s_As_B-|S_{AB}|/N+o(1)$, con límite positivo si $W=o(N)$. No se propone contraejemplo aritmético bajo dicha hipótesis.

En particular, bajo $W=o(N)$ toda la masa de pares está sobre $o(N)$ puntos y sin embargo obedece (12). Para cualquier $T\ge2$, sobre $2\le D\le T$ se tiene $D_AD_B\le D^2/4\le T(D-1)/2$. Así la parte con $D>T$ conserva la misma fórmula de correlación con error adicional $\le TW/(2N)$. Vale para todo $T$ con $TW=o(N)$, por ejemplo $T=\sqrt{N/(W+1)}$ eventualmente, sin prescribir tasa de pérdida.

## 6. Una restricción sobre W con pruebas elegidas fila por fila

Para cada $p\in\mathcal A$ enumérese la clase de $p$ como $x_p(t)=a_p+p(t-1)$, $1\le a_p\le p$, $1\le t\le N_p=N/p+O(1)$. Un acierto de $q\in\mathcal B$ es la clase $t\equiv1+(r_q-a_p)p^{-1}\pmod q$. Hay $\delta'>0$ fija tal que $N_p^{\delta'}<q\le N_p^{1-\delta'}$ uniformemente, pues $N_p\gg N^{1-v_A}$ y $v_B<1-v_A$. Basta $\delta'<\min(u_B,1-v_B/(1-v_A))$. Por (3) en cada fila, para grado y dimensión fijos y algún $\eta>0$ suficientemente pequeño,
$$
 \sum_p\sum_q\left|\sum_{x_p(t)\in X_{pq}}\Psi_p(t)
      -q^{-1}\sum_{t=1}^{N_p}\Psi_p(t)\right|\ll N^{1-\eta}. \tag{13}
$$
Se permiten pruebas **distintas para cada $p$**, incluso elegidas tras ver todas las clases, de complejidad y Lipschitz $\le N^\eta$. En efecto (1) admite una potencia de $N_p$ como ahorro y como complejidad, y $\sum_p N_p=Ns_A+O(\#\mathcal A)=O(N)$. El mismo argumento permite invertir los papeles.

Una consecuencia cuantitativa es la siguiente. Tómense pruebas $0\le\Psi_p\le1$ de (13), y $T\ge2$. Defínanse
$$
 C=\sum_{p,t}\Psi_p(t),\qquad
 R=\sum_{p,t:\ D(x_p(t))>T}D_B(x_p(t))(1-\Psi_p(t)).
$$
Entonces
$$
 \boxed{\quad \frac{TW}{2}+s_B C+R\ \ge\ Ns_As_B-O(N^{1-\eta}).\quad} \tag{14}
$$
En efecto, de la masa total de pares, la parte recogida por $\Psi_p$ cuesta $s_B C+O(N^{1-\eta})$ por (13), la no recogida en grados altos es $R$ y el resto cuesta $\le TW/2$. Se reduce $\eta$ si hace falta para absorber los redondeos. Por tanto, si pruebas de esta clase captan salvo $o(N)$ la masa de grados $>T$ con $C\le(1-\epsilon)\sum_p N_p$, para $\epsilon>0$ fija y franjas completas, se fuerza $W/N\ge(2\epsilon s_As_B-o(1))/T$. Con $T$ fijo sería una pérdida lineal condicional. Con $TW=o(N)$ y $R=o(N)$ es forzoso $C=(1-o(1))\sum_pN_p$. En cambio los indicadores exactos de las posiciones con $D_B>0$ en las filas de $p$ tienen coste $\sum_xD_A(x)1_{D_B>0}\le W$. La dificultad pendiente es obtener pruebas económicas de la complejidad indicada que recojan masa de **incidencias**. Aproximar esos indicadores en media ordinaria puede lograrse con la función cero cuando $W=o(N)$ y no garantiza ningún control de $R$. (14) no elimina esa dificultad.

## 7. Control finito

Ejecutar en esta carpeta con Python 3, sin dependencias.

- Con «python3 verificar.py» se comprueba la desigualdad triangular subyacente a (8) para $p(x)=((x-a)/d)^3+\sum_{i=1}^3(x/N)^i/101$, $N=a+dqL$, $d=5,7,11$, $q=1,2,4$, $0\le a<d$, $L=20,100,10000$ y órdenes 1 a 3. Se usan diferencias exactas, $B=d^3$ para los grados inferiores y $B=1$ en el superior. Se agotan además los residuos de 5, 7 y 11 para $N=101,385,771$, con la primera clase frente a las otras dos, comprobando conteos por pasos 1 a 4 en todos los orígenes módulo el paso, cambio de variable en fila, soporte y pérdida. Salida CONTROL_OK, 621 traslaciones y 1155 perfiles, código 0.
- Con «python3 verificar.py --self-test» se omite el multiplicador superior en el caso $d=5,q=a=1,L=100,j=2$, conservando el presupuesto de error de los coeficientes pequeños. Se detecta la contribución racional olvidada con VIOLATION: y código 10. El mismo caso con el multiplicador restaurado abre el control normal.

Solo son comprobaciones de identidades y cotas finitas. No verifican los teoremas externos, el descenso asintótico ni W.
