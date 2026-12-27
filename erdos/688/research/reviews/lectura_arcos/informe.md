# B-303 · Dictamen independiente de lectura_arcos

**Dictamen favorable a (1)–(19) en sus dominios.** Una sola tabla con
el mismo grado en cada punto múltiple satisface los requisitos de
[incidencias, rango y frecuencias](../../packets/arcos_cuadraticos/informe.md).
La persistencia de una pareja al desplazar la consulta sí distingue
las clases de enteros. El §6 explica por qué importa la elección de
las biyecciones y qué error es inevitable al cambiar de semilla.
El resultado deja sin cubrir una fracción límite $1-\sigma$ y
no mejora $1/e$.

Revisión independiente de IA del lote 182 en `r20/lectura_arcos`.
La idea inicial de la ficha es del orquestador. El paquete y los cinco módulos son de
`arcos_cuadraticos`. Base `6a68f3955f8f9784e8295cb3621b8ec0bd6d41f7`,
copia `41e7a42a162b402979acbdd7990e456c18432a33` con solo la reserva
añadida, catálogo 113/13/233. Revisé las prioridades, encargos y relevos
pertinentes. No encontré entradas por estos identificadores o alias en
`research/journal.md` ni en `research/attempts.tsv`.

## 1. Lectura previa de las firmas

Antes de abrir el informe del autor extraje definiciones y firmas, luego
leí los cuerpos de las pruebas locales. Conocía el encargo y los nombres
de los archivos, de modo que esta lectura no fue ciega. Mi primer
ensayo fue buscar una terna que admita dos parametrizaciones y comprobar
si la media de la señal en una recta activa se centra en cero. Me propuse
contrastar la tabla única con las leyes de B-295 y B-299 y buscar un fallo
en cada paso que las aplica aquí. El criterio de cierre fue delimitar
las afirmaciones que sobreviven e identificar el primer obstáculo para
obtener pérdida lineal en la banda del problema 688.

- `ArcParameters.lean`, líneas 24–34, 109–178. Para cuerpos $F,E$ con
  estructura de $F$-álgebra en $E$, `Regular` y `Apart` exigen independencia
  sobre $F$ de $(1,x,x^2)$ y $(1,x,y,xy)$ respectivamente.
  `Suitable` pide la primera en cada elemento de $T$ y la segunda en
  cada pareja distinta. Admite $T$ vacío. `exists_parameters` elimina
  esa vacuidad para $|F|=q\ge3$, $|E|=q^7$ al producir $|T|=q^3$.
  No hace falta suponer que $T$ se haya elegido ni que haya órbitas
  suficientes. La existencia abstracta de ambos cuerpos queda resuelta
  para los primos en `ArcModel`.
- `ArcRigidity.lean`, líneas 17–55 y 122–143. Un bloque válido es
  $(x,b,c)\in T\times E^*\times E$ y la etiqueta de $t$ es
  $c+bt(x+t)$. La inyectividad es sobre todo $F$. `pair_rigid`
  presupone el mismo parámetro y los mismos dos índices distintos.
  `triple_rigid` sí permite cambiar parámetro e índices. Con
  $2\ne0$ en $F$, idoneidad, validez y tres etiquetas distintas
  emparejadas en orden concluye igualdad de los dos bloques y de cada
  índice correspondiente. Basta fijar un orden para usarlo con conjuntos.
- `ArcCounts.lean`, líneas 16–47 y 66–191. `Site` contiene incluso
  bloques inválidos, pero `singles`, `pairs` y `triples` filtran
  `sites`, que solo contiene los válidos. `Hit` pide un índice de
  $K$ con esa etiqueta y segunda coordenada del plano igual a la primera
  multiplicada por el índice. Se cuentan sitios y etiquetas distintas,
  sin multiplicidad de testigos. Con $v=|E|$, $k=|K|$, $m=|T|$ y
  $q=|F|$ los recuentos son $m(v-1)kq$ por etiqueta y $mk(k-1)$ por
  pareja distinta. El último usa índices **ordenados**. La cota uno
  para cada terna distinta requiere característica impar. No garantiza
  que una terna dada se realice. En bloques válidos cada origen tiene
  grado $k$ y el resto grado a lo sumo uno. Si $T$ no es vacío y
  $k\ge3$, tres índices de un mismo bloque dan una terna realizada.
- `ArcModel.lean`, líneas 17–103. La pérdida se suma en naturales con
  resta truncada. En $B_0=mv(v-1)$ bloques hay $B_0q^2$ sitios, pérdida
  $B_0(k-1)_+$ y $q$ veces esa pérdida es a lo sumo el tamaño de la tabla.
  Para $k=0,1$ la pérdida es cero, y para $k=2$ aún no hay ternas.
  `Laws` enumera las condiciones sobre una tabla sin sitios añadidos.
  Tomada aisladamente no declara los tamaños de los cuerpos. Incluso
  el parámetro formal $q=0$ sirve con $T=\varnothing$, $k=|K|$.
  Para cada primo $q\ge3$, `finite_table` usa $F=\mathbb Z/q$ y $E$ de $q^7$
  elementos y da $\exists T\,\forall K$. `finite_table_size` permite
  prescribir cualquier $k\le q$. Cambiar $K$ cambia las incidencias,
  aunque permanezcan los bloques y sitios.
- `ArcLine.lean`, líneas 17–74. En una recta activa $t\in K$ de un
  bloque válido la señal racional es $(k-1)1_{x=0}-s$. Como la
  etiqueta acierta, convertir la resta natural conserva el valor de
  la diferencia. El promedio de los productos para $(x,d)\in F^2$, **incluido $d=0$**, es el cuadrado
  de la media $r=(k-1)/q-s$ por la biyección $(x,d)\mapsto(x,x+d)$.
  En `equal_weight_correlation` se exige $P\ne0$ racional con
  $P(k-1)=q(v-1)$ y se pone $s=v/P$. Con $k=1$ la igualdad es imposible
  y con $k=0$ falta $t$. Para $2\le k\le q$ hay un único $P$, positivo.
  Así $r=-1/P$ y el resultado es $1/P^2$. No se afirma que $P$ sea
  primo ni entero, ni se suministra aquí una consulta aleatoria,
  una matriz o un traslado en un intervalo.

## 2. Contraste con el [informe de B-303](../../packets/arcos_cuadraticos/informe.md)

Las cinco fuentes locales formalizan la selección, la rigidez, las
incidencias, los grados, el exceso y la identidad de desplazamiento uniforme en una recta. La
selección de las filas y semillas, el rango, la estimación del segundo
momento, los límites y los movimientos se justifican por escrito.

| Fórmulas | Dictamen y restricciones |
|---|---|
| (1) | Válida la selección voraz. Se excluye también cada parámetro antiguo. |
| (2), (3) | Etiquetas inyectivas, pendientes del cuerpo base y escala no nula. |
| (4) | Cuenta exacta para toda pareja de etiquetas distintas. |
| (5) | Recupera los tres índices, aun si cambian los índices de partida. Es esencial la característica impar. |
| (6) | Exceso exacto antes del relleno. La igualdad puntual con el grado máximo se deduce de los grados. |
| (7), (8) | Válidas con techo en $n$, $P_0$ racional y $k/q\to\sigma\in(0,1)$, sin tasa prescrita. |
| (9), (10) | Una permutación por lote antes de trasladar. Restos fijos comunes a todas las consultas. |
| (11), (12) | La identidad sobre la gráfica permite decidir cada acierto. El rango dos en $Q$ usa $\alpha\ne0$. |
| (13) | Válido para el segundo momento escrito, con error absoluto por fila y etiqueta. El rango bajo es el de $F$ con todas sus columnas. |
| (14) | Media y varianza correctas. En Lean se promedian todos los desplazamientos de la recta. |
| (15), (16) | Para $\Delta\ne0$. Se separa la diagonal mediante la convención $R_U(0)=0$. |
| (17) | La supresión da el máximo sobre la lista retenida. Basta para todas las fibras. |
| (18) | Error relativo por componente, en **cada** consulta de la ley principal y con cualquier elección de las biyecciones. |
| (19) | Existen biyecciones simultáneas. Se exige posición final distinta, común a las filas, y ambas semillas admisibles. |

## 3. Reconstrucción del núcleo y de la escala

### (1)–(5). Intentos de repetir una terna

Sea $q$ primo impar, $F=\mathbb F_q$, $E=\mathbb F_{q^7}$,
$v_0=q^7$ y $3\le k=|K|\le q$. De cada ecuación no trivial de grado
a lo sumo dos quedan como mucho dos raíces. Para un parámetro regular
$\theta$, (1) es lineal en $\xi$ y no idénticamente nula. Si su
coeficiente $a\theta+c$ desaparece, la independencia de $1,\theta$
fuerza $a=c=0$ y el término independiente no puede desaparecer también.
El caso $\theta-\xi=0$ descarta repetir el parámetro. Incluso al elegir
el último de los $q^3$ queda una holgura de al menos
$q^7-2q^3-(q^3-1)q^4=q^3(q-2)>0$.

En el bloque $(\theta,b,c)$ pongo $f(t)=t^2+\theta t$. La resta en
(2) da (3). Si $a\ne t$, la independencia de $1,\theta$ descarta
$\theta+t+a=0$. Dos rectas de pendientes distintas solo se cortan
en el origen. Una etiqueta $i$ deja libres $\theta,b,t,x$ y fuerza
$c=i-bf(t)$ e $y=tx$. Para $i\ne j$ fijo $\theta$ y asigno los
índices **en orden** $a,t$ a $i,j$. La escala es
$(j-i)/(f(t)-f(a))\ne0$ y después se recupera $c$. La inyectividad
impide duplicados incluso al invertir los dos índices, y así resultan
$q^3(v_0-1)kq$ sitios individuales y $\lambda=q^3 k(k-1)$ por pareja.

Para tres etiquetas ordenadas uso los índices $a,b_1,c_1$ en el primer
bloque y $d,e,f$ en el segundo. Pongo $A=c_1+a$, $B'=b_1+a$,
$C=f+d$, $D=e+d$, $r=(c_1-a)(e-d)$, $s'=(f-d)(b_1-a)$.
Restar la primera etiqueta de las otras dos y dividir las diferencias
cancela traslación y escala. Al multiplicar en cruz recupero (5),
$r(\theta+A)(\xi+D)=s'(\xi+C)(\theta+B')$. Si
$\theta\ne\xi$, los coeficientes de $\theta\xi$ y de $\theta$ en la
diferencia de productos son $r-s'$ y $rD-s'C$, imposibles de anular a
la vez por $r\ne0$ y $C\ne D$. Si $\theta=\xi$, la independencia
cuadrática da $r=s'$ e identidad de los polinomios mónicos
$(X+A)(X+D)=(X+C)(X+B')$. Al evaluar en $-D$ resulta $B'=D$ y
entonces $A=C$. Poniendo $\delta=d-a$, sale
$e=b_1-\delta$, $f=c_1-\delta$. Así $r-s'=2\delta(b_1-c_1)$
fuerza $\delta=0$. Se han recuperado los tres índices. (4) con el
parámetro y los índices fijos determina el bloque y el origen.

Dos falsaciones concretas delimitan la rigidez.

* Si se tolerasen $\theta,\theta+2u$ con $u\in F^*$, la identidad
  $f_\theta(t+u)=f_{\theta+2u}(t)+f_\theta(u)$ repetiría la lista al
  ajustar $c$ y usar $K=F$. Ambas entradas podrían ser regulares por
  separado. Es la mutación del [programa de autor](../../packets/arcos_cuadraticos/verificar.py).
* En característica dos, incluso para un solo parámetro regular, el
  mismo cambio conserva $\theta$. Sobre $F=\mathbb F_4$ con $K=F$ y
  cualquier extensión de grado siete se obtienen dos bloques distintos
  de escala uno y traslaciones $0,f_\theta(u)\ne0$ con las mismas
  cuatro etiquetas en sus orígenes. Así la selección de parámetros por
  sí sola no implica la rigidez en esa característica.

### (6)–(8). Qué se normaliza

Sean $D$ el grado de un sitio y $W=\sum(D-1)_+$. En los
$n_0=B_0q^2$ sitios previos al ajuste hay $B_0=q^3v_0(v_0-1)$
orígenes de grado $k$ y $B_0k(q-1)$ sitios de grado uno. Se cumple
$$
 \sum D(D-1)=v_0(v_0-1)\lambda=k W,\qquad
 W=B_0(k-1),\qquad \frac W{n_0}=\frac{k-1}{q^2}\le\frac1q .
$$
En la suma aparecen parejas ordenadas. Con parejas sin ordenar el
lado derecho es $kW/2$. Es igualdad en la cota procedente de $D\le k$.
En [campoTernas](../../../concentracion/ronda8/campoTernas.md), §§1–2,
faltaban las parejas del mismo primer parámetro y se restauraban con
sitios dobles. El [§7 de B-295](../../packets/rango_producto/corregido.md)
y [B-299](../../packets/mezcla_planos/informe.md) aún admitían dobles
en niveles desde el tercero. Aquí no quedan dobles si $k\ge3$.

Escribiendo $P_0=q(v_0-1)/(k-1)$, la cuenta por etiqueta es $\lambda P_0$.
Además
$$
 \lambda P_0^2=q^{19}(1-q^{-7})^2\frac{k}{k-1},\qquad
 \frac{n_0}{\lambda P_0^2}=\frac{v_0(k-1)}{k(v_0-1)}\le1 .
$$
Añado $n-n_0$ sitios vacíos con $n=\lceil\lambda P_0^2\rceil$.
Defino $\rho=\lambda P_0^2/n$, de modo que $1-1/n<\rho\le1$.
Se preservan las cuentas, con medias
$\rho/P_0$ y $\rho/P_0^2$. No se debe sustituir la segunda por el
cuadrado de la primera. En adelante $q\to\infty$ con $k/q\to\sigma$
en $(0,1)$. Entonces $n=q^{19}(1+O(1/q))$, $P_0\sim q^7/\sigma$,
$s=v_0/P_0\to\sigma$ y $0{,}368<7/19<0{,}369$. Es un único tamaño
efectivo, sin denominadores primos distintos.

Sea $\mathbb E$ la media uniforme sobre los $n$ sitios, $I_i$ el
indicador de acierto y $A=(D-1)1_{D\le3\sqrt{n^{0{,}369}}}$.
Como $q=o(n^{0{,}369/2})$, $A=D-1$ en los aciertos. En los huecos
$A=-1$ y la resta natural del módulo daría cero. El indicador de
acierto anula esa diferencia en $T$. Condicionado al acierto de $i$,
$A=(k-1)1_{x=0}$ en su recta uniforme. Por ello
$$
 H_i=P_0\mathbb E I_i1_{D\ge2}=\rho/q,\qquad
 C_i=P_0\mathbb E I_i(A-s)^2=\rho\left(\frac{(k-1)^2(q-1)}{q^2}+P_0^{-2}\right).
$$
Al expandir se recupera (8). En particular $H_i C_i\to\sigma^2$,
$h=\mathbb E D1_{D\ge2}=s H_i=k B_0/n$, $w=W/n=(1-1/k)h$,
$C=\mathbb E D(A-s)^2=s C_i\sim\sigma^3 q$ y
$Ch\to\sigma^4$. El número de huecos es $n-B_0(1+k(q-1))$.
Su proporción $1-\rho s+w$ confirma que $w\to0$ es aquí compatible
con una fracción positiva de huecos.

## 4. La consulta y el segundo momento en todas las filas

### (9)–(12). El mismo resto para todas las consultas

Hay $q^5$ lotes iniciales, uno por $(\theta,x,y)$. Cada uno contiene
$v_0(v_0-1)$ pares $(b,c)$, cantidad que cabe en
$G=\lfloor n/q^5\rfloor$. Exactamente $n-q^5G$ lotes reciben tamaño
$G+1$ y los demás tamaño $G$. El giro por $g=0,\ldots,G-1$ seguido
de $\pi$ deja fuera como mucho la imagen del índice $j-1$ en el lote
largo. Con $\theta$ fijo las cuentas de activaciones son $k(v_0-1)$
y $k(k-1)$ por etiqueta y pareja. Esta cuenta **precede** al acierto.

Tomo $H=\lfloor n^{0{,}48}\rfloor$, $N=H^4\sim q^{36{,}48}$.
Para los $G$ grupos de filas, $N_g$ es un piso o un techo de $N/G$.
Con $M=\lceil N/(Gq^{14})\rceil\sim q^{8{,}48}$ resulta
$$
 (M-1)q^{14}\le N_g\le Mq^{14}.
$$
Se permiten una capa final incompleta y también su ausencia total.

Las $q^9$ raíces de $X^{q^9}-X$ en un cuerpo de descomposición son
distintas por la derivada. Forman $L$ porque el Frobenius iterado
conserva sumas, productos e inversas de no nulos.
La inyección $\iota$ es solo lineal en dimensión siete hacia nueve.
No hace falta ni es posible una inclusión de cuerpos sobre $F$, pues
siete no divide nueve. Si $\ell$ es lineal no nula, multiplicar por
un escalar no nulo de $L$ es una biyección, así que el emparejamiento
$\ell(ux)$ es no degenerado. Para $\dim U=5$, $W_0=U^\perp$ tiene
dimensión cuatro y $Q=(Y,Z)\in L\times U^*$ tiene catorce coordenadas.
Uso $\pi_U(z)(u)=\ell(uz)$ y $(v',u')(Q)=\ell(v'Y)+Z(u')$.

Elijo una lista común $\mathcal X$ de $M$ valores distintos de $X$
en $L$, como se prueba en (17). Dentro de cada grupo tomo por orden
las capas de $Q$ para esos $X$ hasta completar $N_g$. En (10), fijado
el resto $(g,Q-\mathcal B_{\iota(i)}X)$, un $X$
fija $Q$. Cada fibra tiene como mucho $M$ filas y para dos filas
distintas de la misma fibra $\Delta=X'-X\ne0$. Se recupera
$\iota(i)=(Y'-Y)/\Delta$, de modo que no comparten otro resto. Los
$Gq^{14}\sim q^{28}$ restos posibles por etiqueta caben en $P_0^4$
eventualmente porque $P_0^4/q^{28}\to\sigma^{-4}>1$.

Para un bloque de llegada, $B_1=\iota(b)$ y $a=\iota(b\theta)$ son
independientes sobre $F$ por inyectividad. En particular
$R=a/B_1\notin F$ y $d_*=B_1^q(R^q-R)\ne0$. Como
$\mathcal B_c X=(cX,\pi_U(c^q X))$, el coeficiente de
$(v',u')\mathcal B_c$ respecto a $\ell$ vale $v'c+u'c^q$.
Tomo $\alpha\in U\setminus\{0\}$, $\tau\in U$.
Para $\beta=B_1^{q-1}$, $m_1=(-\alpha\beta,\alpha)$ y
$m_2=(\alpha d_*/B_1-\tau\beta,\tau)$ obtengo
$$
\begin{array}{c|cc}
     & B_1 & a\\ \hline
 m_1 & 0 & \alpha d_*\\
 m_2 & \alpha d_* & d_*(\tau+R\alpha).
\end{array}
$$
La restricción a $\mathcal B_{B_1}$ y $m_1\ne0$ certifican rango dos
en $Q$, incluso si $\tau$ es múltiplo de $\alpha$. Para $a_0=\iota(c)$
se tiene $\iota(i_B(t))=a_0+ta+t^2 B_1$. Pongo $Q'=Q-\mathcal B_{a_0}X$.
La traslación de (11) es $(m_1Q'+m_2\mathcal B_a X,m_2Q')$.
Sustituir $Q=\mathcal B_{\iota(i_B(t))}X$ da
$L_1=\ell(d_*[\tau+(R+t)\alpha]X)$ y $L_2=tL_1$, como en (12).
Para un resto cualquiera, al expandir se obtiene
$$
 L_2-tL_1=(m_2-tm_1)(Q-\mathcal B_{\iota(i_B(t))}X).
$$
Este es el mecanismo de decisión de [B-299, §3](../../packets/mezcla_planos/informe.md),
también desarrollado en [su revisión, §1.2](../lectura_mezcla/informe.md).
Conocida la consulta y el grupo se decide incluso la inactividad.
La traslación depende del bloque de llegada, pero dentro de él no depende
del punto. Compone con (9) una permutación de toda la tabla aunque
pueda cambiar de lote. El hueco añadido queda fijo en esta segunda fase.

### (13)–(16). Independencia después de condicionar

Uso $F_\omega(z)$ para el vector con unos en las coordenadas
$(i,\xi_i(z))$ de los aciertos de la fila $z$ y ceros fuera. Escribo
$T_\omega(z)=(A-s)F_\omega(z)$. La matriz $\Sigma_i$ es la esperanza
del Gram de las filas del bloque de etiqueta $i$ de $T_\omega$. En
la ley principal $j,\alpha,\tau$ son independientes y uniformes sobre
los $n$ sitios, $U\setminus\{0\}$ y $U$, respectivamente. Por permutación
para cada semilla, la diagonal de $\Sigma_i$ es $C_i/P_0$. Con restos
diferentes las coordenadas del producto interior son disjuntas.
Con el mismo resto, dos filas usan el mismo grupo, el mismo bloque y
el mismo punto antes de (11). La primera acierta con probabilidad
$\rho/P_0$. Dado el acierto, **para cada semilla** los $q^3(v_0-1)k$
bloques que activan $i$ son equiprobables y los $q$ puntos de la recta
también. Así, condicionar por ese bloque y por el primer acierto no
sesga la semilla. La segunda posición sigue en la recta por (12).

Pongo $f(x)=(k-1)1_{x=0}-s$. En esa recta
$\mu=(k-1)/q-s=-1/P_0$ y $V=(k-1)^2(q-1)/q^2\le q$.
Un chequeo que distingue los desplazamientos consiste en expandir
$$
 \frac1q\sum_x f(x)f(x+d)=
 \begin{cases}
  \mu^2+V&d=0,\\
  \mu^2-V/(q-1)&d\ne0 .
 \end{cases}
$$
Omitir $d=0$ destruiría la identidad de media uniforme de `ArcLine`.
El desplazamiento de (12) en la fibra es
$\ell(\tau w_0+\alpha(z_0+t w_0))$ con $w_0=\Delta d_*$ y $z_0=Rw_0$.
Al promediar el producto queda $\mu^2+\gamma V$.

| Caso | Valor de $\gamma$ | Justificación |
|---|---|---|
| $w_0\notin W_0$ | $0$ | $\tau$ da la uniforme incluso fijando $\alpha$. |
| $w_0\in W_0$, $z_0\notin W_0$ | $-1/(q^5-1)$ | La forma en $\alpha$ era uniforme y se retira una preimagen de cero. |
| $w_0,z_0\in W_0$ | $1$ | El desplazamiento es cero para toda semilla. |

La dependencia de $t$ desaparece en los tres casos. Cada $\theta,b,t$
fija un solo $c$ de traslación del bloque. Promedio $|\gamma|V$ en
los bloques después de promediar el producto en la semilla y el punto.
El resultado se acota por (15), con el factor
$q/(q^3(v_0-1))$ porque $V\le q$ y los $k$ índices se cancelan.
El segundo indicador también cobra el caso doble, lo que es admisible
en una cota superior. El factor $\rho/P_0$ del acierto inicial da (16).
En (15) la suma rige para $\Delta\ne0$, y la convención en cero evita
cobrar de nuevo la diagonal.

### (17) y cierre de (13). Una elección simultánea

Para $\Delta\ne0$, $w_0,z_0$ son independientes sobre $F$, aunque
deterministas al fijar $\theta,b,\Delta$. Para un $W_0$ uniforme de
dimensión cuatro cuento primero un vector no nulo en él y luego uno
fuera de su recta. Por cambio de bases las probabilidades del primer
vector y de los dos son, respectivamente,
$$
 p_1=\frac{q^4-1}{q^9-1},\qquad
 p_2=p_1\,\frac{q^4-q}{q^9-q}.
$$
Para $S=\sum_\Delta R_U(\Delta)$ da exactamente
$\mathbf E S=q(q^9-1)(p_2+p_1/(q^5-1))=O(1)$. Fijo $W_0$ con
$S$ a lo sumo esa media y tomo $U=W_0^\perp$. El mismo mayorante
funciona para todas las etiquetas porque $a,B_1$ dependen solo de
$\theta,b$.

Se cumple $2M\le q^9$ eventualmente. Una muestra uniforme de $2M$
elementos distintos tiene coste total dirigido de esperanza
$$
       \frac{2M(2M-1)}{q^9-1} S .
$$
También se alcanza esa media sobre las dilataciones por $L^*$ de
**cualquier** lista fija de ese tamaño, pues cada diferencia no nula
recorre todo $L^*$. Elijo una muestra de coste no superior a la media.
Si $c_{(M)}$ es el coste individual de orden $M$ en orden creciente,
al menos $M+1$ puntos cuestan $c_{(M)}$ o más. Retengo los $M$ más
baratos. La no negatividad implica que su coste final máximo no excede
$$
 c_{(M)}\le
 \frac{2M(2M-1)}{(M+1)(q^9-1)}S=O(q^{-0{,}52}).
$$
A diferencia de la versión con hiperplanos de B-299, esto controla
solo centros $X$ de la lista. Son todos los que aparecen en una fila.
En una fibra hay a lo sumo una fila por $X'$ y la capa final puede
eliminar alguna. De (16) la suma absoluta fuera de diagonal es a lo sumo
$$
 \frac{\rho}{P_0}\left(\frac{M-1}{P_0^2}+O(q^{-0{,}52})\right)
 \ll q^{-0{,}52}/P_0
$$
porque $M/P_0^2=O(q^{-5{,}52})$. Queda (13) con los mismos $U$ y
$\mathcal X$ para todas las etiquetas, grupos y filas. Las biyecciones
siguen libres.

**Precisión sobre «covarianza».** (13) define un segundo momento
sin sustraer el producto de las medias. Para cada fila la media del
vector de la etiqueta $i$ es $-\rho/P_0^2$ en la coordenada de su
resto y cero en las demás. Si se quisiera la covarianza centrada habría
que restar $\rho^2/P_0^4$ en cada par de filas de igual resto, incluida
la diagonal. La diagonal centrada cambiaría. El coste absoluto de esta
corrección por fila y etiqueta es a lo sumo $M\rho^2/P_0^4$, absorbido
por la cota. Conservo la definición exacta de (13).

## 5. Frecuencias y rango

### (18). Estimación relativa en cada consulta

Una capa entera de $Q$ da exactamente $q^{12}$ filas por punto del
plano debido al rango dos, cualquiera que sea $X$. Incluso una capa
parcial aporta entre cero y $q^{12}$ a ese punto. Por tanto el número
de filas de un grupo que lo alcanza está entre $(M-1)q^{12}$ y
$Mq^{12}$. Dividiendo por $N_g$ se obtiene
$q^{-2}(1+O(1/M))$, que implica el error relativo $O(q^2/M)$ usado
en el informe. Esta mejora elemental es la del
[§2.3 del dictamen de B-299](../lectura_mezcla/informe.md).

Para cada activación de la etiqueta, las cuatro sumas en el plano,
antes de multiplicar las dos últimas por $P_0$, son
$$
          q,\quad q-1,\quad 1,\quad (k-1-s)^2+(q-1)s^2.
$$
Para la pareja es uno. Si se adjudica a cada punto peso
$(q^5/n)q^{-2}=q^3/n$, las $k(v_0-1)$ activaciones individuales y
$k(k-1)$ conjuntas de cada lote dan exactamente las referencias de
(18). Por ejemplo el peso múltiple es $H_i/P_0=\rho/(qP_0)$,
y el simple $(\rho-H_i)/P_0$. La referencia de pareja es
$q^3 k(k-1)/n=\rho/P_0^2$. No se presupone que los aciertos sean
independientes.

Cambiar $q^5/n$ por $N_g/N$ cuesta $O(1/G+G/N)=O(q^{-14})$
relativo. Omitir un bloque entero cuesta a lo sumo la fracción
$1/(k(v_0-1))=O(q^{-8})$ en las cuatro cantidades individuales
y $1/(k(k-1))=O(q^{-2})$ en la pareja. Solo ocurre en lotes
largos y el omitido puede ser un hueco. Todos los sumandos son no
negativos. La cota de capa del autor es $O(q^2/M)=O(q^{-6{,}48})$.
Se recupera así el error relativo $O(q^{-6{,}48})$ individual y
$O(q^{-6{,}48}+q^{-2}1_{q^5\nmid n})$ en la pareja. Si
$q^5\mid n$ desaparece el término de omisión. En esta última situación
hay ejemplos arbitrariamente grandes, como $k=(q+1)/2$ y $q\ge5$
primo. Entonces $k-1\mid q^7-1$. El control no exige divisibilidad en
general. Admitir $\alpha=\tau=0$ daría traslación nula, y en los lotes
$(\theta,0,0)$ todas las filas de cada grupo activo acertarían la
pareja, en lugar de una fracción próxima a $q^{-2}$.

### Límites de la conclusión matricial

Cada columna de $F$ con etiqueta $i$ es función del resto de $i$.
Aunque varíe la consulta se mantiene el espacio de dimensión a lo
sumo $Gq^{14}$. Para $r_0=v_0Gq^{14}=O(q^{35})$ y
$V_n=n^{0{,}0535}/(\log n)^{5/2}$ se obtiene
$$
 \operatorname{rank}F\le r_0,\qquad
 \frac{r_0 V_n}N\ll q^{-0{,}4635}(\log n)^{-5/2},\qquad
 C=O(q)=o(V_n).
$$
En efecto $19\cdot0{,}0535=1{,}0165$ y
$35+1{,}0165-36{,}48=-0{,}4635$. Aquí el margen $0{,}0165$
frente a $q$ absorbe el logaritmo en $V_n$. Sumando las cotas
absolutas de (13) se paga $O(s q^{-0{,}52})$ por fila. La matriz
simétrica del error tiene norma de operador a lo sumo ese máximo
por filas. Así se recupera (9) de B-295, sin postular signos en la
ley principal.

En particular, $T$ tiene rango $N$ eventualmente. Su segundo momento
tiene autovalor mínimo al menos $C-O(q^{-0{,}52})>0$ y es el Gram de
filas tras ponderar columnas por la raíz de la probabilidad de consulta.
Hay otra distinción de rango que se puede comprobar en este modelo.
Para la matriz de simples $b=1_{D=1}F$ la ley de grados da
$T=(k-1-s)F-(k-1)b$. Por tanto $\operatorname{rank} b\ge N-r_0$
aunque $\|F-b\|^2=h\to0$. La norma euclídea puntual máxima de $F$ es
$\sqrt k$ y excede la de radio uno del criterio (5) de B-295.

Para contrastar el alcance de la ficha comprobé además los datos de
entrada de la ley de aproximación de [B-299, (21)](../../packets/mezcla_planos/alcance.md).
Se trata de una consecuencia escrita de los antecedentes, separada de
los enunciados del autor. Se promedia en filas y
consultas y se suma en coordenadas. Se tiene
$\|F\|^2=\rho s$, $\|F-b\|^2=h$ y
$\mathbb E D^2=\rho s+\rho v_0(v_0-1)/P_0^2=O(1)$.
Para todo proyector ortogonal $\Pi$ de rango $r$, (13) y la traza
dan $\|\Pi T\|^2=(C+O(q^{-0{,}52}))r/N$.

* En [B-295, §4](../../packets/rango_producto/corregido.md) se proyecta
  primero en la imagen de $F$, con $Cr_0/N=o(1)$, luego
  $\langle T,F\rangle=o(1)$. Un candidato $J$ de radio uno da
  $|\langle T+s b,J\rangle|\ll\sqrt{h\mathbb E D^2}$ por Cauchy sobre
  los múltiples. Para $\operatorname{rank}J\le m$ y $\delta=m/N$, la
  proyección sobre la **suma** de las imágenes de $J,F$ fija $F-J$ y
  cuesta a lo sumo $s^3+C\delta+o(1)$ en la energía de $T+sF$.
  El producto con $F-J$ vale $s^2+o(1)$. Se divide por la raíz de
  esa cota, separada de cero, antes de cambiar $\|F-J\|$ por
  $\|b-J\|+o(1)$. Se recupera el límite inferior de (6).
* Para el §5 de la misma fuente, por consulta $F-b$ tiene a lo
  sumo $q$ unos por fila y $M$ por columna. Su norma de operador al
  cuadrado es $\le qM=O(n^{0{,}817})$, y hay $n(q^5-1)q^5$ consultas.
  (18) da la uniformidad de los simples en (15) incluso por etiqueta,
  pues la suma de las diferencias absolutas respecto a $1/P_0$
  es $O(q^{-6{,}48})+s(1-\rho)+h=o(1)$. La energía media de $F-b$
  es $h$ exactamente. Para $\delta>n^{-0{,}058}$ queda
  $m-r_0\gg n^{1{,}862}$, así que se aplican los límites gaussianos
  de aquel §5 con una sola matriz para todas las consultas. Para el
  resto, $\delta=o(h)$ y basta la nula. Queda el límite superior de (6).

Así para el ínfimo $\mathcal E(m)$ de los errores cuadráticos se tiene
$$
 \frac{s^4}{s^3+C\delta}-o(1)\le\mathcal E(m)
             \le\frac{sh}{s\delta+h}+o(1).
$$
Con $Ch=s^4+o(1)$ ambas expresiones coinciden hasta $o(1)$ uniforme,
pues los argumentos $\delta C/s^3$ y $s\delta/h$ guardan razón
$1+o(1)$ si $\delta>0$ y ambos son cero si $\delta=0$.
El error cuadrático mínimo de radio uno y rango a lo sumo $m$ tiene
por tanto término principal
$$
       \frac{s h}{s\delta+h}=\frac{s H_i}{\delta+H_i}.
$$
En $\delta/H_i\to1$ da $\sigma/2$, como en
[(20R) del dictamen de B-295](../lectura_matriz/informe.md).
La escala de la etiqueta es $H_i$, la agregada es $h=sH_i$.
No he transferido la conclusión a clases libres de enteros.

## 6. (19). Una sola posición final para todas las filas

Fijo una pareja $e$. Sea $S_e(j,\eta)$ el conjunto de sus filas de
acierto con posición $j$ y semilla $\eta=(\alpha,\tau)$.
En un lote de tamaño $m$ su conjunto de índices
activos tras invertir una biyección uniforme es un subconjunto uniforme
de cardinal $a=k(k-1)$. La probabilidad de contener $r$ índices
distintos es cero si $r>a$, y en otro caso es
$\prod_{i=0}^{r-1}(a-i)/(m-i)\le(a/m)^r$. Las biyecciones de distintos
lotes se eligen independientemente. No se requiere independencia entre
parejas del mismo lote.

* En lotes distintos, seis grupos comunes exigen seis índices distintos
  en cada lote, pues $G\le m$. La unión sobre la pareja, las dos
  posiciones y los grupos cuesta como máximo
  $\binom{v_0}2 n(n-1)\binom G6(a/G)^{12}=O(q^{-8})$.
* En un mismo lote, basta la diferencia $d\ne0$ de índices. Diez
  grupos comunes dan diez aristas **dirigidas** de orígenes distintos
  $z\mapsto z+d$. Una arista solo comparte extremos con la de origen
  $z-d$ y la de origen $z+d$, que incluso pueden coincidir si
  $2d=0$. Al retirar a lo sumo tres cada vez quedan cuatro aristas
  elegibles con ocho extremos distintos. El coste total está acotado
  por $\binom{v_0}2 q^5 G\binom{G+1}4(a/G)^8=O(q^{-7})$.
  Pagar por las dos posiciones separadamente en este caso perdería
  el ahorro.

Así pueden fijarse simultáneamente las biyecciones con a lo sumo nueve
grupos comunes. Hay al menos $a-1\asymp q^2$ grupos activos inicialmente
y en cada uno el acierto doble significa llegar al origen, con
$\asymp N/(Gq^2)$ filas uniformemente en la semilla. En cada grupo
común la intersección se acota por esos aciertos iniciales, de modo que
para cualesquiera $j\ne j'$ y semillas permitidas se cumple
$$
 \frac{|S_e(j,\eta)\cap S_e(j',\eta')|}{|S_e(j,\eta)|}
       \ll q^{-2}.
$$
La elección de biyecciones no cambia
(13) ni (18). La prueba de [B-299, §6.3](../../packets/mezcla_planos/informe.md)
usa este argumento para el cambio de semilla. La mejora allí para
semillas iguales no se presupone.

### Dos intentos de reforzar (19)

Son comprobaciones adicionales del revisor sobre los cuantificadores,
separadas del dictamen de las fórmulas del autor.

1. **Con permutaciones arbitrarias la cota puede fallar.** Tomo
   $k=(q+1)/2$ para $q\ge5$, sin omisiones, y dos lotes de igual
   parámetro $\theta$ y coordenadas opuestas $p,-p$ con $p\ne0$.
   Los ordeno con los mismos $(b,c)$ y huecos en los mismos índices,
   con biyecciones idénticas en esas numeraciones. Elijo $j,j'$ de
   igual índice en los dos lotes y semillas $\eta,-\eta$ de la ley
   principal. En cada grupo las posiciones previas son opuestas en
   un mismo bloque, o ambas son huecos. Por (11) las traslaciones
   también son opuestas. Los aciertos del origen coinciden exactamente
   en todas las filas, y el cociente de (19) vale uno.
2. **Con cambio de semilla el orden $q^{-2}$ es necesario.** Dadas
   cualesquiera biyecciones, fijo un grupo $g$ y un bloque que activa
   $e$. Tomo como $j,j'$ las preimágenes por (9) en ese grupo de dos
   puntos opuestos distintos del bloque. Con semillas $\eta,-\eta$ se
   conservan todos los aciertos iniciales de la pareja en ese grupo,
   de nuevo por linealidad. Hay $\gg N/(Gq^2)$ tales filas entre
   $O(aN/(Gq^2))$ iniciales por (18). Para ese par de consultas la
   fracción es $\gg q^{-2}$. La conclusión no exige que las demás
   filas conserven sus aciertos. Si se permitiese además escoger
   $j'$ por fila, cada fila inicialmente acertada tendría, ya a
   semilla fija, $\lambda-1$ destinos adicionales por permutación.

### Contraste con la banda real y relevo

En los enteros fijo una clase por primo de
$(n^{0{,}368},n^{0{,}369}]$. Con $H$ como arriba y
$Y=\lfloor n^{0{,}46}\rfloor$, $0\le x_i<H$, $|y_i|\le Y$,
se tiene $|x\cdot y|\le4HY$. Para dos primos distintos $p,p'$,
$j$ entre $1+4HY$ y $n-4HY-n^{2\cdot0{,}369}$ garantiza que
$j+x\cdot y$ y $j+pp'+x\cdot y$ están ambos en $[1,n]$.
La longitud es $n-o(n)$. El paso conserva las dos clases para cada
fila. No hace falta suponer que la consulta inicial tenga aciertos
para toda semilla. Con $y=0$ el resto chino da en ese interior un $j$
con ambos aciertos, pues $pp'=o(n)$. El cociente es entonces uno.
Este paso exacto concuerda con [B-299, (26)](../../packets/mezcla_planos/informe.md)
y con el uso de progresiones en [B-298](../../packets/fases_por_pareja/alcance.md).

**Primer obstáculo.** La cuenta de parejas ya está saturada en (6)
con $w\to0$, a la vez que se cumplen las pruebas de rango y las
frecuencias. Una prueba que retenga solo esas cantidades pierde la
persistencia común. Aun excluyendo esta tabla por (19), falta acotar
el exceso real desde abajo uniformemente. Si se obtuviera
$w\ge\epsilon>0$ en esa banda para todas las clases y $n$ grande, el
corte $\exp(-1-\epsilon/2)<1/e$ la incluiría. Por la suma recíproca
de primos y el error de extremos $O(\pi(n))=o(n)$, la capacidad sería
$(1+\epsilon/2+o(1))n$ antes de pagar el exceso, insuficiente para
cubrir. Esa hipótesis no se ha establecido. Las dos preguntas del
problema 688 continúan abiertas.

Propongo al orquestador conservar la pareja al dar el primer paso
y medir, antes de promediar en $j$, las colisiones de historias que
cambian de pareja en la llegada. En B-304
la posición siguiente se sortea en la progresión completa. En B-305
los multiplicadores se fijan en común antes de ver el estado inicial.
El contraste con (19) distingue el primer paso, pero no acota el
número de reencuentros. No he asumido resultados de esas fichas.

## 7. Comprobaciones y fuentes exactas

Linux x86_64, Python 3.12.14 y Git 2.56.1, sin remoto. Consulté
`AGENTS.md`, `autoresearch.md`, el procedimiento, el estado, el
obstáculo y la ficha con clave
`0ba964faa83c231d752891c0b5e1cf1089538c8284574f30c13d6348dce1a680`.
Se cotejaron las siete fuentes de la ficha y las siete evidencias del
productor. Leí las cinco fuentes Lean locales con sus pruebas, el
informe y el programa de B-303 y los documentos citados en la ficha,
incluidos la edición corregida de B-295, su dictamen y B-299.
La lectura del [dictamen de B-299](../lectura_mezcla/informe.md) se
centró en §§1–4. En B-298 usé el alcance y el comienzo del informe
para las convenciones del paso. El catálogo ajeno a la ficha, los
relevos, el diario, los intentos y los programas anteriores se
consultaron parcialmente. No se reauditaron las cotas espectrales
para los enteros, Mathlib ni los anexos previos.

La revisión es de enunciados, argumentos y controles. No ejecuté
Lean. Los datos sobre compilación y axiomas del §7 del autor no
constituyen una ejecución independiente de mi parte. La compuerta
serial del proyecto corresponde al orquestador. Cotejé los archivos
de la relación de huellas ya presentes en `main` en la revisión
`390ee34c6418cee67436f16c468867e2cee46da1`, versiones 114/13/234.
Se mantuvieron intactos los 21 archivos de entrada.

### Reproducción

Órdenes equivalentes desde la raíz de la copia. Los cuatro modos de
cada programa se ejecutaron con un límite de ocho segundos y
2 000 000 000 bytes de espacio de direcciones por proceso.

~~~sh
for f in research/packets/{rango_producto,mezcla_planos,fases_por_pareja,arcos_cuadraticos}/verificar.py research/reviews/lectura_arcos/control.py
do
  python3 "$f"
  python3 -O "$f"
  python3 "$f" --self-test
  python3 -O "$f" --self-test
done
python3 tools/verification/packet_gate.py check --packet-dir research/packets/arcos_cuadraticos --allow-no-receipt --strict-warnings
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
git diff --check
git diff --cached --check
~~~

En los cinco programas obtuve códigos 0, 0, 10 y 10, marcadores
`CONTROL_OK` y `VIOLATION:` en la salida estándar, salida de error
vacía e igualdad byte a byte con optimización. Las falsaciones
anteriores se activaron en Fejér (5), covarianza y fase de (21).
En el paquete la salida positiva coincide con el recibo, SHA-256
`0cc0959d852f5d994d8a0be27f82f8f0a204ef09ca2cd1e80bddd643ec03e40a`.
La negativa repite la terna de cociente 1298 con parámetros 3 y 5.
El autor comprueba 162 cocientes con $q=3$ y grado siete, 24 con
$q=5$ y grado tres, 6318 sitios de la miniatura, las leyes de recta
en dos dimensiones de proyección y 1188 ajustes de escala. El programa
no construye la lista de (17) ni elige las biyecciones de (19).
El control estático pasó con cero errores y cero avisos. Revisa el
programa y recibo, sin prueba de constantes ni de validez matemática.
El control público contó 2702 archivos, 487 módulos, 285 lemas y
objetivos, 163 investigaciones y 4 reservas. Sin diagnósticos de
espacios, incluidos los dos nuevos archivos comprobados también con
`git diff --no-index --check /dev/null` y su ruta.

### [Control independiente](control.py)

En una serie propia las ejecuciones positivas tardaron 3,381 y 3,245
segundos y las negativas 1,655 y 1,858 segundos. Máximo residente de
24 932 KiB. La salida positiva tiene SHA-256
`aa9dfb7f366b308c51d56c84fa2ad871ab4305aff23bc5f94355b7c6d1561d62`.

~~~text
CONTROL_OK (162, 162) (2500, 7500) (59022, 17576, 8975152, 1791140, 15574) (72, 529254) (512534, 20501, 9, 23250, [(955, 1058), (1040, 1058)]) (45, 19, 5) (17290, 1068, 69)
VIOLATION: ley de (15), caso 2 1/10751841 != -1592825/433657587
~~~

1. Construyo los cuerpos por una relación para $X^d$ y certifico que
   las potencias de $X$ recorren una vez todas las clases no nulas y
   regresan a uno. Son unidades y el cociente es un cuerpo. Elijo $T$
   por eliminación lineal. Con $q=3,5$, grado siete y $K=F$, fijo
   dos etiquetas y resuelvo los bloques que pasan por ellas. Obtengo
   162 y 2500 bloques con 162 y 7500 terceras etiquetas sin repetir.
2. En $q=3$ y dimensiones siete y nueve, con inyección que desplaza
   la base dos lugares, se recorren los 59 022 pares $(\theta,b)$.
   Para cada par basta recorrer los 80 valores no nulos de $w_0$ en
   $W_0$ para tabular todas las diferencias que contribuyen a (15).
   En 17 576 casos también $z_0\in W_0$. Multiplicando $R_U$ por
   $242\cdot59022/3$ la suma es 8 975 152. En una lista **reducida**
   de 64 elementos el coste total es 1 791 140 y al conservar 32
   el máximo es 15 574 en la misma escala. Se coteja por fila el
   mayorante de la suma de módulos con las tres contribuciones
   conservando sus signos, antes del factor $\rho/P_0$.
3. En un bloque de esas dimensiones hago 72 contrastes directos
   de rango de las formas, igualdad de restos, (12) y cambio de signo
   de la semilla. Para cada uno de tres incrementos y las tres pendientes
   se recorren $242\cdot243$ semillas. La mutación admite $\alpha=0$
   al calcular la ley principal y deja el producto del segundo caso
   en $\mu^2$ en lugar de $\mu^2-V/242$. De ahí el fallo anunciado.
4. La miniatura $q=5$, $v_0=125$, $k=4$, un parámetro,
   $L=E$ y $\dim U=1$ tiene $n=512534$, 25 lotes y $G=20501$,
   con nueve lotes largos. Se usan tres capas completas y una
   incompleta con 312 o 313 de los 625 valores posibles. Se cuentan
   las cuatro componentes de etiqueta y 23 250 frecuencias de pareja
   en tres situaciones, lote corto, omisión de hueco y omisión de
   bloque. En esta última el mínimo de aciertos dobles baja de
   1040 a 955. Los tamaños de la miniatura no pretenden la escala
   asintótica de filas.
5. Con las dimensiones originales, en 45 pares $(q,k)$ se comprueban
   por enteros el piso de $n^{12/25}$, los techos, (8), los tamaños
   de las fibras y la unión de fallos de (19). En 19 hay lote largo
   y en cinco aún no caben $2M$ puntos. Por ejemplo $q=k=3$ da
   $M=16129$ frente a $q^9=19683$. El argumento de supresión
   requiere $q$ grande. En ciclos de longitudes 10 a 14 se prueban
   17 290 familias de diez aristas, 1068 con $2d=0$. En una caja
   de 625 filas y con primos 11 y 17, fuera de la banda asintótica,
   69 de 900 consultas tienen algún acierto doble. El paso 187
   conserva los aciertos y 188 no conserva ninguno.

Son contrastes finitos. La uniformidad asintótica se justifica en
los §§3–6.

### Huellas SHA-256

Incluyo los objetos del dictamen, las fuentes de la ficha, los
controles ejecutados, las referencias adicionales y el programa propio.

~~~text
6484388b233ff68d5f039295244656f7b06ac80c06edf9a50345bd4f6dbf2dcf  research/packets/arcos_cuadraticos/informe.md
f455d6b94d900a6b062c46d581a15e9365fb9e3249f52eee608d5b33b01195a1  research/packets/arcos_cuadraticos/verificar.py
3dc52433e3dc8647aa033221bdf53157cda4c3a91c1cf87721c589cfe060696c  ArcParameters.lean
2425ad5fe8aeea3244abab9d16fc9a7aa8e5e274e731d72159fa00785eceacaa  ArcRigidity.lean
e7b299c2be38abf6d2925387b3cc1dd9e117da5e0bc4cd8cfc09ad1de39dd387  ArcCounts.lean
8f3b845c4db73a322ab23a37860c93079099b589dab8e4066d92bedfb79ccbbb  ArcModel.lean
2686590e7ea46a0fa7d7de4ec14e47f473b84b117c63a6215768c2eac5e4452e  ArcLine.lean
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
85d0a87c0a0d9c2157c8207899c0f1aad6ab96b09650cce212130c2f427a2f2f  research/packets/rango_producto/alcance.md
a6d5d69f5da0d25699c3b3b88bbb14c0aef4bde68e9b2e133fc2ca5d9e5a1210  research/packets/rango_producto/corregido.md
adaec6bedd809ef83842d762359d3019987edc09f3cc5aafd2ecb699975b51cb  research/reviews/lectura_matriz/informe.md
cb322303081b68f3dc2f761a93f56712cf1e051573a254a7573a2f93a1546e70  research/packets/mezcla_planos/informe.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
c1ff5fce3a4d08854eba74c42666b9667ca9e254d4ca2c821df5c4c526d7c162  research/packets/fases_por_pareja/alcance.md
155ed7d6ae012eab1771de1621c96699abfbb492182377c11b4bd2acc3403723  research/packets/rango_producto/verificar.py
b8ad3d18cb07cdaca45d8ab6f8eb58b0e91cba6116e027c343ef90bbf8932615  research/packets/mezcla_planos/verificar.py
6854225806ee3d66e5b5a611016301d6eb229087a2687e18cf1feb2783136269  research/packets/fases_por_pareja/verificar.py
14b2366260a7bfc5b8e24e902be654c312724dd4c427d023fd39e7410bb13fa7  research/packets/mezcla_planos/alcance.md
2681dbae85d226ebf42be2550b61652630f69602fadfb05f9d19908287ee3b2b  research/reviews/lectura_mezcla/informe.md
6a5be6fcaa439cab6d60beafb69125f3cd8126e746e91d9e2b64c62cb523c4f8  research/packets/fases_por_pareja/informe.md
b7158de583ad9ef1893ce85a02078f6596193dc1ec91c074ac63e12e2078b49c  research/packets/arcos_cuadraticos/gate0_receipt.json
955c21fa432025bf34bf3cf81823630c030a5062225f72607373f92529786bf2  research/reviews/lectura_arcos/control.py
~~~
