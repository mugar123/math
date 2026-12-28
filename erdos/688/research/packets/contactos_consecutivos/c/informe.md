# C · Qué distinguen el cambio de columna, el orden y las sustituciones

**Codex, revisión adversaria de la primera sesión, 28 de diciembre de 2026.** La cota (B) queda abierta. Doy dos controles cuantitativos para cambios de tablas y un adversario para la sustitución de clases por conjuntos próximos. El adversario es condicional a recibir una instancia previa y altera la aritmética de una de las familias. No construyo una sucesión de clases de desperdicio pequeño.

## 1. Escala y alcance

Sigo `docs/estrategia-2026-12-28/ensayo.md` §§1–6, SHA-256 `539a7ec9e39bc5caaa538c154c5d2ffc973bb65ab020f18d642cd8fc3f281715`. Base local `3942057e286418fa33e8a103fe26bdd4561d9850`, estado 179, prioridad 16 y catálogo 368, sin remoto en esta copia. Trabajo en la carpeta aislada de C, sin registro en el árbol común por acuerdo de sesión.

En $I=[1,n]\cap\mathbb Z$ las bandas de primos de exponentes $(.368,.369]$ y $(.490,.493]$ son $P,Q_1$. La tercera es $S=(n^{.4975},2n^{.4975}]\cap\mathbb P$. Denoto sus clases por $X_p,Y_q,Z_r$, sus grados por $D_P,D_1,D_S$ y sus masas recíprocas por $s_P,s_1,\sigma$. En particular, $\sigma\asymp1/\log n$ y $s_P,s_1$ tienen límites estrictamente positivos. Uso Mertens para las bandas y el teorema de los números primos para el bloque, como en el ensayo. Los tramos completos $J_j$ miden $L=\lfloor n^{.863}\rfloor$, son $M=\lfloor n/L\rfloor$ y escribo $x=jL+t$, $1\le t\le L$. Sea $k=K+1\ge3$ fijo. La marca es $H=\{D_1\ge k\}$. En la columna $r,b$ se suman $D_P$ y $D_P1_H$ en $J_j\cap(b\bmod r)$ para formar $T,N$. Un tramo bueno exige $T>0$, $N\ge3T/4$. $U$ usa el producto de los valores centrados $g=(1_H-h)/(1-h)$ en las visitas $x,x+pr$ de la misma pareja y columna en tramos completos buenos. Aquí $h$ es la fracción de marcas de la clase de $p$ en el tramo correspondiente.

Pongo $V=n s_P\sigma$. El total de visitas es $V+O(\#P\,\#S)$ para cualquier elección de las columnas. La pérdida de borde por el último fragmento y la última visita de cada pareja es $O(Ls_P\sigma+\#P\,\#S)=o(V)$. Todas las afirmaciones sobre máximos dejan **un único residuo por $r$** para todos los $p$ y todos los tramos. En los ensayos perturbados se especifica qué se deja de exigir.

### La saturación en una cadena

Si $h\le h_0<1/2$, el valor de $g$ en una marca es uno y fuera está en $[-\rho,0]$, con $\rho=h_0/(1-h_0)<1$. En cada cadena de visitas ordenadas de $p,r,b$, cada origen sin marca aporta a lo sumo $\rho^2$, admitiendo que aporte cero si no hay enlace. Cada otro origen aporta a lo sumo uno. Por tanto, si $F$ cuenta visitas sin marca y $T_{\rm tot}$ todas las visitas, incluso las del borde, entonces
$$
 (1-\rho^2) F\ \le\ T_{\rm tot}-\sum_{p,r}U_{p,r,b_r}
 \ \le\ (1+\rho)(8 F + O(Ls_P\sigma+\#P\,\#S)).
 \tag{C1}
$$
En efecto, en tramos completos malos con visitas el total es a lo sumo cuatro veces el número de fallos. Añadir los fallos de los tramos buenos no empeora el factor cuatro aplicado a todos los fallos. Quitar una visita estropea a lo sumo dos enlaces. Cada término estropeado pierde a lo sumo $1+\rho$. La cota complementa el control de A. La parte de arriba vale también para cualquier reordenación que vuelva a unir las visitas de cada pareja en una cadena. El máximo de la suma está saturado a escala $V$ si y solo si alguna selección conjunta tiene $F=o(V)$. Aquí «saturado» significa cociente tendente a uno. Esta equivalencia impide usar la mera reescritura con dos lugares como estimación de pérdida.

### Un requisito de multiplicidad que sí usa clases enteras

Para todo $d\ge1$ fijo se tiene
$$
 \sum_{x\in H,\ D_P(x)\le d}D_P(x)D_S(x)
 \le {d\over k}\sum_x D_1(x)D_S(x)
 = {d\over k}\big(n s_1\sigma+O(\#Q_1\,\#S)\big).
 \tag{C2}
$$
El error es $o(V)$ por $.493+.4975<1$. Si se saturase el objetivo, una fracción al menos $1-ds_1/(k s_P)-o(1)$ de las visitas tendría $D_P>d$. Ya para $d=1$ y $k=3$ el límite de esa cota es positivo, pues $\log(493/490)<3/490<3/369<3\log(369/368)$. Por ejemplo, tomar todas las clases de $P,S$ iguales a cero no sirve. En esas visitas $D_P=1$ porque tres primos de las bandas tienen producto mayor que $n$ y el intervalo empieza en uno.

## 2. Mezclar columnas y cambiar el orden de los tramos

### 2.1. El máximo nominal tras mezclar

En cada $r,J$ permutar uniformemente los nombres de las columnas, con elecciones independientes, la misma permutación para todos los $p$. Se mantienen las tablas locales, con sus grados y sus buenas proporciones. La columna nominal $b$ puede referirse a distintos residuos auténticos en distintos tramos.

Usaré también la concentración de una permutación uniforme de los $M$ tramos. En ambos controles las sumas por columna son sumas de $M$ celdas, cada una en $[0,\#P]$, pues $pr>L$. Con probabilidad $1-o(1)$ todas las sumas de $T$ o $N$ requeridas están a distancia $\le n^{.45}$ de su esperanza, **incluso tomando después el máximo en $b$**. Para verlo, revelar sucesivamente las celdas independientes o las imágenes de una permutación. En el segundo caso dos elecciones de la próxima imagen se emparejan por una transposición que modifica a lo sumo dos celdas. La diferencia de esperanzas condicionales sucesivas tiene módulo $\le2\#P$. Para un incremento centrado de módulo $\le A$ la cuerda de la exponencial da media exponencial condicional $\le\cosh(uA)\le e^{u^2A^2/2}$. Multiplicando y optimizando en $u$ se obtiene para cada suma
$$
 \Pr(|X-\mathbb E X|>n^{.45})\le
 2\exp(-n^{.90}/(8M(\#P)^2)).
$$
El exponente en valor absoluto es $\gg n^{.025}$ y hay solo un número polinómico de columnas. El error conjunto $\#S\,n^{.45}$ es $o(V)$.

Supongamos $W_{P\cup Q_1}=o(n)$. Para cada columna nominal las esperanzas globales sobre tramos completos de $T$ y $N$ son $(1+o(1))n s_P/r$ y a lo sumo $W_{P\cup Q_1}/r$, respectivamente. En efecto, en $H$ se tiene $D_P\le (D_P+D_1-1)_+$. Así con alta probabilidad $\sum_J N=o(n/r)$ uniformemente, mientras que $\sum_J T\sim n s_P/r$. El peso de los tramos buenos es a lo sumo $4\sum_J N/3$. Incluso permitiendo cualquier regla de enlace con un solo destino por visita y manteniendo $|g|\le1$, la suma de máximos de $|U|$ es $o(V)$. Este control describe una permutación aleatoria. Un cambio elegido para alinear máximos locales puede actuar en otro sentido.

### 2.2. Dos convenciones para cambiar el orden de todas las tablas

Si se transportan también los enlaces, se obtiene el mismo valor. Si se reordenan tramos completos con todas sus tablas e índices internos y después se enlazan en cada pareja los sitios consecutivos **en el nuevo orden**, (C1) sigue rigiendo, aunque en general ya no tengan diferencia $pr$. Se conservan $T,N$ sumados por columna y la saturación no puede desaparecer de esta manera.

Si se exige la diferencia numérica $pr$ después de mover las tablas, invertir el orden de los tramos destruye todos los enlaces sin mirar las marcas. En efecto, entre dos visitas de una misma pareja y columna en la tabla original la diferencia orientada es $m pr$ con $|m|\le n/(pr)$. Para convertirse en $pr$ al mover tramos debe cumplirse $L\mid(m-1)pr$. Como $pr>L$, el máximo común divisor de $L$ con $pr$ es a lo sumo $\max(p,r)$. Por tanto $L/(L,pr)\gg n^{.3655}$, mientras que $|m-1|\ll n^{.1345}$. Luego $m=1$. Esas visitas estaban en tramos diferentes, así que la inversión invierte su orden. Esta caída automática solo detecta la ruptura del paso de la pareja.

### 2.3. Un control de orden que mantiene todos los pasos $pr$

Permuto con **una sola permutación uniforme** los tramos completos de las tablas de $Q_1$, con todos sus grados y todas sus posiciones internas. Dejo fijas las clases de $P$ y todas las columnas de $S$. Los acarreos, posiciones y pasos $pr$ siguen siendo auténticos. Los primos $q$ tienen ahora un residuo por tramo y pueden perder su clase común global. Sus pasos dentro de cada tramo se conservan. Se recalculan $H,h,N$ y el criterio de tramo bueno. La estimación elemental del ensayo sigue dando $h\le (s_1+o(1))/k$ en cada tramo completo, porque conserva el paso $pq$ dentro del tramo.

Para esta prueba adicional, con probabilidad $1-o(1)$, **sin hipótesis de pérdida previa**,
$$
 \sum_{r\in S}\max_b\sum_J N^{\pi}_{r,b}(J)
 \le (2s_1/k+o(1))V,
 \qquad
 \sum_{r\in S}\max_b\left|\sum_p U^\pi_{p,r,b}\right|
 \le (8s_1/(3k)+o(1))V .
 \tag{C3}
$$
La segunda parte usa otra vez el peso de los tramos buenos. Para la primera basta trabajar con las esperanzas por columna gracias a §2.1. Al promediar la marca en $x$ sobre su tramo de procedencia se obtiene
$$
 \mathbb E_\pi 1_{H^\pi}(x)\le {A(x)\over k},\qquad
 A(x)={1\over M}\sum_{|d|<M} D_1(x+dL).
$$
Aquí se extienden las clases enteras a todos los índices. Los desplazamientos adicionales explican el factor dos.

Escribo $E$ para media en $I$. Se cumple
$$
 E\left| A- {2M-1\over M}s_1\right|^2\ll M^{-1}.
 \tag{C4}
$$
Desarrollando cada clase de $q$ en frecuencias $h/q$, $1\le h<q$, su coeficiente original tiene módulo $1/q$. Los puntos reducidos de este conjunto tienen separación circular $\ge n^{-.986}$. Para coeficientes $c_\xi$ sobre ellos,
$$
 E\left|\sum_\xi c_\xi e^{2\pi i x\xi}\right|^2\ll\sum_\xi |c_\xi|^2 .
$$
En efecto, la suma de los módulos de la matriz de Gram fuera de la diagonal en cada fila es $O(n^{-.014}\log n)$, sumando en orden de distancia la cota geométrica $1/(2n\|\xi-\eta\|)$. Basta aplicar $2|uv|\le |u|^2+|v|^2$. Para $q\nmid L$, por ortogonalidad y $2M<q$,
$$
 \sum_{h=0}^{q-1}\left|\sum_{|d|<M}e^{2\pi i h d L/q}\right|^2=q(2M-1).
$$
Su coste cuadrático tras normalizar es $\le 2/(qM)$. A lo sumo un $q$ divide $L$ y cuesta $\le4/q=o(1/M)$. Esto prueba (C4).

Para cobrar (C4) en los cruces seleccionados necesito un recorte. De [B-253, (1)](../../copias_filas/informe.md), §§1–6, con el alcance del dictamen de `research/reviews/lectura_copias/informe.md`, tomo la prueba escrita de
$$
 E D_P^2 1_{D_P>n^{.06}}\ll n^{-.0065}(\log n)^4 .
 \tag{C5}
$$
Detallo el paso de escala. En un bloque diádico $(B,2B]$ de $P$, posiblemente cortado, hay $l\le2B$ primos, $B\ge n^{.368}$, $n<B^3$ y $R=\lceil n/B^2\rceil\ge n^{.262}$. Si $u$ es su grado, B-253 da
$$
 E u(u-1)\min((u-2)_+,2R)
 \le24 l^2\sqrt{lR}/n\ll n^{.0535}.
$$
Parto en $m=O(\log n)$ bloques. Si $D_P>n^{.06}$ el bloque de mayor grado tiene $u\ge D_P/m$ y mínimo $\gg n^{.06}/m$. Su cuadrado domina $D_P^2/m^2$. Sumar sobre los $m$ bloques prueba (C5).

Fijemos simultáneamente los residuos de $S$ que maximizan la **esperanza** de cada columna. Por el resto chino $E D_S^2=\sigma+\sigma^2+O((\#S)^2/n+\sum_{r\in S}r^{-2})=O(\sigma)$. En la parte de (C5) se usa $1_{H^\pi}\le1$ y Cauchy, con coste $o(\sigma)$ en media. En el resto, Cauchy y (C4) dan
$$
 E D_P1_{D_P\le n^{.06}} D_S\left| A- {2M-1\over M}s_1\right|
 \ll n^{.06}\sqrt{\sigma/M}=o(\sigma).
$$
El término principal usa $E D_P D_S=s_P\sigma+o(\sigma)$. Esto termina (C3). No se ha estimado la columna original con este argumento. La realización original usa un orden concreto que depende de todas las clases, mientras que el control anterior permite optimizar los residuos **después** de una permutación típica de $Q_1$.

## 3. Adversario por alteración de una fracción decreciente de sitios

### 3.1. Enunciado preciso

Supóngase dada **cualquier** sucesión de elecciones genuinas de $P,Q_1$ con $W_{P\cup Q_1}=o(n)$, la hipótesis previa de (B). Se pueden elegir clases enteras $Z_r$ para $r\in S$ y cambiar cada $Y_q$ por un conjunto $\widetilde Y_q$ con las propiedades siguientes, para cada $k$ fijo.

* Los $X_p,Z_r$ permanecen intactos. Se conservan todos los pasos $pr$, la columna común por $r$ y hasta los dos acarreos en su posición original. La suma de $U$ para las columnas elegidas, recalculando $g,T,N$ con las marcas de $\widetilde Y$, es $(1+o(1))V$.
* Para cada tramo completo y cada etiqueta se tiene $|\widetilde Y_q\cap J|=|Y_q\cap J|$ y $|(\widetilde Y_q\triangle Y_q)\cap J|=O_k(\sigma L/q)$. El fragmento final queda intacto. En particular se alteran $O_k(n/\log n)$ incidencias y el desperdicio previo sigue siendo $o(n)$.
* Uniformemente en $p,q,J$ completos y $q'\ne q$ de $Q_1$,
$$
 |X_p\cap\widetilde Y_q\cap J|=(1+O_k(\sigma)){L\over pq},
 \qquad
 |\widetilde Y_q\cap\widetilde Y_{q'}|=(1+O_k(\sigma)){n\over qq'} .
 \tag{C6}
$$
También se controla por $O_k(\sigma L/(pq))$ el número de sitios cambiados de cada intersección del primer tipo. Cada etiqueta $q$ se usa a lo sumo una vez en **toda la parte de tramos completos** de cada trayectoria seleccionada $X_p\cap Z_r$.
* El coste visible en los pares de prueba se puede ajustar, uniformemente en $q,r$, a
$$
 |\widetilde Y_q\cap Z_r|
 =\big(k s_P/s_1+o(1)\big){n\over qr}.
 \tag{C7}
$$
Este factor excede uno. Por ello la alteración vulnera el resto chino para esos pares y la clase única de $q$. La relajación no refuta (B). El factor agregado de (C7) es el mínimo asintótico si casi todas las visitas tienen grado $D_P=1$ y se pretende marcarlas, pues cada una necesita al menos $k$ incidencias de $Q_1$ y, contando con multiplicidad de $S$, gasta $k$ contactos por visita en esos sitios.

### 3.2. Elegir las columnas con visitas separadas

Usaré esta cota elemental. Si $X$ es suma de variables independientes en $[0,1]$ de media total $\mu$, entonces $\mathbb E e^{u X}\le\exp((e^u-1)\mu)$ por convexidad e independencia. Para $\mu\le m$ la probabilidad de superar $2m$ es $\le(e/4)^m$. Para $\mu=m$ la de bajar de $m/2$ es $\le(\sqrt{2/e})^m$. Con $u=\log(1\pm\epsilon)$ se obtiene asimismo probabilidad $\le2\exp(-\epsilon^2\mu/3)$ de desviación relativa $>\epsilon$, $0<\epsilon<1$, integrando $\log(1+t)$ en el exponente. Las aplicaciones tienen un número polinómico de sucesos y umbrales que crecen como potencia positiva, salvo factores logarítmicos.

Sea $B_0=\{D_P\ge2\}\cup\{D_1>0\}$. Se cumple $\sum_{B_0}D_P\le2W_{P\cup Q_1}=o(n)$. Para cada $r$, el número total de visitas por columna es $(1+o(1))n s_P/r$ por el resto chino, uniformemente. La media del número de visitas en $B_0$ es $\le 2W_{P\cup Q_1}/r$. Por Markov podemos restringir a las columnas con $\le\epsilon_n n/r$ visitas en $B_0$, $\epsilon_n=\sqrt{W_{P\cup Q_1}/n}+1/\log n$. Se conserva una fracción $1-o(1)$ uniforme.

Elegimos $b_r$ uniformes en esas listas, independientemente por $r$, y escribimos $Z=\bigcup_r Z_r$. Cada punto tiene probabilidad $\le(1+o(1))/r$ de pertenecer a $Z_r$. En cada uno de los conjuntos
$$
 A=X_p\cap J,\quad Y_q\cap J,\quad X_p\cap Y_q\cap J,\quad Y_q\cap Y_{q'}\ (q\ne q')
$$
cada $r$ toca a lo sumo un sitio, por $pr,qr>L$ en los tramos o por $rqq'>n$ en la pareja global. Todos tienen tamaño $\gg n^{.001}$ por el resto chino. Por la cota anterior podemos exigir simultáneamente
$$
 |A\cap Z|\le\sum_r|A\cap Z_r|\le 3\sigma |A|.
 \tag{C8}
$$

Para cada $r$ consideramos los sitios de $Z_r$ con $D_P=1,D_1=0$ en tramos completos. Son $(1+o(1))n s_P/r$, pues la pérdida del borde es $\le Ls_P/r+\#P$. Condicionando en $b_r$, las cuentas de los que toca cada $r'\ne r$ son independientes, tienen media total $\le(1+o(1))\sigma n/r$ y cada una es a lo sumo $n/(rr')+1\le 2 n^{.005}$. Tras dividir por $2n^{.005}$ la misma cota exponencial da una pérdida $\le3\sigma n/r$ simultáneamente en todos los $r$. Fijamos una realización con todas estas propiedades. Queda el conjunto de destinos
$$
 B=\{x\text{ en tramo completo}:D_P(x)=D_S(x)=1,\ D_1(x)=0\},
 \qquad |B\cap Z_r|=(s_P+o(1))n/r
 \tag{C9}
$$
uniformemente. Cada destino tiene una pareja única $p,r$.

### 3.3. Asignar etiquetas en las trayectorias

En cada pareja $p,r$, recorrer en orden los sitios de $B$ que le pertenecen. Se sortean $k$ etiquetas distintas de $Q_1$ por sitio, **sin reemplazo a lo largo de toda esa trayectoria**. Los pesos iniciales son $\pi_q=1/(q s_1)$ y se renormalizan sobre las etiquetas disponibles. Las distintas parejas usan sorteos independientes.

La trayectoria necesita $O_k(n^{.1345})$ extracciones, por el paso $pr$. La masa ya retirada en cualquier momento es $O_k(n^{.1345-.490})=o(1)$. La probabilidad de sacar $q$ en una casilla dada es $(1+o(1))\pi_q$ uniformemente. En efecto, por la cota superior condicional $(1+o(1))\pi_q$ y una unión, la probabilidad de haberla gastado antes es $o(1)$. Para dos casillas distintas y dos etiquetas distintas la probabilidad conjunta es $\le(1+o(1))\pi_q\pi_{q'}$, por condicionamiento sucesivo.

Para $q,r$ fijos, el número de sitios de $B\cap Z_r$ que reciben $q$ es suma de indicadores independientes sobre $p$, puesto que no se repite en una trayectoria. Su media es, por (C9),
$$
 (1+o(1)) k\pi_q|B\cap Z_r|
 =\big(k s_P/s_1+o(1)\big)n/(qr)\gg_k n^{.0095}.
$$
Se puede exigir una desviación relativa $\le1/\log n$ para todos los $q,r$.

Hay otras tres exigencias simultáneas. Las cuentas de usos de $q$ en $J$, de usos de $q$ en $X_p\cap J$ y de sitios de todo $B$ que reciben a la vez $q,q'$ son también sumas de indicadores independientes por trayectoria. En las dos primeras cuentas una trayectoria tiene como máximo un sitio en $J$. En la segunda solo intervienen trayectorias con ese mismo $p$, por $D_P=1$ en $B$. En la tercera la pareja $q,q'$ solo puede asignarse junta una vez por trayectoria. Las medias respectivas son
$$
 O_k(\sigma L/q),\qquad O_k(\sigma L/(pq)),\qquad O_k(\sigma n/(qq')) .
 \tag{C10}
$$
Para la primera uso $|B\cap J|\le L\sigma+\#S$, para la segunda (C8) sobre $X_p\cap J$ y para la tercera $|B|\le n\sigma+\#S$ y la cota de dos extracciones. Las tres escalas son $\gg \sigma n^{.001}$. La cota de cola de §3.2 permite fijar etiquetas cumpliendo todos los topes de (C10) y la desviación anterior. Tomo $C_k>1$ que domine las constantes de estos tres topes.

### 3.4. Conservar los tamaños y medir los defectos

Suprimo de cada $Y_q$ todos los sitios de $Z$ en los tramos completos. Por (C8) cuesta una proporción $O(\sigma)$ en cada una de las cuentas originales de $q,J$, $p,q,J$ y $q,q'$ globales. También reservo, sobre los sitios originales de $Y_q$ en tramos completos, un subconjunto por monedas independientes de probabilidad $4 C_k\sigma$ para retirarlo. Permito solapamiento entre las dos retiradas. Por §3.2 se puede conseguir simultáneamente al menos $2C_k\sigma|Y_q\cap J|$ reservas por $q,J$ y que las reservas cuesten a lo sumo la proporción $8C_k\sigma$ en cada cuenta original de $q,J$, $p,q,J$ o $q,q'$ global. En esta última se cobra por separado lo reservado en cada etiqueta, usando para la cota superior el tamaño sobre $I$.

Añado las etiquetas sorteadas en $B$. Para cada $q,J$ hay suficientes plazas retiradas, por (C10) y $|Y_q\cap J|\sim L/q$. Repongo las plazas sobrantes con un sitio nuevo distinto para cada una, en el mismo tramo, donde inicialmente $D_P=D_1=D_S=0$. Esto es posible porque la unión inicial en el tramo tiene tamaño a lo sumo $L(s_P+s_1+\sigma)+\#P+\#Q_1+\#S<L/10$ eventualmente y hay $O_k(\sigma L)$ plazas retiradas. No se crean con ello parejas. El número de cambios y (C6) se siguen de las retiradas y (C10), absorbiendo los redondeos originales por el tamaño de las escalas. El desperdicio cambia a lo sumo en el número de incidencias alteradas.

En $Z$ dentro de los tramos completos solo subsisten las nuevas etiquetas de $B$. No hay repetición a lo largo de una trayectoria. En el fragmento final queda a lo sumo un sitio de cada pareja $q,r$ pues $qr>L$. De ahí (C7). Por (C6), contando $k$ aciertos de $Q_1$ por marca, se sigue teniendo $h\le (s_1+o(1))/k$ uniformemente. Por (C9) se marcan $(1+o(1))V$ visitas y (C1) da la saturación. Queda probada la construcción.

El coste es visible justo en la escala de (B). Las parejas de (C7) en conjunto ganan $(k s_P-s_1+o(1))n\sigma$, cantidad $o(n)$ pero de orden $V$. Incluso si se tolerase una perturbación de masa relativa decreciente en cada $q$, la condición global de clase única de $Q_1$ no se puede descartar con un error de esa magnitud.

### 3.5. Someter el adversario a los dos controles

La mezcla de columnas de §2.1 sigue dando $o(V)$ pues conserva todos los pasos $pr$ antes de renombrar y se cumple el presupuesto $o(n)$ del desperdicio. En el control de §2.3 también persiste (C3). En efecto, en los tramos completos la nueva marca verifica puntualmente
$$
 1_{\widetilde H}\le D_1/k + D_S
$$
con los grados **originales** de $Q_1$ y de las columnas $Z_r$ fijadas en §3.2. Fuera de $Z$ solo se quitan incidencias o se inserta una aislada en un sitio antes vacío. Para el segundo término se repite (C4) con los primos de $S$ y las clases ya fijadas. La separación es ahora al menos $1/(4n^{.995})$ y $\sum_{r\in S}1/r=\sigma$, por lo que su contribución media suplementaria es $O(\sigma)$ en el coeficiente de $V$, además de $o(1)$ por el error. El grado de $S$ que cobra visitas en (C5) puede seguir escogiendo sus columnas por separado para maximizar la esperanza.

Para controlar $h$ después de permutar, al elegir las columnas en §3.2 se exige (C8) además para toda clase de cada $p$ en todo tramo completo. Son un número polinómico de conjuntos, cada uno de tamaño $\gg n^{.494}$ y cada $Z_r$ toca a lo sumo un sitio de cada uno. La misma demostración lo permite. Después de permutar tramos, la imagen de $X_p$ en el tramo del que proceden las marcas es una de esas clases. Así la contribución suplementaria a $h$ es $\le 3\sigma$ y $|g|\le1$. Esto valida el control de orden también para esta realización del adversario.

Por consiguiente, una tabla puede obtener una ganancia fija tras la mezcla de marcas y saturar antes de la mezcla, aun realizando todas las transiciones de $P,S$ en los enteros y sin reutilizar etiquetas de $Q_1$ en una misma trayectoria. La prueba de una ganancia tras la perturbación, por sí sola, no controla la tabla inicial.

## 4. Control y veredicto

`python3 control.py` usa solo enteros y la biblioteca estándar. Toma $P=\{3,5\}$, $Q_1=\{7,11,13,17,19,23\}$, $S=\{53\}$, $L=127$ y seis tramos. Son clases individuales auténticas de un ejemplo finito que satisface $pq<L<pr$ y $pqr>n$. Queda fuera de las bandas de potencias del enunciado. Las clases de $P$ son $0\bmod3,1\bmod5$. En $Q_1$ las tres primeras contienen 120 y las otras tres, 279. La columna 14 de 53 tiene el enlace marcado $120,279$.

De las 720 permutaciones de tramos de $Q_1$, con toda la tabla de marcas transportada, 672 dan máximo cero y 48 dan máximo uno en la cuenta de dos marcas con ambos tramos buenos, ya optimizada entre las 53 columnas. Al invertir todas las tablas no quedan enlaces de longitud $pr$ de la misma pareja y columna. El control `--self-test` confunde el nombre de la columna transportada con el de la nueva posición y se detecta con `VIOLATION:`, salida 10. En positivo se obtiene `CONTROL_OK`, salida 0. Se reprodujeron ambos con `python3` y `python3 -O`, con idéntica salida en cada modo. El control finito contrasta las convenciones del orden, sin verificar resultados asintóticos.

Leí la fuente exacta del diseño y los §§1–6 de B-253, y comprobé el alcance del dictamen de esa prueba. Las cuatro huellas están en `fuentes.sha256`. La reserva conjunta B-379 cambió la cabeza a `0d26ba1b93d78bc366e59849f1e552ef3e2fff73`, versiones 179/16/369. La revisión de `AGENTS.md` y la hoja de sesión delimitan esta misma aportación C. Las cuatro huellas siguen coincidiendo en la cabeza común. Allí `git diff --check` y `python3 tools/check_public.py` pasaron, con 3347 archivos. No hubo cambios de C en ese árbol ni se invocó Lean.

**Decisión de C.** El control (C3) da una pérdida fija en un orden mezclado que conserva la regla exacta de desplazamiento de $P,S$. El §3 explica por qué hace falta un argumento adicional que cobre la congruencia de cada $q$ precisamente en la escala de los contactos con $S$. La comparación útil pendiente sería justificar el traspaso de (C3) al orden real con ese coste incluido. No tengo ese paso. Al no disponer de un ahorro para las clases genuinas, propongo cerrar este procedimiento al terminar la sesión.

## 5. Qué ocurre si el desplazamiento de las marcas sí es genuino

El control de §2.3 altera la continuidad de las clases de $Q_1$. Se puede mantener una clase genuina por primo trasladando **todos** sus residuos en $-dL$ para un solo entero $0\le d<M$, es decir, usando $D_1(x+dL)$ en el intervalo entero. Se deja fijo $P$. Al considerar muchas de estas traslaciones aparece un obstáculo anterior al máximo en las columnas.

Sea $A=\{D_P=1\}$, $a=|A|/n$, y $W_d$ el desperdicio de $P$ junto con esas clases genuinas trasladadas. Para cualquier conjunto no vacío $\mathcal D\subseteq\{0,\ldots,M-1\}$, de tamaño $m$, se tiene
$$
 {1\over m}\sum_{d\in\mathcal D} {W_d\over n}
 \ge a s_1-\sqrt{a(s_1/m+O(n^{-.014}))}.
 \tag{C11}
$$
En efecto, en $A$ el desperdicio por sitio es exactamente $D_1(x+dL)$. Para dos desplazamientos distintos $d,e$, el producto de grados tiene media $s_1^2+O(n^{-.014})$. Los términos de etiquetas distintas tienen error acumulado $O((\#Q_1)^2/n)$ por el resto chino. Entre los de la misma etiqueta, un acierto común exige $q\mid(d-e)L$. Como $0<|d-e|<M<q$, solo cabe el posible primo que divide $L$, de coste $O(n^{-.490})$. También $\sum_q q^{-2}=O(n^{-.490})$. Cuando $d=e$ la media se incrementa en $s_1$ con el mismo error. Las medias lineales son $s_1+O(\#Q_1/n)$. Resulta que la media cuadrática de $m^{-1}\sum_{d\in\mathcal D}D_1(x+dL)-s_1$ es $s_1/m+O(n^{-.014})$. Cauchy con $1_A$ prueba (C11).

Bajo $W_0=o(n)$ se tiene $a=s_P+o(1)$ porque $\sum_{D_P\ge2}D_P\le 2W_0$. Solo un número acotado de desplazamientos puede satisfacer $W_d/n\le a s_1/2$. En efecto (C11) obliga para su cardinal $m$ a $a s_1^2/4\le s_1/m+O(n^{-.014})$. Así, incluso una mezcla de desplazamientos que sí respete las clases enteras cambia en general la hipótesis de pérdida pequeña. Se mantiene la decisión de §4.
