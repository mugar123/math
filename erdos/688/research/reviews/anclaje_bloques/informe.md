# B-216 · Qué preserva el alineamiento por un primo

Codex, lectura_anclaje, 26 de diciembre de 2026. Revisión independiente de la [nota de equilibrio](../equilibrio/traslados.md) sobre [B-214](../equilibrio/alcance.md) y [B-208](../../packets/una_opcion/alcance.md). Reserva de revisor `462001b919fd66e1be2539fdffd4e8cb445fa8e1878069efc7f59232354983cf`. Base `7470458fc3dc9f38bc43719b4824509f8071b397`, copia en `r20/lectura_anclaje` a `eb06969bb62198426c649d2fefc6620d4feb8412`, versiones 51/7/89. Al inicio la referencia local main coincidía con la copia, sin cambios locales ni remoto.

## 1. Pregunta y pruebas previstas

Escribo $(a,b]$ para los primos $n^a<p\le n^b$ con $n$ entero grande. Mantengo $A=(0{,}368,0{,}390]$, $T=(0{,}390,0{,}499]$ y, dentro de $T$, $Q=(0{,}390,0{,}470]$, $P=(0{,}485,0{,}490]$, $D=(0{,}490,0{,}499]$. En $[1,n]$ se elige una clase por primo de $A$. Con $U_A$ el indicador de su unión y $E$ la media uniforme allí,
$$
 U_1=\sum_{r\in T}\min_{z\bmod r} E[U_A 1_{x\equiv z\bmod r}].
$$
Para cada $r\in T$ se fija cualquier minimizante. Denoto por $s_C$ la suma de $1/r$ y por $D_C$ el grado de las clases elegidas en $C$.

Reviso si **para toda** elección inferior hay un mismo tramo de una fila de $P$ y un mismo conjunto de bloques $J$ para todos los $h\in D$, con las tres propiedades de la nota y (5). En (6) reviso la afirmación para todas las clases libres de $Q$ y todos los $J$ admitidos. Los parámetros son
$$
 Y=\lfloor\sqrt n\rfloor,\quad B=\lfloor n^{0{,}005}\rfloor,\quad
 H=\lfloor n^{0{,}499}\rfloor,\quad \eta=U_1+n^{-0{,}001}.
$$
Ensayo primero la pérdida al recortar una fila de anclaje y al mover el origen de cada bloque al múltiplo anterior de $h$. Una posible falsación consiste en dejar el origen sin mover y conservar el mismo residuo local. Examinaré también el intercambio de orden entre elegir los índices y promediar en $h$, el coste de un único residuo elegido y las combinaciones de varios traslados. Cierro al decidir cada paso y localizar la primera desigualdad que falta para excluir el primer residuo en masa positiva. Tal exclusión en el régimen de soporte pequeño separaría $U_1$ de cero y mejoraría $1/e$ para el #688.

## 2. Dictamen por pasos

**Favorable como prueba escrita** de las tres propiedades y de (1)–(6) con las cuantificaciones de la nota. El tramo se obtiene para todo perfil inferior, con error según su coste. Las estimaciones (4) y (6) valen incluso sin partir de filas minimizantes. La cota que faltaría para mejorar el problema es una afirmación sobre el **primer** residuo. Mantengo aparte la variante de [varios bloques](nota.md).

### 2.1. Desde el intervalo original hasta un tramo común

Rehago el paso de [B-196 §1](../../packets/choque_entre_bandas/informe.md), [B-208 §5.1](../../packets/una_opcion/informe.md) y [§6.3 de lectura_pasos](../una_opcion/informe.md). Para exponentes fijos $0<a<b\le1$ uso $s_{(a,b]}=\log(b/a)+O_a(1/\log n)$. La suma de $\log p$ sobre las potencias primas en $(m,2m]$ está acotada por $\log\binom{2m}{m}\le2m\log2$ por diferencia de pisos. Sumar en potencias de dos da $\sum_{d\le x}\Lambda(d)\ll x$, con $\Lambda(p^j)=\log p$ y valor cero en los demás enteros. Al factorizar $\lfloor x\rfloor!$, pagar los pisos con esa cota, dividir por $x$ y retirar las potencias mayores con la serie convergente $\sum_{k\ge2}\log k/(k(k-1))$, resulta $\sum_{p\le x}(\log p)/p=\log x+O(1)$. La sumación parcial da las masas y separar en $\sqrt x$ da $\pi(x)\ll x/\log x$. En los coeficientes centrados siguientes se usan las masas **finitas**.

Pongo $l=D_A,m=D_T,d=l+m,g=(l-1)_+,w=(d-1)_+-g$ y $r=s_T/s_A$. Si $l>0$, $w=m$, y en el resto $w=(m-1)_+$. Así
$$
 (w-rg)^2+w+r^2g
 =2(1+r)1_{l>0}m+m(m-1)+r^2l(l-1)-2rlm.
$$
Para dos primos distintos el resto chino da su producto de masas con error de módulo $\le1/n$ en media. Los términos principales de las últimas tres expresiones suman $(s_T-rs_A)^2$ menos diagonales no negativas. Puesto que $E1_{l>0}m=U_1$ y $r\asymp1$, resulta
$$
 W=E(d-1)_+\ll U_1+(|T|+|A|)^2/n\ll U_1+n^{-0{,}002}.
$$
Aquí $W$ está dividido por $n$. El mismo cálculo da, para $B_c=\sum c_p 1_{x\equiv b_p\bmod p}$ con primos en $A\cup T$ y $\sum c_p/p=0$,
$$
 E1_{d\ge2}B_c^2\le2\|c\|_\infty^2 W+(\sum|c_p|)^2/n.
$$
Los términos distintos ya tienen el soporte pedido y su principal es $-\sum c_p^2/p^2$. En la diagonal vale $d1_{d\ge2}\le2(d-1)_+$. Este es el recorte de [B-192 §3.1](../../packets/estrellas_criticas/informe.md).

Escribo $x'=D_Q,y'=D_D,v=x'+y',b=D_P$, $\alpha=s_Q/(s_Q+s_D)$, $\beta=s_P/(s_Q+s_D)$ y $f=x'-\alpha v$. Sea $\phi(x',y')=1_{v>0}+f^2/v$, con $0/0=0$ aquí y en adelante. Donde $bv>0$ tenemos $d\ge2$, $b\le d-1$ y
$$
 b f^2/v \le \beta f^2+|b-\beta v|\,|f|
 \le(\beta+1/2)f^2+(b-\beta v)^2/2.
$$
Los dos cuadrados son de vectores centrados con coeficientes acotados. Resulta $E[b\phi]\ll U_1+n^{-0{,}002}$. Pagar $1_{b>0}$ en lugar de $b$ perdería los sitios repetidos entre filas.

Sea $N=BY$. Con $1\le b_p\le p$ se usan exactamente $\lfloor n/(pN)\rfloor$ tramos de $N$ índices en cada progresión $b_p+p j$, $p\in P$, $j\ge0$. Es válido aun si $b_p=p$. El peso cubierto, con multiplicidad por fila, es
$$
 \frac Nn\sum_{p\in P}\lfloor n/(pN)\rfloor
 \ge s_P-|P|N/n\ge s_P-n^{-0{,}005}.
$$
Está separado de cero. El coste medio de algún tramo es $\ll U_1+n^{-0{,}002}$ por no negatividad. Empezando en $b_p+p j_0$ las clases de índice del tramo son $(b_r-b_p)p^{-1}-j_0\bmod r$ para cada $r\in Q\cup D$. Esto fija **una** clase $z_q$ o $a_h$ para todo el tramo. En él uso los grados $X,Z$ de las dos familias, $V=X+Z$ y $F=\phi(X,Z)$.

Al menos la mitad de los bloques ordinarios de $Y$ índices tienen coste medio a lo sumo dos veces la media total. Si esta es cero todos sirven. La paridad más frecuente entre los que sirven da $J\subseteq\{0,\ldots,B-1\}$, sin consecutivos y de tamaño $\ge B/4$. Queda determinado antes de evaluar los cambios de origen. Se permite que las clases de toda la banda $D$ influyan en su selección.

### 2.2. Las franjas de borde, (3), la puntuación y (2)

Para $i\in J$ pongo $s_i(h)=h\lfloor iY/h\rfloor$ e $I_i=[\max(0,iY-H),(i+1)Y)$ en enteros. Escribo $X_i^h(t)=X(s_i(h)+t)$ en $0\le t<Y$ y análogamente para las demás cantidades. El defecto del inicio $iY-s_i(h)$ está en $[0,h)$, así que los bloques están en $I_i$. Incluso las envolventes $I_i$ para distintos índices son disjuntas, porque $H<Y$ eventualmente. En $i=0$ el borde izquierdo añadido es vacío. Como $F\le2V$, la ampliación izquierda cuesta a lo sumo
$$
 2H(s_Q+s_D)+2(|Q|+|D|)\ll Y n^{-0{,}001}.
$$
Se descarta el extremo derecho solo al pasar al bloque trasladado. Queda (3), $\sum_{u\in I_i} F(u)\ll Y\eta$, y en particular $E_t F_i^h\ll\eta$ para **todo** $i,h$.

Para $x,y$ los dos grados, $v=x+y$, $l'=xy/v$, se tiene
$$
 (1-\alpha)^2 x+\alpha^2 y-(l'-L)_+
 =(x-\alpha v)^2/v+\min(L,l').
$$
La derecha es $\le L\phi(x,y)$ para $L\ge1$. Las dos medias lineales del bloque dan $G=s_Qs_D/(s_Q+s_D)$ con error en módulo $\le (|Q|+|D|)/Y$, de ambos signos posibles. Se obtiene la propiedad 1 con error $O_L(\eta)$.

La fila con $t\equiv a_h\bmod h$ siempre corresponde a $u\equiv a_h\bmod h$ en índices absolutos del tramo, pues $h\mid s_i(h)$. En comparación con el bloque ordinario, esta fila añade a lo sumo un punto por la desigualdad estricta $iY-s_i(h)<h$. Puede también perder uno. La longitud $m_h(z)=\#\{0\le t<Y:t\equiv z\bmod h\}$ satisface $m_h(z)\ge Y/h-1\ge Y/(2h)$ eventualmente. Por tanto
$$
 \sum_{h\in D}\frac1h E_{h,a_h}^{\,t}\frac1{1+X_i^h(t)}
 \le\frac2Y\left(|D|+\sum_{iY\le u<(i+1)Y}\frac{Z(u)}{1+X(u)}\right).
$$
Donde $X\ge\alpha V/2$ el cociente cuesta a lo sumo $2\,1_{V>0}/\alpha$. En el resto $V\le4(X-\alpha V)^2/(\alpha^2 V)$. Así se obtiene (2) dividiendo por $s_D\asymp1$. Para umbral real $K\ge1$ el coste de $X<K$ es al menos $1/\lceil K\rceil$. Esto da $O(K\eta)$ para la unión de los fallos de dos bloques en el sorteo conjunto de $h$ con peso $1/(h s_D)$ y luego $t$ uniforme en la propia clase. No se expresa con ello una cota por separado para cada primo.

### 2.3. La media del traslado, (4) y (1)

Fijo un par ordenado $i\ne j$ de $J$. Sea $k(h)=(s_j(h)-s_i(h))/h$. Como $Y>h$ eventualmente, $k(h)\ne0$, y
$$
 |k(h)|\le \max(i,j)Y/h < BY/n^{0{,}490}\le n^{0{,}015}<q
$$
para cada $q\in Q$. Usar el máximo de los dos índices evita pagar una unidad en la diferencia de pisos. Las dos orientaciones sirven.

Divido $D$ por $R\le h<2R$ doblando $R$ desde $n^{0{,}490}$, con los extremos originales aún impuestos. Corto cada intervalo en trozos de longitud $\Delta=R^2/N$ salvo el último. Hay a lo sumo $2R/\Delta$ porque $R\le N$. Dentro de cada trozo cada función $iY/h,jY/h$ oscila a lo sumo uno. Por tanto los pisos toman a lo sumo dos valores cada uno y $k$ a lo sumo cuatro. Para cada valor **realizado** de $k$ y cada $q$ la congruencia $kh\equiv z_q-u\bmod q$ deja una sola clase posible de $h$. Cabe prolongar el último trozo para contar primos con ese valor de $k$ ya fijado. El extremo nuevo no aporta nuevos valores necesarios de $k$.

Reconstruyo aquí la criba de Selberg de [B-208 §3.3](../../packets/una_opcion/informe.md). Para $\gamma=0{,}004$, $R^2/N\ge n^{0{,}475}$, $\Delta/q\ge n^{0{,}005}$ y $q>n^\gamma$. Pongo $L_0=\lfloor n^{\gamma/8}\rfloor$, $G_0=\sum_{m\le L_0}\mu(m)^2/\varphi(m)$, $y_m=\mu(m)/(\varphi(m)G_0)$,
$\lambda_d=d\sum_{d\mid m,\ m\le L_0}\mu(m/d)y_m$. Al quitar de la suma armónica los múltiplos de cuadrados de enteros $j\ge2$ se pierde como máximo la fracción $\sum_{j\ge2}j^{-2}\le3/4$, de modo que $G_0\gg_\gamma\log n$. Se tiene $\lambda_1=1$, $|\lambda_d|\le L_0$ y por inversión $\sum_{m\mid d,\ d\le L_0}\lambda_d/d=y_m$.

Cada primo considerado supera $L_0$, así que el cuadrado de $\sum_{d\mid h,\ d\le L_0}\lambda_d$ lo cuenta. Al sumar ese cuadrado en la clase módulo $q$, el resto chino vale para todos los mínimos comunes múltiplos $[d,e]$, coprimos con $q$. La cuenta es
$$
 \frac{\Delta}{q}\sum_{d,e}\frac{\lambda_d\lambda_e}{[d,e]}+O(L_0^4)
 =\frac{\Delta}{q}\sum_m\varphi(m)y_m^2+O(L_0^4)
 =\frac{\Delta}{qG_0}+O(L_0^4).
$$
La igualdad usa $\gcd(d,e)=\sum_{m\mid d,\ m\mid e}\varphi(m)$. Aun redondeando extremos reales, el término de error es admisible ya que $L_0^4\le n^{\gamma/2}$. La criba cubre también la congruencia cero.

Multiplicando por $1/R$ y sumando los trozos se paga $O(1/(q\log n))$ por banda diádica. Se absorben las $O(\log n)$ bandas y se suma en $q$ mediante $s_Q=O(1)$. Así sale (4), uniformemente para $u\in\mathbb Z$ con $X$ extendido por sus congruencias. Una suma sin la partición corta sobre todos los posibles $k$ no da esa constante uniforme.

En particular, si $S_i\subseteq I_i$ es independiente del primo sobre el que se promedia,
$$
 \sum_{h\in D}\frac1h E_t X_j^h(t)1_{s_i(h)+t\in S_i}
 \le \frac1Y\sum_{u\in S_i}\sum_{h\in D}\frac1h X(u+k(h)h)
 \ll \frac{|S_i|}{Y}.
 \tag{A}
$$
Tras el cambio de variable, se añaden solo términos no negativos. Con $S_i=\{u\in I_i:V(u)>0\}$, (3) da $|S_i|\ll Y\eta$. El paso de $X_j^h$ a $V_j^h$ usa
$$
 V\le 2X/\alpha+4(X-\alpha V)^2/(\alpha^2V),
$$
por los mismos dos casos de §2.2. El segundo término cuesta $O(\eta)$ en cada bloque trasladado de $j$. Dividir por $s_D$ da (1). La puntuación mixta es $\le Z_j^h 1_{X_i^h>0}$, también controlada. Para $i=j$ la diferencia es cero, y en cambio $E_t V_j^h1_{V_j^h>0}=s_Q+s_D+O(n^{-0{,}001})$.

### 2.4. Residuos, (5) y (6)

Uso las definiciones de la nota
$$
 \delta_X=\frac1{|J|Y}\sum_{i\in J}\#\{u\in I_i:X(u)>0\},\qquad
 c_h(z)=\frac1{|J|}\sum_{i\in J}E_{h,z}^{\,t}\frac1{1+X_i^h(t)} .
$$
En el tramo seleccionado (3) paga $\delta_X$ y (2) promediada en $i$ paga $\sum_h c_h(a_h)/h$, como afirma (5).

Para $X,J$ libres con las condiciones del enunciado, $|J|\ge2$ eventualmente. Tome $i,j$ uniformes ordenados distintos, además de $t$ uniforme de la clase $z\bmod h$. Pongo $a=X_i^h(t)$, $b=X_j^h(t)$ y $w_h(z)$ la media de $b1_{a>0}$. Si $a=0$, el primer término derecho de
$$
 (1+b1_{a>0})^{-1}\le(1+a)^{-1}+(1+b)^{-1}
$$
vale uno, y en otro caso basta el segundo. Por convexidad y las dos marginales uniformes, $(1+w_h(z))^{-1}\le 2c_h(z)$. A continuación
$$
 \sum_h\frac1{h^2}\sum_z\left(\frac1{2c_h(z)}-1\right)_+
 \le\sum_h\frac1{h^2}\sum_z w_h(z)
 \le 2 E_{i\ne j}\sum_h\frac1h E_t X_j^h1_{X_i^h>0}
 \ll\delta_X .
$$
La segunda desigualdad usa $1/m_h(z)\le2h/Y$. La última es (A) con $S_i=\{u\in I_i:X(u)>0\}$. Se recupera (6) sin suponer la existencia de clases de $D$.

Para $0<\tau\le1/4$ defino $M_h=\{z:c_h(z)\le\tau\}$. Cada marcado aporta al menos $1/(4\tau)$ al sumando positivo de (6). Por ello
$$
 \sum_h |M_h|/h^2\ll\tau\delta_X,\qquad
 \sum_{h:a_h\notin M_h}1/h\ll\eta/\tau
$$
donde solo la segunda usa la elección de (5). Si $\eta\to0$, para todo $\epsilon>0$ fijo basta $\tau=C_\epsilon\eta$ con $C_\epsilon$ suficientemente grande para retener todo salvo masa $\le\epsilon$ y tener fracción media $O_\epsilon(\eta^2)$. El orden de elección de la constante y de $n$ es importante.

## 3. Falsación de extensiones y alcance para el #688

* **Origen sin alinear.** Si $Y=17,h=7,i=2,a_h=0$, sin mover el bloque se exige $t\equiv1\bmod7$, mientras en el bloque cero se requiere $t\equiv0$. El inicio alineado es 28 y añade el punto 28, fuera del bloque ordinario. La pérdida de un punto al pasar de un extremo al otro importa aunque el tamaño no cambie.
* **Selección adaptativa.** Para cada par, Markov en (1) da masa normalizada $O(\eta/\lambda)$ para una coincidencia media mayor que $\lambda$. Lo mismo vale en media de pares y para todo conjunto prefijado de $m$ pares la unión cuesta $O(m\eta/\lambda)$. No hay en el antecedente una tasa que haga pequeño este coste al tomar $m=|J|(|J|-1)$. Una matriz de indicadores, con una sola entrada encendida por fila de $h$ y las entradas repartidas entre pares distintos, puede tener cada promedio de columna pequeño y el promedio del máximo igual a uno. Es una falsación de la inferencia entre medias, no un ejemplo de progresiones del teorema.
* **Cambiar la medida.** Aun con un buen $h$, la clase que usa el alineamiento representa $m_h(a_h)/Y=1/h+O(1/Y)$ del bloque. En ella $V_i^h>0$ automáticamente. Si $X_j^h\ge K$ en toda esa fila, su contribución garantizada a la media de (1) es al menos $K m_h(a_h)/Y$. Para $K$ fijo esta garantía es $O_K(n^{-0{,}490})$, compatible con $O(\eta)$. La pequeña media en (1) no excluye (2). El control independiente realiza ambas situaciones en una miniatura.
* **Contar el primer residuo.** Para una clase en cada primo el coste en el lado de los marcados es $\sum_h h^{-2}\le n^{-0{,}490}s_D$. Tanto $\eta^2\ge n^{-0{,}002}$ como la cota de (6) con $\delta_X$ sustituida por su techo $O(\eta)$ y $\tau$ fija permiten ese coste. Ni la ganancia en los residuos posteriores ni el intercambio de $z$ con el promedio en $h$ demuestran que falte el primero.

Bastaría probar que hay $\tau,\delta,\epsilon>0$ fijos tales que, eventualmente, para **todo** perfil de $Q$ y $J$ admisible con $\delta_X\le\delta$, la masa $\sum_{h:M_h=\varnothing}1/h$ es al menos $\epsilon$. Entonces $\delta_X+\sum_h \min_z c_h(z)/h\ge\min(\delta,\tau\epsilon)$ y por (5) se tendría $\liminf_n\min U_1\ge d_0>0$. En toda cobertura de corte $c<0{,}368$ el exceso por $n$ paga cada clase de $T$ sobre la unión de $A$. La capacidad total por $n$ es $\log(1/c)+o(1)$ por la masa y el redondeo de a lo sumo $\pi(n)=o(n)$ sitios. Por monotonía de los cortes quedaría $\limsup\varepsilon_n\le \exp(-1-d_0)$, ya que $1/e<0{,}368$ por la serie de $e$ hasta grado ocho.

Preciso la relación con (R). La existencia de los bloques de (5) se obtiene de la **prueba de transferencia** de (R), que paga todos los bloques con peso de anclaje. Excluir esa existencia daría un déficit para la versión de tramos y una mejora en el #688. La sola existencia de un bloque libre de longitud $Y$ con $\Phi=o(1)$ no proporciona por sí misma $B$ bloques de clases comunes. Por tanto no deduzco de ese criterio un déficit para el mínimo libre de (R) en un solo bloque, ni para su equivalente (S), sin otra implicación.

## 4. Procedencia, controles y relevo

Leí las instrucciones de entrada, estado, procedimiento y obstáculo, las siete fuentes de B-216 íntegras, la ficha, reserva y los relevos pertinentes. Consulté selectivamente el diario, intentos, mapa, otros antecedentes y los dos programas de B-208. Para los insumos usados rehice la prueba de masas de B-72 §1, la comparación de B-196 §1, el recorte de B-192 §3.1 y la criba del §3.3 de B-208. No se necesitan el levantamiento de los rectángulos ni los resultados externos sobre frecuencias para el dictamen. Para la nota adicional usé B-75 (4) y B-204 §2. Los cuadrados de criba siguen el método de Selberg y el argumento por intervalos de frecuencia es la forma elemental de la gran criba de Gallagher. No he revisado artículos externos. La comparación con B-210 se limita al informe escrito y su uso de la integralidad. La nota añade un coste recíproco y la elección de las subbandas tras ver el residuo. No revisa el proyecto de formalización de la puntuación armónica.

### Fuentes en la copia

Los SHA-256 siguientes identifican las siete fuentes de B-216 y las referencias adicionales.

~~~text
d739e082dd046299eb98e491f9b9b0e39a29ee0a2f8a8b82b563dbe1330e579c  research/packets/una_opcion/alcance.md
896e291c3d65af45d84cea26b0ac9506319e83f2e4f1e25fca778df82baa4035  research/packets/una_opcion/informe.md
8f707bfd854d9b0e8654c66cfd9abcae9892994e778d19801f43446fc7790759  research/reviews/una_opcion/informe.md
74684478cf680e8bd5b7753656765eed80c696ceabcf6aa90227fa52e1b3ebb4  research/reviews/equilibrio/alcance.md
c11f20d0d44524638585c8ea060ada13771f44c4fc90e0146f7ef1e7b60b66eb  research/reviews/equilibrio/informe.md
918bff572c30394a98b89e3dd3e07305762569d0ac71fd1212a69fe8807de162  research/reviews/equilibrio/traslados.md
c54e9328ca21050190a3b95a4817aaf0351e788ddc6f5f29bd34080ac3456fb2  research/reviews/equilibrio/control.py
ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1  research/packets/adversaria/informe.md
76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59  research/packets/choque_entre_bandas/informe.md
663f71d22ecf5940824cf15da5acbfe060d08c1a340eb8d2305ee3dc8716f2b4  research/packets/estrellas_criticas/informe.md
b358516a0e6cc2201b08345abf5568a495cc6158fa62519ef20eef7cef39bef9  research/packets/universales/informe.md
ec8c9c9028ae6dbe8a09f4d385aa17ebbb62fcf77b87f887bb0ea769737dedf9  research/reviews/entera_cuarta/informe.md
8bef954a4971aa9119aeff2bcd6cc90f2e9809be062ca84fe38fef567d03c29f  research/packets/primera_lean/informe.md
e807717c56cb266e746336a3656bb20e37ac7a789114aae7600d0071c459659c  research/packets/una_opcion/verificar.py
c217d6e64e6e4114e755888e3410e5be53891bda6939ffac340aeb3216ce9c58  research/reviews/una_opcion/control.py
7f8a1c2f0a023aa6e806527cc2c0f63c94ca34fabcab67ab06a1b490a57c8ab0  docs/STATE.md
ee682b8d995d7382957d1d9ea85cb8b11b5c414d565643351050f606bfbf8440  docs/research/priority-state.json
8ed10916e62f4cad1cc7e59598b8104973255d4d484bcbb3128e291124c72557  research/reviews/anclaje_bloques/control.py
f754660c6a35c1e244e9d094ba008bc4f9ab059f3e9776c81e919576bd81c075  research/reviews/anclaje_bloques/nota.md
~~~

### Ejecuciones

Con Python 3.12.14 ejecuté desde la raíz de la copia los siguientes controles y comparé códigos, salidas y huellas.

~~~sh
for f in research/packets/una_opcion/verificar.py research/reviews/una_opcion/control.py research/reviews/equilibrio/control.py research/reviews/anclaje_bloques/control.py
do
  python3 -B "$f"
  python3 -B -O "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f" --self-test
done
d=research/reviews/anclaje_bloques
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings "$d/control.py"
git diff --check
for f in "$d"/*; do git --no-optional-locks diff --no-index --check /dev/null "$f"; done
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

Para cada programa los códigos fueron 0, 0, 10 y 10 sin texto por el canal de errores. Las salidas optimizadas coincidieron byte por byte con las ordinarias. Doy los SHA-256 en orden de programa y dentro de cada uno en orden de salida positiva y de falsación.

~~~text
a41ee980f719744c8457c68f69b37b64e21f812f78f40a43e038a1b0c506a80d  una_opcion
455f6f58f1b53da133f196db6f382b49917d4df4174970be1787a6be55acd33c  una_opcion
7eb8d6963528426b67d26c59d0c1a313b350bb8481a234ec0e941b55c7934413  lectura_pasos
db6f39edce380036050f1a4a4352893f22435f28762f42527778f1f4ea1c56e6  lectura_pasos
ab60d1b7c5d10eefbe8e212c66266d47b45b66ac3ec40148bb6407a2be2baa98  equilibrio
fdb953445ac52b812f69ee6e4c9a0d2d9e11d14efa44395c5dd635f7a986470f  equilibrio
6ff504f6ec9c30a47cf76183b506fabe2cdd632769e5cbf2cd58fc8f353e35c1  lectura_anclaje
ae5b1a000ff8ca2fcfd57e4969a733eb9e10eac55462b790799995fdeb04af9c  lectura_anclaje
~~~

Reproduje la criba de 360 clases del autor, los 120 bloques del primer dictamen, los 504 bloques de equilibrio y las 23.683 consultas de su ensayo de traslados. Los tres controles negativos detectaron, en orden, el levantamiento inválido de un rectángulo, el cupo imposible y el pago insuficiente por sustituir el grado de anclaje por su indicador. El último programa contrasta su ensayo en miniatura con nueve pasos y tres bloques, usando máximos de las clases y la desigualdad puntual de Jensen. Esas comprobaciones finitas no prueban (4).

El [control independiente de esta revisión](control.py) dio

~~~text
CONTROL_OK criba (678, 325, 489) bloques (36, 36, 4, 64389, 2, 10148) frecuencias (266901890, 12, 200, 4) anclajes (42900, 69, 9, 429, 994) cotas ('39.212', '39.599')
VIOLATION: clase desplazada 4327 bloque 2 predicción [11246, 15573] sitios reales [12981]
~~~

* La criba contrasta 678 clases, incluidos módulos compuestos de la nota, con 325 casos por encima del término principal y 489 con algún primo. Desarrolla los pesos de Möbius y cuenta directamente en intervalos descentrados.
* En $Y=5623$, $B=7$, $J=\{0,2,4,6\}$, se reservan 36 primos de $Q$ para dos filas prescritas, con tres testigos por sitio. Se añaden 36 posiciones de las clases propias y se pierden cuatro al alinear. En las 64.389 clases se comprueban la convexidad y el presupuesto ponderado. Hay dos candidatos a tolerancia $1/4$. En ambos, cada par de bloques tiene grado de $Q$ al menos tres en los dos lados de toda la clase propia, con media de coincidencia de (1) menor que $1/2$ en el bloque. Las medias de los máximos adaptativos son estrictamente mayores que el máximo de las medias. Añadir los términos de las envolventes en (A) cuesta 10.148 incidencias sumadas sin ponderar. La mutación conserva el inicio ordinario y por ello consulta posiciones de otra clase. El mismo recuento directo la detecta.
* El muestreo comprueba (N2) y el paso por celdas de frecuencia con energía entera 266.901.890 y ocupación máxima 12. Se contrasta la congruencia del denominador en 200 grupos, cuatro con módulo uno. En un tanteo anterior con $Y=4013$ el soporte de la miniatura excedía el umbral auxiliar $|J|Y/4$. El ejemplo final usa primos mayores de $Q$ y conserva ese margen. Ninguna miniatura pretende reproducir las bandas asintóticas.
* En $n=4873$ se ensayan tres perfiles, uno obtenido por minimización. Se recorren 42.900 consultas con subbandas, 69 grupos de la partición de cuadrados y 429 clases con resultados distintos según las subbandas. Para los tres perfiles y los tres $h$ la suma de mínimos por ancla es estrictamente inferior al mínimo conjunto. Se omiten términos positivos de la cola en 994 consultas parciales por ancla. Se contrasta (N5), el signo de las diagonales de (N6), la absorción del error con el cuadrado de B-204 y la envolvente para (N8)–(N9). Los logaritmos de la nota usan 14 términos de $2\sum_{j\ge0}v^{2j+1}/(2j+1)$ con $v=(x-1)/(x+1)$ para $\log x$ y resto a lo sumo $2v^{29}/(29(1-v^2))$. Se comprueban los signos de la cuadrática en los extremos racionales.

La inspección estática pasó sin errores ni avisos. Las comparaciones no dieron diagnósticos de espacios. En los archivos nuevos la comparación fuera del índice devuelve 1 por diferencia con el vacío. El control público de la copia dio «2039 archivos, 383 módulos, 201 lemas y objetivos, 74 investigaciones y 5 reservas. Control local OK.». Sin ejecución de Lean ni verificación global.

### Cotejo y relevo

A las 20:02 UTC la referencia local main era `ed8654886fd104af173be3df69ae87719f291e0e` en 55/8/90. La copia sigue en 51/7/89. Comparé en base, copia y dicha referencia las fuentes de las fichas B-208, B-214 y B-216, las evidencias de los relevos de B-208 y B-214 y los cinco informes adicionales B-72, B-75, B-192, B-196 y B-204. No variaron. La ficha B-216 es idéntica y la reserva se mantiene desde la copia. Las decisiones posteriores de estado no alteran las premisas revisadas.

**Relevo.** Recomiendo aceptar la prueba de equilibrio en su [nota original](../equilibrio/traslados.md), con la excepción por par y las dos medidas precisadas arriba. La [nota adicional](nota.md) queda para un contraste distinto. En la pregunta del primer residuo el primer paso pendiente es controlar la reutilización de una clase de $Q$ en muchas filas de $h$ con el mismo origen. Una prueba concreta sería excluir en masa positiva la intersección de listas de las cuatro consultas del §3.4 de la nota. No se ha excluido el primer residuo ni mejorado la cota general del #688.
