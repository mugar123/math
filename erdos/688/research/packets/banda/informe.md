# B-57 · Contactos de grado polinómico en una banda

Codex, 26 de diciembre de 2026. Argumento escrito independiente de B-54.

Para todo $n$ suficientemente grande, eligiendo una clase por primo $n^{9/25}<p\le n$ como en `PrimeBridge.Admissible`, supongamos que quedan a lo sumo $n/50000$ enteros sin cubrir en $[1,n]$. Se obtiene un grafo simple con las propiedades pedidas. Hay tres opciones, entre otras.

* Con la banda hasta $n^{0.49}$ se pueden conservar $0.0075n$ aristas sobre a lo sumo $n^{0.98}$ vértices.
* Hasta $n^{0.465}$, incluso excluyendo primos de masa recíproca $1/5000$, se conservan $0.000096n$ aristas sobre a lo sumo $n^{0.93}$ vértices.
* Dentro de la banda inicial, recortando por producto y con la misma exclusión, se conservan $0.000040n$ aristas sobre a lo sumo $n^{0.87}$ vértices. Se puede exigir a la vez grado mínimo $10^{-6} n^{0.13}$ y cuadrículas de tipo `Shape` sostenidas íntegramente por contactos supervivientes.

La condición completa `Rich` queda aparte. El argumento requiere Mertens para primos y, solo para la ampliación a cuadrículas, Roth para progresiones de tres términos. Los umbrales de $n$ son uniformes en las clases y exclusiones. No se deduce una contradicción aritmética.

## 1. Recuento finito

Sea $H_x$ el conjunto de todos los primos admisibles cuya clase contiene $x$, $t_x=|H_x|$, y $h$ el número de huecos. Con $P$ el conjunto de todos los admisibles y $N_p$ la longitud de su clase en el intervalo, la redundancia satisface

\[
 R=\sum_x(t_x-1)_+=\sum_{p\in P}N_p-n+h
 \le n\left(\sum_{p\in P}1/p-1\right)+|P|+h.
\]

Fijemos una familia arbitraria $V$ de pares **no ordenados** de primos distintos de la banda, ya recortada y sin etiquetas excluidas. Se representan en sentido creciente. En la columna $x$ están las filas $F_x=\{e\in V:e\subseteq H_x\}$. Por coprimalidad hay una sola clase módulo $Q_e=pq$ para cada fila. Su longitud difiere de $n/Q_e$ en menos de uno. Así, con $M=2\sum_x|F_x|$,

\[
 M\ge 2\sum_{e\in V}\lfloor n/Q_e\rfloor
 \ge 2n\sum_{e\in V}Q_e^{-1}-2|V|.
\]

En cada columna, emparejar ávidamente filas disjuntas hasta que no se pueda añadir otro contacto. Las filas sobrantes se cortan dos a dos. Si tienen un primo común hay a lo sumo $t_x-1$ para $t_x\ge1$. Si no lo tienen y la familia es no vacía, dos filas $ab,ac$ obligan a que una fila que omite $a$ sea $bc$, y solo esas tres tocan las tres. Por tanto el doble del resto es a lo sumo $3(t_x-1)_+$, incluyendo columnas vacías. Cada contacto consume dos filas, equivalentes a cuatro incidencias ordenadas. El número de aristas satisface

\[
 \boxed{4m\ge M-3R.}
\]

El factor 3 es necesario en esta desigualdad local por el triángulo. No se ha cobrado el coste de excluir primos en $R$. La cobertura se evalúa antes de excluirlos y la pérdida de pares se incorpora en $V$.

La arista queda coloreada por $x$. Dos contactos distintos incidentes en $e$ tienen colores diferentes por el emparejamiento. Si sus otros extremos comparten un primo, tres primos distintos dividen la diferencia de los colores. Su producto supera $n^{27/25}>n$, imposible. Esto excluye también aristas repetidas. La fila central es disjunta de cada vecina por construcción. Así todas las etiquetas de cada vecindad cerrada son mutuamente disjuntas. Ningún argumento exige colores distintos en aristas no incidentes.

## 2. Transferencia asintótica y márgenes

Escribamos $a=9/25$, $a<b<1/2$, $s=\log(b/a)$. Por la fórmula de Mertens $\sum_{p\le X}1/p=\log\log X+C+o(1)$, y por $\pi(n)=o(n)$,

\[
 R/n\le r+o(1),\qquad r=\log(25/9)-1+1/50000.
\]

Si la masa recíproca de los primos retirados dentro de la banda es a lo sumo $\eta<s$, la masa restante es al menos $s-\eta+o(1)$. Para todos los pares restantes, $2\sum_e1/Q_e$ es el cuadrado de esa masa menos la diagonal $\sum_p1/p^2=o(1)$. Además $|V|\le n^{2b}/2=o(n)$. Se puede tomar cualquier constante

\[
 0<c<c_* = \frac{(s-\eta)^2-3r}{4}.
\]

Para una fracción de huecos $u$ se sustituye $1/50000$ por $u$. Basta $u<(s-\eta)^2/3-\log(25/9)+1$. Sin exclusiones el corte crítico de este cálculo para los huecos dados es $a\exp(\sqrt{3r})\in(0.4645,0.4646)$. Si el margen es negativo el método deja de garantizar masa.

| $b$ | $\eta$ | $10^6 c$ utilizable | $1-2b$ |
|---:|---:|---:|---:|
| 0.49 | 0 | 7500 | 0.02 |
| 0.49 | 0.05 | 420 | 0.02 |
| 0.48 | 0.03 | 340 | 0.04 |
| 0.47 | 0.01 | 210 | 0.06 |
| 0.465 | 0.0002 | 96 | 0.07 |
| 0.465 | 0.0009 | 7 | 0.07 |
| 0.4646 | 0 | 12 | 0.0708 |

### Recorte por producto

Tomar todos los pares de la banda original con $pq\le n^{0.87}$. Los productos son enteros distintos por factorización única, luego $|V|\le n^{0.87}$. Para contar en ambas orientaciones antes de excluir, dividir el exponente del primer primo en intervalos $(i/2000,(i+1)/2000]$, $720\le i<980$. El segundo va desde el corte abierto $a$ hasta $\min(980,1740-i-1)/2000$ inclusive en exponente. Cada rectángulo cabe bajo el límite de producto. Mertens en estos intervalos fijos y la eliminación de la diagonal dan como cota inferior de masa ordenada, salvo $o(1)$,

\[
 L=\sum_{i=720}^{979}\log\frac{i+1}{i}\,
 \log\frac{\min(980,1740-i-1)}{720}.
\]

La pérdida por exclusión es a lo sumo $2\eta\log(49/36)+o(1)$ por unión sobre las dos coordenadas. El verificador acota por abajo $(L-2\log(49/36)/5000-3r)/4>44\cdot10^{-6}$. Queda margen para las podas.

## 3. Cuadrículas y grado mínimo simultáneos

Se fijan primero los contactos. Para cada fila $e$, sus colores forman un subconjunto de la progresión completa de su clase en el intervalo, de paso $Q=Q_e$ y longitud $N_e\le n/Q+1$. Dados $A,B,T$, se usa exactamente la escala de `long`,

\[
 J=\lfloor n/(QB)\rfloor+1+((T+3)A+2)B.
\]

Se pide que cada color de la fila pertenezca a una cuadrícula completa en sus colores actuales con pasos $d=kQ, g=lQJ$, $1\le k\le A, 1\le l\le B$. Son nueve colores distintos porque $g>(T+3)d$, y $Bg>n$.

**Cota uniforme para una fila.** Para todo $0<\delta<1$ existen $A,B$ tales que para todo $T$ fijo y todo $n$ suficientemente grande, un conjunto de índices sin tal cuadrícula tiene tamaño menor que $\delta N_e$. En efecto, por Roth elegir $A$ de modo que cualquier bloque de longitud $A$ con densidad al menos $\delta/2$ contenga una progresión no trivial de tres términos. Si hay al menos $\delta N_e$ índices, partir en bloques consecutivos de longitud $A$. Los bloques poco densos y el resto final aportan a lo sumo $\delta N_e/2+A$. Para $N_e\ge4A/\delta$ hay al menos $\delta N_e/(4A)$ bloques densos. Elegir una progresión por bloque y fijar por palomar un paso $k\le A$ con al menos $\rho N_e$ inicios distintos, $\rho=\delta/(4A^2)$.

Elegir $B$ par suficientemente grande para que Roth valga a densidad $\rho$ en toda longitud al menos $B/2$. En las clases de índices módulo $J$, alguna tiene densidad de inicios al menos $\rho$. Como $N_e=n/Q+O(1)$, $N_e/J\to B$ uniformemente por $n/Q\ge n^{1-2b}\to\infty$, y $N_e\le BJ$. Las clases tienen entre $B/2$ y $B$ índices para $n$ grande. Tres inicios en progresión de paso $lJ$ dan la cuadrícula. Esta prueba solo usa la densidad de un conjunto sin cuadrículas, sin exigir que dicho conjunto coincida con toda la fila.

**Poda finita.** Mientras sea posible, borrar una arista cuyo color carezca de cuadrícula en alguno de sus extremos, cargándola a un único extremo que falle. También se puede borrar un vértice de grado menor que $D_0$ con todas sus aristas actuales, cargándolas únicamente al borrado del vértice. Al terminar quedan a lo sumo las siguientes pérdidas totales,

\[
 D_0|V|+\delta\sum_e N_e
 \le D_0|V|+\delta\left(n\sum_e1/Q_e+|V|\right).
\]

En efecto, los colores cargados por fallo de cuadrícula a una misma fila durante **todas** las rondas forman un conjunto sin cuadrícula. De existir una, el primer color suyo borrado aún estaría respaldado por sus nueve posiciones. El color de una arista es único en cada extremo. El otro extremo pierde el contacto al mismo tiempo, sin segundo cargo. La pérdida de emparejamiento de la sección 1 tampoco se repite. Cada fila final es punto fijo de `kept` y los nueve colores de cada cuadrícula siguen presentes como contactos. Dos colores distintos en una fila comparten exactamente sus dos primos admisibles por el argumento del producto triple.

En el recorte por producto basta $\delta=10^{-6}$, pues $\sum_e N_e\le n$ eventualmente por la cota de masa de toda la banda. Con $D_0=10^{-6}n^{0.13}$ se pierden a lo sumo $2\cdot10^{-6}n$ aristas. El mismo procedimiento con márgenes menores funciona en cada línea de la tabla, tomando $D_0=\kappa n^{1-2b}$ y $\delta,\kappa>0$ con suma menor que $c_*-c$.

## 4. Alcance frente a GridResult

La poda anterior garantiza la geometría de `GridShape.Shape` en ambos extremos y su renovación iterada. No garantiza ocho etiquetas pequeñas autorizadas, cuatro cuadrículas de etiquetas disjuntas en cada punto, ni el umbral de columna de `Network`. Un contacto solo fuerza cuatro primos. Tampoco se ha demostrado aquí la cláusula de abundancia de diferencias de `Rich`. La existencia de una red completa sin recorte no controla por sí sola cuántas aristas caen dentro de la banda.

Para precisar qué faltaría, si se exige el umbral de `Network`, empezar con todas las incidencias ordenadas de la banda permitida. Borrar columnas con a lo sumo $7(t_x-1)_+$ incidencias actuales y borrar incidencias que fallen su cuadrícula, hasta estabilidad. Una columna con menos de ocho etiquetas permitidas ya tiene a lo sumo ese umbral, pues con $j\le7$ etiquetas hay $j(j-1)\le7(t_x-1)_+$ incidencias. Cada columna borrada se carga una sola vez, incluso si primero perdió incidencias por cuadrícula. Las pérdidas de fila vuelven a ser conjuntos sin cuadrículas por el argumento temporal, ahora por orientación. El coste total es a lo sumo $7R+2\delta\sum_e N_e$, sin otro cargo por las columnas de baja multiplicidad. Al final un emparejamiento maximal por sentido deja a lo sumo $2(t_x-1)$ incidencias sin mover en cada columna viva, por estrella o triángulo y $t_x\ge8$. Se puede tomar el sentido más numeroso globalmente. Así una hipótesis adicional $M-7R\ge\epsilon n$ con $\epsilon>0$ bastaría para obtener contactos lineales dentro de ese núcleo de filas. El límite inferior básico de masa de banda $\log^2(49/36)$ es menor incluso que $7(\log(25/9)-1)$. Queda abierta la transferencia completa. Este déficit del recuento no prueba imposibilidad.

## 5. Comprobación reproducible

Ejecutar `python3 verificar.py` y `python3 verificar.py --self-test` desde este directorio. La ejecución normal termina con `CONTROL_OK` y código 0. El control negativo usa la misma función de emparejamiento con coste 2 en el triángulo, emite `VIOLATION:` con seis incidencias frente a cuatro permitidas y termina con código 10. Detecta el olvido de la excepción triangular y errores en el factor de orientación.

Se prueban todas las 32768 familias sobre seis etiquetas para el emparejamiento determinista, las 81 elecciones de residuos en $\{0,1,2\}^4$ para $29,31,37,41$ con $n=10000$, y ejemplos construidos con dos vecinos para $n=10^4,10^5,10^6$. Son pruebas de conteo con sus huecos reales, sin presuponer casi cobertura. La poda sintética usa dos familias de nueve filas con pasos 16 y 1 y multiplicador largo 4. La red completa mantiene sus 81 contactos. Al quitar uno, los otros 80 desaparecen en dos rondas y se comprueba la contabilidad. Es una prueba combinatoria de la cascada, sin interpretación prima de los pasos.

Las decisiones numéricas usan racionales. Para $t=(x-1)/(x+1)\ge0$ se suman 18 términos de $2\operatorname{atanh}(t)$ y se acota la cola por $2t^{37}/(37(1-t^2))$. Los factores de la escalera se truncan por abajo a 14 decimales. Los flotantes solo sirven para mostrar resultados. El control finito no certifica Mertens, Roth ni el argumento general. No se ha ejecutado Lean, `lean_gate` ni revisión entre familias. Las dos partes originales de Erdős 688 siguen abiertas en este informe.
