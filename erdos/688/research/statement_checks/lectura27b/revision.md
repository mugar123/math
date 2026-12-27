# B-236 · Dictamen sobre la separación de los exponentes del #688

**Favorable** al [resultado del orquestador](../../packets/brecha_lean/informe.md) en los términos de la [lectura ciega](lectura.md). Revisión independiente de Codex, agente `lectura_brecha`. El §5 contiene un ensayo efectivo propio para ejercitar las hipótesis del criterio finito. Queda separado del dictamen y pendiente de revisión independiente.

## 1. Qué afirma y qué excluye

Fijo $n>1$, $I=\{1,\ldots,n\}$ y $P(c)=\{p\text{ primo}\mid n^c<p\le n\}$. Escribo $G(c,a)$ para el conjunto de huecos de $I$ cuando cada $p\in P(c)$ recibe la clase $a(p)\bmod p$, y $g(c,a)=|G(c,a)|$. Denoto por $E$ y $F$ los supremos entero y fraccionario para este mismo $n$, sobre cortes **positivos** y con valor cero en vacío. La cobertura fraccionaria distribuye una unidad no negativa entre todos los residuos de cada primo y exige carga al menos uno en cada posición. No se restringe cómo se obtienen las distribuciones ni se supone independencia.

Para cada $\rho>3/e-1$ fijo hay $N(\rho)$ tal que para todo $n\ge N(\rho)$
$$
 F-E>n^{-\rho},\qquad
 \forall c\ge F-n^{-\rho}\quad\forall a,\qquad
 g(c,a)>n^{1-\rho}.
$$
Para todo $F-n^{-\rho}\le c<F$ se tiene además $c>0$, cobertura fraccionaria e imposibilidad entera. Es lícito cambiar todas las clases con $c$ y con $n$. El conjunto de posiciones sin cubrir puede depender de la asignación. Con al menos un primo, pedir un conjunto no vacío de huecos comunes a todas las asignaciones sería imposible, pues para cada posición se puede elegir su clase.

**Contraste.** [GapProof](../../../GapProof.lean) contiene las dos desigualdades conjuntas en `separation`. [GapResult](../../../GapResult.lean) reescribe los dos supremos en `separation_positive`, da la franja semiabierta en `separated_cut` y elige su extremo izquierdo en `witness`. El cuerpo de este último toma como $U$ todos los huecos, aun cuando bastaría un subconjunto. `numerical` conserva ambos signos estrictos con $\rho=0{,}10364$. La cota precisa sale de `Real.exp_one_gt_d9` al comparar $3$ con $1{,}10364\,e$. También basta $e>\sum_{k=0}^{10}1/k!=9864101/3628800$. Con $e<9864101/3628800+12/(11\cdot11!)$, por la cola geométrica desde $1/11!$, se ve que redondear hacia abajo a $0{,}10363$ perdería la hipótesis.

El fallo de cobertura fraccionaria en $F$ ya excluye la entera en $F$ por `of_integer`. De ahí solo se deduce $E\le F$. La información que produce la separación procede de la pérdida de las **elecciones enteras**. El límite $F\to1/e$ da $n^F=n^{1/e+o(1)}$, sin determinar si $n^F/n^{1/e}\to1$. Esta precisión también aparece en el contraste posterior de B-233 en `main`. La separación probada tiende a cero como **cota inferior**. Nada aquí implica que la distancia real tienda a cero, que la cota de primer orden sea menor que $1/e$ o que $E\to0$. Las partes I y II continúan abiertas. Tampoco se llega a $\rho=3/e-1$ ni a un umbral uniforme para $\rho$ que se acerque a ese valor.

## 2. Reconstrucción del paso finito

### Certificado y bordes de la banda

Los pisos y `Finset.Ioc` de [Bands](../../../Bands.lean) imponen exactamente $n^u<p\le n^v$. La congruencia del [enunciado](../../../RealBridge.lean) coincide con la igualdad de restos de `Repair.Hit`. `List.range' 1 n`, `Window.interval n` e `Icc 1 n` dan el mismo intervalo, incluido $n$ y excluido cero. Así se resuelve la única definición auxiliar que faltaba para leer literalmente `together` en el extracto. La firma de `Outside.one_price` usa los parámetros $n,p$ del bloque de variables, sin condicionar el resultado a un perfil adicional.

En ambos modelos la familia factible decrece al subir el corte. Si hay cobertura en $c$, se puede subir $c$ hasta un valor estrictamente entre $c$ y $\log(\lfloor n^c\rfloor+1)/\log n$ sin perder módulos. Por ello, con $n>1$ la cobertura falla en el propio supremo en cada modelo. Para $c\ge0$, el fallo da supremo $\le c$, incluso con conjunto vacío. Los supremos sobre reales son no negativos, porque toda cobertura sigue valiendo en cero y `Real.sSup_empty` da cero. Si el supremo restringido a positivos fuera menor que el general, un corte intermedio sería positivo y factible, contradicción. Esto justifica `positive_sup` e `integer_positive_sup` sin presuponer cobertura para tamaños pequeños.

En $P=P(F)$, [B-233](../../packets/dual_lean/informe.md) da pesos $w_i\ge0$ de masa uno y
$$
 M_p=\max_{0\le r<p}\sum_{i\in I,\ i\equiv r\bmod p} w_i,
 \qquad \sum_{p\in P}M_p<1.
$$
Para reconstruir `critical_certificate` basta separar las cargas de la caja compacta convexa del ortante cerrado $[1,\infty)^I$. La caja restringe también coordenadas ignoradas, contiene todas las elecciones puras y solo da distribuciones válidas en los índices leídos. Un coeficiente negativo del separador permitiría disminuir su valor sin límite al aumentar esa coordenada del ortante. La suma de los coeficientes es positiva, pues si fuera cero todos se anularían y las dos familias no vacías tendrían el mismo valor funcional. Divido por la suma y escojo simultáneamente una clase maximizante por módulo positivo. El valor de esta elección pura es $\sum M_p<1$. Ninguna minimización en $w$ ni cota inferior cuantitativa del déficit interviene. El argumento vale también para $F=0$. La identificación de $n^F$ como primo necesita $F>0$ y no es una premisa de la separación.

### Del traslado al número de huecos

En `GapPrices` cada sitio pertenece a una clase por módulo, de modo que $|P|w_i\le\sum M_p<1$. Si $b\ge0$ y $b|P|\ge1$, se deduce $w_i\le b$. El uso de `single` reduce los representantes módulo $p$, aunque excedan $p$. Por doble cuenta la suma ponderada de grados $D_P$ de cualquier elección es $\le\sum M_p<1$. Es crucial que esta cota se aplique a la elección trasladada.

Sean $S\subseteq P$ con $p>n^{9/25}$ para cada $p\in S$, $s=|S|$, $m=\sum_S 1/p$, $\Delta=\sum_S1/p^2$, $h\ge1$ entero y $\kappa>0$ con $s^2\le h(m^2-\Delta-\kappa)$. En [B-235](../../../GapTranslate.lean), fijado un sitio $i$, el traslado $j$ debe caer en la clase $(p-1)a(p)+i$ módulo $p$ para que $a(p)+j$ acierte en $i$. Es válida incluso cuando $i<a(p)$. Para dos primos distintos estas congruencias definen una clase módulo $pq$ por coprimalidad. En $[1,h]$ aporta al menos $\lfloor h/(pq)\rfloor$ apariciones. La suma de los pares **ordenados** en los $h$ traslados es al menos
$$
 h(m^2-\Delta)-s(s-1)\ \ge\ h(m^2-\Delta)-s^2\ \ge\ h\kappa.
$$
Esta deducción por sitio usa el mismo intervalo de traslaciones para todos. Ponderando y sumando se obtiene **un** $j$ para el cual $T=\sum_i w_iD_i(D_i-1)\ge\kappa$, con $D_i=D_S(i)$ en la elección $a+j$. Se han mantenido los pesos fijos. El traslado puede depender de $a,w$.

Para [B-234](../../../GapMoment.lean) la condición estricta equivale a $p^{25}>n^9$ por `rational_cut_iff`. Tres primos distintos de $S$ tienen $(pqr)^{25}>n^{27}$, luego no pueden dividir simultáneamente una diferencia no nula de dos sitios. Esta es la inyección contada por `Centers.one_center` y `Redundancy.triple_count`. Con $u_i=w_i(D_i-1)_+$, $Y=\sum_i u_i$, queda
$$
 \sum_i u_iD_i^2
 = 2T+\sum_i w_iD_i(D_i-1)(D_i-2)
 \le 2T+6b\binom{s}{3}\le 2T+bs^3.
$$
En grados 0 y 1 los sumandos son cero. El uso de la resta truncada de naturales coincide con la fórmula. Como $T=\sum_i u_iD_i$, Cauchy da $T^2\le Y(B+2T)$, $B=bs^3$. Para comprobar el sentido de la sustitución uso
$$
 T^2(B+2\kappa)-\kappa^2(B+2T)
 =(T-\kappa)\big[B(T+\kappa)+2T\kappa\big]\ge0 .
$$
Los denominadores son positivos. Resulta $\kappa^2\le Y(B+2\kappa)$. Cambiar solo el $T$ de la derecha sería injustificado.

En `GapRepetitions`, para cualquier elección $a'$ se tiene
$$
 1+\sum_i w_i(D_P(i)-1)_+
 =\sum_i w_iD_P(i)+\sum_{i\in G(F,a')}w_i .
$$
Al tomar $a'=a+j$ el exceso en $P$ domina $Y$ y la suma ponderada de grados es estrictamente menor que uno. Por `GapHoles` todo hueco trasladado $i>j$ procede del hueco original $i-j$, inyectivamente. Los restantes cuestan a lo sumo $j$, incluso si $j>n$. Así $Y<b(h+g(F,a))$. En `GapShift` y `GapFinite` se sigue
$$
 \kappa^2 < b(h+g(F,a))(bs^3+2\kappa).
$$
Por tanto $b(h+H)(bs^3+2\kappa)\le\kappa^2$ fuerza $g(F,a)>H$ uniformemente. La hipótesis de coste admite igualdad gracias al precio estricto.

### Cambio de corte

Para $c\le d\le1$, si un sitio descubierto para $P(d)$ se cubre en $P(c)$ usando la misma función $a$, debe hacerlo un primo de $(n^c,n^d]$. Su clase aporta como máximo $\lceil n/p\rceil\le2n/n^c$ sitios. Hay a lo sumo $\lfloor n^d\rfloor-\lfloor n^c\rfloor\le n^d-n^c+1$ primos nuevos. `GapBudget` obtiene
$$
 g(d,a)\le g(c,a)+2n(n^{d-c}-1+n^{-c}).
$$
La prueba restringe la elección arbitraria del corte bajo. La cota previa vale para **toda** restricción. Para un corte $c'\ge c$, incluso si $c'>1$, la inclusión $P(c')\subseteq P(c)$ da $g(c',a)\ge g(c,a)$. Este orden justifica `pass_holes` sin congelar una elección óptima.

## 3. Reconstrucción de las potencias

**Bandas fijas.** En `Capacity` y `MassLower`, `Nat.isEquivalent_primeCounting` da las cotas superior e inferior eventuales para $\pi(t)/(t/\log t)$. La sumación de Abel entre $n^u$ y $n^v$ deja los bordes $\pi(n^v)/n^v-\pi(n^u)/n^u=o(1)$ y una integral de $\pi(t)/t^2$ que converge a $\log(v/u)$ para $0<u<v$ fijos. Esta es la entrada de `Bands` y `BandLimit`. Si $v\le1$, reemplazar $n/p$ por su techo y dividir la suma por $n$ cuesta como máximo $\pi(n)/n=o(1)$. En `GapUniform` y `GapRange` la mezcla uniforme cubre cuando la masa llega a uno, y toda cobertura fraccionaria exige suma de techos al menos $n$ por `Weighted.price_cover` con peso constante uno. Al aplicar ambos criterios a cortes fijos a izquierda y derecha de $1/e$ se obtiene $F\to1/e$. No se aplican los límites de bandas fijas con $u=F(n)$ variable.

**Parámetros.** Para $\sigma>3/e-1$ escojo $3/e-1<\tau<\min(\sigma,1/8)$, posible por $9/25<1/e<3/8$. Elijo
$$
 1/e<u<v<(1+\tau)/3,\qquad
 \eta=\frac{\tau-(3v-1)}4,\qquad
 H=n^{1-\tau},\quad h=\lceil H\rceil,\quad b=n^{\eta-1}.
$$
Se tiene $0<\eta<\tau$, $3v-1+2\eta<\tau$ y $2v<1-\tau$ porque $5\tau<1$. $S$ es la banda $(n^u,n^v]$ de primos. Eventualmente $F\le u$, así que $S\subseteq P(F)$, y la hipótesis $9/25$ queda satisfecha. `GapTail` considera otra banda fija, con extremo inferior $y=1-\eta/2>1/e$. Su masa tiende a $\log(1/y)>0$. De $|P(F)|\ge n^y\sum_{P(y)}1/p$ resulta $b|P(F)|\ge1$ eventualmente. Esta cota es uniforme en el certificado.

Por `PairLimit` y `GapBand`, $\Delta\le n^{-u}m\to0$, y $m^2-\Delta\to\log^2(v/u)$. Sirve $\kappa=\log^2(v/u)/4>0$. En `GapWindow`, $s\le n^v$ implica $s^2\le h\kappa$ eventualmente, y $H\le h\le2H$. El uso de $\lceil H\rceil$ reemplaza el ensayo inicial $\lfloor n^{4/5}\rfloor$ de la ficha. Está explicado en el informe y cubre ambos redondeos. En `GapPowers` y `GapBound`
$$
 b(h+H)(bs^3+2\kappa)
 \le3n^{3v-1+2\eta-\tau}+6\kappa n^{\eta-\tau}\to0 .
$$
Los dos exponentes son negativos y $\kappa$ se fijó antes de tomar $n$ grande. El criterio finito da $g(F,a)>H$ para toda elección.

**Paso al supremo entero.** Con $c=F-n^{-\sigma}$ eventualmente $F>1/3$, $n^{-\sigma}<1/12$ y $c\ge1/4$. En `GapCost` y `GapScales`, $x=n^{-\sigma}\log n\le n^{-\tau}/16$ eventualmente por $\sigma>\tau$. En $[0,1/2]$ vale $e^x-1\le 2x$, por comparación con $(1-x)^{-1}$. Los tres términos $n^{-\sigma}$, $n^{F-c}-1$ y $n^{-c}$ quedan cada uno por debajo de $n^{-\tau}/8$, el tercero por $\tau<1/4$. Resulta
$$
 n^{1-\sigma}+2n(n^{F-c}-1+n^{-c})\le(5/8)H .
$$
Por el cambio de corte hay más de $n^{1-\sigma}$ huecos en todo corte $\ge c$. Como $c\ge0$, `integer_upper` da $E\le c$. Esto prueba `near_holes` con signo débil para la distancia. Para el $\rho$ pedido basta elegir $3/e-1<\sigma<\rho$. Entonces $n^{-\rho}<n^{-\sigma}$, $F-n^{-\rho}>F-n^{-\sigma}$ y $n^{1-\rho}<n^{1-\sigma}$. Las tres comparaciones tienen la dirección necesaria en `separation`. El umbral para $n$ puede depender de los parámetros fijos, nunca de $a$ ni del corte superior elegido.

**Comparación con B-228.** [Su §7.2](../../packets/brecha_entera/informe.md) obtiene una escala $n^{-1/(2e)}/\sqrt{\log n}$ usando promedios truncados de pesos. Aquí se trasladan las clases sin perder masa del peso. Para $3/e-1<\rho\le1/(2e)$ la cota $n^{-\rho}$ domina esa escala. La [cota principal escrita](../../packets/brecha_entera/alcance.md) de B-228, de orden $n^{-(3/e-1)/2}/\sqrt{\log n}$, sigue siendo asintóticamente mayor. Ninguna de sus estimaciones analíticas se invoca en los módulos revisados.

## 4. Controles de fallo

En $n=3$ elijo $1\bmod2$ y $2\bmod3$. Cubren $I$. Sumar uno a ambas clases deja descubierto el sitio 1, por lo que eliminar el coste de borde sería falso. Con $n^c=7/4$ y $n^d=2$, el corte $d$ deja dos huecos, el corte $c$ ninguno. Omitir el primo del extremo derecho en la franja añadida daría $2\le0$. Mantenerlo pero omitir el término $2n\,n^{-c}$ del coste daría $2\le6/7$. Con pesos uniformes, los precios máximos de los primos 2 y 3 suman exactamente uno. Admitir igualdad en el certificado de imposibilidad excluiría esta cobertura real. También $E=F=\log 2/\log3$ aquí, lo que descarta una separación para todo tamaño pequeño.

El [anexo](anexo.py) enumera para $2\le n\le8$ todas las elecciones de clases de los primos hasta $n$, sumando $10^{20}p$ a cada representante. Prueba los cambios de corte de extremos enteros entre 1 y $n$, los traslados $0,\ldots,n+1$ y las identidades de precios y exceso para pesos proporcionales a $1$ o a $i\bmod 3$ cuando la suma de máximos es estrictamente menor que la masa total. La mutación omite el extremo derecho en el caso $n=3$. El programa calcula también las comparaciones racionales del ensayo siguiente.

## 5. Ensayo escrito adicional del revisor · un umbral efectivo

**Propuesta independiente de los tipos Lean.** Para $\rho=0{,}10364$, el criterio finito del §2 y las cuentas siguientes dan las dos conclusiones del §1 para todo natural $n$ con $\log n\ge10^9$. El umbral es deliberadamente grande. La demostración escrita usa la idea de sumación elemental de B-228 §7.2 con constantes explícitas. Se eligen directamente parámetros que satisfacen el criterio, sin exigir la fórmula particular del §3 para $\eta$ y $\kappa$. `numerical` solo afirma eventualidad. El programa comprueba las comparaciones de racionales de esta propuesta, sin enumerar los primos de tales tamaños ni verificar formalmente las desigualdades analíticas.

### Una cota uniforme para la masa

Para $x\ge2$ defino $\psi(x)=\sum_{p^k\le x,\ k\ge1}\log p$, con $p$ primo, y $T(x)=\sum_{p\le x}(\log p)/p$. Para $m\ge1$ entero,
$$
 \psi(2m)-\psi(m)\le\log\binom{2m}{m}\le2m\log2.
$$
En efecto, en la valoración de la binomial, cada diferencia $\lfloor 2m/p^k\rfloor-2\lfloor m/p^k\rfloor$ es no negativa y vale uno si $m<p^k\le2m$. La cota superior suma todos los coeficientes del binomio. Sumando hasta la primera potencia de dos $\ge x$ resulta $\psi(x)\le4x$.

Sea $m=\lfloor x\rfloor$. La integral de $\log t$ de 1 a $m$ da $\log(m!)\ge x\log x-x+1-\log x\ge x\log x-2x$. También $\log(m!)\le x\log x$. En la identidad
$$
 \log(m!)=\sum_{p^k\le x}\lfloor x/p^k\rfloor\log p
$$
los términos con $k=1$ dan una cota inferior $xT(x)-\psi(x)$. Para una cota superior, elimino todos los suelos. Las potencias con $k\ge2$ cuestan a lo sumo
$$
 x\sum_{j=2}^{\infty}\frac{\log j}{j(j-1)}
 \le 2x\sum_{j=2}^{\infty} j^{-3/2}\le4x .
$$
Se usa $\log t\le\sqrt t$ para $t\ge1$, pues el máximo de $(\log t)/\sqrt t$ es $2/e<1$, y la integral desde 1 del término decreciente. Queda
$$
 \log x-6\ \le T(x)\ \le \log x+4 .
$$
Para $2\le X<Z$, la suma de recíprocos en $(X,Z]$ es
$$
 \frac{T(Z)}{\log Z}-\frac{T(X)}{\log X}
       +\int_X^Z\frac{T(t)}{t\log^2t}\,dt.
$$
Al sustituir $T(t)=\log t+R(t)$, con $-6\le R\le4$, el coeficiente positivo total del resto en $Z$ y en la integral es $1/\log X$ y el negativo en $X$ es $-1/\log X$. Así, para $L=\log n$, $0<a<d$ y $n^a\ge2$,
$$
 \left|\sum_{n^a<p\le n^d}\frac1p-\log(d/a)\right|
 \le\frac{10}{aL}. \tag{A}
$$
También $\pi(n)/n\le n^{-1/2}+8/L\le9/L$, separando en $\sqrt n$ y usando $\psi(n)\le4n$.

### Parámetros simultáneos

Tomo $L_0=10^9$, $L\ge L_0$ y los racionales exactos
$$
\begin{aligned}
 u&=0{,}36787950, & v&=0{,}36787960, &
 \eta&=0{,}0000002, & y&=1-\eta/2,\\
 \tau&=0{,}1036394, & \sigma&=0{,}1036397, &
 \rho&=0{,}10364, & \kappa&=10^{-14}.
\end{aligned}
$$
Para $e$ uso $e_-=\sum_{k=0}^{10}1/k!<e<e_+=5/2+(1/6)(4/3)$, mayorando desde $1/3!$ por una progresión de razón $1/4$. Con $\log z\ge1-1/z$ para $z>0$ se obtiene
$$
 \log3-1\ge 1-e_+/3>30/L_0,
 \qquad 1+\log u\ge 1-1/(u e_-)>(10/u+9)/L_0.
$$
Por (A), en $1/3$ la mezcla uniforme cubre y en $u$ la suma de techos dividida por $n$ queda por debajo de uno. Por tanto $1/3<F\le u$, sin estimar $F$ con bandas móviles. Aquí y en las aplicaciones siguientes de (A) se tiene $n^a\ge2$ porque $a\ge1/3$ y $L\ge L_0$.

Con $S=\{p\text{ primo}\mid n^u<p\le n^v\}$ y $P=P(F)$, tanto $S$ como $P(y)$ están en $P$. Además $u>9/25$. Escribo $m,\Delta,s$ como en §2. De (A) y la misma desigualdad de logaritmos,
$$
 m\ge (v-u)/v-10/(uL_0)\ge 2\cdot10^{-7}=m_0,\qquad
 \sum_{p\in P(y)}1/p\ge 1-y-10/(yL_0)\ge8\cdot10^{-8}.
$$

Para cada exponente $d$ de la lista
$$
 \eta/2,\quad u,\quad 1-\tau-2v,\quad \tau-(3v-1+2\eta),
 \quad \tau-\eta,\quad \sigma,\quad \sigma-\tau,\quad 1/4-\tau
$$
se cumple $dL_0\ge100$. Por $e^z\ge1+z$,
$$
 e^{dL}\ge 2^{100}\big(1+d(L-L_0)\big)
 \ge2^{100} L/L_0,\qquad
 n^{-d}\le q L_0/L,\quad q=2^{-100}. \tag{B}
$$
Esta estimación hace uniformes los cálculos para **todo** $L\ge L_0$. Con $H=n^{1-\tau}$, $h=\lceil H\rceil$ y $b=n^{\eta-1}$, se verifican todas las hipótesis del criterio finito.

* $b|P|\ge n^{\eta/2}\,8\cdot10^{-8}\ge1$ por la banda superior y (B).
* $\Delta\le m n^{-u}$, de donde $m^2-\Delta\ge m_0(m_0-q)\ge2\kappa$. Además $s^2/h\le n^{2v-1+\tau}\le q<\kappa$.
* Como $H\ge1$, $h\le2H$. Por la cuenta del §3, $b(h+H)(bs^3+2\kappa)\le(3+6\kappa)q<\kappa^2$.

Así $g(F,a)>H$ para toda elección. En $c=F-n^{-\sigma}$ vale $c\ge1/4$ por $q<1/12$. También $L n^{\tau-\sigma}\le qL_0<1/16$, luego $n^{F-c}-1\le n^{-\tau}/8$. Las cotas $n^{-\sigma},n^{-c}\le n^{-\tau}/8$ salen de (B) con $\sigma-\tau$ y $1/4-\tau$. Sirve el mismo margen $5/8$ del §3. Deducimos $F-E\ge n^{-\sigma}>n^{-\rho}$ y más de $n^{1-\sigma}>n^{1-\rho}$ huecos en todo corte $\ge F-n^{-\rho}$. Esta deducción aporta un ensayo de aplicación aritmética del criterio. Su aceptación como resultado escrito exigiría un dictamen diferente del presente.

## 6. Fuentes, comprobaciones y relevo

**Base y alcance.** Rama `r20/lectura_brecha`, reserva `859189038d7587c59e7c23328a8ac58590ed8b52`, copia `02d7e93b0577192f695937ddebb9fb4f5b58f3d4`. Entre ambas solo cambia el catálogo. Versiones 70/10/116 y sin remoto configurado. Producción de B-236 en `5d339fbf91e329429d4f8b991462208e8d9349a7`. La primera fase quedó cerrada y comunicada con SHA-256 `600537e0c7643d7837d6e71f7ecb7338de5d2b366f0a2fca262ee2b52ff4e3b6` antes de abrir la exposición y las pruebas. Coinciden las 30 entradas de fuentes de las cuatro fichas B-233 a B-236 y las 48 entradas de evidencia de sus relevos en esta copia. En el cotejo con `main` en `5d1f50354e6555dcb76d9b8b0e2fca568a0830b6`, versiones 72/10/117, se añadió la revisión de B-233 y se admitieron B-233, B-234 y B-235. Se conservaron las cuatro fichas, las fuentes Lean y la reserva de B-236.

Leí íntegros los 17 módulos de B-236 y su informe, los de [B-234](../../packets/momento_ponderado/informe.md) y [B-235](../../packets/media_traslados/informe.md) con sus [dos](../../reviews/lectura_momento/informe.md) [dictámenes](../../reviews/lectura_giro/informe.md), y los once módulos e informe de B-233. Cotejé los 54 teoremas públicos de los 17 módulos y los dos de enlace, sus 56 consultas de axiomas en el texto y las definiciones y firmas extraídas. El recorte es una selección de firmas, sin las pruebas privadas ni toda la cadena de importaciones. En los antecedentes locales leí las pruebas aplicadas y seguí las dependencias de la carga, los supremos, la cuenta por clases, la coprimalidad, los momentos, la diagonal, Abel y el paso al límite. Tomé como biblioteca los resultados de Mathlib, incluidos Hahn–Banach, el teorema de los números primos y las desigualdades exponenciales. No audité el código interno de Mathlib ni los lemas ajenos al argumento en todos los módulos importados.

El enunciado entero procede de Formal Conjectures, según el crédito de `RealBridge`. Para B-228 consulté su alcance y parcialmente el informe, en particular §§1, 2, 7 y 8. No revisé su cadena de determinantes o perfiles. No recompilé Lean ni ejecuté la reproducción o la auditoría de axiomas, que corresponden a integración. Las versiones fijadas son Lean 4.36.0 y Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

**Controles ejecutados.** Desde la raíz de la copia con Python 3.12.14, y también desde otra carpeta pasando al anexo su ruta absoluta, las cuatro modalidades del anexo dieron los mismos resultados por parejas.

~~~sh
python3 research/statement_checks/lectura27b/extraer.py
python3 -B research/statement_checks/lectura27b/anexo.py
python3 -B research/statement_checks/lectura27b/anexo.py --self-test
python3 -B -O research/statement_checks/lectura27b/anexo.py
python3 -B -O research/statement_checks/lectura27b/anexo.py --self-test
git diff --check
python3 tools/check_public.py
~~~

El extractor terminó con código 0 y confirmó ambos recortes y sus manifiestos. El anexo produjo, respectivamente, los siguientes resultados con códigos 0 y 10.

~~~text
CONTROL_OK asignaciones 494 cambios 14622 traslados 32770 balances 52088 log_n_min 1000000000
VIOLATION: n=3, extremo superior de la franja, 2 > 0
~~~

Repetí además `python3 -B RUTA` y `python3 -B RUTA --self-test` para los cuatro programas anteriores de la tabla de huellas. Los controles normales dieron `CONTROL_OK` y código 0. En B-228 ambos programas reprodujeron los máximos enteros de 23, 21 y 17 sitios en $n=23$, y los de B-234 y B-235 reprodujeron 71 311 y 1 072 786 casos respectivamente. Las mutaciones devolvieron `VIOLATION` y código 10 al alterar el techo de la clase, omitir el primo del salto, sustituir solo un miembro de la desigualdad de momentos u omitir la diagonal, respectivamente. Pasaron `git diff --check` y el control local, que contó 2 276 archivos, 436 módulos, 227 lemas y objetivos, 95 investigaciones y 4 reservas. El cotejo de blancos de los tres archivos nuevos contra `/dev/null` no emitió diagnósticos.

**Huellas SHA-256.** Los [módulos revisados](fuentes.sha256), [premisas](premisas.sha256) y [fuentes de B-233](../lectura27/fuentes.sha256) están individualizados en sus tres manifiestos. Al deduplicar y cotejar por bytes se verificaron 48 archivos Lean y tres extractos. Para completar la trazabilidad se añaden las huellas de los manifiestos, documentos, entradas auxiliares y programas.

| Archivo | SHA-256 |
|---|---|
| `research/statement_checks/lectura27b/tipos.txt` | `2229e47fbbc2dee6582d359e6d15112a2c45626b08bb1a26bc73d9c3a3613812` |
| `research/statement_checks/lectura27b/premisas.txt` | `317b6b0434e9673a1b5fbc7478485da0cc2e3f9effd2eddfd762bd36a10fefb9` |
| `research/statement_checks/lectura27b/extraer.py` | `00448542dfecfb1f15c3b730543b6f033faeaf40687f5184cbba39f0647462fd` |
| `research/statement_checks/lectura27b/fuentes.sha256` | `a2e1f9474a402a18b53d22c59614639fad125d942154abf17f756af959730673` |
| `research/statement_checks/lectura27b/premisas.sha256` | `83112f5d16859a153e740dbac605ecc56c692b69ca201109a71e03ebbfa9fb3f` |
| `research/statement_checks/lectura27b/anexo.py` | `83389af984a7c2a90b13330104aace4eb6dda9154d66bb18bd12ca4ad3a85d4a` |
| `research/statement_checks/lectura27/fuentes.sha256` | `a6bb3575d2261faa4ddb920439b987344d9c6827095ad5455362921a06c25c19` |
| `Capacity.lean` | `51837bdb6752636882ea09e4b073e8abe127f3a1dccf9def8b34abcb2644b590` |
| `MassLower.lean` | `3ee8d27879047614bd5f191e4aa58346ff9d4139827d836ce8d011a382fa3585` |
| `WindowBound.lean` | `1f4b55185a84b3a13b2b059bc0c1e9873b0e512e636080483ba9eead515dfa46` |
| `concentracion/Centers.lean` | `6ea0d6943f7fc2f2073f05b930d7f397c8372bd1074073ba9020251593d2e5b9` |
| `WeightedCover.lean` | `c91ac2786aecfded17066ecf70c2775dbbcfe07b3b06fcdf49b810a8d487d280` |
| `research/packets/brecha_lean/informe.md` | `b111a5f54a183fe01a977332e7db4474ec0261d3c0a5ea7f2d4ec8c79b15ca40` |
| `research/packets/dual_lean/informe.md` | `95cefed36a64865ecdf416d0b74637a8b6b3f1ff447468811ec8e3db0e8d2c24` |
| `research/packets/momento_ponderado/informe.md` | `7f7e0e8629cce645b9e786bac5439d0c1b91d9588f6cd16b7225b5129f585bbb` |
| `research/packets/media_traslados/informe.md` | `734bcfe39ecf3140da5f4d35955de13d3eca2e5d4c8768ec1eabbea855196eb5` |
| `research/packets/brecha_entera/informe.md` | `91e2fbe354de2eeeb636603f6eb55bef9356d1be7b249fd572a8a6d2a892a585` |
| `research/packets/brecha_entera/alcance.md` | `9302eaba012ea6bde7c2f29eb5bf404c852864096bf27af34ea5897fbc45eea0` |
| `research/reviews/lectura_momento/informe.md` | `5118f0230eda259fc3e528c5a18c9c4b3a2f79a3b9f6072d96b8a78f88dfdf8d` |
| `research/reviews/lectura_giro/informe.md` | `f60bc7fa292992726b8146e6edc6e1a5377ec73b5340e08b6b3f32c52761f95b` |
| `research/packets/brecha_entera/verificar.py` | `59cfa15c4f98b46691d5ece41b63fa7427238cb8f4f4ef542617035084c70dc0` |
| `research/reviews/lectura_exponentes/control.py` | `1812457fc607b083137f0b54bce23bd232f4aa5a31498f1b4f5e8bc493b2d380` |
| `research/reviews/lectura_momento/control.py` | `d3f83527c3aa1a26cf9e64ad3807e86763dd64061aba038df21a8ee249f3c682` |
| `research/reviews/lectura_giro/control.py` | `42ac0245fd938249be9bae7765605713e2371a4400c72be3d30b0515f0685cdd` |
| `research/statement_checks/lectura27/revision.md` en `5d1f503` | `7f06833c72251a4a2523a928e785a55b6eff154eab99520b41a77f50490cc2cf` |
| `research/statement_checks/lectura27/contraste.md` en `5d1f503` | `bd07d93665178739a9eafdeee249d8b95076da0b87fab9617edb31035f3f2357` |

**Siguiente ensayo.** La barrera de esta cuenta está en el coste de todas las ternas. Para cambiar el exponente, el primer paso sería acotar $\sum_i w_iD_i(D_i-1)(D_i-2)$ en una traslación que todavía alcance $T\ge\kappa$. Un ahorro de potencia allí tendría que mantenerse para el mismo traslado y el mismo peso. Una mejora de la constante de $s^3$ deja intacta la condición de exponentes. El ensayo efectivo del §5 solo exhibe que el criterio se puede activar con parámetros explícitos.
