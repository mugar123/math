# B-367 · Las tuplas admisibles que exigiría el corte crítico

**Dictamen favorable como prueba escrita a los §§1–8 y (1)–(16) del [informe de autor](../../packets/primos_cofactores/informe.md).** El punto clave es el orden de las elecciones. En (3) se fijan primero todas las clases grandes y se obtiene una tupla dentro del conjunto libre. En (11) un argumento adicional produce un traslado común para dos sumas. En (13) se puede fijar el cardinal exacto incluso en el extremo de la distribución calculada.

Sean $E=\limsup_n\varepsilon_n$ para el problema 688 y $C=\limsup_M B^*(M)\log M/M$ para el máximo cardinal admisible en $I_M=[1,M]\cap\mathbb Z$. Quedan verificadas las siguientes implicaciones.

| Hipótesis | Conclusión |
|---|---|
| $E=1/e$ | $C>1{,}16125$ y $\liminf_k A(k)/(k\log k)<0{,}8612$ |
| $C\le1{,}009$ | $E\le0{,}35998$ |
| $C=1$ | $E\le0{,}35895$ |

**La prueba deja abierta la hipótesis sobre el diámetro del problema 1204.** Tampoco se ha probado la minoración uniforme del divisor fijo del §7.3. Para el 688 se conserva $E\le1/e$ incondicionalmente y siguen abiertas las partes I y II. El anexo propone una consecuencia adicional del cálculo de (10), separada del dictamen.

## 1. Encargo y fuentes

Revisor independiente de Codex `lectura_tuplas367`, lote 281, 28 de diciembre de 2026 UTC. Rama `r20/lectura_tuplas367`, base `149a885b540e857a379621cdc7a90957a3275ee6`, cabeza `bfb3c8ec1934e7b23451b407145799b23cee57e0`, versiones de estado, prioridad y catálogo 164/15/345. Clave de alcance `9cf0ce89780f2c32a54b229066b318c2aa29c8dd83c075cc9a4e306615f9a201`. La diferencia desde la base es la reserva del lote. Producción del orquestador de Codex `primos_cofactores`, lote 277, versiones 163/15/340, integrada en `1d1f24781bd27e55dba95f8acad78c75e5a285c4`. Sin remoto configurado. En el cotejo con `main` local `b9e33d2db76a24365158c874c58c65dbbc74ecaf`, versiones 164/15/349, coinciden la ficha, la reserva, el relevo, las fuentes, la evidencia y los controles indicados al final.

Leí las instrucciones de entrada, el [procedimiento](../../../docs/research/agent-procedure.md), el [estado](../../../docs/STATE.md), el [obstáculo](../../../docs/research/bottleneck-brief.md), la [ficha y los relevos](../../../docs/research/priority-state.json), los pasajes pertinentes del diario y de los intentos, las ocho fuentes fijadas y la evidencia del autor. De [B-356](../../packets/umbral_general_lean/informe.md) se necesita el caso estricto del primer tramo y de [B-357](../../packets/denominadores_intervalos/informe.md) la noción de divisor fijo. Reconstruyo ambos pasos. La reparación de [B-139](../../packets/centrodil/informe.md) y el resultado externo de [B-140](../../packets/franjadiv/alcance.md) no intervienen. No uso B-363, B-366 ni B-368 como premisas.

Para intentar refutar la prueba busqué una separación entre las dos medias del §6. Encontré una separación finita, explicada en §5 de esta lectura. Para refutar el argumento había que hacerla subsistir con margen proporcional o encontrar un fallo de uniformidad en (12). Revisé también el coste de prolongar una fila, los casos de igualdad en los umbrales y los márgenes de los certificados. El criterio de cierre fue reconstruir las implicaciones con sus dominios y acotar cada redondeo por una vía independiente, o identificar la primera implicación inválida.

## 2. Inversión y clases impuestas, §§1–3

Un conjunto admisible omite un resto módulo cada primo. La propiedad se conserva por traslación y al tomar subconjuntos. Por tanto $B^*(M)\ge k$ equivale a $A(k)\le M-1$, donde $A(k)$ es el diámetro mínimo. Los primeros $k$ primos mayores que $k$ sirven, pues para $p\le k$ omiten cero y para $p>k$ faltan restos por cardinal. El teorema de los números primos da $k-1\le A(k)\le(1+o(1))k\log k$ y $B^*(M)\ge(1-o(1))M/\log M$ tomando $k=\lfloor(1-\delta)M/\log M\rfloor$ y luego $\delta\downarrow0$. Así, en las sucesiones $M=A(k)+1$ y $k=B^*(M)$ los logaritmos son equivalentes. En la primera se obtiene $\liminf A(k)/(k\log k)\ge 1/C$ y en la segunda la desigualdad contraria. Esto incluye $C=\infty$ con inverso cero. El límite superior del diámetro normalizado es a lo sumo uno, de modo que (2) da la equivalencia del §1.

Fijemos $1/2<a<1$, $2\le H\le3$, $c=(1-a)/H$ y $Y=M^c$. Sea $R$ el complemento en $I_M$ de la unión de una clase **ya elegida** por cada primo de $(M^a,M]$. Escribo $F_{a,1}$ para el límite inferior del mínimo de la proporción ocupada y $u(a)=1-F_{a,1}$ para el límite superior del máximo de $|R|/M$. Con $M\le h<2M$ entero, si $x+h=dq$ para $x\in R$, $q$ primo y $1\le d\le Y^H=M^{1-a}$ con todos sus factores primos hasta $Y$, entonces
$$
q>M/d\ge M^a>Y.
$$
Al quitar de $x+h$ todas las potencias de primos hasta $Y$ queda exactamente $q$. Esto prueba la unicidad, también para $d=1$, $d=M^{1-a}$ cuando es entero y $q>M$. Una condición adicional $q\le M$ en (5) perdería casos.

Para cada $x$ y $d$ el intervalo para $q$ está abierto a la izquierda en $(x+M-1)/d$ y cerrado a la derecha en $(x+2M-1)/d$. Es de longitud $M/d$ dentro de $[M/d,3M/d]$. El error del teorema de los números primos en ambos extremos es $o((M/d)/\log(M/d))$ uniformemente, pues $M/d\ge M^a\to\infty$ y los logaritmos cambian en $O(1)$. Al sumar errores relativos sobre términos positivos se conserva la uniformidad, incluso si se restringe la suma a un punto libre.

Para (6) uso las medidas de los enteros $m\le Y^H$ con pesos $1/(m\log Y)$ y de los primos $Y<p\le Y^H$ con pesos $1/p$, en la variable $\log_Y$. La función de prueba $f$ se supone continua en $[0,H]$. Sus límites en los segmentos respectivos son $dv$ y $ds/s$ por la serie armónica y Mertens. Los productos de medidas convergen por aproximación en cajas. Las fronteras de las sumas de exponentes tienen medida límite nula. Para $H=3$ el producto de tres primos **estrictamente** mayores que $Y$ sigue siendo demasiado grande. Se excluyen múltiplos de un primo y se reponen los de dos distintos. Los múltiplos de $p^2$ ya se descontaron una vez. Al permitir la diagonal en la suma ordenada de parejas el error normalizado es $O_f(\sum_{p>Y}p^{-2})$. Agrupar por la suma $y$ de exponentes da
$$
\rho(y)=1-\int_{1<s\le y}\frac{ds}s+
 \frac12\iint_{s,t>1,\,s+t\le y}\frac{ds\,dt}{st}.
$$
La derivada del último término para $2<y<3$ es $\int_1^{y-1}ds/(2s(y-s))=\log(y-1)/y$. Se recuperan los tres tramos, la continuidad y $y\rho'(y)=-\rho(y-1)$ para $1<y<3$ fuera de los cortes. La positividad de las medidas de enteros lisos da $\rho\ge0$. La ecuación de la derivada muestra entonces que $\rho$ es decreciente a partir de uno, con $\rho\le1$.

Denoto por $I=\int_0^H\rho(y)/(1-cy)\,dy$ y $D=D_H(a)=e^{-\gamma_{\rm E}}I$ las constantes de (3). El denominador es al menos $a$. La probabilidad de selección de $x\in R$ es $cI+o(1)$ por (5)–(6). Se puede fijar un **mismo** $h$ con $|R_h|\ge(cI+o(1))|R|$. Todos sus puntos omiten $-h$ en $Y<p\le M^a$, mantienen la clase ausente de $R$ por encima de $M^a$ hasta $M$ y para $p>M$ basta el cardinal. Al quitar una clase uniforme independiente por primo $p\le Y$, la esperanza del número restante es $|R_h|\prod_{p\le Y}(1-1/p)$. Por el producto de Mertens es al menos $(D+o(1))|R|/\log M$. Se elige una realización que alcance la media. Queda (3), con $C\ge D u(a)$ tomando una subsucesión de minimizadores de la unión. Ninguna independencia entre puntos ha intervenido.

## 3. Rehacer los certificados del §4

Cotejé primero la vía del [programa de autor](../../packets/primos_cofactores/verificar.py). Al integrar $y^k\rho(y)$ por partes, la contribución de la derivada es $\int_0^{H-1}(1+y)^k\rho(y)\,dy/(k+1)$, con signo positivo. En $H-1\le2$ se obtiene $I_j$ integrando $1$ y después $1-\log y$. En el cambio $z=(w-2)/w$ se tiene $dw/w=dz/(1-z)$ y $w-1=(1+z)/(1-z)$. Los coeficientes del resto integrado son a lo sumo dos, lo que valida $2Z^{25}/(1-Z)$. La serie impar para los logaritmos usa la cola desde el grado 73. Para Euler, la suma de $\log(1+1/j)-1/(j+1)$ desde $n$ domina $\sum_{j\ge n}1/(2(j+1)^2)>1/(2(n+1))$. El polinomio de grado 11 de la exponencial en el argumento negativo es minorante. El cálculo usa el sentido correcto de cada desigualdad.

Mi [control](control.py) integra otros polinomios y acota $D$ por ambos lados. Para $1\le x\le3$ uso $z=1-1/x$ y $\sum_{j=1}^{96}z^j/j$, con resto entre cero y $xz^{97}/97$. Para $H_n^{\rm arm}=\sum_{j=1}^n1/j$ tomo $n=256$ y $b=H_n^{\rm arm}-\log n-1/(2n)$. Se tiene
$$
 b+\frac1{12(n+1)^2}<\gamma_{\rm E}<b+\frac1{12n^2}.
$$
En efecto, al restar $\log(1+1/j)-1/(j+1)$ de $1/(2j(j+1))$ queda
$$
 \frac1{j(j+1)}\int_0^1\frac{t(1-t)}{j+t}\,dt .
$$
Por abajo se usa $1/(j+1)$ y se suma $1/(6(j+1)^3)$. Por arriba se usa la cuerda de $1/(j+t)$ y resulta $(j^{-2}-(j+1)^{-2})/12$. Al comparar logaritmos se comprueba $0{,}561459<e^{-\gamma_{\rm E}}<0{,}5614595$. Además $\log(1+1/0{,}582)<1$.

Sea $L$ el extremo inferior del intervalo para $\log 2$ y $\Delta$ su anchura. En $0\le v\le1$ calculo
$$
 P(v)=1-L+\sum_{j=1}^{40}\frac{v^j}{j2^j},
 \qquad Q(v)=P(0)-\int_v^1 P(w)\sum_{j=0}^{40}\frac{w^j}{3^{j+1}}\,dw .
$$
Aproximan respectivamente $\rho(2-v)$ y $\rho(3-v)$, por la serie de $-\log(1-v/2)$ y la ecuación de la derivada. El primer error es a lo sumo $e_1=\Delta+2^{-40}/41$ y el segundo a lo sumo $\Delta+e_1/2+(1+e_1)/(2\cdot3^{41})$. Ambos son menores que $2^{-40}$. Integro los productos con $(2-v)^k$ y $(3-v)^k$ exactamente, desde cero y desde $3-H$ respectivamente hasta uno, añado $1/(k+1)$ y permito error $2^{-40}H^{k+1}/(k+1)$. Así encierro los momentos $J_0,\ldots,J_{12}$ sin la recurrencia del autor. Para $D$ uso los grados 0 a 11 y resto antes del factor de Mertens entre cero y $c^{12}J_{12}/a$.

| $a$ | Inferior para $D_{8/3}(a)$ | Superior | Multiplicador de diámetro comprobado | $1-0{,}582/a$ |
|---|---|---|---|---|
| $0{,}582$ | $1{,}161263101$ | $1{,}161264940$ | $0{,}8612$ | $0$ |
| $0{,}6$ | $1{,}150893722$ | $1{,}150895207$ | $0{,}869$ | $3/100$ |
| $0{,}65$ | $1{,}123538296$ | $1{,}123539383$ | $0{,}891$ | $34/325$ |
| $0{,}75$ | $1{,}074326711$ | $1{,}074327670$ | $0{,}931$ | $28/125$ |
| $0{,}9$ | $1{,}011301495$ | $1{,}011302396$ | $0{,}989$ | $53/150$ |

Son cotas estrictas. Incluso los redondeos inferiores originales, multiplicados por el factor de diámetro correspondiente, exceden uno. En particular queda certificado (7), mientras que $D_{8/3}(0{,}582)>1{,}162$ sería falso.

Para (8), con $H=3$, $w=\sum_{i=0}^3(vy)^i$, aplico Cauchy–Schwarz a $(1-cy)^{-1/2}$ y $w(1-cy)^{1/2}$ en $\rho(y)\,dy$. Así
$$
 \frac1D\le
 \frac{\int (1-y/3)w^2\rho + a\int (y/3)w^2\rho}
 {0{,}561459\,(\int w\rho)^2}.
$$
Los coeficientes de $w^2$ son $\min(j+1,7-j)v^j$, $0\le j\le6$. Para la ordenada se mayora $J_j$ y se minora el momento **restado** $J_{j+1}/3$. Para la pendiente se mayora $J_{j+1}/3$ y en ambos casos se minora el denominador positivo. Para $v=1/8$ y $v=1/20$, respectivamente, los pares de cotas superiores son
$$
 (0{,}645784489,\ 0{,}376444902),\qquad
 (0{,}669792856,\ 0{,}343717431).
$$
Quedan por debajo de $(A_1,B_1)=(0{,}6458,\ 0{,}37645)$ y $(A_2,B_2)=(0{,}6698,\ 0{,}34372)$. Como $a>0$, cada recta vale en todo el rango. De $C\le C_0$ y (3) se sigue $u(a)\le C_0/D\le C_0(A_i+B_i a)$.

## 4. Integración y supremo, §5

En $n^\lambda<p\le n$ se elige una clase por primo. Llamo $h_n$ a los huecos, $D(i)$ al grado y $W=\sum_i(D(i)-1)_+$. Cada fila tiene $n/p+O(1)$ sitios con error absoluto a lo sumo uno. Como $\pi(n)=o(n)$, sumar mediante Mertens da, uniformemente en todas las clases, $h_n/n=1-\sum_iD(i)/n+W/n=1+\log\lambda+W/n+o(1)$ como en (9). En particular para cada $\lambda>1/e$ fijo menor que uno la capacidad es insuficiente, y $E\le1/e$.

En cada sitio cobro una unidad por cada primo acertado salvo el mayor. Así se cobra $W$ exactamente. Para $1/3<\lambda\le s<t<1/2$ y $n^s<p\le n^t$, tomo $a=t/(1-t)$ y $M=\lfloor n/p\rfloor+1$. Se cumple $n^{1-t}\le n/p<M\le n$ y $p\le n^t\le(n/p)^a<M^a$. Por tanto cada primo $M^a<q\le M$ es mayor que $p$ y pertenece a la familia real. En la fila $r_p+(j-1)p$, $1\le r_p\le p$, el resto inducido es $1+(r_q-r_p)p^{-1}$ módulo $q$. Todos los índices salvo quizá $M$ corresponden a sitios de $I_n$. La unión local pierde **a lo sumo un índice por fila**. En $n=83$ con restos cero la fila de $5$ tiene $M=17$ y para $t=3/8$ el socio $17$ cobra el índice 17, que corresponde a 85.

Dado $F_{a,1}\ge f(a)$, para toda tolerancia fija y todo $M$ suficientemente grande la fracción alcanza $f(a)$ menos esa tolerancia, para toda elección. Esto se aplica simultáneamente a las filas, pues $M\ge n^{1-t}$. El paso de $M$ a $n/p$ y el posible último índice cuestan $O(1)$ por fila. En el límite inferior la contribución dividida por $n$ es al menos $f(a)\log(t/s)$. En una partición finita se pueden sumar las contribuciones. Un triple con dos filas menores cobradas da dos unidades, aunque la primera tenga dos socios.

Esta cuenta reproduce la implicación de B-356 usada en §4 del autor. Si $a>1/(e-1)$ y $F_{a,1}>0$, se cobra en $(1/e,a/(1+a)]$ una cantidad proporcional fija. Al tomar $\lambda<1/e$ suficientemente próximo a $1/e$, (9) da una proporción positiva de huecos para todas las elecciones. Por contraposición $E=1/e$ obliga a $u(a)=1$ para cada tal $a<1$, en particular $a=0{,}582$. Con (2), (3) y (7) se obtiene la primera fila del dictamen.

Para la integración se hace tender $n$ a infinito **antes** de refinar la partición. Con $f(a)=1-C_0(A_i+B_i a)$ las sumas por extremos derechos convergen a la integral respecto de $dx/x$. El término con $a=x/(1-x)$ da $dx/(1-x)$. Para $x_0=\lambda$, $x_1=0{,}423$, $x_2=r$, mi cálculo agrupa (9)–(10) como
$$
 G=1+\log r-C_0\sum_{i=1}^2\left(
 A_i\log\frac{x_i}{x_{i-1}}+B_i\log\frac{1-x_{i-1}}{1-x_i}\right)
 \le\liminf_n h_n/n .
$$

| $\lambda$ | $C_0$ | $r$ | $\lfloor10^9G\rfloor$ |
|---|---|---|---|
| $0{,}35998$ | $1{,}009$ | $0{,}483$ | 43161 |
| $0{,}35895$ | $1$ | $0{,}489$ | 79726 |
| $0{,}36$ | $1{,}009$ | $0{,}483$ | 91232 |

Los dos extremos racionales dan la misma parte entera en cada caso. Con el supuesto de la fila se excluye el corte fijo para todo $n$ grande, y una cobertura a cualquier corte mayor se podría completar añadiendo clases hasta ese corte fijo. Esto da $\varepsilon_n\le\lambda$ aunque el supremo no se alcance, también si no hay exponentes admisibles. En particular $E\ge0{,}36$ contradice $C\le1{,}009$ por la **primera** fila. La última aislada solo daría $E\le0{,}36$.

## 5. Un mismo traslado para dos sumas, §6

Sea $N(T)$ el máximo común divisor positivo de $\prod_{x\in T}(z-x)$ para todos los enteros $z$. Para $0<t<1$, $\Gamma(t)$ es el límite inferior del mínimo de $\log N(T)/(M\log M)$ entre los $T\subseteq I_M$ con $|T|=\lfloor tM\rfloor$. El valor absoluto de la evaluación en un punto exterior da una cota superior para $N(T)$. Para acotar por arriba este límite inferior basta una subsucesión.

**Por qué no bastan las medias por separado.** En $M=13$, $M^a=M^b=5$, impongo el resto cero en $7,11,13$. Queda $R=I_{13}\setminus\{7,11,13\}$. En los trece traslados $13\le h<26$ las frecuencias totales de los tres factores de $x+h$ son $(18,12,10)$. Solo cinco traslados alcanzan o superan la cuenta media $40/13$. Los cinco tienen perfil $(2,1,1)$. Si $w_q=1-\log q/\log 13$, su suma ponderada supera la media en $(8w_7+w_{11})/13>0$. No se pueden exigir las dos desigualdades exactas de sentido opuesto por simple promedio. El trabajo requiere errores $o(M)$ en ambas.

Para reconstruir (12), con $1/2<b<1$ fijo y $|\alpha_q|\le1$ uso
$$
 Z(m)=1_{[1,3M]}(m)\sum_{M^b<q\le M}\alpha_q(1_{q\mid m}-1/q).
$$
Escribo $\widehat Z(\theta)=\sum_m Z(m)e^{2\pi i m\theta}$ y $\|\theta\|$ para la distancia al entero más próximo. Fijado $0<\eta<\min(1-b,1/4)$, la parte $q>P_0=M^{1-\eta}$ cuesta en norma $\ell^1$ a lo sumo $6M(-\log(1-\eta)+o(1))$. Para el resto tomo $Q=\lceil 2P_0\rceil$ y una aproximación reducida $|\theta-k/r|\le 1/(rQ)$, $1\le r\le Q$, por Dirichlet. En particular $q|\theta-k/r|\le1/(2r)$.

* Si $r=1$ y $\|\theta\|\le M^{-1+\eta/2}$, las sumas parciales centradas están acotadas por uno. La sumación por partes cuesta $O(P_0(1+M\|\theta\|))=o(M)$. Si la distancia es mayor, $q\|\theta\|\le1/2$ y ambas series geométricas cuestan en total $O(\sum_q1/(q\|\theta\|))=O_b(M^{1-\eta/2})$.
* Para $r>1$ se tiene $\|\theta\|\ge1/(2r)$. Las partes constantes cuestan $O_b(r)=o(M)$. Si $r\le M^{\eta/2}$, cada $q$ retenido es primo mayor que $r$ y $qk$ es no nulo módulo $r$. Se obtiene $\|q\theta\|\ge1/(2r)$ y coste $O(rP_0)=o(M)$.
* Para $r>M^{\eta/2}$, en $P<q\le2P$ retenido, mayoramos las progresiones por todos los enteros del bloque que respetan ambos cortes. En hasta $r$ enteros consecutivos, los restos de $qk$ son distintos. El resto cero cuesta $O(M/P)$ y los de distancia $j\ge1$ a cero módulo $r$ tienen $\|q\theta\|\ge(j-1/2)/r$. La suma cuesta $O((1+P/r)(M/P+r\log(2r)))$. En cada bloque $P\gg M^b$, $P\le P_0$. Tras desarrollar, $M/P$, $M/r$, $r\log(2r)$ y $P\log(2r)$ son todos $o(M/\log M)$. Esto paga los $O(\log M)$ bloques.

Tomando primero el límite en $M$ y luego $\eta\downarrow0$ resulta $\|\widehat Z\|_\infty=o(M)$ uniformemente en los pesos. Parseval para $1_{-R}*Z$ da
$$
 \sum_{h\in\mathbb Z}\left|\sum_{x\in R}Z(h+x)\right|^2
 \le |R|\,\|\widehat Z\|_\infty^2=o(M^3).
$$
Sumo las dos cotas cuadráticas, restrinjo a los $M$ traslados permitidos y tomo el mínimo de la suma. Esto produce el mismo $h$ con los dos errores $o(M)$ para cualquier $R$.

Sea $u=u(a)>0$, $0<t\le-u\log a$, $s=t/u$ y $b=e^{-s}\in[a,1)$. En la subsucesión $|R|/M\to u$, aplico lo anterior con $1$ y $1-\log q/\log M$. Eventualmente $M^{2b}>3M$, por lo que la cuenta de factores primos de $(M^b,M]$ en cada $x+h$ vale cero o uno. Selecciono en $T'$ los $x\in R$ con uno de ellos y pongo $d_x=(x+h)/q$. Con Mertens para los recíprocos y para $\sum_{q\le X}\log q/q=\log X+O(1)$, la selección $T'$ tiene tamaño $tM+o(M)$ y coste de los cofactores, dividido por $M\log M$, a lo sumo
$$
 u\big(-\log b-(1-b)\big)+o(1)=u(s+e^{-s}-1)+o(1).
$$
La diferencia entre $\log(x+h)$ y $\log M$ es acotada. El ajuste a $\lfloor tM\rfloor$ dentro de $R$ es posible por $t\le u\log 2<u$. Para cada primo $p>M^a$ queda algún resto ausente de $T$ y se evalúa allí para obtener $p\nmid N(T)$. El resto puede cambiar con $p$. En la evaluación común $z=-h$ se pueden cancelar todos los factores seleccionados, incluso si un mismo primo aparece en puntos distintos. De ahí que
$$
 N(T)\mid\prod_{x\in T\cap T'}d_x\prod_{x\in T\setminus T'}(x+h).
$$
Los añadidos cuestan $o(M\log M)$. Así se prueba (11), incluido $b=a$. Si $E=1/e$ y $0<t<\log(e-1)$, basta $1/(e-1)<a<e^{-t}$.

## 6. Potencias, ley truncada y cardinal, §7

Por (5) puede fijarse $S\subseteq R_h$ con $|S|/M\to\beta=u c e^{\gamma_{\rm E}}D$. En efecto se corta en $\lfloor\beta M\rfloor$ si sobran puntos y el déficit eventual es $o(M)$. Toda parte $T\subseteq S$ omite una clase para cada $p>Y$. Dados los restos $z_p$ en $p\le Y$, pongo $m_p=|\{x\in T:x\equiv z_p\bmod p\}|$ y $V_x=\sum_{p\le Y,\,x\equiv z_p\bmod p}\log p/\log M$.

Sea $K>v_pN(T)$ entero. Para cada levantamiento $z\bmod p^K$ de $z_p$, la suma de $\min(K,v_p(z-x))$ domina $v_pN(T)$. Si una valuación llega a $K$, incluso con $z=x$, basta ese factor. En otro caso se usa la valuación del producto. El promedio de la suma sobre los $p^{K-1}$ levantamientos es
$$
 m_p\sum_{j=0}^{K-1}p^{-j}\le m_p p/(p-1).
$$
La corrección a $m_p$ se paga con $m_p\le M/p+1\le2M/p$. Así el error de (14) es a lo sumo $2M\sum_{p\ge2}\log p/(p(p-1))=O(M)$, uniforme también cuando $T$ se elige tras observar los restos.

Con los $z_p$ independientes uniformes, el producto de los primos acertados es libre de cuadrados. Para $0\le\ell\le c$ no falta ningún factor primo de los $d\le M^\ell$ y se obtiene
$$
 \Pr(V_x\le\ell)=\prod_{p\le Y}(1-1/p)\sum_{d\le M^\ell}\frac{\mu^2(d)}{\varphi(d)}.
$$
Para la convolución del autor, en $p$ sale $1/p+1/(p(p-1))=1/(p-1)$. En $p^2$ sale $1/p^2+1/(p^2(p-1))-1/(p(p-1))=0$ y en potencias mayores se multiplica ese cero por una potencia de $1/p$. Se tiene $\sum |g_0|=\prod_p(1+2/(p(p-1)))<\infty$ y $\sum g_0=1$. Tras dividir la suma hasta $X$ por $\log X$, el factor armónico $1_{d\le X}H_{\lfloor X/d\rfloor}^{\rm arm}/\log X$ está acotado para $X\ge2$ y tiende a uno para cada $d$. La convergencia dominada y Mertens dan el límite $e^{-\gamma_{\rm E}}\ell/c$ de (15) si $\ell>0$. Para cero basta el producto. Justo a la derecha de $c$ la suma ampliada es **mayorante**. El límite superior de la masa en $(c,c+\delta]$ es a lo sumo $e^{-\gamma_{\rm E}}\delta/c$ para $0<\delta<1-c$. Esto permite usar rampas también en $c$.

Cambiar un único resto cambia $M^{-1}\sum_{x\in S}f(V_x)$ a lo sumo en $2\,{\rm Lip}(f)(1/p+1/M)\log p/\log M$. La suma de los cuadrados es $O_f(1/\log^2 M)$ por $p\le M$. Las diferencias de esperanzas condicionales al revelar las variables independientes son ortogonales y tienen módulos acotados por esos cambios. Las rampas se fijan antes del límite y luego se estrechan. Para $\ell=t/(uD)\le c$ las medias de la cuenta y del coste recortados convergen en probabilidad a $uD\ell$ y $uD\ell^2/2$. Basta sumar las probabilidades de error para obtener una elección común con precisión decreciente. Como $t\le\beta e^{-\gamma_{\rm E}}<\beta$ y $\sum_{x\in S}V_x\ll M$ por la suma ponderada de Mertens, para una constante grande quedan más de $\lfloor tM\rfloor$ puntos de coste acotado. Añadir $o(M)$ o quitar el exceso preserva la cota. Aplicando (14) se obtiene $\Gamma(t)\le t^2/(2uD)$ en $0<t\le ucD$, como en (13).

**Segundo contraste del cardinal en el extremo.** Ordenando los costes sobre $S$, para $k=\lfloor tM\rfloor$ se cumple
$$
 \frac1M\sum_{j=1}^k V_{(j)}
 =\max_{s\ge0}\left(\frac{k}{M}s-P_M(s)\right),
 \qquad P_M(s)=\frac1M\sum_{x\in S}(s-V_x)_+ .
$$
En cada $s$ basta retener los $k$ primeros sumandos para la desigualdad y $s=V_{(k)}$ da igualdad aun con empates, con $s=0$ si $k=0$. El máximo se alcanza en un compacto fijo por la holgura y el coste total. Para $0\le s\le c$ la esperanza de $P_M(s)$ tiende a $uDs^2/2$ integrando (15). La misma cota de varianza en una malla finita y la constante de Lipschitz uno en $s$ dan convergencia uniforme en probabilidad en ese segmento. En el resto del compacto, por convexidad, $P_M$ domina la prolongación de la secante entre $c-\delta$ y $c$. Haciendo $\delta\downarrow0$ queda la minoración uniforme $uD(cs-c^2/2)-o(1)$ para una elección de restos. Como $t\le uDc$, el máximo es a lo sumo $t^2/(2uD)+o(1)$. Se recupera el tamaño exacto sin imponer una ley de igualdad por encima de $c$.

Para $a=0{,}582$, $H=8/3$, ya $1{,}16125c=0{,}1820259375>0{,}182$ y $2\cdot1{,}16125\cdot0{,}43058>1$. Luego con $E=1/e$ se obtiene $\Gamma(t)<0{,}43058t^2$ para cada $0<t\le0{,}18$. Para las tres filas del §5 original, el mínimo de $C_0(1-x/(1-x))/3$ se da en $x=r$ y excede $0{,}014$. Si **un solo** $t\in(0,0{,}014]$ satisface $\Gamma(t)>t^2/(2C_0)$, cualquier $u(a)D_3(a)>C_0$ en esas filas activaría (13) para ese mismo $t$, contradicción. El caso $u(a)=0$ ya cumple la cota requerida. Así se recupera el perfil sin deducir una cota global sobre $C$.

## 7. Intervalos completos del §8

Supuesto $E=1/e$, tomo $a_0=0{,}582$ y una subsucesión de minimizadores con $M\to\infty$ y proporción tocada $\epsilon_M\to0$. Fijados $a_0<a<1$, $\theta=a_0/a$, para **cada** entero $M^\theta\le L\le M$ existe un bloque completo de longitud $L$ con proporción tocada a lo sumo
$$
 \frac{\epsilon_M M}{\lfloor M/L\rfloor L}\le 2\epsilon_M.
$$
Basta minimizar en los bloques disjuntos completos. Como $L^a\ge M^{a_0}$, los primos de $(L^a,L]$ están entre los originales, incluso con igualdad entre las potencias. En un bloque $b+I_L$ los nuevos restos son los antiguos menos $b$. Al restringir los primos solo se reduce la unión. La elección del bloque puede variar con $L$. El error de (3) es uniforme en estas longitudes por $M^\theta\to\infty$ y $a$ fijo. Así $B^*(L)\log L/L\ge D_{8/3}(a)-o(1)$ en todo el intervalo.

Defino $\mathcal K_r=\{k\ge2:A(k)<rk\log k\}$. Dados $0<r<1$, $rD_{8/3}(a)>1$ y $\theta<\theta'<1$, para todo entero $M^{\theta'}\le k\le M/\log M$ pongo $L=\lfloor rk\log k\rfloor$. La longitud inferior supera $M^\theta$ eventualmente y la superior es a lo sumo $rM$. Uniformemente $\log L/\log k\to1$, por lo que $B^*(L)/k\ge rD_{8/3}(a)-o(1)>1$. El extremo $A(k)\le L-1$ garantiza la desigualdad estricta de $\mathcal K_r$, aun si $rk\log k$ resulta entero. Con $X=M/\log M$ se pierden $o(X)$ enteros al principio. La suma armónica del intervalo es $(1-\theta')\log M-\log\log M+o(1)$. Al dividir por $\log X$ y dejar $\theta'\downarrow\theta$ se obtiene para $\mathcal K_r$ densidad superior uno y densidad logarítmica superior al menos $1-\theta$ como en (16), con los cuatro anchos certificados en §3. Son límites superiores. El argumento no excluye huecos grandes entre intervalos sucesivos.

## 8. Comprobaciones y límites de la lectura

Usé Python 3.12.14. Reproduje los cuatro controles de la ficha y el del autor, en los dos modos y con sus negativas. Los programas se ejecutaron por separado, con tiempo máximo de siete segundos por proceso, límite de espacio de direcciones de 2 000 000 000 bytes y comparación de las salidas byte a byte. El [recibo](../../packets/primos_cofactores/gate0_receipt.json) coincide en el programa, los 246 bytes y la huella de la salida positiva. Las seis negativas del autor detectaron los cambios previstos. El redondeo $cD>0{,}182$ se sigue de la cifra impresa en el programa de autor, que compara directamente con $0{,}18$. El contraste independiente exige $0{,}182$.

Mi [programa independiente](control.py) no importa el de autor. Además de los intervalos racionales, hace los siguientes contrastes.

* En $(M,M^a,H)=(13,5,2),(32,8,2),(81,11,8/3),(243,27,2),(256,32,3)$ contrasta la factorización quitando todos los primos pequeños con la cuenta por extremos de (5). Son 1017 asignaciones grandes, todas las de 13 y cuatro por cada otro tamaño, y 15 461 parejas de asignación y traslado. Se comprueba la ausencia del resto común y se enumeran las clases pequeñas.
* En 83 se comprueban 770 asignaciones con dos franjas de filas, 138 índices cobrados fuera del intervalo y la cuota de $W$. En 13 se cotejan las dos medias del ejemplo y la divisibilidad tras cancelar factores en 143 elecciones de traslado y cardinal.
* Se recorren todos los subconjuntos de $I_M$, $1\le M\le9$. Calculo $N$ en $-|T|,\ldots,0$, suficientes por la fórmula de diferencias finitas con coeficientes binomiales enteros. Se contrasta $N=1$ con la admisibilidad, la inversión del diámetro y la suma truncada sobre 33 538 levantamientos, incluidos 11 098 con coincidencia exacta $z=x$.
* Para $Y=5$ se verifica (15) hasta el umbral entero 5 y se detecta la diferencia al ampliarlo a 7. Se comprueba la identidad de ordenación en 330 casos por productos de enteros. En $M=216$ y exponentes $3/5$, $9/10$, se ensayan los 181 tamaños completos de 36 a 216 con tres familias, 543 comprobaciones, incluida la igualdad de las potencias.
* Las nueve negativas cambian la cota de $D$, la pendiente, el supuesto sobre $C$, el extremo del recuento, la unión por la suma de parejas, la libertad de $R$, el valor truncado en cero, el uso de (15) fuera del rango o el traslado de los restos. El cambio de $C$ invalida el margen calculado. Los fallos de certificados no constituyen refutaciones de las implicaciones matemáticas.

Comandos equivalentes desde la raíz de la copia, con la comparación de salidas y los límites de recursos aplicados por el proceso de prueba.

~~~sh
for f in research/packets/{denominadores_intervalos,umbral_general_lean,centrodil,franjadiv,primos_cofactores}/verificar.py research/reviews/lectura_tuplas367/control.py
do
  python3 "$f"
  python3 -O "$f"
  python3 "$f" --self-test || test "$?" -eq 10
  python3 -O "$f" --self-test || test "$?" -eq 10
done
git diff --check
for f in research/reviews/lectura_tuplas367/{control.py,informe.md}
do
  git diff --check --no-index /dev/null "$f" || test "$?" -eq 1
done
python3 tools/check_public.py
~~~

El control independiente dio código 0 y 10 respectivamente, sin salida de error y con idéntico resultado en modo normal y optimizado.

~~~text
CONTROL_OK [(1161263101, 1161264940), (1150893722, 1150895207), (1123538296, 1123539383), (1074326711, 1074327670), (1011301495, 1011302396)] [(645784489, 376444902), (669792856, 343717431)] [43161, 79726, 91232, 4415, 69608] (1017, 15461) (770, 138) 143 (33538, 11098) 330 543
VIOLATION: densidad, pendiente, margen, extremo, parejas, cancelación, cero, cola, bloque
~~~

`git diff --check` terminó sin incidencias. Para cada fichero nuevo, `--no-index` frente a `/dev/null` devolvió 1 por diferencia de contenido, sin diagnósticos de espacios. `python3 tools/check_public.py` dio código 0 con 3219 archivos, 540 módulos, 336 lemas y objetivos, 226 investigaciones y 4 reservas.

El alcance es una comprobación matemática escrita de §§1–8 y de los controles indicados. Usé los teoremas clásicos de los números primos, de Mertens, de aproximación de Dirichlet y de Parseval en las formas explicitadas. El autor atribuye el antecedente del cofactor liso a Ke Yu. No consulté servicios externos ni cotejé los tres textos o las atribuciones bibliográficas del §9. Ninguno de esos artículos se usa como premisa aquí. La revisión del historial fue parcial. No ejecuté Lean ni hice una nueva auditoría de sus dependencias. Los cálculos finitos contrastan fórmulas y fronteras, sin certificar pasos asintóticos.

### Huellas SHA-256

Primero figuran las ocho fuentes fijadas, luego la evidencia, el recibo, los controles previos y el control independiente. Las dos últimas huellas corresponden a sus salidas normal y negativa.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
e3fa75d267b3f9a342da2abfdfc9e673795562f1f22e77e8bf60e30270d9e91d  research/packets/denominadores_intervalos/alcance.md
c83717b55378949d32e950fcdc3dd10bb53f79add72902515574e20a52208d3c  research/packets/denominadores_intervalos/informe.md
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  research/packets/umbral_general_lean/alcance.md
b1c4d1a5b3f5a513b3428a7fafaa1efe5154c32e717b6b1a4260cf0732367e30  research/packets/umbral_general_lean/informe.md
cd5241dbdf949786748446d0f9f5890e1e2daefe23c92003c1b5b81f61d693a8  research/packets/centrodil/alcance.md
2721aa4b7516ef8c33f8363f4d943bca27c4d7e58a82d7aba884872adcd8c116  research/packets/centrodil/informe.md
b850b273c4ef4a5660e9fb3ec1c3a84aaa5e41f9ea84c30dd060e357681665a4  research/packets/franjadiv/alcance.md
a14b16fe087b9d08ee23eed6d2212e370516eadd24ff7bc9ae6c007f865c4af7  research/packets/primos_cofactores/informe.md
5cca51f99643bf671ea6cdd9cc921e58b40226c54b337b5449adc3e2fd06bb11  research/packets/primos_cofactores/verificar.py
bbe3c9c652a5914575c3a26c6755e5d6df4a2afbe214979aa169a6e2d1a8a4e4  research/packets/primos_cofactores/gate0_receipt.json
2bb8a669247e71b851d1bc43d952b2ae706c59f7d5981254dd4ed7bef6ecf7e0  research/packets/denominadores_intervalos/verificar.py
2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221  research/packets/umbral_general_lean/verificar.py
4ab39f3d5fc3f37542b1731176dff9eae51c02bebbe09f2471848491543a841c  research/packets/centrodil/verificar.py
ca68ae425f3a54ac25fbb90658dce30f92c91ce4e39bb7eab7d9d1e80e6bfd55  research/packets/franjadiv/verificar.py
52bc58004ea32a9c3744c2b25ededefa3000a48cc1832fdf1f8d714ff1f66492  research/reviews/lectura_tuplas367/control.py
e9c49538d7096dff0c0b8efa32ea11251ab984063efc98cd3638d07cb7225e10  salida positiva del revisor
123b7f07f4bac007f0f2842105ca5bc804b3428d8c604e8afc8ae4ecddc285f5  salida negativa del revisor
~~~

## Anexo del revisor · Intervalos si se rebasa $0{,}35998$

Esta deducción adicional se entrega por separado para eventual revisión. No interviene en el dictamen. Permite buscar una obstrucción como la de (16) incluso si solo se presupone $E>0{,}35998$. Para cada fila de la tabla siguiente esa hipótesis implicaría la existencia de $X$ arbitrariamente grandes tales que **todos** los enteros $X^\theta\le k\le X$ pertenecen a $\mathcal K_{1/C_0}$.

| $C_0$ | $\theta$ | $r$ en la integral de §4 | Parte entera de $10^9$ veces el margen modificado |
|---|---|---|---|
| $1{,}009$ | $0{,}9995$ | $0{,}483$ | 4415 |
| $1{,}001$ | $0{,}973$ | $0{,}482$ | 69608 |

Para probarlo, tomo $\lambda=0{,}35998$ y sustituyo $B_i$ por $B_i/\theta$ en $G$ del §4. La función `margenes` certifica que los dos márgenes son positivos. Si para cada $x$ en cada tramo $i$ y $a=x/(1-x)$ se tuviese
$$
 u(a)\le C_0(A_i+B_i a/\theta),
$$
la misma integración en las filas daría $E\le\lambda$. Por tanto existe un $a$ fijo de uno de los tramos que viola esa cota. Se cumple $a\le r/(1-r)<\theta$. Para $\alpha=a/\theta$ la recta de (8) da
$$
 u(a)D_3(\alpha)>C_0 .
$$
Escojo una subsucesión $M$ con fracción libre tendente a $u(a)$. Para cualquier extremo superior $L_*(M)=o(M)$, en las longitudes $M^\theta\le L\le L_*(M)$ se conserva una proporción libre al menos $u(a)-o(1)$ al usar los primos $L^\alpha<p\le L$. En efecto $L^\alpha\ge M^a$, y la longitud total de los bloques completos es mayor que $M-L$. La proporción tocada de alguno es a lo sumo $(1-u(a)+o(1))M/(M-L)$. La estimación es uniforme en ese intervalo. Aquí el factor dos de §7 sería insuficiente.

Pongo $b=(1+1/\theta)/2$ y $X=M/(\log M)^b$. Para $X^\theta\le k\le X$ se tiene $L=\lfloor k\log k/C_0\rfloor=o(M)$ uniformemente por $b>1$, y el menor $L$ supera $M^\theta$ eventualmente por $b\theta<1$. Aplicando (3) en esas longitudes resulta $B^*(L)/k\ge u(a)D_3(\alpha)/C_0-o(1)>1$. Así $A(k)\le L-1<k\log k/C_0$. También se deducen las dos cotas de (16) con anchura $1-\theta$, para cada fila por separado.

**Primer paso siguiente.** En la segunda fila bastaría producir una sucesión estrictamente creciente de enteros $k_j$ tales que, eventualmente,
$$
 A(k_j)\ge\frac{1000}{1001}k_j\log k_j,\qquad
 k_{j+1}\le k_j^{1000/973}.
$$
El primer $k_j$ que alcance $X^{973/1000}$ quedaría por debajo de $X$ por la cota sobre su predecesor. Esto impediría los intervalos anteriores y daría $E\le0{,}35998$. Una prueba podría buscar en cada intervalo de exponentes $[0{,}973\log X,\log X]$ una sola longitud de tupla para la que falle la ganancia. Falta demostrar esa obstrucción para conjuntos arbitrarios. Los ejemplos finitos no la proporcionan.
