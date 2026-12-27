# B-331 · Dos aciertos, parejas sin etiquetas repetidas y elección posterior de filas

Codex, producción **dos_aciertos**, lote 221, 27 de diciembre de 2026 UTC. Prueba escrita de autor. La pregunta es si la suma de máximos de (R) en el [anexo B de la lectura de B-325](../../reviews/lectura_local325/informe.md) tiene el orden de la densidad de los aciertos dobles, al menos en esperanza después de fijar las clases. El primer ensayo fue fijar cada pareja alta y contar visitas en la progresión cuyo paso es el producto de los dos primos. Contrasté el transporte del máximo a través de la esperanza, los centros comunes y la posibilidad de usar una misma etiqueta en varios sitios. El criterio de cierre fue obtener una pérdida fija, eliminar una hipótesis esencial o demostrar la primera obstrucción.

**Resultado principal.** En §§2–4 sustituyo la cota suficiente para el #688 por una condición que solo pide una probabilidad positiva de éxito y permite elegir **a la vez y después de la muestra** qué fracción de los sitios dobles conservar y qué fracción de los primos bajos probar. Se pueden tirar casi todos, siempre que las dos fracciones sigan separadas de cero, la segunda en masa recíproca. En cada fila se cuentan solamente parejas disjuntas en etiquetas. Más aún, §4.2 da un solo reparto de primos bajos entre los sitios con cuotas proporcionales a $1/p$ en **todos** los subconjuntos de sitios a la vez, con error total $o(kN)$ para $k$ asignaciones por sitio y escala $N$ de la muestra. Se puede trabajar con $n^{0{,}051905+o(1)}$ primos muestreados, en franjas nuevas. Demuestro la necesidad con clases libres, sin imponer que las franjas cubran el intervalo. El argumento de selección simultánea usa solo las incidencias de las clases verdaderas. No necesita acotar la energía de las proyecciones de una función sobre todas las clases de cada primo. En §4.1 demuestro otra versión con restos cortos distintos mediante bloques de traslaciones. En ella las etiquetas se pueden exigir además separadas por $10^{-3}/\tau$.

**Frontera del método.** En la escala de (R) justifico intercambiar esperanza y máximos con un error despreciable. Al adelgazar más, ese intercambio falla incluso para un centro común y aun exigiendo emparejamientos. En §5 calculo el orden exacto del primer momento de los máximos en ese ejemplo. Cuando se mantienen todos los sitios, la posibilidad de retirar los primos del extremo superior elimina ese coste en el ejemplo. En §5.3 demuestro (R) uniforme, con término principal, para cualquier $U$ permitido cuyas clases provienen de un centro racional de altura restringida.

**Sigue abierta la cota superior para las clases libres**, tanto (R) como la condición suficiente de (6). No he probado una mejora incondicional de $1/e$.

## 1. Qué dice el muestreo del lector

Uso $I=\{1,\ldots,n\}$, $E$ para media en $I$, $\mathbf E$ para esperanza del sorteo y $L=\log n$. Las franjas son de primos, con extremo izquierdo excluido,
$$
 R=(n^a,n^b],\qquad Q=(n^u,n^v],\qquad
 1/e<a<b<u<v<1/2.
$$
Cada primo tiene una sola clase $a_p$, de indicadora $I_p$. Pongo $s_F=\sum_{p\in F}1/p$, $d_F=\sum_{p\in F} I_p$ y $C_{p,z}=\{x\in I:x\equiv z\bmod p\}$. El máximo de una familia de cantidades $h_{p,z}$ se suma como $\sum_{p\in R}\max_{z\bmod p}h_{p,z}$. Por separabilidad equivale a maximizar la suma eligiendo una sola clase de cada primo bajo.

Recuerdo las entradas sobre primos de [B-325, §5](../consistencia_local/informe.md) y [B-287, §1](../consultas_distintas/informe.md). Para exponentes fijos $0<h<j$, la masa de $(n^h,n^j]$ es $\log(j/h)+O_h(1/L)$. En efecto, $\sum_{p\le x}\log p\ll x$ sumando por escalas los divisores primos de $\binom{2m}m$ en $(m,2m]$, con redondeos por potencias de dos. En la factorización de $\lfloor x\rfloor!$ los suelos de $x/p$ cuestan $O(x)$ en el logaritmo y las potencias superiores cuestan $O(x\sum_{d\ge2}\log(d)/(d(d-1)))$. Resulta $\sum_{p\le x}(\log p)/p=\log x+O(1)$ por integración de $\log t$, y la fórmula de masa por sumación parcial. Además $\pi(x)\asymp x/\log x$. La cota superior se obtiene separando en $\sqrt x$. Para la inferior, cada primo aporta a lo sumo $\log(2m)$ al logaritmo de $\binom{2m}m\ge4^m/(2m+1)$ porque cada potencia aporta a lo sumo uno a la valoración. En particular para una constante $D$ suficientemente grande hay $\gg X/\log X$ primos en $(X,DX]$.

### 1.1. Reducción a un primer momento antes de la muestra

Para la franja del lector fijo $(a,b,u,v)=(0{,}368,0{,}369,0{,}490,0{,}499)$. Uso $T=n^{0{,}115}$, $\beta=1/(4T)$. Fijadas las clases de $Q$, sorteo $U$ con monedas independientes de parámetro $\beta$ por etiqueta. Sean
$$
 \Phi(U)=\sum_{p\in R}\max_z\#\{x\in C_{p,z}:d_U(x)=2\},
 \qquad
 H_\beta(x)=\binom{d_Q(x)}2(1-\beta)^{(d_Q(x)-2)_+}.
$$
Sea $G$ el suceso $|U|\le8\beta |Q|$, $s_U\le 8\beta s_Q$. El ensayo uniforme (R) pide $\Phi(U)\ll n\beta^2$ para todo $U$ con esos topes y todas sus clases. Para el ensayo en esperanza obtengo, uniformemente en la tabla inicial,
$$
 \boxed{\quad
 \mathbf E[1_G\Phi(U)]
 =\mathbf E\Phi(U)+o(n\beta^2)
 =\beta^2\sum_{p\in R}\max_z\sum_{x\in C_{p,z}}H_\beta(x)+o(n\beta^2).
 \quad} \tag{1}
$$

En cada sitio la probabilidad exacta es $\beta^2 H_\beta(x)$. Al cambiar una moneda $q$, el recuento en $C_{p,z}$ varía a lo sumo en $n/(pq)+1\le 2n/(pq)$ por el resto chino. La suma de los cuadrados de esas cotas es $\ll(n/p)^2 n^{-u}$, por $\sum_Q1/q^2\le n^{-u}s_Q$. Para justificar la concentración, revelo las monedas sucesivamente. Cada incremento de la esperanza condicionada tiene media condicional cero y está en $[-c,c]$ para la cota de cambio $c$. Por la cuerda de la exponencial su momento exponencial a parámetro $h$ es a lo sumo $\cosh(hc)\le\exp(h^2c^2/2)$. Al multiplicar y usar Markov con los dos signos se obtiene probabilidad de desvío de módulo mayor que $z_0$ a lo sumo $2\exp(-z_0^2/(2\sum c^2))$. Así, salvo probabilidad $O(n^{-5})$, el error simultáneo en cada clase es $O((n/p)n^{-u/2}\sqrt L)$, sumable en $p$ con coste $o(n\beta^2)$. Para $G$, las sumas de cuadrados son $|Q|$ y $\le n^{-u}s_Q$ respectivamente. Sus fallos tienen probabilidad menor que cualquier potencia inversa, ya que $|Q|\ge n^u s_Q$ y $\beta^2 n^u\gg n^{0{,}26}$. Los fallos se pagan por $\Phi\le n s_R+|R|$.

Esta cuenta no supone independencia entre posiciones de la misma fila. Identifica un máximo determinista equivalente a la cota esperada en esta escala. No da el máximo sobre todas las muestras.

### 1.2. Deducción del margen si el primer momento queda acotado

Para cualquier elección en $R$, sea $w=E(d_R+d_Q-1)_+$, $A=E d_Rd_Q1_{d_Q\le T}$ y $B=E d_R d_Q(d_Q-1)1_{d_Q\le T}$. Tenemos $Ed_Q^2=O(1)$, $Ed_Rd_Q=s_Rs_Q+o(1)$ por parejas, con errores de redondeo $O(n^{2v-1}+n^{b+v-1})$. Por $3a>1$ cada terna distinta de $R$ se reúne como máximo una vez. Así $Ed_R^3\ll1+n^{3b-1}$. Para $S=n^{0{,}110}$, el coste del recorte de $A$ es a lo sumo
$$
 (S/T)Ed_Q^2+(Ed_Q^2\cdot Ed_R^3/S)^{1/2}=o(1)
$$
separando $d_R\le S$ del resto. Cauchy con peso $d_R$ en $1\le d_Q\le T$ da $A^2\le w(A+B)$, pues allí el exceso paga $d_R$. En ese recorte $H_\beta\ge(3/8)d_Q(d_Q-1)$. Si se tuviera $\mathbf E[1_G\Phi(U)]=O(n\beta^2)$, (1) daría $B=O(1)$ para toda elección y por tanto $w\ge\delta>0$ uniformemente.

Esto también comprueba el anexo B sin pasar máximos por esperanza. Condicionada la retención de una pareja en un sitio de grado $2\le d_Q\le T$, la probabilidad de un tercero es $\le1/4$. Cada tope de $G$ falla con probabilidad $\le1/4$ eventualmente por Markov, pues las medias condicionadas son $\le 2\beta|Q|,2\beta s_Q$. Las realizaciones exactas son disjuntas según la pareja. Se obtiene la cota inferior $\beta^2 d_Q(d_Q-1)/8$ para $G$ y grado dos. Esta desigualdad se aplica a la fila verdadera antes del sorteo. La maximización posterior solo aumenta su contribución.

### 1.3. Qué queda si se exige que no se repitan los primos altos

Fijada una fila $C_{p,z}$, represento una visita mediante una arista $\{q,r\}$ de un grafo sobre los primos altos. Es simple porque $pqr>n$. Puede haber muchas aristas diferentes en un mismo sitio antes de imponer grado exacto. En un grafo con $h$ aristas y grado máximo $\Delta$, retengo cada vértice con probabilidad $\tau$ independientemente. Escribo $Y$ para el máximo número de aristas retenidas disjuntas en vértices. Se permite eliminar después cualquier arista, para la cota superior. Para $t>0$,
$$
 \mathbf E(1+t)^Y\le (1+t\tau^2)^h\le e^{t\tau^2 h}.
 \tag{2}
$$
En efecto, cada una de las $\binom Yk$ partes de un emparejamiento máximo es un emparejamiento retenido. Hay a lo sumo $\binom hk$ candidatos, cada uno de probabilidad $\tau^{2k}$. Se suma en $k$. En sentido inverso, toda arista retenida sin vecina retenida puede usarse a la vez que las demás de ese tipo. Su probabilidad es al menos $\tau^2(1-2\tau\Delta)$. Si el grafo contiene todas las parejas de cada sitio admitido, esta arista ya tiene exactamente dos aciertos en la muestra.

Por tanto, con $h_{p,z}$ aristas originales, $h_p=\max_z h_{p,z}$ y $Y_{p,z}$ el máximo tras exigir grado exacto en esos sitios,
$$
 \tau^2(1-2\tau\Delta)h_p
 \le \mathbf E\max_z Y_{p,z}
 \le \frac{\log p+t\tau^2 h_p}{\log(1+t)} .
 \tag{3}
$$
La primera cota usa una fila fijada de antemano y la segunda Jensen y (2) sumada sobre las $p$ filas. No se sortea una muestra por fila. Esto vale asimismo con una pareja entre dos colores prefijados, exigiendo un solo acierto en cada color. Cualquier tercero en el sitio compartiría una de las dos etiquetas en otra pareja bicolor.

En particular, en las franjas originales, para un $U$ **arbitrario** de (R) tomo solo los sitios donde $d_U=2$. Adelgazo ahora ese mismo $U$ con probabilidad $\tau=n^{-(1-b)/2}/\beta$. En cada fila una etiqueta incide en $\le 2n^{1-a-u}$ sitios, de modo que $\tau\Delta\ll n^{-0{,}0585}$. Por (3) con $t=1$ y $\sum_{p\in R}\log p\ll n^b$, (R) es equivalente a
$$
 \mathbf E\sum_{p\in R}\max_z Y_{p,z}\ll n^b \tag{4}
$$
uniformemente en esos $U$ y clases, **conservando la máscara de sitios originales**. Aquí $\tau^2 n\beta^2=n^b$. Los sitios de grado tres o mayor en $U$ que se vuelven dobles al adelgazar no se incluyen en esta equivalencia. A continuación doy un criterio que se lee sin esa máscara.

## 2. Un criterio con descarte de sitios y de primos

Conservo las restricciones iniciales entre $a,b,u,v$. Escojo $t>0$ con
$$
 \gamma=(1-b)/2,\qquad
 3b-1<t<\gamma,\qquad \gamma>1-a-u.
$$
Pongo $T=n^t$, $P=n^b$, $\tau=n^{-\gamma+o(1)}$, $N=n\tau^2=n^{b+o(1)}$. Las dos elecciones que usaré son

| $a$ | $b$ | $u$ | $v$ | $t$ | $\gamma$ | $v-\gamma$ |
|---|---|---|---|---|---|---|
| 0,368 | 0,369 | 0,490 | 0,499 | 0,115 | 0,3155 | 0,1835 |
| 0,367900 | 0,367910 | 0,367940 | 0,367950 | 0,115 | 0,316045 | 0,051905 |

Divido $Q$ en dos colores $Q_1,Q_2$ por el exponente $(u+v)/2$, que pertenece al primero. Abrevio $d_i=d_{Q_i}$, $s_i=s_{Q_i}$. Primero se fijan las clases de **todo** $Q$. Cada etiqueta se incluye en $V$ independientemente con probabilidad $\tau$, y $V_i=V\cap Q_i$. Considero los sitios de dos aciertos
$$
 W=\{x:d_{V_1}(x)=d_{V_2}(x)=1\}.
$$
Con probabilidad $1-o(1)$ hay $n^{v-\gamma+o(1)}$ primos muestreados, por §1 y la varianza binomial. En particular $N$ puede ser $P/(\log L)^2$ o $P$. En exponente, el tamaño de la muestra se puede acercar tanto como se quiera a $(3/e-1)/2$ por arriba. Basta tomar $a$ cerca de $1/e$ y después $b,u,v$ muy próximos. Se tiene $3b-1<\gamma$ para $b<3/7$, y $\gamma>1-a-u$ ya por $a>1/3$, $u>b$.

Cada $x\in W$ lleva una pareja con una etiqueta en $V_1$ y otra en $V_2$. Para $S\subset W$, $J\subset R$ pongo
$$
 M_J(S)=\sum_{p\in J}\max_z\nu_{p,z}(S),
$$
donde $\nu_{p,z}(S)$ es el máximo número de sitios de $S\cap C_{p,z}$ con parejas disjuntas en etiquetas. Se permite reutilizar las etiquetas entre primos bajos distintos. La elección de $S$ es común a todos los primos.

**Teorema de necesidad.** Si hay una sucesión de elecciones de las clases de $R,Q$ con $n\to\infty$ y $w\to0$, entonces para cada $\eta>0$ fijo se tiene a lo largo de ella
$$
 \frac{|W|}N-s_1s_2 \xrightarrow{\mathbf P}0,\qquad
 \boxed{\quad \min_{\substack{S\subset W,\ |S|\ge\eta N\\
                              J\subset R,\ s_J\ge\eta}}
               \frac{M_J(S)}N \xrightarrow{\mathbf P} +\infty .\quad}        \tag{5}
$$
Tomo mínimo vacío igual a infinito. La segunda conclusión vale incluso sustituyendo cada máximo por la fila verdadera $z=a_p$ de la sucesión. Por ejemplo, dado $C>0$, para todo $S$ admisible, salvo una masa recíproca $o_{\mathbf P}(1)$ de primos de $R$, debe haber más de $CN/p$ aristas disjuntas en la fila verdadera. De lo contrario se podría tomar como $J$ el conjunto de excepciones, con $M$ de filas verdaderas $\le Cs_R N$.

**Criterio suficiente abierto.** Fijadas unas franjas y una tasa permitida como arriba, bastaría encontrar $C<\infty$ y $\eta>0$ fijos, con $2\eta<\lim\min(s_R,s_1s_2)$, tales que para todo $n$ suficientemente grande y toda elección en $Q$,
$$
 \boxed{\qquad
 \mathbf P\big( |W|<\eta N\ \ \text{o bien}\ \
   \exists S\subset W,\ J\subset R:
   |S|\ge\eta N,\ s_J\ge\eta,\ M_J(S)\le CN \big)\ge\eta .
 \qquad}                                                                 \tag{6}
$$
Para decidir el suceso bastan las clases de la muestra. El mínimo permite descartar los primos del extremo superior, según hará falta en §5. No se piden cotas de los demás percentiles. La primera alternativa evita exigir una cantidad de sitios que quizá no exista en una tabla arbitraria.

En efecto, (6) excluiría toda sucesión con $w\to0$, por (5), y por tanto daría un $\delta>0$ uniforme con $w\ge\delta$ eventualmente. A exponente $c=\exp(-1-\delta/2)<1/e$, las dos franjas siguen presentes entre $n^c$ y $n$. La cantidad total de incidencias es a lo sumo $(1+\delta/2+o(1))n$, por las fórmulas del §1 con un sitio de holgura por primo. El exceso es monótono al añadir clases y es al menos $\delta n$. Quedarían al menos $(\delta/2-o(1))n$ huecos. Por monotonía del conjunto de primos disponibles esto implicaría $\limsup\varepsilon_n\le c$ en el #688.

### 2.1. Dónde se acumulan las parejas si el exceso tiende a cero

Para probar (5), fijo $\eta$ y recorto un poco $R$ por arriba. Elijo $\theta\in(0,b-a)$ fijo con $s_{R\setminus R_0}<\eta/2$ eventualmente, donde $R_0=(n^a,n^{b-\theta}]$, $P_0=n^{b-\theta}$. Escribo $r=d_{R_0}$, $s=s_{R_0}$, $D=d_R+d_Q$, $\sigma=s_R+s_Q$, $H=\{D\ge2\}$.

Para pesos reales $|c_\ell|\le1$ en $R\cup Q$ tales que $\sum c_\ell/\ell=0$ se tiene
$$
 E1_H\Big(\sum c_\ell I_\ell\Big)^2\le2w+O(n^{2v-1}).                         \tag{7}
$$
La diagonal cuesta $\le E1_HD\le 2w$. Los términos fuera de la diagonal solo viven en $H$ y por el resto chino su suma es $-\sum c_\ell^2/\ell^2+O(n^{2v-1})$. Así, tomando $c_\ell=1_{\ell\in R_0}-s/\sigma$, se tiene $E1_H(r-sD/\sigma)^2=o(1)$. Fijo $c_0>0$ menor que la mitad del límite de $s/\sigma$. En $H\cap\{r<c_0 D\}$ la media de $D^2$ es $o(1)$, entendiendo siempre que se pone cero fuera del conjunto indicado.

Para el extremo de grados altos necesito
$$
 E r^2 1_{r>c_0 T}=o(1).                                                     \tag{8}
$$
Por §1.2, $E r^3\ll1+n^{3b-1}$, de modo que (8) es inmediata por $t>3b-1$. Este recorte solo servirá para impedir una tercera etiqueta en el sitio. Al cobrar los conflictos de parejas usaré los dos pesos recíprocos de §3.1, lo que evita un recorte más severo.

Elijo $h_n\to\infty$ despacio, con $h_n w\to0$ y $h_n\le L$. Defino
$$
 \mathcal G=H\cap\{c_0 D\le r,\ h_n\le r,\ D\le T\}.
$$
En $r\ge c_0D$, la parte de $H$ con $r<h_n$ cuesta a lo sumo $2h_n w/c_0$ en media de $D^2$. La de $D>T$ cuesta $o(1)$ por (8). En consecuencia
$$
 E D^2 1_{H\setminus\mathcal G}=o(1),\qquad
 E d_1d_2 1_{\mathcal G}=s_1s_2+o(1).                                    \tag{9}
$$
Aquí $Ed_1d_2=s_1s_2+O(n^{2v-1})$ es la cuenta directa de parejas. Esta etapa usa solo las filas verdaderas. Guarda la masa de parejas y no necesariamente la mayor parte del intervalo.

## 3. Muestreo de las parejas y selección simultánea de los primos

Llamo incidencia a una terna $(q,j,x)$ con $q\in Q_1$, $j\in Q_2$ y $I_q(x)I_j(x)=1$, y buena cuando $x\in\mathcal G$. Es muestreada si se eligen $q,j$. Es exacta si además $x\in W$.

Las incidencias muestreadas, con multiplicidad, son
$$
 \sum_{x\in I}d_{V_1}(x)d_{V_2}(x)
 =n s_{V_1}s_{V_2}+O(|V|^2)=(s_1s_2+o_{\mathbf P}(1))N .
$$
En efecto, $\operatorname{Var}(s_{V_i})\le\tau n^{-u}s_i=o(\tau^2)$ por $u>\gamma$, y $|V|^2=o_{\mathbf P}(N)$ por $2v<1$. Fuera de $\mathcal G$ hay en esperanza $o(N)$ incidencias muestreadas por (9). Para cada una buena, condicionada su selección, la probabilidad de una etiqueta adicional en el sitio es $\le\tau T=o(1)$. Por Markov se pierden $o_{\mathbf P}(N)$ al exigir que sean buenas y exactas. Esto prueba la afirmación sobre $|W|$ de (5), y también $|W\setminus\mathcal G|=o_{\mathbf P}(N)$.

### 3.1. Conflictos dentro de una fila

En la fila verdadera de cada $p\in R_0$ el grafo de las incidencias buenas antes del muestreo es simple por $p q j>n$. Para cada arista $e=(q,j,x)$ en ella pongo $u_{ep}=1/r(x)$, y en los demás casos $u_{ep}=0$. Una etiqueta alta tiene a lo sumo $2n^{1-a-u}$ sitios en la fila por el resto chino. En cada uno, el número de etiquetas del otro color es $\le r(x)/c_0$ por la condición de $\mathcal G$. Así la **suma de pesos** en cualquier vértice del grafo está acotada por
$$
 \Delta_*=2 n^{1-a-u}/c_0,\qquad \tau\Delta_*\ll n^{-\kappa}
$$
para algún $\kappa>0$ fijo. La holgura de exponente es $0{,}1735$ y $0{,}051885$ respectivamente en la tabla del §2, antes del $o(1)$ de $\tau$.

Escribo $e\sim f$ para dos aristas distintas con un extremo común. Sumo en pares ordenados de aristas buenas muestreadas y en los primos de $R_0$. Con los pesos de **las dos** incidencias se obtiene
$$
 F=\sum_p\sum_{e\sim f\ {\rm muestreadas}} u_{ep}u_{fp},
 \qquad
 \mathbf E F\le 2\tau^3\Delta_*
  \sum_{x\in\mathcal G} d_1(x)d_2(x)\sum_{p\in R_0}\frac{I_p(x)}{r(x)}
 =o(N/h_n).                                                               \tag{10}
$$
En efecto, cada par usa tres etiquetas distintas y la suma de pesos de vecinas es $\le2\Delta_*$. La cota usa (9) y $h_n\le L$. Por Markov, $h_n F=o_{\mathbf P}(N)$. Esta forma de pagar las dos aristas se inspira en B-332, (12), visto durante la comprobación de la entrega. Aquí se usa además en el recorte de matrices de §4.1.

Para cada $p$ suprimo de su lista las aristas con suma de pesos de vecinas muestreadas mayor que $1/h_n$. Se suprime un peso total $\le h_n F$. Después de cualquier recorte adicional, en cada fila un emparejamiento maximal tiene tamaño al menos $h_n/2$ veces el peso restante. En efecto, cada arista de ese emparejamiento y sus vecinas pesan en total a lo sumo $2/h_n$, y esos conjuntos cubren todas las aristas restantes de la fila.

### 3.2. Un lema de muestreo para matrices

La dificultad es que el conjunto de primos de la prueba puede elegirse **después** de ver la muestra. Probar (7) en esperanza para cada conjunto fijo no autoriza a intercambiar el máximo sobre sus $2^{|R_0|}$ posibilidades. Uso el siguiente lema, cuya prueba incluyo.

Sean $H_i$ matrices reales simétricas semidefinidas positivas de tamaño $d$, de norma de operador a lo sumo $B$, y $\xi_i$ monedas independientes con valores en $\{0,1\}$. Si $Z=\sum_i \xi_i H_i$ y $M=\mathbf E Z$, entonces
$$
 \mathbf E\|Z-M\|\ll
 \sqrt{B\log(2d)\|M\|}+B\log(2d).                                         \tag{11}
$$
Para demostrarlo, primero tomo $X=\sum_i g_i T_i$ con $T_i$ simétricas deterministas y $g_i$ normales estándar independientes. Para entero $m\ge1$, integración por partes contra la densidad gaussiana en $\mathbf E\sum_i g_i\operatorname{tr}(T_i X^{2m-1})$ da
$$
 \mathbf E\operatorname{tr} X^{2m}
 =\sum_i\sum_{j=0}^{2m-2}\mathbf E
  \operatorname{tr}(T_i X^j T_i X^{2m-2-j})
 \le (2m-1)\Big\|\sum_i T_i^2\Big\|\mathbf E\operatorname{tr} X^{2m-2}.
$$
En una base propia de $X$ de valores $\lambda_l$, cada traza interior es una suma de $(T_i)_{lk}^2\lambda_k^j\lambda_l^{2m-2-j}$. Para $m>1$ acoto el producto de potencias en módulo por la media ponderada de las potencias de orden $2m-2$, con pesos $j/(2m-2)$ y $1-j/(2m-2)$. Por simetría resulta a lo sumo $\operatorname{tr}(T_i^2 X^{2m-2})$. Para $m=1$ esto es directo. Se suma usando positividad. Iterar desde $\operatorname{tr}1=d$ y tomar $m=\lceil\log(2d)\rceil$ da
$$
 \mathbf E\|X\|\le(\mathbf E\operatorname{tr} X^{2m})^{1/(2m)}
 \ll\sqrt{\log(2d)\Big\|\sum_i T_i^2\Big\|}.
$$
La misma cota vale para signos equiprobables independientes $\epsilon_i$ por Jensen en los módulos $|g_i|$, que son independientes de los signos y de media constante positiva.

Con una copia independiente $Z'$ y usando la simetría de cada diferencia de monedas, Jensen y la desigualdad triangular dan
$$
 x_*=\mathbf E\|Z-M\|\le\mathbf E\|Z-Z'\|
 \le2\mathbf E\Big\|\sum_i\epsilon_i\xi_i H_i\Big\|.
$$
Aplico la cota de signos tras fijar las monedas. Como $\sum_i \xi_i H_i^2\preceq BZ$, resulta por Jensen $x_*\ll\sqrt{B\log(2d)(\|M\|+x_*)}$. Resolver esta desigualdad da (11).

### 3.3. Aplicación en dos etapas

Para $x\in\mathcal G$ defino el vector $v_x$ de coordenadas $\sqrt p\,I_p(x)/r(x)$ para $p\in R_0$. Con $\xi_\ell=1_{\ell\in V}$, pongo
$$
 A_{qj}=\sum_{x\in\mathcal G} I_q(x)I_j(x)v_x v_x^\mathsf T,\qquad
 A=\sum_{q\in Q_1,j\in Q_2} A_{qj},\qquad
 A'=\sum_{q\in Q_1,j\in Q_2}\xi_q\xi_j A_{qj}.
$$
Cada sumando cuenta incidencias con toda su multiplicidad. Hay tres cotas.

* $\|A\|\ll n$. En $\mathcal G$ se tiene $d_1d_2\le c_0^{-2}r^2$. Basta sumar en todo $I$ las matrices de los vectores $(\sqrt p I_p(x))_p$. Dividiendo la suma por $n$ la diagonal es $1+O(P_0/n)$ y fuera de ella se obtiene $1/\sqrt{pp'}+O(P_0/n)$ por el resto chino. La matriz sin errores tiene norma a lo sumo $1+s$ por comparación con identidad más producto exterior y positividad de las entradas. El error tiene norma $O(P_0^2/n)=o(1)$ por suma de filas.
* Para toda $B_0\subset R_0$, sea $c_p=1_{p\in B_0}-s_{B_0}/s$ en $R_0$ y cero fuera, y sea $y_p=c_p/\sqrt p$ en $R_0$. Se tiene $\|y\|^2\le s$ y uniformemente $y^\mathsf T A y=o(n)$, por la misma cota de $d_1d_2/r^2$ y (7).
* Si en una lista de incidencias buenas cada $p\in R_0$ tiene peso sumado $\sum_e u_{ep}\le k$, la matriz que suma sus $v_x v_x^\mathsf T$ tiene norma $\le kP_0$. En efecto, por Cauchy, $(v_x^\mathsf T z)^2\le P_0\sum_p u_{ep}z_p^2$ para todo $z$, pues $\sum_p u_{ep}=1$.

Demuestro ahora
$$
 \|A'-\tau^2 A\|=o_{\mathbf P}(N).                                          \tag{12}
$$
Revelo primero las monedas de $Q_2$. La esperanza condicional de $A'$ es $M_2=\sum_j\xi_j(\tau\sum_q A_{qj})$. Por la suma de pesos de §3.1 y la tercera cota, cada matriz entre paréntesis tiene norma $\le\tau\Delta_* P_0$. Su suma esperada $\tau^2 A$ tiene norma $O(N)$. Como $P_0 L=o(N)$ gracias al recorte fijo de $R$, (11) y Markov dan $\|M_2-\tau^2 A\|=o_{\mathbf P}(N)$.

Además, para $q,p$ fijos el peso $X$ de vecinos elegidos es una suma de monedas independientes por la simplicidad, con coeficientes en $[0,1]$ que suman a lo sumo $\Delta_*$. Por la cuerda en $[0,1]$ se tiene $\mathbf E\exp(hX)\le\exp((e^h-1)\tau\Delta_*)$. Tomo $h=(\kappa/2)L$ y $k$ fijo con $\kappa k>6$. La probabilidad de $X>k$ es $o(n^{-2})$ por Markov. Sumo sobre los $<n^2$ pares $q,p$. Con probabilidad $1-o(1)$ todas las matrices $\sum_j\xi_j A_{qj}$ tienen norma $\le kP_0$ simultáneamente. Condiciono a la primera muestra en que esto ocurre y $\|M_2\|\le C_0 N$ con $C_0$ suficientemente grande. Es un suceso de probabilidad $1-o(1)$. En la segunda muestra, la de $Q_1$, (11) vuelve a dar error esperado $o(N)$, uniforme en dicho suceso. Esto prueba (12). Es aquí donde conviene separar los colores.

De las dos primeras cotas y (12), con el vector $y$ de cada $B_0$, obtengo
$$
 \sup_{B_0\subset R_0}
 \sum_{x\in W\cap\mathcal G}
 \left(\frac{d_{B_0}(x)}{r(x)}-\frac{s_{B_0}}s\right)^2
 \le \sup_{B_0\subset R_0} y^\mathsf T A' y
 =o_{\mathbf P}(N).                                                       \tag{13}
$$
Cada sitio exacto aporta una vez a la matriz y todos los sumandos son positivos semidefinidos. Esta estimación controla cambios de subconjunto de primos entre las clases verdaderas. No se toma un supremo frente a un cambio de clases.

## 4. Final de la necesidad y límites de la selección

En el suceso de las estimaciones simultáneas, sean $S,J$ como en (5). Tomo $B_0=J\cap R_0$, de masa $s_{B_0}\ge\eta/2$. Por (13), salvo $o_{\mathbf P}(N)$ sitios de $W\cap\mathcal G$, se tiene $d_{B_0}/r\ge\eta/(4s)$. El error es uniforme pues $s$ está acotado y separado de cero. Como $|W\setminus\mathcal G|=o_{\mathbf P}(N)$, los sitios de $S\cap\mathcal G$ aportan peso total al menos
$$
 \frac{\eta}{4s}(\eta N-o_{\mathbf P}(N))
$$
al sumar $1/r(x)$ por primo verdadero de $B_0$ activo. Descontar las aristas suprimidas por (10) cuesta $o_{\mathbf P}(N)$, también uniformemente. Uso los emparejamientos maximales de §3.1 en los sitios restantes de $S$. Con probabilidad tendente a uno, las filas verdaderas de $B_0$ tienen así emparejamientos que suman al menos $\eta^2 N h_n/(16s)$, para todos los $S,J$ a la vez. Esto prueba (5).

El orden de la selección importa en dos sentidos.

1. Si se permite un $S_p$ distinto para cada $p$, se puede borrar de $W$ su fila verdadera, con coste $\le |V_1||V_2|=o_{\mathbf P}(N)$ sitios por primo, pues cada pareja da a lo sumo una visita en la fila. Se pierde así la conclusión de necesidad para las filas verdaderas. Esta observación por sí sola no determina los máximos sobre filas distintas de las borradas.
2. El exponente de tamaño de la muestra no se puede bajar arbitrariamente por esta reducción. Si $N=o(n^a)$, para todo $S$ no vacío se tiene $M_J(S)\ge |J|\ge n^a s_J$. Así en ese régimen la segunda alternativa de (6) es imposible con $s_J\ge\eta$. En el ejemplo de clases cero del §5 la primera también falla con probabilidad tendente a uno si $\tau n^u\to\infty$ y $\eta$ es como en (6), por la cuenta de parejas del §3, sin grados superiores a dos. Para $\tau=n^{-g+o(1)}$ con $g<u$ hace falta $g\le(1-a)/2$ a nivel de potencias, lo que fuerza $v-g>(3/e-1)/2$. Se trata del límite de esta forma de prueba.

La estimación más sencilla para pasar de una progresión alta a (6) falla antes. Cada pareja $\{q,j\}$ vive en una progresión de paso $qj$ con $\asymp n/(qj)$ sitios. Por $p q j>n$ hay a lo sumo una visita a la fila elegida de cada $p$. Usar el uno para cada pareja daría $|J|\,|V_1||V_2|$. Incluso con $s_J\ge\eta$ y $|V_i|\ge n^{u-\gamma+o(1)}$ esta expresión supera $N$ por una potencia, pues $a+2u>1$. Para acercarse al primer momento hay que acoplar los aciertos de parejas distintas de la misma fila. El ejemplo del §5 precisa lo que puede costar ese acoplamiento en la parte alta de $R$.

### 4.1. Un muestreo que restringe también los restos de las dos etiquetas

La selección independiente no aprovecha la libertad de escoger las etiquetas conociendo sus clases. Presento otra prueba de (5) para una selección dependiente. Permite poner los restos en intervalos muy cortos y conservar la exigencia de parejas disjuntas, incluso con $S,J$ adaptativos.

Sean $m=\lceil L^2\rceil$, $2v<d<1$ fijo, $H_0=\lfloor n^d\rfloor$. Para cada color $i$ tomo $m$ enteros $t_{ig}$ uniformes en $[0,H_0)$, independientes entre sí y entre colores. En el bloque $g$ del color $i$ elijo $q\in Q_i$ si
$$
 1\le [a_q+t_{ig}]_q\le \lfloor\tau q\rfloor
$$
y además pasa una moneda independiente de probabilidad $1/m$ por etiqueta y bloque. Aquí $a_q$ es la clase verdadera inicial y $[\,]_q$ el resto entre cero y $q-1$. Se usa la unión $V_i$ de los bloques. En **todas** las incidencias se conserva la clase $a_q$ original. No se mueve el intervalo.

**Resultado para bloques.** La conclusión (5) vale también con este sorteo. Como consecuencia, bastaría probar la siguiente versión determinista en la segunda línea del §2. Se permiten solo muestras $U=U_1\cup U_2$, $U_i\subset Q_i$, con
$$
 \tfrac12\tau s_i\le s_{U_i}\le2\tau s_i,\qquad
 |U|\le 2\tau |Q|,\qquad
 a_q=b_q-t_{i,g(q)}\pmod q,\quad 1\le b_q\le\lfloor\tau q\rfloor ,
$$
con todos los $b_q$ distintos entre sí y a lo sumo $m$ traslaciones $0\le t_{ig}<H_0$ por color. Se puede exigir además $|q-q'|\ge 10^{-3}/\tau$ entre etiquetas distintas de $U$. Se pide que para cada una de esas tablas haya algún $S\subset W(U)$ de tamaño $\ge\eta N$ y algún $J\subset R$ de masa $\ge\eta$ con $M_J(S)\le CN$, para constantes positivas fijas. Esta es una restricción de las clases, además del recorte de los máximos. Para $\tau=n^{-\gamma}$ el resto corto tiene a lo sumo $n^{0{,}051905}$ posibilidades y se pagan $O(L^2)$ desplazamientos de tamaño polinómico para la tabla entera.

En estas franjas estrechas siempre hay suficientes sitios en cualquier tabla que cumpla los topes. En efecto $|U|^3=o(N)$ porque $3(v-\gamma)<b$. Cada terna de etiquetas se reúne a lo sumo una vez, y a grado $d_U\ge3$ se tiene $d_{U_1}d_{U_2}\le 3\binom{d_U}3$. Así el número de sitios exactos es $n s_{U_1}s_{U_2}+o(N)\gg N$ por el resto chino.

B-328, §3, usa un desplazamiento común y además filtra frecuencias. En §6 indico la referencia exacta. Aquí se admiten varios desplazamientos y no se imponen esos filtros. La ganancia en el objetivo es poder exigir emparejamientos y admitir los dos descartes simultáneos. Doy la prueba de forma independiente.

#### Las propiedades de dos etiquetas

En cada bloque la probabilidad de seleccionar $q$ es $(1+o(1))\lambda$ con $\lambda=\tau/m$, y la de seleccionar $q,q'$ distintos es $(1+o(1))\lambda^2$, uniformemente. Se cuentan periodos completos de uno o dos módulos y se permite un periodo más en la cota superior. El error relativo es $O(n^{2v-d}+1/(\tau n^u))$. La probabilidad de que alguna etiqueta aparezca en dos bloques es $O(|Q|\tau^2)=o(1)$ por $b+v<1$. Antes de condicionar a nada, las probabilidades en la unión para una y dos etiquetas del mismo color son $(1+o(1))\tau$ y $\le(1+o(1))\tau^2$, respectivamente, por independencia entre bloques y cota de unión. Los dos colores son independientes.

Esto basta para la concentración de $|V|$ y de $s_{V_i}$ en el §3, con término adicional $o(1)$ en las varianzas relativas. También basta para pagar las incidencias no exactas y los conflictos de (10), con un factor adicional $1+o(1)$ en la cota. Dados los dos extremos de una incidencia elegida, la probabilidad de una tercera etiqueta concreta es $\le(1+o(1))\tau$, porque solo se condiciona a una etiqueta de cada color. Falta probar (13). La cuasiindependencia de dos etiquetas no basta para aplicar directamente el argumento de §3.3 a todas las monedas de un mismo bloque.

#### Control simultáneo mediante el recorte de filas por bloque

Trabajo con una lista de incidencias buenas, permitiendo repeticiones. En cada entrada $e=(q,j,x)$ pongo los pesos $u_{ep}=I_p(x)/r(x)$ para $p\in R_0$, permitiendo sustituir algunos por cero. La suma de los pesos en cada entrada es $\le1$. Para $B_0\subset R_0$ y $c_p=1_{p\in B_0}-s_{B_0}/s$ llamo coste de la lista a
$$
 \sup_{B_0\subset R_0}\sum_e \big(\sum_p c_p u_{ep}\big)^2.
$$
Borrar o restaurar pesos de masa total $D_*$ cambia el coste a lo sumo en $2D_*$, por diferencia de cuadrados. Para el color que se va a muestrear, escribo $\ell_p=\sum_e u_{ep}$ y $\ell_{pq}$ para la misma suma restringida a la etiqueta $q$ de ese color, sea cual sea el orden de los extremos.

Supongamos que, antes de muestrear ese color, hay una escala $Z_*$ tal que
$$
 \ell_p\le C_* Z_*/p,\qquad
 \ell_{pq}\le B_*,\qquad
 B_* P_0=o(\lambda Z_*),                                                    \tag{14}
$$
y el coste es $o(Z_*)$. Conservo una copia de la entrada por cada bloque que elige su etiqueta. Probaré que la nueva lista tiene coste $o_{\mathbf P}(\tau Z_*)$ y que, borrando pesos de masa total $o_{\mathbf P}(\tau Z_*)$, tiene también $\ell_p\le 2C_*\tau Z_*/p$.

En el bloque $g$ la suma $X_{pg}$ de los pesos de $p$ tiene media $\le(1+o(1))\lambda\ell_p$ y varianza
$$
 \ll \lambda B_*\ell_p+o(\lambda^2\ell_p^2)=o((\lambda Z_*/p)^2)
$$
por las probabilidades de una y dos etiquetas. Si $X_{pg}>2C_*\lambda Z_*/p$, anulo todos los pesos de $p$ en ese bloque. En esperanza el coste en masa es $o(\lambda Z_*/p)$ para cada $p,g$, por Chebyshev y Cauchy con el segundo momento. Al sumar es $o(\tau Z_*)$ porque $\sum_{R_0}1/p=O(1)$. Esta es la operación que asegura el tope de masa por primo.

Para cada bloque sumo las matrices $v_ev_e^\mathsf T$ de los vectores $v_e=(\sqrt p\,u_{ep})_p$ **tras el recorte**. Las matrices resultantes son independientes entre bloques. Cada una tiene norma a lo sumo $2C_*\lambda Z_*$ porque
$$
 (v_e^\mathsf T z)^2\le\sum_p p\,u_{ep}z_p^2
$$
por la cota uno para la suma de pesos. La norma de la suma de sus esperanzas es $O(\tau Z_*)$. El lema (11) vale también para sumandos independientes semidefinidos positivos aleatorios de norma acotada. En su prueba se simetriza con copias de las matrices enteras y se usa $H_i^2\preceq B H_i$ en cada realización. Así el error esperado en norma es
$$
 O\big(\tau Z_* (\sqrt{L/m}+L/m)\big)=o(\tau Z_*).
$$
Para cada vector de coordenadas $y_p=c_p/\sqrt p$ la forma de la matriz esperada antes del recorte era $o(\tau Z_*)$, uniformemente por el coste inicial y las probabilidades marginales. El recorte cambia estas formas en esperanza a lo sumo en dos veces la masa esperada que se anula. Como $\|y\|^2\le s$, el error en norma da la cota simultánea para las matrices recortadas. Restaurar los pesos si se desea cuesta $o_{\mathbf P}(\tau Z_*)$. Esto prueba la afirmación que sigue a (14).

#### Las dos aplicaciones y el papel de los conflictos

Empiezo con todas las incidencias buenas y el color 2. El coste es $o(n)$ por (7) y $d_1d_2\ll r^2$ en $\mathcal G$. Para (14) se tiene
$$
 \ell_p=\sum_{x\in\mathcal G} I_p(x)d_1(x)d_2(x)/r(x)
 \ll \sum_x I_p(x)d_1(x)\ll n/p
$$
por el resto chino y $b+v<1$. Para una etiqueta dada del color 2, el mismo argumento da $\ell_{pj}\ll n^{1-a-u}$, ya que $d_1/r\ll1$ y se cuentan sitios de la intersección de $p,j$. Tomo $Z_*=n$, $B_*\ll n^{1-a-u}$. La razón de (14) tiende a cero porque $b+\gamma<a+u$ por las desigualdades del §2.

En la lista tras la primera selección mantengo el recorte por bloque. Para cada $p,q$ con $q$ del color 1 anulo además los pesos de $p$ de todas las entradas de $q$ cuando su suma exceda uno. Para acotar la pérdida uso el suceso de que no haya etiquetas duplicadas entre bloques, de probabilidad tendente a uno. Sea $X$ la suma para $p,q$ antes de cualquier recorte, contando una vez las etiquetas de la unión. Si $X>1$, como cada peso es $\le1/h_n\le1/2$ eventualmente, se tiene
$$
 X\le 2\sum_{e\ne f}u_{ep}u_{fp}
$$
sumando en las entradas que contribuyeron a $X$. Tienen vecinos distintos en el segundo color por la simplicidad. La esperanza del lado derecho, sin condicionar a la ausencia de duplicados, es a lo sumo $2(1+o(1))\tau^2$ por el cuadrado de $\ell_{pq}$ de la lista inicial. En esa lista $\ell_{pq}\le\Delta_*$ y $\sum_{p,q}\ell_{pq}=O(n)$ por (9). Sumando se pierde $O(n\tau^2\Delta_*)=o(n\tau)$ en esperanza al contar una vez las etiquetas. En la lista de bloques la masa adicional que desaparece es por tanto $o_{\mathbf P}(n\tau)$. Con las anulaciones se tiene $\ell_{pq}\le1$ para cada etiqueta del primer color.

Aplico (14) al color 1, con $Z_*=n\tau$, $B_*=1$. Ahora basta $mP_0=o(N)$ y se cumple por el recorte fijo de $R$. Las estimaciones condicionadas son uniformes para la primera muestra con las cotas indicadas. En particular una masa $o_{\mathbf P}(n\tau)$ suprimida en la primera etapa sigue siendo $o_{\mathbf P}(N)$ tras el segundo muestreo, por la media condicional $\le(1+o(1))\tau$ veces esa masa y Markov. Se restauran así todos los pesos. Descartando el suceso de etiquetas duplicadas, la lista final es la de todas las incidencias muestreadas y su coste $o_{\mathbf P}(N)$ da (13). El resto de §4 prueba (5).

#### Distinción de restos y separación de etiquetas

Para dos etiquetas distintas $q,q'$ de cualesquiera colores, la probabilidad de que se elijan con el mismo resto corto es
$$
 \le (1+o(1))\frac{\tau}{\max(q,q')}.
$$
Hay a lo sumo $\tau\min(q,q')$ restos comunes. Para un par de bloques dado y cada resto, el coste es $\le(1+o(1))/(m^2 qq')$ por el resto chino o por independencia entre bloques. Sumo sobre los $m^2$ pares de bloques. Borrando toda etiqueta en conflicto de restos, la masa esperada que se pierde en el color $i$ es $\le(1+o(1))\tau s_i s_Q$. Al borrar también las etiquetas de parejas a distancia menor que $10^{-3}/\tau$, la pérdida adicional en esperanza es $\le(1+o(1))\,2\cdot10^{-3}\tau s_i$, por la cota de dos etiquetas y el número de enteros en esa distancia.

En la segunda línea del §2 se tiene $s_Q<10^{-3}$ eventualmente. Por Markov, con probabilidad separada de cero las pérdidas son $\le\tau s_i/4$ en los dos colores a la vez. Se cumplen además los topes de tamaño y masa anunciados por la concentración de la muestra original. En la tabla que queda, $W(U)\setminus W(V)$ solo puede venir de incidencias muestreadas que no eran exactas en $V$, y hay $o_{\mathbf P}(N)$ de ellas en la situación de (5). Todo $S\subset W(U)$ con $|S|\ge\eta N$ conservaría al menos $\eta N/2$ sitios en $W(V)$ con las mismas parejas, con probabilidad tendente a uno. Sus emparejamientos siguen disponibles en $S$. Así, bajo $w\to0$, hay realizaciones de las tablas restringidas en las que fallaría cualquier cota fija $CN$ con las dos fracciones anunciadas. También se conserva $|W(U)|\ge(s_1s_2/4-o_{\mathbf P}(1))N$ en esas realizaciones, por el resto chino y el mismo control de las incidencias no exactas. Esto concluye la reducción determinista.

### 4.2. Un solo reparto en emparejamientos para todos los subconjuntos de sitios

Al cotejar la referencia durante la entrega encontré en B-332, (4), una condición de cuotas para una lista finita prefijada de intervalos, con un traslado común y filtros de frecuencia. En los dos sorteos de este informe se pueden exigir cuotas para **todos los subconjuntos de sitios**, elegidos incluso después de ver el reparto. Demuestro esta conclusión sin el traslado común ni los filtros de B-332.

Supóngase de nuevo $w\to0$. Sea $k=k_n$ entero, $k\to\infty$, $kw\to0$, $k\le L$. Se puede elegir un conjunto $W_*\subset W$ con $|W\setminus W_*|=o_{\mathbf P}(N)$ y un reparto de exactamente $k$ primos distintos de $R$ a cada sitio de $W_*$. Cada primo se usa solo en su fila verdadera y las parejas que se le asignan forman un emparejamiento. Si $C_p(S)$ cuenta sus asignaciones en $S$, el mismo reparto cumple
$$
 \boxed{\quad
 \sup_{S\subset W_*}
 \sum_{p\in R}\left|C_p(S)-\frac{k|S|}{p\,s_R}\right|
 =o_{\mathbf P}(kN).
 \quad}                                                                    \tag{15}
$$
También se puede formular la existencia sin errores aleatorios, exigiendo que para cualquier tolerancia positiva fija, la probabilidad de hallar un reparto con ambos errores relativos menores que ella tienda a uno.

**Prueba.** Repito §§2–4 con $h_n=k$ y extremo superior variable $P_0=\min(P,N)/L^4$ para $R_0$. Sigue siendo $n^{b+o(1)}$, se tiene $mP_0=o(N)$ y $\sum_{R\setminus R_0}1/p=o(1)$ por la fórmula de masa, o encerrando entre extremos de exponentes fijos. En particular $s=s_{R_0}$ tiene el mismo límite positivo que $s_R$. Esto conserva (7)–(13) y (14). Eran las únicas condiciones usadas sobre el recorte, junto con $P_0\le P$. En (10) se tiene incluso $\mathbf E k^2 F=o(N)$ por el ahorro de potencia.

En cada $x\in W\cap\mathcal G$ elijo uniformemente $k$ de sus $r(x)$ primos activos de $R_0$, sin reposición y con elecciones independientes entre sitios. Para $B_0\subset R_0$ y $S\subset W\cap\mathcal G$ la esperanza condicional del número de asignaciones a $B_0$ en $S$ es $k\sum_{x\in S}d_{B_0}(x)/r(x)$. Por Cauchy, (13) y $|W|=O_{\mathbf P}(N)$, difiere de $k|S|s_{B_0}/s$ en $o_{\mathbf P}(kN)$ simultáneamente para todas las elecciones.

Para ver que el redondeo conserva esta simultaneidad, fijo primero $S,B_0$ tras el muestreo de etiquetas y antes del reparto. Revelo las $k$ elecciones de cada sitio de $S$ una a una. Cada incremento de la esperanza condicionada del total tiene módulo a lo sumo uno. En efecto, dos continuaciones tras elegir distintos primos se emparejan por la permutación que los intercambia, y sus totales difieren a lo sumo en uno. Como en §1.1, para $|W|\le C_1N$ y $\rho=k^{-1/4}$, el riesgo de un desvío mayor que $\rho k N$ es
$$
 \le 2\exp(-\rho^2 kN/(2C_1)).
$$
Tomo $C_1$ fijo mayor que el límite de $s_1s_2$. Hay a lo sumo $2^{C_1N+P_0}$ pruebas. La cota de unión tiende a cero porque $\rho^2 k\to\infty$. Para pasar a todos los primos sustituyo $B_0$ por la intersección con $R_0$ y uso $s_R-s=o(1)$. Para cada $S$, los errores por primo suman cero. Su suma de valores absolutos es dos veces el máximo de la suma sobre un subconjunto de primos, de modo que se obtiene (15) en esta etapa.

Dos aristas exactas distintas con un extremo común viven en sitios distintos. Para un $p$ dado la probabilidad condicional de haberlo elegido en ambas es $k^2 u_{ep}u_{fp}$. El número esperado de conflictos entre asignaciones es por tanto a lo sumo $\mathbf E k^2 F=o(N)$. Borro **sitios completos** implicados en algún conflicto, a lo sumo dos por conflicto, de modo que quedan $k$ primos en cada sitio restante. Por Markov se han borrado $o_{\mathbf P}(N)$ sitios. Las cuotas ya se habían probado para todos los subconjuntos, así que sobreviven sin pagar un error adicional. La construcción con aleatoriedad auxiliar prueba la existencia pedida en las muestras de etiquetas. Esto demuestra (15).

En el recorte final de §4.1 por repetición de restos o cercanía de etiquetas, se restringe el reparto a $W_*\cap W(U)$. Quedan fuera de él a lo sumo $o_{\mathbf P}(N)$ sitios de $W(U)$ por el argumento de ese apartado. Tomando realizaciones de pérdidas pequeñas se obtienen las mismas cuotas en tablas deterministas de restos cortos distintos y etiquetas separadas. Así para mejorar $1/e$ también bastaría excluir una sucesión de tales tablas con repartos de este tipo y $k\to\infty$. Esta vía permite controlar las asignaciones de un mismo primo en pruebas simultáneas, aunque los máximos de cada prueba por separado sean grandes.

## 5. Pérdida exacta por maximizar en la parte alta

En cualquiera de las dos líneas de la tabla del §2, elijo la clase cero para todos los primos altos. Para $1\le x\le n$ se tiene $d_Q(x)\le 2$, ya que $3u>1$. Fijo $A_0>0$ arbitrario. Para todo
$$
 \frac{P}{L^{A_0}}\le N=n\tau^2\le P
$$
demuestro la estimación
$$
 \boxed{\quad
  \mathbf E M_R(W)\asymp\mathbf E\Phi(V)
       \asymp N+\frac{P}{\log L}.
 \quad}                                                                    \tag{16}
$$
En cambio la suma de máximos de las esperanzas de los recuentos en filas fijas es $O(N)$. Cada sitio posible tiene probabilidad $\tau^2$ y cada fila tiene a lo sumo $n/p+1$ sitios. Para $N=P/(\log L)^2$ la diferencia de orden es no acotada. Sigue si se imponen los dos topes de §1.1 sustituyendo $\beta$ por $\tau$. En efecto, para pesos $0\le w_i\le1$,
$$
 \mathbf E\exp(\textstyle\sum_i w_i\xi_i)
 \le \exp((e-1)\tau\textstyle\sum_i w_i)
$$
por la cuerda en $[0,1]$ e independencia. Con pesos $1$ o $n^u/q$ el fallo cuesta una probabilidad menor que cualquier potencia inversa, ya que $\tau n^u$ crece como una potencia positiva. El máximo total es $O(n)$ aun en el fallo.

La afirmación (16) **no refuta** (R), que tiene $n\beta^2\gg P$ por una potencia. Tampoco refuta (6). De hecho para este ejemplo basta quitar los primos $p>P/L^{A_0+1}$ para tener la cota esperada $O(N)$ por el argumento siguiente. El coste en masa recíproca es $o(1)$ por §1 o por la cota de $\pi(x)$ y sumación parcial.

### 5.1. Cota superior y primer término inferior

El grafo de las parejas sin colores de la tabla completa en cada fila de $p$ tiene a lo sumo $n/p+1$ aristas y grado $\le2n^{1-a-u}$, porque hay a lo sumo una pareja por sitio. Tras la muestra todos estos grados quedan acotados por una constante fija salvo probabilidad $O(n^{-5})$. Para cada fila y vértice, tener al menos $k_0$ vecinos muestreados cuesta a lo sumo $(2\tau n^{1-a-u})^{k_0}$, y se suma en $<n^3$ opciones tomando $k_0$ grande fijo. Fuera del fallo, el número de aristas de cada fila es a lo sumo $2k_0$ veces su número de emparejamiento, tomando una arista cada vez y quitando sus vecinas.

Aplico (3) con $t=1$ para $p\le P/\sqrt L$. Al sumar resulta $O(P/\sqrt L+N)$ por §1. Para el resto uso $t=\sqrt L$. Allí $\tau^2 h_p\le 2\sqrt L$, luego el coste por primo es $O(L/\log L)$ y hay $O(P/L)$ primos. Esto prueba la cota superior para $\Phi(V)$, que domina $M_R(W)$. Si se recorta en $P/L^{A_0+1}$, basta $t=1$ para los que quedan.

Para la cota inferior de orden $N$ uso el grafo bicolor. Hay $(s_1s_2+o(1))n$ sitios bicolores antes de muestrear, por el resto chino y la ausencia de terceros. En el máximo $h_p$ hay al menos esa cantidad dividida por $p$. La primera cota de (3) da $\mathbf E M_R(W)\gg N$, ya que $\tau n^{1-a-u}=o(1)$.

### 5.2. Muchos emparejamientos de longitud logarítmica

Queda probar el término $P/\log L$. Fijo $D_0>1$ suficientemente grande como en §1, de modo que $(P/D_0,P]$ contiene $\gg P/L$ primos. Tomo
$$
 c_*=\frac{1}{100(A_0+4)},\qquad k=\lfloor c_* L/\log L\rfloor.
$$
Para $i=1,2$ elijo $Y_i=n^{w_i}$ con $w_i$ fijo en el interior del intervalo de exponentes del color $i$. Reparto los primos de $(Y_i,D_0Y_i]$ en $k$ grupos $B_{ij}$ de tamaños $m_{ij}\asymp Y_i/(k L)$, para $1\le j\le k$. Los grupos se fijan antes del sorteo. Pongo
$$
 K=\left\lfloor n/(D_0^2 Y_1Y_2)\right\rfloor.
$$
Cada pareja $q\in B_{1j},r'\in B_{2j}$ produce los sitios $x=l q r'$ para $1\le l\le K$, con $x\le n$. Como $a+2u>1$, se cumple $K<p$ para $p\in R$, y $K<q,r'$. En cada fila de $p$ hay a lo sumo un $l$ por pareja. Ninguno da residuo cero.

Para $p\in(P/D_0,P]$ y $z\ne0\bmod p$ denoto por $E_j(z)$ el conjunto de parejas en los grupos $j$ con algún $l$ así y $l q r'\equiv z\bmod p$. Sea $X_j(z)$ el número de estas parejas retenidas. Las familias $(X_j(z))_z$ son independientes entre distintos $j$. Probaré que para todos los $p$ del intervalo salvo $o(P/L)$, con probabilidad $1-o(1)$ uniforme en los restantes,
$$
 Z_p=\sum_{z\ne0}\prod_{j=1}^k X_j(z)>0 .                                    \tag{16a}
$$
Un testigo da $k$ parejas disjuntas en una sola fila. Son sitios distintos por $d_Q\le2$. Esto implica $\mathbf E M_R(W)\gg kP/L\gg P/\log L$ y completa (16). Incluso se puede exigir simultáneamente (16a) salvo $o_{\mathbf P}(P/L)$ primos por Markov, sin independencia entre primos.

#### Distribución de los grupos antes de muestrear

Fijo un grupo $B=B_{ij}$ de tamaño $m$ y escribo $b_z$ para la fracción de sus elementos en $z\bmod p$. Entonces $b_0=0$ y, con $\mathrm e(t)=\exp(2\pi\mathrm i t)$,
$$
 V_{p,B}=p\sum_{z\ne0}\left(b_z-\frac1{p-1}\right)^2
 \le m^{-2}\sum_{h=1}^{p-1}
       \left|\sum_{q\in B}\mathrm e(hq/p)\right|^2
$$
por ortogonalidad. El miembro derecho mide la desviación respecto de la uniforme en los $p$ residuos, que es mayor.

Al sumar sobre los primos de $(P/D_0,P]$ se obtiene
$$
 \sum_p V_{p,B}\ll (Y_i+P^2 L)/m.                                            \tag{17}
$$
Para verlo, uso la matriz de entradas $\mathrm e(\alpha l)$, con filas $\alpha=h/p$ del sumatorio y columnas $1\le l\le\lfloor D_0Y_i\rfloor$. Las filas están separadas en el círculo al menos $1/P^2$. Los productos escalares de filas distintas están acotados por $1/(2\|\alpha-\alpha'\|_{\mathbb R/\mathbb Z})$ por la serie geométrica. Su suma absoluta por fila es $O(P^2 L)$ ordenando por distancia, y la diagonal es $O(Y_i)$. Es una cota para la norma del producto por la adjunta, así también para el cuadrado de la norma de la matriz. Aplico esta al vector indicador de $B$, de norma cuadrada $m$. Esto prueba (17).

Como $w_i>b$, el lado derecho de (17) es $\ll kL^2(1+n^{2b-w_i})$. Por Markov y unión sobre los $2k$ grupos, salvo $o(P/L)$ primos se tiene $V_{p,B}\le n^{-\delta_1}$ para todos los grupos, con algún $\delta_1>0$. En adelante fijo uno de esos primos buenos. Si se toman independientemente residuos de los dos grupos del mismo $j$, la probabilidad de cada producto no nulo es
$$
 \frac{1+O(n^{-\delta_1})}{p-1}.
$$
En efecto, al escribir cada distribución como uniforme más desviación, los términos lineales se anulan. Cauchy acota el producto de desviaciones en la convolución por $n^{-\delta_1}/p$, pues $z\mapsto c/z$ permuta los residuos no nulos si $c\ne0$. Sumando para los $K$ productos distintos $z/l$, se obtiene
$$
 \mathbf E X_j(z)=\tau^2|E_j(z)|=(1+O(n^{-\delta_1}))\lambda_j,\qquad
 \lambda_j=\frac{\tau^2 K m_{1j} m_{2j}}{p-1}
       \asymp\frac{N}{P k^2 L^2}\le 1
$$
para $n$ grande, uniformemente en $j,z$.

#### Dependencias dentro de un grupo

En $\mathbf E X_j(z)X_j(z')$ las parejas sin etiquetas comunes cuestan a lo sumo $(1+O(n^{-\delta_1}))\lambda_j^2$. Con una etiqueta común y fijada la primera pareja, hay a lo sumo
$$
 K(D_0Y_1/p+1)+K(D_0Y_2/p+1)
$$
posibilidades para la segunda. Para cada paso $l$ se prescribe una clase a la etiqueta nueva. Cada elección cuesta $\tau^3$. Por tanto la contribución de este caso es
$$
 \ll \tau^3 |E_j(z)| K (Y_1+Y_2)/p
 \ll \lambda_j^2 (kL)^2/(\tau\min_i Y_i)
 \ll \lambda_j^2 n^{-\delta_2}
$$
para algún $\delta_2>0$, pues $\min_i w_i>\gamma$. Con la pareja entera repetida queda
$$
 R_j(z,z')=\tau^2 |E_j(z)\cap E_j(z')|\le 2\lambda_j,\qquad
 \sum_{z'\ne0}R_j(z,z')\le 2K\lambda_j .
$$
Cada pareja tiene exactamente $K$ residuos. Para algún $\delta_3>0$ queda así
$$
 \mathbf E X_j(z)X_j(z')\le(1+O(n^{-\delta_3}))\lambda_j^2+R_j(z,z').
$$

Sea $\Lambda=\prod_j\lambda_j$. Se tiene
$$
 \Lambda\ge n^{-c_*(A_0+4)+o(1)}
$$
puesto que $\lambda_j\gg L^{-A_0-4}$. Por independencia entre grupos, $\mathbf E Z_p=(1+o(1))p\Lambda$. En el segundo momento, el término sin ningún $R_j$ cuesta a lo sumo $(1+o(1))(p\Lambda)^2$. En cada término restante elijo un factor $R_j$ para sumar en $z'$ por su cota de fila, y para todo otro índice uso la cota puntual $2\lambda_i$ de su factor. Hay menos de $2^k$ términos. Resulta
$$
 \mathbf E Z_p^2\le(1+o(1))(p\Lambda)^2+O(4^k p K\Lambda).
$$
El cociente del último término por $(p\Lambda)^2$ es $\ll n^{1-2u-b+0{,}01+o(1)}=o(1)$ en ambas líneas del §2. Cauchy demuestra (16a). El coste $P/\log L$ se produce con parejas disjuntas y con las clases más sencillas posibles. En $N=P/(\log L)^2$, ni siquiera descontar $o(L/\log L)$ aciertos por primo en $(P/D_0,P]$ suprime esta obstrucción.

### 5.3. Verificación uniforme de (R) en centros racionales

Vuelvo a **exactamente** las franjas y la $\beta$ del lector (§1.1). Aquí se puede decidir el ensayo uniforme en una clase de tablas y calcular la constante principal. Sea $U\subset Q$ arbitrario con $s_U\le 8\beta s_Q$. Sean $A,B$ enteros coprimos,
$$
 B\ge1,\qquad B+|A|/n\le n^{0{,}005}.
$$
Elijo en cada $q\in U$ la clase dada por $B x\equiv A\bmod q$. Entonces, uniformemente en todo lo anterior,
$$
 \boxed{\quad \Phi(U)=\tfrac12 n s_R s_U^2+o(n\beta^2).\quad}               \tag{18}
$$
No hace falta el tope de cardinal de (R), ni que se sortee $U$. El grado acotado fuera del centro por sí solo no controla los máximos a la escala $n\beta^2$.

En efecto, para $B x\ne A$ hay a lo sumo dos aciertos, pues $|B x-A|\le n^{1{,}005}<n^{3u}$. El único sitio posible con $Bx=A$ se descuenta con error $O(1+|U|^2)$ al contar parejas. Luego el número de sitios exactos es
$$
 \frac n2\Big(s_U^2-\sum_{q\in U}q^{-2}\Big)+O(1+|U|^2)
 =\tfrac12 n s_U^2+o(n\beta^2),
$$
por $|U|\le n^v s_U$, $2v<1$ y $n^{-u}=o(\beta)$. Promediando las filas de cada $p$ se obtiene la cota inferior.

Para la superior el sitio del centro cuesta a lo sumo $|R|=o(n\beta^2)$. Para una pareja distinta de etiquetas $q,r'$ que acierten fuera del centro, escribo
$$
 Bx-A=l q r',\qquad 0<|l|\le n^{1{,}005-2u}<p .
$$
En la fila $z\bmod p$ se exige $l q r'\equiv Bz-A\bmod pB$. El lado derecho es unidad módulo $B$ y si es cero módulo $p$ no hay solución. En lo sucesivo es unidad módulo $pB$ y $l$ también.

Pongo $H_1=1+|A|/(nB)$, $\epsilon=n^{-0{,}0005}$ y divido $Q$ en intervalos de razón $1+\epsilon/H_1$ empezando por $n^u$. Para el intervalo de extremo inferior $Y_i$ escribo $U_i$ para su parte de $U$, $m_i=|U_i|$. Este índice $i$ ya no denota colores. Para $q\in U_i,r'\in U_j$ hay un intervalo común de posibles $l$ de longitud a lo sumo
$$
 (1+O(\epsilon)) B n/(Y_iY_j).
$$
En efecto los extremos originales se obtienen dividiendo $B-A,Bn-A$ por $qr'$. Reemplazar $qr'$ por $Y_iY_j$ en cada extremo cuesta $O(\epsilon B n/(Y_iY_j))$ por la definición de $H_1$.

Para $c$ unidad módulo $B$ sea $m_{i,c}$ el tamaño de la clase $c$ en $U_i$. Para $a\ne0\bmod p$ defino las desviaciones y su suma cuadrática
$$
 D_{i,c,p}(a)=\#\{q\in U_i:q\equiv c\bmod B,\ q\equiv a\bmod p\}
             -\frac{m_{i,c}}{p-1},\qquad
 E_i(p)=\sum_{c,a}D_{i,c,p}(a)^2 .
$$
Para $B=1$ se usa una sola clase en el primer índice. Si $l$ es admisible y $q\equiv c\bmod B$, la etiqueta $r'$ debe estar en $c'=-A/(lc)\bmod B$. Sobre las unidades de $p$, la correspondencia de residuos es $a\mapsto(Bz-A)/(la)$. El recuento para $l$ dado, incluyendo incluso repeticiones de etiqueta para mayorar, es
$$
 \le\sum_c \frac{m_{i,c}m_{j,c'}}{p-1}+\sqrt{E_i(p)E_j(p)}
$$
por Cauchy, ya que las dos correspondencias son permutaciones y los términos lineales se anulan. Para cada $c,c'$ se exige a $l$ una clase módulo $B$. El número de enteros de esa clase en el intervalo común es a lo sumo $(1+O(\epsilon))n/(Y_iY_j)+1$ veces. Por ello la suma del primer término en $l,i,j$, dividida por dos por contar parejas ordenadas, es a lo sumo
$$
 \frac{(1+O(\epsilon))n s_U^2+|U|^2}{2(p-1)} .
$$
Aquí $\sum_i m_i/Y_i\le (1+\epsilon)s_U$. Sumando en $p$ se obtiene la cota superior deseada para este término, pues $\sum_R1/(p-1)=s_R+o(1)$.

Para el error se usa la prueba de (17) en cada subclase módulo $B$ y cada intervalo diádico $D<p\le2D$ de $R$. Antes de normalizar por $m_{i,c}$, la ortogonalidad da
$$
 \sum_{D<p\le 2D,\ p\in R} E_i(p)
 \ll D^{-1}(n^v+D^2 L) m_i\ll D L m_i .
$$
En efecto se aplica la matriz de §5.2 al indicador de la subclase como conjunto de enteros en $[1,n^v]$ y se suman los tamaños, usando $v<2a$. Así $\sum_{p\in R}E_i(p)\ll P L m_i$. Hay $O(Bn/(Y_iY_j))$ valores posibles de $l$. Tras Cauchy en $p$, el error total, uniforme aun al maximizar cada fila, es a lo sumo una constante por
$$
 B n P L\left(\sum_i\frac{\sqrt{m_i}}{Y_i}\right)^2
 \ll B n P L\,s_U\,\frac{H_1}{\epsilon n^u}
 \ll n\beta^2 L\,n^{-0{,}0005}.
$$
Usé Cauchy y la suma geométrica $\sum_i1/Y_i\ll H_1/(\epsilon n^u)$. El último exponente procede de $b-u+0{,}115+0{,}005+0{,}0005=-0{,}0005$. Esto prueba (18).

Lo específico del centro común es que, una vez fijados $i,j,l$, el filtro de la fila se descompone en permutaciones de las dos coordenadas y el error se estima con las desviaciones de **etiquetas individuales**. Para clases libres, $x=y_{q,r'}+l q r'$ tiene resto simultáneo $y_{q,r'}$ que depende de ambas etiquetas. Fijada la clase de $q$ módulo $p$, el residuo que se pide a $r'$ ya no queda determinado por ese dato, $l$ y $z$. Por ejemplo, en $1\le x\le600$ tomo $p=5$ y las clases cero de $11,13$ y uno de $31$. Usando representantes en $[0,qr')$, las parejas $(11,13)$ y $(31,13)$ tienen los mismos residuos de etiquetas módulo cinco pero dan $y=0$ e $y=156$ respectivamente. Con $l=1$ dan los sitios exactos $143$ y $559$ en filas distintas de cinco. Extender el último Cauchy a una correspondencia dependiente de la pareja carece de justificación. Esta es la primera hipótesis aritmética que sigue sin eliminarse en (18).


## 6. Relevo, procedencia y comprobaciones

**Estado del ensayo.** El anexo B del lector es correcto para clases reales y el intercambio en esperanza de (1) es válido en su escala. Ni la cota de (1) por $O(n\beta^2)$ para clases libres ni (R) se han probado o refutado aquí. En (18) se admite cualquier muestra de masa permitida, pero con centro racional común de la altura indicada. La obstrucción de (16) es un primer fallo al reducir mucho la muestra y conservar todas las filas y sitios. El criterio de los §§2–4 sobrevive a esa obstrucción. Quedan sin demostrar (6) y la inexistencia del reparto de §4.2. No hay un nuevo valor de la cota general del #688.

**Ensayo siguiente.** En la segunda línea de §2, tomar $\tau=n^{-\gamma}$ y las tablas deterministas de §4.1. Intentaría falsar (15) mediante un subconjunto $S$ de las progresiones $x=y_{q,r'}+l q r'$ elegido en función de las filas y del reparto. Por ejemplo, para un subconjunto $J$ de colores bajos de masa intermedia, separar las parejas según qué fracción de sus sitios admite siquiera un color de $J$ en las filas prescritas. Si se hallan $\gg N$ sitios que no admitan ninguno para algún $s_J\gg1$, sus cuotas violan (15). Para que el ensayo distinga el fenómeno de (16) se debe medir masa recíproca separada de cero. El máximo de coincidencias en los primos del extremo superior, por grande que sea, no certifica esto. La variante con una lista prefijada de intervalos no autoriza a escoger ese conjunto al final.

### 6.1. Base y lectura

Lote 221. Reserva de productor B-331 con clave f5158d1bcaf30adf6961cb2fa8e374e0cc9069bd080e7d7ba2909b3c8d323c5d. Base dbb3a5a0f8aa3c4a435091f279bf58f23eaaac81, copia 9a7e22a3d663ce7a860bf82ff8394714a4e8e96d, rama r20/dos_aciertos, versiones 134/14/271. Entre base y copia solo cambia la reserva en el catálogo, cuya huella en la copia consta abajo. Sin remoto. Durante la comprobación cotejé la referencia local en 5fdb3dfeb66785fbb8bfc2c3ea363cec2ebfd719, versiones 134/15/280. Cambiaron el catálogo y otros paquetes, incluidos B-328 y B-332. Se conservaban la ficha, la reserva y las siete fuentes con sus huellas. Los controles de esta entrega son los de la copia asignada.

De B-325 reconstruyo el paso real de §8 y del informe de su lector el §5 en clases reales y el anexo B. B-287, §§1–3, distingue el coste de los sitios y compañeros repetidos, y motiva separar la máscara del sitio de la selección de etiquetas. B-281, §2, y B-184, §§3–4, son antecedentes de los controles por parejas y de los emparejamientos. La exclusión de una masa fija de clases con centro racional de altura polinómica bajo exceso decreciente ya figura en el informe de pendiente_alta. (18) estima directamente los máximos en una muestra de masa decreciente. También consulté la cota de ternas de B-253 y su alcance para un primer recorte más fino. El argumento ponderado de (10) permite prescindir de esa cota en la versión final.

**Contraste con los textos añadidos durante la producción.** B-328, §§3–5, emplea la traslación, la separación de modos y una cota por emparejamientos para el centro común. Su cota superior en esa escala es compatible con (16). Aquí doy además la cota inferior del coste de maximizar al adelgazar y el término principal de (18) en la escala original, sin utilizar la varianza global de sus proyecciones. B-332, §§2–5, cita una versión de trabajo de B-331 y desarrolla un argumento propio. Su doble ponderación de conflictos motivó la simplificación de §3.1 y el contraste de §4.2. Las demostraciones aquí son autosuficientes. El reparto de (15) permite todos los subconjuntos, con otra ley de selección y sin los filtros de B-332. Lectura parcial de antecedentes, secciones sobre leyes locales, registros y ensayos concurrentes, sin auditoría de resultados ajenos. Es una prueba escrita de autor, pendiente de revisión independiente, sin formalización nueva ni ejecución de Lean.

SHA-256 de las fuentes de la ficha y contrastes principales. Las dos últimas huellas corresponden a la referencia cotejada.

~~~text
06ac2bb87ea3b7002841f9b30e9803572e2cc98fb1d1446129e381b6c2f37b8e  docs/research/priority-state.json
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
0ebbdb338ead49a7830e7acd54b93e10c271ee449438f75741c567ecb7536211  research/packets/consistencia_local/alcance.md
65dc0984d159525dc15df5cac4e2e5ade603e01db53f76bb3ddd2096c85deaff  research/packets/consistencia_local/informe.md
27bb5a376acae9a6b558f6d5645fc2bb1603085739306e1b252a4c870da64f90  research/reviews/lectura_local325/informe.md
c2016d8b3efec77eb74b2c5300124f036a7f94c24ec4a59e1c3eb493e52231b5  research/packets/consultas_distintas/alcance.md
7a3e76539c3eec393d70289fbc9d06f149cba536a4481acde2f382e63400570d  research/packets/consultas_distintas/informe.md
1ac4563911f7555763ea439ccdd47bab71b735403ba92d1e8bbb73ff8cb512f8  research/prior_work/parciales-27.md
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
4bb189e5ffb3b6ef13b3f9c35a0852c2c0d1b18eb7cd2f9c3c74f77c8b76733a  research/packets/tercero_recortado/informe.md
c0d9b3140d50f30bc10238ca6797b41be07dfcc31259f53b6ec009a062e22b07  research/packets/emparejadas/informe.md
530b1f144e2071182d9af805f6574c36135a2a492ca57e2779add1dd7f8fcdd8  research/packets/pendiente_alta/informe.md
d442ec37171b3430645335e6fba8d23b5049ec90d9f9ea7d51986d104a95df59  research/packets/energia_recortada/informe.md
bb857d5c19cc874a6da6b6d536047a564458b5186cb3d0da6911f028ddfc6d36  research/packets/reciprocidad_cruces/informe.md
~~~

### 6.2. Cálculo reproducible

Linux x86_64, Python 3.12.14 y Git 2.56.1. El [control de autor](verificar.py), SHA-256 862b5f14923f091f85f16c9a3d1e76ce4beec4a4b1f5e3e7043b52018b37c6b3, usa enteros y fracciones de la biblioteca estándar. Ejecuté las cuatro combinaciones en la carpeta del autor y en las de B-325, B-287, el lector de B-325 y B-253. Usé tiempo límite por ejecución de siete segundos y memoria virtual de $2\cdot10^9$ bytes. Tiempo máximo medido en la última tanda de 3,022 s, de 0,945 s en el control nuevo, y máximo residente de 24 556 KiB para los hijos. Todas las salidas normales empiezan por CONTROL_OK con código 0 y las negativas por VIOLATION: con código 10. Fueron idénticas con y sin optimización y sin diagnósticos por la salida de errores.

~~~sh
for f in research/packets/consistencia_local/verificar.py research/packets/consultas_distintas/verificar.py research/reviews/lectura_local325/control.py research/packets/copias_filas/verificar.py research/packets/dos_aciertos/verificar.py
do
  python3 -B "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f"
  python3 -B -O "$f" --self-test
done
~~~

Prefijos SHA-256 de las salidas ordinaria y negativa, en el orden de las rutas del bucle.

~~~text
b34e845d14cf44b5  ab2b90987eb748f9
dc558968cbce039f  ba0921662c8142a9
78ff1f5c903c6eb3  65bf17cab50f3690
1254aac3751c27b0  227bf642a4298f74
954bfb5465ad8afa  85be5702c4b558a5
~~~

Salidas del control nuevo.

~~~text
CONTROL_OK (108, 17, (7936, 2877, 640, 120), '672794067/4294967296', '8144809/536870912', '55/6144') ((72, 144, 72), ('5/27', '1427/2187', '179/2187', '4112/6561', '40/81')) ((183500, (173500, 8000, 200500, 348000, 2000, 339000, 174500, 500)), (51905, (51885, 11270, 201045, 103780, 264100, 93790, 51895))) (3552, (150, 164, 172), (48, 32, 36), 4) (256, 4392, 2304) (81, 264, '16/9')
VIOLATION: rechazadas tercero reuso gram pareja escala moneda recorte modulo peso sitio
~~~

* En $n=3203$ se recorren las 256 muestras de ocho etiquetas. En 7936 filas se contrastan dos algoritmos de emparejamiento. En 2877 hay reutilización de etiquetas y en 640 hay que excluir aristas por grado. Se prueban las formas de los ocho subconjuntos de los tres primos bajos. El último valor $55/6144$ es el coste esperado con los dos pesos de (10).
* Para los productos de §5 se enumeran dos grupos con $p=11$ y tres pasos por pareja, incluyendo los solapamientos de cero, una y dos etiquetas. Se reconstruyen los dos momentos de (16a). El máximo esperado $4112/6561$ supera el máximo de esperanzas $40/81$. Las potencias en las dos líneas de §2 y la última de (18) se comparan en millonésimas, con un control racional de $a>1/e$ por la serie de la exponencial.
* El bloque de traslaciones recorre 3552 configuraciones, comprueba los periodos incompletos, las coincidencias de restos, la masa de recorte, las formas de la lista recortada y el segundo momento de cada fila. Para (18) se ensayan 256 elecciones en $n=1801$, cuatro centros, el conteo por productos y el Cauchy por clases. Se verifica también el fallo de la permutación en $n=600$.
* Para (15) se enumeran los 81 repartos de dos primos entre tres posibles en cada uno de cuatro sitios de un grafo auxiliar. Se comprueba el coste esperado de conflictos $16/9$, el descarte de sitios enteros y la conversión a suma de valores absolutos en los 264 subconjuntos supervivientes contados con repeticiones entre repartos.
* Las diez mutaciones conservan terceros, reutilizan etiquetas, omiten multiplicidad de incidencias, ignoran la pareja entera repetida, igualan el exponente límite, comparten la moneda del bloque, eliminan el recorte, omiten la congruencia del denominador, quitan el segundo peso o borran solo una asignación de un sitio en conflicto. Cada una debe fallar por la causa indicada. Los tamaños finitos comprueban identidades y distinguen fallos, sin probar los límites asintóticos.

Comprobaciones técnicas de la copia.

~~~sh
git diff --check
git diff --no-index --check /dev/null research/packets/dos_aciertos/informe.md
git diff --no-index --check /dev/null research/packets/dos_aciertos/verificar.py
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/dos_aciertos --allow-no-receipt --strict-warnings
~~~

En los dos archivos nuevos la comparación sin índice da código 1 por diferencia, sin avisos de espacios. La comprobación de la copia cuenta 2933 archivos, 515 módulos y 306 lemas y objetivos. La comprobación del paquete pasa sin errores ni avisos, sin generar recibo. Estas comprobaciones no incluyen dictamen matemático ni revisión en Lean.
