# B-354 · Qué distingue el mensaje del primo de la suma

**Dictamen favorable como prueba escrita a los §§1–8 y (1)–(32), con una precisión sobre (16).** El límite de (1) es el óptimo para un receptor que conoce $y$ y el mensaje sobre el primo. La condición de alineación de §4.1 basta para que una fase funcione en todas las vueltas. Su tolerancia exacta $\gamma$ no es necesaria. Doy abajo los dos contrastes, uno donde se puede relajar y otro donde omitir el control arruina la prueba. Ninguna deducción numerada requiere la necesidad literal.

En (19) se controla la **ventaja adicional** de la tabla aleatoria. (20) solo minora la ventaja total. En (30) no se transmite el acierto y las dos listas se preparan por separado. Su unión falla con probabilidad $1-o(1)$ aun pudiendo elegir el mejor acierto al final. No se ha excluido la pérdida decreciente. La cota general sigue en $1/e$.

## 1. Fuente y encargo

Revisión matemática independiente de Codex, `lectura_etiqueta354`, lote 261 del 28 de diciembre de 2026 UTC. Base `c0a18163544500f862faf2104e189800e3854916`, rama `r20/lectura_etiqueta354` en `d2488c3cfdb588dfe87b0736038aae02968783d9`, versiones 154/15/323, sin remoto. La reserva solo cambia el catálogo. El orquestador de Codex produjo [B-354](../../packets/etiqueta_de_suma/informe.md) en el lote 257, versiones 153/15/319. Cotejé los dos archivos contra la integración `8f3a3ad66c6d24173100240e81a4a8d892002d87` y contra su relevo.

| Fuente | SHA-256 |
|---|---|
| [B-354, informe](../../packets/etiqueta_de_suma/informe.md) | `baa1f2683317697eec2aa80a3dbc78c4f8753087ae290f2ffc144ec3d0adeedf` |
| [B-354, programa](../../packets/etiqueta_de_suma/verificar.py) | `4532ad2d1a4ed5f86dfa9bd4a05ad88d337d9a0ccbe80011a793c2255118e1b3` |
| [Obstáculo](../../../docs/research/bottleneck-brief.md) | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| [B-352](../../packets/sumas_en_fila/informe.md) | `5594750a1099f26cad28b1d1aea62128b0b024f5cb56de80b47dd0189f81494f` |
| [Lectura de B-352](../lectura_fila352/informe.md) | `e094e75c61e76cf100dcc394b291cb659df2918367ec7967066453d5fec1dd71` |
| [B-351](../../packets/sumas_conjuntas/informe.md) | `067c35ed4e3d7d55c5d03f193e5a938e27da17b0592a1a1de63125828eaf1f5e` |
| [Alcance de B-351](../../packets/sumas_conjuntas/alcance.md) | `982d0e688b6cf12f8f85506b443323bc8587c9db457bc7da03023126bc3f3c65` |
| [Alcance de B-347](../../packets/pares_activos/alcance.md) | `683f75f3b264bcc2dd26365684effe25a06bb344ff1b070f4f6a3a19e7ac47f0` |
| [Alcance de B-342](../../packets/filas_desiguales/alcance.md) | `fc87374da07649457208c4112c795929147a73bf70a08757de699cc79f001897` |
| [B-336 §1](../../packets/umbral_filas/informe.md) | `acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756` |
| [B-339 §2](../../packets/union_escalas/informe.md) | `6c00c92c8e8e6194e138cc21bebaad9b42820737284b073b987e51e3225f31f7` |
| [B-253 §§2–6](../../packets/copias_filas/informe.md) | `3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1` |
| [B-241 §3.1](../../packets/curvatura/informe.md) | `a099d78eda8fa4035fe03f360f10eaf70337dac47993683ee3377fc98796d5a6` |

Leí el [estado](../../../docs/STATE.md), la [ficha, reservas y relevos](../../../docs/research/priority-state.json), el diario y la tabla histórica en lo pertinente. Coinciden las seis huellas de la ficha. Al contrastar `main` en `1f894423ab06392107922e9d2b097265dc45925e`, versiones 155/15/327, seguían sin cambios las fuentes matemáticas de la tabla. La lectura de B-354 es completa. En los antecedentes comprobé las pruebas de las premisas usadas. De B-342 y B-347 cotejé los alcances y las comparaciones de grados, sin revisar aquí sus restantes resultados.

El ensayo inicial fue reconstruir las frecuencias centradas y las congruencias en todas las vueltas. Un fallo de uniformidad al elegir los dos mensajes, o una propuesta admisible en (30) con probabilidad positiva persistente, refutaría la correspondiente afirmación. El criterio de cierre era justificar cada implicación en su dominio o separar el primer paso inválido.

## 2. Qué se sortea y qué estima cada media

Sean $1/2<a<b<3/5$ fijos, $M$ entero, $I=\{1,\ldots,M\}$ los representantes módulo $M$. Los primos $p,q$ son distintos, $C$ no contiene a ninguno de ellos y todos están en $(M^a,M^b]$. Se da una clase por primo. Pongo $s=\sum_C 1/c\asymp 1$, $R=M^{2b-1}$, $K=M^{1-b}$ y $\mathcal L=\log M$. Los sitios de las dos primeras clases son $x=x_0+p l$, $0\le l<k$, e $y=y_0+q m$, $0\le m<L$. Los orígenes son los primeros positivos y las longitudes son $M/p+O(1)$ y $M/q+O(1)$.

Para signos $u,v\in\{-1,1\}$ y entero $t$ prefijados escribo
$$
 z=u x+v y+t-d M,\qquad d=\left\lfloor\frac{u x+v y+t-1}M\right\rfloor,
 \qquad B_c=1_{\{z\equiv a_c\bmod c\}},\qquad D(z)=\sum_c B_c.
$$
Usaré $u,v$ como extremos de exponentes solo al volver a (1). Con $E$ la media producto en las $kL$ celdas, $S_c=kL E B_c$, $S=\sum S_c$, $N=S/(kL)$, la ley 0 toma una celda uniforme y un primo independiente de ley $w_c=S_c/S$. La ley 1 es uniforme en las $S$ ternas acertadas. En ambas la marginal del primo es $w$. El código $g:C\to[J]$ se prepara sin conocer los sitios de la muestra. Para una decisión $0\le F_{g(c)}(y)\le1$,
$$
 N(\mathbb E_1 F-\mathbb E_0 F)
       =\sum_c E\!\left[F_{g(c)}(y)(B_c-E B_c)\right].
$$
El máximo de la diferencia absoluta es la distancia de variación total, es decir, la mitad de la norma uno. Con mezcla equiprobable, la ventaja de clasificación sobre $1/2$ es **la mitad** de esa distancia. Las monedas independientes se pueden fijar antes de optimizar. Las cotas son uniformes en las clases, signos, traslación y decisiones admitidas, con dependencia en los extremos fijos y las cotas sobre las masas y los pesos de muestreo.

**(2)–(3).** Sea $h=\sum_c\omega_c(1_{X_c}-1/c)$ en $I$, con $|\omega_c|\le1$. En la transformada normalizada del grupo módulo $M$, el carácter constante de cada clase módulo $c$ se ha cancelado antes de restringirla a $I$. En $(P,2P]$ los demás caracteres $j/c$ son distintos con separación circular $\ge1/(4P^2)$. Al ordenar a ambos lados de $\xi/M$ y sumar las cotas geométricas, cada bloque cuesta $O(1/P+P\mathcal L/M)$ en $\widehat h(\xi)$. Las dos series diádicas dan $\|\widehat h\|_\infty\ll\mathcal L/K$, incluso en cero.

La onda en un intervalo de índices $l$ cuesta, dividiendo por $k$,
$\min(1,p/(M\|p\xi/M\|))=W_p(\xi)$, con valor uno en resonancia. En nivel diádico $H$ se cubre por arcos de radio $H/M$ alrededor de los múltiplos de $1/p$, con peso $O(1/H)$ hasta alcanzar $M/p$. Cada arco contiene $O(H)$ puntos. Por coprimalidad, las diferencias de centros de $p,q$ forman una malla trasladada de paso $1/(pq)$, aun desplazando la segunda familia. Para niveles $H,H'$ hay $O(1+pq(H+H')/M)$ parejas relevantes con $O(\min(H,H'))$ puntos cada una. Tras dividir por $HH'$ se paga $O(1/\max(H,H')+pq/M)$. Esto da las dos sumas de (3), sin pedir que $p$ o $q$ sean unidades módulo $M$.

Por inversión y alineación de las fases $\omega_c$ para cada rectángulo de índices $V$,
$$
 \sum_c |E1_V(B_c-1/c)|\ll R\mathcal L^3/K=\rho .
$$
En particular $N=s+O(\rho)$ está separado de cero y $\sum|w_c-1/(cs)|\ll\rho$. Los errores se refieren a la media en **todas** las celdas.

**(4)–(5).** En el cuadrado de la media en $x$ aparece
$\sum_{\xi,\zeta} W_p(\xi)W_p(\zeta)W_q(\xi-\zeta)$.
La suma interior es $O(R\mathcal L^2)$ y la restante $O(p\mathcal L)$. Multiplicando por $\|\widehat h\|_\infty^2$ queda $O(M^{5b-3}\mathcal L^5)$. Con $\omega_c=1$, la densidad marginal de $y$ en la ley 1 es $(s+E_xh(z))/N$. Por Cauchy difiere de uno en norma uno por $o(1)$ uniformemente, y vale lo mismo para $x$ invirtiendo los visitantes. Ninguna de estas dos afirmaciones es una aproximación de la ley conjunta.

Fijado $y$, hay a lo sumo dos valores de $d$ al variar $x$. Por cada uno, $x$ queda fijado módulo $pc>M$. Así $S_c\le2L$ y por simetría $S_c\le2k$. Si $w'_c=1/(cs)$,
$$
 k\sum w_c^2\le k\max w'_c+k\max w_c\sum|w_c-w'_c|
            \ll M^{1-2a}+\rho.
$$

## 3. La cota superior para cualquier código

**(6) con los dos órdenes.** Para $C_0$ contenido en $P<c\le2P$ pongo $\theta_c=q\bar p/c\bmod1$ con $p\bar p\equiv1\bmod c$, $H_0=P/k$. Levanto a un mismo intervalo real de longitud $1/(HL)$ los $\theta_c$ de un arco, $H\ge H_0$. Para cada levantamiento $\theta$,
$$
 t_c=p\theta-q/c\in\mathbb Z,\qquad t_c c\equiv-q\pmod p .
$$
El recorrido de $t_c$ tiene longitud a lo sumo $p/(HL)+q/(2P)\ll q/P$ porque $pk\asymp qL\asymp M$. Cada entero posible determina una clase de $c$ módulo $p$. Vale por tanto la multiplicidad
$$
 O(V_P),\qquad V_P=(1+q/P)(1+P/p).
$$
Si $p<c<q$ se reduce a $O(q/p)$. Los unos importan en (25). Levantar el arco también cubre los que cruzan el cero.

**(7)–(8).** Sean $H$ entero con $H_0\le H\le4M$, $\mathcal H\subset\{1,\ldots,H\}$, $|f(m)|\le1$ para $0\le m<L$. Para $A(\theta)=L^{-1}\sum_{m<L}f(m)e(m\theta)$ con $e(t)=\exp(2\pi i t)$, escribo $\alpha=L^{-1}\sum |f(m)|^2\le1$. Con $\Phi_j(\theta)=j^{-1}|\sum_{i=0}^{j-1}e(i\theta)|^2$, el núcleo $2\Phi_{2L}-\Phi_L$ tiene coeficiente uno para $|j|<L$. Tomar módulos tras reproducir $A$ da la mayorante
$V=|A|*(2\Phi_{2L}+\Phi_L)$ de grado menor que $2L$, norma dos $\le3\sqrt{\alpha/L}$ y media a lo sumo esa misma cantidad. Centro cada dilatación antes de sumarlas. La suma $G$ tiene media cero, y para $d\ne0$
$$
 \widehat G(d)=\sum_{h\in\mathcal H,\ h\mid d}\widehat V(d/h).
$$
La multiplicidad en Cauchy es a lo sumo $\tau(|d|)\ll_\eta M^\eta$ porque $|d|\le2HL\le8M^2$. Basta acotar cada factor $m+1$ del número de divisores por $\ell^{m\eta/3}$ para primos $\ell\ge2^{3/\eta}$, pagando una constante por cada primo menor. Tras sumar sobre $d$ cada $h$ aporta a lo sumo $\|V\|_2^2$. Resulta $\|G\|_2^2\ll_\eta M^\eta H\alpha/L$. Sin centrar, la frecuencia cero aportaría $|\mathcal H|^2|\widehat V(0)|^2$.

En cada arco de longitud $1/(HL)$ centrado en una muestra, el valor de $|G|^2$ en el centro se acota por la media más la integral de $2|GG'|$. Los arcos tienen multiplicidad $O(V_P)$ por la cuenta anterior. Como $\|G'\|_2\le4\pi HL\|G\|_2$, al sumar se obtiene
$$
 \sum_{c\in C_0}\left(\sum_{h\in\mathcal H}|A(\pm h\theta_c)|
                       -3H\sqrt{\alpha/L}\right)_+^2
       \ll_\eta M^\eta V_P H^2\alpha.
$$
El signo es común dentro de cada aplicación. Se puede usar $\alpha=1$ como cota en (7), y recuperar el valor real de $\alpha$ para las listas.

**(9)–(12).** En un rectángulo con $d$ constante la condición se escribe
$$
 l+uvq\bar p\,m\equiv u\bar p(a_c-u x_0-v y_0-t+d M)\pmod c .
$$
La frecuencia cero vale $1/c$. En $0<|h|\le c/2$ la media en el primer intervalo tiene módulo $\le\min(1,c/(2k|h|))\le\min(1,H_0/|h|)$. La segunda media es $A(uv h\theta_c)$ con $f$ cortada en el segundo intervalo. Para usar un mismo conjunto de índices en todos los primos amplío por módulos hasta $H=2^z\lceil H_0\rceil\ge P$ por primera vez. Cada bloque tiene peso $O(H_0/H)$, incluido el primero porque $H_0\to\infty$.

Para los $J$ receptores resto el mismo umbral $3H/\sqrt L$ antes del máximo. Lo pago **una vez por primo**. El cuadrado del exceso máximo es a lo sumo la suma de los cuadrados de los excesos. Tras Cauchy sobre $\le2P$ primos, con el factor $1/c$ y el peso del bloque, el coste es
$$
 O_\eta\left(H_0/\sqrt L+M^{\eta/2} H_0\sqrt{J V_P/P}\right).
$$
Bajo $p<c<q$ los órdenes sin la pérdida arbitraria son $\le O(M^{(5b-3)/2})$ y $O(\sqrt{JpqP/M^2})$. Ambos signos y las bandas de frecuencia solo cuestan un logaritmo, absorbible en (10).

Al partir cada eje en $B$ intervalos casi iguales, con $B$ fijo, los rectángulos que atraviesan una frontera tienen área relativa $O(1/B)+o(1)$. Para cada $x$ la banda de anchura $O(M/B+p+q)$ junto a cada frontera contiene $O(L/B+1)$ segundos sitios pues $p<q$. Hay un número acotado de fronteras incluso para $t$ arbitrario. Por (2) y la mayorante $B_c+1/c$, los rectángulos afectados cuestan $O(1/B+B^2\rho)+o(1)$. Si $C_-$ es cualquier parte de $C$ con $Jpqc/M^2\le M^{-\delta}$ para un $\delta>0$ fijo como en (11), en el resto se toma $\eta<\min(3-5b,\delta)/2$ y se suman los bloques de primos. Primero pasa $M$ a infinito y luego $B$. Resulta (12),
$$
 \sup_{g,F}\sum_{c\in C_-}|E F_{g(c)}(y)(B_c-1/c)|=o(1),
$$
con coste adicional $O(\rho)$ al usar $E B_c$ en vez de $1/c$. La cota vale aunque un mensaje mezcle primos a ambos lados del umbral.

## 4. El código que alcanza el límite

**(13)–(16).** Tomo cualquier parte $C_+$ donde $Jpqc/M^2\ge M^\delta$ con margen fijo $\delta>0$. Fijo $N_0\ge10$ entero para el parámetro llamado $N$ en §4 del autor. Pongo $\gamma=N_0^{-3}$, $D_0=N_0^2$. Si $\|u'\theta_c\|\le2D_0/L$ como en (15) para $1\le u'\le2N_0P/k$, existe $|v'|\le4D_0P/L$ con $c\mid q u'-p v'$. Este entero es no nulo al ser $u'<p$ eventualmente. Su módulo es $O_{N_0}(M^2)$, luego tiene $O_{N_0}(1)$ divisores primos mayores que $M^a$. Como $P/k,P/L\to\infty$, se eliminan $O_{N_0}(P^2/(kL))$ primos por bloque, con masa recíproca total $O_{N_0}(M^{3b-2}\mathcal L)=o(1)$. Por (2) también su masa $w$ tiende a cero.

Para $H_c=\lfloor\gamma c/k\rfloor$, las $H_c+1$ partes fraccionarias de $hM\bar p/c$ con $0\le h\le H_c$ dan al menos
$((H_c+1)^2\gamma-(H_c+1))/2$ parejas en un mismo intervalo de la partición de paso $\gamma$. Cada diferencia positiva se usa a lo sumo $H_c+1$ veces. Por ello hay $\gg_{N_0} c/k$ índices en $\mathcal A_c=\{1\le h\le H_c:\|hM\bar p/c\|\le\gamma\}$. Esto es uniforme para $N_0$ fijo.

El recorrido de la suma entera en todo el rectángulo tiene amplitud menor que $2M$. Con $d_0$ la corrección mínima se da $d-d_0\in\{0,1,2\}$. Con $\phi_{c,h}=hu\bar p(a_c-u x_0-v y_0-t+d_0M)/c$, de la congruencia anterior se obtiene exactamente
$$
 uv h\theta_c\,m-\phi_{c,h}
       \equiv -h l/c+u(d-d_0)hM\bar p/c\pmod1 .
$$
En (16) se pagan hasta $\gamma$ por el índice y hasta $2\gamma$ por el cambio de representante. El uso de un único $d_0$ hace que la fase sea previa a los dos sitios.

**Qué exige el control de vueltas de (16).** La frase de §4.1 sobre la necesidad de la condición se debe leer como necesidad de controlar el cambio de vuelta en este argumento. Para un índice concreto basta
$$
 h(k-1)/c+2\|h M\bar p/c\|\le3\gamma .
$$
Puede cumplirse aunque el segundo término sea mayor que $2\gamma$. El [control independiente](control.py) usa
$$
 p=45000000079,\quad c=49000000001,\quad q=51234567893,\quad
 P=3\cdot10^{10},\quad N_0=10,\quad h=1.
$$
Los tres primos están entre $M^{.58}$ y $M^{.599}$, $\bar p=8106900157$ y $L=19518073$. En los tres tamaños siguientes no ocurre (15). El menor valor de $c\|u'\theta_c\|$ en su rango es $1264473$. Se toman $x_0=y_0=1$, $t=\lfloor M/2\rfloor$, $a_c\equiv u+v+t-d_0M\bmod c$, con lo que $\phi_{c,1}=0$. Hay contactos en cada una de las tres vueltas para los cuatro pares de signos.

| $M$ | $k$ | $M\bar p\bmod c$ | Contactos de los 12 ensayados con error redondeado $\le5\gamma$ |
|---|---:|---:|---:|
| 999999989698608163 | 22222222 | 34300000 | 12 |
| 999999991229008163 | 22222222 | 53900000 | 12 |
| 999999998498408163 | 22222223 | 147000000 | 8 |

En la segunda fila $53900000/c>\gamma$, pero $(k-1+2\cdot53900000)/c<3\gamma$ controla **todos** los contactos. En la tercera, con signos positivos, $l=21573754$, $m=14646426$, $d-d_0=2$, se obtiene error $272426246/c>3\gamma$. El error redondeado es $102334024/19518073000>5\gamma$. Se ha mantenido la separación de frecuencias. Por eso eliminar sin reemplazo el control de vueltas tampoco sirve. La selección suficiente del autor permanece válida.

**(17)–(18) y (14).** Al redondear a la malla de orden $T=\lceil L/\gamma\rceil$ se paga $\le\gamma/(2L)$ por frecuencia. Dos redondeos iguales violarían la exclusión de (15) para la diferencia de índices. Para $1\le d'<N_0$, $d'h\le2N_0P/k$ y el error del múltiplo es $\le N_0\gamma/(2L)$, de donde $\|d'\beta\|\ge D_0/L$. Los $N_0^3$ valores de fase cuestan un factor constante. Si $C_+$ es no vacío, (13) fuerza $J\ge M^{2-3b+\delta}$. La lista común de $\lfloor(J-1)/N_0^3\rfloor$ sorteos uniformes tiene para cada primo conservado probabilidad de fallo $\le\exp(-c_{N_0}Jc/(kL))$. Por (13) el exponente en valor absoluto es $\gg_{N_0} M^\delta$, suficiente para todos los primos simultáneamente. Se fija una lista y se reserva el rechazo para el resto. Si $C_+$ es vacío basta rechazar.

En la ley 1 el error al evaluar la frecuencia y fase redondeadas es $\le3\gamma+(L-1)/(2T)+\gamma/2\le5\gamma$. El receptor usa como probabilidad $|N_0^{-1}\sum_{j=0}^{N_0-1}e(j(\beta m-\psi))|^2$, donde $\psi$ es la fase redondeada. Esto da aceptación $\ge1-O(N_0\gamma)$. En la ley 0, condicionado en el primo independiente, la diagonal vale $1/N_0$ y el resto cuesta $\le1/(2D_0)$ por la suma geométrica y (17). Tomando primero $M\to\infty$ y luego $N_0\to\infty$, la diferencia se acerca a $\sum_{c\in C_+}w_c$ como en (14). Una sucesión de códigos se puede fijar por diagonalización lenta.

**(1).** Ahora $a<i$, $j<b$, $p=M^{i+o(1)}$, $q=M^{j+o(1)}$, $J=M^{\lambda+o(1)}$, $1/2<i<u<v<j<3/5$, $C=(M^u,M^v]\cap\mathbb P$. Sea $d'=2-i-j-\lambda$. Para $\log_M c<d'-2\delta$ se aplica (11), y para $\log_M c>d'+2\delta$ se aplica (13). La contribución máxima de una parte restante es su propia masa $w$, por igualdad de marginales. Según (2) esa masa se calcula con recíprocos salvo error $O(\rho)$.

Para B-336 (3) se empieza por deducir $\sum_{\ell\le x}\log\ell=O(x)$ sobre primos mediante los binomiales centrales, lo que da $\pi(x)\ll x/\log x$. En $\log(\lfloor x\rfloor!)$ los pisos de las primeras potencias cuestan $O(x)$ y las superiores $O(x\sum_{d\ge2}\log d/(d(d-1)))=O(x)$. Dividiendo por $x$ queda $\sum_{\ell\le x}\log(\ell)/\ell=\log x+O(1)$. La suma parcial contra $1/\log x$ da masa $\log(\beta/\alpha)+O_\alpha(1/\log M)$ para $(M^\alpha,M^\beta]$ con $0<\alpha\le\beta\le1$. Haciendo $\delta\downarrow0$ resulta
$$
 \frac{\log(v/d)}{\log(v/u)},\qquad d=\min(v,\max(u,d')) .
$$
El límite vale cero en $\lambda=2-i-j-v$ y uno en $\lambda=2-i-j-u$. Es un umbral de cardinalidad de mensajes, sin afirmación sobre entropía mínima o longitud media.

## 5. Tabla aleatoria y dos mensajes

Las clases y los parámetros se fijan antes de sortear independientemente cada $g(c)$ uniforme en $[J]$. El emisor conoce la tabla y puede elegir $f:X_p\to[r]$ después de verla. No recibe el **valor** $g(c)$ de la muestra. El receptor ve $f(x),y,g(c)$. Se puede suponer $r\le k$. No se exige ordenar $p,c,q$. Sean $A_{r,J}(g)$ la mayor ventaja sobre esos emisores y receptores y $A_{r,1}$ la mayor ventaja ocultando el grupo.

**(19), (21) y (22).** Fijado $f$, para cada $(m,y)$ cuento $n_c$ primeras entradas de mensaje $m$ que aciertan con $c$ y escribo $n=\sum n_c$ en esta cuenta local. Como $n_c\le2$, la varianza de $\sum_c n_c(1_{g(c)=h}-1/J)$ es $\le2n/J$. En la ley 1 la distancia $T_f$ a sustituir el grupo por uno uniforme independiente tiene media
$$
 \le \frac{J}{2S}\sqrt{2/J}\sum_{m,y}\sqrt n
 \le\sqrt{\frac{rLJ}{2S}}.
$$
Este paso ya optimiza la prueba final para cada tabla. Cambiar $g(c)$ mueve masa a lo sumo $w_c$, luego altera $T_f$ a lo sumo en esa cantidad. Al revelar la tabla por coordenadas, cada diferencia de medias condicionales tiene media condicional cero y recorrido de longitud $\le w_c$. La segunda derivada del logaritmo de su generatriz exponencial es la varianza inclinada, $\le w_c^2/4$ por el mismo soporte. Integrando dos veces, iterando la esperanza condicional y optimizando el parámetro exponencial se obtiene (22).

Para $t=M^{-\xi}$, $0<2\xi<\min(2a-1,2-3b)$, (5) asegura $t^2/\sum w_c^2\gg k M^{\min(2a-1,2-3b)-2\xi}/\mathcal L^3$. Esto domina $k\log r$. La unión sobre $r^k$ funciones permite tomar el máximo **después** del sorteo de la tabla. En la ley 0 la distancia al uniforme independiente tiene media $\le\sqrt{J\sum w_c^2}/2=o(1)$ si $J\le k$, por (5) y varianza. Markov y la desigualdad triangular dan (19), pues al uniformar en las dos leyes solo queda la ventaja sin grupo. Para $J>k$ la cota superior es trivial y la inferior siempre se obtiene ignorando el grupo. Con probabilidad tendente a uno,
$$
 0\le A_{r,J}(g)-A_{r,1}\ll\sqrt{rJ/k}+o(1).
$$

**(20), (23) y (24).** Fijo $f$ equilibrada con fibras de tamaño $\le d_1=\lceil k/r\rceil$. Una aparición de $c$ en la lista de posibles primos de $(m,y)$ cobra a lo sumo $d_1$ celdas por testigo. Esto da (23), tanto la media $\le d_1S/(kL)$ como la probabilidad por primo $\le d_1 S_c/(kL)$. Para $r=o(k)$ y $rJ/k\ge\lambda_0>0$, $J_0=\min(J,d_1)\asymp_{\lambda_0}k/r\to\infty$. Al colapsar los $J$ símbolos en $J_0$ partes equilibradas, cada símbolo nuevo tiene probabilidad $\pi_h\le2/J_0$. Con una lista de tamaño $T$, la probabilidad de rechazo de un símbolo independiente de ley $\pi$ promediada en la tabla es $\sum_h\pi_h(1-\pi_h)^T$. Jensen da $\mathbb E B\ge(1-2/J_0)^{\mathbb E_0 T}\gg_{\lambda_0}1$.

Cambiar una entrada altera ese rechazo medio en la ley 0, aún con símbolo independiente de ley $\pi$, a lo sumo en $4\mathbb P_0(c\text{ en la lista})/J_0\ll_{\lambda_0} w_c$. Se aplica (22). Restituir la distribución real del símbolo cuesta en media $\le\sqrt{J_0\sum w_c^2}/2=o(1)$. En la ley 1 la lista acierta seguro. Se obtiene $A_{r,J}(g)\ge\eta_0>0$ con probabilidad tendente a uno. Para $rJ/k\to\infty$ sin colapsar, la media de los falsos positivos es $\ll(k/r)\sum w_c^2+k/(rJ)=o(1)$. El primer término es la coincidencia del primo ficticio con uno de la lista, el segundo las colisiones entre primos distintos. Markov da $A_{r,J}(g)\to1$ en probabilidad.

Por tanto $rJ\asymp k$ describe el umbral de la distinción si $A_{r,1}=o(1)$, en particular para $r=1$ por (4). Para $r>1$ con ventaja previa grande, (20) no garantiza una ganancia fija sobre ella.

**Contraste exacto del orden de elección.** En $M=64$, $X_p=1+13l$, $X_q=2+23m$, $z=x-y+2\bmod M$, se toman los primos $11,17,19,29$ pasando por 7. Las siete ternas tienen masas por primo proporcionales a $2,2,2,1$. Para $r=2$, $J=4$, se enumeran las 32 funciones y las 256 tablas. Si $V(f,g)$ es la ventaja óptima del receptor,
$$
 A_{2,1}=23/35,\qquad
 \max_f\mathbb E_g V(f,g)=4799/6720
       <\mathbb E_g\max_f V(f,g)=51/70.
$$
El máximo con $y$ y solo el mensaje del primo es $4/7$. Lo recuperé en ambos órdenes, optimizando la prueba tras la tabla y eligiendo primero las cuatro máscaras de $y$ para optimizar luego por primo. Este ejemplo finito comprueba el procedimiento de optimización. No necesita la estrecha banda de exponentes asintótica.

## 6. Listas sin mensaje del acierto

### 6.1. La ley 0 y la inversión de los visitantes

En (25) $g$ puede depender de ambos primos, de los datos y de los signos y traslación. Fijada una lista $\mathcal B(y)$ sin ver $x$, sean $F_j(y)=1_{j\in\mathcal B(y)}$, $\alpha_j=E_yF_j$. Tenemos $\sum_j\alpha_j\le D_*$ y $\mu=\sum_c\alpha_{g(c)}/c$. El suceso $\mathcal E$ de que exista algún acierto propuesto tiene indicadora a lo sumo $\sum_c B_cF_{g(c)}(y)$. Por positividad se puede extender cada congruencia a todas las celdas para $d=d_0,d_0+1,d_0+2$. Se paga a lo sumo $3\mu$ de términos constantes. No se pierde nada en rectángulos de frontera ni se precisa distinguir las celdas contadas varias veces en la mayorante.

En la parte no constante de cada bloque usamos la versión de (7) de §3 de esta lectura con $\alpha=\alpha_j$. Los umbrales se suman con el grupo real de cada primo y satisfacen
$$
 \sum_c\sqrt{\alpha_{g(c)}}/c\le\sqrt{s\mu}.
$$
Para los excesos se suman los cuadrados en los grupos, con coste $\sum_j\alpha_j$ en lugar de su número. Tras pagar $O(H_0/H)$ y $1/c$ se obtienen respectivamente
$$
 O\big((H_0/\sqrt L)\sqrt{s\mu}\big),\qquad
 O_\eta\big(M^{\eta/2}\sqrt{D_* H_0^2 V_P/P}\big).
$$
Sin ordenar los primos,
$$
 H_0^2 V_P/P=\frac{(P+q)(p+P)}{p k^2}
       \ll \frac{p(P+q)(p+P)}{M^2}\ll M^{3b-2}.
$$
Al invertir las entradas se cambian $p,q$, $k,L$ y los signos respectivos, y se usa ahora $\bar q\bmod c$ en la fase. La cota correspondiente es $\ll q(P+p)(q+P)/M^2$ y el primer coste sigue siendo $\ll M^{(5b-3)/2}\sqrt\mu$. Absorbiendo los logaritmos, esto demuestra (25) para las dos orientaciones,
$$
 \mathbb P_0(\mathcal E)\ll_\eta
 \mu+M^\eta\left(M^{(5b-3)/2}\sqrt\mu+M^{(3b-2)/2}\sqrt{D_*}\right).
$$ Reutilizar $q/p$ en la orientación $q\ll p$ perdería incluso la garantía de contar una muestra aislada.

### 6.2. Premisa de segundo momento

Para (26) y las colas de (30) comprobé [B-352 §5](../../packets/sumas_en_fila/informe.md) con $Q=M^b$. Explico la parte que da el ahorro, pues el cálculo directo de parejas solo acotaría el segundo momento por $O(R)$.

* En un bloque no vacío $(P,2P]$ de $s'$ primos, con $M^a/2\le P\le M^b$ y por ello $M<P^2$ eventualmente, sea $k'=\lceil M/P\rceil$ y $x_i$ el grado del bloque. En cada visita de una clase se eligen $\min(x_i-1,2k')$ etiquetas de otras clases. La misma etiqueta no reaparece en esa clase porque $P^2>M$. Sea $m_p$ su número de marcas. Para $U\ge300\sqrt{s'k'}$ con $U<s'$ se tiene $s'>90000k'$. Pongo $\ell=\lfloor64s'k'/U\rfloor$, con $64k'\le\ell\le\min(\sqrt{s'k'},64U/90000)$. Si $U\ge s'$ la cola está vacía.
* Para cada $m_p>U$ se toman las $k'$ copias $(p,z_p+jp)$, $0\le j<k'$, donde $z_p$ es el primer sitio positivo. Están acotadas por $P^5$ en ambas coordenadas. Cada marca de primo $r$ impone una de $2k'-1$ rectas $Y+\tau X\equiv a_r\bmod r$. En las evaluaciones de monomios de grado $\le\ell$, un menor cuadrado no nulo de orden $J'=\binom{\ell+2}2$ tendría logaritmo en base $P$ dividido por $J'$ a lo sumo $5\ell+4$. Con $v_r$ filas marcadas por $r$, el defecto de rango módulo $r$ es al menos $v_r-(2k'-1)(\ell+1)$, por la restricción a rectas. Cada unidad de defecto aporta un factor $r$ al determinante al restar combinaciones enteras de una base modular. Sumando en $r$, el mismo logaritmo dividido por $J'$ sería $>U-4s'k'/(\ell+2)>15U/16$, imposible. Hay una relación racional no nula $G$ de grado $\le\ell$.
* Para $h=\lceil k'/2\rceil$ y $TG(X,Y)=G(X,Y+X)$, las $k'-h+1$ copias iniciales anulan $T^jG$ para $0\le j<h$. Sea $H$ el máximo común divisor de esos polinomios. Fuera de $H=0$ los cocientes se anulan todos. Si el primero es constante no hay tales puntos. En otro caso una combinación racional de los cocientes es coprima con el primero, evitando los subespacios propios de divisibilidad por cada factor irreducible. Hay a lo sumo $\ell^2$ puntos por B-253 §4 y B-241 §3.1. En efecto una cizalla separa las abscisas y hace constantes no nulos los coeficientes superiores en $Y$. Para grados $a',b'$ el resultante no nulo tiene grado en $X$ a lo sumo $2a'b'+\binom{a'}2+\binom{b'}2-\binom{a'+b'}2=a'b'$ por las columnas de Sylvester. Cada abscisa común lo anula. Un primo perdido consume $k'-h+1$ puntos distintos, lo que deja $\le2\ell^2/k'$ primos perdidos y $\le\ell$ adicionales por factores verticales.
* Los factores irreducibles dependientes de $Y$ se agrupan en órbitas de $T$ módulo escala. Son libres por los dos coeficientes superiores en $Y$. Si $T^i g$ divide a $H$, entonces $T^{i-j}g$ divide a $G$ para $0\le j<h$. Conservo en cada órbita la clase menos numerosa de índices módulo $h$ de los factores de $G$. El producto tiene grado $d\le\ell/h$. Una copia inicial que anulaba $T^ig$ se traslada entre cero y $h-1$ pasos para anular un factor retenido. Basta una copia por primo superviviente, todavía de índice $<k'$.
* Si hay supervivientes, $1\le d\le 2\ell/k'$. En $J''=\binom{2d+2}2$ monomios de grado $\le2d$ el rango $m$ de la evaluación satisface $m/(J''-m)\le3d/(d+2)<3$ por los múltiplos de la relación. Hay una relación entera no nula de altura $\le P^{48d}$, pues para coeficientes de cero a $B=\lfloor P^{48d}\rfloor$ las $m$ filas independientes permiten a lo sumo $((B+1)P^{16d})^m<(B+1)^{J''}$ listas de valores. Se usó $3J''\le P^6$ y altura de monomios $\le P^{10d}$. Se restan dos elecciones.
* La parte homogénea superior de esa relación evaluada en $(1,-\tau)$ es un polinomio no nulo con valores de módulo $\le P^{52d}$. Sus $\le2d$ ceros enteros y los $\le52d$ primos divisores $>P$ por dirección restante cuestan en total $\le108dk'\le216\ell<U/2$ marcas por fila. Para cada otra pareja $(r,\tau)$ quedan $\le2d$ raíces módulo $r$ al sustituir $Y=a_r-\tau X$. Los primos del bloque son distintos módulo $r$ por $P<r$, y hay una copia por primo. Se gastan $\le4s'k'd\le8s'\ell$ marcas en total. La cola de filas altas es $\le2\ell^2/k'+\ell+16s'\ell/U\ll (s')^2k'/U^2$. Integrando con la cota trivial de $s'$ por debajo del umbral queda $\sum_p m_p\ll s'\sqrt{s'k'}$.

En cada bloque no vacío marco $H'=\{x_i>2\sqrt{s'}\}$ y $A'=\sum_{i\in H'}x_i$. Cauchy sobre las visitas de cada primo a $H'$ da $(A')^2/s'\le A'+|H'|^2\le A'+(A')^2/(4s')$, pues dos puntos distintos comparten a lo sumo un primo. Así $A'\le4s'/3$. Retiro **solo las incidencias del bloque** en esos sitios. Como $s'\ll P/\mathcal L$ y $s'\le(k')^2$ eventualmente, el grado restante $x_i^0$ satisface
$$
 E_I[(x^0)^2]\le M^{-1}\sum_i x_i+M^{-1}\sum_p m_p
      \ll \mathcal L^{-1}+P/(\sqrt M\,\mathcal L^{3/2}).
$$
La suma de las normas dos da $O(\sqrt{\mathcal L}+R^{1/4}/\mathcal L^{3/4})$, donde la segunda cantidad absorbe la primera. Sumando las retiradas y las cotas puntuales del resto se obtiene la descomposición común $D=D^0+D^1$ en funciones no negativas con
$$
 E_I D^1\ll(K\mathcal L)^{-1},\qquad
 E_I[(D^0)^2]\ll\sqrt R/\mathcal L^{3/2},\qquad
 \|D^0\|_\infty\ll M^{b/2}.
$$
Aquí $E_I$ es la media en los $M$ sitios. Esta es la entrada de B-352 (16). No se invoca su estimación de rango con una señal dependiente del segundo visitante.

### 6.3. Restitución, normalización y grupos

Para (26) y (27) se eligen $p,q$ en dos familias disjuntas entre sí y de $C$ con probabilidades producto $\alpha_p\beta_q$, $\alpha_p\ll1/p$, $\beta_q\ll1/q$. La familia $C$ y sus clases permanecen comunes en la fila. Los signos y la traslación pueden cambiar por pareja, igual que el código y la lista.

Para $\xi\ne0$, la media en $p$ de $|E_x e(\xi x/M)|$ es $\ll\mathcal L/K$ al alinear las fases de §2 con pesos de módulo $\alpha_p M/k\ll1$. La constante sustraída no contribuye en esta frecuencia. El segundo visitante aporta la misma cota, y los signos preservan los módulos. La independencia y $\sum|\widehat f|\le\sqrt M\|f\|_{2,I}$ dan (27) para $f$ común,
$$
 \sum_{p,q}\alpha_p\beta_q |E f(z)-E_I f|
       \ll \sqrt M\,\mathcal L^2 K^{-2}\|f\|_{2,I}.
$$
Aplicado a $f=(D^0)^2$ de norma dos $\ll M^{b-1/4}$, el error es
$$
 O(M^{3b-7/4}\mathcal L^2)=o(\sqrt R/\mathcal L^{3/2})
$$
pues $2b<5/4$. Cada $z$ procede de a lo sumo dos celdas. La suma entera compatible tiene a lo sumo dos valores y para cada uno la diferencia en la primera entrada sería múltiplo de $pq>M$. Luego $E D^1(z)\le2M E_I D^1/(kL)\ll R/(K\mathcal L)=o(1)$ por pareja.

El normalizador $N$ de §2 depende de la pareja y está acotado inferiormente. Restituyo $D^1$ y uso Cauchy sobre la ley 0, promediando también las etiquetas,
$$
 \overline{\mathbb P}_1(\mathcal E)
   \ll \left(\overline{\mathbb P}_0(\mathcal E)
        \,\overline{\mathbb E}_0[(D^0(z))^2]\right)^{1/2}
        +O(R/(K\mathcal L)).
$$
Esto prueba (26) con el momento anterior. En particular se conserva la ley con todos los aciertos.

En (28) se supone masa recíproca $\le M^{3b-2+o(1)}$ para cada grupo que se permita proponer y $D_*\le M^{3-5b-\zeta}$ para $\zeta>0$ fijo. Así $\mu\le M^{1-2b-\zeta+o(1)}$. Multiplicando los tres costes de (25) por $\sqrt R$, sus exponentes sin las pérdidas arbitrarias son
$$
 1/2-b-\zeta,\qquad(5b-3-\zeta)/2,\qquad-\zeta/2 .
$$
Todos son negativos. Así (26) implica $\overline{\mathbb P}_1(\mathcal E)=o(1)$ para $\eta$ suficientemente pequeño en (25). Para el código de §4, una frecuencia redondeada impone para cada $h\le 2H_0$ hasta $h$ arcos de longitud $\le2\gamma/(hL)$. Se cubren con $O(h+\lceil H_0\rceil)$ arcos de longitud $1/(\lceil H_0\rceil L)$. La cota de §3 da $O(V_P H_0^2)$ primos en total por bloque, con masa $\ll V_P H_0^2/P\ll M^{3b-2}$. Se suman $O(\mathcal L)$ bloques. No se cuenta el símbolo de rechazo. La fase indicada en el mensaje solo puede reducir la masa.

## 7. Las cuatro franjas del #688

**(29).** En $[1,n]$ tomo una clase por primo de cada banda. En exponentes de $n$ las bandas completas son
$$
 P_*:(.36790,.36792],\quad A:(.36793,.36795],\quad
 C:(.36800,.36808],\quad B:(.36814,.36820].
$$
El primer extremo supera $1/e$ por la serie de $e$. Los primos $p_0,p,q$ se sortean independientemente en $P_*,A,B$ con pesos proporcionales a sus recíprocos. Las masas están separadas de cero por B-336 (3). Si $z_0$ es el primer sitio positivo de $p_0$, entonces
$$
 M=1+\lfloor(n-z_0)/p_0\rfloor,\quad
 i\mapsto z_0+(i-1)p_0,\quad
 i\equiv1+(a_d-z_0)p_0^{-1}\pmod d
$$
para cada visitante $d$. Las clases de $C$ comunes en esta fila se mantienen al promediar en $p,q$. Sirven $a=.582$, $b=.583$ porque los márgenes de los extremos de §7.1 del autor son $239/5000000$ y $3783/12500000$. El umbral para $c=n^{t_3}$ sale de comparar $Jpqc$ con $M^2$, es decir, comparar el exponente de $J$ en base $n$ con $2-2t_0-t_1-t_2-t_3$ si los otros tres exponentes convergen.

Para todos los primos de las bandas, el exponente máximo que se necesita superar es $.16013$. Con $J=\lceil n^{.161}\rceil$ se obtiene (13) con margen fijo en toda $C$ y la ventaja óptima tiende a uno. Para $r=1$ y tabla aleatoria, $k\gg n^{.26413}$, por tanto (19) y (4) dan ventaja decreciente. Con una tabla común a todas las filas, los datos se fijan de antemano. Basta la esperanza de la ventaja media y Markov, sin pedir independencia entre filas.

**(30).** El código $g$ puede variar por terna, fijado antes de elegir los sitios, con masa recíproca $\le M^{3b-2+o(1)}$ por parte de destino y error uniforme. En cada entrada se permite proponer un destino por cada uno de **todos los primos de $C$ activos allí**, con regla propia de esa entrada. La regla puede usar las clases, $p_0,p,q$ y el sitio propio, sin el otro sitio. Si se usan las imágenes por $g$ se obtiene exactamente (30), con $C(i)$ la lista de primos de $C$ activos en el índice $i$,
$$
 \mathbb P_1\!\left(g(C(z))\cap(g(C(x))\cup g(C(y)))=\varnothing\right)=1-o(1),
$$
donde se promedian las tres etiquetas de entrada.

Fijado $p_0$, en la ley 0 la densidad de $x$ respecto de $E_I$ está acotada por una constante por $D_A$, pues cada $p$ aporta $\alpha_p M/k\ll1$ en su clase. Con $U=M^{.084}$ y la retirada de §6.2 ahora para $A$,
$$
 \mathbb P_0(D_C(x)>U\mid p_0)
  \ll E_I D_A^1+\big(E_I[(D_A^0)^2]\,\mathbb P_I(D_C>U)\big)^{1/2}
  \ll (K\mathcal L)^{-1}+(M^{.083}/U)^{1/2}.
$$
Se usó $E_I D_C=O(1)$. Para $y$ se usa $D_B$. Los dos sucesos son marginales y (4) los transfiere a la ley 1 al coste $o(1)$. Así se pueden acortar las dos listas a $\lfloor U\rfloor$, salvo probabilidad decreciente de modificar una de ellas. Como $.083<.084=3-5b-.001$, se aplica (28) a cada lista por separado, con inversión de visitantes en una de ellas. Una unión de sucesos y el promedio final en $p_0$ dan (30). No se está suponiendo que las dos listas sean independientes ni que la lista final de aciertos sea corta.

**(31)–(32).** La pérdida $w_*=E_n(D_{\rm tot}-1)_+$ se calcula en los $n$ sitios originales de las cuatro bandas. Supóngase $w_*\to0$. Para una familia $J$ uso $D_J^*$ en ese intervalo, $G_J=(D_J^*-1)_+$ y $s_J=\sum_J 1/d$. Las parejas de primos distintos dan $n/(d d')+O(1)$ por el resto chino. Hay $O(n^{.7364})$ pares y la diagonal retirada en los recíprocos cuesta $o(1)$. Además
$$
 D_J^*(D_J^*-1)-G_J^2=G_J,\qquad
 0\le D_I^*D_J^*-G_I G_J\le(D_{\rm tot}-1)_+\quad(I\cap J=\varnothing).
$$
Por ello $\|G_I/s_I-G_J/s_J\|_2=o(1)$ y las normas individuales son acotadas. En el producto de $P_*,A$ se reemplazan primero los grados por excesos al coste $\le w_* /(s_{P_*}s_A)$ y después los dos excesos normalizados, uno cada vez, por $G_C/s_C$ mediante Cauchy. Esto prueba (32), y vale igual con $B$. Solo se usa aquí el cálculo de grados de B-351 §5.1, sin precisar el recorte de aquel experimento.

En la ley 0 la densidad del sitio original de $x$ es $(1+o(1))D_{P_*}^*D_A^*/(s_{P_*}s_A)$, pues cada pareja tiene $n/(p_0 p)+O(1)$ sitios con error relativo uniforme. En $D_C^*\le T$, $G_C^2\le T G_C$ tiene media $\le T w_*$ para $T$ fijo. Por (32) diverge $|C(x)|$ en probabilidad. El mismo argumento con $B$ vale para $|C(y)|$. Se pasa a la ley 1 por (4).

Para $z$ en la ley 0 se aplica (27) a la indicadora común de la unión de $C$ en cada fila. Al promediar en $p_0$, la probabilidad es a lo sumo
$$
 \frac{1+o(1)}{s_{P_*}} E_n D_{P_*}^*1_{\{D_C^*>0\}}+o(1)
 \le (1+o(1))w_*/s_{P_*}+o(1).
$$
En la ley 1 el peso $D_C(z)$ vale cero fuera de la unión y es $\le T$ en los aciertos de grado $\le T$. Por (2) basta multiplicar la cota anterior por $O(T)$. Esto y la unión de los tres sucesos de grado pequeño prueban (31), es decir, $\min(|C(x)|,|C(y)|,|C(z)|)\to\infty$ en probabilidad bajo la ley 1. La divergencia en probabilidad no exige una tasa y es compatible con el tope de truncación usado para las entradas.

**Qué se gana y qué falta.** En B-342 y B-347 la etiqueta está en el propio cruce, mientras que en B-351 hay tres pesos de cruces en $[1,n]$ con recorte. Aquí se usan los índices de una fila con normalización por pareja y todos los aciertos de la suma. En B-352 §7.1 la lista de posibles $x$ dado $y,c$ tiene a lo sumo dos sitios. Con la etiqueta completa y un bit de signo de $x$ la correlación media sobre signos alcanza al menos $1/2$ en la ley 1 y a lo sumo $1/k$ en la ley 0. En (1) de B-354 se quita ese bit y se optimiza el código del primo. El anexo A de la lectura de B-352 requiere restricciones sobre la dependencia de los grupos en los visitantes. Su anexo B ya contiene el paso de Cauchy de (26) y las listas de sitios o primos individuales. El paso nuevo en (25) estima listas de **grupos** por masa y tamaño aun cambiando el código con ambos visitantes. No empleo los anexos como premisas.

Para excluir una sucesión con $w_*\to0$ bastaría que en toda sucesión así, incluso en una subsucesión de tamaños, se pudiera acertar con probabilidad separada de cero mediante una regla de (30). Al contradecir (30) quedaría una $\delta>0$ con $w_*\ge\delta$ para toda elección en todo tamaño suficientemente grande. Para cada $c_0$ fijo en $(e^{-1-\delta},1/e)$, las cuatro franjas están disponibles entre $n^{c_0}<p\le n$. Añadir las otras clases solo puede aumentar la pérdida. La proporción cubierta sería a lo sumo $\log(1/c_0)-\delta+o(1)<1$, incluidos los redondeos de coste $\pi(n)/n$. Por monotonía se obtendría $\limsup\varepsilon_n\le e^{-1-\delta}$ sin suponer alcanzado el supremo finito. **La predicción requerida sigue sin demostrarse.** El mensaje útil del §4 está calculado a partir del acierto, dato que el experimento sin comunicación no proporciona.

## 8. Reproducción y siguiente contraste

El [programa de autor](../../packets/etiqueta_de_suma/verificar.py) reproduce sus 360 controles de dilataciones, 115 contactos en tres vueltas y 12288 elecciones de los mensajes. Su prueba de fases usa $N_0=3$, como contraste aritmético. El [programa independiente](control.py), SHA-256 `97c9c9fe6bb4f17a15eefa2e56da627fe44ad8d2d9f565435d5a6743efb3e80c`, usa enteros y fracciones.

* Para 42 ejemplos se toma $A$ como el cuadrado del módulo de una suma, trasladado en frecuencia y normalizado. Se calcula $V$ por sus coeficientes y la energía centrada tanto por frecuencias resultantes como por parejas de dilataciones reducidas por su máximo común divisor. En 13 ejemplos añadir la frecuencia cero rebasa la cota finita basada en el máximo número de divisores de $\mathcal H$ de un entero de $1$ a $2HL$. Hay seis evaluaciones con exceso positivo. Se contrastan 672 arcos, con tres arcos múltiples al invertir los visitantes.
* En las 576 comparaciones con congruencias ampliadas se comprueban los caracteres de (9) como polinomios en una raíz de la unidad. Las 139 visitas verdaderas se distribuyen en $39,83,17$ por corrección y las ampliadas suman 360. La mutación suprime $d_0+2$. Para $M=64$, $p=13$, $q=23$, $c=11$, signos positivos y $t=-211$, los índices $(4,2)$ dan $x=53$, $y=48$ y suma entera $-110$. La corrección verdadera $-2$ da $18\equiv7\bmod11$. Las dos anteriores $-4,-3$ dan $146,82$ con restos $3,5$. La omisión pierde una celda real.
* Se comprueban (16)–(17) con $N_0=10$ en los ejemplos de §4 y las 8192 optimizaciones de §5, incluidas las variaciones de una coordenada, el rechazo para símbolos de probabilidades $1/2,1/4,1/4$ y la cuenta de falsos positivos.
* En $n=10^{12}$ se certifican las ocho partes enteras por potencias. Las cuatro bandas contienen respectivamente $3,2,6,5$ primos en el orden $P_*,A,C,B$. Las clases pasan por $502100604321$ salvo la del $26119$, desplazada en $25997\cdot26017$. Hay 176054 sitios múltiples y exceso total 176071. Por parejas de clases se contrasta el uso de Cauchy en (32). En las 30 ternas se recorren por congruencias las dos orientaciones de 65145668 celdas, con 15454 celdas activas y 15475 aciertos. Se agrupan los seis primos de $C$ por parejas consecutivas. Antes de normalizar, 55 ternas acertadas están en celdas donde **alguna** etiqueta del destino pertenece a la unión de las dos listas. Solo 51 cumplen la coincidencia para la etiqueta sorteada. Quedarse con la primera etiqueta de cada entrada da 14 y limitar a cuatro da 21. Esta diferencia finita ilustra el coste de truncación. Se comprueba también que normalizar globalmente cambiaría la probabilidad. Los dos últimos enteros de la salida son las partes enteras de $10^9$ veces las probabilidades en las leyes 0 y 1 con los pesos correspondientes.

En Python 3.12.14 ejecuté los diez programas de abajo en ambos modos y con ambas entradas. Para cada programa y entrada coincidió la salida estándar entre los modos, sin diagnósticos. Los códigos fueron 0 y 10. En la serie medida del lector, bajo un límite por proceso de 7 segundos y 2000000000 bytes de espacio de direcciones, los máximos observados fueron 1,52 segundos y 39184 KiB residentes. Para reproducir desde la raíz en Bash se puede ejecutar

~~~sh
for f in research/packets/{copias_filas,umbral_filas,union_escalas,sumas_conjuntas,pares_activos,filas_desiguales,sumas_en_fila,etiqueta_de_suma}/verificar.py research/reviews/{lectura_fila352,lectura_etiqueta354}/control.py
do
  for modo in '' -O
  do
    python3 $modo "$f" || exit 1
    salida=0
    python3 $modo "$f" --self-test || salida=$?
    test "$salida" -eq 10 || exit 1
  done
done
python3 tools/verification/packet_gate.py check --packet-dir research/packets/etiqueta_de_suma --require-receipt --strict-warnings
python3 tools/verification/packet_gate.py check --packet-dir research/reviews/lectura_etiqueta354 --allow-no-receipt --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

Salidas de B-354, primero autor y después lector.

~~~text
CONTROL_OK ('16013/100000', '26413/100000') (360, 71244, 1964536) (29, 115, (8, 67, 40)) (12288, 10124, 376)
VIOLATION: corrección de la vuelta 13001 2 5 1
CONTROL_OK (42, 13, 6, 224418519616) (672, 3, 3) (576, 139, 360, (39, 83, 17)) (12, 12, 8) (8192, '4/7', '23/35', '4799/6720', '51/70') (176054, 176071, 65145668, 15454, 15475, 55, 51, 14, 21, 782, 3586835)
VIOLATION: falta una vuelta 13 23 11 1 1 -211 [(4, 2)]
~~~

Ambos análisis de los paquetes dieron cero errores y cero avisos. Pasaron `git diff --check`, el cotejo adicional de espacios de los dos archivos nuevos y `python3 tools/check_public.py` con 3116 archivos, 522 módulos, 326 lemas y objetivos, 215 investigaciones y 5 reservas. Los cálculos finitos comprueban las identidades y los casos discriminantes indicados. No certifican los límites. Esta revisión es escrita y no ejecuta Lean ni modifica el estado.

**Primer paso siguiente.** Al combinar las dos entradas conviene descartar primero las propuestas que se reducen a un repertorio pequeño en una sola entrada. Con el mismo código y las mismas cotas de masa de (30), si por cada etiqueta propia y sitio propio solo se pudiesen producir $M^\sigma$ destinos al variar el mensaje de la otra entrada, con $\sigma<.002$ fijo, bastaría reunirlos antes de verla. En efecto, se puede escoger $\tau$ con $.083<\tau<.085-\sigma$, truncar a $M^\tau$ con la misma cota de cola y usar (28) con $\zeta=.085-\tau-\sigma>0$. Esta observación del lector queda separada del dictamen. Delimita el siguiente ensayo. Para una suma de dos índices de frecuencia calculados por separado, medir cuántos destinos distintos quedan al fijar una entrada y exigir una predicción de probabilidad positiva sin recibir la etiqueta real. Salir del repertorio anterior requerirá además una nueva cota para ese tipo de combinación antes de poder deducir una contradicción.
