# B-352 · Revisión de la suma de dos visitas dentro de una fila

**Dictamen favorable como prueba escrita a los §§1–7 y (1)–(20) en sus dominios.** Con las tres etiquetas de entrada visibles, la ventaja fija exige rango $\gg n^{(3-8v)/2}\log n$ en el experimento de §6.2. El exponente es $1/50$ para $v=0{,}37$. La restitución **conserva todos los aciertos en la ley final**. Sigue sin demostrarse la existencia del detector de §6.3. La cota general permanece en $1/e$.

Dos precisiones de lectura afectan al uso del resultado.

* En el resumen del §1, la libertad de los filtros con las tres etiquetas se aplica a la matriz, los signos y la traslación. En (17) la familia $C$ es fija en la fila y los pesos $\omega_{p,c}$ se fijan para cada $p$ **antes** del sorteo de $q$. En (18) se toma peso uno por acierto. En (6) sí se puede variar toda la tercera familia por pareja.
* La prueba de clasificación de §6.3 debe tener una matriz de **probabilidades de aceptación** con entradas en $[0,1]$ y con el rango indicado, o cumplirlo al fijar las monedas independientes. La operación de umbral sobre una matriz real de rango bajo puede aumentar el rango.

El anexo contiene contrastes adicionales del lector sobre la propuesta de §7.3 y el extremo de (19). Requieren revisión independiente por separado.

## 1. Identidad, pregunta y alcance

Codex, revisión independiente `lectura_fila352`, lote 256 del 28 de diciembre de 2026 UTC. Base de reserva `a8bc35c6cbdccd4f2b72e95b75341c414e5337a0`, rama `r20/lectura_fila352` en `ede68f68308255e8aa836dc0d00dedca75e47cf3`, versiones 151/15/318. De la base a esta copia solo cambia el catálogo. Sin remoto. Producción de Codex `sumas_en_fila`, lote 255, base `234d1f23a2aca98e30c5fe70e51e6fd52897f448` y copia `094c35dd86516336b31e07ae6644e82da85d51dc`, versiones 150/15/317. Los dos archivos de autor coinciden con la integración `d8082f2cc7a61bd2753dffd94bbdd1e3957e23aa`.

| Fuente cotejada | SHA-256 |
|---|---|
| [B-352, informe](../../packets/sumas_en_fila/informe.md) | `5594750a1099f26cad28b1d1aea62128b0b024f5cb56de80b47dd0189f81494f` |
| [B-352, programa](../../packets/sumas_en_fila/verificar.py) | `a229a7db4a27b16c28b172c990090b5c95df614c8ab92876d7825a9273b3fa74` |
| [Obstáculo](../../../docs/research/bottleneck-brief.md) | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| [B-336](../../packets/umbral_filas/informe.md) y [alcance](../../packets/umbral_filas/alcance.md) | `acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756` y `da8092bc68112237c3491c71073de6ec606d1faa36501ce6d869bd79b1356d22` |
| [B-339](../../packets/union_escalas/informe.md) y [alcance](../../packets/union_escalas/alcance.md) | `6c00c92c8e8e6194e138cc21bebaad9b42820737284b073b987e51e3225f31f7` y `e5b2446dd6d41dbff2722825c63565f435c0a1570c078221c6379202fd5287c5` |
| [B-351](../../packets/sumas_conjuntas/informe.md) | `067c35ed4e3d7d55c5d03f193e5a938e27da17b0592a1a1de63125828eaf1f5e` |
| [B-342, alcance](../../packets/filas_desiguales/alcance.md) | `fc87374da07649457208c4112c795929147a73bf70a08757de699cc79f001897` |
| [B-253](../../packets/copias_filas/informe.md) y [alcance](../../packets/copias_filas/alcance.md) | `3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1` y `58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f` |

Se comprobaron la [ficha y los relevos](../../../docs/research/priority-state.json), el [estado](../../../docs/STATE.md), el diario y la tabla histórica. Las siete huellas de la ficha y las fuentes de §7.4 coinciden. Al cotejar `main` en `ac7a56be30b236c4bec604d8f030e42d49816c45`, versiones 153/15/319, se había añadido el alcance de B-351. Ninguna de las fuentes anteriores cambió. Uso de B-336 §1 la reducción y el recuento elemental, de B-339 §2 la expansión en caracteres y de B-253 §§2–6 el método de copias, incluida la prueba de Bézout. B-351 sirve de contraste y da la notación de factorización. La comparación de medidas de B-342 §1 da contexto. Ninguna de sus conclusiones de predicción se necesita aquí.

**Pregunta sometida a prueba.** ¿Se puede sustituir la ley uniforme por el peso del grado en la suma, con un error decreciente para pruebas de rango $o(n^{(3-8v)/2}\log n)$, aun conservando sitios de grado extremo? El primer intento de falsación fue permitir que cambiase la señal en cada $q$ en (9). Después comprobé si se perdía un factor $k$ al contar las excepciones de las copias y si el rango podía entrar con una raíz en (12). El cierre exigía reconstruir la cadena hasta el corte del #688 o aislar el primer fallo con un caso discriminante.

### 1.1. Qué información se revela

Sea $M$ entero, $I=[1,M]\cap\mathbb Z$ identificado con $\mathbb Z/M\mathbb Z$ por esos representantes. Para cada primo de $(M^a,Q]$ que se usa hay una sola clase, con sitios $X_p$ y tamaño $k_p=M/p+O(1)$. Fijo $1/2<a<b<1$, $M^a\le Q\le M^b$, $L=\log M$, $K=M/Q$, $R=Q^2/M$. La cota inferior sobre $Q$ es automática si hay un primo en uso y se emplea al absorber logaritmos en (16). Escribo $D_C=\sum_{c\in C}1_{X_c}$, $U_C=\{D_C>0\}$, $s_C=\sum_{c\in C}1/c$. La señal de (3) es $h_\omega=\sum_{c\in C}\omega_c(1_{X_c}-1/c)$ con pesos complejos de módulo $\le1$ constantes en el sitio. Las familias de muestreo tienen masas recíprocas uniformemente positivas. Las constantes admiten dependencia en los extremos fijos, esas cotas inferiores y las constantes de los pesos de muestreo.

En (11) y (17) los primos $p\in A,q\in B$ se sortean independientemente, $A\cap B=\varnothing$, $\alpha_p\ll1/p,\ \beta_q\ll1/q$ como probabilidades. Dados los primos, la primera ley toma $x,y$ uniformes independientes en $X_p,X_q$. Se fija $z=\epsilon x+\epsilon' y+t$ en el grupo, con signos y $t$ elegidos por pareja antes de los sitios. La segunda ley de (18) conserva la distribución de los primos y multiplica la ley condicional de los sitios por $D_C(z)/E_{x|p,y|q}D_C(z)$.

En B-351 se eligen dos cruces en $[1,n]$ con el recorte común de su (3), se suma módulo $n$ y se pondera por parejas de primos también recortadas en la llegada. La normalización es global y las cotas principales permiten comunicar un primo del primer cruce. Aquí los dos cruces comparten un primo $p_0$, se trabaja módulo la longitud de su fila, se comunican $p_0,p,q$ y el peso de llegada cuenta visitantes individuales. El paso a cada par de etiquetas y a todos los aciertos exige una prueba propia.

## 2. Frecuencias y orden de las elecciones en (2)–(9)

Uso medias normalizadas, $\widehat h(j)=M^{-1}\sum_z h(z)e(-jz/M)$ y $e(t)=\exp(2\pi i t)$. Con $x=x_0+ip$, la onda $e(\beta i)$ deja en el módulo de la suma geométrica la cota $\min(1,(2k_p\|pj/M-\beta\|)^{-1})$. Como $k_p\ge M/(2p)$, sirve $W_{p,\beta}$, también en resonancia tomando uno.

**(2).** La distancia de $j/M$ al conjunto $(d+\beta)/p$ es $\|pj/M-\beta\|/p$. Un nivel diádico $H$ de radio $H/M$ tiene coeficiente $2/H$ suficiente al tomar el primer nivel que cubra el punto, empezando en uno y terminando al alcanzar $M/p$. Cada arco contiene a lo sumo $2H+1$ puntos. Para $p\ne q$, la aplicación $(d,f)\mapsto qd-pf\bmod pq$ es biyectiva sobre los $pq$ pares. Las fases solo trasladan la malla. Con niveles $H,J$ se tocan a lo sumo $1+2pq(H+J)/M$ pares de arcos, con a lo sumo $2\min(H,J)+1$ índices por intersección. Tras los pesos queda por niveles
$$
 O\left(\frac1{\max(H,J)}+\frac{pq}M\right).
$$
Sumar da $O(pL)$ para una mayorante y $O((1+pq/M)L^2)$ para el producto. Valen las reflexiones y los desplazamientos por separado, sin pedir $\gcd(p,M)=1$.

**(3) y (4).** Al quitar $1/c$ se anula exactamente el carácter constante de la clase módulo $c$. Los demás $d/c$ de un bloque $(H,2H]$ están separados por $1/(4H^2)$ incluso en el círculo. Ordenándolos a ambos lados de $j/M$ y contando el más próximo de cada lado aparte, las contribuciones de la suma geométrica en $I$, con coeficientes de módulo $\le1/H$, suman $O(1/H+HL/M)$. Sumando las dos series geométricas se obtiene $O(M^{-a}+QL/M)=O(L/K)$, también en $j=0$. Para $j\ne0$, las fases por primo se pueden alinear con $(k_q/M)\lambda_q(j)$, donde $\lambda_q(j)=E_{y|q}e(-jy/M)$. Así $\sum_q|\lambda_q(j)|/q\ll L/K$. En cero no se puede eliminar la constante de esta manera. La diagonal de $ED_C^2$ cuesta $s_C+O(Q/M)=O(1)$ y cada pareja distinta comparte a lo sumo un sitio. Fuera de la diagonal esto da a lo sumo $|C|^2/M\le R$.

Para (4), antes de sumar en las etiquetas tomo módulos frecuencia a frecuencia. Los signos preservan $|\lambda|$ y la traslación desaparece. La independencia da un producto de dos cotas $O(L/K)$ y $\sum_j|\widehat f(j)|\le\sqrt M\|f\|_2$. La función $f$ ha de ser común durante el promedio. Esto importa en (20).

**(5)–(7).** Si $\|\widehat h\|_\infty\le\Delta$, la inversión y (2) dan $|E_{x|p,y|q}h(z)|\ll\Delta R L^2$. Multiplicar por sendas ondas en los índices solo cambia las fases de las mayorantes. Con los pesos de (3) esto cuesta $O(RL^3/K)=O(M^{3b-2}L^3)$. Alinear por separado las fases de los errores para cada $c$ da (6) para la pareja ya fijada. Para (7), al elevar al cuadrado la media en $y$ con una onda, la fase de traslación es $e((j-k)t/M)$ y la media en $x$ aporta en módulo $|\lambda_p(j-k)|$. Para $k$ fijo se acota la suma en $j$ de $W_{q,\gamma}(j)W_p(j-k)$ por $O(RL^2)$ y queda $O(qL)$ de la suma en $k$. Al tomar la raíz se obtiene $O(M^{(5b-3)/2}L^{5/2})$ para la señal de (3). El máximo entre $J$ alternativas prefijadas cuesta $\sqrt J$ por la suma de cuadrados, con cada señal centrada por su propia constante. Para $b=0{,}59$ resulta $J=o(M^{1/20}/L^5)$. En la comparación de leyes de la primera entrada sola se mantiene $s_C$ uniformemente positivo y el normalizador se controla por (5).

**Contraste de las dos marcas.** Incluso la tasa de (5) puede fallar con marcas libres en ambos sitios. Tome $1/2<a<b<3/5$, $Q=M^b$, $q\asymp Q$ y una familia completa $C$ de la banda salvo $p,q$. Como $s_C\to\log(b/a)\in(0,1)$, $|D_C(z)-s_C|\ge c_0>0$ en todos los sitios. Con signos independientes en $y$ y la marca óptima de signo en $x$, el valor esperado de la correlación es al menos $c_0/\sqrt{3k_q}$. En efecto, para cada $x$ la suma con signos tiene segundo momento $V=\sum_y |D_C(z)-s_C|^2$ y cuarto momento $\le3V^2$, luego primer momento absoluto $\ge\sqrt{V/3}$ por Hölder. Esto supera $M^{3b-2}L^3$ por un factor que tiende a infinito. El ejemplo concierne a la tasa por pareja. La cota inferior obtenida tiende a cero.

**(8) y (9).** Mayorando $|\widehat h(j)\widehat h(k)|$ por la semisuma de los cuadrados, por simetría basta
$$
 \sum_j|\widehat h(j)|^2|\lambda_q(j)|
           \sum_k|\lambda_q(k)\lambda_p(j-k)|.
$$
La suma interior es $O(RL^2)$ por (2). Centro $h$ antes de promediar en $q$. El coeficiente cero se anula y (3) da $O((R/K)L^3\|h\|_2^2)$ en (9). Ya se han tomado los módulos, de modo que el supremo por pareja sobre traslación y signos es válido. El cambio del origen de $X_p$ tampoco afecta al argumento. Una onda adicional libre en el índice de $y$ sería diferente.

Para ver el riesgo de variar la señal con $q$, sea $j_q$ el entero más cercano a $M/q$ y $h_q(z)=e(j_qz/M)$. Tiene media cero y norma dos igual a uno. Como $k_q\|qj_q/M\|\le1/2+o(1)$, la suma geométrica da $|\lambda_q(j_q)|\ge 2/\pi-o(1)$, uniformemente, usando $\sin(\pi t)/(\pi t)$ en ese intervalo. La izquierda de la variante de (9) con $h_q$ queda separada de cero para familias disjuntas, mientras $RL^3/K\to0$ si $b<2/3$. Así se distingue la hipótesis usada en (9). Este ejemplo no afirma que la variante de (17) con pesos distintos por pareja sea falsa.

## 3. De las matrices al ahorro de un logaritmo en (10)–(14)

Supongo (10) con $F\ge0$ común, $EF^2=T$ y $h_p$ independiente del sorteo de $q$. Para una matriz compleja $G$ de rango $d\le r$ y módulo $\le1$, escribo $G(x,y)=a_x^*b_y$ con los $a_x$ generadores de $\mathbb C^d$. Si $d=0$ la correlación es cero. En otro caso el máximo de $\det V$ entre $V=\sum\theta_x a_x a_x^*$, $\theta$ una probabilidad, existe y es positivo por compacidad y generación. La derivada por la derecha de $\log\det((1-t)V+t a_x a_x^*)$ en cero es $a_x^*V^{-1}a_x-d\le0$. Además $b_y^*Vb_y\le1$. Por tanto $u_x=V^{-1/2}a_x,\ v_y=V^{1/2}b_y$ cumplen $\|u_x\|\le\sqrt r,\ \|v_y\|\le1$.

Escribiendo $h_{xy}=h_p(z)$, Cauchy en $y$ da
$$
 |E_{x|p,y|q}G(x,y)h_{xy}|^2
 \le E_{y|q}\|E_{x|p}\overline{h_{xy}}u_x\|^2
 \le r E_{x,x'|p}|E_{y|q} h_{xy}\overline{h_{x'y}}|.
$$
Esto prueba (12) con las conjugaciones. La misma expansión para una factorización de coste $C_0$ de B-351 (7) usa $C_0^2$. El factor $r$ es exacto para (12). En $M=45$, clases $2\bmod11$ y $1\bmod13$, los 16 pares dan sumas distintas. Se puede prescribir como $h(x+y)$ una matriz de Hadamard de orden cuatro y usar esa misma matriz como $G$. La izquierda vale uno y la media de la derecha antes del factor vale $1/4$.

* En la diagonal $x=x'$ se paga $1/k_p$. Hay a lo sumo dos representantes enteros posibles de la suma con signos y traslación. En cada uno, dos soluciones darían $pq\mid x-x'$ y $|x-x'|<M<pq$. Luego $E_{x|p,y|q}F(z)^2\le2MT/(k_pk_q)\ll RT$. La diagonal cuesta $O(rRT/K)$.
* Fuera de la diagonal fijo $d=x'-x$ como entero, $0<|d|<M$, $p\mid d$. Ampliar a todos los $x$ una media de módulos cuesta peso $1/k_p$ por diferencia. Para cada uno de los dos signos de $x$ uso por separado la señal $g(z)=h_p(z)\overline{h_p(z+\epsilon d)}$ común a los $q$ de ese signo. Se cumple $\|g\|_2^2\le W_d=E_z F(z)^2 F(z+d)^2=W_{-d}$. (9) controla el término centrado en $g$, con el otro signo y el desplazamiento libres. La media en $q,x$ de su módulo cuesta $O(\sqrt{R/K}L^{3/2}\sqrt{W_d})$.
* Para los pesos $\alpha_p/k_p\ll1/M$ la masa de las diferencias es $O(1)$. Un entero no nulo del rango tiene a lo sumo un divisor primo en $A$. Un residuo puede representar dos enteros, por ejemplo $5$ y $-11$ en $M=16$. Como $\sum_{d\bmod M}W_d=MT^2$, se obtiene (13). Cauchy deja coste $O(r\sqrt{R/K}L^{3/2}T)$.
* Para la media sustraída, la transformada en $d$ de $E_z h_p(z)\overline{h_p(z+d)}$ tiene coeficientes $|\widehat h_p(-j)|^2$. Parseval da (14), acotado por $\Delta^2T$. La suma restringida de cuadrados con peso $1/k_p$ es $\ll p\Delta^2T$. Tras Cauchy queda $O(r\sqrt Q\,\Delta\sqrt T)$. Si $h_p$ es común, sumar en $p$ antes de Cauchy por la misma unicidad que en (13) suprime $\sqrt Q$.

Esto reconstruye (11). Para la mejora de §4.4 fijo $p,d,\epsilon$ y separo $q\in B_H=B\cap(H/2,H]$ con $H=Q,Q/2,\ldots$. En (8) sirve $pH/M$ porque $pq>M$. La cuenta alineada de (3) sigue acotada por $O(L/K)$ en cada bloque. Si $B_H\ne\varnothing$ entonces $\log H\ge aL$ y $\sum_{B_H}\beta_q\ll1/L$ por $\pi(H)\ll H/\log H$. Aplicando Cauchy a la medida **sin renormalizar** del bloque, el coste centrado antes de multiplicar por $r$ es
$$
 \ll \left(\frac1L\,\frac{pH}{MK}L^3W_d\right)^{1/2}.
$$
La suma de $\sqrt{H/Q}$ es acotada. En la suma restante uso Cauchy con (13) y
$$
 \sum_{p}\frac{\alpha_p}{k_p}
      \sum_{\substack{0<|d|<M\\p\mid d}}\frac pQ
 \ll \sum_p\alpha_p p/Q\ll\frac{\pi(Q)}Q\ll L^{-1}.
$$
El primer factor $L^{-1/2}$ procede del bloque de $q$, el segundo del peso $p/Q$. Queda $O(r\sqrt{R/K}L^{1/2}T)$ como se requiere.

## 4. La cola de marcas y las copias de una sola etiqueta

### 4.1. Determinante del §5.1

Fijo $P\ge2$ real, $1\le M<P^2$ entero, $S\subset(P,2P]$ de $s$ primos y $k=\lceil M/P\rceil$. Una fila usa $1\le z_p\le p$ y visitas $z_p+tp\le M$ con $0\le t<k$. Se eligen $\min(x_i-1,2k)$ marcas distintas por visita, donde $x_i=D_S(i)$. Un mismo $r$ no puede reaparecer en la fila $p$ porque $pr>M$. Así $m_p\le s$ y la igualdad de (15) cuenta exactamente las marcas.

Con $U\ge300\sqrt{sk}$, $U>0$, basta estudiar $U<s$. Esto fuerza $s>90000k$ y en particular $k<s\le P$, pues los primos son impares. Para $\ell=\lfloor64sk/U\rfloor$ se tienen
$$
 64k\le\ell\le\min(\sqrt{sk},64U/90000),\qquad \ell+2>64sk/U.
$$
Las $k$ copias de cada fila con $m_p>U$ tienen coordenadas $(p,z_p+jp)$ de altura $\le 2Pk\le P^5$, aunque salgan de $I$. Para toda marca $(r,t)$ se cumple $Y+(t-j)X\equiv a_r\bmod r$. Hay $2k-1$ pendientes posibles.

Pongo $J=(\ell+1)(\ell+2)/2\le P^4$. Un menor entero no nulo $\mathcal D$ de orden $J$ de las evaluaciones de monomios de grado $\le\ell$ tendría $|\mathcal D|\le J!P^{5\ell J}$. Si sus filas marcadas por $r$ son $v_r$, el rango módulo $r$ es a lo sumo $J-v_r+(2k-1)(\ell+1)$ por restricción a rectas. Restando combinaciones enteras de una base modular se extrae de $\mathcal D$ un factor $r$ por unidad de defecto. Los defectos, siempre no negativos, se suman para el mismo entero. Como $\sum_r v_r>JU$,
$$
 5\ell+4\ \ge\ \frac{\log_P|\mathcal D|}{J}
 > U-\frac{4sk}{\ell+2}>\frac{15}{16}U.
$$
Contradice $\ell\le64U/90000$ y $U>90000k$. Existe la relación racional $G$ aun si hay menos de $J$ copias.

### 4.2. Qué paga cada punto excepcional del §5.2

Sean $h=\lceil k/2\rceil$, $T^jG(X,Y)=G(X,Y+jX)$ y $H=\gcd_{0\le j<h}T^jG$ en $\mathbb Q[X,Y]$. Cada una de las $k-h+1$ copias iniciales por primo anula simultáneamente los $h$ polinomios. Fuera de $H=0$ anula todos sus cocientes por $H$. Si $G/H$ es constante no hay excepciones. En otro caso, para cada factor irreducible de $G/H$ hay un cociente que no lo contiene. Se elige una combinación racional de los cocientes fuera de la unión finita de subespacios propios que conservarían algún factor.

Repasé la cota de B-253 §4 para los dos polinomios coprimos resultantes. Si ambos tienen grados positivos $a',b'$, ante $a'b'+1$ puntos se escoge una cizalla racional que separe sus abscisas y haga constantes no nulos los coeficientes superiores en $Y$. Basta evitar finitos parámetros. El resultante en $Y$ es no nulo por coprimalidad sobre $\mathbb Q(X)$ y se anula en cada abscisa. La columna de $Y^j f$ en la fila $Y^i$ tiene grado en $X$ a lo sumo $a'+j-i$, análogamente para el otro polinomio. Al sumar en una permutación del determinante, el grado queda $\le 2a'b'+\binom{a'}2+\binom{b'}2-\binom{a'+b'}2=a'b'$, contradicción. Un polinomio constante no nulo excluye ya las raíces comunes.

Así hay a lo sumo $\ell^2$ **puntos** excepcionales. Las copias son distintas por sus dos coordenadas. Un primo sin ninguna copia inicial que anule $H$ consume $k-h+1$ de esos puntos. Se descartan por ello como máximo $2\ell^2/k$ primos, y otros $\ell$ como máximo por factores verticales de $H$. Se puede escoger para cada superviviente un índice $0\le j_0\le k-h$ que anule un factor dependiente de $Y$.

La acción de $T$ en esos factores irreducibles, hasta escala, es libre por los dos coeficientes superiores en $Y$ en característica cero. En una órbita de representante $g$, escribo $A_g=\{i:T^ig\mid G\}$. Si $T^ig\mid H$ entonces $i-j\in A_g$ para $0\le j<h$. **Solo los factores de $H$ necesitan ese bloque.** La clase de cardinal mínimo módulo $h$ en cada $A_g$ aporta grado total a lo sumo $\ell/h$, pues $\sum_g|A_g|\deg g\le\ell$. Si $T^ig$ se anula en $j_0$, el índice elegido $c\in[i-h+1,i]$ da la identidad
$$
 (T^cg)(p,z_p+(j_0+i-c)p)=(T^ig)(p,z_p+j_0p)=0.
$$
El nuevo índice pertenece a $[j_0,j_0+h-1]\subset[0,k-1]$. Se guarda **una** copia por primo. El producto $F_0$ de los factores retenidos tiene grado $d\le2\ell/k$, con $d\ge1$ si hay supervivientes.

El [control](control.py) distingue una excepción de una fila perdida. Para $3\le k\le9$ usa los primos $37,41,43$ de origen uno, $47$ de origen dos y $53$ de origen tres. Con $A(X)=(X-37)(X-41)(X-43)$ toma
$$
 G=(X-53)(Y-1-A(X))
       \prod_{j=1}^{k-1}(Y-1-jX)\prod_{j=0}^{k-1}(Y-2-47j).
$$
Todas las copias anulan $G$. El máximo común divisor es, salvo escala, $(X-53)\prod_{j=1}^{k-h}(Y-1-jX)$. Para los tres primeros primos falla la copia inicial de índice cero y sirve la de índice uno. El 47 pierde todas sus copias iniciales y el 53 se paga como factor vertical. Esta prueba contrasta el paso algebraico sin suponer filas que superen el umbral numérico.

### 4.3. Altura y direcciones del §5.3

Si queda alguna fila, en grado $\le2d$ los múltiplos de $F_0$ por los monomios de grado $\le d$ son independientes. Con $J'=(2d+1)(2d+2)/2$ el rango $m$ cumple $m/(J'-m)\le3d/(d+2)<3$. Además $d\le2\sqrt s$ y $3J'\le72P\le P^6$ en el régimen considerado. Para $N=\lfloor P^{48d}\rfloor$, las evaluaciones de polinomios con coeficientes en $\{0,\ldots,N\}$ sobre $m$ filas independientes dan a lo sumo
$$
 (2J'NP^{10d}+1)^m\le ((N+1)P^{16d})^m < (N+1)^{J'}
$$
listas. La última desigualdad usa $P^{48d}<N+1$ y $m<3(J'-m)$. La diferencia de dos polinomios distintos con la misma lista anula toda la selección por linealidad y da $F_1$ de grado $1\le D\le2d$.

Su parte homogénea superior evaluada en $(1,-\tau)$ es un polinomio no nulo en $\tau$, de valores enteros $|Z_\tau|\le(2d+1)P^{50d}\le P^{52d}$. Las direcciones con $Z_\tau=0$ cuestan $\le4dk$ marcas por fila. Si $Z_\tau\ne0$, a lo sumo $52d$ primos mayores que $P$ lo dividen. En total estas dos excepciones cuestan $\le108dk\le216\ell<U/2$ por fila. Esto incluye reducciones malas por contenido de $F_1$.

Para los demás pares $(r,\tau)$, $F_1(X,a_r-\tau X)$ módulo $r$ tiene grado $D$. Los primos seleccionados tienen residuos distintos módulo $r$ por estar en un intervalo de longitud $P<r$. Con una copia por primo hay a lo sumo $2d$ marcas por par, $\le4skd\le8s\ell$ en total. Cada superviviente aporta más de $U/2$ de ellas. El número de filas de la cola es entonces
$$
 \le 2\ell^2/k+\ell+16s\ell/U
 \le 9280\,s^2k/U^2
$$
por $U<s$. Si $U\ge s$ la cola está vacía. Integrando a partir de $300\sqrt{sk}$ y usando debajo la cota $s$ se obtiene $\sum_p m_p\le(300+9280/300)s\sqrt{sk}$, lo que prueba (15), también trivialmente si $s=0$.

## 5. Retirada, restitución y leyes de (16)–(19)

Para (16) se requiere $b\le2/3$. En cada bloque no vacío $(P,2P]$ de $C$ se cumple $P\ge M^a/2$, eventualmente $M<P^2$, $s\ll P/L$ y $s\le k^2$ por $P^3\le M^2$, $k=\lceil M/P\rceil$. Para $H_S=\{i:x_i>2\sqrt s\}$, $A_S=\sum_{i\in H_S}x_i$,
$$
 A_S^2/s\le\sum_{p\in S}|X_p\cap H_S|^2
       \le A_S+|H_S|(|H_S|-1)\le A_S+A_S^2/(4s).
$$
Dos sitios distintos de la fila comparten a lo sumo un primo de $S$. Así $A_S\le4s/3$ y la media de todas las incidencias retiradas, $ED^1$, es $\ll Q/(ML)=1/(KL)$. El bloque vacío aporta cero.

En el resto $x^0=x1_{H_S^c}\le 2\sqrt s\le2k$, luego $(x^0)^2\le x+x\min((x-1)_+,2k)$. Sumando y aplicando (15) resulta
$$
 E(x^0)^2\ll s/P+s\sqrt{sk}/M\ll L^{-1}+P/(\sqrt M L^{3/2}).
$$
Sumo las normas de los bloques. Los $O(L)$ sumandos de tamaño $O(L^{-1/2})$ dan $O(\sqrt L)$. Los de tamaño $O(P^{1/2}/(M^{1/4}L^{3/4}))$ dan $O(R^{1/4}/L^{3/4})$ por la serie geométrica. Este último orden absorbe $1+\sqrt L$ pues $R\ge M^{2a-1}$. Queda $E(D^0+1)^2\ll\sqrt R/L^{3/2}$.

En (17) se toma $b\le3/5$. Al pasar de $h_p^*$ a $h_p$ retiro solo los aciertos de su bloque en $H_S$, conservando todas las constantes $-\omega_{p,c}/c$. El coste en cada coeficiente de Fourier es a lo sumo $ED^1$, aun para pesos complejos. Por tanto $\Delta\ll L/K$, $F=D^0+s_C$, $T\ll\sqrt R/L^{3/2}$. La restitución antes de elevar al cuadrado cuesta
$$
 E_{x|p,y|q}|h_p^*(z)-h_p(z)|
       \le \frac{2M}{k_pk_q}ED^1\ll\frac R{KL}.
$$
Se usa que la prueba tiene módulo $\le1$. En el control con $M=3704400$, $Q=8192$, una clase del bloque inferior y cinco del superior pasan por el sitio uno. Allí $D^0=1$, $D^1=5$. Para $p=2053$, $q=2063$, ambas clases de origen uno y $z=x+y-1$, llegan dos parejas a ese sitio, $(1,1)$ y $(1+900p,1+900q)$. Se restituyen diez incidencias y el acierto inferior ya estaba retenido.

Divido por $rR/(\sqrt K L)$ los términos de (11) tras §4.4 y el cuadrado de la restitución.

| Coste | Orden máximo del cociente |
|---|---|
| Diagonal | $\sqrt{R/K}/\sqrt L$ |
| Medias | $L^{5/4}/R^{1/4}$ |
| Términos centrados | $1$ |
| Restitución | $R/(r K^{3/2} L)$ |

Aquí $r\ge1$, $Q=RK$, $R\le\sqrt K$. Todos salvo el tercero tienden a cero. La suma de los cuadrados controla el cuadrado de la suma hasta constante. Se obtiene (17) con la señal íntegra.

**Normalización.** Sea $N_{pq}=E_{x|p,y|q}D_C(z)$. En (18) se exige $s_C$ acotado inferiormente por una constante positiva. Por (5), $N_{pq}=s_C+O(RL^3/K)$ uniformemente, de modo que está separado de cero para $M$ grande. Con $E_1,E_2$ las esperanzas condicionales de las dos leyes,
$$
 N_{pq}(E_2 G-E_1G)=E_1[G(D_C-s_C)]-(E_1G)(N_{pq}-s_C).
$$
Así se evita cambiar el rango al centrar. Se toman módulos por pareja y se promedia. Cauchy con (17) y la cota del normalizador dan (18). La aleatoriedad independiente se fija primero y después se promedia. Con las monedas fijadas, un mensaje de $r$ valores que depende de la primera entrada da a lo sumo $r$ filas distintas a la prueba del receptor. Resulta (19) para ventaja fija, $r\gg\sqrt K L/R=M^{3/2}Q^{-5/2}L$. En $Q=M^{3/5}$ esta fórmula da un logaritmo en media. La versión por pareja de (7) mantiene $b<3/5$ para el error decreciente.

## 6. Del experimento de fila al problema 688

Para $1/e<u<v\le0{,}37$ se toman $P_*,A,B,C$ disjuntas en $(n^u,n^v]$ de masas recíprocas uniformemente positivas, con una clase por primo. El peso de cada una de las etiquetas $p_0\in P_*,p\in A,q\in B$ es proporcional a su recíproco en su familia. Dados $p_0$ y el origen $1\le z_0\le p_0$ de su clase,
$$
 M=1+\lfloor(n-z_0)/p_0\rfloor,\qquad
 i\equiv1+(a_c-z_0)p_0^{-1}\pmod c
$$
para un visitante $c\ne p_0$. Es exactamente B-336 §1.1. Elijo $1/2<a<u/(1-u)$ y $v/(1-v)<b<3/5$. Se cumplen $M^a<n^u$ y $Q=n^v<M^b$ uniformemente. Aunque $C$ es la misma familia original, sus clases inducidas pueden cambiar de fila. (18) es uniforme en esas clases y en los signos y traslaciones elegidos por terna. Como $M\gg n^{1-v}$ y $L\asymp\log n$, la ventaja fija exige
$$
 r\gg n^{(3-8v)/2}\log n .
$$
Así se recupera (1). La elección de $a,b$ funciona igualmente hasta cualquier $v<3/8$ fijo. El punto $v=3/8$ del control de exponentes solo comprueba la igualdad de potencias en la frontera.

En el intervalo original sea $D$ la suma de grados de las cuatro familias y $w=n^{-1}\sum_s(D(s)-1)_+$. Para justificar (20) vuelvo al entero original de cada visita. La media ocupada en las filas es
$$
 \frac1{s_{P_*}}\sum_{s=1}^n 1_{\{D_C(s)>0\}}
       \sum_{\substack{p_0\in P_*\\s\text{ en la clase de }p_0}}
                 \frac1{p_0 M_{p_0}}
 \le \frac{1+O(n^{v-1})}{n s_{P_*}}
        \sum_s D_{P_*}(s)1_{\{D_C(s)>0\}}
 \le (1+O(n^{v-1}))\frac w{s_{P_*}}.
$$
Se usa $|p_0M_{p_0}-n|<p_0$ y, cuando $D_C>0$, se tiene $D_{P_*}\le D-1$ por disjunción. En la primera ley la probabilidad de $z\in U_C$ en la fila es la densidad de la unión salvo $o(1)$ por (4) con $f=1_{U_C}$, tras promediar en $p,q$. La segunda ley da probabilidad uno.

Si $w\to0$, el indicador de pertenencia a $U_C$ difiere del indicador de haber elegido la segunda ley con probabilidad $o(1)$ bajo mezcla equiprobable. Un clasificador con error $\le1/2-\eta$ tendría $P_2(\text{aceptar})-P_1(\text{aceptar})\ge2\eta-o(1)$. Un detector admisible de rango $o(n^{(3-8v)/2}\log n)$ para **toda** sucesión así, incluidas subsucesiones, contradiría (1). Esto forzaría $\inf w\ge\delta>0$ eventualmente para esas familias. En caso contrario se tomarían tamaños crecientes y asignaciones con $w\to0$.

Para un corte fijo $0<c<1/e$ están disponibles las cuatro familias, incluso con extremo inferior estricto. Al añadir otras clases la pérdida no baja. Por B-336 (3), la capacidad total por unidad de longitud es $\log(1/c)+O_c(1/\log n)$. La estimación elemental usa la cota $\sum_{p\le x}\log p=O(x)$ por los binomiales centrales, la identidad de las valoraciones de $\lfloor x\rfloor!$ que da $\sum_{p\le x}\log(p)/p=\log x+O(1)$, y suma parcial contra $1/\log x$. Los redondeos cuestan $\pi(n)/n$. Una cobertura exigiría capacidad $\ge1+\delta$, imposible para cada $e^{-1-\delta}<c<1/e$ fijo. La monotonía da $\limsup\varepsilon_n\le e^{-1-\delta}$ sin suponer alcanzado el supremo finito. **Es una implicación.** Falta demostrar la hipótesis del detector. Tampoco se ha establecido la ocupación de una séptima parte de B-336.

### 6.1. Un caso que distingue el redondeo

En $n=10^9$ uso los trece primos de $(n^{46/125},n^{37/100}]$, en orden, dos para $P_*$, dos para $A$, dos para $B$ y siete para $C$. Todas las clases pasan por $s_*=333333456$. Fuera de ese centro el grado es a lo sumo dos, porque todo producto de tres primos supera $n$. Una pareja de producto $d$ aporta fuera del centro $\lfloor(s_*-1)/d\rfloor+\lfloor(n-s_*)/d\rfloor$ visitas comunes. De ahí $nw=17697$ y $\sum_sD_{P_*}1_{\{D_C>0\}}=3200$.

| $p_0$ | $M$ | $p_0M-n$ | Sitios en $U_C$ | Incidencias de $C$ |
|---|---|---|---|---|
| 2053 | 487092 | $-124$ | 1604 | 1610 |
| 2063 | 484731 | $53$ | 1596 | 1602 |

La media de las dos fracciones con los pesos de §6.2 del autor es $88888885753/26995082380812$. Supera $3200/(ns_{P_*})=4235339/1286250000$ en $992257127/8435963244003750000$. Este ejemplo impide suprimir sin más el factor de redondeo de la **primera** comparación de (20). El control enumera además 436640 parejas de índices, con los cuatro pares de signos y trasladando el centro de la fila a sí mismo. Reconstruye por congruencias y vueltas de la suma 1919 aciertos en 1871 parejas, con ocho normalizadores diferentes. El soporte y el recuento con multiplicidad se mantienen separados.

## 7. Las pruebas de frontera del autor

**Revelar $c$.** Para $p,q,c$ de familias disjuntas, dado $y$, el representante de la suma recorre a lo sumo dos tramos al variar $x$. En cada tramo se fija un resto de $x$ módulo $c$ y otro módulo $p$, luego hay a lo sumo una solución porque $pc>M$. Con signos independientes $\xi_x$, la esperanza del producto de §7.1 sobre los signos vale $1_{\{x\in I_c(y)\}}/|I_c(y)|$ y vale cero para lista vacía. En la segunda ley, comunicando un acierto uniforme, es al menos $1/2$. En la primera, con la etiqueta independiente de los sitios dados $p,q$, es a lo sumo $1/k_p$ tras promediar en $x$. Se fijan signos por promedio. La conversión a probabilidad añade la matriz constante y divide por dos. El rango por etiqueta es $\le2$ y la ventaja $\ge1/4-1/(2k_p)$.

Para distinguir las observaciones, en $M=257$, $p=67$, $q=71$, ambos de origen uno, se toman las 16 sumas distintas. El control asigna a cada una un primo diferente mayor que $\sqrt M$ cuya clase no contiene ninguna de las otras sumas. En todas las parejas $D_C(z)=1$. Las leyes sobre los sitios son idénticas y también lo es la marginal del primo comunicado, uniforme en 16 etiquetas. Un bit de signo equilibrado de $x$ y el primo comunicado permiten probabilidades uno y $1/2$ respectivamente. El contraste usa solo las hipótesis aritméticas del argumento de listas, fuera de la franja asintótica de (18).

**Repetir $p$.** En §7.2 se puede tomar para $C$ toda la banda $(M^a,M^b]$ salvo $p$. Su masa es asintóticamente $\log(b/a)>0$. La franja diádica superior sola tendría masa decreciente. Con todas las clases de $C$ pasando por uno, para $Q=M^b$, $p=q\in(Q/2,Q]$, la diagonal de $x-y+1$ paga $|C|/k_p\gg R/L\to\infty$ por el teorema clásico de los números primos aplicado a $Q$ y $Q/2$. El resto es no negativo. Esto refuta (5) para la señal de (3) si se omite $p\ne q$ y $1/2<a<b<2/3$.

## 8. Reproducción y límites

Leí y reproduje el [programa de autor](../../packets/sumas_en_fila/verificar.py), incluidos sus contrastes de exponentes, marcas, cuarta potencia, diferencias y listas. Al recontar las listas de $M=60$, para la pareja $13,19$ y el primo 17 hay 96 listas de tamaño dos contando signos, desplazamientos e índices $y$. Con los primos 23, 29 y 31 nunca se llega a dos. La mutación de autor repite el 11 y alcanza multiplicidad seis.

El [control independiente](control.py), SHA-256 `3f3d6cb8a546929552c9555c952fb820b3cb93bafe403534ed6c86f66851c2e7`, trabaja con enteros y fracciones. Además de los ejemplos descritos, comprueba los siguientes pasos.

* En 558 pares de niveles cuenta centros e intersecciones, incluso cuando un primo divide $M$. En $\mathbb Z[T]/(T^8+1)$ coteja 1728 cuadrados de medias con su desarrollo en frecuencias, incluidas ondas de índice y reflexiones. En los 108 conjuntos de parámetros la cantidad depende de la traslación. En el mismo anillo reconstruye (14) con fases complejas y una mayorante común, con 14 diferencias enteras en (13).
* Para $P=127$, $M=254$, $k=2$, $\ell=5$, el menor de 21 copias incluye 20 con marca 131 de resto 64. Tiene rango 16 módulo 131 y su determinante tiene valoración exactamente cinco. En tres copias seleccionadas prueba las tres clases de direcciones de §5.3 con $(Y-64)(Y-58)(Y-130X+25218)$. Los $Z_\tau$ para $\tau=0,1,-1$ son $0,-131,-129$.
* Sobre el caso de §6.1 de esta lectura comprueba también la identidad de normalización y el coste cuadrático de las listas de tres grupos del anexo. La mutación del lector sustituye $r$ por $\sqrt r$ en el mismo cálculo de (12) que pasa en modo positivo.

En Python 3.12.14, desde la raíz, ejecuté cada programa en ambos modos y con ambas entradas. Para cada entrada se exigió salida idéntica en los dos modos, sin errores en el canal de diagnóstico. Las catorce parejas de ejecuciones dieron los códigos esperados, 0 para el control y 10 para la mutación. Se impusieron por proceso 7 segundos y 2000000000 bytes de espacio de direcciones. En la serie medida para el lector el máximo fue 0,543 segundos y 14476 KiB de memoria residente. Para reproducir en Bash se puede ejecutar este bloque.

~~~sh
for f in research/packets/{copias_filas,umbral_filas,union_escalas,sumas_conjuntas,filas_desiguales,sumas_en_fila}/verificar.py research/reviews/lectura_fila352/control.py
do
  for modo in '' -O
  do
    python3 $modo "$f" || exit 1
    salida=0
    python3 $modo "$f" --self-test || salida=$?
    test "$salida" -eq 10 || exit 1
  done
done
python3 tools/verification/packet_gate.py check --packet-dir research/packets/sumas_en_fila --require-receipt --strict-warnings
python3 tools/verification/packet_gate.py check --packet-dir research/reviews/lectura_fila352 --allow-no-receipt --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

Salidas de B-352, primero el autor y luego el lector.

~~~text
CONTROL_OK 1/50 (754, 4706, 10929, 93386, 40962) (8, 28758) (17760, 2, 342)
VIOLATION: más de dos parejas 11 11 1 1 0 6
CONTROL_OK 558 (1728, 108) (4, 256, 64) (14, 34904) (21, 16, 5) (5, 6, 6, 7, 7, 8, 8) (1, 5, 10) (16, '1/2') (436640, 1919, 1871, 3200, 17697) ('1/50', '41/200')
VIOLATION: (12) rango 4 factor 2 256 > 128
~~~

Los controles de los paquetes, la revisión de espacios y el control público local pasaron. Estos cálculos verifican las instancias y las identidades indicadas. Las estimaciones uniformes y los límites se justifican en la prueba escrita. No se ejecutó Lean ni se modificó el estado.

## Anexo del lector. Información parcial del tercer primo

Los apartados A y B responden al primer ensayo de §7.3. Mantengo todas las hipótesis de (18), incluida la masa positiva de $C$, y tomo $A,B,C$ disjuntas como en §7.1. Escribo $B_0=R/(\sqrt K L)$.

### A. Grupos fijados antes de los dos visitantes

Divido $C$ en $J$ grupos no vacíos $C_j$ fijos en la fila. En la segunda ley elijo un acierto uniforme en $z$ y comunico su grupo. En la primera comunico un grupo independiente de $x,y$ con exactamente la misma marginal condicional dados $p,q$. Si cada matriz $G_{pq,j}$ de probabilidades tiene rango $\le r$, la ventaja media está acotada por
$$
 O\left(\sqrt{Jr B_0}+RL^3/K\right). \tag{A}
$$
Puede haber grupos de masa recíproca arbitrariamente pequeña.

En efecto, para cada pareja pongo $D_j=D_{C_j}$, $s_j=s_{C_j}$ y $N_j=E_1D_j(z)$, de modo que la marginal es $N_j/N_{pq}$. Tras multiplicar por $N_{pq}$, la diferencia condicional entre las esperanzas de aceptación es
$$
 \sum_j E_1[G_{pq,j}(D_j(z)-s_j)]-\sum_j(N_j-s_j)E_1G_{pq,j}.
$$
El segundo sumatorio cuesta $O(RL^3/K)$ por (6) aplicado a los primos individuales. Para el primero reparto las retiradas **del conjunto completo** $C$ en $D_j^0,D_j^1$ de cada grupo, y pongo $F_j=D_j^0+s_j$, $T_j=EF_j^2$. Entonces $\sum T_j\le E(D^0+s_C)^2=T$. Los coeficientes de $D_j^0-s_j$ están acotados por una misma $\Delta\ll L/K$ y esta señal es común a todos los $p$. Sumo en $j$ la versión de (11) sin $\sqrt Q$ y con §4.4. Las medias de los cuadrados de las correlaciones recortadas suman
$$
 \ll r\left(\frac RK T+\Delta\sqrt{JT}+\sqrt{\frac RK}L^{1/2}T\right)
 \ll rB_0
$$
por $J\le |C|\le Q$ y las cuentas de (17). Por pareja los cuadrados de los costes de restitución suman a lo sumo $(E_1 D^1(z))^2$. Cauchy sobre los grupos y las etiquetas da (A). Si la partición depende de $p$ pero se fija antes de $q$, la aplicación individual de (17) a los indicadores de grupo da al menos la cota $O(J\sqrt{rB_0}+RL^3/K)$. Estas dos pruebas conservan la restricción en $q$ de (9).

### B. Coste de las listas incluso con agrupación por pareja

Para cada $p,q,y$ se permiten $J$ listas de candidatos a $x$ en $X_p$, cada una de tamaño $\le H$. Los repertorios pueden usar todas las clases, $p,q,y$ y monedas independientes. La probabilidad en la segunda ley de que alguna contenga a $x$ satisface
$$
 \Pr_2(\text{acierto de lista})
 \ll \left(\frac{JH\sqrt R}{K L^{3/2}}\right)^{1/2}+\frac R{KL}. \tag{B}
$$
La elección de la mejor lista puede ser posterior, siempre dentro del repertorio fijado sin $x$.

Para verlo uso $\mathbb E_1,\mathbb E_2$ con **todos** los sorteos de la fila. De (16) y $\sum_S2\sqrt{|S|}\ll\sqrt{Q/L}$ por bloques se deduce
$$
 \|D^0\|_\infty\ll\sqrt{Q/L},\qquad
 \|(D^0)^2\|_2\le\|D^0\|_\infty\|D^0\|_2
       \ll \sqrt{Q/L}\, R^{1/4}/L^{3/4}.
$$
Aplico (4) a la función común $(D^0)^2$. El error dividido por $\sqrt R/L^{3/2}$ es $O(Q^2M^{-5/4}L^{9/4})=o(1)$ por $Q\le M^{3/5}$. Queda $\mathbb E_1 D^0(z)^2\ll\sqrt R/L^{3/2}$. La indicadora $V$ de pertenecer a la unión de las listas cumple $\mathbb E_1 V^2\le 2JH/K$ por uniformidad de $x$ dado $p,q,y$. Como $N_{pq}$ está separado de cero, Cauchy da
$$
 \mathbb E_2 V
 \ll (\mathbb E_1 V^2\,\mathbb E_1D^0(z)^2)^{1/2}+\mathbb E_1D^1(z),
$$
que es (B) por la restitución de §6.1 del autor.

Esto tiene dos aplicaciones al intento de §7.1.

* Si el receptor de uno de $r$ mensajes propone hasta $d$ primos de $C$ para acertar alguno en $z$, reúno las listas de los $r$ mensajes. Cada candidato contiene a lo sumo dos posibles $x$ para ese $y$. Por (B), en el experimento original la probabilidad de acertar alguno es $o(1)$ cuando $rd=o(n^{(3-7v)/2}(\log n)^{3/2})$, ya que $K/\sqrt R=M^{3/2}/Q^2$. Para $v=0{,}37$ la potencia es $41/200$. Se trata de exhibir una etiqueta, tarea más exigente que decidir si existe.
* Para cualquier agrupación por pareja, sea $I_j(y)=\bigcup_{c\in C_j}I_c(y)$ y $V(x,y)=\max_j 1_{\{x\in I_j(y)\}}/|I_j(y)|$, con término cero para lista vacía. Se tiene $\mathbb E_1V^2\le2J/K$ sumando los cuadrados por lista. El mismo cálculo da la cota de (B) con $H=1$ para $\mathbb E_2 V$. Si se comunica el grupo real y se promedian signos independientes como en §7.1, la correlación esperada sobre las monedas en la segunda ley es la media del inverso del tamaño de la lista real, acotada por $\mathbb E_2V$. En la primera cuesta a lo sumo $2/K$. Por tanto la ventaja **promediada sobre esos signos** se anula si $J=o(KL^{3/2}/\sqrt R)$. Esta última cuenta no acota el mejor signo determinista.

### C. Precisión sobre el extremo del exponente

En $Q=M^{3/5}$, (19) da literalmente un logaritmo. **Para una ventaja fija** $\eta>0$ en (18) se puede obtener además una potencia que dependa de $\eta$ y de las constantes de muestreo. Elijo $a<b'<3/5$ y quito de las tres familias los primos por encima de $M^{b'}$. La masa recíproca quitada en cada una es a lo sumo $\tau=\log((3/5)/b')+O_a(1/L)$ por B-336 (3). La probabilidad de quitar alguna etiqueta de entrada es $O(\tau)$. Condicionadas ambas a sobrevivir, siguen independientes con las cotas exigidas si $\tau$ es suficientemente pequeña. Para cada pareja superviviente, quitar del peso los aciertos superiores y renormalizar cambia la segunda ley en variación total a lo sumo
$$
 \frac{E_{x|p,y|q}(D_C-D_{C'})(z)}{N_{pq}}
       \ll \tau+RL^3/K,
$$
donde $C'$ es la familia que queda. En efecto la ley inicial es la mezcla de los dos pesos parciales. Se aplica (5) al peso eliminado y al total. Se conservan las mismas matrices y los mismos desplazamientos. Elijo $b'$ fijo suficientemente próximo a $3/5$ para mantener las masas positivas y una ventaja $\ge\eta/2$ para $M$ grande. (19) aplicado a $M^{b'}$ exige $r\gg M^{(3-5b')/2}L$.

La misma observación permite estudiar el experimento original hasta $v=3/8$ inclusive para ventaja fija. En ese extremo, antes de quitar nada, se usa $3/5<b<2/3$ para (5), pues $M\ge n^{5/8}-1$ y $Q=n^{3/8}$. Los normalizadores siguen uniformemente positivos y el error anterior tiende a cero. Recorto **las cuatro** familias por $n^{v'}$ con $u<v'<3/8$ fijo, añadiendo también la probabilidad de retirar $p_0$. Cada masa eliminada es $\le\log((3/8)/v')+o(1)$. Fijando $v'$ suficientemente próximo al extremo se conserva ventaja positiva y se aplica la prueba de (1) en su dominio $v'<3/8$. Resulta $r\gg n^{(3-8v')/2}\log n$. No se obtiene así una potencia independiente de la ventaja ni se construye un detector.

**Primer paso siguiente.** Permitir que la partición en grupos dependa de los dos primos visitantes y estudiar la mejor tabla de signos fijada viendo las clases y la pareja. Comparar su correlación con la media sobre signos de B, sin comunicar el acierto individual. Para el #688 aún haría falta eliminar la propia información comunicada del grupo y obtener ventaja fija para toda sucesión de pérdida decreciente.
