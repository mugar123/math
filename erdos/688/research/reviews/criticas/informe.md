# B-192 · Revisión de estrellas a densidad crítica

Codex, `lectura_criticas`, lote 51, 26 de diciembre de 2026. Revisión independiente de [B-192](../../packets/estrellas_criticas/informe.md), de `estrellas_criticas`, lote 45. La numeración se refiere a ese informe salvo indicación.

## Pregunta y criterio de contraste

En una banda fija $1/e<u<v<1/2$ con $4u\ge 1+v$, prefijo de exponente $u<b<v$ y $\kappa>0$ fijo, parto de una clase por primo fijada antes del sorteo y pérdida normalizada $o(1)$ en una sucesión. Examino si, con la probabilidad anunciada para el muestreo crítico, para cada sistema admisible de vetos existe un traslado y una parte común de las clases que satisfaga simultáneamente (1)–(3) y las condiciones de reconstrucción en sus dominios. La implicación para el 688 requeriría además acotar un máximo en muestras con probabilidad suficiente para todo tamaño grande.

El primer ensayo es rehacer (4) en los peores exponentes y (17) manteniendo los signos que se optimizan separados de los aleatorios. Como falsaciones busco una pérdida de uniformidad en la poda, dos soluciones con el mismo exterior y una semilla que se descodifique incorrectamente. El criterio de parada es aislar el primer fallo irreparable y lo que sobreviva, o justificar la transferencia completa con las restricciones necesarias.

**Dictamen favorable como prueba escrita en el dominio declarado.** No encontré un fallo que requiera reducir la banda. En particular se incluye $4u=1+v$. En (17b) la estimación sin prefactor es para los tres grupos muestreados, como especifica el autor al usarla. Con máscaras ya retiradas hay que conservar los factores de (17c). La distinción se comprueba en §4 de esta revisión. La afirmación se refiere a cada perfil elegido antes del sorteo y a un presupuesto determinista común para los vetos. El traslado puede depender de los vetos. En §7.2 se elige de antemano un perfil particular de B-190. La semilla de ese apartado da una predicción exacta en los activos, sin garantizar unicidad entre los perfiles compatibles.

| Parte de B-192 | Resultado de la revisión |
|---|---|
| §§1–3 | (4) en toda la banda $1/e<u<v<1/2$. (11)–(15) para la transferencia con $4u\ge1+v$. |
| §§4–5 | Control simultáneo de todas las cajas de etiquetas. Dos grados casi saturados en cada centro, exclusiones y probabilidades de §1.2. La mejora de la cola por recorte inferior deja fuera la masa total de $C$. |
| §6 | Con las ternas dadas y sin posiciones se recuperan las clases desde la semilla pequeña descrita, o desde cualquier semilla de masa relativa fija positiva. |
| §7 | Sin las ternas se tienen (23) para $\kappa\ge1$ y la predicción por (25) bajo su propia premisa. Son afirmaciones por soporte fijado cuando se cuentan perfiles. |
| §8 | El modelo con hojas reasignables impide inferir un déficit de esas cuentas locales. El criterio suficiente para el 688 continúa pendiente de una cota sobre un máximo. |

## 1. Escalas y orden de las elecciones

Escribo $P=(n^u,n^v]\cap\mathbb P$, $L=P\cap(n^u,n^b]$, $s_J=\sum_{p\in J}1/p$, $s=\log(v/u)$ y $t=\log(b/u)/s$. Sean $\ell=\log n$, $H=\lfloor n/\ell\rfloor$, $Q=n^v$, $\tau=(1-v)/2$, $\beta=n^{-\tau}$ y $m=n\beta^3=Q\beta=n^a$ con $a=v-\tau$. Se cumple $n\beta^2=Q$. Cada primo entra en $C$ de forma independiente con probabilidad $\beta$. Cada registro es una posición en $(H,n-H]$ de grado exactamente tres bajo las clases activas. La estrella de $r$ consta de las parejas acompañantes en sus registros. Denoto por $d_r$ su tamaño y por $d_r^L$ el número de parejas contenidas en $L$. Las dos capacidades de $r$ son $U_r=\kappa sQ/r$ y $V_r=t^2U_r$. Los factores $s,t,\kappa$ son positivos fijos. Tenemos $3u>1$, $2v<1$, $u>\tau>v/2$, $2u\ge1-\tau$ y $v<2u$.

Cada tamaño recibe primero una familia de clases en $P$, una por primo, con $w=n^{-1}\sum_{y=1}^n(D(y)-1)_+\to0$, donde $D$ cuenta los aciertos. Si solo se supone $w_*\to0$, se toma un minimizante, o en §7.2 de B-192 una salida de B-190 de pérdida $o(1)$. Fijamos también la sucesión no negativa $\eta_n=o(1)$ del presupuesto de vetos. Sobre el sorteo de $C$ se obtendrá un suceso de probabilidad al menos $1-\exp(-n^{u-\tau}\sqrt{\log\ell})$ para $n$ suficientemente grande en la sucesión. Para cada $C$ en él y cada familia de vetos permitida hay una parte activa $A\subseteq C$, un entero $0\le j<H$ y registros con las clases iniciales trasladadas por $j$ en $A$. Las semillas se pueden elegir al final. No se toma una unión de fallos sobre todos los perfiles libres ni sobre los vetos.

## 2. Cuarta potencia antes de sortear, fórmulas (4)–(10)

Esta parte no requiere $2u\ge1-\tau$. Para $r\in P$ y $e=\{p,q\}\subseteq P\setminus\{r\}$ uso $T_e=\{kpq\bmod r:0<|k|\le n/(pq)\}$. Como $pqr>n$, cero no aparece. Sea $R=n/r$, $0\le g_e\le G\le1$, $\sum g_e\le C_0 R$ y $y_z=R^{-1}\sum_{e:\,z\in T_e}g_e$. El caso $C_0=0$ es inmediato.

### Alturas y energía

Para $z,z'\ne0$ la altura $\nu$ es la mínima norma máxima de un vector $(a',b')$ de enteros no nulos con $a'z'=b'z\bmod r$. En el cuadrado de radio $K<r$ no hay soluciones si $\nu>K$. Si $\nu\le K$, el vector mínimo es primitivo por división del máximo común divisor, invertible módulo $r$. Cada solución $(k,l)$ de $kz'=lz$ tiene $a'l-b'k$ múltiplo de $r$ de módulo a lo sumo $2K\nu$. Dos soluciones con igual determinante difieren en un múltiplo entero del vector. Hay como máximo
$$
 (1+\lfloor4K\nu/r\rfloor)(1+\lfloor2K/\nu\rfloor)
 \ll K^2/r + K/\nu
$$
soluciones. Si $2K\nu<r$, todas están en la recta del vector mínimo.

Para $Z\subseteq\mathbb F_r^\times$ de tamaño $N$ y $J\subseteq\{h\in\mathbb Z:0<|h|\le B\}$ con $1\le B<r$, pongo $F=\sum_{z\in Z}\chi(z)$ y $G_J=\sum_{h\in J}\chi(h)$. En la media sobre caracteres multiplicativos la ortogonalidad cuenta en $\mathbb E|FG_J|^2$ las igualdades $hz=h'z'$ módulo $r$. Esto vale incluso contando enteros distintos de $J$ con el mismo resto. Se tiene $\mathbb E|F|^3\le N\mathbb E|F|^2=N^2$. Dada la primera terna de $J$, el segundo producto congruente tiene $O(1+B^3/r)$ valores. Cada valor no nulo tiene $O_\eta(B^{3\eta})$ representaciones para todo $\eta>0$. En efecto, por primo de exponente $j$ hay $\binom{j+2}2\le3^j$ repartos, a lo sumo $p^{\eta j}$ para los primos grandes y a lo sumo una constante por $p^{\eta j}$ para cada uno de los primos pequeños, en número acotado según $\eta$. Se añaden los signos. Así $\mathbb E|G_J|^6\ll_\eta B^{3+3\eta}(1+B^3/r)$. Hölder da
$$
 E(J,Z)\le(\mathbb E|F|^3)^{2/3}(\mathbb E|G_J|^6)^{1/3}
 \ll_\eta N^{4/3} B^{1+\eta}(1+B^3/r)^{1/3}.
$$
En cada tramo de alturas $(D/2,D]$ de $Z^2$ tomamos todos los enteros permitidos hasta $D$ y multiplicamos por $2/D$. Sumando para $D=B,B/2,\ldots$ sale (7), pues la suma de $D^\eta$ está acotada por una constante por $B^\eta$.

### Intersecciones y niveles altos

En un bloque diádico $[Y,2Y)\times[Y',2Y')$ con $p<q$ se usa $K=n/(YY')$. Solo importan bloques no vacíos. Entonces $K\le4n^{1-2u}\le r^{0{,}72}$ eventualmente por $1/u-2<e-2<0{,}72$. Un resto fija $O(YY'/r)$ productos posibles porque $YY'/r\gg n^{2u-v}\to\infty$ y el producto determina la pareja.

Divido por $K\ge r^{0{,}59}$ o $K<r^{0{,}59}$. En cada grupo restrinjo $y_z$ a sus bloques. Para $2K\nu\ge r$, (5) permite $O(K^2/r)$ pares de multiplicadores. Cada uno fija $pq\bmod r$, de modo que el coste en la masa de una intersección, dividida por $R$, es $\ll GK/r$ por bloque. Para $2K\nu<r$ cuento **juntos** todos estos bloques. Escribiendo $(k,l)=h(a',b')$, se tiene $hpq\equiv z/a'\bmod r$ y $0<|hpq|\le n/\nu$ por las dos cotas verdaderas sobre $k,l$. Un entero de este tamaño permite a lo sumo una pareja de primos de la banda, pues tres de ellos tendrían producto mayor que $n$. Si hay alguna posibilidad, $\nu\le n^{1-2u}$ y $r\nu/n\le n^{v-2u}=o(1)$. El coste es $\le G(2n/(r\nu)+1)/R\ll G/\nu$. De ahí (8) con $h_0=0{,}28$ en el grupo grande y $0{,}41$ en el pequeño, sin factor logarítmico en el primer sumando.

Para $Z=\{z:y_z\ge\lambda\}$, Cauchy ponderado da
$$
 \lambda^2N^2\le C_0\sum_{z,z'\in Z}R^{-1}\sum_{e:\ z,z'\in T_e}g_e .
$$
En el tramo $r^{-c}\le\lambda\le C_0$ usamos respectivamente $c=0{,}12$ y $0{,}20$. El error $\ell^2r^{-h_0}=o(\lambda^2)$ se absorbe. Las alturas $>B=C_1\lambda^{-2}$ cuestan $\ll_{C_0}N^2/B$, absorbible eligiendo $C_1$ grande fijo, también con $B\ge1$. Se cumple $B<r$ eventualmente. Para $N>0$ (7) con $\eta=1/12$ da
$$
 N^{2/3}\ll_{C_0}G\lambda^{-2} B^{1/12}(1+B^3/r)^{1/3}.
$$
Elevar a $3/2$ produce (9), en particular la potencia $\lambda^{-13/4}$. Sumando $\ll\lambda^4 N$ por niveles diádicos se paga $\ll_{C_0} G^{3/2}$, ya que las dos series son de términos $\lambda^{3/4}$ y $r^{-1/2}\lambda^{-9/4}$ y $9c/4<1/2$. Por debajo del umbral pequeño, $\sum y_z\le2C_0r^{0{,}59}$ da coste $O_{C_0}(r^{-0{,}01})$ en su grupo.

### Niveles medios en el grupo grande

Para un bloque grande tomo $x=(pq)^{-1}\bmod r$ y sumo en cada $x$ los pesos $g_e/R$, dando $f_x$. Entonces $\sum f_x\le C_0$, $\max f_x\ll1/K$ por la cuenta de productos en un resto y, para $F(a)=\sum_x f_x e^{2\pi i ax/r}$,
$$
 \sum_a |F(a)|^2=r\sum_x f_x^2\ll_{C_0}D_0,\qquad
 D_0=r/K\in[r^{0{,}28},r^{0{,}41}].
$$
El alargamiento de cada rango a $0<|k|\le K$ se realiza antes de tomar Fourier y es un mayorante por positividad. La condición ampliada es que $zx$ caiga en el rango. Para $n$ grande, $2K<r$. El coeficiente constante de su indicador es $O(1/D_0)$ y el de $0<|h|\le(r-1)/2$ es $O(\min(1/D_0,1/|h|))$ por la geométrica, con normalización $1/r$.

Para un conjunto cualquiera $Z$ y una banda de frecuencias $J$ hasta $B$, primero $B=D_0$ y luego duplicando hasta el último tramo truncado, cada coeficiente cuesta $O(1/B)$. La suma no constante en esta banda está acotada en módulo por
$$
 \frac{O(1)}B\sum_{a\bmod r}|F(a)|\,\#\{(h,z)\in J\times Z:hz=a\}
 \ll_{C_0}\frac{\sqrt{D_0}}{B}\sqrt{E(J,Z)} .
$$
Por (6) queda $\ll_{C_0,\eta}N^{2/3}B^{\eta/2}(1+\sqrt{D_0}\,r^{-1/6})$ usando $B\ge D_0$. Tras sumar frecuencias y bloques, en $\lambda\ge r^{-0{,}26}$ el término constante $O_{C_0}(N\ell^2 r^{-0{,}28})$ es $o(N\lambda)$. Para el conjunto de nivel del grupo grande,
$$
 N\ll_{C_0,\eta}\ell^9 r^{\,3(0{,}41/2-1/6+\eta/2)}\lambda^{-3}.
$$
Con $\eta=1/6000$ los niveles entre $r^{-0{,}26}$ y $r^{-0{,}12}$ cuestan $\ll_{C_0}\ell^9 r^{-19/4000}\ll_{C_0} r^{-0{,}004}$ en la cuarta potencia. En efecto, $\sum\lambda\ll r^{-0{,}12}$ en esos niveles y $\ell=O(\log r)$. El resto inferior cuesta $\le r^{1-4(0{,}26)}$. Al sumar los dos grupos por $(x+y)^4\le8(x^4+y^4)$ queda (4) para todo $G$, sin pedir una tasa de descenso de $G$.

## 3. Tabla y muestreo

### Recuentos uniformes

Cada potencia prima en $(k,2k]$ aporta al menos una vez el logaritmo de su primo al de $\binom{2k}k$. Sumando diádicamente se tiene $\sum_{p^j\le x}\log p=O(x)$ y $\pi(x)\ll x/\log x$ al separar en $\sqrt x$. Factorizar $\lfloor x\rfloor!$ y comparar la suma de logaritmos con su integral da $x\sum_{p^j\le x}p^{-j}\log p=x\log x+O(x)$ con los suelos incluidos. Las potencias $j\ge2$ en la suma sin $x$ cuestan $O(1)$ por comparación con $\sum_{k\ge2}\log k/(k(k-1))$. Suma parcial contra $1/\log x$ da
$$
 \sum_{Y<p\le Z}1/p=\log(\log Z/\log Y)+O(1/\log Y)
$$
uniformemente para $2\le Y<Z$, incluidos extremos variables. Así $|P|\ll Q/\ell$, $s_P=s+O(1/\ell)$, $s_L=ts+O(1/\ell)$.

El resto chino da $n/(pq)+O(1)$ posiciones por pareja, con error de una unidad. La suma sobre pares ordenados es $(s^2+o(1))n$ por $\sum p^{-2}\le n^{-u}s_P$ y $|P|^2=o(n)$. En la fila de $r$, la suma de $d-1$ es $(n/r)(s_P-1/r)+O(|P|)=(s+o(1))n/r$ uniformemente, con $d=D(y)$. Tres primos tienen a lo sumo un testigo en $I=[1,n]\cap\mathbb Z$.

Para cualquier $J\subseteq P$ pongo $c_p=1_{p\in J}-s_J/s$. En la expansión del cuadrado de $\sum c_pX_p$ sobre $d\ge2$, donde $X_p$ es la indicadora de la clase elegida, la diagonal cuesta $O(\sum_{d\ge2}d)=O(nw)$. Todo producto cruzado se puede sumar sobre $I$ entero. Su suma es
$$
 n\left(\sum c_p/p\right)^2+O(n\sum p^{-2}+|P|^2)=o(n)
$$
pues $\sum c_p/p=s_J(1-s_P/s)$. Esto prueba (12) simultánea para todos los $J$. Se puede cambiar $s_L/s$ por $t$ dado que $\sum_{d\ge2}d^2=O(n)$.

### Recortes, pesos y dos capacidades

Se conservan $H<y\le n-2H$ y $B_n\le d<n^\rho$ con $B_n=(w+\ell^{-2})^{-1/2}$ y $v/2<\rho<\tau$. Los bordes cuestan $O(H+|P|^2)$ en parejas y los grados bajos cuestan $\le B_n nw=o(n)$ en la suma de $d(d-1)$. Si hay $M$ posiciones altas y $V$ incidencias en ellas, dos posiciones distintas comparten a lo sumo dos primos. Cauchy en las cuentas por primo da $V^2\le |P|(V+2M^2)$ con $M\le V/n^\rho$. Así $V\le2|P|$ eventualmente y el coste en cuadrados es $\le |P|V=o(n)$. En los sitios conservados, $\sum d^2=(s^2+o(1))n$.

En cada uno se asigna a toda terna el peso $g_e=2\kappa/(d-2)$, con máximo $G=o(1)$ al ser $\kappa$ fijo. La contribución en una etiqueta es $\kappa(d-1)$ y en una pareja $2\kappa$. Para la carga restringida de un centro $r$, con $h=D_L(y)$ e $i=1_{r\in L}$ se obtiene $\kappa(h-i)(h-i-1)/(d-2)$. Al reemplazarla por $\kappa t^2(d-1)$ se paga $O_\kappa(1+|h-td|)$ por incidencia, pues $|h^2-t^2d^2|\le2d|h-td|$. La suma es $o(n)$ por Cauchy con (12) y $\sum_{d\ge2}d=o(n)$.

Se descartan ternas que salgan de $P^\circ=P\cap(n^{u+\lambda_n},Q/\ell^3]$ con $\lambda_n\ge0$ tendente a cero. Esto cuesta $o(n)$ por (11) y la masa retirada. Para $pq\le n^{1-\tau}\ell$, si $2u>1-\tau$ no hay tales parejas eventualmente, y en la igualdad las dos etiquetas están en $(n^u,n^u\ell]$ de masa $o(1)$. Las cargas por pareja $\le2\kappa(n/(pq)+1)$ dan coste $o(n)$. Los recortes se imputan a lo sumo tres veces en cada cuenta. Con los nombres del autor queda (13), y en particular $\beta\max l_{pq}\le2\kappa(\ell^{-1}+\beta)$ en los productos permitidos.

### Conflictos y cuaternas

Sobre $C^\circ=C\cap P^\circ$ se usan además marcas de terna independientes de medias $g_e$. Condicionado en $r\in C^\circ$ para $r\in P^\circ$, la media $\mu$ de cada grado inicial es $\beta^2$ por su carga. Para cada capacidad $W_r=U_r,V_r$ la suma de $|\mu-W_r|$ en $P^\circ$ es $o(Q)$. Las covarianzas entre ternas distintas solo intervienen con un segundo primo común $q$, con coste $\le\beta^3 g_e g_f$. Las cargas parciales suman $2\mu/\beta^2$, por lo que la varianza es $\le(1+2\beta\max l_{pq})\mu$. Esto da (14).

Condicionado en retener una terna, el riesgo del cuarto acierto es $\le\beta n^\rho$ y el número medio de competidoras por las tres parejas es $\le3\beta\max l_{pq}$. Los dos tienden a cero y, con $\beta^3\sum g_e=O(m)$, el coste esperado es $o(m)$. Quedan posiciones distintas de grado exacto tres. En cada recorte de capacidad el número de registros perdidos en esperanza se acota por
$$
 \beta\sum_{r\in P^\circ}\big((\mu-W_r)_++1+O(\sqrt\mu)\big)=o(m)
$$
por Cauchy con $\beta|P|=O(m/\ell)$ y $\beta\sum\mu=O(m)$. El uno cubre el redondeo hacia abajo.

Para cada centro, antes de los borrados, considero únicamente cuaternas ordenadas con ocho hojas distintas. Condicionando solo en el centro, su probabilidad es $\beta^8\prod g_{\{r\}\cup e_i}$. El número de desplazamientos comunes mayora la indicadora de intersección no vacía. Tras usar ese factor $\beta^8$ puedo añadir repeticiones en la suma de pesos. Por (4) y (13) el número esperado de cuaternas malas es a lo sumo
$$
 \beta^8(n/r)^4 O_{\kappa,s}(G^{3/2}+r^{-0{,}004})
 \le \xi_n U_r^4,\qquad 0<\xi_n=o(1),
$$
uniformemente. Si ese número realizado excede $\sqrt{\xi_n}U_r^4$, elimino los registros restantes del centro **después** de recortar por capacidades. Por Markov cuesta $\le\sqrt{\xi_n}\,\beta\sum U_r=o(m)$ en esperanza. A partir de aquí sobrevive una cota absoluta de fallos bajo cualquier borrado. Las proporciones se recuperan más tarde.

## 4. Control uniforme de cajas después del muestreo

### Tablas deterministas y traza

Escribo $N(S,T,W)$ para el número de ternas ordenadas de etiquetas de un mismo registro en $S\times T\times W$ y $M(S,T)$ para la cuenta análoga de parejas ordenadas. Las etiquetas de cada tupla son distintas. Extiendo las tablas de pesos por simetría a ternas ordenadas y por cero en etiquetas repetidas. Para $g^0=2\kappa n/(spqr)$ con los recortes de etiquetas y productos, la suma sobre $S\times T\times W$ en $P^\circ$ es $(2\kappa n/s)s_Ss_Ts_W+o(n)$. En efecto la diagonal cuesta $O(n\sum_p p^{-2})$ y las parejas excluidas cuestan $o(n)$ como en §3. La carga de un centro es $\le(\kappa s+o(1))n/r$ y la de una pareja $\le(2\kappa+o(1))n/(pq)$. Para $g^0$ bastan la varianza y la **parte positiva** del exceso de media al imponer solo la cota superior $U_r$. Se pueden quitar parejas repetidas y excesos por $o(m)$ en esperanza, sin usar posiciones.

Para $g$ la contribución en cada posición conservada, antes del recorte de productos, es
$$
 \frac{2\kappa}{d}D_S D_T D_W+O_\kappa(d).
$$
Hay $O(d^2)$ repeticiones en el numerador y el cambio del denominador cuesta también $O_\kappa(d)$. La suma de los errores es $o(n)$. Sustituir cualquier $D_J$ por $(s_J/s)d$ cuesta $\ll_{\kappa,s}\sum d|D_J-(s_J/s)d|=o(n)$ por (12). Usando $\sum d^2=(s^2+o(1))n$ se obtiene la misma expresión que para $g^0$, uniformemente. Así $h=g-g^0$ cumple (17a). Los conjuntos pueden solaparse. El argumento sigue valiendo dentro de $P^\circ$ si $\lambda_n$ se fija positiva pequeña, pues los números $D_J$ solo usan esos conjuntos y $d$ se calcula en $P$.

Para (16) escribo $B$ como la suma de las adyacencias simétricas de los colores, normalizadas por $\sqrt{U_iU_j}$ y multiplicadas por un signo independiente por color. Condicionado en el grafo, tomo $j=\lceil\ell\rceil$. Al expandir la traza de $B^{2j}$ se elige una arista concreta en cada paso, incluso con paralelas. Sobreviven en media solo los recorridos con cada color de multiplicidad par. En un recorrido cerrado el producto de los pesos sin signo coincide con el de $1/U_i$ en cada salida. Ahora se puede olvidar el cierre para mayorar la suma con estos últimos pesos. Para cualquier patrón de primeras apariciones y repeticiones hay al menos $j$ repeticiones en los patrones supervivientes. Una primera aparición cuesta a lo sumo uno por el grado y una repetición $\le2j/U_{\min}$, pues cada color da a lo sumo una salida desde un vértice. Al sumar sobre los patrones y los puntos de partida, como $2j/U_{\min}<1$ eventualmente,
$$
 \mathbb E_\varepsilon \|B\|_{\rm op}
 \le(\mathbb E_\varepsilon\operatorname{tr} B^{2j})^{1/(2j)}
 \le n^{1/(2j)}\,2\sqrt{2j/U_{\min}}=o(1).
$$
El primer paso usa la simetría y la desigualdad entre momentos. El emparejamiento por color es indispensable. Por ejemplo, $K_{d,d}$ monocromo con $U_i=d$ tiene traza de cada potencia par igual a dos, en contradicción con el mayorante para $d=4096$, $n=8192$, $j=10$.

### Qué signos se optimizan

Fijo una partición en tres grupos disjuntos. Sean $M=(I,J,K)$ las tres máscaras de Bernoulli de parámetro $\beta$ y $\Phi(M)$ el máximo de la forma trilineal con pesos $I_pJ_qK_rh_{pqr}$ sobre signos $x_p,y_q,z_r$. Por inversión de $x$ domina el valor absoluto y por multilinealidad domina también todas las cajas de indicadores. Recíprocamente, descomponer cada signo en diferencia de indicadores cuesta un factor ocho, así que $\Phi(\mathbf1,\mathbf1,\mathbf1)=o(n)$.

Defino $R_i(M)$ como la media, sobre signos uniformes de la coordenada $i$, del máximo **solo sobre las otras dos coordenadas**. Para $i=3$, los signos $\varepsilon_r$ se mantienen aleatorios y se optimiza en $x,y$. Demuestro
$$
 \mathbb E_M R_i(M)=o(m) \tag{R}
$$
con todas las máscaras muestreadas. Basta tratar por separado $g$ y $g^0$, por subaditividad e inversión de un signo optimizado. Dadas las máscaras y los signos aleatorios, sustituir cada peso por su marca aumenta el mayorante en esperanza por convexidad del máximo de funciones lineales. Hago los borrados de parejas repetidas y de excesos de $U_r$ sin consultar los signos. Por la partición, una terna eliminada cuesta como máximo una unidad en la forma. El coste medio es $o(m)$ para las dos tablas.

Queda un grafo bipartito en los dos grupos optimizados, con color $r$ por el tercer primo. Dos aristas del mismo color incidentes en $p$ repetirían la pareja $p,r$. Por tanto (16) vale condicionalmente en toda la selección y en sus borrados. El valor absoluto de la forma es a lo sumo
$$
 \|B\|_{\rm op}
 \left(\sum_p I_p U_p\right)^{1/2}
 \left(\sum_q J_q U_q\right)^{1/2}
 \le \|B\|_{\rm op}\sum_{p\in C^\circ}U_p
$$
para todos los signos optimizados, tomando vectores de soportes disjuntos en la matriz simétrica. La esperanza del último sumatorio es $O(m)$ y la esperanza condicional de la norma es $o(1)$ uniforme por $U_{\min}\ge\kappa s\ell^3$. Esto prueba (R) en los tres órdenes. Si el grafo es vacío se toma la forma cero.

### Simetrización, contracción y reposición

Fijadas $I,J$ escribo $L_r(x,y)=\sum_{p,q}I_pJ_qx_py_qh_{pqr}$. Entonces $\Phi(M)=\max_{x,y}\sum_r K_r |L_r|$. Al apartar la media queda el máximo de la suma con $K_r-\beta$, que por Jensen se mayora en esperanza sustituyendo $\beta$ por $K'_r$ de una copia independiente. Por simetría independiente de cada diferencia $K_r-K'_r$ se pueden insertar signos $\varepsilon_r$. Separar las dos copias por subaditividad da como coste
$$
 2\mathbb E_{K,\varepsilon}\max_{x,y}\sum_r\varepsilon_r K_r|L_r(x,y)|.
$$
Para integrar un signo y fijar los otros, sea $a_i$ el resto de la suma y $b_i=K_r L_r$ para el índice $i=(x,y)$. Se cumple
$$
 \max_i(a_i+|b_i|)+\max_j(a_j-|b_j|)
 \le\max_{i,j}(a_i+a_j+|b_i-b_j|)
 =\max_i(a_i+b_i)+\max_j(a_j-b_j).
$$
La última igualdad usa el intercambio de $i,j$. Divido por dos y repito en cada signo. Esto prueba (17c) sin requerir el valor absoluto del máximo ni perder un factor por coordenada.

Al aplicar (17c) en orden $K,J,I$ se obtiene explícitamente
$$
\begin{aligned}
 \mathbb E\Phi(M)
 &\le \beta^3\Phi(\mathbf1,\mathbf1,\mathbf1)+2\mathbb E R_3(M)\\
 &\quad+2\beta\mathbb E R_2(I,J,\mathbf1)
       +2\beta^2\mathbb E R_1(I,\mathbf1,\mathbf1).
\end{aligned}
$$
En cada error con $k$ máscaras retiradas el factor $\beta^k$ permite reponerlas en la forma lineal antes del máximo. En efecto, cada sumando contiene una entrada por máscara, las máscaras de grupos distintos son independientes y sus medias son $\beta$. La esperanza del máximo domina al máximo de las esperanzas, incluso si hay dos máscaras que reponer. Así los tres errores son $\le 2\mathbb E R_i(M)$ cada uno con su $i$. Por (R) y (17a) se tiene $\mathbb E\Phi(M)=o(m)$ uniformemente en la partición.

**Precisión para (17b).** No se debe leer (R) sin factores para máscaras fijadas en $\mathbf1$. Por ejemplo, elijo $u<c<d<v$ con $2c>1-\tau$ y $c>a$. Por la masa de $(n^c,n^d]$ hay $\gg n^c$ etiquetas allí y puedo formar $\gg n^c$ ternas totalmente disjuntas, asignando un miembro a cada grupo. Sumo a $g^0$ un peso $1/\ell$ en cada una. La tabla alterada conserva (13) y (17a), el recorte de productos y el máximo $o(1)$. En efecto cada carga individual aumenta en $\le1/\ell$ y el aumento total es $O(Q/\ell)=o(n)$. Con las tres máscaras fijas en uno, la forma de la diferencia de tablas permite absorber cada signo del tercer grupo en el primer miembro de su terna. El máximo es $\gg n^c/\ell\gg m$. Es un contraste de las hipótesis de la comparación de tablas, sin afirmar que la tabla alterada proceda de un perfil aritmético. B-192 pide explícitamente las tres máscaras aleatorias al invocar (17b) en la línea 315.

Finalmente se colorea cada primo independientemente con tres colores equiprobables. Para $C^\circ$ y una caja fijos, cada terna ordenada de etiquetas distintas aparece en los papeles $1,2,3$ con probabilidad $1/27$. Las diagonales valen cero. El máximo del módulo de la suma sobre cajas es a lo sumo $27$ veces la media en colores del máximo restringido. Al integrar en $C^\circ$ se obtiene (17). Esta dirección del intercambio de máximo y esperanza admite conjuntos elegidos después de conocer la muestra.

### De las marcas a una condición conservada por borrados

Dado $C^\circ$, para cada caja el error al sustituir los pesos por marcas es una suma de Bernoulli centradas independientes con coeficientes de cero a seis por los órdenes de una terna. Para $0<z\le1/6$ el logaritmo del momento exponencial con cualquier signo es $O(z^2 G_C)$, donde $G_C=\sum_{e\subseteq C^\circ}g_e$, por Taylor y la varianza a lo sumo la media. Hay a lo sumo $2^{3|C^\circ|+1}$ opciones de cajas y signo. El máximo absoluto tiene esperanza condicional
$$
 \ll (|C^\circ|+1)/z+zG_C
 \ll |C^\circ|+1+\sqrt{(|C^\circ|+1)G_C}
$$
tomando $z=\min(1/6,\sqrt{(|C^\circ|+1)/(1+G_C)})$. El primer paso usa que el exponencial del máximo es menor o igual que la suma de exponenciales y Jensen para el logaritmo. La esperanza total es $o(m)$ por Cauchy, ya que las medias de $|C^\circ|$ y $G_C$ son $O(m/\ell)$ y $O(m)$.

Por Markov y (17) se puede elegir $\omega_n=o(1)$ determinista para que salvo probabilidad $o(1)$ se tenga
$$
 N(S,T,W)\le (2\kappa n/s)s_Ss_Ts_W+\omega_n m \tag{18}
$$
en todas las cajas. Para ello solo se necesita la superior exacta del producto para $g^0$. Esta condición se conserva bajo borrados. Devolver el vacío si falla cuesta $o(m)$ en esperanza después de recortar por capacidades, por Cauchy, pues
$$
 \mathbb E\left(\sum_{C^\circ} U_p\right)^2
 \le\left(\beta\sum_{P^\circ}U_p\right)^2+
 (\max U_p)\,\beta\sum_{P^\circ}U_p=O(m^2)
$$
y $\max U_p/m\ll n^{\tau-u}=o(1)$.

## 5. Del máximo previo a todas las estrellas

### Concentración antes de los mínimos

El máximo $F$ de §5.1 del autor admite cualquier parte de $C^\circ$, con las clases iniciales fijas. Exige las posiciones en $(H,n-2H]$, grado de posición exactamente tres, uso único y producto de parejas $>n^{1-\tau}\ell$, capacidades superiores, cota **absoluta** de cuaternas malas y (18). Se añade la prohibición previa de §7.1 cuando corresponda. Cada registro pesa uno más el número de centros en él con sus dos acompañantes en $L$, entre uno y cuatro. En particular
$$
 F\le T(C^\circ)=\sum_{r\in C^\circ}(U_r/3+V_r),\qquad
 \mathbb E T(C^\circ)=(\kappa s^2(1/3+t^2)+o(1))m .
$$
Por las medias de §3 y los costes de los recortes, $\mathbb E(T-F)=o(m)$. No se condiciona en haber acertado las marcas para aplicar la concentración. Esas marcas ya han servido para acotar la media.

Añadir un primo $p$ aumenta $F$ entre $0$ y $4U_p$. En una dirección se omite y en la otra se quita con sus registros. Ningún testigo restante lo tenía como acierto y las condiciones superiores se mantienen. El mínimo de grado se reserva para más adelante. Las mismas cotas salvo constantes valen para $T$ y para $Q$ veces la masa de una parte prefijada. Al revelar las monedas, los incrementos de la esperanza condicionada tienen forma $(I_p-\beta)\Delta_p$ con $|\Delta_p|\le c_1Q/p$ dada la historia. Para $X=n^{u+\lambda_n}$, $B=c_1Q/X$,
$$
 \sum_{p>X}1/p^2\ll 1/(X\ell),\qquad
 \beta\sum_{p>X}(c_1Q/p)^2\ll m B/\ell
$$
por suma diádica usando la cota de $\pi$. Para los dos signos, la media condicional cero y el resto de Taylor con parámetro $z/B$ acotan el momento exponencial del incremento por $\exp(O(z^2e^z\beta(c_1Q/p)^2/B^2))$. Iteración y Markov dan (20). Con $z=\tfrac12\log\ell$ y tolerancia $\alpha_n m$, el exponente es
$$
 (m/B)(-\alpha_n z+O((\log\ell)^2/\sqrt\ell)).
$$
Para cualquier función positiva $f_n=o(\log\ell)$, basta tomar $\alpha_n\to0$ tan lenta que domine $(\log\ell)^{-1/4}$, $\sqrt{f_n/\log\ell}$ y las raíces de los errores deterministas pertinentes. Entonces $\alpha_n z/f_n\to\infty$ y el error del exponente es $o(\alpha_n z)$. La unión sobre prefijos cuesta un factor $\le n+1$, absorbible por $m/B=n^{u+\lambda_n-\tau}/c_1$. Con $\lambda_n=0$ se obtiene fallo $\le\exp(-n^{u-\tau}f_n)$, también para la masa de todo $C$. Con $\lambda_n=2/\sqrt\ell$ se obtiene fallo $\le\exp(-n^{u-\tau}\exp(\sqrt\ell))$ para el máximo y las masas dentro de $C^\circ$. En este caso se compara con las capacidades deterministas y se controla $s_A$, sin exigir el control de $s_C$ ni de $s_{C\setminus A}$.

### Traslado y vetos

Sobre ese suceso elijo una realización del máximo. Para $\varnothing\ne T\subseteq C$ se pueden vetar tuplas $\mathcal F_T$ con
$$
 \sum_T\frac{|\mathcal F_T|}{\max T}
       \left(\frac1{\prod_{p\in T}p}+\frac1H\right)\le\eta_n\beta
$$
y hasta $\eta_nH$ posiciones por terna. Para $j$ uniforme entero en $[0,H)$, un testigo se traslada a $H<y+j\le n-H$, conservando exactamente los aciertos al sumar $j$ a cada clase. Para $T$ contenido en la parte elegida, cada tupla vetada impone una congruencia de $j$ módulo el producto, de probabilidad $\le1/\prod_{p\in T}p+1/H$. Marcar para borrar $\max T$ en cada conflicto cuesta en esperanza $\le\kappa sQ\eta_n\beta$ registros, por $U_{\max T}$. Los vetos de posiciones cuestan $\le\eta_n F$ registros adicionales por inyectividad del traslado de cada testigo. Existe entonces un $j$ con pérdida en el objetivo $\le4\eta_n(\kappa s m+F)=o(m)$. Borrar más primos después no crea vetos de tuplas supervivientes. Es una comparación para **cada** familia, que permite tomar el mínimo tras obtener el suceso favorable para $F$.

Los conjuntos $T_e$ no usan las clases. Si su intersección es vacía para cuatro parejas de una estrella, tras cualquier traslado permitido sus cuatro listas $\mathcal V_r$ tienen en común exactamente la clase trasladada del centro. Una alternativa común daría, al restar a cada nuevo testigo el verdadero trasladado, un múltiplo no nulo de $pq$ de módulo $<n$, con el mismo resto no nulo módulo $r$ para las cuatro parejas. La sola unicidad de la intersección inicial de $\mathcal V_r$ no es invariante bajo traslación, como muestra §9 de esta revisión.

### Control de todo prefijo de borrados

Al terminar los vetos cuento con grado cero a los primos de $C^\circ$ que se omitieron de la realización. Denoto por $D_0'$ la suma inicial de ambos déficits sobre $C^\circ$. Es a lo sumo tres veces la diferencia entre $T$ y el objetivo tras los vetos, luego $D_0'/m=o(1)$ uniforme. Sea $M_0$ la cuenta de parejas ordenadas de esta familia antes de empezar la poda. Fijo $\theta>0$ tendente a cero despacio.

* Si $r$ incumple $d_r\ge(1-\theta)U_r$ o $d_r^L\ge(1-\theta)V_r$, su déficit en una de las cuentas supera $\theta t^2U_r$. Cargo el déficit inicial correspondiente y, por cada registro perdido en esa cuenta, una pareja ordenada desde $r$ hacia una etiqueta quitada antes que causó la pérdida. Basta un destino por registro. El uso único de parejas impide repeticiones.
* Para una parte $B$ de masa $\le s\beta/16$ con $M_{\rm actual}(B,B)>\sum_B U_p/2$ se carga ese número de parejas interiores. Cubre $\theta t^2\sum_B U_p$ si $\theta t^2\le1/2$. Los dos extremos se eliminan en el mismo paso. Los cargos no coinciden con los anteriores ni con los de otros bloques.

Por tanto para todo prefijo $S$ de pasos completos, con $x=\sum_SU_p/m=\kappa s s_S/\beta$,
$$
 \theta t^2 x\le (D'_0+M_0(S,S))/m
 \le D'_0/m+\omega_n+C_2x^2,\qquad C_2=3/(\kappa s^2).
$$
La segunda desigualdad usa (18) con la tercera parte $C^\circ$, ya que $M_0(S,S)=N_0(S,S,C^\circ)$ y $s_{C^\circ}\le3s\beta/2$. Nunca se sustituye $M_0$ por la cuenta tras eliminar $S$.

Para un bloque $x_B\le\kappa s^2/16$ se tiene $x_B/2\le\omega_n+C_2 x_B^2$, también por (18) antes de su eliminación. Da $x_B\le4\omega_n$ porque $C_2x_B\le3/16$. La misma prueba admite umbral de masa $s\beta/12$ por $C_2x_B\le1/4$. Elijo $\theta$ con $D'_0/m+\omega_n=o(\theta^2)$ y $\max_{C^\circ}U_p/m=o(\theta)$, usando mayorantes deterministas. Cada paso incrementa $x$ en $o(\theta)$. En el hipotético primer cruce de $\theta t^2/(4C_2)$ se tendría $x\le\theta t^2/(2C_2)$, lo cual obligaría a $\theta t^2 x/2=o(\theta^2)$ por (22), imposible. Para tolerancia fija basta la cota estricta de la línea 412 del autor, ya que el lado izquierdo sería al menos $\theta^2t^4/(8C_2)$.

La poda termina por finitud con $s_{C^\circ\setminus A}=o(\beta)$ y (1) en cada centro. Los prefijos controlados por (20) dan $s_A=(s+o(1))\beta$ y la masa correspondiente en cada intervalo de exponentes, uniformemente en sus extremos. Con $\lambda_n=0$ queda también $s_{C\setminus A}=o(\beta)$. Para cada $u<c<v$, $|A|\ge n^c s_{A\cap(n^c,Q]}\gg_c n^{c-\tau}$ y $|A|\le Qs_A\ll n^a$. Hacer $c\uparrow v$ da $|A|=n^{a+o(1)}$, sin afirmar que se quitó $o(|C|)$.

Quedan $(\kappa s^2/3+o(1))m$ registros. El total de ternas ordenadas es $2\sum_A d_r=(2\kappa n/s)s_A^3+o(m)$. Las superiores de (18) en las siete cajas complementarias de la partición de $A^3$ dan la inferior de (2a) en cualquier caja, incluso si se solapan sus proyecciones. Con tercera parte $A$ queda (2). La condición de partes pequeñas se cumple al estabilizar. Los dos grados de cada centro son $\gg_{\kappa,s,t}\ell^3$ y las parejas tienen hojas disjuntas. Dividir la cota absoluta $\sqrt{\xi_n}U_r^4$ por $(d_r)_4$ o $(d_r^L)_4$ da $o(1)$ uniforme en ambos casos, con $(x)_4=x(x-1)(x-2)(x-3)$. Esto completa (3).

### Distribución local y margen fijo

Para intervalos de exponentes $J_1,J_2\subseteq(u,v]$ y $\mu((c,d])=\log(d/c)/s$, las masas en $A$ son $s\beta\mu(J_i)+o(\beta)$ uniformemente. Contando ambos órdenes de los acompañantes, (2a) da
$$
 \sum_{r\in S}\big(n_r(J_1,J_2)-2U_r\mu(J_1)\mu(J_2)\big)=o(m)
$$
uniforme en $S\subseteq A$. Tomando las partes de error positivo y negativo por separado, la suma de valores absolutos es $o(m)$. Para una malla de $k$ puntos hay $O(k^4)$ pares de intervalos. Tomo $k\to\infty$ despacio para que la suma de todos los errores siga siendo $o(m)$. Los centros que superan $\eta U_r$ en algún par cuestan $o(m)$ en capacidades para $\eta\to0$ suficientemente lenta. Borrarlos aumenta el déficit a lo sumo en seis por registro. Se reaplica la poda con tolerancia adecuada, pues (18) persiste. Cada centro final perdió $o(U_r)$ registros entre ambas realizaciones por (1). Siguen valiendo las aproximaciones de la malla, divididas por $2d_r$, y por encaje monótono y continuidad de $\mu$ valen para todos los intervalos. Así se obtiene §5.4.

En §5.1 con $\lambda>0$ fija el coste de retirar el tramo inicial es $O(\lambda)$ en masa determinista por Mertens. Por las cargas superiores esto da $O(\lambda)m+o(m)$ en el déficit esperado. Para (17b) la parte positiva del exceso sobre $U_r$ sigue dando $o(m)$, ya que el recorte solo reduce las cargas. Se eligen primero tolerancias fijas, después $\theta$ pequeña y luego $\lambda$ y el margen de (20) todavía menores. El déficit $O(\lambda)m$ por sí solo no garantiza el exponente exacto del cardinal ni la distribución en cada intervalo con error que tienda a cero respecto de la banda original.

También se puede comprobar la afirmación con márgenes fijos conservando el exponente del cardinal. Aplico el caso ya probado de $\lambda_n=0$ a $u'=u+\lambda<b$ y al perfil restringido, cuya pérdida no aumenta. La muestra en la nueva banda es la restricción de $C$ con la misma ley producto. Los vetos heredados siguen cumpliendo el presupuesto. Sea $s'=\log(v/u')$. Las nuevas capacidades cumplen $U'_r\le U_r$ y $V'_r\le V_r$, pues $x^2/(x+\log(v/b))$ crece para $x>0$ y $x=\log(b/u')$ decrece al subir el corte. Las razones entre capacidades son $1+O_{u,v,b}(\lambda)$. Las diferencias en (2a) y en la masa objetivo son también $O(\lambda)$ en su escala. Para mantener la misma condición de partes pequeñas se usa el umbral $s'\beta/12\ge s\beta/16$ si $s'\ge3s/4$. La cota con $U'_r$ basta. El cardinal queda $n^{a+o(1)}$, (3) sigue con error $o(1)$ y se logra fallo $\le\exp(-c n^{u+\lambda-\tau})$. La semilla con ternas puede seguir usando el mismo $b$ porque su cuenta depende de $b,v,\tau,j,\sigma$. El filtro con umbral $3V_r/4$ es más exigente que el de $3V'_r/4$, de modo que deja a lo sumo las mismas opciones y la clase real sigue pasando para $\lambda$ pequeña. En la variante de B-190 se restringe la salida ya elegida para toda la banda inicial. La nueva distribución local se refiere a la banda recortada. Al comparar con la original se admite el margen fijo. Se prescinde del control de la masa de todo $C$.

## 6. Ternas conocidas sin posiciones

### Propagación y soluciones competidoras

El conjunto de datos es la familia de ternas elegidas y las identidades y clases de una semilla de activos. Se prueban las intersecciones de cuatro parejas del mismo centro ya conocidas en sus ocho hojas. Una intersección unitaria obliga al centro en toda solución con esas ternas realizables en $I$, aunque use otros testigos. La clase verdadera siempre pertenece. La clausura es determinista, calculable por enumeración polinómica en $n$, sin indicar árboles ni cuaternas buenas.

Si la clausura $X$ tiene masa $s_X\ge\delta\beta$ con $\delta>0$ fijo y queda $Y=A\setminus X$, sea $l_r$ el número de parejas enteramente en $X$ para $r\in Y$. Todas sus cuaternas fallan, luego $(l_r)_4\le o(1)(d_r)_4$ y $l_r=o(d_r)$ uniforme por el mínimo creciente. Así $N(Y,X,X)=2\sum_Y l_r=o(m)$ y (2a) da $s_Y=o(\beta)$. Si $Y$ fuera no vacío, en esas estrellas cada pareja salvo $l_r$ aporta al menos un segundo primo en $Y$. Luego
$$
 M(Y,Y)\ge\sum_Y(d_r-l_r)\ge(1-o(1))\sum_Y U_r,
$$
en contradicción con la cota de partes pequeñas. Por tanto **cualquier** semilla de tal masa sirve para cada realización que cumple las condiciones. Si otra solución se distingue de ella en los activos y conserva las ternas dadas, solo puede coincidir en masa $o(\beta)$, pues de lo contrario habría una subsucesión con una $\delta>0$ fija.

Para $k=2,3$ parejas de productos $m_i$ tomo $J=\lfloor H/(2Q^2)\rfloor$. Entre $0\le j_i\le J$ hay una fibra de $(j_1m_1-j_im_i\bmod r)_{2\le i\le k}$ con tamaño $\ge(J+1)^k/r^{k-1}$. Dentro de ella $j_1m_1\bmod r$ determina todo el vector por ser los productos unidades y $J<r$, que sigue de $1-2v<u$. Restar un vector de la fibra da ese número de desplazamientos comunes, incluido el cero. Se puede mover cada testigo en $I$ porque $Jm_i\le H/2$ y tiene los márgenes de §1.2. La cuenta es $\gg n^{k-(3k-1)v}/\ell^k$. Los exponentes $3-8v=0{,}0552$ y $2-5v=0{,}0995$ en las dos primeras filas de la tabla justifican los límites inferiores de §6.1. Solo se piden testigos de esas parejas, sin exigir grado exacto a los alternativos.

### Semilla en el prefijo

Dentro de $A\cap L$ hay $O(n^{b-\tau})$ etiquetas, cada una de grado $d=d_r^L\gg n^{v-b}$ con proporción $1-o(1)$ de cuaternas buenas. Fijo profundidad $j$ y raíz. En cada nodo elijo una cuaterna ordenada buena con orden interior canónico y sin reutilizar etiquetas. Se construye de arriba abajo. Por emparejamiento, las etiquetas ya usadas excluyen $O_j(1)$ parejas del centro, por lo que sobreviven $\gg_j d^4$ cuaternas. Prescribir un hijo en cada una de $i$ parejas de hijos distintas cuesta en probabilidad $\ll_j d^{-i}$ condicionalmente en toda la historia, pues el centro y un hijo determinan su pareja.

Fijados lugares y valores de $k$ hojas, marco esas hojas y luego al padre de cada pareja con dos hijos marcados. El par de hijos determina la etiqueta del padre por el uso único en las ternas dadas, o la prescripción es imposible. A profundidad $i$ sean $m_i$ las marcas, $c_i$ las parejas con al menos una y $b_i$ las dobles. Se cumplen $m_i=c_i+b_i$, $b_i\le c_i$ y $b_i\le4m_{i-1}$. Para $\gamma_i=\frac47(1-8^{-i})$,
$$
 c_i-\gamma_i m_i+\gamma_{i-1}m_{i-1}
 =(1-\gamma_i)(c_i-b_i)+\gamma_{i-1}(m_{i-1}-b_i/4)\ge0.
$$
Al sumar queda $\sum c_i\ge\gamma_jk$. Las etiquetas propagadas son funciones de los datos prescritos antes de sortear el árbol. Se pueden multiplicar los costes de los hijos forzados **sin condicionar en las elecciones futuras**. Para dos árboles independientes de la misma raíz, fijado el primero, hay $O_j(1)$ prescripciones de $k$ coincidencias entre hojas. Su probabilidad total es $\ll_j n^{-(v-b)\gamma_j k}$.

Tomo una muestra auxiliar independiente del prefijo activo de densidad $\pi=n^{-\gamma_j(v-b)+\sigma}$, con $0<\sigma<\gamma_j(v-b)$ fijo. Sea $Y$ la probabilidad sobre el árbol, dada esa muestra, de que todas sus $h=8^j$ hojas pertenezcan a ella. Son distintas, por lo que $\mathbb E Y=\pi^h$. Dos árboles con exactamente $k$ hojas comunes usan $2h-k$ monedas. Se obtiene
$$
 \frac{\mathbb E Y^2}{(\mathbb E Y)^2}
 \le 1+O_j\!\left(\sum_{k=1}^h n^{-\sigma k}\right)=1+o(1).
$$
Cauchy da probabilidad $1-o(1)$ de $Y>0$ uniformemente por raíz. Con $\lceil3\log_2 n\rceil$ muestras independientes la probabilidad de que alguna raíz falle en todas es $\le n^{-2}$ eventualmente. Por Markov hay una unión válida de tamaño $O(n^{b-\tau-\gamma_j(v-b)+\sigma}\ell)$. Desde ella se resuelve todo el prefijo. Los demás activos tienen cuaternas buenas allí por (1) y (3).

Antes de pasar al límite se eligen $b$ cerca de $u$, $j$ grande fijo y $\sigma$ pequeño fijo. El exponente límite es
$$
 u-\tau-\tfrac47(v-u)=d_0-(v-u)/14,\qquad d_0=(3u-1)/2.
$$
El [control](control.py) comprueba las cuatro filas de la tabla con $j=8$ y $b-u=\sigma=10^{-8}$ dejando margen para el logaritmo. Fijadas las ternas, indicar también las identidades de la semilla cuesta a lo sumo $\exp(O(n^{d_0-(v-u)/14+\epsilon}\ell))$ códigos junto con los residuos. No se computa ahí la elección de las ternas.

## 7. Sin las ternas

### Filtro previo para cualquier perfil de pérdida $o(1)$

Asumo aquí $\kappa\ge1$. Pongo $s_0=\log(b/u)=ts$ y $k_r=\lceil3V_r/4\rceil$. Preparo antes del sorteo todos los grafos de §7.1 del autor en $L\setminus\{r\}$, para $r\in P^\circ$ y $z\bmod r$, con las clases originales y testigos en $[1-H,n]\cap\mathbb Z$. Sus números de aristas son $W_r(z)$. En los que satisfacen $W_r(z)<3s_0^2 n/(4r)$, la probabilidad de que $C^\circ$ contenga un emparejamiento de $k_r$ aristas se acota por
$$
 \binom{W_r(z)}{k_r}\beta^{2k_r}
 \le(e\beta^2 W_r(z)/k_r)^{k_r}\le(es/\kappa)^{k_r}
$$
por disjunción de los $2k_r$ extremos y $V_r=\kappa s_0^2 Q/(sr)$. Si faltan aristas el evento es imposible. Como $s<1-\log 2<1/3$, $es<1$ y $k_r\gg\ell^3$ uniformemente, la unión sobre los grafos cuesta $o(1)$ en probabilidad. El recorte superior de primos hace posible este último paso.

Se incorpora al máximo $F$ la exigencia de que **en su parte elegida**, para todos estos grafos, incluso los centrados fuera de ella, no haya dichos emparejamientos. La condición disminuye bajo borrado de etiquetas y no cambia al introducir un primo nuevo que se decide omitir. Si falla en la muestra completa devolver el vacío cuesta $o(m)$ en esperanza por la segunda cuenta de §4 de esta revisión. La cola exponencial se obtiene para el máximo con esta restricción incluida. El mero $o(1)$ de la unión no alcanzaría la probabilidad de §1.2.

Tras un traslado $j$, cualquier emparejamiento de tamaño $\ge k_r$ del prefijo activo que admita $z$ en $I$ se retraduce a uno para $z-j$ en el intervalo ampliado. Así $W_r(z-j)\ge3s_0^2 n/(4r)$. La clase verdadera pasa el filtro por (1). Para una pareja $p,q$, la progresión de testigos ampliada tiene paso $pq$ y longitud $(n+H)/(pq)+O(1)<r$ eventualmente. Aporta restos distintos. Por la cuenta de parejas,
$$
 \bar W_r\le(s_0^2/2+o(1))n/r .
$$
En la transformada sin normalizar cada pareja en frecuencia $h\ne0$ cuesta $\ll\|hpq/r\|^{-1}$ por la geométrica. Hay a lo sumo $1+n^{2b}/r$ productos distintos en cada resto y ninguno en cero. Como $2b>v$, al sumar en los restos se obtiene $\max_{h\ne0}|\widehat W_r(h)|\ll n^{2b}\ell$. Sumando primero las frecuencias por pareja, que permuta los restos no nulos, resulta $\sum_{h\ne0}|\widehat W_r(h)|\ll n^{2b}r\ell$. Parseval da
$$
 \sum_z (W_r(z)-\bar W_r)^2\ll n^{4b}\ell^2 .
$$
La separación del umbral de la media es $\gg_{s_0} n/r$, dando (23) para todas las clases, incluso cambiando las parejas según el residuo.

En un soporte fijo de tamaño $M=n^{a+o(1)}$, el prefijo tiene tamaño $O(n^{b-\tau})=o(M)$. El coste es $\le n^{(4b-2+2v+o(1))M}$ contando el prefijo y las listas. Para $c<v$ hay a lo sumo $O(n^{c-\tau})=o(M)$ etiquetas $\le n^c$, así que las opciones libres son $n^{(v+o(1))M}$. La comparación ahorra una potencia por etiqueta para $4b+v<2$. En las dos bandas estrechas las potencias límite son $0{,}2082$ y $0{,}2802$. No hay ese margen en la cuarta fila de §1.3.

### Predicción por semilla activa

Para (25) fijo un diccionario no vacío de perfiles completos con multiplicidades, un perfil objetivo que pertenece a él y un soporte $A$. Predigo por pluralidad en cada etiqueta entre los perfiles compatibles, desempatando siempre por menor residuo. Si hay un error en $A$, la verdadera clase en esa etiqueta tiene a lo sumo tantas ocurrencias como la predicha y son dos clases distintas. Registrar la etiqueta y su clase verdadera deja a lo sumo la mitad de los perfiles. Nunca se pierde el objetivo y una etiqueta ya registrada no puede volver a fallar. Tras $k$ errores se tiene $1\le 2^{-k}|\mathcal D|$, luego $k\le\lfloor\log_2|\mathcal D|\rfloor$. La restricción final equivale a exigir todos los ejemplos de la semilla a la vez, con independencia de su orden. Se obtiene una predicción sobre $P$ correcta en $A$. El soporte se indica o se fija al contar, y la semilla debe haberse elegido para este procedimiento.

Por ejemplo, tomo las 12 palabras de $\{0\}\times\{0,1,2\}\times\{0,1\}^2$, repito las tres primeras en orden lexicográfico y añado $1001,1010,1100,1111$. Para la meta $1001$ en las tres primeras coordenadas se puede registrar el error de la primera. Quedan las cuatro últimas palabras, que predicen $1000$. La proyección es correcta aunque la predicción completa no esté en el diccionario y queden compatibles que discrepan en los activos. Así, la reconstrucción de §7.2 tiene una garantía diferente de la de §6.

### Cotejo de la entrada de B-190

Revisé el [informe](../../packets/recuperacion/informe.md) y el [dictamen](../puntuacion/informe.md), incluidas las precisiones sobre las anclas. Explicito la implicación utilizada. Reservo aquí $E$ para media en $I$, $D$ para un minimizante en $P$, $J=(n^u,n^{b'}]\cap\mathbb P$ con $u<b'<v$ fijo prefijado, $T=s_J$, $r=s_P/T$, $R=|P|^2/n+\sum p^{-2}=o(1)$. Escribo $g_B=(B-1)_+$, $C(B)=E[B(B-1)]$, $w_B=Eg_B$ y $\langle f,g\rangle=E(fg)$. El resto chino da $|C(D)-s_P^2|\le R$, también en toda restricción con su masa, y $\langle D_J,g_D\rangle\ge Ts_P-R$. Se tiene $\|g_B\|^2=C(B)-w_B$. Quitar la indicadora de $D_J>0$ en el producto escalar cuesta a lo sumo $w_*$. Por expansión,
$$
 \|g_D-rg_{D_J}\|^2\le(2r-1)w_*-r^2w_{D_J}+(1+r)^2R .
$$

Escribo $L_0=\lceil10\log_2(2n)\rceil$, $\delta=L_0^{-4}$, $M_0=(\max J)^3/n>1$ y $l=\lceil256\sqrt{M_0}\,L_0/\delta^2\rceil$. Las dos listas de longitud $l$ extraen cada primo $p\in J$ con probabilidad $1/(Tp)$ y anotan su clase verdadera. Para cada par de entradas de etiquetas distintas $p,h$ se toma $F_\iota=T^2phX_pX_h/l^2$, $F=\sum_\iota F_\iota$. El promedio sobre extracciones es $D_J(D_J-1)$. Las dos medias espaciales $EF$ y $E(F/D_J)$ tienen varianza $\le8/l$ porque las celdas que no comparten índice de extracción son independientes, hay a lo sumo $2l^3$ pares dependientes y cada celda antes de dividir por $l^2$ está en $[0,2]$ por el recuento de parejas. Se usa $0/0=0$.

Para cada consulta $q,z$ de $J$ se anulan entradas con primos repetidos en la matriz
$$
 T^2phq\,E(X_pX_h X_{q,z}/D_J).
$$
Sus entradas están en $[0,M_0]$ por unicidad triple. Las medias ponderadas de fila y columna son $\le2$ al cancelar el factor de la etiqueta promediada y usar $\sum X_h\le D_J$. Su media total es $\le qE(X_{q,z}g_{D_J})$. Para una variable de media $b_1$ en $[0,M_1]$ el desvío superior $x>0$ de una media de $l$ copias tiene probabilidad $\le\exp(-lx^2/(4M_1(b_1+x)))$, aplicando Markov con parámetro $x/(2M_1(b_1+x))$, $e^z\le1+z+z^2$ en $[0,1]$ y segundo momento $\le M_1 b_1$. En la primera lista se admite incremento $\delta$ en la media de las medias de fila y $2+8M_0L_0/l$ en cada columna. Condicionada en sus éxitos, la segunda lista promedia variables acotadas por $M'=4+8M_0L_0/l$ con media $\le2+\delta$ y tolerancia $\delta$. Cada fallo cuesta $\le e^{-L_0}$ por $l\delta^2\ge16 L_0 M'$. Con Chebyshev para las primeras dos medias el fallo total es $\le16/(l\delta^2)+n^2(n+2)e^{-L_0}=o(1)$. Por tanto existe una palabra extraída de $D$ que cumple a la vez (4) de B-190.

Para esta palabra, sea $f$ la suma de las distribuciones por fila de la parada de B-190, $f^\iota=f-f_p-f_h$, $G$ la mezcla de excesos de los vértices recorridos y $e=EG$. El potencial $E\sum F_\iota\log(2+f^\iota)$ tiene segunda derivada a lo largo del segmento al vértice elegido de módulo $\le2|J|^2$, por $EF\le2$. Si la derivada inicial supera $\delta$, el paso fijo $\delta/(2|J|^2)$ aumenta el potencial en al menos $\delta^2/(4|J|^2)$. El rango es $\le2\log(2+|J|)$ y el procedimiento termina. Basta esta versión fija, con desempates deterministas.

En el soporte de $F_\iota$ ambas anclas son verdaderas, luego el vértice de $D_J$ aporta $D_J-2$. Al detenerse,
$$
 E\sum_\iota F_\iota D_J/(2+f^\iota)\le EF+\delta .
$$
Por $a/b+b/a\ge2$ con $a=D_J$, $b=2+f^\iota$ en el soporte,
$$
 E\sum_\iota F_\iota f^\iota/D_J
 \ge EF-\delta-2E(F/D_J)\ge C(D_J)-2w_{D_J}-4\delta.
$$
La consulta en cada clase multiplicada por su probabilidad en la parada y por $1/q$ acota lo mismo por $\langle g_{D_J},f\rangle+2T\delta$. Se puede adaptar la parada por la simultaneidad de las consultas. Como $0\le f-G\le1$, queda $\langle g_{D_J},G\rangle\ge C(D_J)-3w_{D_J}-6\delta$. Usando $\|g_B\|^2=C(B)-w_B$ en cada vértice y convexidad,
$$
 \|G-g_{D_J}\|^2+e\le 5w_{D_J}+2R+12\delta.
$$
Con $\Psi=rG$ y
$$
 X=(2r-1)w_*+(1+r)^2R+r^2(3R+12\delta)/5,\qquad
 x=r^2 w_{D_J}+r^2(3R+12\delta)/5,
$$
la comparación inicial da $\|rg_{D_J}-g_D\|^2\le X-x$ y la última desigualdad da $r^2(\|G-g_{D_J}\|^2+e)\le5x$. Sumo las diferencias añadiendo la coordenada $r\sqrt e$ a la segunda. Así $\|\Psi-g_D\|^2+r^2e\le(\sqrt{X-x}+\sqrt{5x})^2\le6X$.

Para todo perfil completo $B$, al sustituir $B=g_B+1_{B>0}$ en (10) de B-190,
$$
 \mathcal V_\Psi(B)-w_B
 =s_P^2+R-C(B)+\|\Psi-g_B\|^2+2E(\Psi\,1_{B=0})\ge0 .
$$
En $D$ el primer término es $\le2R$, y el último es $\le2re$. Minimizar en $B$ equivale a maximizar $\langle \Psi,X_{p,z}\rangle$ en cada primo, pues ninguna clase está obligada al hacer esta comparación. Desempatar por menor representante da una salida determinada por la palabra. Su pérdida es $\le w_*+2R+6\max(1,2/r)X=o(1)$ porque $r\to\log(v/u)/\log(b'/u)$ es finito. Si se hace variar $b'$ sin control, este último argumento dejaría de valer.

Se incluyen todas las palabras coherentes y los $H$ traslados en el diccionario, sin consultar cuáles tienen éxito. Se fija una de las salidas sin trasladar de pérdida $o(1)$ antes de sortear $C$. Para cualquier respuesta al sistema de vetos, la restricción del perfil trasladado al soporte final es la de una entrada del diccionario. La semilla de (25) se elige entre los activos en ese momento. Ni los primos de la palabra ni el minimizante tienen que transmitirse. La longitud $l=O(n^{(3b'-1)/2}\ell^9)$ implica
$$
 \log_2|\mathcal D|\le\log_2 H+2l\log_2\left(\sum_{p\in J}p\right)
 \ll \ell+n^{(3b'-1)/2}\ell^{10}.
$$
Para $\epsilon>0$ tomo $3(b'-u)/2<\epsilon$, absorbiendo los logaritmos. Se obtienen $\le n^{d_0+\epsilon}$ etiquetas activas. Con $\epsilon<(v-u)/2$ incluso el logaritmo del número de códigos con sus identidades y residuos es $o(n^{u-\tau})$. El tiempo de generar cada entrada es polinómico en $n$ con extremos racionales fijos. Solo se usan gradientes racionales y los denominadores comunes de los puntos tras $j$ pasos dividen la potencia $j$ del denominador del paso. El recorrido del diccionario entero puede ser exponencial. Esta parte aplica (17) de B-190 únicamente al perfil preseleccionado.

## 8. Modelo de estrellas separadas y consecuencia para el 688

### Ensayo de saturación sin compatibilidad entre centros

El modelo de §8.1 parte de la tabla $g^0$. Antes de recortar, su peso máximo es $O(n^{1-3u})$, sus cargas de centro, de acompañantes en $L$ y de pareja son respectivamente
$$
 (\kappa s+o(1))n/r,\qquad
 (t^2\kappa s+o(1))n/r,\qquad
 (2\kappa+o(1))n/(pq)
$$
por suma de productos de recíprocos, con diagonal y primos del centro descontados. Después de recortar se mantienen (13) y la cota del máximo. En (17a) la diferencia es cero. Se puede marcar, quitar repeticiones e imponer las dos capacidades. Las cuaternas de ocho hojas distintas satisfacen (15) por (4), antes de las podas. Para la comparación de cajas basta la concentración de marcas de §4 de esta revisión. La prueba de concentración del máximo y la de (22) siguen con las ternas como registros abstractos, sin imponer testigos, cuarto acierto, vetos ni el filtro previo. Así se justifican (1), (2), (2a), la condición sobre partes pequeñas y la primera intersección de (3).

Para realizar **una** estrella con centro arbitrario, recorro las $\asymp n/r$ posiciones interiores de esa clase. En cada pareja nueva se fijan las dos clases de sus hojas en una posición. Se evita que acierten las hojas anteriores en ella y que acierten las nuevas en los testigos ya elegidos. Hay $O(d_r)$ restricciones y cada una excluye $O(n/(rn^u)+1)$ candidatos por coprimalidad, incluida la prohibición de repetir testigo. La fracción perdida es $O(d_r(n^{-u}+r/n))=O(n^{v-2u}+n^{v-1})=o(1)$. Las etiquetas ajenas a esa estrella evitan a lo sumo $d_r=o(n^u)$ residuos por primo. Se logra el grado exacto y la segunda parte de (3) en esa estrella. Al repetir desde otro centro pueden cambiar las clases de las hojas. Por ello, un argumento que solo imponga estas propiedades a cada estrella por separado admite saturación.

### Cuantificador del tope superior

Con márgenes fijos positivos en las condiciones demostradas y alguna $\delta'>0$ fija, supóngase para cada $n$ suficientemente grande que el máximo de registros en la muestra es $\le(\kappa s^2/3-\delta')m$ con probabilidad $\ge\exp(-o(n^{u-\tau}))$. El máximo recorre las partes y las elecciones admisibles para la versión elegida, incluida la familia predeterminada si se invoca §7.2. Se puede tomar el mínimo sobre los vetos de §5.2 del máximo correspondiente. En toda hipotética subsucesión con $w_*\to0$, el suceso favorable para un perfil fijo por tamaño da simultáneamente para cada familia de vetos una respuesta de $(\kappa s^2/3+o(1))m$ registros. El suceso del tope estaría contenido en el fallo, de probabilidad $\le\exp(-n^{u-\tau}\sqrt{\log\ell})$, que es estrictamente menor para $n$ grande. El mismo razonamiento permite probabilidades menores si se prescinde del control de masa de todo $C$ en los regímenes reforzados de §5. Se necesita que la probabilidad del tope sea mayor que la del fallo en el régimen empleado.

Para las exclusiones algebraicas de [B-189 §5.3](../../packets/soporte_critico/informe.md), la probabilidad de dos primos a distancia $\le n^\delta$ es $O(\beta^2 |P|n^\delta)=o(1)$ si $0<\delta<1-2v$. Para $j\ge2$ fijo y $n^\lambda$ relaciones prefijadas de grado acotado y altura polinómica del tipo allí permitido, cada igualdad polinómica no idéntica en $j$ variables cuesta $O(Q^{j-1})$ tuplas. Se separa un coeficiente no nulo al considerar la última variable. Si se anula, la inducción acota sus ceros en las demás, y si no se anula quedan a lo sumo tantas raíces como el grado. En $p_j\mid G(p_1,\ldots,p_{j-1})$ los ceros de $G$ cuestan lo mismo y un valor no nulo permite $O(1)$ divisores primos $>n^u$. Para primos distintos el coste total en probabilidad es $\ll n^\lambda Q^{j-1}\beta^j=o(1)$ si $\lambda+ja<v$. En la ley condicionada a la ausencia de relaciones, el fallo del teorema se divide a lo sumo por $1-o(1)$. La probabilidad inferior del tope ha de valer **en esa ley**. Restar una probabilidad $o(1)$ a una ya exponencialmente pequeña no garantizaría éxito alguno.

Descartar toda subsucesión con $w_*\to0$ daría $\liminf w_*>0$. Para $0<w_0\le\liminf w_*$ y un corte fijo $\exp(-1-w_0)<c<u$, toda cobertura usa una clase por primo $n^c<p\le n$, por lo que incluye $P$. Su exceso es al menos $nw_*$ por monotonía. Su capacidad dividida por $n$ es $\le-\log c+o(1)$ por Mertens y el error $\le\pi(n)/n$ de los redondeos. Se exigiría $1+w_*\le-\log c+o(1)$, imposible eventualmente. Las coberturas en cualquier corte mayor se extenderían al menor añadiendo clases. Por el supremo se tendría $\limsup\varepsilon_n\le\exp(-1-w_0)<1/e$. La revisión **no establece la hipótesis del tope** ni una cota numérica mejor para $\varepsilon_n$.

**Siguiente ensayo.** Para el diccionario con $\epsilon<(v-u)/2$ y una salida trasladada fija, medir la masa de los $r\in C$ de un tramo superior fijo para los que el máximo de parejas disjuntas de $C\cap L$ con testigo en la clase prescrita de $r$ es $<(1-\delta)V_r$. Si para todas las salidas esa masa fuera $\ge c\beta$ con $c,\delta>0$ comunes en un suceso de la probabilidad exigida, el uso de $s_{C\setminus A}=o(\beta)$ y (1) daría la contradicción. La propiedad es necesaria incluso ampliando los compañeros de $A\cap L$ a $C\cap L$. Una cota uniforme $\le\exp(-c' n^{u-\tau})$ de la probabilidad de escapar de esa condición por salida bastaría por unión, ya que $\log|\mathcal D|=o(n^{u-\tau})$. El paso abierto es demostrar dicha obstrucción con las mismas clases en todos los centros. El número de desplazamientos de cada estrella por sí solo no la demuestra.

## 9. Ensayos adversarios

### Casos de B-192 §8.2

El [verificador del autor](../../packets/estrellas_criticas/verificar.py) reproduce los dos casos de traslado y de exterior común. Para la cuaterna de índices $0,1,2,4$ de `thinning` se usan seis hojas. El producto de las marcas es $15/2048$ y hay 20 desplazamientos comunes. Las fracciones $75/32768$ y $75/131072$ son las esperanzas de la **cantidad de desplazamientos comunes supervivientes** con seis y ocho monedas, respectivamente. Para la probabilidad de retención de esa sola cuaterna hay que dividir entre 20, dando $15/131072$ y $15/524288$. Es una precisión de interpretación de la prueba finita. En (15) la multiplicidad es un mayorante legítimo después de limitarse a cuaternas de ocho hojas distintas.

### Dos casos independientes con $n=120000$

El [programa de revisión](control.py) certifica $H=10260$ acotando el logaritmo por la serie impar de $2\operatorname{arctanh}$ con resto geométrico. Todos los primos de estos dos ejemplos están en $(n^{0{,}39},n^{0{,}48}]$, por comparación de potencias enteras. Las clases se leen de los testigos. Se comprueban los márgenes, el grado exacto, la unicidad de la clase por primo y el uso único de cada pareja. Son contrastes locales, sin las capacidades, los recortes de tamaño y producto ni las hipótesis asintóticas del teorema.

* Con centro $97$, uso las parejas $(139,263),(101,197),(103,163),(137,199)$ y los testigos $10302,29605,40178,98863$. La intersección de las listas, restando el centro, es $\{0\}$. Al trasladar todas las clases y posiciones por $H-1$ pasa a $\{0,73\}$. El desplazamiento $73$ ya pertenece a los cuatro $T_e$. La retraducción de las opciones siempre entra en las listas del intervalo ampliado en las dos situaciones. Con vetos en tuplas de tamaños $1,2,3,5$ y en posiciones por terna, se recorren los $H$ traslados. La suma de pérdidas del objetivo de §5.1 es 657, dentro del presupuesto probado por los cargos a los máximos de cada tupla.
* Tomo centros $97,101$ con terna común $(97,101,107)$ y testigo $93731$. Para el primero añado parejas $(127,151),(163,263),(103,257)$ en $18168,98096,51245$. Para el segundo, $(139,149),(191,229),(173,223)$ en $56159,31515,94943$. Las listas privadas dejan $\{29,39\}$ y $\{3,9\}$. Al recorrer todos los testigos posibles del residuo exterior módulo 107 se obtienen exactamente $(29,3)$ y $(39,9)$ con testigos comunes $93731$ y $93838$. Las dos estrellas tienen intersección vacía de los cuatro conjuntos de desplazamientos. Cada centro queda determinado al fijar el otro y las clases exteriores. Las dos soluciones conservan las mismas clases exteriores y las siete ternas, con grado cuatro en los centros y uno en las demás etiquetas. Este ejemplo impide inferir la unicidad global del test local aislado. No cumple las condiciones de propagación de §6.

### Otros contrastes de la revisión

* Las 378 combinaciones de cociente y bloque en $r=127$ incluyen ambas ramas de (8) y ambos tamaños de bloque. Se enumeran las soluciones por residuos para comparar con la cota por determinantes. En la rama de recta se agrupan los bloques y se compara con el número de enteros en la progresión de $hpq$. Para 24 niveles se verifica (6) antes de estimar el sexto momento, usando productos enteros, y la identidad centrada de Cauchy para $x=(pq)^{-1}$. La prueba asintótica de Fourier y el margen explícito están en §2.
* La traza se calcula como suma de cuadrados de entradas de $B^j$ en una matriz simétrica escalada a enteros y se compara con la expansión por paridades de los colores. Hay nueve aristas, dos de ellas paralelas, capacidades desiguales y cuatro órdenes $j=1,2,3,4$. En tres tensores de tamaño $2\times2\times3$ se usan monedas de parámetro $1/3$. Se comprueban 240 versiones condicionadas de (17c), la suma de los tres errores y la reposición de una o dos máscaras, con nueve desigualdades estrictas. El fallo provocado elimina solo el factor $\beta^k$ al reponer. La comprobación de Jensen detecta la desigualdad falsa $446/243\le1382/2187$.
* Para la poda tomo una componente de un sistema abstracto de 16 copias disjuntas del plano de Fano, con $U=7/2$, $t=3/4$, $V=63/32$, $\theta=1/2$ y cuatro etiquetas del prefijo en la componente explorada. Las demás componentes solo dan escala suficiente para que cualquier parte de la primera sea pequeña. Se exploran las 128 subfamilias de sus siete ternas, todos los prefijos alcanzables por las reglas locales y toda supresión siguiente en esa componente. Las comprobaciones de (22) antes de aplicar la superior por cajas incluyen 65.403 pasos, 17.413 por bloques. Se verifican el déficit inicial, el cargo del paso y el incremento de las parejas del prefijo. Este ensayo comprueba la contabilidad y no exige distribución de cajas a la unión de componentes.
* Para el árbol se calcula por programación dinámica la mínima cantidad de parejas con alguna marca para cada número de hojas prescritas y cada estado de la raíz hasta profundidad tres. Se obtienen 1.076 estados, con igualdad en el extremo de todas las hojas. Para (25) se comprueban todas las decisiones de corrección del diccionario de §7 en todos los soportes, con 363 finales de recorrido y nueve casos de predicción exacta en los activos con semilla no vacía, ambigüedad y predicción completa fuera del diccionario.

## 10. Dos variantes del filtro de listas para otra revisión

Estas observaciones son adicionales al dictamen del texto de autor y quedan separadas de su aceptación.

### Menor exigencia sobre $\kappa$ con el mismo filtro

En §7.1 del autor el umbral final $k_r=\lceil3V_r/4\rceil$ puede mantenerse para $\kappa>2s/3$ fijo. En efecto, en un grafo de $W$ aristas prefijado, si en la muestra hay un emparejamiento de tamaño $k$, hay al menos $\binom{k}{j}$ de tamaño $j$ para todo $1\le j\le k$. La esperanza del número de estos últimos es a lo sumo $\binom Wj\beta^{2j}\le(W\beta^2)^j/j!$ porque los $2j$ extremos son distintos. Por Markov,
$$
 \mathbb P(\text{hay un emparejamiento de tamaño }k)
 \le \frac{(W\beta^2)^j}{(k)_j}.
$$
Si $W\beta^2\le\theta k$ con $0<\theta<1$ fija, tomando $j=\lfloor(1-\theta)k/2\rfloor$ para $k$ grande resulta un mayorante $(2\theta/(1+\theta))^j\le\exp(-c_\theta k)$. El control comprueba 60 casos de esta comparación de momentos en dos grafos de ocho vértices, enumerando las muestras con probabilidades $1/5,1/3,2/3$.

Para $\kappa>2s/3$ elijo $\delta>0$ con $4(1/2+\delta)s/(3\kappa)<1$. En los grafos originales con $W_r(z)<(1/2+\delta)s_0^2 n/r$ se aplica la última cota con $\theta=4(1/2+\delta)s/(3\kappa)$ y $k=k_r$. Como $k_r\gg\ell^3$ se puede imponer la prohibición previa exactamente como en §7 de esta revisión. La media del grafo de listas sigue siendo $\le(1/2+o(1))s_0^2 n/r$, con margen fijo hasta el umbral, y el argumento de Parseval da la misma cota (23). Si se modifica el filtro final a $\lceil(1-\alpha)V_r\rceil$ con $\alpha>0$ fija suficientemente pequeña, basta $\kappa>s/2$ eligiendo $(1/2+\delta)s/((1-\alpha)\kappa)<1$. La clase verdadera sigue pasando por (1).

### Un filtro de umbral mayor mediante una segunda selección

Para cualquier $0<\kappa<1$ se puede pedir la cota de listas con el umbral de $\kappa'=1$, que es más exigente para cada residuo posible. Esta variante no da la misma cota para todas las opciones del umbral menor. Parto de la realización final con $\kappa'=1$ y todas las restricciones necesarias, para cada conjunto de vetos. Se mantienen los activos, las clases y el traslado. En particular, el test de listas de $\kappa'=1$ sobre esas clases ya pasó, sin usar la información de cuáles eran los registros. Ahora solo hace falta escoger menos registros para ajustarse a las capacidades $\kappa$ veces las de esa realización.

Escribo $U'_r,V'_r$ para las capacidades anteriores, $U_r=\kappa U'_r$, $V_r=\kappa V'_r$. Mantengo cada registro independientemente con probabilidad $q=\kappa(1-\alpha)$ donde $\alpha=\ell^{-1/2}$. Las siguientes cotas se aplican condicionalmente a una realización dada. Para una suma de marcas de Bernoulli independientes con pesos en $[0,6]$ y media $E_0$, Taylor con ambos signos da un momento exponencial centrado $\le\exp(Cz^2 E_0)$ para $0<z\le1/6$, pues la suma de las varianzas es $\le6 E_0$. Con Markov, si $E_0\le D$ y $0<h\le1$, un desvío de $h D$ tiene probabilidad $\le2\exp(-c h^2 D)$ eligiendo $z$ proporcional a $h$.

* En los dos grados, las medias son a lo sumo $(1-\alpha)$ por la nueva capacidad y al menos $(1-o(1))$ por ella. El desvío de $\alpha/2$ veces la capacidad cuesta $\le 2\exp(-c'\ell^2)$ por el mínimo $\gg\ell^3$. La unión en los centros da (1) con probabilidad $1-o(1)$.
* Para una parte pequeña $S\ne\varnothing$, la cuenta previa de parejas interiores era $\le \sum_S U'_r/2$. La media actual es $\le(1-\alpha)\sum_S U_r/2$. Superar $\sum_S U_r/2$ cuesta $\le2\exp(-c''|S|\ell^2)$, sumable en todas las partes porque hay a lo sumo $n^j$ de cardinal $j$.
* Cada caja de ternas ordenadas tiene pesos entre cero y seis y media $O(m)$. Tomo un mismo $D=C_3m$ con $C_3$ suficientemente grande. Un error de $\alpha D$ cuesta $\le2\exp(-c'''\alpha^2 m)$. La unión sobre cajas funciona porque $|A|\ll m/\ell^3$ por el mínimo de capacidad y $\sum_A U'_r=O(m)$. Queda (2a) tras multiplicar por $q$ y absorber el error de $1-\alpha$, y de ahí (2). Si se pide también §5.4, para cada centro hay a lo sumo $(n+1)^4$ pares de intervalos distintos sobre las etiquetas. La misma concentración con $D=2U'_r$ y $h=\alpha$ conserva la proporción tras dividir por el nuevo grado.
* Las cuaternas malas solo disminuyen en número y los grados finales conservan una fracción fija de los iniciales. Por tanto (3) se mantiene. Las condiciones aritméticas y los vetos son hereditarios. Las dos pruebas de reconstrucción se aplican al nuevo sistema en sus dominios.

La probabilidad condicional positiva basta para elegir esta segunda selección separadamente para cada realización y cada familia de vetos. No se pierde probabilidad en el enunciado sobre $C$.

## 11. Procedencia y reproducción

La base de la reserva de revisión es `bd906365dd0d32629ca5d8decd4bff1135223cda`. La rama `r20/lectura_criticas` se inició en `7fe4c55e64ad56bcd0444d7740c6e361e12e6152`, versiones de estado, prioridad y catálogo `37/6/61`. La única diferencia fue la reserva. Clave de alcance `96beb73ebc2754b778e004bdf64bf65bfcbeb89b0128c215288d4101dd5dfa09`. La reserva de producción se hizo en `2d63bb3dd4eef28e3119f47b6437bed0c343954e`, versiones `31/6/54`. Las huellas del relevo de autor coinciden con la copia de revisión, que ya incluye B-190. La referencia local `main` coincidía al inicio con la copia, sin remoto. Volví a comparar en `2fee7434596d9a5982d1d405c8887d92611ab332` (`37/6/62`) y `c75bd2cadaf44fb1982579b58c18d40711f14281` (`37/6/64`). En ambas se mantienen la ficha, reserva y entrega de B-192 y las fuentes contrastadas.

Leí las instrucciones de entrada, el procedimiento, el estado, el obstáculo, la ficha y los dos ficheros de B-192 completos. Las cinco fuentes de la ficha se leyeron completas. También leí los informes y dictámenes de B-189 y B-190, los antecedentes B-52 y B-102 y las secciones de recuentos y muestreo indicadas en la tabla. No falta ninguna premisa usada en las pruebas anteriores. Los programas de trabajos anteriores sirven como comprobaciones ejecutadas o cotejo de huellas, sin revisión integral de su código. La consulta del diario, mapa, historial de intentos y secciones ajenas a las dependencias fue selectiva. De B-184 proceden las alturas y el árbol, de su revisión el cómputo por niveles de las marcas y de B-189 la muestra crítica y el máximo previo con vetos. El tratamiento de niveles medios, cajas y podas simultáneas es de B-192. El apartado 10 de esta revisión queda fuera del dictamen de esas fuentes.

| Fuente desde `research/` | Alcance del cotejo | SHA-256 |
|---|---|---|
| `packets/estrellas_criticas/informe.md` | Completo | `663f71d22ecf5940824cf15da5acbfe060d08c1a340eb8d2305ee3dc8716f2b4` |
| `packets/estrellas_criticas/verificar.py` | Completo y ejecución | `f9144da7d33ca80c6036d76a15677d8c857988adea02fd6c5676cdd47b2e0564` |
| `packets/estrellas_criticas/gate0_receipt.json` | Recibo | `d180848d1cd41d205620e374402c36c3917fcb6eae61ddc7b89d287b32d86642` |
| `packets/emparejadas/informe.md` | Completo | `c0d9b3140d50f30bc10238ca6797b41be07dfcc31259f53b6ec009a062e22b07` |
| `packets/emparejadas/alcance.md` | Completo | `4b44e058af54aa253b81e292e9877735393a005867284df1848927745e9d7513` |
| `packets/emparejadas/verificar.py` | Ejecución | `92c20ee1d589e1c5b4b385c573be53b1c03bf261d397d4af27e5f6d3af83e055` |
| `reviews/estrellas/informe.md` | Completo | `046fd8ffead65ac65c3227c26a135f4de20f6ccf93a30371ddce982a21c7cb6a` |
| `reviews/estrellas/control.py` | Ejecución | `31983e9d577ad4b966f1c8a1653d1a4a79e654f2462a6917d9c371057bfcc18e` |
| `packets/soporte_critico/informe.md` | Completo | `8f9f72932fe03030b313ce84c184f164663a51807f5cc942c5e13ed23e602598` |
| `packets/soporte_critico/alcance.md` | Completo | `081045f353743a51bb0d37ae55d07373f83fb16319430f0b2daf956f3210af41` |
| `packets/soporte_critico/verificar.py` | Ejecución | `6fb77385a6a87cc94860b9e79fe5df3cf62c809a8d5dee531770237414c81cbc` |
| `reviews/soporte/dictamen.md` | Completo | `858790b2441a7dfdf5b224529858df13ae9d4c8baea26958aa8a0d6e25acbe80` |
| `packets/recuperacion/informe.md` | Completo | `1a88f46f2fe5c97eca7925aaaaa3d65d51a578b88f9fa541a1b952d0ed502cab` |
| `packets/recuperacion/verificar.py` | Ejecución | `eccf626dfb4c42961a0d86298c485ba411281a36caee80f9b8f58c70bcca0e7e` |
| `packets/recuperacion/alcance.md` | Completo | `a86884f1e38f9d647e1be0f54d5d358edfe097a5241827f178a3f9c0b837bdd0` |
| `reviews/puntuacion/informe.md` | Completo | `4071ee622e6eafa637e47b713f0dbc628e194d59fe828a4bd59073c56182830d` |
| `reviews/puntuacion/control.py` | Ejecución | `7d120423cf119d3713bb56e5e628c430a53b590ac8e37d70f58c8571809ea0a8` |
| `packets/global/logaritmica.md` | Completo | `dcc2d0fd2c3e2e9dd4901bc8152748d430cc1f2f79c3384c014b0062302e7390` |
| `packets/global/verificar.py` | Huella | `32dd9ffa59c2b4e0b34cdaa94a8f30d34504c960e52f7e9f30d53f60307fbbfa` |
| `packets/distancia/informe.md` | Completo | `b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9` |
| `packets/distancia/verificar.py` | Huella | `c37caa971a742afcbeccdb7b044b5c145f87c4f3d52c9755dc39cdda9c07c125` |
| `packets/poisson_minimo/informe.md` | §§1 y 5.2 | `9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c` |
| `packets/poisson_minimo/verificar.py` | Huella | `07a4dd814cc9152aae02a7637a0ccf583e78b3cb8facdee4f63f70fc4e17112b` |
| `packets/listas_intervalo/informe.md` | §1 y recuentos iniciales de §2 | `1bf6ffa6246bd25d9efb473415b98baacd29466a03309ea325270e04a62c7224` |
| `packets/listas_intervalo/verificar.py` | Huella | `7ccb85e28c41c6b2b776d9eed3d950ce704721764c038982e372b8566f0e085a` |
| `reviews/separadas/informe.md` | §1 | `27190f18b7273427c92b5d40536d23c3211ac6cc5fa3fc60815083aaa0792958` |
| `reviews/separadas/control.py` | Huella | `aa0088ae3a33527690409f5a890a01d7d1d067038883dcf679ed192c26c816cd` |
| `packets/adversaria/informe.md` | Inicio de §1 | `ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1` |
| `reviews/ley_grado/informe.md` | Recuentos de §1 | `d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1` |

Desde la raíz de la copia, Python 3.12.14. Reproduje las cuatro modalidades con salida y código separados y límite de diez segundos por proceso. Los siguientes comandos permiten repetirlas.

~~~sh
git status --short --branch
git remote -v
git rev-parse HEAD main
sha256sum research/packets/estrellas_criticas/* research/reviews/criticas/*
for f in research/reviews/criticas/control.py \
         research/packets/estrellas_criticas/verificar.py \
         research/packets/emparejadas/verificar.py \
         research/reviews/estrellas/control.py \
         research/packets/soporte_critico/verificar.py \
         research/packets/recuperacion/verificar.py \
         research/reviews/puntuacion/control.py
do
  python3 -B "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f"
  python3 -B -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/criticas/control.py --json
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/estrellas_criticas --strict-warnings --require-receipt --json
git diff --check
git diff --no-index --check /dev/null research/reviews/criticas/informe.md
git diff --no-index --check /dev/null research/reviews/criticas/control.py
python3 -B tools/check_public.py
~~~

Los siete programas devolvieron `0, 10, 0, 10`, con la misma salida por modalidad con y sin optimización. Para B-192 las huellas de las salidas normal y adversaria, incluyendo el salto final, fueron `df96fba43db0422c8400ccec888022dda627a0bb9fc23ddd3203462527903fe0` y `d57481ed9bc671df5efd47abc873f48048ec97739306b2106856d906e6d34667`. Coinciden con las del informe. Los otros ensayos adversarios reprodujeron la ambigüedad de tres parejas y del ciclo en B-184, el incremento negativo por el cuarto acierto en B-189, el fallo de las anclas con desplazamiento uno y la media incorrecta al muestrear uniformemente en B-190.

Mi [control independiente](control.py) tiene huella `e72cfb0cbcf08ad12992f06c08d919321ba4c91a10f9531ae835b354d9a42190`. Sus salidas normal y adversaria tienen huellas `81f7b56ebeacc341cf9912392659f60ecc8a912299ee2a7a81ddb4488b6908d3` y `2167666460208b3d289bcd229478c7232181aea7781edd15241d03282ef167c8`.

~~~text
CONTROL_OK bandas 4 alturas (378, 24) aristas 9 máscaras (240, 9) casos (([[0], [0, 73]], 657), [(29, 3), (39, 9)]) podas (65403, 17413) árbol 1076 emparejamientos 60 predicción (363, 9)
VIOLATION: Jensen al reponer máscaras 0 [1] 446/243 > 1382/2187
~~~

Pasaron sin avisos el control estático de la revisión y el de B-192 con su recibo. No se suministró manifiesto de constantes. Las diferencias no dieron diagnósticos de espacios. En `--no-index` el código 1 refleja la diferencia frente al vacío. El control público de la copia dio `1858 archivos, 356 módulos, 181 lemas y objetivos, 54 investigaciones y 4 reservas. Control local OK.` Los cálculos finitos acompañan al argumento escrito. No se ejecutó Lean, no se cambió el estado matemático y no se resolvieron las preguntas generales del 688.
