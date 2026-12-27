# B-255 · Qué no determinan los recuentos de parejas

Orquestador, 27 de diciembre de 2026 UTC. Base de reserva `1763456d7ac9d6ebb4321264523d1ebaf5b90473`, copia `ecac594b63c4bbe0283b3f9934cb1e50ac011c30`, versiones 82/13/143. Contraste del [original de Claude Code](informe.md), SHA-256 `2906da84ed882d1243ebce3d56f673b0724349f6eb98d9ac19e650db4734b0cc`. El [primer intento](limite_salida.json) agotó su salida. El [registro del turno completado](registro.json) documenta la selección de Opus 5.6 y atribuye toda la salida a Opus 5. Se comprobaron las diez [huellas de entrada](informe.sha256) en la copia de reserva. No se modificó el original.

**Dictamen del orquestador.** Rechazo el paso del lema 3 a su consecuencia y el teorema 4 del original. Es válido, bajo las hipótesis precisadas abajo, el cálculo de las capacidades por bloque. Los §§2–4 de esta nota son nuevos. La distinción entre el §2 y el §3 es esencial. El primero da clases genuinas en un tamaño concreto. El segundo da una construcción asintótica de sitios sin la condición de progresión.

## 1. Qué se conserva del informe

Tomamos primos en $(n^{0{,}368},n^{0{,}499}]$. Para una familia $B$ escribimos $s_B=\sum_{p\in B}1/p$, $D_B$ para el número de aciertos en el sitio y $U_B=1_{D_B>0}$. En todo este texto $W=\sum_x(D(x)-1)_+$, $w=W/n$, y $\mathbb E$ es la media en $I=\{1,\ldots,n\}$. Se mantienen las franjas $A,T,Q,P,D_{\mathrm b}$ del original, con las letras indicando los exponentes.

### 1.1. Momentos y capacidad

El lema 1 para familias arbitrarias requiere la corrección
$$
 \mathbb E D_B D_{B'}=s_Bs_{B'}+s_{B\cap B'}+O(n^{-0{,}002}).
$$
La diagonal se refiere a **cada primo común**, aunque $B\ne B'$. El recuento para dos primos distintos tiene error a lo sumo uno en el número de enteros. Al sustituir la diagonal ficticia hay que descontar $\sum_{p\in B\cap B'}1/p^2\ll n^{-0{,}368}$, absorbido por el resto. Esto justifica el uso para bandas iguales o disjuntas. En particular $s_P s_Q\to0{,}00191371888\ldots$ y $s_Q/s_{D_{\mathrm b}}\to10{,}25157867\ldots$ por Mertens. Los valores se dan como orientación.

El lema 2 se aplica a bloques **completos** de una fila, con $Y=\lfloor\sqrt n\rfloor$ y $b_p\in[1,p]$. En cada bloque $j$ usamos la coordenada local $0\le t<Y$, de modo que $x=b_p+p(jY+t)$. Para cada primo $h$ de las hojas $D_{\mathrm b}$, la condición sobre $t$ es una clase módulo $h$ y aporta $Y/h+O(1)$ posiciones. La suma de los errores es $O(n^{0{,}499})=o(Y)$. De ahí que a lo sumo $(s_{D_{\mathrm b}}+o(1))Y/K$ sitios tengan al menos $K$ hojas. Para $Q$ hay $(s_Q+o(1))Y$ incidencias en cada bloque por el mismo argumento. La fila entera admite la misma cuenta con $n/p$ en lugar de $Y$. Si se usa la coordenada global $t'=jY+t$, su clase ya no lleva la resta $-jY$.

Para deducir la concentración, $U_1$ se define como en [B-208](../una_opcion/informe.md) y las clases de $T$ se toman **minimizadoras**, o más generalmente se exige $\mathbb E U_A D_T\to0$ para las clases dadas. Un mínimo pequeño no controla una elección arbitraria. B-208 §5.1 da entonces, con $\rho=n^{-0{,}002}+n^{-0{,}368}$,
$$
 w+\mathbb E\frac{D_P D_Q}{1+D_{D_{\mathrm b}}}\ll \mathbb E U_A D_T+\rho .
$$
En particular, si $K\to\infty$ con $K(\mathbb E U_A D_T+\rho)\to0$, las incidencias de $P,Q$ con menos de $K$ hojas suman $o(n)$. El total de incidencias de fila de $P$ es $(s_P+o(1))n$ y el resto incompleto final cuesta a lo sumo $Y|P|=o(n)$ posiciones con $O(Y)$ aciertos de $Q$ por fila. Al promediar y aplicar Markov dos veces, en casi toda fila con peso recíproco y casi todo bloque de esa fila se pierden $o(Y)$ incidencias de $Q$ al restringir a $\ge K$ hojas. En **esas posiciones** la multiplicidad media de $Q$ por sitio ocupado es $\ge(s_Q/s_{D_{\mathrm b}}-o(1))K$. La afirmación no es uniforme en todos los bloques y no comprende los sitios omitidos. En el §5 del informe debe leerse $\sum_{G_K}(i+j)\le W+|G_K|$, pues $W$ ya es una suma.

### 1.2. Dónde se rompe la inferencia

* Las identidades de coordenadas del lema 3 son ciertas. El conjunto de posiciones compartidas por dos filas y alcanzadas por un tercer color contiene información de orden tres. El recuento de las intersecciones por parejas no permite recuperarla. El §2 lo comprueba con los exponentes pedidos.
* En el teorema 4, $\lambda=1$ hace cero todos los grados redondeados de las bandas de la franja. El resto de los sitios también carece de cruces. Falla la cota inferior de orden $n$ en $P,Q$ y tampoco queda sitio para los grados uno si el conjunto reservado ocupa todo $I$. Para $\lambda\to\infty$ y una partición **fija y finita** en bandas, se pueden redondear las masas de esas piezas básicas y sumar para las demás. El error en los segundos momentos es entonces $o(n)$. Redondear de forma independiente en todas las subbandas contradice la aditividad. Por ejemplo cada primo aislado tiene grado redondeado cero para $\lambda\le n^{1/4}$. No se justifican la igualdad exacta ni el paso de esos momentos a filas enteras de paso prescrito.
* En el ensayo E5, si el centro $c$ está en $I$, fuera de él a lo sumo dos primos de la franja pueden incidir, ya que tres dividirían $0<|x-c|<n$. Todos los cruces de fuera cuestan entonces una unidad de exceso. En el centro se pierden $O(n^{0{,}998})$ cruces en total. Por tanto $W/n\to\frac12\log^2(499/368)>0$ en esta franja. Es falsa la estimación $W=O(\sqrt n)$. La conclusión sobre $U_1$ no necesita ese error. Para cada clase de un $q\in T$, los cruces con $A$ suman $(s_A+o(1))n/q$ y el centro contribuye a lo sumo $|A|=o(n/q)$. El resto tiene grado de $A$ a lo sumo dos.
* El paso final del §9 del original presupone que una cobertura puede tener cualquier excedente al fijar las marginales. En realidad cada cobertura tiene $W/n=\log(1/c)-1+o(1)$. Un mínimo positivo **igual** a esa cifra entre coberturas sería compatible con la cobertura. Hay que excluir la factibilidad, o demostrar un margen estrictamente mayor sobre una familia más amplia.

## 2. Un testigo con clases genuinas en todas las filas

Sea $n=4401$. En la banda del informe usamos estas clases, representadas por sus primeros enteros positivos.

| Primo | 23 | 29 | 31 | 37 | 41 | 43 | 47 | 53 | 59 | 61 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Perfil I | 2 | 1 | 1 | 3 | 1 | 2 | 3 | 1 | 1 | 1 |
| Perfil II | 2 | 2 | 1 | 3 | 1 | 2 | 3 | 1 | 1 | 1 |

Los primos de $P$ son 59 y 61. Los dos puntos de su intersección son $1,3600$. El primo $29\in Q$ pasa por el primero en el perfil I y por ninguno en el II. Sin embargo sus cuentas por pares son idénticas.

| Fila | Cruces con 29 en I | Cruces con 29 en II |
|---|---|---|
| 59 | 1, 1712, 3423 | 60, 1771, 3482 |
| 61 | 1, 1770, 3539 | 611, 2380, 4149 |

Las dos clases de 29 tienen 152 posiciones. Sus cruces con los otros nueve primos, en el orden de la tabla, tienen tamaños $7,5,4,4,4,3,3,3,3$ en ambos perfiles. Por tanto se mantienen las diez marginales y los 45 recuentos de pares. La posición de los cruces y el exceso sí cambian.

Puede extenderse la comparación a **todos** los primos del corte $0{,}36$. Para cada primo distinto de 29, escogemos el menor representante positivo cuya clase toque el mismo número de puntos de las dos progresiones de 29. Esto reproduce la tabla. Siempre hay un representante para cada primo impar. Las dos progresiones tienen la misma longitud y paso invertible. Las clases más frecuentes en cada una forman dos conjuntos del mismo tamaño entre $p$ clases. O bien se cortan, o bien sus complementos se cortan, porque $p$ es impar.

| Primos | Pares no ordenados | Incidencias | Cruces con multiplicidad | Ternas I / II | Unión I / II | $W$ I / II |
|---|---:|---:|---:|---:|---:|---:|
| Franja del informe, 10 | 45 | 1.142 | 139 | 29 / 19 | 1.022 / 1.018 | 120 / 124 |
| Todo el corte, 591 | 174.345 | 4.449 | 92.059 | 11.866.937 / 11.865.732 | 2.836 / 2.820 | 1.613 / 1.629 |

El ejemplo separa la información exacta por parejas de la aritmética de los bloques. No se afirma que la diferencia de excesos en esta construcción sea de orden lineal en tamaños crecientes.

## 3. Construcción entera para el corte completo sin imponer la colocación

### 3.1. Afirmación

Sea **fijo** $1/3<c<1/e$. Se usan todos los primos $\mathcal P=(n^c,n]$. Prescribamos arbitrariamente para cada uno una cuota entera $L_p$ igual al piso o el techo de $n/p$. Para cada pareja de distintos con $pq\le n$, prescribamos también cualquiera de los dos redondeos de $n/(pq)$, que denotamos por $m_{pq}$. Tomamos una sola cuenta por pareja no ordenada. Pongamos
$$
 L=\sum_p L_p,\quad S=\log((1-c)/c),\quad H=\log(1/c)-1.
$$
Para todo $n$ suficientemente grande se pueden elegir **una vez** números $m_{pq}\in\{0,1\}$ para los pares restantes, de forma que
$$
 T:=\sum_{p<q}m_{pq}=(S^2/2+o(1))n
$$
y, para **cada entero** $0\le h\le T-(L-n)$, existen conjuntos $E_p\subseteq I$ con las siguientes propiedades simultáneas:
$$
 |E_p|=L_p,\qquad |E_p\cap E_q|=m_{pq},\qquad
 |E_p\cap E_q\cap E_l|\le1,\qquad
 |I\setminus\bigcup_p E_p|=h,
$$
con índices distintos en cada intersección. Se mantienen los mismos recuentos por parejas al variar $h$. Automáticamente $W=L-n+h$. El extremo derecho es el máximo permitido por $W\le T$. La construcción da cobertura completa y también una cantidad lineal de huecos con los mismos datos, pues $L/n\to1+H$, $0<H<1/10$ y $1/2<S<7/10$. Estas cotas salen, por ejemplo, de $8/3<e<11/4<25/9$, $e^{1{,}1}>3$ y $e^{0{,}7}>2$, por las series de exponenciales. Para $c=0{,}36$ tenemos $H=0{,}02165124753198\ldots$.

**Límites de la afirmación.** Las $E_p$ son conjuntos de cardinal prescrito, sin exigir que sean progresiones ni que estén ordenados de forma compatible. Las coincidencias de dos filas, las cuotas y las restricciones por ternas son enteras. Para los primos con $pq>n$ controlamos la cota superior y elegimos sus cuentas. La afirmación no vale para cualquier prescripción de esas cuentas. Por ejemplo si impusiéramos que los primos mayores de $\sqrt n$ fuesen disjuntos, cada cruce con un primo menor costaría al menos una unidad de exceso en total. A $0{,}36$ los cruces con producto admisible tienen masa $0{,}0444194\ldots$ por el cálculo de B-238 (`research/packets/opus_superior/alcance.md`, incorporado a la versión 86 con posterioridad a la reserva), superior al $H$ permitido. Para verlo sin esa referencia basta usar el rectángulo $(0{,}36,0{,}43]\times(0{,}5,0{,}57]$, cuya masa es $\log(43/36)\log(57/50)>0{,}022>H$. Los dos primeros términos de $\log(1+x)\ge x-x^2/2$ dan la desigualdad inferior, y la serie de $\exp(1{,}022)$ da la última.

### 3.2. Una colección de sitios con todos los cruces y poco coste

La idea de muestrear sitios de grado creciente y reparar parejas proviene del [§7 de B-208](../una_opcion/informe.md). Para incluir a los primos que cruzan la raíz se usa el cálculo de las parejas del §6.1 de la contribución paralela B-261, `proceso_colores`, leído en su copia de trabajo. Se reproduce la prueba para no depender de esa contribución pendiente. Aquí se necesita además controlar el grado total de **parejas por primo** tras la reparación, con el fin de cambiar el exceso conservando todas las cuentas.

Llamo activos a los primos de $\mathcal A=(n^c,n^{1-c}]$. Toda pareja de producto admisible tiene ambas etiquetas activas. La masa $s_{\mathcal A}=\sum_{\mathcal A}1/p$ tiende a $S$ por Mertens. Para los errores de redondeo basta $\pi(x)\ll x/\log x$. En particular,
$$
 \#\{p<q\text{ en }\mathcal P:pq\le n\}
 \le\sum_{p\in\mathcal A}\pi(n/p)
 \ll \frac n{\log n}\sum_{p\in\mathcal A}\frac1p.
$$
Usamos sitios abstractos, sin darles aún posiciones. Sea $r=(\log n)^{1/10}$. En cada uno de $M=\lfloor n/r^2\rfloor$ sitios y para cada primo activo, incluimos independientemente su etiqueta con probabilidad $r/p$. Escribo $N_F$ para el número de sitios que contienen todas las etiquetas de $F$.

**Presupuesto uniforme de cada fila.** Para $p$ activo, $N_{\{p\}}\le1{,}01n/(pr)$ simultáneamente con probabilidad tendente a uno. En efecto, para una suma de Bernoulli independientes de media $\mu$ se tiene $\mathbb E e^{tX}\le\exp(\mu(e^t-1))$. Si $\mu\le m$, cualquier desviación positiva fija $\epsilon m$ por encima de $m$ cuesta $\le e^{-c_\epsilon m}$, tomando $t>0$ suficientemente pequeño. Aquí $n/(pr)\ge n^c/r$. Para cada $p$ condicionamos solo en las posiciones de $p$. Escribimos $s_p^+$ para la suma de $1/q$ en los demás activos con $pq>n$. Si se cumple el tope de $p$, la suma de sus incidencias de pareja con esos $q$ es una suma de Bernoulli independientes con media a lo sumo $1{,}01s_p^+ n/p$. Por la misma estimación, con probabilidad tendente a uno para todos los $p$,
$$
 \sum_{q\in\mathcal A\setminus\{p\},\ pq>n} N_{\{p,q\}}
 \le (s_p^++0{,}03)n/p .
$$
En este uso la desviación es aditiva respecto a $n/p$. Basta un $t>0$ pequeño y fijo ya que $s_p^+\le1$ y $e^t-1\le t+t^2$ para $0<t<1$. Se aplica la unión después de retirar el condicionamiento de cada primo separadamente.

Para las parejas compatibles, la suma de las cuotas prescritas en cada fila es a lo sumo $(s_{\mathcal A}-s_p^+)n/p+\pi(n/p)$. Por tanto, si las parejas incompatibles solo pierden incidencias y las compatibles se ajustan a su cuota, el grado de parejas de cada primo queda acotado por $(s_{\mathcal A}+0{,}03+o(1))n/p<L_p$. Aquí $\pi(n/p)=o(n/p)$ uniformemente en los activos. Los inactivos no se usan en las parejas.

**Errores que hay que reparar.** Para las parejas no ordenadas se tienen
$$
 \sum_{pq\le n}\mathbb E\left|N_{\{p,q\}}-m_{pq}\right|
       \ll n/\sqrt{\log n},\qquad
 \sum_{\substack{p,q\in\mathcal A\\pq>n}}\mathbb E(N_{\{p,q\}}-1)_+
       \ll n/\log n .
$$
En la primera suma, las medias difieren del valor real $n/(pq)$ en $O(r^2/(pq))$. El redondeo de las cuotas cuesta $O(n/\log n)$ y el error medio de las variables alrededor de sus medias es a lo sumo la raíz de la varianza. Al sumar, Cauchy usa $O(n/\log n)$ parejas y $O(n)$ de suma de varianzas. En la segunda, $(a-1)_+\le\binom a2$ y los segundos factoriales dan la mayoración
$$
 \ll n^2\sum_{p\in\mathcal A}p^{-2}\sum_{q>n/p}q^{-2}
 \ll (n/\log n)\sum_{p\in\mathcal A}1/p
$$
por descomposición diádica y la cota para $\pi$. Para las ternas la suma de los excesos sobre uno tiene esperanza
$$
 \ll n^2r^2\left(\sum_{p>n^c}p^{-2}\right)^3
 \ll n^{2-3c}r^2=o(n/\sqrt{\log n}).
$$
Finalmente, para el grado $d$ de un sitio se tiene $\mathbb E e^d\le e^{(e-1)r}$. La suma esperada de $d^2$ en los sitios de grado mayor de $10r$ es $o(n/\sqrt{\log n})$, usando $d^2\ll e^{d/2}$ y $1_{d>10r}\le e^{d/2-5r}$.

El total de parejas antes de reparar es $T_0=\sum_{i=1}^M\binom{d_i}2$ y
$$
 \mathbb E T_0=\frac{Mr^2}{2}\left(s_{\mathcal A}^2-\sum_{p\in\mathcal A}1/p^2\right)
 =(S^2/2+o(1))n,\qquad \operatorname{Var} T_0=O(Mr^4).
$$
La segunda cota se sigue por independencia entre sitios y porque los cuatro primeros momentos factoriales del grado de cada sitio son a lo sumo $(rs_{\mathcal A})^j$ en orden $j=1,\ldots,4$. En particular $T_0$ difiere de su media en $o(n)$ con probabilidad tendente a uno. Por Markov para la suma de los cuatro errores anteriores elegimos una realización con error conjunto $O(n/\sqrt{\log n})$ en que valen también la concentración de $T_0$ y el presupuesto uniforme.

Retiramos los sitios de grado mayor de $10r$. Para cada par con exceso sobre su cuota o su límite y cada terna repetida, se marcan tantos sitios que la contienen como unidades sobrantes. Se borra la unión de los marcados. El coste en parejas es $O(r^2 n/\sqrt{\log n})=o(n)$, además del coste ya contado de los grados muy grandes. A cada pareja compatible se le añaden los sitios necesarios para llegar a su cuota, solo con esas dos etiquetas. Se añaden $o(n)$ sitios porque la discrepancia inicial compatible y el total de pérdidas en parejas son $o(n)$. Se quitan los sitios vacíos o simples. Las ternas ya no se repiten y cada pareja incompatible aparece a lo sumo una vez. Fijamos en adelante esos números de apariciones de las parejas incompatibles, también los ceros de los inactivos.

Se obtiene una familia $\mathcal G$ de sitios de tamaño $2\le d\le 10r$ con $T=T_0+o(n)$ y con exceso inicial
$$
 W_0=\sum_{G\in\mathcal G}(|G|-1)
 \le 10r M+o(n)=o(n).
$$
En toda familia con esos mismos números por pareja y solo sitios de grado al menos dos, las apariciones de cada etiqueta no exceden su grado de parejas. Por el presupuesto de fila se pueden completar las cuotas añadiendo sitios de grado uno.

### 3.3. Ajuste de una en una de las coberturas desperdiciadas

Queremos $W_*=L-n+h$ con $0\le h\le T-(L-n)$. Para $n$ grande, $W_*-W_0\ge Hn/2$. Se reemplaza cada sitio $G$ de tamaño $d\ge3$, en un orden cualquiera, por la familia de todas sus parejas en sitios separados. Esto conserva todas las cuentas de parejas, mantiene la unicidad de ternas e incrementa el exceso en
$$
 \binom d2-(d-1)=\binom{d-1}2.
$$
Si se reemplazan todos, el exceso vale $T$. Nos detenemos la primera vez que se alcanza o supera $W_*$. Se han reemplazado $\gg_c n/r^2$ sitios, y el exceso sobrante es un entero $0\le j<50r^2$. Para $n$ grande hay más sitios reemplazados que $j$.

En cada uno de $j$ sitios originales distintos ya reemplazados se eligen tres de sus antiguas etiquetas. Se sustituyen las tres parejas correspondientes por un único sitio con las tres etiquetas. La cuenta de cada pareja se conserva y el exceso disminuye exactamente en uno. Toda terna así recuperada estaba en su sitio original y era única entre los sitios originales. Este paso funciona incluso si se repiten parejas en otros sitios. Se llega exactamente a $W_*$.

Al completar con sitios de una sola etiqueta hasta alcanzar todas las cuotas hay $L-W_*=n-h$ sitios no vacíos. Se numeran arbitrariamente y se añaden $h$ vacíos. Esto concluye la construcción. El extremo $T$ no requiere ningún triángulo. Da la cota superior exacta porque $(d-1)_+\le \binom d2$ para todo $d\ge0$.

## 4. Qué enseña esta comparación y cómo comprobarla

En la relajación del §3, para el corte $0{,}36$, el mínimo entre coberturas es el **único** excedente que permite la identidad de incidencias. El §3 prueba que se alcanza, incluso con cuentas exactas por pareja compatible y sin repetir ternas. Una demostración que solo use esas condiciones, las cotas enteras habituales y la existencia de una cobertura sería insuficiente. La conclusión es más limitada que la del original, pues el acoplamiento por posiciones contiene otras condiciones. El testigo del §2 muestra que no pueden reemplazarse sin más por cuentas de pares. Una fórmula que incluya desplazamientos y su colocación en los bloques sigue teniendo posibilidades.

El [programa](verificar.py) está escrito por el orquestador. En modos normal y optimizado recuenta por intersecciones y por sumas de grados, verifica los exponentes por potencias enteras y compara cada una de las marginales y de las cuentas de pareja. Prueba 84 ajustes discretos en tamaños de 3 a 9. El control adversario supone que los primeros dos órdenes iguales implican el mismo exceso y detecta $120\ne124$. Los dos códigos de éxito son cero y los dos de falsación son diez. El filtro estático del programa pasó sin advertencias. Esas comprobaciones finitas no certifican la construcción asintótica.

```sh
d=research/packets/opus_varias_filas
python3 "$d/verificar.py"
python3 -O "$d/verificar.py"
python3 "$d/verificar.py" --self-test
python3 -O "$d/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$d" --allow-no-receipt --strict-warnings
```

**Siguiente ensayo.** En el ajuste del §3.3, recuperar una terna obliga aritméticamente a ponerla en un único sitio posible cuando se fijan las tres clases. En cada pareja compatible, probar a imponer el orden de las posiciones y las fases de todas las terceras etiquetas en cada fila. El paso a refutar es que se puedan alinear simultáneamente las ternas sin perder una proporción fija de los cruces. No se ha rechazado esa posibilidad en todas las clases, ni se ha demostrado una mejora de $1/e$.
