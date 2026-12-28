# C · Qué queda al conservar enteras las dos primeras familias

**B-385, séptima sesión.** C, Codex. Base `b1f4166203d7b87a5892f7216102de7505311381`, versiones 179/16/380. Reserva `dc17ed9bd2c6359a95402aeb44fd009b7e3e3409`, catálogo 381. Prueba escrita de una obstrucción condicional.

## 1. Pregunta y respuesta

Para $n=5^j\to\infty$ se toman los primos
$$
 P=(n^{.368},n^{.369}],\qquad T=(n^{.490},n^{.493}],\qquad
 S=(n^{.4975},2n^{.4975}].
$$
Sus masas recíprocas son $a,b,\sigma$, con $a,b$ de límites positivos, $A=a+b<1/20$ eventualmente y $\sigma\asymp1/\log n$, por Mertens y el teorema de los números primos. Escribo $E$ para media en $[1,n]$. Dada una clase por $p\in P$ con grado $d$, sea $U=1_{d>0}$. Para los primos de $T$ usamos
$$
 M=M(P)=\sum_{q\in T}\min_z E[U1_{x\equiv z\bmod q}],\qquad
 L_q=\left\{z:\sum_{x\equiv z\bmod q} d(x)1_{d(x)\le3}\le .05\,na/q\right\},
 \qquad
 m(x)=\sum_{q:\,L_q\ne\varnothing}\frac{1_{x\bmod q\in L_q}}{|L_q|}.
$$
Fijamos clases de $T$ minimizadoras, de grado $t$, y escribimos $X_v$ para la distinguida de cada $v\in P\cup T$, $D=d+t$.

Para clases auténticas de $S$ de grado $s$, las visitas tienen ley $\mu=ds/V$, $V=\sum ds\sim na\sigma$. Una cota $\mu(d\le K)\ge c>0$ con $K$ fijo bastaría para el objetivo de [B-384](../../ciclos_centros/informe.md) bajo $M$ pequeño. En efecto $E(sm)\le (1+o(1))b\sigma$ por resto chino y por normalización en las listas. Por ello $\mu(d\le K,m>L)\le(1+o(1))Kb/(aL)$. El problema es forzar esa masa baja.

**Teorema.** Supongamos solamente $M\to0$ para clases auténticas de $P$. Se pueden cambiar las particiones en residuos de **solo** $S$, dejando intactos $P,T$, incluidos sus sitios, las alternativas, $M$, todas las listas y cada valor de $m$. Se conserva el tamaño de cada celda. Con la notación local $\delta=n^{-.002}$, $\rho=M+\delta$, se pueden imponer a la vez las propiedades siguientes sobre las nuevas distinguidas $Y_r$.

1. Toda pareja de distinguidas de etiquetas distintas $v,w$ con alguna en $S$ se corta en $\lfloor n/(vw)\rfloor$ sitios. Tres distinguidas distintas tienen a lo sumo un sitio común.
2. En **cada** fila $r\in S$, para todo $K\ge1$,
$$
 \frac r n\sum_{Y_r} \frac d{1+m}\ll \rho,\qquad
 \frac r n\sum_{Y_r} d\,1_{d\le K}\ll K\rho.                       \tag{C1}
$$
3. Para cada clase alternativa $C$ de cada $v\in P\cup T$, poniendo $F=(D-1)_+/A$ y $f_C=vE(F1_C)$, vale $0\le f_C\le1+O(n^{-.014})$ y
$$
 1+\frac{A f_C}{1-A}-O(\rho)
 \le \frac{rv}{n}|Y_r\cap C|
 \le 1+\frac{f_C}{1-A}+O(\rho).                                  \tag{C2}
$$
El error respecto de uno, en valor absoluto y en media uniforme sobre las celdas de cada $v$, es $O(\rho)$, pues la media de $f_C$ sobre todas sus celdas es $EF=O(\rho)$. No se garantiza error pequeño para cada alternativa.

Se consigue con $O(n\sigma)$ cambios de nombre de celda de un sitio para un primo. En particular el análogo de (D4) en estas particiones vale $O(M+n^{-.002})$. En este modelo excluir que el análogo de (D4) tienda a cero equivale a excluir $M\to0$ por sí solo. La existencia de esa sucesión está abierta. [B-382 A](../../paso_exacto/a/informe.md) mantenía auténticas $P,S$, alteraba $T$ y necesitaba además que $d$ ya divergiera en visitas. Aquí se pierde la progresión de las filas de $S$. En particular, los cruces prescritos con $p$ ya no tienen por qué estar separados por múltiplos de $pr$.

## 2. Un peso con las proyecciones correctas en todas las distinguidas

El resto chino da $E[D(D-1)]=A^2+O(n^{-.014})$ y $E D=A+O(n^{-.014})$, con las mismas estimaciones para subfamilias. El error por parejas es a lo sumo $(\#P+\#T)^2/n$ y las correcciones de diagonales en las masas son menores. Por [B-381 D, (D1)](../../compatibilidad_listas/d/informe.md) con una columna minimizadora por $q$,
$$
 E(D-1)_+\ll M+n^{-.014}=:e.
$$
En esa aplicación el error es $O(n^{-.014})$ por la cuenta anterior, sin usar módulos de $S$. En particular $EF\ll e$, $EF^2\le1+O(n^{-.014})$ y $E D F=A+O(n^{-.014})$, pues $(D-1)_+^2=D(D-1)-(D-1)_+$. **En cada $X_v$**, $AF=D-1$ cuenta las demás distinguidas. En una alternativa $C$ de ese mismo primo, $AF\le D$ cuenta a lo sumo todas las demás. Por tanto
$$
 vE(F1_{X_v})=1+O(n^{-.014}),\quad
 vE(D1_C)=A+O(n^{-.014}),\quad
 vE(1_{D=0}1_C)=1-A+Af_C+O(n^{-.014}).                             \tag{C3}
$$
La última identidad usa $1_{D=0}=1-D+AF$.

Para cualquier subconjunto de las distinguidas de $T$ con grado $y$ y masa $\beta$, la expansión por parejas da
$$
 E\,1_{D\ge2}(y-\beta d/a)^2\ll e.                               \tag{C4}
$$
Las diagonales sobre $D\ge2$ cuestan $O(e)$ por el exceso. Todos los productos de etiquetas distintas ya se anulan en el complemento y sus términos principales se cancelan. Usamos (C4) tanto con $t$ como con el subconjunto de tamaño de lista acotado sugerido por D. El [informe de D, (D6)](../d/informe.md) obtiene una cota más fina usando todas las listas y otra cantidad denotada allí por $\rho$. Para justificar el segundo, toda clase listada cumple $qE(U1_C)\le(.05+1/4)a+O(n^{-.138})$ separando los grados $\le3$ y usando $qE(d1_C)=a+O(n^{-.138})$. Si $Y$ suma sus indicadores y $B=\sum_q|L_q|/q$, entonces
$$
 E[(d-U)Y]\ge (.69a)B,\qquad
 E Y=(1+o(1))B,\qquad
 \operatorname{Var}Y\le(1+o(1))B+O(n^{-.014}B^2).
$$
La última cota cuenta solo parejas de módulos distintos y usa $\sum_q|L_q|\le n^{.493}B$. Como $E(d-U)=o(1)$ y $E d^2=O(1)$, Cauchy para la covarianza da $B=O(1)$. Las minimizadoras fuera de lista tienen masa $\le 3M/(.05a)$ por $E(Ut)=M$. Podemos por tanto elegir para (C4) las minimizadoras listadas de tamaño de lista $\le L_0$ fijo suficientemente grande con $\beta\ge b/2$. Entonces $m\ge y/L_0$.

En $d\ge2$ se tiene $d^2\ll y^2+(y-\beta d/a)^2$ y $E\,1_{D\ge2}y\ll e$. De aquí y de (C4) primero con $y$ y luego con $t$,
$$
 E\,1_{d\ge2}\frac{d^2}{1+m}\ll e,\qquad E\frac{d F}{1+m}\ll e .
$$
En efecto $dF\ll d^2+(t-bd/a)^2$ donde $d\ge2$ y la parte de $d=1$ cuesta $\le M/A$.

Sea $H=n^{.056}$, $F_0=F1_{D\le H}$. Tenemos
$$
 E D^2 1_{D>H}\ll \rho,\qquad E D F_0=A+O(\rho).                  \tag{C5}
$$
Para verlo, [B-253, (1)](../../copias_filas/informe.md) en un bloque $(X,2X]$ de $P$ con grado $g$ y $K_X=\lceil n/X^2\rceil$ da
$$
 \sum g(g-1)\min((g-2)_+,2K_X)\ll X^2\sqrt{n/X}\le n^{1.0535}.
$$
Se admiten los bloques extremos recortados y $n<X^3$. Entre los $J=O(\log n)$ bloques, si $d>cH$ con $c>0$ fijo, el máximo de los grados es al menos $d/J$ y $K_X\gg n^{.262}$. Al sumar sale $E d^2 1_{d>cH}\ll_c J^4 n^{-.0025}=o(\delta)$. Para $D>H$, o bien $D\le 2|t-bd/a|$ o bien $D<2Ad/a$. Aplicar (C4) en el primer caso y la cota anterior en el segundo prueba (C5).

## 3. Selección inicial y eliminación simultánea de ternas repetidas

Seleccionamos independientemente por cada $(x,r)$ la incidencia en $Y_r^0$ con probabilidad
$$
 \pi_r(x)=(1-8\delta)F_0(x)/r \ll n^{-.4415}.
$$
Con probabilidad $1-o(1)$ se cumplen simultáneamente estas condiciones.

* Cada intersección de dos distinguidas que involucra $S$ queda por debajo de su objetivo entero. Para $X_v$ sirve (C3), y para dos filas $EF_0^2\le1+O(n^{-.014})$. Ambas medias son $\le(1-6\delta)n/(vw)$ para módulos $v,w$. En cada alternativa $C$ de $v\in P\cup T$, $|Y_r^0\cap C|\le(f_C+\delta)n/(rv)$.
* Cada $Y_r^0$ tiene tamaño $O(\rho n/r)$ y cumple
$$
 \frac r n\sum_{Y_r^0} D=A+O(\rho),\qquad
 \frac r n\sum_{Y_r^0}\frac d{1+m}=O(\rho).
$$
* En cada sitio el grado de las filas seleccionadas es $O(H)$, pues la media es $O(H\sigma)$.

En las parejas basta Chernoff con desvío de orden $\delta n/(vw)$, pues $\delta^2 n/(vw)\gg n^{.001}$. Para las sumas ponderadas basta dividir por $H$ y usar $\delta^2n/(rH)\gg n^{.4425}$. Se aplica la misma desigualdad a sumas independientes de variables en $[0,1]$ usando la cuerda de la exponencial. Todas las uniones son polinómicas.

Si una terna de distinguidas se repite, retiramos las incidencias de $S$ de esa terna en todos sus sitios. Para estimar la retirada **por fila** fijamos $r$ y revelamos solo las otras filas. Podemos restringirnos a revelaciones donde el grado de las demás es $O(H)$ y las parejas sin $r$ cuestan $O(n^{.264})$ sitios cada una, por las garantías anteriores y las parejas de $P,T$. No condicionamos en ninguna garantía que use $r$.

Sobre los sitios $2\le D\le H$ unimos dos sitios distintos si comparten al menos dos etiquetas distinguidas sin contar $r$. El grado es $\ll H^2 n^{.264}=n^{.376}$ al contar las parejas de etiquetas en el primer sitio. Todo retiro de $r$ pertenece a una arista con los dos extremos activados por $r$. Para cada sitio la media de vecinos activados es $\ll n^{-.0655}$. La probabilidad de al menos 60 de ellos es $O(n^{-60(.0655)})$ por la cuenta de subconjuntos, sumable en sitios y filas con error $o(1)$.

La suma $\Lambda$ de las probabilidades de activación de aristas es $\ll n^{-.0655} n/r$ al sumar primero en los vecinos. Para $j=\lceil \delta n/(rH)\rceil$ la probabilidad de un emparejamiento activado de tamaño $j$ es a lo sumo
$$
 \frac{\Lambda^j}{j!}\le (e_{\rm nat}\Lambda/j)^j,\qquad
 \Lambda/j\ll n^{-.0075},
$$
donde $e_{\rm nat}$ es la base de los logaritmos. Los extremos de las aristas de un emparejamiento son distintos y sus activaciones independientes. La cota es admisible para la unión sobre $r$. Los extremos de un emparejamiento maximal cubren todas las aristas y cada extremo tiene menos de 60 vecinos activos. Se retiran $O(j)$ incidencias por fila a coste en la suma de $D$ de $O(\delta n/r)$. Las condiciones se realizan juntas integrando las cotas condicionales y añadiendo el fallo de las primeras garantías. Fijamos esa realización. Las ternas exclusivas de $P,T$ ya eran únicas porque cada producto de tres módulos supera $n$.

## 4. Reparación

Después de las retiradas sea $\Delta_{rv}$ lo que falta hasta $\lfloor n/(rv)\rfloor$ con $v\in P\cup T$. La suma en $v$ es $O(\rho n/r)$ por §3, pues las intersecciones actuales suman precisamente la suma de $D$ en esa fila. En $X_v$ hay al menos $(1-A-o(1))n/v$ sitios de $D=1$ por resto chino, libres de activaciones. La demanda $\sum_r\Delta_{rv}\le\sigma n/v$ cabe holgadamente. En cada $v$ repartimos al azar uniformemente sitios exclusivos **distintos**, con los tamaños $\Delta_{rv}$ para las distintas filas, independientemente entre valores de $v$.

Para una alternativa $C$ de módulo $w\in P\cup T$ se añaden así a $Y_r\cap C$ en media $O(\rho n/(rw))$ sitios. En efecto $v=w$ no añade ninguno y para $v\ne w$ la fracción del reservorio en $C$ es $O(1/w)$ por el resto chino. Se puede imponer esa misma cota para todas las alternativas y filas. Las cuentas son sumas de hipergeométricas independientes en $v$ para cada $r,C$ fijos. Sus colas superiores obedecen a Chernoff, y $\rho n/(rw)\gg n^{.0075}$.

Completamos las parejas $r,r'$ hasta el piso poniendo ambas etiquetas en sitios de $D=0$, uno diferente por cada unidad faltante. La demanda por fila es $\le\sigma n/r$. Completamos tamaños de fila con sitios de $D=0$ de uso individual. Los tamaños prescritos son los de las distinguidas originales, $n/r+O(1)$, y la ocupación previa a este paso es $O(\rho n/r)$. Hay sitio porque la población libre es $(1-A+O(\rho))n$ y las longitudes pedidas suman $O(n\sigma)$. Ninguna reparación crea una terna.

Elegimos todas estas plazas de $D=0$ por una inyección uniforme en la población libre. Para cada $r$ le corresponden $(1+O(\rho))n/r$ plazas y cada alternativa $C$ de módulo $v$ recibe por (C3)
$$
 \left(1+\frac{Af_C}{1-A}+O(\rho)\right)\frac n{rv}
$$
de ellas simultáneamente. Basta concentración hipergeométrica con error $\delta n/(rv)$ y unión. Para recordar la cota, al extraer sin reemplazo $l$ sitios de una población con fracción $u$ marcada, el conteo $Z$ satisface $E_{\rm sort} e^{\lambda Z}\le(1-u+u e^\lambda)^l$. Para $\lambda\ge0$ se desarrolla en potencias de $e^\lambda-1$ y se usa que $j$ extracciones dadas aciertan con probabilidad $\le u^j$. Para $\lambda<0$ se aplica el caso positivo a los fallos.

Esto prueba (C2) sumando las cotas del muestreo inicial y de las correcciones exclusivas. Para (C1), los únicos añadidos con $d>0$ están en la reparación exclusiva y suman $O(\rho n/r)$ por fila. En las incidencias iniciales basta usar la segunda garantía del §3 y, para $d\le K$, su cota de tamaño multiplicada por $K$. Igualmente $r E(U1_{Y_r})\ll\rho$, pues los únicos sitios ocupados están entre los iniciales y los reparados con $D=1$. Por tanto también el análogo sin marcas de $R_S$ en D, (D8), es $O(\rho)$. Así el coste en (C1) es de orden a lo sumo $M+\delta$ incluso si $M\gg\sigma$. La divergencia en probabilidad de ambos grados $d,m$ se deduce también fila por fila, pues $\sum_{Y_r}d=\sum_{p\in P}\lfloor n/(pr)\rfloor\sim an/r$ uniformemente.

## 5. Cuántas visitas quedan en una sola fila

En relación con el corte por multiplicidad de D en esta sesión, la construcción permite una fórmula adicional. Para $s_*=\sum_{r\in S}1_{Y_r}$ se puede exigir simultáneamente, con $0\le z\le1$ y cualquier familia prefijada de cardinal polinómico de pesos $0\le f(x)\le1$,
$$
 \frac1\sigma E\big[f d\,s_* z^{s_*-1}\big]
   = E\big[f d F \exp(-(1-z)\sigma F)\big]+O(\rho).               \tag{C6}
$$
La función $g_z(k)=kz^{k-1}$ vale cero para $k=0$ y uno para $k=1$. En particular $z=0$ cuenta solo las visitas de sitios de una fila. Los pesos pueden depender de todos los datos de $P,T$.

Antes de cancelar, la esperanza de $g_z$ en un sitio es
$$
 \sum_r\pi_r(x)\prod_{r'\ne r}(1-(1-z)\pi_{r'}(x)).
$$
Cada producto es $\exp(-(1-z)\sigma F_0)+O(\delta)$ uniformemente. En efecto $\max_r \pi_r\ll n^{-.4415}$ y $\sum_r\pi_r^2\ll n^{-.3855}$. Sustituir $1-8\delta$ por uno en el exponente cuesta $O(\delta)$ por $u e^{-u/2}=O(1)$ para $u\ge0$. Así se obtiene (C6) en esperanza usando (C5) para retirar el recorte. Para la concentración se suman variables independientes por sitio, acotadas por $H\#S$, con media total $O(n\sigma)$. Chernoff tras dividir por esa cota, con desvío $\delta n\sigma$ antes de dividir, permite la unión en los pesos y una malla de paso $n^{-2}$ para $z$. El exponente de la cola es de orden al menos $\delta^2 n\sigma/(H\#S)$. La interpolación cuesta $o(\delta)$ por $|\partial_z g_z|\le(\#S)^2$ y $F\ll n^{.493}$, $E dF=O(1)$.

Finalmente $|g_z(k+1)-g_z(k)|\le1$ porque $k(1-z)z^{k-1}\le1$. Las retiradas de §3 y las reparaciones de §4 cambian el miembro izquierdo en $O(\rho)$, sumando $d$ en cada incidencia modificada. Los sitios libres no aportan. Esto prueba (C6) para las mismas filas que (C1) y (C2).

## 6. Movimientos y límite de la obstrucción

Para cada $r$, intercambiar los nombres de celda de los sitios que entran y salen de la distinguida por cualquier biyección restituye el tamaño de todas las celdas, con $\le 2(n/r+1)$ movimientos. No se controla así el reparto de las alternativas de $S$. La escala $n\sigma$ de movimientos es necesaria para algunas entradas de esta transformación, manteniendo el nombre de la distinguida. En efecto $E1_{d=1}=a+o(1)$ por el exceso pequeño. En cada $r$ se puede partir de una clase con al menos $(a-o(1))n/r$ de esos sitios, por promedio. Hasta cumplir (C1) con $K=1$ deben salir al menos $(a-o(1))n/r$ de ellos.

Si se sacrifica el coste en movimientos, se pueden exigir además intersecciones $(1+O(\delta))n/(vw)$ para todas las parejas de etiquetas distintas que incluyan una alternativa de $S$. Repartir uniformemente los complementos de las nuevas distinguidas con los tamaños prescritos, independientemente entre filas. Para una celda fija de otra etiqueta y la alternativa de $r$, el tamaño disponible de aquella en el complemento es $n/v+O(n/(rv)+1)$ por (C2) o la cuenta de distinguidas. Así la media relativa es $1+O(1/r+r/n+v/n)$ y se aplica la cota hipergeométrica. Para dos alternativas de $S$ fijar la primera, exigir el cruce previo con la segunda distinguida y luego sortear la segunda. El fallo junto con un buen cruce previo tiene la misma cota, suficiente para unir sobre todas las parejas. (C2) sigue siendo el control de una distinguida de $S$ con una alternativa de $P,T$.

**Alcance.** La construcción usa las listas que realmente nacen de las clases de $P$, sin suponer de antemano la concentración de visitas en $S$. Concluir a partir de estos datos una cota positiva para la masa baja exigiría excluir $M\to0$, pues de cualquier sucesión así sale el modelo anterior. No he probado que pueda realizarse con filas auténticas. Queda abierta la cota de (D4) y no mejora $1/e$.

**Primer contraste pendiente.** En una fila auténtica el recuento relativo de **cada** alternativa es $1+O(n^{-.0095})$. Si alguna clase $C$ alternativa tiene $f_C$ separado de cero, el extremo inferior de (C2) impide que mi construcción pase esa prueba. Habría que demostrar que tal sesgo es inevitable para cualquier colocación de la masa y del relleno, o utilizar los propios pasos $pr$. La media sobre todas las alternativas borra ese posible contraste.

## 7. Comprobaciones y fuentes

[Control finito](control.py), SHA-256 `897618a6f5220413d434db1ab511656fc43d31bb3292408247822e48f18c434f`. Además de los márgenes de exponentes, recorre las 128 activaciones de un grafo de siete sitios y las 32 configuraciones de cinco filas para el cálculo exacto previo a (C6) en trece valores de $z$. En dos ejemplos de 21 000 sitios fuera de las franjas comprueba parejas, ternas, listas auténticas, reparaciones e intercambios. En el que incluye una colisión se fuerza la terna repetida antes de exigir los techos de parejas. Los ejemplos no realizan la premisa asintótica.

Con `python3 -B -I control.py` y con `-O` se obtiene `CONTROL_OK (5, 10, 55, 655, 75, 24325, 4425) emparejamientos 208171/102400000 visitas [0, 4]`, código 0. Añadir `--self-test` omite una reparación entre dos filas y da `VIOLATION: pareja sin reparar`, código 10 en ambos modos. Sin salida de errores, con siete segundos y dos mil millones de bytes como límites por proceso.

Se reprodujeron los controles de [B-253](../../copias_filas/alcance.md) y su dictamen, los cinco de B-382 y los seis de B-384, con su optimización y falsaciones. En la reserva pasaron `git diff --check` y `python3 -B tools/check_public.py`. Leí las pruebas usadas de B-253, B-381 D y B-382 A. El resto del historial se consultó parcialmente. Sin ejecución de Lean.
