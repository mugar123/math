# C · Dos columnas en común entre filas y recuperación simultánea de los dos pasos

**B-384, sexta sesión.** C, Codex. Base `0f922510abb15240da46558c4d06d6f1ef307d7b`, versiones 179/16/378. Prueba escrita de una condición necesaria. La cota positiva de (D4) sigue abierta.

## 1. Resultado

Usamos [B-381 D, §§1 y 4](../../compatibilidad_listas/d/informe.md) y [los cuartetos de B-383 A+C](../../simultaneidad_r/a/cuartetos.md). Para $n=5^j\to\infty$ tomamos los primos
$$
 P=(n^{.368},n^{.369}],\qquad T=(n^{.490},n^{.493}],\qquad
 S=(n^{.4975},2n^{.4975}]
$$
con masas recíprocas $a,b,\sigma$. En $[1,n]$ se fija una clase por $p\in P$, con grado conjunto $d$. La lista $L_q$ contiene las clases de $q\in T$ en las que la suma de $d\,1_{d\le3}$ es a lo sumo $.05na/q$. La marca $m$ suma $1/|L_q|$ por cada lista que acierta. Suponemos
$$
 \mathcal D_n(P)=
 \frac1n\sum_{q\in T}\min_z\sum_{x\equiv z\bmod q}1_{d(x)>0}
 +\frac1{na\sigma}\sum_{r\in S}\min_z\sum_{x\equiv z\bmod r}\frac{d(x)}{1+m(x)}
 \longrightarrow0.
$$
Fijamos una clase minimizadora por $r$ y llamamos $s$ al grado de esas filas. Hay $V=\sum ds\sim na\sigma\asymp n/\log n$ visitas $(p,r,x)$ a las clases de $p,r$.

Hay una muestra $Q\subset T$ de tamaño $\le4n^{.464}$, una clase $z_q\in L_q$ común a todas las filas por cada $q\in Q$ y una colección de registros
$$
 (p,r,x,k,q_1,q_2,q_3,q_4),\qquad D=kpr,\qquad
 y_i=x+iD\equiv z_{q_i}\pmod{q_i},\quad 1\le i\le4.              \tag{C1}
$$
Aquí $1\le k\le J/6$ con $J=\lfloor n^{.12}\rfloor$, los $y_i$ están en $[1,n]$, y $q_i\in Q$ son distintos. Cada visita inicial salvo $o(V)$ tiene $\gg n^{.004}$ registros disjuntos en etiquetas $q_i$. Se conserva la recuperación de $x,r,k$ del cuarteto dado $p$ y su clase. En cada destino la visita $(p,r,y_i)$ pertenece a un ciclo de B-383 A+C de hasta 32 sitios en su fila con columna asignada $q_i$.

**Conclusión entre filas.** Se pueden repartir estos registros en grupos con las propiedades siguientes.

* Un enlace entre filas diferentes $r,r'$ usa un registro por fila con el mismo par ordenado $U=(q_1,q_2)$. Los dos centros $x,x'$, las filas y $U$ determinan ambos pasos $D,D'$ y ambos $p,k$ sin dar sus clases ni los dos últimos primos.
* Un grupo consta de $w=\lceil n^{.11}\rceil$ caminos de igual longitud, uno o dos enlaces, entre dos filas fijas distintas. A longitud dos, las filas intermedias son distintas entre sí y de los extremos. Entre enlaces de un grupo ningún primo de los pares $U$ se repite.
* A cada registro asociamos su centro y los sitios de los cuatro ciclos de destino. Estos conjuntos son disjuntos **entre registros** del grupo. En cada fila los conjuntos de primos de $P$ de sus ciclos también son disjuntos entre registros. Dentro de un registro los ciclos pueden coincidir.
* Salvo una fracción $o(1)$ de los enlaces, cada enlace admite $\lceil n^{.002}\rceil$ enlaces, incluido él, en **grupos diferentes** con idéntico $U$, todas las filas distintas y todos los soportes disjuntos. Cualesquiera dos de esos registros admiten la recuperación conjunta. Si solo se pide separación de filas y centros, se puede subir a $\gg n^{.0565}$ enlaces.

Dos caminos del grupo dan así un ciclo entre filas por dos o cuatro pares de columnas. La condición cubre $\gg n^{.893}(\log n)^5$ centros distintos, aplicando el refinamiento de [B-382, «Qué merece otro intento»](../../paso_exacto/informe.md) al conjunto que recibe masa $1-o(1)$ de visitas.

## 2. Preparación y multiplicidades

Partimos de las inyecciones de [B-383 A, §§2–3](../../simultaneidad_r/a/informe.md), con $h=\lceil4\log n\rceil$ copias, y de la selección aleatoria de cuartetos de A+C citada arriba. Podemos recortar antes de las inyecciones a sitios con
$$
 d(x)\le n^{.054},\qquad s(x)\le d(x)\log n.
$$
El primer recorte es el de A. Para el segundo, en el descarte $d\ge1$ se tiene $s\ge2$ y $\sum ds\le2\sum s(s-1)/\log n\ll n\sigma^2/\log n=o(V)$ por resto chino. Como en A+C se pierden $o(VJ)$ pares de visita y desplazamiento, contando también los cuatro destinos por traslación. Todas las visitas usadas para los ciclos satisfarán los dos recortes.

Escribimos $\theta=n^{-.029}$. Con las mismas asignaciones aleatorias y después el mismo muestreo independiente de primos de A+C, obtenemos los siguientes controles.

1. Salvo $o(V)$ visitas iniciales se retienen $\gg J\theta^4\gg n^{.004}$ registros completos por visita, disjuntos en etiquetas dentro de ella. Podemos limitarlos a $O(n^{.004})$ por visita. Una misma visita de destino participa en $O(J\theta^3)=O(n^{.033})$ registros. Ambas conclusiones son las de A+C. Para fijar los ciclos, en cada grupo de A+C emparejamos sus caminos sin repetir ninguno. Como tienen igual longitud, sobra a lo sumo la fracción $1/\lceil n^{.001}\rceil$ de sus visitas. Los ciclos elegidos son disjuntos en visitas. Eliminar registros por las $o(\theta V)$ visitas muestreadas sin ciclo cuesta $o(VJ\theta^4)$ por la cota anterior. Se conserva la primera conclusión por Markov.
2. En cada fila fija y sitio fijo se muestrean $\ll n^{.025}\log n$ visitas. En cada fila y $p$ fijo se muestrean $\ll n^{.1055}$. Para el primero hay $\le n^{.054}$ primos asignados, cada uno a lo sumo $h$ veces por la inyección. Para el segundo hay $\le1+n/(rp)\le 2n^{.1345}$ visitas y todos sus primos asignados son distintos por $pqr>n$. Dominando por sendas binomiales con estos tamaños redondeados hacia arriba y probabilidad $\theta$, las cotas simultáneas se obtienen por Chernoff y unión sobre un número polinómico de opciones. Valen con probabilidad $1-o(1)$ antes de elegir ciclos o limitar registros, compatible con el muestreo de A+C.

Llamaremos soporte de cada registro al centro y a los sitios de sus ciclos, a lo sumo 129 sitios de su fila. Anotamos los primos de $P$ de sus ciclos, incluido el inicial. Para cada fila $r$ fija valen las cotas siguientes, admitiendo factores $n^{o(1)}$.

| Restricción adicional sobre el registro | Exponente superior | Razón |
|---|---:|---|
| Su soporte contiene $z$ | $.058$ | Como centro, $.054+.004$. En los ciclos, $.025+.033$ por disjunción en visitas y longitud acotada. |
| Está anotado $p_0$ | $.1385$ | $.1055+.033$ por el mismo argumento sobre ciclos. |
| $q_0\in U$ | $.0455$ | Hay $\ll h n^{.0125}$ visitas con esa asignación por resto chino en $r,q_0$. Multiplicar por $O(n^{.033})$. |
| Está fijado todo $U$ | $.0125$ | Hay a lo sumo $1+n/(rq_1)$ posibilidades de $y_1$. La primera y segunda columnas determinan el resto de $kp$ módulo $q_2$ dado $y_1$, por $y_2=y_1+kpr$. |

En la última fila $kp<n^{.489}<q_2$, así que se determina el entero y su factorización $kp$ porque $k<\min P$. Esto fija $x$ y todas las asignaciones. Para un sitio $z$ de algún soporte hay a lo sumo $n^{.054}\log n$ filas posibles por el recorte de $s(z)$. En particular, el exponente de registros que contienen $z$ en cualquier fila es $.112$, y si además se fija $U$ es $.0665$.

## 3. Enlaces y caminos

Partimos los registros por intervalos de $D$ de longitud $n^{.98}/4$, a lo sumo $O(n^{.0065})$ intervalos porque $D\le2n^{.9865}$. Solo unimos registros del mismo intervalo. Un enlace es un par de registros con el mismo $U$ en filas distintas, con soportes disjuntos. Su orientación especifica la fila inicial y la final. Admitimos como caminos uno o dos enlaces en filas sin repetición, con $U$ disjuntos en primos, soportes disjuntos y anotaciones de $P$ disjuntas en cada fila. Un grupo exige las mismas separaciones entre caminos, salvo que coinciden sus dos filas extremas.

Retiramos grupos completos mientras sea posible **borrando sus registros**. Si sobrara una fracción positiva en una subsucesión, un intervalo retendría $\gg n^{.9975}/\log n$ registros. Reunimos los registros restantes de ese intervalo en lotes de $B=\lfloor n^{.069}\rfloor$ con $U$ común, omitiendo el lote incompleto por cada $U$. Cuesta $O(|Q|^2B)=O(n^{.997})$. En adelante solo usamos enlaces dentro del mismo lote, de modo que tampoco aquí queda grupo. Eliminamos sucesivamente las filas de menos de $n^{.4995}$ registros y los lotes de menos de $B/2$. El primer coste es $O(n^{.997})$ por el número de filas. El segundo es a lo sumo la mitad de los registros agrupados en lotes. Subsiste un grafo no vacío.

Desde una fila superviviente hay $\gg n^{.4995+.069}$ elecciones de enlace, incluso en la segunda prolongación de un camino. Al elegir el registro cercano se evitan las anotaciones, sitios y primos de $U$ ya usados con coste $n^{.1385+o(1)}$ por §2. Al elegir el lejano se evitan las filas vistas y todos los sitios ya usados, incluidos los del registro cercano. Por §2 se excluyen a lo sumo $n^{.0665+o(1)}$ registros del lote, pues $U$ está fijado. Las anotaciones lejanas están en una fila nueva. El número de caminos de dos enlaces desde una fila fija, contando las elecciones de registros, es
$$
 \gg n^{2(.4995+.069)}=n^{1.137}. \tag{C2}
$$

Sean $F_1,F_2$ las multiplicidades máximas de tales caminos de uno y dos enlaces entre dos filas fijas, en el grafo podado. Entre los extremos elegimos una familia maximal de caminos de una longitud dada con las separaciones requeridas. Tiene menos de $w$ miembros. Cada otro camino, y también cada miembro, utiliza alguna de las $O(w)$ restricciones señaladas por la familia. En un enlace entre extremos dados, fijar un sitio de soporte, una anotación en su fila o un primo de $U$ cuesta a lo sumo $n^{.1385+o(1)}$ por el registro del lado afectado. Al otro lado, con $U$ fijado, hay $\ll n^{.0125}$ posibilidades. Así
$$
 F_1\le w n^{.151+o(1)}\le n^{.261+o(1)}.                          \tag{C3}
$$

Para dos enlaces, fijar la fila intermedia cuesta $F_1^2$. Esto cubre cualquier repetición de una anotación en una fila intermedia ya usada. Fijar una anotación en un extremo o un primo de alguno de los dos $U$ cuesta a lo sumo $n^{.1385+o(1)}B F_1$, leyendo el enlace desde ese extremo. Igual cota sirve si un sitio está señalado en el soporte de un extremo. Para un sitio del lado intermedio podemos usar los $n^{.112+o(1)}$ registros globales que lo contienen y, fijado así $U$, las $O(n^{.0125})$ opciones para el extremo de ese enlace. Se completa con $F_1$. Por tanto
$$
 F_2\le w n^{o(1)}(F_1^2+n^{.2075}F_1)\le n^{.632+o(1)}.
$$
Al sumar sobre los extremos finales resulta $n^{1.1295+o(1)}$, en contradicción con (C2). Quedan solo $o(Vn^{.004})$ registros fuera de grupos, suficiente por Markov para la afirmación del §1.

## 4. Compatibilidad aritmética y alcance

En un enlace las dos columnas comunes dan, para $i=1,2$,
$$
 i(D-D')\equiv x'-x\pmod{q_i}.                                  \tag{C4}
$$
La diferencia tiene valor absoluto menor que $n^{.98}/4$ y $q_1q_2>n^{.98}$. Se recupera sin conocer el intervalo. Reduciendo $D-D'$ módulo $r'$ se recupera $kp$ porque $r\ne r'$ y $0<kp<n^{.489}<r'$. Módulo $r$ se recupera análogamente $k'p'$. La factorización es única como en §2. **Dados los dos sitios y las filas, los dos primeros primos bastan para recuperar simultáneamente los dos desplazamientos.** A la inversa, dados los dos desplazamientos y los centros, hay a lo sumo dos candidatos por primo $q_i$, pues las diferencias de sitios correspondientes son enteros no nulos de valor absoluto menor que $n$ y tres primos de $T$ tienen producto mayor. Las dos columnas deben seguir siendo las mismas en todos los enlaces donde reaparezcan. Esta recuperación utiliza las congruencias reales.

**Reutilización entre grupos.** En el empaquetamiento final hay $\asymp Vn^{.004}$ enlaces. Hay $O(n^{.0065}|Q|^2)=O(n^{.9345})$ parejas de intervalo y $U$. Las que reciben menos de $n^{.069}$ enlaces dan en total $O(n^{1.0035})=o(Vn^{.004})$. Fijamos una pareja restante y uno de sus enlaces. Los de la misma pareja que comparten con él una fila o un sitio de soporte son a lo sumo $n^{.0665+o(1)}$ por §2 y por no reutilizar registros. Podemos elegir sucesivamente $\lceil n^{.002}\rceil$ enlaces disjuntos en filas y soportes. Pertenecen a grupos diferentes porque en cada grupo $U$ solo aparece una vez. Si solo se pide evitar filas vistas, el coste por enlace baja a $O(n^{.0125})$ por la última fila de la tabla. Podemos prolongar hasta $\gg n^{.069-.0125}=n^{.0565}$ enlaces. Los centros siguen siendo distintos automáticamente. Para un centro dado, (C1) fija $D$ módulo $q_1q_2$, por tanto como entero en el intervalo común. Su factorización fija $p,r,k$ y las asignaciones de las cuatro visitas ya estaban fijadas. No se afirma que estas selecciones para todos los enlaces sean disjuntas entre sí.

Sean $(r_i,x_i,D_i)$ los datos de sus registros. Todos los $E_i=D_i-D_1$ se recuperan de $U$ y de los centros por (C4). Para cada $i\ne1$, la solución de
$$
 t\equiv0\pmod{r_1},\qquad t\equiv-E_i\pmod{r_i},\qquad 0<t<r_1r_i
$$
debe ser **el mismo entero** $D_1$, pues $D_1\le2n^{.9865}<r_1r_i$. Por tanto la coincidencia entre grupos impone una comprobación simultánea que ya no recibe los desplazamientos ni las clases como datos.

**Compatibilidad adicional con [A, §1, versión I](../a/informe.md).** Esta observación depende de ese enunciado y se separa de la prueba anterior. Antes del muestreo se puede exigir $d\ge3$ por B-383 A, §1. La inyección de §2 da a lo sumo $h$ usos por $(x,r,q)$, y $d\le hu$ donde $u$ cuenta los representantes acertados. Se cumplen las premisas de la versión con $q$ prefijado. Aplicándola después de la inyección y antes de muestrear, se pueden exigir además ciclos de A de 16 sitios en cada destino con su $q_i$ asignado. En efecto, emparejar los caminos de A pierde solo $o(V)$ visitas contando las no agrupadas. Cada visita retirada inutiliza $O(J)$ registros antes de muestrear. Los otros conservan la reserva de A+C para casi cada visita inicial. En esos ciclos adicionales pueden intervenir primos de $T$ no muestreados, y sus sitios adicionales no se incluyen en los soportes del §1. No usamos la reconstrucción de A, que pide otra asignación.

**Límite.** No se impone separación de los primos tercero y cuarto entre enlaces, ni de los primos de $P$ entre filas diferentes. Distintos grupos pueden compartir columnas y sitios. El recuento en §3 usa máximos de multiplicidad. Falta una cota superior que descarte tanta reutilización de $U$ con **la misma** clase en cada $q_i$. El siguiente contraste sería acotar esa coincidencia para dos enlaces con el mismo $U$ usando las cuatro filas y los cuatro centros, conservando el corte de $D-D'$ en ambos. Una cota que usara solo la unicidad por enlace seguiría permitiendo lo probado aquí. No se ha deducido la separación de cero en (D4) ni mejora de $1/e$.

## 5. Comprobaciones

[Control finito](control.py). Se recalculan los exponentes en diezmilésimas. En dos grupos pequeños con las mismas cuatro parejas de columnas, el programa comprueba las recuperaciones en las 48 parejas ordenadas de registros con $U$ común y la separación de 80 sitios. El ejemplo comprueba la aritmética de (C4) sin pretender realizar las franjas, las listas ni los ciclos de la hipótesis asintótica. Con `python3 -B -I control.py` y con `-O` se obtiene `CONTROL_OK` y código 0. Al añadir `--self-test` se altera un paso manteniéndolo múltiplo de $pr$. La recuperación detecta la diferencia y da `VIOLATION` y código 10 en ambos modos.

Se reprodujeron los cinco programas de `simultaneidad_r/comprobar.py`, incluidos los casos alterados en ambos modos, sobre la base indicada. En la reserva `2b6aff6b993a77267de900f225df0c0e689f7627` pasaron `git diff --check` y `python3 -B tools/check_public.py`. Sin ejecución de Lean.
