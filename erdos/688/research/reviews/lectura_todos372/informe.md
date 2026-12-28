# B-372 · Revisión de una traslación sin excepciones

Revisión matemática independiente de Codex, lector `lectura_todos372`, lote 292 del 28 de diciembre de 2026 UTC. Leí íntegramente los §§1–12 del [informe de Codex, lote 289](../../packets/cocientes_sin_excepciones/informe.md) y su [control](../../packets/cocientes_sin_excepciones/verificar.py). Rama `r20/lectura_todos372`, base `b392f174c92cc755aa28d773cf6b69276e5d7e43`, cabeza `1219fc002c2baeb90dfb5c7ec95b8755f38b6245`, versiones 170/15/356. La diferencia entre ambas referencias es la reserva del lote.

## 1. Pregunta de revisión

Fijados $0<a<1$, $0<s<\min(a,1/2)$, $J\ge1$ entero y $0<\lambda<K(a)$, examino si se obtiene, en una misma sucesión de intervalos, el mínimo de §2 junto con (14) y si esto da las implicaciones de §§1 y 10 para el #688. El primer ensayo consiste en calcular el coste de todos los pares $(d,q)$ de (6) sin el peso $1/d$. Una cola de tamaño comparable con la probabilidad favorable al fijar cifras, un condicionamiento que destruyera la ley producto o una inversión de las desigualdades en (17) invalidarían la deducción. El criterio de cierre es reconstruir cada enlace o aislar el primero que falle y delimitar qué se conserva.

**Dictamen favorable como prueba escrita en los dominios de §§1–11, (1)–(18).** Reproduje los controles de §12. La condición nueva sí vale para un solo traslado en cada tamaño de la sucesión. Por ejemplo, si $E=\limsup_n\varepsilon_n=1/e$, para cada $J$ fijo se puede pedir un nivel común **estrictamente mayor** que $1.16125$ para todos los primos hasta $M^{3/20}$ y para los índices cortos, con los cinco promedios de déficit cuadrático respecto de ese nivel tendiendo a cero. El exponente corto puede depender de $J$ y del margen. **Falta excluir** esas sucesiones o probar alguna de las premisas de (18). La cota general del #688 sigue en $1/e$.

Los números de ecuación sin otra atribución remiten a B-372. Para $n\ge2$ tomo $\varepsilon_n$ como el supremo de los cortes $c>0$ en que se logra cubrir $[1,n]$ con una clase por primo $n^c<p\le n$, o cero si no existe tal corte. Todos los intervalos de sitios son de enteros. Llamo $S_M(a)$ a la máxima fracción libre al elegir una clase para cada primo $M^a<p\le M$, $S(a)=\limsup_M S_M(a)=1-F_{a,1}$, $K(a)=e^{-\gamma_{\rm E}}S(a)/a$ y $K_*=\sup_{0<a<1}K(a)$. Coinciden con las definiciones de [B-356](../../packets/umbral_general_lean/informe.md), [B-366 §11](../../packets/cola_logaritmica/informe.md) y [B-368 §9](../../packets/cocientes_simultaneos/informe.md). Para cualquier $\lambda<K_*$ positivo se puede fijar primero un $a$ con $\lambda<K(a)$ y después $s<\min(a,1/2)$ positivo. No se garantiza el nivel exacto $K_*$.

## 2. Optimalidad de los sitios libres y espacio de elecciones

Fijo una sucesión de longitudes y elecciones altas con libres $A\subseteq[1,M]$, $\alpha_M=|A|/M\to\alpha=S(a)$. Para $0<v<u<1$ se tiene $S_M(v)\le S_M(u)$ por supresión. Completar desde $u$ hasta $v$ con una clase uniforme e independiente por primo conserva en media la fracción $\Pi(M^u)/\Pi(M^v)=v/u+o(1)$ de los libres, con $\Pi(y)=\prod_{p\le y}(1-1/p)$. De aquí (1), continuidad de $S$ en el intervalo abierto y monotonía decreciente en sentido amplio de $K$. Sorteando la franja completa se tiene $S(a)\ge a$.

Para $\eta>0$ tomo $0<\gamma<\min(a,(1-a)/2)$ con $a'=a/(1-2\gamma)$ y $S(a')<\alpha+\eta/2$. En un resto $r$ módulo $q\le M^\gamma$ hay $N=M/q+O(1)$ índices consecutivos al renumerar. Uniformemente $N^{a'}\ge M^a>q$ para $M$ grande. Cada primo $N^{a'}<p\le N$ induce un resto ausente en esos índices porque $p$ es de la franja original y $q$ es invertible módulo $p$. Por tanto
$$
 L_q(r)=\frac{q}M|A\cap(r+q\mathbb Z)|\le \frac{Nq}M S_N(a')\le\alpha+\eta.
$$
El límite superior controla **todas** las longitudes suficientemente grandes y $N\ge M^{1-\gamma}-1$. Para $q$ fijo, la media de $L_q$ es $\alpha_M$, así que cada resto converge a $\alpha$. Con $q$ variable solo uso el techo anterior.

Escribo $L=\log M$, $Y=M^a$, $D=\lfloor M^s\rfloor$, $P_y=\prod_{p\le y}p$ y
$$
 Z=\prod_{p\le Y}p^{1+\lfloor L/\log p\rfloor}.
$$
Fijo $-z$ igual al resto elegido en cada primo alto. Una elección uniforme módulo $Z$ da dígitos bajos independientes y admite por el teorema chino de los restos un representante $z\ge0$ con las condiciones altas. Para $d\le M$ con primos hasta $Y$ se cumple $dP_Y\mid Z$, incluidos los factores repetidos. Para $p$ primo, $\Omega(d)=\sum_p v_p(d)$ cuenta los factores con multiplicidad. Las cantidades de (3) y (4) son
$$
\begin{aligned}
 b_z(d)&=\frac{dL}M\#\{1\le x\le M:d\mid z+x,\ ((z+x)/d,P_M)=1\},\\
 V_W(d)&=\frac{d}{M\Pi(W)}\#\{x\in A:d\mid z+x,\ ((z+x)/d,P_W)=1\},\\
 \Delta_W(d)&=\sum_{f\mid d}\mu(d/f)V_W(f),\qquad 2\le W\le Y .
\end{aligned}
$$
Aquí $(m,n)$ denota el máximo común divisor y $\mu$ la función de Möbius. En (4) se tiene incluso igualdad en estos índices, pues cualquier sitio fuera de $A$ tiene un factor alto en $x+z$ que persiste al dividir por $d$. Los grupos que definen $b_z(d)$ son disjuntos por la exactitud de todos los exponentes hasta $M$. Los cocientes evitan cero en esos primos y para $p>M$ el cardinal es menor que $p$.

## 3. Reconstrucción del coste sin pesos

Sea $T(\theta)=M^{-1}\sum_{x\in A}e^{2\pi i x\theta}$. En un período $dP_W$, el núcleo de $V_W(d)$ vale $d/\Pi(W)$ en los $dv$ con $v$ unidad módulo $P_W$ y cero en los demás restos. Para un carácter reducido $h/q$ de $\mathbb Z/Z\mathbb Z$ el coeficiente es $T(h/q)c_W(q/(q,d))$. Aquí $c_W(b)=1_{b\mid P_W}\mu(b)/\varphi(b)$, pues la media de un carácter no trivial en los restos no nulos módulo $p$ es $-1/(p-1)$. Un carácter ajeno al período tiene coeficiente cero. Se incluye $0/1$.

Para $p^i\Vert d$ la diferencia de Möbius resta las dos respuestas locales con exponentes $i$ e $i-1$. Las únicas columnas que pueden aportar, según $v_p(q)$, son

| Primo | $i$ | $i+1$ |
|---|---:|---:|
| $p\le W$ | $p/(p-1)$ | $-1/(p-1)$ |
| $p>W$ | $1$ | $0$ |

En consecuencia $q=db$, $b\mid P_W$, y el factor que multiplica a $T(h/q)$ es exactamente
$$
 c_W(b)\prod_{p\mid d,\ p\le W,\ p\nmid b}\frac p{p-1}.
$$
En particular, si $p$ divide tanto $b$ como $d$ se omite del producto. Para $d=1$ queda el término constante $\alpha_M$ en $q=1$. Para $d>1$ no hay término constante.

Sea $\mathcal D$ la unión de los $d\le D$ con $\Omega(d)\le J$ y todas las potencias primas hasta $D$. El número de primos **distintos** de cada $d\in\mathcal D$ es a lo sumo $J$. En un $q$ fijo, asignar $b$ determina $d$, y
$$
 \sum_{d\in\mathcal D}|\text{factor}|^2\le
 4^J\sum_{b\ge1}\frac{\mu(b)^2}{\varphi(b)^2}.
$$
Para la diferencia de cortes $Y,K$, con $K\ge2$ entero fijo y $Y\ge K$, si $b\nmid P_K$ pero $b\mid P_Y$ se tiene $b>K$. La cola cuesta $O_J(K^{-1/2})$ por la convergencia del producto de $1+\sqrt p/(p-1)^2$. Para $b\mid P_K$ quedan cambios en los primos de $d$ mayores que $K$ aun cuando $b=1$. Por telescopaje la diferencia de los productos es a lo sumo $J2^{J-1}/K$. Su coste cuadrático es $O_J(K^{-2})$ después de sumar sobre $b$.

Sea $E_q=\sum_{h\bmod q,\ (h,q)=1}|T(h/q)|^2$. Los arcos disjuntos de longitud $\ell=\min(1/M,1/Q^2)$ centrados en las fracciones reducidas de denominador hasta $Q$ dan
$$
 \sum_{q\le Q}E_q\le\ell^{-1}\int_0^1|T|^2+2\|T\|_2\|T'\|_2
 \le(\ell^{-1}+4\pi M)|A|/M^2.
$$
En efecto, para cada centro basta la media local de $|T|^2$ más la integral de su variación. Distingo tres rangos.

* Hasta $\sqrt M$ el coste de las frecuencias es $O(1)$ antes de multiplicar por los costes por $q$ ya obtenidos.
* En $Q<q\le\min(2Q,M)$ con $Q\ge\sqrt M$ hay a lo sumo $\tau(q)$ elecciones de $b$, todas mayores que $Q/D$. Por $b/\varphi(b)\le\tau(b)\le\tau(q)$, el coste por $q$ en ambas estimaciones es $O_J(\tau(q)^3 D^2/Q^2)$. Uniformemente $\tau(q)=M^{o(1)}$ por $j+1\le p^{\delta j}$ para los primos suficientemente grandes a cada $\delta>0$ fijo y una constante por cada primo restante. La suma diádica cuesta $M^{o(1)}D^2/M=o(1)$.
* Para $q>M$, al añadir las fracciones no reducidas, la ortogonalidad da $E_q\le q|A|/M^2$. Todos los sitios son distintos módulo $q$. Sumando ahora por $d,b$ y mayorando después por todos los $d\le D$ queda un coste
$$
 \ll_J \frac{D^2}{M}\prod_{p\le Y}\left(1+\frac p{(p-1)^2}\right)
 \ll_J D^2L/M=o(1).
$$
El último producto es $O(\log(2Y))$ por Mertens. Es importante usar la cota $2^J$ **antes** de ampliar el sumatorio en $d$.

Parseval respecto de $z$ da (5), con constantes principales independientes del corte fijo $K$. Los errores de los dos últimos rangos exigen el margen $s<1/2$ en esta prueba.

## 4. Las potencias y la aproximación simultánea

Tras fijar los otros primos, sea $\mathcal F_i$ la información de los primeros $i$ dígitos de $z$ en base $p$. Una comprobación directa de la filtración consiste en poner
$$
 X_i=\frac{p^i}{M\prod_{r\le W,\ r\ne p}(1-1/r)}
 \#\{x\in A:p^i\mid x+z,\ r\nmid x+z\ \text{para cada primo }r\le W,\ r\ne p\}
$$
con producto sobre primos. Es martingala por refinamiento de clases. Se tiene
$$
 V_W(p^i)=X_i-\frac{1_{p\le W}}{p-1}(X_{i+1}-X_i).
$$
Por eso $\Delta_W(p^i)=V_W(p^i)-V_W(p^{i-1})$ es $\mathcal F_{i+1}$-medible y de media cero dada $\mathcal F_{i-1}$. Esto permanece cierto para la diferencia entre cortes. Las contribuciones consecutivas pueden tener covarianza no nula. Para un solo corte con $p\le W$, al escribir $D_i=X_i-X_{i-1}$ se tiene $\Delta_W(p^i)=(pD_i-D_{i+1})/(p-1)$. Por ortogonalidad de los $D_i$, la covarianza con $\Delta_W(p^{i+1})$ bajo esa misma ley es $-p\mathbb E[D_{i+1}^2]/(p-1)^2$.

Separando paridades, la información al terminar el índice anterior de cada paridad es precisamente la requerida. Para una de las sumas parciales martingala $U_j$, al detener en el primer $|U_j|>t$ se obtiene $t\Pr(U^*>t)\le\mathbb E(|U_{\rm fin}|1_{U^*>t})$, con $U^*=\max_j|U_j|$. Integrar en $t$ y usar Cauchy da $\|U^*\|_2^2\le4\|U_{\rm fin}\|_2^2$. Por ortogonalidad dentro de cada paridad y $|u+v|^2\le2(|u|^2+|v|^2)$ sale (7) tras promediar y sumar en $p$.

Si $\delta_d=\Delta_Y(d)-\Delta_K(d)$, para $\Omega(d)\le J$ basta exigir $|\delta_f|\le\epsilon/2^J$ en todos los divisores $f$ porque $\tau(d)\le2^J$. Para las potencias se añade el máximo de (7) con tolerancia $\epsilon/2$, reservando $\epsilon/2$ para $d=1$. La probabilidad de fallo de (8) está acotada por
$$
 \frac{4^J+32}{\epsilon^2}\sum_{d\in\mathcal D}\mathbb E|\delta_d|^2.
$$
Esto evita toda pérdida por el número de exponentes por primo.

## 5. Fijación de las cifras y cargas de las incidencias

Escojo $0<\epsilon<\alpha/5$ con $(\alpha-4\epsilon)e^{-\gamma_{\rm E}}/a>\lambda$. Sea $D'=\lfloor M^\sigma\rfloor$ con $0<\sigma<s$ a precisar y $t=\epsilon/2^{J+1}$. Para todo $K$ fijo, $|V_K(1)-\alpha|\le\epsilon/2$ uniformemente para $M$ suficientemente grande por los restos de módulo $P_K$. En la lista (10) se prohíben $|\Delta_K(d)|>t$ para $2\le d\le D'$, $\Omega(d)\le J$ y, por separado, la caída de algún $V_K(p^j)$ por debajo de $\alpha-\epsilon$ para $p^j\le D'$. Evitar la lista implica la primera línea de (9) por inversión. El primer grupo cuesta en suma de probabilidades a lo sumo $t^{-2}\sum_{\mathcal D}\mathbb E|\Delta_K|^2$ y el segundo a lo sumo $32\epsilon^{-2}$ veces la misma energía por (7). No se necesita que la suma sea menor que uno.

### 5.1. Primeros primos

Se fijan primero las coordenadas hasta $K$. Cada prohibición $E$ toma como soporte $S_E$ los primos aún libres que dividen su índice. En la prueba de potencias el soporte es vacío o consta solo del primo considerado. En efecto, $V_K(d)$ depende únicamente de $z\bmod dP_K$. Se usan a lo sumo $J$ coordenadas y, para $p>K$, solo hasta el último dígito con $p^j\le D'$. Los sucesos se consideran con sus índices, aunque algunos coincidan.

Elijo $u>0$ con $2^{J+1}u<t$ y $4u<\epsilon$, y escribo $B=P_K^{J+1}$. Si $\Omega(d)\le J$ y todos los primos de $d$ son $\le K$, entonces $dP_K\mid B$. Cada $V_K(f)$ para $f\mid d$ es una media de densidades en ese módulo fijo y vale $\alpha+o(1)$. Así la diferencia queda por debajo de $t$ para $d>1$.

Para $p\le K$ y $B_p=P_K/p$ se siguen, para cada resto $r\bmod B_p$, los valores de $L_{p^jB_p}$ en $-z\bmod p^j,r\bmod B_p$ hasta **una cifra más** que el último exponente pedido. Su media sobre los hijos es exactamente el padre. El techo es $\alpha+\eta$ por (2) con los parámetros de abajo y el inicio es $\ge\alpha-\eta$ por convergencia para módulo fijo. Restando la martingala del techo y deteniendo en el primer descenso por debajo de $\alpha-u$ se acota su probabilidad por $2\eta/u$. Si el padre es bueno, la media de los $p-1$ hijos distintos de la clase que continúa $-z$ es al menos
$$
 \frac{p(\alpha-u)-(\alpha+\eta)}{p-1}\ge\alpha-3u
$$
para $\eta<u$, incluido $p=2$. La exclusión de esa clase impone el exponente exacto. Promediando en los $r$ permitidos se obtiene la cota para $V_K(p^j)$. Se exige la garantía para todos los $r$ antes de saber cuáles están permitidos. El coste total de fallo es $\le 2\eta\sum_{p\le K}B_p/u$, que se puede hacer $<1/8$.

### 5.2. Una elección adaptativa

Dado un historial exacto $F$, pongo $v_E=\Pr(E\mid F)$, $\ell(p)=\sum_{E:p\in S_E}v_E$ y $\Phi=\sum_E2^{|S_E|}v_E$. Justo después de los primos pequeños la esperanza de $\Phi$ es a lo sumo $2^J$ veces el coste de (10), por la ley de la esperanza total. Puedo tomar $C\ge1$ dependiente solo de $J,\epsilon$ con $\Pr(\Phi>C)\le1/8$ para todo $K$ fijo y $M$ suficientemente grande en función de él. Con probabilidad $\ge3/4$ valen ambas garantías iniciales, incluida la ausencia de prohibiciones verdaderas ya determinadas.

Se toma el menor $p>K$ libre con $\ell(p)\ge g=1/(8J)$ mientras exista. Al revelarlo,
$$
 \mathbb E(\Phi'\mid F)
 =\Phi-\sum_{E:p\in S_E}2^{|S_E|-1}v_E\le\Phi-g.
$$
Esta igualdad incluye los sucesos cuyo soporte se vacía. Como $\Phi\ge2g$ y $\Phi'\ge0$, la probabilidad de $\Phi'\le\Phi-g/2$ es al menos $g/(2\Phi-g)\ge\rho=g/(2C)$. Un descenso del potencial puede coexistir con una prohibición cierta. Hay que excluir ese caso de manera adicional.

Para ello tomo $H=\lceil2C/g\rceil+1$, $R>\max(2,4B(H+1)^J/\rho)$ y $0<\eta<u/R^H$ suficientemente pequeño también para §5.1. Elijo $\gamma$ por (2) y $0<\sigma<\min(s,\gamma/3)$. Así $KB(D')^2\le M^\gamma$ eventualmente. Después de $i$ revelaciones adicionales conservo (11) con $u_i=\eta R^i$. Para $i=0$ basta el módulo fijo $B$. Para cada $e\le D'$ formado con los primos ya revelados después de $K$, $\Omega(e)\le J$, y cada $r\bmod B$, la nueva coordenada refina el módulo $Be$ a $Bep^j$, $p^j\le D'$. Puede ocurrir $ep^j>D'$, de ahí la reserva para $(D')^2$. El inicio es $\ge\alpha-u_i$ y el techo es el mismo que antes. La probabilidad de bajar de $\alpha-u_{i+1}$ en algún nivel es $\le(\eta+u_i)/u_{i+1}\le2/R$. Hay a lo sumo $B(H+1)^J$ pares, pues $J$ factores ordenados entre los primos revelados y el uno representan todos los $e$. El fallo conjunto cuesta $<\rho/2$.

Para comprobar el efecto sobre los recuentos, si $f\mid d$ ya determinado, $\Omega(d)\le J$, escribo $f=f_0e$ con $f_0$ formado por los primos hasta $K$. Para cada unidad $v\bmod P_K$ el sumando que se promedia en $V_K(f)$ vale exactamente
$$
 L_{fP_K}(-z+fv)
 =\frac{f_0P_K}{B}
 \sum_{\substack{r\bmod B\\r\equiv -z+fv\bmod f_0P_K}}
 L_{Be}(r\bmod B,-z\bmod e).
$$
Se usan $f_0P_K\mid B$ y $(B,e)=1$. No hace falta que $f_0$ sea coprimo con $P_K$. Por (11) y (2) el error es a lo sumo $u$. Esto da $|\Delta_K(d)|\le2^J u<t$ para $d>1$. Para todas las potencias del nuevo primo basta la trayectoria que partió de $e=1$, aun cuando $j>J$. Se cierran así todas las prohibiciones que acaban de quedarse sin soporte.

La probabilidad condicional de conservar las garantías y bajar $\Phi$ en $g/2$ es al menos $\rho/2$ en cada paso. No caben $H$ descensos. Para una rama que termina antes basta contar los pasos restantes con probabilidad uno. Cada elección del primo se decide con los datos ya fijados. En un historial exacto las coordenadas no observadas conservan su distribución independiente, pues las pruebas para aceptar los pasos anteriores ya se deciden con ese historial.

### 5.3. Lema local y prolongación hasta $D$

Al detenerse, las prohibiciones de soporte vacío ya son falsas. Las demás tienen $v_E<g$ y la suma de las probabilidades de sus vecinas, los demás sucesos cuyos soportes cortan $S_E$, no supera $\sum_{p\in S_E}\ell(p)\le Jg=1/8$. De aquí
$$
 \prod_{E'\sim E}(1-2v_{E'})\ge 1-2Jg=3/4.
$$
Para condicionar $E$ a evitar una lista $T$ de otros sucesos, primero se evita a los no vecinos. Toda esa familia depende de variables ajenas a $S_E$, así que $v_E$ no cambia. Al añadir los vecinos uso inductivamente la cota condicional $2v_{E'}$ al evitar cada vecino tras una lista más corta. De este modo
$$
 \Pr\left(E\ \middle|\ \bigcap_{E'\in T}\overline{E'}\right)
 \le \frac{v_E}{\prod_{E'\in T,\ E'\sim E}(1-2v_{E'})}\le 2v_E.
$$
Los factores son positivos. Por la regla de la cadena, evitar la lista completa tiene probabilidad al menos $\prod_E(1-2v_E)\ge e^{-4C}$, usando $\sum_Ev_E\le\Phi\le C$. Queda (12) con $c_0=\tfrac34(\rho/2)^H e^{-4C}$ independiente de $K$.

Para (13) vuelvo a la **ley original** y condiciono solo en las coordenadas hasta $K$ y los dígitos de $p>K$ hasta $p^j\le D'$. El éxito corto es medible en este prefijo. La prueba anterior ya estableció su probabilidad. Para los fallos hasta $D$ por primo $p>K$ llamo $q_p$ a sus probabilidades dado el prefijo. Por (5), (7) y la cota de $V_K(1)$ se tiene $\mathbb E\sum q_p\le C'$ con $C'$ independiente de $K$. Por Markov queda probabilidad $\ge c_0/2$ de éxito corto con $\sum q_p\le2C'/c_0$.

En cada uno de esos prefijos $V_K(p^j)$ es martingala en los dígitos restantes del primo, porque $p>K$. El último nivel visto es $\ge\alpha-\epsilon$, incluso en $j=0$ si $p>D'$. La cuenta bruta es $\le M/p^j+1$, por lo que el techo normalizado es $B_0=2/\Pi(K)$. Deteniendo en el primer fallo bajo $\alpha-2\epsilon$ o en el último exponente se deduce
$$
 1-q_p\ge\frac{\epsilon}{B_0-\alpha+2\epsilon}\ge\epsilon\Pi(K)/2 .
$$
Si ya se vieron todas las cifras pertinentes, $q_p=0$. En los demás casos las prolongaciones son independientes entre primos dado el prefijo. Los $q_p>1/2$ son a lo sumo $4C'/c_0$. Para los restantes vale $1-q_p\ge e^{-2q_p}$. Así la probabilidad de ambas líneas de (9) es al menos
$$
 c(K)=\tfrac12 c_0 e^{-4C'/c_0}\big(\epsilon\Pi(K)/2\big)^{4C'/c_0}.
$$

El orden importa. Primero se acotan $C,C',H,\rho,c_0$ sin depender de $K$. Por Mertens, $K^{-1/2}=o(c(K))$. Se fija $K$ grande para que el término principal de fallo de (8) cueste menos de $c(K)/4$. Luego se fijan $R,\eta,\gamma,\sigma$ y por último se hace crecer $M$. El fallo total cuesta $<c(K)/2$. En la intersección se tiene $V_Y(d)\ge\alpha-3\epsilon$, de modo que (4) y $L\Pi(Y)\to e^{-\gamma_{\rm E}}/a$ dan un margen fijo sobre $\lambda$.

En particular, en esos mismos traslados vale $b_z(d)\ge\lambda$ en
$$
 \{d\le M^\sigma:\Omega(d)\le J\}
 \ \cup\ \{p^j\le M^\sigma:j\ge1\}
 \ \cup\ \{p^j\le M^s:p>K,\ j\ge1\}.
$$
Aquí y en adelante $p$ es primo. Todos los primos hasta $M^s$ están incluidos eventualmente, ya que $M^\sigma\ge K$. Para bases $p\le K$ no se pide el tramo adicional de potencias.

## 6. El mismo traslado y los cinco pesos

Escribo $H_j=\sum_{i=1}^j 1/i$. Con la misma $D$ de §2, el peso que multiplica a $(\lambda-b_z(d))_+^2$ en (14) es
$$
 \nu_M(d)=1_{d\le D}\left(\frac1{d^2}+\frac1{dH_D}+\frac1D+
          \frac{1_{d\ {\rm primo}}}{\pi(D)}\right)
   + \frac{1_{\{d\le M/L^2,\ p\mid d\Rightarrow p\le M^s\}}}{dL}.
$$
Se pide que la suma de esos defectos ponderados tienda a cero. Cotejé la aplicación de [B-368 §§4–5 y 8.1](../../packets/cocientes_simultaneos/informe.md) y su [dictamen](../lectura_cocientes368/informe.md). Para su corte auxiliar fijo $K_1$ se condiciona en $z\bmod dP_{K_1}$ **por sumando**. Escribir $z=z_0+dP_{K_1}t$ deja $t$ uniforme módulo $P_Y/P_{K_1}$. Incluso con $p\mid d$, $K_1<p\le Y$, el cociente avanza en $P_{K_1}t$ y queda un dígito libre. Para dos índices a distancia $j>0$, el factor de probabilidad conjunta respecto del producto es $\le1$ si $p\nmid j$ y $p/(p-1)$ en otro caso. Desarrollar estos últimos factores y contar las parejas de distancia múltiplo de $r$ da la cota (13) de B-368 para la varianza dividida por el cuadrado de la probabilidad individual. Tras normalizar en $V_Y$, la diagonal es $O_{K_1,a}(dL/M)$ y el resto $O(1/(K_1\Pi(K_1)^2))$. En el soporte largo, $dL/M\le1/L$. La restricción $s<1/2$ se usa en los denominadores del peso corto. Este paso funciona también para $a\ge1/2$.

Para verificar la esperanza completa sin intercambiar la condición de éxito con ese condicionamiento individual, la reconstruí también directamente desde los coeficientes previos a la diferencia de Möbius. Para un peso $w$ de §9 del autor,
$$
 \mathbb E\sum_d w(d)|V_Y(d)-\alpha_M|^2
   =\sum_{q\ge2} E_q W(q),\qquad
 W(q)=\sum_d w(d)c_Y(q/(q,d))^2.
$$
Para todo $q$, la ortogonalidad sin reducción y la población máxima de una clase dan $E_q\le 1+q/M$. Para cada $q>1$ fijo se tiene $E_q=o(1)$ por los módulos fijos de §2.

* **Peso corto.** Tomo los cuatro sumandos sobre $d\le D$. Tienen masa acotada y los múltiplos de $r>1$ pesan en total $\le\zeta(2)/r^2+2/r+1/\pi(D)$. Para $q$ grande separo $b=q/(q,d)$ a un umbral fijo. Para $b$ bajo el umbral, $q/b\mid d$ y se aplica la cota de múltiplos a cada uno de los finitos valores de $b$. Por encima, $|c_Y(b)|^2$ tiende uniformemente a cero al elevar el umbral. Así $\lim_{Q\to\infty}\limsup_M\sup_{q>Q}W(q)=0$. Junto con los arcos de §3 esto trata $q\le\sqrt M$. Para $q>\sqrt M$ escribo $q=gb$, $g=(q,d)\mid d$. Al usar $E_q\le1+gb/M$ y sumar sin la restricción de coprimalidad residual, por cada $d$ el coste antes del peso es
$$
 \ll \tau(d)(D/\sqrt M)^{1/2} + \frac{L}M\sigma_1(d)=o(1)
$$
uniformemente, donde $\sigma_1(d)=\sum_{g\mid d}g$. Se usaron $b>\sqrt M/D$ y los dos productos de §3.

* **Peso largo.** Pongo $U=M/L^2$, $w(d)=1/(dL)$ en los $d\le U$ cuyos primos son $\le M^s$. La masa es acotada. Los múltiplos de $g$ pesan a lo sumo $H_{\lfloor U\rfloor}/(gL)$. De ahí
$$
 W(q)\ll\frac1q\sum_{b\mid q}\frac{b\mu(b)^2}{\varphi(b)^2}
       \ll \frac{\log(2q)}q .
$$
En bloques $Q<q\le2Q$ hasta $U$ los arcos cuestan $O(\log(2Q)(1/Q+Q/M))$. La suma diádica desde $Q_0$ es $O(\log(2Q_0)/Q_0+\log(2U)U/M)$, dejando los denominadores fijos aparte. Para $q>U$ aplico de nuevo $E_q\le1+gb/M$. La parte de $gb/M$ cuesta $O(M^{-1}\sum_{d\le U}\sigma_1(d)/d)=O(U/M)$ al sumar por divisores. La de $1$ cuesta a lo sumo
$$
 \frac1L \sum_{b\mid P_Y}\frac1{\varphi(b)^2}
    \sum_{U/b<g\le U}\frac{H_{\lfloor U/g\rfloor}}g
 \ll\frac1L\sum_{b\ge1}\frac{\mu(b)^2(1+\log b)^2}{\varphi(b)^2}
 \ll \frac1L.
$$
En efecto, $g>U/b$ acota cada número armónico y la suma de $1/g$ por $1+\log b$.

Esto comprueba la esperanza $o(1)$ de §9 para la suma $\nu_M$ de los cinco pesos, aun con $d>D$. La intersección favorable de §5 tiene probabilidad al menos $c(K)/2$ ahora fija. El error cuadrático medio condicionado a ella sigue siendo $o(1)$ por no negatividad. Hay una elección en la intersección que no supera esa media. Como $\lambda<\alpha_M\Pi(Y)L$ eventualmente, el defecto $(\lambda-b_z(d))_+$ es a lo sumo $L\Pi(Y)|V_Y(d)-\alpha_M|$ en todo el soporte. Esto prueba (14). El mismo razonamiento permite una lista finita prefijada de pesos no negativos que satisfagan la misma cota de esperanza.

## 7. Del mínimo de los cocientes a los cortes del #688

### 7.1. Los dos coeficientes

Para $0<s<1/2$ escribo
$$
 P(s)=\limsup_{M\to\infty}\max_{z\in\mathbb Z_{\ge0}}
                 \min_{p\le M^s,\ p\ {\rm primo}} b_z(p).
$$
El máximo existe para todo $M$ grande por periodicidad módulo el mínimo común múltiplo de los $pP_M$ implicados. Tomo $P_J^+(s)$ con las **cotas en $b_z$** en los tres dominios al final de §5 y (14), permitiendo un $\sigma$ y un $K$ fijos por sucesión. Por §§5–6, para cada $a>s$ con $a<1$, todo nivel positivo $<K(a)$ sirve. Hacer $a\downarrow s$ después de tomar el supremo da $K(s)\le P_J^+(s)$. El mínimo sobre primos y la condición de medias dan respectivamente $P_J^+(s)\le P(s)$ y $P_J^+(s)\le\widehat C_s$. Ya $p=2$ da $P(s)\le C$ porque la longitud para los cocientes es $\lceil M/2\rceil$ y $2\lceil M/2\rceil L/(M\log\lceil M/2\rceil)\to1$. Aquí $C=\limsup_M B^*(M)L/M$ es el coeficiente admisible de [B-367](../../packets/primos_cofactores/informe.md).

La finitud de $C$ también sale de los arcos de §3. Dada una tupla admisible $A\subseteq[1,M]$ de cardinal máximo $B^*(M)$, elijo por el teorema chino de los restos un $r$ que represente una clase ausente por cada primo hasta $\sqrt M$. Para $q\le\sqrt M$ libre de cuadrados, al sumar $e^{-2\pi ihr/q}T(h/q)$ en los $h$ reducidos se obtiene $\mu(q)|A|/M$, por el factor $-1$ en cada primo. Cauchy y los arcos dan $|A|^2\sum_{q\le\sqrt M}\mu^2(q)/\varphi(q)\ll M|A|$. La suma mayoriza $H_{\lfloor\sqrt M\rfloor}$ agrupando por el radical y sumando sin tope las potencias de los primos de cada radical.

Para la otra dirección de (16), fijo $0<v<s$. Los grupos con $d\le D$ de factores hasta $M^v$ evitan simultáneamente los mismos restos $-z$ en la franja $M^v<p\le M$. Por disjunción su fracción total es $\le S_M(v)$. En la suma de $b_z(d)/(dL)$ de esos grupos puedo sustituir $b_z(d)$ por $\lambda$ al minorar con pérdida $o(1)$, por Cauchy con el peso $1/(dH_D)$. Para minorar la masa armónica, sumo en **todos** los enteros de factores hasta $M^v$ con el factor $1-\log d/(sL)$, no positivo para $d>D$. Las series geométricas de los exponentes dan
$$
 \sum_d\frac{1-\log d/(sL)}{dL}
 =\frac{1}{L\Pi(M^v)}
  \left(1-\frac{1}{sL}\sum_{p\le M^v}\frac{\log p}{p-1}\right)
 \longrightarrow e^{\gamma_{\rm E}}v(1-v/s).
$$
Por tanto $K(v)\ge\lambda(1-v/s)$ para cada nivel de las medias. Haciendo $v\downarrow0$ resulta $\widehat C_s\le K_*$. Con la monotonía de $K$ queda $\lim_{s\downarrow0}P_J^+(s)=K_*$ para cada $J$ fijo. El argumento usa el peso armónico. No identifica ese límite para $P(s)$ por sí solo.

### 7.2. Transferencia del perfil

Para $1/2<u<1$, $2\le H\le3$, pongo $a=(1-u)/H$ y $Y=M^a$. En una sucesión que alcanza $S(u)$, de los libres $R$ de la franja alta retengo los $x$ con
$$
 x+h=dq,\quad d\le Y^H,\quad p\mid d\Rightarrow p\le Y,\qquad
 q\ \text{primo},\quad M\le h\le2M-1 .
$$
Como $x+h>M$, necesariamente $q>M^u$, incluso si $d=Y^H$. La representación es única y se permite $q>M$. Para cada $x$, el número de traslaciones válidas se obtiene sumando en $d$ las diferencias de $\pi$ en $(x+2M-1)/d$ y $(x+M-1)/d$. La separación es $M/d\ge M^u$ y ambos extremos están entre $M/d$ y $3M/d$. El teorema del número de primos da uniformemente $(1+o(1))M/(d\log(M/d))$ por sumando.

Rehice el paso armónico de B-367 (6). Al dividir los pesos $1/d$ por $\log Y$ y pasar a $y=\log d/\log Y$, el límite sin restricciones es $dy$. Se excluyen múltiplos de primos mayores que $Y$ y se añaden los de parejas distintas con factor $1/2$ en la suma ordenada. Tres primos mayores que $Y$ exceden ya $Y^3$, y la diagonal añadida cuesta $O(\sum_{p>Y}p^{-2})=o(1)$. Por Mertens, aproximando la región por cajas con fronteras de medida cero, queda la densidad
$$
 \rho(y)=1-\int_{1<t\le y}\frac{dt}t+
  \frac12\iint_{t,w>1,\ t+w\le y}\frac{dt\,dw}{tw},\qquad 0\le y\le H .
$$
Es la función de Dickman, pues $y\rho'(y)=-\rho(y-1)$ en los dos tramos posteriores a uno. La prueba continua $1/(1-ay)$ está acotada por $1/u$. La fracción de traslaciones válidas por sitio converge a $a\int_0^H\rho(y)/(1-ay)\,dy=a e^{\gamma_{\rm E}}D_H(u)$.

Algún $h$ conserva como mínimo la media. En $M^a<p\le M^u$ sus sitios omiten $-h$ y en $M^u<p\le M$ mantienen las clases ausentes de $R$. Antes de toda criba inferior se deduce $S(a)\ge S(u)a e^{\gamma_{\rm E}}D_H(u)$, de donde
$$
 S(u)D_H(u)\le K(a)\le P_J^+(s)\le P(s),\qquad 0<s<a .
$$
Esto verifica (17). Para el paso a $P_J^+$ se puede tomar una sucesión óptima para $S(a)$. No se afirma que la selección intermedia de $R$ sea óptima ni que $h$ sea el traslado final.

### 7.3. Integración sin repetir incidencias

Sea $1/3<g<1/2$ el corte fijo del #688 y sea $H_n$ el número de huecos para una elección de una clase por cada primo $n^g<p\le n$. El redondeo en la suma de aciertos cuesta $\le\pi(n)$ y
$$
 H_n/n=1+\log g+W/n+o(1),\qquad W=\sum_{i=1}^n(D_n(i)-1)_+
$$
para el grado $D_n(i)$. Cobro una unidad por cada primo acertado en $i$ salvo el mayor. En $n^v<p\le n^w$, $g\le v<w<1/2$, pongo $u=w/(1-w)$ y $M=\lfloor n/p\rfloor+1$. La fila $r_p+p(j-1)$, $1\le r_p\le p$, solo puede salir de $[1,n]$ en el último índice $j=M$. Como $p\le n^w\le(n/p)^u\le M^u$, cada primo $M^u<q\le M$ es mayor que $p$ y pertenece a la familia. Induce el resto $1+(r_q-r_p)p^{-1}\bmod q$ en los índices. Si $F_{u,1}\ge f(u)$ se cobran al menos $(f(u)-o(1))M-1$ sitios de la fila. El error es uniforme porque $M\ge n^{1-w}$ y se usa un límite inferior en todas las longitudes. Por Mertens se obtienen al menos $f(u)\log(w/v)$ en el límite inferior de $W/n$ de esta franja. Un mismo socio mayor puede entrar en varias filas, pero se cuenta una sola vez por primo menor y sitio.

Para $u=0.582>1/(e-1)$ se tiene $w=u/(1+u)>v=1/e$. Si $F_{u,1}>0$, el margen positivo permite fijar $g<1/e$ tan próximo a $1/e$ que el límite inferior de $H_n/n$ sea positivo. Esto implica $E\le g$. Así $E=1/e$ obliga a $S(0.582)=1$, como en B-356. Con $H=8/3$ sale $a=627/4000>3/20$. Por el certificado de §9, $K(a)\ge D_{8/3}(0.582)>1.16125$. Se escoge $\lambda$ estrictamente intermedio y §§5–6 dan las tres condiciones de §1 del autor a la vez.

Para los otros cortes uso $H=3$, $u=x/(1-x)$ y $1/3<x\le0.489$. Se tiene
$$
 a=\frac{1-2x}{3(1-x)}\ge22/1533>1/80.
$$
Si $P_J^+(1/80)\le C_0$, o si $P(1/80)\le C_0$, entonces $F_{u,1}\ge1-C_0/D_3(u)$. Cauchy con la medida $\rho(y)\,dy$ y $w_v(y)=\sum_{j=0}^3(vy)^j$ da
$$
 \frac1{D_3(u)}
 \le\frac{\int_0^3(1-y/3+uy/3)w_v(y)^2\rho(y)\,dy}
 {0.561459\left(\int_0^3 w_v(y)\rho(y)\,dy\right)^2}
 \le A_i+B_i u.
$$
Para $v=1/8,1/20$ salen respectivamente $(A_i,B_i)=(0.6458,0.37645),(0.6698,0.34372)$ como mayorantes. Se suman primero franjas disjuntas en una partición fija. Tras pasar al límite inferior en $n$, se afina por continuidad en cada tramo. Para $(x_i,y_i]=(g,0.423],(0.423,r]$ resulta la minoración
$$
 \liminf_n H_n/n\ \ge\
 1+\log r-C_0\sum_{i=1}^2
 \left(A_i\log(y_i/x_i)+B_i\log\frac{1-x_i}{1-y_i}\right).
$$
La tabla de §9 da los tres márgenes. Cada margen positivo impide toda cobertura en el corte correspondiente y en los superiores por inclusión de las familias. Basta para acotar el supremo aunque no se alcance. Esto recupera (18) y la fila adicional de $0.36$ sin suponer $C\le C_0$.

## 8. El mínimo simple y la alteración de intervalos

**Versión de §11.1.** Para $p\le K$ fijo, $V_K(p)=\alpha+o(1)$ uniformemente por los módulos $pP_K$. Condicionados los restos hasta $K$, las variables $V_K(p)$ con $K<p\le D$ dependen cada una de la primera cifra de su propio primo. Son independientes, tienen media $V_K(1)\ge\alpha-\epsilon/2$ y techo $2/\Pi(K)$. Denoto por $r_p$ la probabilidad condicional de no alcanzar $\alpha-\epsilon$. Entonces $1-r_p\ge\epsilon\Pi(K)/4$. Además
$$
 \mathbb E\sum_{K<p\le D} r_p \le
 \frac4{\epsilon^2}\sum_{K<p\le D}\mathbb E|\Delta_K(p)|^2=O_\epsilon(1).
$$
En al menos la mitad de los prefijos la suma es acotada. Los $r_p>1/2$ son de número acotado y para los demás se usa $1-r_p\ge e^{-2r_p}$. El éxito cuesta así como máximo una potencia de $\log(2K)$ en el inverso de su probabilidad. El fallo al restituir $Y$ se controla con (5) en $1$ y los primos, por $\delta_1+\delta_p$. Esta demostración de $K(s)\le P(s)$ prescinde tanto de (7) como del lema local.

**Versión de §11.2.** En una sucesión con (14) y $\lambda>0$, para $\mathcal B\subseteq\{p\le D\}$ de suma recíproca $o(L^{-2})$ hay a lo sumo $2M\sum_{p\in\mathcal B}1/p=o(M/L^2)$ sitios $x$ con algún $p\in\mathcal B$ dividiendo $z+x$. A cada sitio, incluso si intervienen varios $p$, le basta un primo distinto $q_x\in(M/2,M]$. Hay $\sim M/(2L)$ disponibles. Prescribo $z'\equiv-x\bmod q_x$ y conservo las demás coordenadas hasta el exponente $1+\lfloor L/\log p\rfloor$. El teorema chino de los restos da $z'\ge0$. Puesto que $D<M/2$, no cambian los sitios divisibles por los primos de la lista, y todos tienen un factor adicional después de dividir por cualquiera de los indicados. Así $b_{z'}(p)=0$ en toda la lista.

Cada $d$ del soporte es $<M/2$ eventualmente. Cualquier pérdida de su grupo original exige que el sitio caiga en una de las clases nuevas, pues $q_x\nmid d$. Son a lo sumo dos sitios por clase. Si $l_d$ es el número de sitios originales perdidos, por disjunción $\sum l_d=o(M/L^2)$. En el peso de §9 del autor se tiene $\sup_d d\nu_M(d)\le 3+D/\pi(D)+1/L=O(L)$. Por tanto
$$
 \sum_d\nu_M(d)(b_z(d)-b_{z'}(d))_+
 \le\frac{L}M\sup_d d\nu_M(d)\sum_d l_d=o(1).
$$
El defecto cuadrático es decreciente y $2\lambda$-Lipschitz en los valores no negativos. Se conserva (14). El teorema del número de primos da suficientes candidatos en $(D/2,D]$ para elegir $\lfloor D/L^3\rfloor$ con suma recíproca $\le2/L^3$. Hay ejemplos sin hipótesis para $0<\lambda<e^{-\gamma_{\rm E}}$ por $S(a)\ge a$. Esto separa los requisitos **en un mismo intervalo**. No establece una desigualdad estricta de los supremos al optimizar.

## 9. Certificados y falsaciones independientes

El [control](control.py) usa aritmética exacta. Para el perfil de B-367 construí cotas polinómicas de la propia densidad. Si $1\le x\le3$, $t=1-1/x$, uso
$$
 \log x=\sum_{j=1}^N t^j/j+R_N,\qquad
 0\le R_N\le t^{N+1}/((N+1)(1-t)).
$$
Con $N=48$, $H_{2048}-11\log2-1/4098<0.577216$. Esta expresión mayora $\gamma_{\rm E}$ porque $\log(1+1/j)-1/(j+1)>1/(2(j+1)^2)$ integrando en $[j,j+1]$ y sumando desde $j=2048$. La serie alternada hasta grado nueve en $-0.577216$ da $e^{-\gamma_{\rm E}}>0.561459$. La serie de $e$ hasta el mismo grado da $0.582(e-1)>1$.

Para $0\le x\le1$ encierro
$$
 \rho(2-x)=1-\log2+\sum_{j\ge1}\frac{x^j}{j2^j},
 \qquad
 \rho(3-x)=\rho(2)-\int_x^1\frac{\rho(2-t)}{3-t}\,dt .
$$
En la primera suma uso grado 32 con el resto máximo en $x=1$ y para $1/(3-t)$ la serie geométrica hasta grado 32 con resto $\le1/(2\cdot3^{33})$. En la segunda fórmula resto el producto superior al extremo inferior de $\rho(2)$ para minorar y a la inversa para mayorar. Integro los polinomios contra las potencias hasta grado 11, incluyendo el tramo constante hasta uno. Para $H=8/3$ la serie geométrica truncada de $1/(1-ay)$ con $a=627/4000$ da $D_{8/3}(0.582)\ge1.161263101$. Para $H=3$ el control mayoriza por separado los dos coeficientes del numerador de Cauchy, respetando el signo de $-y/3$, y minora su denominador. Con las rectas de B-367 obtuve estas cotas inferiores redondeadas hacia abajo.

| Hipótesis $P_J^+(1/80)\le C_0$ | $g$ | $r$ | $10^9\liminf H_n/n$ |
|---:|---:|---:|---:|
| $C_0=1.009$ | $0.35998$ | $0.483$ | $43161$ |
| $C_0=1$ | $0.35895$ | $0.489$ | $79726$ |
| $C_0=1.009$ | $0.36$ | $0.483$ | $91232$ |

Las falsaciones finitas más informativas fueron las siguientes.

1. En $M=125$, $s=12/25$, $a=49/100$, $K=3$, $J=2$ hay 61 libres para las clases altas elegidas. Proyecté las cuentas directas de ambos cortes y su diferencia promediando sobre las fibras módulo $q$ y quitando los denominadores propios. Las comparé, con signo, con (6). Para la energía primitiva usé $M^2E_q=q\sum_r|A\cap(r+q\mathbb Z)|^2-\sum_{b\mid q,\ b<q}M^2E_b$. De 864 comprobaciones por índice, tipo y denominador, los factores no nulos se reparten en $50,166,116$ según los tres rangos de §3. Un denominador aparece hasta 14 veces contando los tres tipos. Omitir el rango $q>M$, incluir dos veces un primo común a $b,d$ o ignorar los cambios con $b\mid P_K$ rompe las identidades.
2. En $M=129600$ quité los restos $0\bmod16,1\bmod27,3\bmod25$. Verifiqué la parada de las densidades en 1517 árboles, incluidos los refinamientos por 5 de todas las clases módulo $216\cdot7$, y 426 omisiones de un hijo en 2 y 3. En 1279 árboles la probabilidad de descenso bajo dos tercios de la densidad global está entre cero y uno. La media tras omitir al hijo puede quedar por debajo del padre.
3. En $M=2^{14}$, $Y=128$, $D=64$, $K=3$ comprobé las 828 medias condicionales de las diferencias en 2, 3, 5, 7, 11 y 61, fijando los demás restos en tres configuraciones. Hubo 75 covarianzas adyacentes no nulas. Para cada corte por separado verifiqué además su valor por los incrementos de $X_i$. Probé las dos paridades, el máximo completo, la cota del primo aislado y la parada en 267 prefijos finales y 38 prolongables, 30 de ellos con éxitos y fallos. En 5, con $\epsilon=|A|/(40M)$, los otros restos fijados por $z_0=51$ y primera cifra cero, fallan tres de cinco prolongaciones. No se puede dar por supuesto $q_p\le1/2$. En 5, 7 y 11 comprobé el producto condicional con un mismo centro. Para $D'=8$ quedaron respectivamente 200, 300 y 110 éxitos en las tres configuraciones de 385 prolongaciones cada una.
4. Para aislar la elección adaptativa realicé una subfamilia de (10) con $K=J=2$, $t=3/512$. Tomé 256 períodos de longitud $8\prod_{3\le p\le23}p$. Para cada vector de restos $r_p=x\bmod p$ tomo $f_p=1$ si $r_p=0$, $f_p=-1$ si $r_p=1$ y $f_p=0$ en otro caso. Conservo las primeras
$$
 128+(1,1,-2)_{r_3}+2\sum_{(p,q)}f_pf_q
$$
copias de ese resto del período, donde el término de 3 vale $-2$ en el resto 2 y $1$ en los otros. Las parejas son $(3,5),(3,7),(3,23),(5,11),(7,13),(11,17),(13,19),(17,19)$. La media es $1/2$. El control calcula las diferencias por marginalización con multiplicidades exactas. En 3 hay una rama que reduce el potencial y deja una prohibición cierta. En la rama admisible se fijan en orden 3, 5, 7, 23. La última carga era inicialmente menor que $1/16$ y aumenta tras revelar el 3. Quedan tres sucesos activos. Verifiqué independencia frente a cada patrón de no vecinos y la cota por el producto del lema local, con $27765990$ extensiones buenas de $29099070$. Este ensayo contrasta el potencial y las incidencias. No atribuye al conjunto auxiliar la optimalidad de $A$ ni el techo asintótico con $\eta$ arbitrario.
5. Con $M=2^{14}$, $s=3/14$, $D=8$, $a=13/56$ y clases altas cero hay 400 libres. En los 61 índices del peso largo, ocho mayores que $\sqrt M$, contrasté el error por recuento en cada período $dP_Y$ con la expresión de §6. Intervienen 296 denominadores, incluido el constante. Imponer $d\mid q$ antes de calcular las diferencias de Möbius sería incorrecto.
6. Con $M=10000$, $s=9/20$, $D=63$, $z=898717$, hay 23 sitios del grupo 59 y 22 del 61. Ambos niveles superan $1.16125$. Reconstruí un solo $z'$ por el teorema chino de los restos con 330 clases impuestas. Los dos recuentos se anularon. Las nuevas clases tocan 554 sitios. En los grupos de los 105 índices del soporte se pierden 147 sitios, de los que cinco pertenecían a grupos con $d>D$. Se verificaron las potencias conservadas, la localización de las pérdidas y la cota ponderada. No se infiere (14) en el límite de este ejemplo.

El control del autor también pasó. Reproduje sus 2280 comprobaciones de inversión, 30 de Parseval, 238 medias condicionales, 708 entradas en las pruebas maximales y las dos modificaciones de 7 y 15 clases con 4 y 9 pérdidas. Son ensayos de identidades. En particular, su árbol con $5^3>106$ y sus listas en $M=120,280$ con primos mayores que $\sqrt M$ no son instancias literales del régimen $s<1/2$. La prueba asintótica no los requiere.

## 10. Evidencia y límites de la revisión

Con Python 3.12.14 ejecuté desde la raíz los cinco programas de autor, los cuatro controles anteriores de lector y el de esta revisión. Las 40 ejecuciones pasaron con límite individual de siete segundos y 2 000 000 000 bytes. En cada pareja comparé la salida estándar byte a byte, exigí salida de error vacía, código 0 y marca `CONTROL_OK` para el positivo, código 10 y marca `VIOLATION:` para el negativo. En la tanda completa el máximo fue inferior a 2,75 s y el mayor uso residente observado fue 29 644 KiB. Comandos equivalentes para reproducir los cálculos

~~~bash
for archivo in research/packets/{cocientes_sin_excepciones,cocientes_simultaneos,cola_logaritmica,primos_cofactores,umbral_general_lean}/verificar.py research/reviews/{lectura_cocientes368,lectura_tuplas367,lectura_coste366,lectura_fraccion356,lectura_todos372}/control.py
do
  python3 "$archivo"
  python3 -O "$archivo"
  python3 "$archivo" --self-test || test "$?" -eq 10
  python3 -O "$archivo" --self-test || test "$?" -eq 10
done
git diff --check
python3 tools/check_public.py
~~~

El control propio comprueba primero las identidades y en modo negativo introduce 20 cambios independientes. Cada uno debe activar la comprobación prevista. Salidas y SHA-256 respectivos, con salto de línea final

~~~text
CONTROL_OK (61, 864, (50, 166, 116), 14) (1517, 1279, 426) (828, 75, 267, 38, 30, 1, (200, 300, 110)) ((3, 5, 7, 23), 1, 3, 27765990, 29099070) (1161263101, (43161, 79726, 91232)) (400, 61, 8, 296) (330, 554, 147, 105, (23, 22), 5)
VIOLATION: solapamiento, factor, cola, hijo, filtración, covarianza, paridad, mitad, producto, potencial, vacío, vecinos, umbral, pendiente, extremo, margen, residual, potencia, traslado, multiplicidad
58107ffface9fe0e88481e96e72756d938388c80047ab9d2162d6c7d15e1b8e5
698747c209e1987c6d56af9245cb479557fe455f134dbd29671ab0d91496004a
~~~

`git diff --check` terminó sin diagnóstico. Comprobé los dos archivos nuevos también contra `/dev/null` sin avisos de espacios. `python3 tools/check_public.py` dio «3250 archivos, 540 módulos, 342 lemas y objetivos, 232 investigaciones y 6 reservas. Control local OK.»

El autor trabajó en `r20/cocientes_sin_excepciones`, base `b21ca0c008fecb3d661a82652a9d1633f2b9d25f`, copia de lote `3fbbbe8bc6edd0fa608a8b956d7931ce1ecdbdaa`, versiones 169/15/353. La reserva de revisión en el [catálogo](../../../docs/research/priority-state.json) tiene clave `b6de64c19e5f56bab44924cb9fac3c482fdf4bf348da1a4aa09d8b7bee4802b4`. Sin remoto configurado. Cotejé las ocho fuentes fijadas y las dos evidencias del relevo. Incluyo después los dos informes complementarios, el recibo de autor y los programas restantes. Todas las huellas son SHA-256.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
7b21165a98a6b1837def264e2daa8b265a17adf5c96e69f0d70d5ac216ec3f5f  research/packets/cocientes_simultaneos/alcance.md
99c4d2b209f6000e6b7974cb5d32ed64882d04234b594903712254c1585df2d0  research/packets/cocientes_simultaneos/informe.md
a1e386f278ca845237a1c317fe8a79e6974448d9206cdaad8695e84e1fb36052  research/reviews/lectura_cocientes368/informe.md
d5aee19452b6f84ab06650268ccf6cb45cbb627d293ffb17931a139c47db7d9a  research/packets/cola_logaritmica/alcance.md
77cfa1636031b49c120a0b6b36430dc046ab986db8b065874f670939823527fc  research/packets/cola_logaritmica/informe.md
8b1004efa1e5018c8d96f5d26928978358e20dc3f75e95ef5d95bf520177a8e3  research/packets/primos_cofactores/alcance.md
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  research/packets/umbral_general_lean/alcance.md
a98e42c83a8438d3fb62dbe3545795dd0b4d852be10ab73fb36a95781b5e8c48  research/packets/cocientes_sin_excepciones/informe.md
06ce9d6f72a959bd625e7c477e20d8494beb9ec5612e82819f93917b45f72aef  research/packets/cocientes_sin_excepciones/verificar.py
b1c4d1a5b3f5a513b3428a7fafaa1efe5154c32e717b6b1a4260cf0732367e30  research/packets/umbral_general_lean/informe.md
a14b16fe087b9d08ee23eed6d2212e370516eadd24ff7bc9ae6c007f865c4af7  research/packets/primos_cofactores/informe.md
8a61f20d4021f003c7533816b700e08895515cf1f5d72da6ae17e3394181ae91  research/packets/cocientes_sin_excepciones/gate0_receipt.json
12dad0d3bd88af78b4c35d1add838ca8332b6ee5547fbb190d697fca823ea140  research/packets/cocientes_simultaneos/verificar.py
9fc73a424070613164dc0e649f6488f4f18dc93755b07b87a3832a05af1401ba  research/packets/cola_logaritmica/verificar.py
5cca51f99643bf671ea6cdd9cc921e58b40226c54b337b5449adc3e2fd06bb11  research/packets/primos_cofactores/verificar.py
2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221  research/packets/umbral_general_lean/verificar.py
d5bcb28ef7eb6ccba3c7ccb84e365464e9492624536a340acf253c4dd2a6c0f1  research/reviews/lectura_cocientes368/control.py
52bc58004ea32a9c3744c2b25ededefa3000a48cc1832fdf1f8d714ff1f66492  research/reviews/lectura_tuplas367/control.py
1c0bdf40ad32c3697dfedd343fa910456bbc8d870c64fcca7735672430e6290c  research/reviews/lectura_coste366/control.py
ea08a64ca8f15b015834c16f4b1e9d9fb6ef8f209d80430a231fa1eaae5ef29c  research/reviews/lectura_fraccion356/control.py
12926f8b4e3f75c13141eb4dd41f93beccebaad892a54b82ef95575d65d1ba5b  research/reviews/lectura_todos372/control.py
~~~

En los cotejos con `main` local `740358332fa2ace269e9e1e510b9126ea64d8f9a` (170/16/361) y `c7f1dc432ecedc0e768e791132bf48bfa6aa6778` (171/16/361) la ficha B-372, la reserva, el relevo de autor y sus fuentes se mantienen idénticos. Conservé la copia del lote 292.

El dictamen cubre las pruebas escritas de B-372 y las aplicaciones concretas de los antecedentes indicadas arriba. Usé Mertens y el teorema del número de primos como resultados clásicos. Los controles finitos no prueban los límites. Leí las instrucciones de la ronda, el [estado](../../../docs/STATE.md), el obstáculo, las fuentes fijadas y la evidencia del autor. La lectura del historial y los trabajos colaterales fue parcial. No reevalué las demás aplicaciones de B-356, los ejemplos y el coste óptimo de B-366, los §§6–8 de B-367 ni los ejemplos de altura de B-368. Ninguna conclusión pendiente de revisión interviene como premisa. No ejecuté Lean, no consulté servicios externos y no cambié el estado matemático.

**Primer paso siguiente.** Fijaría $D=\lfloor M^{3/20}\rfloor$ y los primos $D/2<p\le D$. Si $r_p\in[1,p]$ representa $-z\bmod p$, los sitios candidatos son $r_p+pi$. Para otro primo $q\le M$, $q\ne p$, el índice prohibido $i_{p,q}$ satisface $r_p+p i_{p,q}\equiv-z\bmod q$. En la propia base se prohíbe $i\equiv-(z+r_p)/p\bmod p$. Ensayaría imponer simultáneamente $r_p+p i_{p,q}\equiv r_{p'}+p'i_{p',q}\bmod q$ para cada pareja y cada $q$ común, conservando las longitudes exactas de las filas. Una mayoración uniforme de $\min_{D/2<p\le D} b_z(p)$ por $1.16125+o(1)$ bastaría para la mejora estricta. Una mera cota de defecto medio que tolere las excepciones de §8 no resuelve este paso.
