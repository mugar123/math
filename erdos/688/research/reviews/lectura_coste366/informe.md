# B-366 · Revisión del coste logarítmico de los sitios más baratos

**Dictamen favorable como prueba escrita a los §§1–11 de [B-366](../../packets/cola_logaritmica/informe.md), incluidas (20a), (28), (29a)–(29c), (31)–(32) y (36)–(40), en sus dominios.** En el §9 preciso por qué reordenar una fila tampoco permite realizarla por congruencias. En el §10 un ejemplo de esta revisión muestra que el requisito de un extremo prefijado en (32) es importante. Los ensayos finitos son controles de la lectura. No se ha ejecutado Lean.

| Ámbito | Conclusión revisada |
|---|---|
| Una clase verdadera por primo | Para $0<t\le1/2$, $G_-(t)\ge t^2/4+t^3/12-t^5/32$. Las clases de §4 impiden superar $t^2/(e-1)$ hasta $9/40$ y $e^{\gamma_{\rm E}}t^2/(2(e-1))$ hasta $1/20$. |
| Ley de un sitio con (18) para todos los restos | El límite del coeficiente en $t^2$ es $1/4$. En el otro extremo se determina el término en $\sqrt\epsilon$ y se necesita una corrección de orden $\epsilon$. |
| Tablas de $M$ sitios con redondeos de las clases marcadas | Ambas construcciones permiten a lo sumo $50t^2/117$ en el límite superior para cada $0<t\le0{,}29$. Ninguna realiza todas las clases altas. El §10 conserva incluso el historial de aciertos bajos de cada fila alta genuina. |
| Coeficiente para clases verdaderas | $\lim_{t\downarrow0}G_-(t)/t^2=1/(2C_*)$, con $1\le C_*\le\kappa\le2$. Falta determinar $C_*$. Se toma primero el límite inferior en el tamaño. |

**Efecto sobre Erdős 688.** Queda verificado el criterio condicional (7). No se demuestra su premisa. Tampoco se llega a $t^2/(2\cdot1{,}16125)$ como cota inferior uniforme para clases verdaderas en el intervalo pequeño. La mejor cota general del proyecto sigue en $1/e$ y las dos preguntas permanecen abiertas. La alusión a B-367 al final del texto se trata aquí solo como una implicación condicional.

## 1. Fuente y comprobación inicial

Codex, revisión independiente `lectura_coste366`, lote 283 del 28 de diciembre de 2026 UTC. Base de reserva `3b66c143cfb2fb90f07b13f2d4bfadf7cc9a8291`, rama `r20/lectura_coste366` en `d1c1caeae92aeee8caa64ee3bddd53cb5c1f5fff`, versiones de estado, prioridad y catálogo **164/15/347**. Solo cambió el catálogo entre la base y la copia. Sin remoto. El autor es Codex `cola_logaritmica`, lote 276, base `e99fd0834673d38fc701e61c9adde5b017b0ea73`, copia declarada `3f6eb656992f52bbf1772783a96e74633da65873`, versiones 162/15/339. Revisé la integración `553de41cf12c9f1bd58e0fa57e06ceb63c9bbc58`, con la línea vacía final ya retirada según el relevo. Las dos huellas de autor coinciden con la evidencia registrada.

| Fuente de autor o fijada en la ficha | SHA-256 |
|---|---|
| [B-366, informe](../../packets/cola_logaritmica/informe.md) | `77cfa1636031b49c120a0b6b36430dc046ab986db8b065874f670939823527fc` |
| [B-366, programa](../../packets/cola_logaritmica/verificar.py) | `9fc73a424070613164dc0e649f6488f4f18dc93755b07b87a3832a05af1401ba` |
| [Obstáculo](../../../docs/research/bottleneck-brief.md) | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| [B-357, alcance](../../packets/denominadores_intervalos/alcance.md) | `e3fa75d267b3f9a342da2abfdfc9e673795562f1f22e77e8bf60e30270d9e91d` |
| [B-357, informe](../../packets/denominadores_intervalos/informe.md) | `c83717b55378949d32e950fcdc3dd10bb53f79add72902515574e20a52208d3c` |
| [B-357, dictamen](../lectura_divisor357/informe.md) | `dc7763317ac2315d9b2dc0229a5017baf77cca747afdedff7439783e5f1924d4` |
| [B-356, alcance](../../packets/umbral_general_lean/alcance.md) | `3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02` |
| [B-356, informe](../../packets/umbral_general_lean/informe.md) | `b1c4d1a5b3f5a513b3428a7fafaa1efe5154c32e717b6b1a4260cf0732367e30` |
| [B-339, alcance](../../packets/union_escalas/alcance.md) | `e5b2446dd6d41dbff2722825c63565f435c0a1570c078221c6379202fd5287c5` |

Leí las instrucciones de entrada, el [procedimiento](../../../docs/research/agent-procedure.md), el [estado](../../../docs/STATE.md), la [ficha y los relevos](../../../docs/research/priority-state.json), las fuentes de la tabla y los pasajes pertinentes del diario y de la tabla de intentos. El cotejo incluyó las reservas y las huellas de los antecedentes B-339, B-356 y B-357. La normalización de Selberg se contrastó también con [B-339 §3.3](../../packets/union_escalas/informe.md) y [B-209 §5.1](../../packets/cola_exacta/informe.md), y las sumas sobre primos con [B-336 §1.1](../../packets/umbral_filas/informe.md). Esas tres lecturas adicionales son parciales. Los argumentos necesarios se reproducen abajo.

La pregunta que intenté falsar fue si las minoraciones y la igualdad límite sobreviven a todos los redondeos cuando se permite una sola clase por primo. Primero contrasté los mínimos para cardinal exacto, el efecto de omitir un primo que divide al paso y los términos cruzados del cuadrado. Después busqué fallos de uniformidad en la ventana exterior y en las dos tablas enteras. El criterio de cierre fue identificar el primer paso inválido con un caso discriminante o reconstruir las dos direcciones y precisar en qué modelo vale cada una.

## 2. Divisor fijo y traslado al #688

Uso la numeración del autor. Sean $M\ge2$ entero, $I=\{1,\ldots,M\}$, $L=\log M$, $u_p=\log p/L$ y $V(x)=\sum_{p\le M}u_p1_{x\equiv z_p\bmod p}$, con los $z_p$ libres. Para $0\le t\le1$ fijo se minimiza $M^{-1}\sum_{x\in T}V(x)$ primero en $T$ con $|T|=k=\lfloor tM\rfloor$ y luego en las clases, obteniendo $G_M(t)$. Los signos $-,+$ designan límites inferior y superior en $M$. Los extremos dan $G_M(0)=0$ y $G_M(1)=1+O(1/L)$ por la cuenta de primos de este apartado.

Para $F_T(X)=\prod_{x\in T}(X-x)$, el máximo común divisor positivo de sus valores en $\mathbb Z$ es $N(T)$. La transformación binomial entre valores sucesivos y diferencias es entera de diagonal uno y los binomiales de cualquier entero son enteros. En consecuencia bastan $k+1$ argumentos consecutivos y $N(T)$ divide la diferencia de orden $k$, igual a $k!$. Esto incluye $k=0$. El exponente de $p$ es al menos la ocupación mínima $g_p$ en $T$. Desde una clase minimizante se elige sucesivamente el hijo menos poblado entre sus $p$ levantamientos. A profundidad $j$ quedan a lo sumo $\lfloor M/p^j\rfloor$ puntos y al llegar a cero cualquier evaluación en esa rama suma exactamente las poblaciones anteriores como valuación. Se obtiene
$$
 0\le v_pN(T)-g_p\le\sum_{j\ge2}\lfloor M/p^j\rfloor .
$$
Si $g_p=0$ ya se puede parar en la primera clase. Para $T=I$ y $M=p^2$ la diferencia vale uno. Esto verifica (4), incluidos los primos pequeños. Los excesos cuestan en total a lo sumo $M\sum_{j\ge2}\log j/(j(j-1))$. Para $T$ fijo el coste mínimo sin normalizar por $M$ es $\sum_p g_p\log p/L$. Intercambiar los mínimos finitos da (5), uniformemente en el cardinal.

La cota $\sum_{p\le X}\log p\ll X$ sale de los intervalos diádicos y $\binom{2m}m\le4^m$. Da $\pi(X)\ll X/\log X$ separando en $\sqrt X$. Al escribir $\log(\lfloor X\rfloor!)$ por primos, los pisos del primer nivel y los niveles restantes cuestan $O(X)$ por las dos cuentas anteriores. La integral de $\log x$ da $\sum_{p\le X}\log p/p=\log X+O(1)$. Abel contra $1/\log x$ prueba la primera fórmula de (6), con error $O(1/(uL))$ en $(M^u,M^v]$ para exponentes en un compacto positivo. Sumar $\log(1-1/p)$ cuesta además $O(\sum_{p>M^u}p^{-2})$ respecto al negativo de la suma recíproca. Esto da el producto y, empezando en 2, $K(Y)=\prod_{p\le Y}(1-1/p)^{-1}\ll\log Y$.

Si $G_-(t)>t^2/(e-1)$ para algún $0<t<1$, se puede elegir $t/(e-1)<a<G_-(t)/t\le1$ por el factorial. De quedar al menos $k$ sitios libres de las clases de $(M^a,M]$, un $T$ de ese tamaño entre ellos tendría $v_pN(T)=0$ en la franja. El resto cuesta a lo sumo $kaL+O(M)$ por Legendre y (6), contradicción eventual. Para $b$ entre $\max(a,1/(e-1))$ y $\min(1,a/t)$ la condición se transmite a $(M^b,M]$. Al completar con clases independientes en $(M^a,M^b]$ cada hueco sobrevive con probabilidad $a/b+o(1)$. Como toda compleción deja menos de $k$ huecos, la ocupación inicial es al menos $1-tb/a-o(1)$ en proporción. Se pueden fijar $0<d<1-tb/a$ y $1/e<u<v<b/(1+b)$.

Al corte fijo $0<c\le1/e$ del problema original, una fila de primo $n^u<p\le n^v$ tiene $M=n/p+O(1)$ sitios $x_0+(i-1)p$. Uniformemente $M\to\infty$ y $M^b>p$ por $b(1-v)>v$. Para cada $q\in(M^b,M]$ se induce la clase $1+(z_q-x_0)p^{-1}$ módulo $q$. Al menos $dM$ sitios de la fila tenían algún acierto mayor. Cobrar una vez por sitio y fila menor da exactamente el exceso $W=\sum_x(D_x-1)_+$ al recorrer todas las filas, incluso con aciertos triples. Sumando solo las filas señaladas, $W/n\ge d\log(v/u)-o(1)$. La capacidad total dividida por $n$ es $-\log c+o(1)$, con error de pisos $O(\pi(n)/n)$. Quedan huecos para cada $c>\exp(-1-d\log(v/u))$ hasta $1/e$, eventualmente según $c$. Aumentar el corte solo quita primos. Tomar el ínfimo de esos $c$ tras el límite superior demuestra (7), sin asumir alcanzado el supremo finito.

## 3. Progresiones de cocientes y máximo con un centro

En una familia de enteros libres de cuadrados hasta $Z$ cerrada por divisores tomo los $B,y_j,b_i$ de (9). Invirtiendo la suma de múltiplos se obtiene $\sum_{i\colon j\mid i}b_i/i=y_j$. Además $b_1=1$ y $|b_i|\le i/\varphi(i)\le\tau(i)$ al sacar $1/\varphi(i)$ de la suma restante. Usar $1/[i,k]=(i,k)/(ik)$ y descomponer el máximo común divisor como suma de $\varphi$ da
$$
 \sum_{i,k}\frac{b_i b_k}{[i,k]}=\sum_j\varphi(j)y_j^2=\frac1B .
$$
En los puntos que evitan todas las clases el cuadrado vale uno. Para cada par de índices la clase simultánea tiene módulo $[i,k]$ y error de cuenta a lo sumo uno. El error total es a lo sumo $Z^2(1+\log Z)^2$. Con todos los primos hasta $Z$, agrupar los enteros por radical y prolongar las potencias sin tope da $B\ge\sum_{n\le Z}1/n\ge\log Z$. Con $Z=\sqrt H/(\log H)^3$ se obtiene (8). En particular, si $A(H)$ es el máximo cardinal en $[1,H]$ omitiendo una clase de cada primo, $\kappa=\limsup_H A(H)\log H/H\le2$.

Para un vector de clases se puede tomar un mismo $z$ por el resto chino evitando que $x-z$ se anule módulo $p^{\lfloor L/\log p\rfloor+2}$ en cualquier sitio. Hay $p^{\lfloor L/\log p\rfloor+1}>M$ levantamientos de la clase. Sea $d_z(x)$ la parte de $|x-z|$ con primos hasta $M$ y $V_*=\log d_z/L$. En (10) las potencias superiores cuestan $O(M)$ y las unidades del redondeo a lo sumo $L\pi(M)=O(M)$, antes de dividir por $ML$. Se obtiene $V_*\ge V$ con diferencia media $O(1/L)$. Cuando se deja variar $z$ entre todos los enteros en (13), se puede asignar $V_*(z)=+\infty$ si $z\in I$.

Para $d\le M$, $d_z(x)=d$ equivale a $x=z+dm$ con $(m,P_M)=1$, $P_M=\prod_{p\le M}p$. En particular $m=0$ queda fuera. Los $m$ contados por $R_z(d)$ caben en $\lceil M/d\rceil$ enteros consecutivos, omiten cero hasta $M$ y automáticamente algún resto en los primos mayores. La cuenta es uniforme aunque el centro sea enorme o negativo. Para $d\le M^s$, $s<1$ fijo, la longitud mínima tiende a infinito. Tomar una constante estrictamente entre $\kappa$ y $C$ absorbe el techo y da la primera cota de (11). Para la segunda, la acumulada de $\sum_{d\le M^v}1/(dL)$ es $v+O(1/L)$ y $1/(1-v)$ tiene variación acotada en $[0,s]$. Así la fracción de $V_*\le v$ queda mayorada por $-C\log(1-v)+o(1)$ uniformemente allí.

Para una selección de masa $t$ salvo $O(1/M)$, cobrar $s$ por sitio y descontar la media de $(s-V_*)_+$ sobre todo el intervalo da $st-C(s+(1-s)\log(1-s))-o(1)$. Al tomar $s=1-e^{-t/C}$ sale (12). El límite $C\downarrow2$ da la primera cota de (1). La elección $C\downarrow\kappa$ queda justificada también en el extremo inferior, pues si $\kappa<1$ serviría un $C<1$ positivo y el coeficiente $1/(2C)>1/2$ contradiría §4. Se obtiene (2).

**Prueba de (13) y (14).** El máximo de la media de $(s-V_*)_+$ es $H_M(s)$, por la partición en $d$ y la periodicidad de cada $R_z(d)$ módulo $dP_M$. Para cada $z$ se puede mayorar con $V$. En sentido inverso levanto las clases óptimas de $V$ mediante (10). La pérdida es $O(1/L)$ porque la parte positiva es de Lipschitz uno. Ordenar da
$$
 H_M(s)=\max_{0\le k\le M}\{sk/M-G_M(k/M)\}+O(1/L).
$$
Fijar $t$ y usar $\lfloor tM\rfloor$ da una dirección para el límite superior. Redondear $k/M$ hacia abajo en una malla fija de paso $1/J$ cuesta a lo sumo $s/J$ por monotonía. Pasando al límite primero en $M$ y después en $J$, resulta $\sup_t(st-G_-(t))$. Se restringe a $t=O(s)$ por la minoración cuadrática uniforme de (12). Para $\alpha=\liminf_{t\downarrow0}G_-(t)/t^2$ y $0<\alpha'<\alpha$ el supremo queda por debajo de $s^2/(4\alpha')$ en sentido amplio para $s$ pequeño. En una sucesión $t_j$ que da $\alpha$ basta $s_j=2\alpha t_j$ para el sentido opuesto.

Si $0<t\le1/200$ y $G_-(t)\le0{,}431t^2$, fijo $s=a_0t$, $a_0=43/50$. Entonces $\limsup_M H_M(s)\ge(a_0-0{,}431)t^2$. Para el mismo $z$ que maximiza llamo excepcionales a los $d\le M^s$ con $R_z(d)>(23/20)M/(d\log(M/d))$. La contribución hasta ese umbral es a lo sumo $23s^2/(40(1-s))+o(1)$. En los índices excepcionales el exceso entre $43/20$ y $23/20$ añade a lo sumo $s\sum_{\rm exc}1/d\,/((1-s)L)$. El coeficiente
$$
 (a_0-0{,}431)(1-a_0/200)/a_0-23a_0/40>2/1000
$$
deja margen para el $1/1000$ de (14) en tamaños arbitrariamente grandes. La conclusión es sobre peso recíproco para un centro común a los índices excepcionales.

## 4. Ventana exterior con clases auténticas

La dificultad es obtener todas las cuotas con la misma ventana para cada $M$ grande. En (15) fijo $0<u<v<\delta<1$, $0<\lambda<1/10$, $X=M^{1+\delta}$ y $h=e^{-2\lambda}M^{-\delta}$. Para $0\le y\le\lambda$ estudio
$$
 A(y)=\frac{1}{h}\sum_{\substack{M^u<m\le M^v,\,p\ {\rm primo}\\y\le\log(mp/X)\le y+h}}\frac1{mp}.
$$
En (16) se compara $\sum_{D<m\le D'}e^{i\xi\log(m/D)}/m$ con la integral de la misma función en $[D,D']$. Comprobé los dos extremos de frecuencia.

* Para $D\le D'\le2D$, $M^u\le D\le M^v$ y $|\xi|\le D^{1/3}$, integrar el módulo de la derivada del sumando y cobrar un extremo da error $O((1+|\xi|)/D)$.
* Con $k$ diferencias de pasos $j_i\le\sqrt D$, la derivada de la fase es $\xi(-1)^k k!$ por la integral de $(r+\sum w_i)^{-k-1}$ sobre $0\le w_i\le j_i$. Tiene signo fijo, es monótona y su módulo se compara con $T/D$, $T=|\xi|\prod j_i/D^k$. Si $D^{1/12}\le T\le D^{3/4}$, los incrementos de fase tienen módulo menor que uno y comparable con $T/D$. En la suma telescópica, $1/(e^{i\theta}-1)$ tiene supremo y variación total $O_k(D/T)$ sobre el tramo de incrementos, por integración de $O(\theta^{-2})$. Se gana una potencia incluso en subintervalos arbitrarios.
* Para extender el exponente superior de $A$ a $A+1/2$ se usa el resultado anterior con una diferencia más. Extender por cero y aplicar Cauchy a las $J=\lfloor\sqrt D\rfloor$ traslaciones da una diagonal $O(D^2/J)$ y un coste $O(D/J)$ por correlación de paso $j$. Para $j<D^{1/3}$ el total trivial es $O(D^{11/6})$. Para el resto, cuando $D^{3/4}<T\le D^{A+1/2}$, se tiene $D^{1/12}\le Tj/D\le D^A$. Los solapamientos siguen siendo intervalos. La inducción se hace en la altura de frecuencia para todo $k$ fijo. Basta llegar a $A\ge3/u$, con un número finito de pasos independiente de $M$. Abel introduce $1/m$ y la integral restante tiene módulo $\le2/|\xi|$. Queda (16) hasta $M^3$.

Por cada tramo de cofactores de razón $\le2$ tomo $P=X/D$. En un círculo de longitud 8, las masas $1/m$ en $\log(m/D)$ y $1/p$ en $\log(p/P)$ con $P/2\le p\le2P$, convolucionadas con $h^{-1}1_{[-h,0]}$, cuentan precisamente la parte de $A(y)$ de ese tramo en $[0,\lambda]$. Los factores pertinentes cumplen $1/2\le p/P\le e^{\lambda+h}<2$ y los soportes no se envuelven allí. La convolución de los primos con la ventana tiene norma infinita $O((1+hP)/(hP))=O(1)$ pues $hP\gg M^{1-v}$. Sustituir la medida de cofactores por longitud logarítmica cuesta $O(M^{-c_0})$ en norma cuadrática para las frecuencias $|k|\le M^3$ por (16) y Parseval. En las demás, las masas totales están acotadas y la suma de los cuadrados del error es $O(h^{-2}M^{-3})=o(1)$ con ahorro de potencia. Sumar $O(L)$ tramos conserva el ahorro.

Solo tras reunir los tramos se promedia en $y\le r\le y+h$ la suma de $1/p$ entre $Xe^r/M^v$ y $Xe^r/M^u$. Los exponentes cambian en $O(1/L)$, los extremos aislados son despreciables y (6) da el límite $\log((1+\delta-u)/(1+\delta-v))$ de (15). Así se evita acumular $O(L)$ errores de masa prima. La convergencia en $L^2$ sobre un intervalo de longitud fija da un mismo $y$ para cualquier malla finita con márgenes estrictos.

Cada producto contado es $<M^2$ y tiene un único primo $p>M$, pues $m\le M^v$ y $v<\delta$. Hay al menos $hXA(y)$ enteros distintos. La ventana mide a lo sumo $hXe^{\lambda+h}<M$ y $z=1-\lceil Xe^y\rceil$ coloca todos ellos entre los $x-z$ para $x\in I$. El coste es $\le\log m/L$ porque el producto de los primos incidentes divide a $m$. También $V\le2$ en todo el intervalo desplazado.

Con $0<t<\log2$ y $e^t-1<\delta<1$, tomo $0<\tau_0<\log(1+\delta)-t$ y $v_j=(1+\delta)(1-e^{-jt/J-\tau_0})$ para $1\le j\le J$. Se cumple $0<v_j<\delta$ y el límite de (15) vale $jt/J+\tau_0+\log(1-u/(1+\delta))$. Se elige primero $u$ y luego $\lambda$ pequeños para superar $jt/J$ aun tras multiplicar por $e^{-2\lambda}=hX/M$. El coste por rangos ordenados se acota con error $O(J/M)$. Tomar sucesivamente $M\to\infty$, $J\to\infty$, $\tau_0\downarrow0$ y $\delta\downarrow e^t-1$ da
$$
 G_+(t)\le e^t\int_0^t(1-e^{-r})\,dr=1+(t-1)e^t .
$$
Para $t\ge\log2$ completar desde $t'<\log2$ cuesta a lo sumo $2(t-t')+o(1)$. Al subir $t'$ al borde queda $2t-1$, también en la igualdad. La razón de (17) a $t^2$ es $\int_0^1 r e^{rt}\,dr$, creciente desde $1/2$. En cambio $(t+e^{-t}-1)/t^2=\int_0^1(1-r)e^{-rt}\,dr$ decrece desde $1/2$. Los dos umbrales de la introducción se cotejan en §12.

## 5. Relajación y cuadrado de criba

En (18) se pide para **cada** especificación de restos de primos distintos de producto $d$ una probabilidad entre $\lfloor M/d\rfloor/M$ y $\lceil M/d\rceil/M$. Tras trasladar el resto marcado a cero, $I_p$ designa su indicador. El mínimo $B_M(t)$ de $\mathbb E[JV]$ permite $0\le J\le1$ con $\mathbb E J=t$. Para una ley fija es la integral del cuantil hasta $t$ por intercambio de masas. Se puede partir un átomo o reemplazar una selección dependiente de variables auxiliares por su esperanza condicional dado el patrón. Hay mínimo por compacidad en los pesos de cada patrón y la parte elegida de cada uno. Como $\mathbb EV=1+O(1/L)$ uniformemente, a $t<1$ fijo Markov acota el cuantil necesario para pasar de $\lfloor tM\rfloor/M$ a $t$. El coste cambia en $O_t(1/M)$, luego $B_-\le G_-$ y $B_+\le G_+$.

Para el patrón exacto $d\le M^s$, libre de cuadrados, $s<1$, el cuadrado de §3 se aplica con $Z=\sqrt{M/d}/L^3$ excluyendo divisores primos de $d$. Multiplicar por $I_d$ preserva la mayoración puntual y los módulos son $d[i,k]\le M$. Al separar la parte de cada entero $\le Z$ soportada en los primos de $d$, su serie recíproca completa cuesta $d/\varphi(d)$. La agrupación por radical del resto da $B\ge(\varphi(d)/d)\log Z$. Con error $\le1/M$ en cada momento se deduce (19). Los errores sumados son $O(\sum_{d\le M^s}1/(dL^4))=O(L^{-3})$. La acumulada de $\mu^2/\varphi$ que se prueba abajo y $\log Z=(L-\log d)/2-3\log L$ dan $-2\log(1-v)+o(1)$ como cota de la fracción hasta $v\le s$. Integrar la parte positiva como en §3 demuestra (20).

### 5.1. Combinación de todos los patrones antes del cuadrado

Aquí $0<s<1/4$ es fijo, $D=M^s$, $Z=\sqrt M/L^6$ y los índices de $K_A(B)$ son libres de cuadrados. Para el producto independiente de Bernoulli de parámetros $1/p$, el factor $1-pI_p$ es centrado y de segundo momento $p-1$. Así $U_j=\prod_{p\mid j}(1-pI_p)$ tiene segundo momento $\varphi(j)$ y las correlaciones fuera de la diagonal se anulan. Defino $K_A(B)=\sum_{j\le Z}U_j(A)U_j(B)/\varphi(j)$ y $Y=\sum_{A\le D}f(\log A/L)K_A/(L\varphi(A))$ con $f$ continua no negativa.

El segundo momento se transfiere uniformemente a (18). Agrupar $A$ por $g=(A,j)$ cuesta $O(L/\varphi(g))$ en la suma de $1/\varphi(A)$, mientras $|U_j(A)|=\varphi(g)$. El coeficiente de $U_j$ en $Y$ es por ello $O_f(\tau(j)/\varphi(j))$. En los indicadores $I_d$ la suma de valores absolutos de los coeficientes de $U_j$ es $\prod_{p\mid j}(1+p)\le jK(j)$. Como $j/\varphi(j)\ll L$ y $\sum_{j\le Z}\tau(j)\ll ZL$, el coste absoluto total de $Y$ es $O_f(ZL^3)$. Al cuadrar se usan módulos $\le Z^2$ y el error es $O_f(Z^2L^6/M)=O_f(L^{-6})$. Por la ortogonalidad descrita,
$$
 \mathbb EY^2=\sum_{B\le D}\frac{f(v_B)}{L\varphi(B)}Y(B)+o(1),
 \qquad v_B=\log B/L .
$$

Para verificar la uniformidad en $B$ escribo $\mu^2(n)1_{(n,N)=1}/\varphi(n)$ como convolución de $n\mapsto1/n$ con $g_N$. En $p\nmid N$ sus valores de primer y segundo orden son $1/(p(p-1))$ y su opuesto. En $p\mid N$ solo queda el de primer orden $-1/p$. Los demás órdenes positivos son cero. El producto absoluto ponderado por $n^{1/4}$ es $O(2^{\omega(N)})=M^{o(1)}$ para $N\le M$, por convergencia fuera de $N$ y la cota de divisores de §10. Con $H_x=\sum_{j\le x}1/j=\log x+\gamma_{\rm E}+O(1/x)$ se suma $g_N(n)H_{X/n}$ hasta $X$. El error de $H$ cuesta $O(X^{-1/4}M^{o(1)})$ y prolongar las sumas con logaritmo cuesta $O(X^{-1/8}M^{o(1)})$, usando $\log n\ll n^{1/8}$. El producto sin pesos es $\varphi(N)/N$. La derivada logarítmica tiene módulo $\ll1+\sum_{p\mid N}\log p/(p-1)\ll1+\log L$ separando en $L^2$. Resulta
$$
 \sum_{\substack{n\le X\\(n,N)=1}}\frac{\mu^2(n)}{\varphi(n)}
 =\frac{\varphi(N)}N(\log X+c_N)+O_\eta(M^{-c}),\quad
 |c_N|\ll1+\log L,\quad M^\eta\le X\le M ,
$$
con $c>0$ para $\eta>0$ fijo. Para $N=1$ la misma cuenta da $\log X+O(1)$ desde $X\ge1$.

Sean $G=(A,B)$, $R=AB/G^2$ y $N=GR$. Descomponiendo $j=deh$ con $d\mid G$, $e\mid R$, $(h,N)=1$, el sumando del núcleo es $\varphi(d)\mu(e)/\varphi(h)$. El extremo $Z/(de)$ supera cualquier $M^\eta$ con $0<\eta<1/2-2s$ para $M$ grande. El error por pareja es $O(GM^{-c'})$ con $c'>0$ tras los divisores de $R$. Su suma ponderada en $A$ es $o(1)$ uniformemente porque $\sum_{A\le D}(A,B)/\varphi(A)\ll L\sum_{g\mid B}g/\varphi(g)=M^{o(1)}$.

En el término principal, $\sum_{e\mid R}\mu(e)(\log(Z/d)+c_N-\log e)$ se anula con dos o más primos en $R$. Para $R=p$ vale $\log p$. Consecuentemente solo hay tres entradas posibles, antes del error ya acotado.

| Relación | Término principal de $K_A(B)$ |
|---|---|
| $A=B$ | $\varphi(B)(\log Z-\log B+c_B+\sum_{p\mid B}\log p/p)$ |
| $A=B/p$ | $\varphi(A)(1-1/p)\log p$ |
| $A=Bp$ | $\varphi(B)(1-1/p)\log p$ |

La diagonal usa $\sum_{d\mid B}\varphi(d)=B$ y la fracción $1-1/p$ de ese peso en divisores que contienen $p$. Al dividir por $L\varphi(A)$ el término de adición es exactamente $u_p/p$ y el de eliminación es $(1-1/p)u_p$. Reemplazar el último por $u_p$ y reponer los primos de $B$ en la suma de adición cuesta $O_f((1+\log L)/L)$. La medida de pesos $u_p/p$ converge a longitud uniformemente en los extremos por §2. Una malla y la continuidad uniforme de $f$ justifican la suma con argumento trasladado, incluso para $s-v$ pequeño. Se recupera
$$
 Y(B)=(1/2-v)f(v)+\sum_{p\mid B}u_p f(v-u_p)+\int_v^s f(r)\,dr+o(1),
 \quad v=v_B .
$$
En la norma las dos contribuciones de vecinos son idénticas por simetría antes de aproximarlas. La de adición tiene límite $\int_0^s f(v)\int_v^s f(r)\,dr\,dv$. Con la diagonal queda $\int_0^s(1/2-v)f(v)^2\,dv+(\int_0^s f)^2$.

### 5.2. Mayoración puntual y certificado polinómico

Para $f(v)=g(s-v)$, $g(y)=2\sqrt y(1-4y/3+16y^2/15)$, se tiene $\sqrt y\,g'(y)=1-4y+16y^2/3>0$ para $y>0$. La suma de eliminación es al menos $vf(v)$. Esta minoración sumada a la diagonal da $g(s-v)/2$, que al añadir la integral da $\sqrt{s-v}+(64/105)(s-v)^{7/2}$. La minoración $Y(B)\ge\sqrt{s-v}-o(1)$ basta incluso junto a $s=v$ tomando primero la parte positiva del lado derecho. Fuera de $B\le D$ el peso $(s-V)_+$ es cero. Se obtiene su mayoración puntual por $Y^2+o(1)$.

Para $g(y)=\sum_{i=0}^2 c_i y^{i+1/2}$ y $k=i+j$, cada pareja $i,j$ contribuye a la norma
$$
 c_i c_j\left[\frac{s^{k+2}}{2(k+2)}
  +s^{k+3}\left(\frac1{(i+3/2)(j+3/2)}
                  -\frac1{(k+2)(k+3)}\right)\right].
$$
El [control independiente](control.py) usa en cambio $s=a^2$, $s-v=sx^2$. Los dos integrandos transformados son polinomios de grado a lo sumo 13 en $x$. Integra los 14 polinomios cardinales de Lagrange en los nodos $j/13$ y coteja los monomios hasta grado 13. En los ocho valores $a=i/16$, $1\le i\le8$, la suma da exactamente
$$
 \mathcal H(s)=s^2-2s^3/3+(1328/1575)s^5-(512/945)s^6+(8704/33075)s^7 .
$$
El grado en $s$ es a lo sumo siete por la expresión anterior, así que los ocho cotejos certifican la identidad. El coeficiente de $s^5$ más el de $s^7$ dividido por 16 es menor que uno. De $B_-(t)\ge st-\mathcal H(s)$ con $s=t/2$ sale (20a). Para $t=1/2$ se mantiene $t$ fijo y se sube $s$ a $1/4$ **después** del límite inferior en $M$. No se necesita la expansión del núcleo con $s=1/4$. El cociente simplificado en $t=0{,}18$ vale $0{,}26481775$.

## 6. Momentos exactos y óptimo de la relajación para $t$ pequeño

Ahora $0<\eta<1/10$, $b=1/2+\eta$, $D=M^{1+\eta}$. En (21) se exigen $\mathbb E I_d=1/d$ para $d\le D$ y $\mathbb E I_d\ll1/D$ para $d>D$, con productos libres de cuadrados de primos hasta $M^b$. Al combinar esta ley baja con aciertos Bernoulli independientes de parámetros $1/p$, se conserva la igualdad hasta $D$ y el tope $O(1/D)$ después. En los altos $p>M^b$ se elige un suceso común de masa $M^{-\eta}$ y, dentro, parámetros $M^\eta/p$ independientes. Un solo alto da su marginal exacta y $j\ge2$ dan a lo sumo $M^{-j/2-\eta}$, ya con producto mayor que $D$. En los fallos se dan restos no nulos independientes uniformes. Hasta $D$, inclusión y exclusión sobre todos los subproductos da la ley independiente y probabilidad $1/d$ de cualquier resto conjunto. Por encima, si el producto de los aciertos pedidos ya supera $D$ sirve el tope de (21). En otro caso la probabilidad es $\le K(M)/d\ll L/D=o(1/M)$. Esto verifica (18) para $M$ grande. Añadir dígitos uniformes independientes respeta los pisos y techos también para potencias.

Para los pesos del §6.1 del autor escribo $d_S=\prod_{p\in S}p$ y $K_{\mathcal P}=\prod_{p\in\mathcal P}(1-1/p)^{-1}$. Para $d_A\le D$ se permite que el momento $\sum_{S\supseteq A}w(S)$ difiera de $1/d_A$ en hasta $\xi/d_A$. Para $d_A>D$ debe ser $\le3/d_A$. Tras mezclar una fracción $\theta$ de ley independiente queda un déficit con signo $r_A$ en los primeros momentos. La corrección $c(S)=\sum_{A\supseteq S,\,d_A\le D}(-1)^{|A\setminus S|}r_A$ cambia esos momentos en los residuos prescritos y deja intactos los demás. En efecto, entre $S$ y $A$ la suma alterna vale cero salvo igualdad. El conjunto vacío corrige la masa total. El cambio en un átomo es $\le\xi K_{\mathcal P}/d_S$ y la reserva allí es al menos $\theta/(d_SK_{\mathcal P})$. Por ello $\xi K_{\mathcal P}^2\le\theta$ garantiza dominación de $(1-\theta)w$, necesaria para las cotas inferiores de masa.

En la proyección (23) fijo $0<a<\eta$, $Y=M^a$, $\mathcal P=(Y,M^b]\cap\mathbb P$ y $N_i=M^{1+(2+i)\eta}$ para $i=0,1$. El signo usa todos los primos distintos mayores que $Y$. Para $d>D$ la masa de múltiplos queda por debajo de $3/d$ por $\sum_{N_0/d<m\le N_1/d}1/m\le1+\eta L$, incluso con extremo inferior menor que uno. Para $d\le D$, $N_0/d\ge M^\eta$ y la parte sin signo tiene error relativo $o(1)$. En el signo se puede usar $f(dm)=f(d)f(m)$ salvo los $m$ con factor común. Su masa armónica normalizada es $O(\sum_{p\mid d}1/p)=O_{a,\eta}(M^{-a})$.

Al desarrollar $\prod_{p>Y}(1-2\,1_{p\mid m})$ hasta $m\le M^u$, cada conjunto de $j$ primos aporta $(-2)^j$ por su producto recíproco y la suma armónica restante, que normalizada da $(u-\sum v_i)_++O(1/L)$ en los términos presentes. Para $0\le u\le1+3\eta$ el número de factores está acotado, las repeticiones añadidas al ordenar cuestan $o(1)$ por $\sum_{p>Y}1/p^2$ y (6) permite sustituir las medidas por $dv_i/v_i$ uniformemente por acotación de la variación en cada variable. En la convolución de dos copias de la serie de Dickman de §6.2, escaladas por $a$, la longitud de integración para cada pareja de listas es $(u-\sum v_i)_+$. Sumar los repartos de las variables produce exactamente $(-2)^j/j!$. Así se comprueba (24).

Multiplicando por $x$ la derivada de la integral sobre $\sum v_i\le x$ se cancela cada denominador por turno en la cara móvil. Sale $x\rho'(x)=-\rho(x-1)$ para $x>1$ y $\rho=1$ hasta 1. Integrando por tramos y empalmando por continuidad se obtiene $x\rho(x)=\int_{x-1}^x\rho$. Ello impide un primer cero, da monotonía y $\rho(x)\le\rho(x-1)/x\le1/\lfloor x\rfloor!$. Para $u\ge\eta$ en (24) al menos un argumento llega a $\eta/(2a)$. En los dos extremos $\log(N_i/d)/L$ la suma de las longitudes no pasa de $2(1+3\eta)<4$. Se puede tomar $\xi=4/(\eta\lfloor\eta/(2a)\rfloor!)$ para $M$ grande. Como $K_{\mathcal P}\to b/a$, tras fijar $\eta,\theta$ se elige $a$ pequeño y se absorbe la corrección.

Para $n=mp$ con $m$ liso hasta $Y$, $m\le M^\eta$, $N_0/m<p\le N_1/m$, el único factor grande es $p>M^b$. El signo da peso doble y el patrón medio es vacío. Por (6) y $\log(r/s)\ge(r-s)/r$ para $r\ge s>0$, la suma recíproca de esos primos es al menos $\eta/(1+3\eta)+o(1)$ uniformemente. La masa armónica de todos los lisos es $K(Y)$, con media de $\log m$ igual a $\sum_{p\le Y}\log p/(p-1)=aL+O(1)$ por series geométricas. Markov deja fracción $\ge1-a/\eta-o(1)$. Multiplicar la cota resultante del patrón vacío por la probabilidad de producto pequeño $\ge sL/K(Y)$ para $0\le s\le a$ y por $1-M^{-\eta}$ da (25) con $C=2(1-\theta)(1-a/\eta)/(1+3\eta)$.

Si $t<Ca$, una malla fija con margen a la derecha controla a la vez los cuantiles por $r/C$ con error arbitrario. Su integral da $B_+(t)\le t^2/(2C)$. Se fija primero $C$ tan cerca de 2 como se desee manteniendo $a>0$, luego se considera todo $t$ suficientemente pequeño para esos parámetros. Con (20) se obtienen los dos límites (22). Los pesos de esta construcción pueden ser fracciones arbitrarias de $1/M$.

## 7. Intervalos explícitos de (26)

En $M^{1/4}<p\le\sqrt M$ la masa recíproca es $\lambda_M=\log2+o(1)<1$. Para los momentos truncados $1_{d\le D}/d$, una vez fijado el patrón $S$ de producto $\le D$ y sacado $1/d_S$, el término de orden $j+1$ en módulo es a lo sumo $\lambda_M/(j+1)$ veces el de orden $j$. Cada extensión se cuenta $j+1$ veces al borrar un primo. El peso es por ello al menos $(1-\lambda_M)/d_S$. Para $d_S>D$ es cero. La inversión incluye al vacío y verifica (21).

Para la probabilidad del vacío, truncar después de las ternas da una minoración. Todas las parejas entran y la diagonal pesa $o(1)$. Tomando $M\to\infty$ con $\eta$ fijo y después $\eta\downarrow0$, la integral de las ternas incluye la condición $\sum u_i\le1$ por convergencia con borde nulo. Con $x_i=4u_i-1$ y $r=\sum x_i$, se usa $\prod(1+x_i)\ge1+r$ y sección de volumen $r^2/2$. Así el coste es a lo sumo $(\log2-1/2)/12$. Resultan las dos cotas estrictas de §7.1, $0{,}530$ para el vacío y $0{,}306/p$ para el patrón de un solo acierto. Los primos de $(\sqrt M,M^b]$ se evitan con probabilidad límite $1/(2b)$, que tiende a uno en el límite exterior.

En (27), la exclusión simple de un primo $>Y$ descuenta $\int_1^x(x-r)\,dr/r$ para $x>1$. Hasta $x=2$ nunca hay dos. Las parejas aportan a lo sumo $\frac12\int_{r,s\ge1}(x-r-s)_+\,dr\,ds=(x-2)_+^3/12$. Esto prueba la fórmula con el error uniforme de §6. Integrar en $[0,3]$ da la cota $17/2-(9/2)\log3+1/48$ para la integral de la suma armónica normalizada. Como la media de $\log m/\log Y$ en todos los lisos es $1+o(1)$ para la ley de pesos $1/(m K(Y))$, la integral hasta 3 de la probabilidad de superar $x$ es a lo sumo esa media. La integral de la suma armónica dividida por $\log Y$ es, por tanto, al menos $(2-o(1))K(Y)/\log Y$. Se obtiene $\limsup K(Y)/\log Y\le(17/2-(9/2)\log3+1/48)/2<1{,}79$. El signo de esta cota es esencial al dividir por $K(Y)$.

Para $a=1/4$, $v\le1/2$, la masa de los lisos hasta $M^v$ es $(v-E(v)+o(1))L$, con $E(v)=0$ para $v\le a$ y $E(v)=v\log(v/a)-v+a$ después. Agrupar por radical da una minoración de la probabilidad de producto pequeño tras dividir por $K(M^a)$. En el término con un acierto medio $p\le M^v$ se puede usar $(v-u_p)L/K(M^a)$ porque $v-u_p\le a$. La suma $\sum(v-u_p)/p$ en esa franja da $E(v)+o(1)$. En total se alcanza en el doble límite al menos
$$
 \frac4{1{,}79}(0{,}530v-0{,}224E(v)).
$$
Por concavidad basta cotejar los nodos $1/4,3/8,1/2$ para las ordenadas $0{,}296,0{,}430,0{,}543$. La inversa $q$ de la poligonal es convexa y $q(0)=0$, por lo que $\int_0^t q(r)\,dr/t^2$ crece débilmente al escribirla como $\int_0^1 s\,q(ts)/(ts)\,ds$. El primer tramo da $1/(8\cdot0{,}296)<0{,}423$ y el valor en $0{,}47$ es $0{,}428972185388\ldots<0{,}429$. Al invertir las desigualdades basta usar una malla finita con margen, fijar un solo $\eta$ para ella y después tomar $M$ grande. El último nodo deja holgura para ambos intervalos cerrados.

En §7.3 se proyecta sin signo sobre todos los primos $\le M^b$. El error relativo hasta $D$ es $O(M^{-\eta}/(\eta L))$. Como $K(M^b)\ll L$, sirve $\theta=M^{-\eta/2}$. Los $n=mp$ con $m\le M^v$, $v\le1/2$, $N_0/m<p\le N_1/m$ se cuentan una sola vez pues $p>M^b$ y los demás factores no superan $\sqrt M$. La masa se minora, por (6) y la misma desigualdad de logaritmos, por $\int_0^v(1+3\eta-r)^{-1}dr+o(1)$. La corrección conserva al menos la fracción $1-\theta$ del peso. Tras quitar el evento alto y tomar $\eta\downarrow0$ se obtiene $-\log(1-v)$, cuya inversa es $1-e^{-r}$. Su integral hasta $t<\log2$ da $t+e^{-t}-1$. Para $t<1$ se puede elegir la fracción $t/(1-M^{-\eta})$ de la ley baja fuera del evento alto. La integral de su cuantil es convexa para esa ley fija y en masa uno vale $b+o(1)$. La cuerda desde $t'<\log2$ hasta uno y los límites $M\to\infty$, $\eta\downarrow0$, $t'\uparrow\log2$ dan $t-1/2$ para $\log2\le t<1$. Esta interpolación no necesita convexidad del ínfimo sobre leyes. A partir de $0{,}47$ la tercera razón es $\le0{,}430069118528$ hasta $\log2$, y la cuarta nunca excede $1/2$.

## 8. El extremo $1-\epsilon$

He reconstruido por separado los dos sentidos de (28). Trabajo con $\epsilon>0$ suficientemente pequeño y fijo al pasar al límite en $M$. En hasta tres franjas de extremos superiores positivos que suman a lo sumo uno, los productos ordenados de pesos de etiquetas distintas tienen media límite igual al producto de las anchuras. El redondeo por tupla cuesta en total $O(\prod\pi(M^{v_i})/M)=o(1)$ **también en la igualdad**. Las diagonales eliminadas en la predicción de independencia cuestan $O(\sum u_p^2/p^2)=o(1)$. Se admite extremo inferior cero usando la suma ponderada de §2.

En la masa descartada $U$ de probabilidad $\epsilon$ escribo $\mathbb E_U$ sin renormalizar, partiendo un átomo si procede. Tomo límites simultáneos de las medias usadas mediante subsucesión para las finitas franjas de cada $\epsilon$. Los momentos que se usan están acotados por las cuentas anteriores y los términos diagonales. Para una suma de pesos $H'$ de anchura $d$ bajo la raíz, el término diagonal de $(H')^2$ es a lo sumo $H'/2$. Por Cauchy, $x=\mathbb E_U H'$ cumple $x^2\le\epsilon(d^2+x/2)$, luego $x\le d\sqrt\epsilon+\epsilon/2$. Con $H$ de $(1/3,1/2]$ y $\Delta=\sqrt\epsilon/6+\epsilon/2-\mathbb E_UH$ se tiene $\Delta\ge0$.

Para $s=2^{-j}/12\ge64\sqrt\epsilon$, $H_s$ corresponde a $(1/3,1/3+s]$ y $L_s$ a $(1/3-4s,1/3-2s]$. Restar la cota del resto de $H$ da $\mathbb E_UH_s\ge s\sqrt\epsilon-\Delta$. Al expandir el cuadrado centrado en $s/\sqrt\epsilon$ se cancelan los términos en $s^2$ y queda a lo sumo $(s\sqrt\epsilon+\epsilon/2)/2+2s\Delta/\sqrt\epsilon$. En $R_s=U\cap\{H_s<s/(2\sqrt\epsilon)\}$ el cuadrado cuesta al menos $s^2/(4\epsilon)$. Así
$$
 \Pr(R_s)\le 2\epsilon^{3/2}/s+\epsilon^2/s^2+8\sqrt\epsilon\,\Delta/s
 \le 8(\epsilon^{3/2}+\sqrt\epsilon\,\Delta)/s .
$$
En $U\setminus R_s$, las parejas sin diagonal pesan $\ge H_s(H_s-1/2)\ge s^2/(8\epsilon)$. La media global de esas parejas multiplicadas por $L_s$ es $2s^3$, pues $2(1/3+s)+(1/3-2s)=1$. De aquí $\mathbb E_{U\setminus R_s}L_s\le16s\epsilon$. En $R_s$, las ternas de $L_s$ con etiquetas distintas pesan al menos $(L_s-2/3)_+^3$ al quitar sucesivamente hasta dos etiquetas de peso $\le1/3$. Hölder da $\mathbb E_{R_s}L_s\le2s\Pr(R_s)^{2/3}+\Pr(R_s)$.

El último $s_{\min}$ pertenece a $[64\sqrt\epsilon,128\sqrt\epsilon)$. Las franjas $L_s$ son disjuntas y cubren desde cero hasta $1/3-2s_{\min}$. La franja que resta cuesta $O(\epsilon)$ por (29). Se tiene $\sum1/s\le2/s_{\min}$, así que las probabilidades suman a lo sumo $(\epsilon+\Delta)/4$. La parte con potencia $2/3$ cuesta $O(\epsilon+\epsilon^{1/3}\Delta^{2/3})\le\Delta/4+O(\epsilon)$ por $\sum s^{1/3}\ll1$ y Young. Estos términos se absorben con el $-\Delta$ de $H$. Hasta la raíz la media total es $1/2$ y se descarta a lo sumo $\sqrt\epsilon/6+O(\epsilon)$. Esto da la minoración de (28) y (3). La variante por varianza también se sigue, pues el segundo momento fuera de la diagonal da $1/4$ y la diagonal $\int_0^{1/2}v\,dv=1/8$. Cauchy con $J-t$ descuenta a lo sumo $\sqrt{t(1-t)/8}$.

Para la cota superior en (18), el evento intermedio tiene masa $\beta=(\epsilon-M^{-\eta})/(1-M^{-\eta})$. En $(1/3+\eta,1/2]$ se usan dentro de él parámetros independientes $1/(p\sqrt\beta)$. Fuera, las masas **incondicionales** de patrones simples $(1-\sqrt\beta)/p$ caben porque $\sum1/p\le\log(3/2)+o(1)$ y $1-\sqrt\beta\le1-\beta$. Esto da $1/p$ y $1/(pq)$ exactamente. Para tres o más etiquetas el producto excede $M^{1+3\eta}$ y el momento cuesta $O_\epsilon(M^{-1-3\eta})$ usando tres factores y acotando los otros parámetros por uno. Se puede aplicar §5.2 del autor. Al descartar la unión de los dos sucesos independientes queda masa exacta $1-\epsilon$ con coste
$$
 (1-M^{-\eta})(1-\sqrt\beta)(1/6-\eta)+(1-\epsilon)(1/3+2\eta)+o(1).
$$
Tomar $M\to\infty$ y luego $\eta\downarrow0$ da $1/2-\sqrt\epsilon/6-\epsilon/3$. La escala del resto no puede reducirse a $o(\epsilon)$ en este modelo. En $\epsilon=0$ la media de toda la ley tiende a uno. No se puede incluir ese punto en (28).

## 9. Primera tabla entera

Para todo $d$ con primos hasta $M$ se usa $I_d=\prod_{p^j\parallel d}I_{p^j}$ solo para **las clases marcadas**, con $I_1=1$. Se piden indicadores anidados en $M$ sitios, con $\lfloor M/d\rfloor\le\sum_{x\in I} I_d(x)\le\lceil M/d\rceil$. En el §9 del autor se conservan las clases reales de los primos $q\le B=M^{1/2+\delta}$, $\delta=1/200$, y se comprime toda la parte superior. Comprobé los bloques más cortos, los perfiles con factores de $i$ ya prescritos y la compatibilidad de las cuotas en $v$.

### 9.1. Reservas simultáneas

Sea $R=L^8$, $1\le i\le H=\lfloor M/B\rfloor$ y $J_i=\lfloor M^{1/2-\delta/4}/i\rfloor$. Incluso en $H$ el argumento del piso es $\ge M^{3\delta/4}$. Cada bloque tiene longitud comparable a $iM^{1/2+\delta/4}$, uniformemente en $i$. Las clases deterministas son cero hasta $R$ salvo $z_2=1$ y cero en $(M^{1/4},\sqrt M]$. Para los demás $q\le B$ se sortean independientemente $h_q=\lfloor L/\log q\rfloor+1$ dígitos en base $q$.

Fijado un bloque de $i$, condiciono solo los primeros $v_q(i)$ dígitos de los primos sorteados que dividen a $i$. Las divisibilidades mínimas determinan una progresión de paso $i$ con $N\asymp M^{1/2+\delta/4}$ términos. En sus índices se debe evitar una clase por primo para obtener igualdad de valuaciones. En los divisores de $i$ el paso tras dividir por $q^{v_q(i)}$ es unidad módulo $q$. Queda al menos un dígito disponible porque $q^{v_q(i)}\le M$. Por ello las clases aleatorias por evitar siguen siendo independientes uniformes. Un sitio con $x=z_q$ queda excluido por el siguiente dígito.

Para la parte determinista hasta $R$, los truncamientos alternos de órdenes $k,k+1$, $k=\lfloor(\log L)^2\rfloor$, acotan la cuenta a ambos lados de $NP_R$, $P_R=1/K(R)$. Cada intersección se cuenta con error $\le1$. El coste es $\le(1+R)^{k+1}=M^{o(1)}$, pues su logaritmo es $O((\log L)^3)$. La cola de productos recíprocos es $o(1/\log R)$ por la serie exponencial desde $k$ con argumento $O(1+\log\log R)$. Con una condición extra para $M^{1/4}<q\le\sqrt M$ se usa $N/q$ en el término principal y el mismo error absoluto. Al restar la unión de esas clases se pierde a lo sumo $(\log2+o(1))NP_R+M^{1/2+o(1)}$. Quedan $\gg N/\log R$ sitios porque $P_R\gg1/\log R$ y $\delta/4>0$.

La supervivencia esperada de cada uno frente a los sorteos que quedan es al menos $K(R)/K(B)\gg\log R/L$ por la serie armónica hasta $R$ y §2. La esperanza final es $\gg N/L$. Cambiar una coordenada modifica a lo sumo $c_q=2(N/q+1)$ indicadores. La suma de $c_q^2$ es $O(N^2/R+B)=O(N^2/R)$. Al revelar las variables, la diferencia de esperanzas condicionales tiene media condicional cero y módulo $\le c_q$. Por la cuerda de la exponencial entre $\pm c_q$ su momento exponencial es $\le\cosh(sc_q)\le e^{s^2c_q^2/2}$. Multiplicar los límites condicionales y optimizar Markov da probabilidad $\le\exp(-cL^6)$ de perder la mitad de la esperanza. El cálculo es uniforme en los dígitos condicionados y se puede descondicionar por separado para cada bloque. La suma de los fallos sobre $\sum_iJ_i\ll M^{1/2-\delta/4}L$ tiende a cero. Esto verifica (30a) con una sola elección de clases bajas.

### 9.2. Incidencias e incompatibilidad

Los perfiles de distintos $i$ son disjuntos, ya que $i<B$ y las valuaciones bajas lo determinan. Por (6) hay un primo $\sqrt M<K_0\le M^{1/2+\delta/8}$. En cada bloque caben $K_0$ reservas distintas porque $M^{\delta/8}/L\to\infty$. Su número total es $O(M^{1-\delta/8}L)=o(M)$. Se pueden asignar rectas afines distintas sobre $\mathbb F_{K_0}$ a todos los primos altos. Dos filas que comparten un sitio deben usar el mismo $i$, el mismo bloque y el mismo valor de las rectas. Dos rectas distintas coinciden a lo sumo en un argumento y los índices son distintos en el cuerpo porque $H<K_0$. Cada $x_{p,i}$ es del bloque de $ip$, luego $|x_{p,i}-ip|\ll iM^{1/2+\delta/4}\le ipM^{-3\delta/4}$. El perfil es el de $i$ incluso para potencias.

Para un único alto $p$ a exponente uno y cualquier $d$ bajo, $I_{pd}$ acierta exactamente en los índices divisibles por $d$, en número $\lfloor\lfloor M/p\rfloor/d\rfloor$. Los productos con dos altos distintos superan $M$ y tienen a lo sumo un acierto. Los que contienen una potencia alta de orden al menos dos no llegan a acertar, por definición, y su piso es cero. Solo con primos bajos se aplica el resto chino. Esto da (29a) y (29b) para todos los productos.

**Precisión sobre el orden.** El enunciado permite enumeraciones desordenadas. Aun si se pidiera únicamente que el conjunto de sitios de cada fila larga fuera una clase verdadera, la cota de distancia de (29b) fija el orden de los primeros $\lfloor R\rfloor$ índices. En efecto, sea $\omega_M=C M^{-3\delta/4}$ una cota relativa uniforme. Para $i\le R$ y cualquier $j>i$,
$$
 x_{p,j}-x_{p,i}\ge p\big((i+1)(1-\omega_M)-i(1+\omega_M)\big)>0
$$
eventualmente, porque $R\omega_M\to0$. Hay filas con al menos $R$ aciertos por (6) en $B<p\le M^{3/5}$. Si una de ellas fuese una clase, a esos índices les corresponderían $r+p(i-1)$ con $1\le r\le p$. Para $i=q\le R$ primo impar, el perfil exige $q\mid r-p$. El producto de esos impares excede $M$, pues la suma de $\log q$ en $(\sqrt R,R]$ es $\ge\sqrt R(\tfrac12\log R+O(1))>L$. Queda $r=p$, incompatible con $r+p\equiv1\bmod2$ en $i=2$. Así la objeción del §9.4 persiste si se permite reordenar.

### 9.3. Coste de la cola

Los múltiplos de los primos de $(M^{1/4},\sqrt M]$ dejan más de $0{,}530M$ sitios libres por el mismo truncamiento que en §7. Los errores en las parejas divididos por $M$ son $O(\pi(\sqrt M)^2/M)=o(1)$ y las ternas de producto $>M$ no aportan nada. En las restantes se usa la cota superior por el recíproco del producto. En los sitios libres, ignorando por ahora $q\le R$ y los altos, la probabilidad de coste $\le v$ para $0<v\le1/4$ es al menos la de evitar $(\sqrt M,B]$ y tener producto pequeño hasta $M^{1/4}$. Para minorar esta segunda probabilidad se pueden **añadir** Bernoulli hasta $R$. Se alcanza $vL/K(M^{1/4})$ por la agrupación por radical. La pendiente resultante sobre todo $I$ es al menos
$$
 \frac{4\cdot0{,}530}{1{,}79\cdot1{,}01}>1{,}17 .
$$
La misma concentración, esta vez con $N=M$, da las cuotas a la vez en una malla finita con margen. Restaurar los primos hasta $R$ cuesta en media $O(\log R/L)=o(1)$ y se absorbe por Markov tomando $v$ ligeramente menor. Los altos afectan a lo sumo a las reservas. Como $1{,}17/4>0{,}29$, integrar $r/1{,}17$ hasta $t$ da $50t^2/117$ en (29c). Se eligen $\lfloor tM\rfloor$ sitios. Para cada $t$ fijo cada malla da una prueba eventual, luego minimizar por tamaño o elegir mallas cada vez más finas da una sucesión de tablas. No se requiere uniformidad en $t$ que dependa de $M$.

## 10. Segunda tabla entera

La diferencia decisiva en §10 es que cada fila alta comienza realmente en los múltiplos de $p$ y (31) preserva su historial en el orden de los índices. Fijo $\sigma=\delta/2$, $\xi=\sigma/4$, $\Delta=\lfloor M^{1/2+\sigma}\rfloor$, $W=\operatorname{mcm}(1,\ldots,\lfloor L/\log L\rfloor)$ y, **antes** de la construcción, a lo sumo $M^\xi$ cortes enteros $\mathcal E$ con $0,M$ incluidos. Aquí $W$ se refiere al módulo de §10 del autor. Se tiene $W=M^{o(1)}$ por la suma de $\log q$ de §2 y las potencias superiores hasta $L/\log L$.

Al añadir un dígito a las clases bajas se evita todo $I$, pues $q^{h_q}>M$. Los primeros $h_q$ dígitos permanecen iguales. Para $D_0(x)=\prod_{q\le B}q^{v_q(x-z_q)}$ y $D_R(x)=\prod_{q\le R}q^{v_q(x-z_q)}$, (10) controla las potencias por $O(1/L)$ en media normalizada y la de $\log D_R/L$ es $o(1)$. Así $D_R>M^\xi$ afecta a $o(M)$ sitios y la cuenta de §9.3 con margen da (33) para $D_0$. En los sitios activos $D_0\le M^{1/4}$, ningún factor pertenece a la franja determinista superior.

### 10.1. Pérdidas y encuentros repetidos

Excluir los $p>B$ que dividen algún $E+j$, $E\in\mathcal E$, $1\le j\le\Delta$, cuesta a lo sumo $|\mathcal E|\Delta M/B=O(M^{1-\delta+\sigma+\xi})=o(M)$ aciertos porque $B^2>M+\Delta$. Antes de mover, los aciertos altos son disjuntos. De los activos restantes con $D_R\le M^\xi$ formo celdas según bloque de longitud $\Delta$, perfil $d=D_0$ y resto módulo $W$. Hay $O((M/\Delta)M^{1/4}W)=o(M)$ celdas. Las menores que $\Delta/(d M^\xi)$ contienen en total $O(M^{1-\xi}W\sum_{d\le M^{1/4}}1/d)=o(M)$ aciertos. Las celdas del último bloque, posiblemente más corto, admiten el mismo descarte.

En las demás, cada fila figura a lo sumo una vez. Agrupar tras permutaciones uniformes independientes en grupos de tamaño $T_0=\lceil L\rceil$ salvo el último de cada celda usa $o(M)$ destinos al tomar el sitio mínimo. El desplazamiento es a la izquierda, menor que $\Delta<p$, y conserva el perfil completo y el resto módulo $W$. El orden queda fijado porque dos sitios de una fila distaban al menos $p$.

Sea $Z$ el número de elecciones de un par de filas altas y dos sitios distintos compartidos por ambas. Para (34) fijé $p>p'>B$, $h=\lfloor M/p\rfloor$. A $x=ip$ le corresponde a lo sumo un $x'=i'p'$ a distancia $<\Delta$ por $2\Delta<p'$. Para $j\ne i$ ocurre lo mismo con $y=jp$ e $y'=j'p'$. Las dos posibles reuniones pertenecen a celdas distintas. Las diferencias $D=|x-x'|$, $D'=|y-y'|$ son positivas. Si los perfiles coincidentes son $d,d'$, entonces $d\mid D$, $d'\mid D'$ y $g=(d,d')$ divide $i-j$, porque $g\mid x-y$ y $(p,g)=1$. Esto incluye las potencias.

Para esos perfiles basta exigir las divisibilidades en $x,y$ de los primos sorteados. Las potencias exigidas son menores que $q^{h_q}$, por lo que su probabilidad conjunta por primo es cero o la inversa de la potencia mayor. La parte determinista de cada perfil cuesta a lo sumo $M^\xi$. Se obtiene la cota $M^{2\xi}g/(dd')$ sin suponer independencia entre los dos sitios. Condicionadas las clases bajas, dos entradas de una celda de tamaño $n\ge2$ se reúnen con probabilidad $\le T_0/(n-1)\le2T_0dM^\xi/\Delta$. Para la otra celda se puede multiplicar por la cota análoga porque las permutaciones son independientes. El coste final es a lo sumo $4T_0^2M^{4\xi}g/\Delta^2$ por datos fijados.

Para cada $i$ hay $M^{o(1)}$ elecciones de $d\mid D$ y $g\mid d$. En efecto, para cada $\omega>0$, $j+1\le p^{\omega j}$ si $p\ge2^{1/\omega}$, y para cada uno de los demás primos basta un factor constante. Con $g$ fijado hay a lo sumo $2h/g$ valores de $j\ne i$ y para cada uno $M^{o(1)}$ elecciones de $d'\mid D'$. Esto cancela el factor $g$. Por último,
$$
 \sum_{p>p'>B}h^2\le M^2\sum_{r\le M}1/r,\qquad
 \mathbb EZ\le M^{1-2\sigma+4\xi+o(1)}=M^{1-\sigma+o(1)} .
$$
Deshacer todos los grupos implicados cuesta a lo sumo $2T_0 Z$ aciertos. Por Markov son $\le M^{1-\sigma/2}$ con probabilidad tendente a uno. Como los conjuntos de sitios originales de los grupos son disjuntos y cada destino es uno de ellos, no aparecen intersecciones nuevas. Se conserva (31) y los altos que quedan en activos se concentran en $o(M)$ sitios. Es suficiente para volver a usar (33) y demostrar (29c). Los altos en sitios inactivos pueden seguir dispersos.

### 10.2. Extremos de intervalos

Los productos exclusivamente bajos cumplen (32) por el resto chino. Una potencia alta de orden al menos dos no tiene visitas y dos primos altos distintos se reúnen a lo sumo una vez, con producto $>M$. Para un solo alto $p$ y un producto bajo $d_0$, la progresión original de módulo $d=pd_0$ está contenida en los múltiplos de $p$. Por (31) se transporta exactamente con sus índices. Si la fila se mueve, para cada $E\in\mathcal E$ ningún múltiplo de $p$ cae en $(E+kd,E+kd+\Delta]$ porque ello implicaría $p\mid E+j$ con $1\le j\le\Delta$. Por tanto los aciertos permanecen en los mismos bloques $(E+kd,E+(k+1)d]$, incluso si antes coincidían con el extremo derecho. Cada bloque completo contenido en $I$ conserva una visita, cada fragmento a lo sumo una. Desde cualquiera de los dos extremos fijos se toman bloques completos y a lo sumo un fragmento, lo que prueba (32) aun cuando $d>M$. Restar dos prefijos conserva error estricto menor que dos.

En la franja $M^{4/5}<p\le M^{5/6}$ hay $(\log(25/24)+o(1))M$ sitios originales distintos. En $ip$, $i\le M^{1/5}$, faltan todos los factores de $(M^{1/4},\sqrt M]$. La prueba de §9.3 restringida a este conjunto fijo de densidad positiva deja una proporción positiva de activos, usando $v=1/8$ y absorbiendo los pesos pequeños y potencias hasta $1/4$. Se puede exigir este suceso junto con los demás. Si las filas finales fuesen clases reales, sus índices ordenados serían $r+p(i-1)$. Hay al menos $R$ índices por fila en esa franja. Por (31) los índices $i=q$ para todos los impares primos hasta $R$ fuerzan $r=p$. Esas filas volverían a ser disjuntas y no podrían concentrar una cantidad lineal de aciertos en $o(M)$ sitios.

En un ensayo finito de parámetros adaptados con $M=721$, $B=53$, $\Delta=24$, $W=6$ y $\mathcal E=\{0,360,721\}$, la fila de $59$ conserva las visitas bajas y tiene aciertos en $177$ y $218$. En $(176,235]$ cuenta dos en longitud 59. Ningún extremo está prefijado. El chequeo de todos los extremos opuestos para los tres cortes muestra que (31) y los redondeos desde esos cortes, por sí solos, no garantizan los mismos redondeos en intervalos arbitrarios.

## 11. Identificación del coeficiente límite

Vuelvo a clases auténticas sobre $I$. Para $0<a<1$, $S_M(a)$ es la máxima proporción libre de $(M^a,M]$ y $S(a)=\limsup_M S_M(a)=1-F_{a,1}$. Para $0<s<1$, $P_M^0(s)$ es la máxima proporción de sitios con $V\le s$ y $P(s)=\limsup_M P_M^0(s)$. Escribo $C_a=S(a)/(a e^{\gamma_{\rm E}})$ y $C_*=\sup_{0<a<1}C_a$.

### 11.1. Las dos constantes de (39)

Para $Y\to\infty$ y $u$ en un compacto de $[0,\infty)$, excluir los primos $>Y$ de la suma armónica hasta $Y^u$ repite (24) con coeficientes $(-1)^j/j!$ en vez de $(-2)^j/j!$. Al dividir por $\log Y$ se obtiene $\int_0^u\rho(v)\,dv$. Para productos libres de cuadrados con todos sus factores $>Y$, sumar directamente los recíprocos de las tuplas y dividir por $j!$ da $Q(u)$ de (38). Las caras de suma fija tienen medida nula para $j\ge1$. El producto vacío da uno, también en $u=0$. En ambos casos la monotonía de las acumuladas y la continuidad de los límites dan uniformidad por mallas. En la segunda suma incluir las potencias cambia a lo sumo $O_U((1+\log Y)\sum_{j>Y}j^{-2})=o(1)$ para $u\le U$.

La cola normalizada de los lisos por encima de $Y^U$ es $O(1/U)$ por la esperanza de §6 y $K(Y)\ll\log Y$. Por tanto $\lim K(Y)/\log Y=\int_0^\infty\rho$. Para identificar la constante, sea $A(w)=\int_0^\infty e^{-wr}\rho(r)\,dr$. El decaimiento factorial permite integrar por partes la ecuación de Dickman, obteniendo $wA'(w)=(e^{-w}-1)A(w)$. Como $wA(w)\to1$ por $\rho=1$ hasta 1, se sigue
$$
 \log A(0)=\lim_{n\to\infty}
 \left(\int_0^n(1-e^{-w})\,dw/w-\log n\right)=\gamma_{\rm E}.
$$
En la última igualdad se sustituye $e^{-w}$ por $(1-w/n)^n$. La integral se vuelve $H_n$ por la serie geométrica. El error tras dividir por $w$ está acotado por uno hasta 1 por Bernoulli, y por $e^{-w}/w$ después. La convergencia dominada se aplica extendiendo la diferencia por cero fuera de $[0,n]$.

Separar cada entero en su parte lisa y su parte con todos los primos $>Y$ da, por las dos convergencias anteriores,
$$
 u=\int_0^u\rho(v)Q(u-v)\,dv .
$$
Se puede sustituir primero la acumulada de la segunda parte por su límite uniforme y después integrar la función continua resultante contra la medida de la primera parte. Se conserva el átomo del producto uno en la segunda acumulada. Por monotonía de $Q$, aplicando la identidad en $u$ y $u+w$,
$$
 u e^{-\gamma_{\rm E}}\le Q(u)\le (u+w)/\int_0^w\rho(v)\,dv .
$$
Con $w=\sqrt u$ queda $Q(u)/u\to e^{-\gamma_{\rm E}}$. No se usa un teorema externo de distribución de lisos.

### 11.2. Una misma asignación en los cuantiles

Para $0<a<b<1$ la compleción aleatoria desde $b$ hasta $a$ da $S(a)\ge(a/b)S(b)$ y sortear toda la franja da $S(a)\ge a$. Completando hasta 2 en una asignación óptima queda un conjunto admisible de tamaño medio $MS_M(a)/K(M^a)$. Los primos $>M$ omiten algún resto automáticamente. Por (39), $C_a\le\kappa$ y $C_a$ crece débilmente al bajar $a$. Así $C_*=\lim_{a\downarrow0} C_a\le\kappa$.

En una subsucesión con $S_M(a)\to S(a)$ se conservan los sitios libres y se eligen las clases inferiores para minimizar costes. Para $0<v\le a$ el producto de aciertos bajo $M^a$ es $\le M^v$ con probabilidad $\ge vL/K(M^a)$ por la suma por radicales. Omitir los primos hasta $R=L^8$ solo mejora esta cota. Para los restantes, la concentración del §9.1 de este dictamen aplicada con $N=M$ a los sitios libres originales permite una elección simultánea en una malla finita. Restaurar los primos hasta $R$ cuesta peso medio $o(1)$ independientemente de las clases, luego se puede tomar un margen inferior en $v$ y usar Markov, también en $v=a$. Se alcanza $P(v)\ge C_a v$. Para $t<C_a a$ se integran cuantiles por la derecha usando **la misma elección** en cada malla. Se obtiene $G_-(t)\le t^2/(2C_a)$. El sentido del límite es el inferior por haber elegido una subsucesión. Conocer por separado los máximos $P(v)$ no habría autorizado esta integración.

### 11.3. Sentido inverso y orden de límites

Para $s$ fijo y $0<a<\min(s,(1-s)/2)$, en cualquier asignación separo los sitios de $V\le s$ por el producto exacto $d$ de sus aciertos en $(M^a,M]$. Se tiene $d\le M^s$. Cada grupo se incluye en una progresión de paso $d$ con $H=M/d+O(1)$ índices. Para cada $M^a<q\le H$ que no divide a $d$, los índices del grupo evitan una clase por invertibilidad de $d$. **Hay que descontar los divisores de $d$.** Sorteando una clase adicional por cada uno en la franja se conserva en esperanza la fracción
$$
 \prod_{\substack{q\mid d\\ M^a<q\le H}}(1-1/q)\ge 1-(s/a)M^{-a}.
$$
Por ello la cuenta multiplicada por esa fracción no excede $H S_H(\beta)$, $\beta=aL/\log H$. Como contraste de esta cuenta finita por perfiles, antes de restringir por $V$ o por el rango asintótico de $a,s$, con $M=9$, corte inferior 2 y clases cero, $d=3$ agrupa $3,6,9$, con $H=3$. Son tres índices y solo dos pueden omitir una clase del 3. La corrección da precisamente dos.

Aquí $H\to\infty$ uniformemente y $\beta$ recorre un compacto de $(0,1)$, pues $\log H/L=1-\log d/L+o(1)$. Para una malla fija redondeo $\beta$ hacia arriba y uso la monotonía de $S_H$. En cada nodo $b$ el límite superior es $\le e^{\gamma_{\rm E}}C_*b$. Pasar a $M\to\infty$ y después refinar la malla da (40) con error $o(1)$ **dentro** del factor $M/d$, uniforme para $a,s$ fijos. Es innecesario suponer continuidad de $S$. La suma recíproca de todos los $d$ es acotada para esos parámetros por (38), luego se puede sumar el error. La medida de los exponentes $\log d/L$ con peso $1/d$ tiene acumulada límite $Q(u/a)$ en $[0,s]$. Por tanto
$$
 P(s)\le C_* e^{\gamma_{\rm E}}a\int_{[0,s]}\frac{dQ(u/a)}{1-u}.
$$
El átomo en cero tiene peso uno antes de multiplicar por $a e^{\gamma_{\rm E}}$. Solo ahora se deja bajar $a$ a cero. Las acumuladas escaladas convergen a $u$ en todo $[0,s]$ por (39) y el integrando es continuo acotado. Queda $P(s)\le-C_*\log(1-s)$.

Para cualquier asignación acoto la media de $(s-V)_+$ por $\int_0^s P_M^0(v)\,dv$. La cota uno permite pasar el límite superior bajo la integral en el sentido de mayoración. Tomando $s=1-e^{-t/C_*}$ se obtiene $G_-(t)\ge t-C_*(1-e^{-t/C_*})$. Esta cota y la de §11.2 cierran (37). Primero al tender $s$ o $t$ a cero con $a$ fijo, y después $a$ a cero, se sigue
$$
 \lim_{s\downarrow0}P(s)/s=C_*,
 \qquad
 \lim_{t\downarrow0}G_-(t)/t^2=1/(2C_*).
$$
Por (17), $C_*\ge1$. En el supremo del §3 se puede tomar ahora $t=C_*s$ en **cada** $s$ pequeño, lo que da el límite exterior ordinario en (13). Esto prueba (36) sin identificar $C_*$ con $\kappa$ ni permutar los límites en tamaño y densidad.

**Dependencia separada.** En [B-367, §§6–7](../../packets/primos_cofactores/informe.md), SHA-256 `a14b16fe087b9d08ee23eed6d2212e370516eadd24ff7bc9ae6c007f865c4af7`, cotejé la definición de $\Gamma(t)$ y el enunciado aplicado en §7.3. Por (5), $\Gamma(t)=G_-(t)$. Si se dispusiera de $\Gamma(t)\le t^2/(2\cdot1{,}16125)$ para todo $0<t\le0{,}18$ bajo $\limsup\varepsilon_n=1/e$, (36) daría $C_*\ge1{,}16125$ bajo la misma hipótesis. Una cota sobre $\kappa$ por abajo, aislada, no permitiría esa deducción. Esta lectura de B-367 es parcial y no valida sus premisas ni sus constantes. Ningún paso anterior de este dictamen las usa.

## 12. Cálculo, reproducción y límites del dictamen

**Certificados numéricos.** Leí el [programa de autor](../../packets/cola_logaritmica/verificar.py) y cotejé sus signos. En la serie con $y=(x-1)/(x+1)$ la cola desde el término 25 está acotada por $2y^{51}/(51(1-y^2))$. En la exponencial para $0\le x\le1$ basta dos veces el primer término omitido después del grado 20. En (17) se multiplica la exponencial por un coeficiente negativo. Usar su cota inferior da la cota superior correcta para el coste. La expresión de (26) requiere en cambio una cota superior de $e^{-t}$.

En mi [control](control.py), SHA-256 `1c0bdf40ad32c3697dfedd343fa910456bbc8d870c64fcca7735672430e6290c`, acoté $\log x$ con $z=1-1/x$ y la suma $\sum_{j=1}^{100}z^j/j$, con resto entre cero y $z^{101}/(101(1-z))$. Para $513$ usé $9\log2+\log(513/512)$. Para $e^x$ invertí los truncamientos alternos de grados 21 y 22 de $e^{-x}$. La comparación integral da $\gamma_{\rm E}\ge H_{512}-\log513>0{,}576$. La razón de (17) en $9/40$ pertenece a $[0{,}581726320025,0{,}581726320026)$ y $0{,}581727<1/(e-1)$. En $1/20$ se obtiene una razón $<0{,}517<e^{0{,}576}/(2(e-1))$. El control comprueba además el margen de (14), los tres nodos de §7, la integral exacta de la inversa por trapecios y
$$
 \frac{50}{117}<\frac1{2\cdot1{,}16125}<0{,}43058 .
$$
Las últimas cinco cifras de la salida positiva son las partes enteras tras multiplicar por $10^{12}$ una minoración de $H_{512}-\log513$, la razón de (17) en $9/40$, la integral de la inversa dividida por $0{,}47^2$, la razón de la tercera línea de (26) en $0{,}47$ y el umbral reducido.

**Alcance de los ensayos propios.** El programa usa solo la biblioteca estándar y no importa código de las fuentes.

* Para $2\le M\le11$ recorre los 3224 centros módulo el producto de primos y los 4092 subconjuntos, con argumentos negativos para las diferencias. Coteja (4)–(5) y la conjugada con el peso sin potencias usando productos enteros. En 12 256 grupos con corte inferior 2 calcula por otro máximo finito la ocupación permitida en los índices. En 346 la supresión del factor de los divisores de $d$ en §11.3 fallaría.
* En 143 ventanas con $M=169,289,529$ contrasta 24 490 productos contando, por un lado, primos exteriores en intervalos de cociente y, por otro, retirando todas las potencias hasta $M$ de cada entero. Se prueba la correspondencia finita. El ahorro de frecuencia de (16) depende de la prueba escrita.
* Se comprueban 1260 coeficientes de convolución con seis $N$, incluida la modificación en sus divisores primos, y 12 descomposiciones de sumas armónicas. Para la criba se cotejan las ecuaciones normales del mínimo de Selberg con cinco exclusiones. Se comprueban los 169 pares del núcleo hasta 19, su reducción exacta, la cancelación formal usando pesos aditivos $\ell(p)=p^2$ y la norma en los 256 patrones. El certificado polinómico se detalla en §5.2.
* Para $M=19$, $D=35$ se verifican cuatro leyes con 26 244 elecciones entre no consultar, exigir acierto y exigir un resto no nulo concreto, usando la simetría en los restos no nulos. Se usan proyecciones en $401\le n\le660$ con y sin signo, diluidas con la ley independiente para asegurar reserva, y resolución triangular de los momentos en orden decreciente. Las otras dos leyes son truncación y concentración de parejas. Los parámetros finitos se escogen para el contraste y no se extrapolan.
* Para el modelo de rectas se usan $M=10000$, $B=700$, $K_0=37$ y un bloque por índice. Se fijan $z_2=1$, los centros impares hasta 13 en cero y los demás bajos en $-q^2-1234$. Las 1104 filas usan 433 sitios y 544 filas contienen restos distintos de su propio primo. En el primo 701 los índices impares primos hasta 13 fuerzan como único origen 701 y el 2 lo impide. Se comprueban los perfiles, las cuentas mixtas y los cortes de dos filas. El tamaño del bloque de este ensayo no prueba la precisión asintótica de (29b).
* Para los movimientos de §10 se usa $z_2=-1023$, todos los centros bajos impares cero, perfiles $\le5$ y grupos de hasta tres entradas en orden de construcción. Dos repeticiones obligan a deshacer cuatro grupos. Aún se ahorran 39 sitios. Para $d=pd_0\le721$ con un único alto, se comprueba $|dN-(b-a)|<d$ para la cuenta $N$ en cada par de extremos ensayado, equivalente a (32). Son 634 638 pruebas contando ambos sentidos y la longitud cero. Para $d>721$ se verifica que dos sitios de la misma fila no compartan un perfil con divisor $d_0$ tan grande, mediante el máximo común divisor de los perfiles. Se comprueba también que dos filas no compartan dos sitios. El caso $(176,235]$ detecta la ampliación ilegítima de los intervalos.

Reproduje bajo Python 3.12.14 los cuatro modos de los ocho programas, con límite individual de 7 segundos y 2 000 000 000 bytes. En las 32 ejecuciones, salida de error vacía, positivo con `CONTROL_OK` y código 0, negativo con `VIOLATION:` y código 10, e igualdad byte a byte entre modos normal y optimizado de cada variante. En la serie el máximo observado fue inferior a 1,77 segundos por ejecución y el máximo de memoria residente de los hijos fue 19 936 KiB. Las huellas de los controles precedentes reproducidos fueron las siguientes.

~~~text
2bb8a669247e71b851d1bc43d952b2ae706c59f7d5981254dd4ed7bef6ecf7e0  research/packets/denominadores_intervalos/verificar.py
2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221  research/packets/umbral_general_lean/verificar.py
6b7d434d2df8a91f020c94b71761074618a45455a1df0b76ae275b21d381e793  research/packets/union_escalas/verificar.py
b1cf35be695c8c600391567150337ff7f1229292ad58c72124610874c4c2c576  research/reviews/lectura_divisor357/control.py
ea08a64ca8f15b015834c16f4b1e9d9fb6ef8f209d80430a231fa1eaae5ef29c  research/reviews/lectura_fraccion356/control.py
edabeab5a749a094a9eea8be5c65ae343e961cfd7a4c6a2507189f927d753d61  research/reviews/lectura_criba339/control.py
~~~

El siguiente bucle en Bash reproduce la batería desde la raíz. El límite de memoria se expresa en KiB.

~~~sh
(
  set -e
  ulimit -v 1953125
  for f in research/packets/{cola_logaritmica,denominadores_intervalos,umbral_general_lean,union_escalas}/verificar.py \
           research/reviews/{lectura_divisor357,lectura_fraccion356,lectura_criba339,lectura_coste366}/control.py
  do
    for opt in '' -O
    do
      timeout 7s python3 -B $opt "$f"
      estado=0
      timeout 7s python3 -B $opt "$f" --self-test || estado=$?
      test "$estado" -eq 10
    done
  done
)
git diff --check
for f in research/reviews/lectura_coste366/{control.py,informe.md}
do
  git diff --no-index --check /dev/null "$f" || test "$?" -eq 1
done
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

Las primeras dos líneas son del autor y las dos siguientes del lector.

~~~text
CONTROL_OK (4092, 3224, 1817) 111 (36, 64) 931 (588, 15) 13446 (411, 92, 141) (56, 149, 13004) (581726320, 428972185, 430069118)
VIOLATION: potencias, cuadrado, núcleo, excepción, cocientes, inversión, pareja, rectas, perfil, repetición, margen
CONTROL_OK (3224, 4092, 12256, 346) (143, 24490) (1260, 12) (169, 256) (14, 8) (4, 26244) (1104, 433, 544, 701) (2, 4, 39, 634638) (576240689378, 581726320025, 428972185388, 430069118527, 430570505920)
VIOLATION: piso, excepción, extremo, átomo, vecino, séptimo, pareja, restos, recta, perfil, repetición, ancla, margen
~~~

Los SHA-256 de las salidas de autor son `d0c519236e46ead34fd67373abd226d00c754e49c5ad5b1013f726d86f6b8ccf` y `cb9c9c12537220f8294f6789c15e3fbc5652b51f04da51a5579dbebfc232892a`. Los del lector son `422d7e9fbb7b28ca88dbae2aff1b29ee83874d27e1e208e093405797fa540aed` y `06fa8a5f53108f26467b0d097002560f2b41868de86587b05f9bd9c05d45c10d`. La huella de la salida positiva del autor coincide con su recibo. En mi control cada una de las trece mutaciones debe fallar por el motivo previsto.

`git diff --check` terminó con código 0. La comparación de cada archivo nuevo con `/dev/null` mediante `git diff --no-index --check` dio código 1 por diferencia de contenido, sin diagnósticos de espacios. `python3 tools/check_public.py` devolvió «3222 archivos, 540 módulos, 336 lemas y objetivos, 227 investigaciones y 5 reservas. Control local OK.» En el cotejo con `main` local `4501007e680d27c6d070815bc4676b4b7b1e6bb6`, versiones 166/15/350, habían avanzado las tareas paralelas. La ficha, las siete fuentes, las dos entradas de autor y los controles antecedentes conservaban el mismo contenido.

**Límites y primer paso siguiente.** Revisé íntegramente el argumento escrito de B-366 y su programa sobre las fuentes señaladas. Las lecturas de antecedentes fuera de la ficha y del historial adicional son parciales. No se ha revisado por esta vía la prueba de B-367, la bibliografía externa ni el núcleo de Lean. Para avanzar en (40) fijaría dos progresiones de pasos distintos $d,d'$ y probaría primero el efecto de imponer, para los mismos primos $q$ coprimos con ambos, $r_d+di_q\equiv r_{d'}+d'j_q\bmod q$ entre los dos índices omitidos. La prueba discriminante debe usar la realización de ambos pasos sobre los mismos sitios. Los historiales de una sola fila y los redondeos desde cortes prefijados ya admiten el ejemplo de §10.
