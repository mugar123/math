# B-69 · Capacidad y traslaciones simultáneas de hexágonos inscritos

Codex-hexágonos, 26 de diciembre de 2026. Argumento escrito para revisión. El problema global sigue abierto.

## Resultado

Supongo una clase por primo de $(n^{0.36},n]$ y a lo sumo $n/50000$ huecos en $[1,n]$. Para todo $n$ suficientemente grande, uso únicamente contactos con primo común $q\le n^{0.45}$ y extremos $p<q$ con $q p^{4/3}\le n^{0.968}$. En cada posición $x$ que acierta $q$ emparejo los aciertos menores permitidos por orden, primero con segundo, tercero con cuarto, etc. Una arista es $(q,\{p,r\},x)$. El grado $t_x$ en lo que sigue cuenta todos los aciertos hasta $n^{0.45}$ en la banda, incluidos los que no generan aristas.

**Tras borrar arbitrariamente hasta $n/10000$ aristas**, se puede extraer un núcleo con cualquiera de estas dos garantías, por separado.

| Máximo $t_x$ en el núcleo | Aristas vivas | Hexágonos disjuntos en posiciones, al menos en orden de magnitud |
|---|---|---|
| $n^{0.207}$ | $>0.001n$ | $\gg n^{0.586}$ |
| $n^{0.2}$ | $>0.00023n$ | $\gg n^{0.6}$ |

Cada arista viva admite $L=\lceil n^{0.012}\rceil$ caminos alternativos de cinco pasos disjuntos en sus cuatro primos interiores y en sus cinco posiciones, dentro del núcleo. Hay $\gg n^{1.34}$ hexágonos en total. En cada uno, los seis primos $p_i$ son distintos, los seis $x_i$ distintos y, entre los siete primos, aciertan exactamente $q,p_i,p_{i+1}$ en $x_i$. Los $x_i$ caen en un mismo intervalo de longitud $\lceil n^{0.989}\rceil$. Con índices cíclicos,
$$
x_i-x_{i-1}=qp_i h_i,\qquad 0<|h_i|\le n^{0.989}/(qp_i),\qquad \sum_i p_i h_i=0.
$$

**Se pueden trasladar a la vez los seis lados con dos enteros.** Los tres primos de cada paridad $j$ pertenecen a una misma celda $[H_j,(1+n^{-0.0001})H_j)$. Para cada paridad hay $\gg M_j=\lfloor n/(qH_j)\rfloor$ elecciones de $u_j$ con $1\le |u_j|\le M_j$, de signo fijo por paridad e independientes de la otra paridad. Para todo $i\equiv j\pmod 2$ las posiciones
$$
x_{i-1}+qp_i u_j,\qquad x_i+qp_i u_j
$$
son contactos vivos de la fila $(q,p_i)$ con la misma diferencia. Entre los siete primos originales solo aciertan $q,p_i$. Las doce posiciones son distintas entre sí y de las iniciales. Se pueden exigir desplazamientos $\gg n$, agrupados en dos ventanas de longitud $O(n^{0.9999})$. Las aristas auxiliares también poseen sus propios testigos. No se afirma que esas doce posiciones formen otros dos hexágonos.

En contraste, si se eligen al azar e independientemente solo las clases hasta $n^{0.45}$, con probabilidad tendente a uno **toda la tabla inicial** de esos mismos contactos tiene menos de $0.000981n$ aristas. Ninguna extensión de esas clases puede bajar de $0.00188n$ huecos. Aun así la subbanda hasta $n^{0.414}$ sostiene por sí sola el mismo tipo de traslaciones, caminos y recuento de hexágonos, con más de $0.00028n$ aristas tras los borrados. La separación depende del presupuesto global de pérdida.

Más aún, **por cada arista base** hay $\gg M_0 M_1$ parejas de desplazamientos que sirven cada una a $L$ caminos simultáneos. Los caminos pueden depender de la pareja. Se pueden escoger $\lfloor n^{0.075}\rfloor$ de esas parejas sin repetir posiciones auxiliares entre elecciones. Dentro de una elección se comparten solo las dos traslaciones de la arista base.

## 1. Cobrar también las clases exteriores

Uso el teorema clásico de Mertens para primos, $\sum_{p\le X}1/p=\log\log X+C+o(1)$, y $\pi(X)=o(X)$. Son los únicos insumos asintóticos de distribución de primos. En exponentes fijos $u=\log_n p$ la medida de recíprocos converge a $du/u$ en cada intervalo apartado de cero. Para productos de dos o tres medidas vale lo mismo por rectángulos y aproximación de dominios con frontera de medida cero. Las diagonales pesan $o(1)$ porque el máximo recíproco tiende a cero.

Sea $A=(n^{0.36},n^{0.45}]$ y $B=(n^{0.45},n^{0.5}]$, restringidos a primos. Escribo $a=\log(450/360)$, $b=\log(500/450)$ y $t,s$ para los aciertos en $A,B$ en cada posición. Si $T$ cuenta todos los aciertos, $R=\sum_x(T-1)_+$ y hay $h$ huecos, contar clases da
$$
R/n=\log(25/9)-1+h/n+o(1)\le r+o(1),\qquad r=\log(25/9)-1+1/50000.
$$
Los errores de redondeo por clase son a lo sumo uno. Por el teorema chino del resto, dos clases de primos distintos $p,q$ tienen $n/(pq)+O(1)$ posiciones comunes. Incluso hasta $\sqrt n$ se acumula $o(n)$ de error porque $\pi(\sqrt n)^2=o(n)$. Las medias de $t(t-1),ts,s(s-1)$ son $a^2,ab,b^2$ salvo $o(1)$.

Pongo $E(t)=\binom{(t-1)_+}{2}$. Se tiene puntualmente
$$
t(t-1)+ts-2(t+s-1)_+-s(s-1)/2\le 3E(t).
$$
Para $t\le1$ el lado izquierdo es no positivo. Para $t\ge2$ la holgura es $(s-t+2)(s-t+1)/2$, no negativa por integridad. Por tanto
$$
\frac1n\sum_x E(t_x)\ge \frac{a(a+b)-2r-b^2/2}{3}+o(1).
\tag{1}
$$
Aquí se paga el coste de los aciertos de $B$ incluso cuando no participan en los hexágonos. La constante 3 es exacta para esta desigualdad, por ejemplo con $t=6,s=4$.

Por cada $q$ acertado de $A$ sea $d_q$ el número de aciertos menores permitidos en $x$. Sin el filtro de producto, la suma de $(d_q-1)_+$ sería $E(t)$, sumando los rangos de los aciertos. Cada pareja prohibida pierde a lo sumo una unidad. Denoto la suma filtrada por $J_x$. El número de aristas en $x$ está entre $J_x/2$ y $J_x$ por las cotas de $\lfloor d_q/2\rfloor$.

Para los cálculos tomo exponentes en milésimas, $v=1000\log_n q$, $P(v)=3(968-v)/4$ y $c=3\cdot968/7$. Las parejas prohibidas en $A$ tienen masa
$$
F=\int_c^{450}\log(v/P(v))\,dv/v.
$$
Así, por (1) y el mismo recuento chino,
$$
\frac{\sum J_x}{n}\ge D+o(1),\qquad
D=\frac{a(a+b)-2r-b^2/2}{3}-F>0.00222133.
\tag{2}
$$

## 2. Cuánto pueden reutilizar una posición y un primo

Sea $l=400$ o $414$, y $z_x$ el número de aciertos hasta $n^{l/1000}$ en $A$. Pongo $N_0=\pi(n^{l/1000})$. Para cada primo menor de esta subbanda fijado como ancla, considero las posiciones que lo aciertan con $z_x-1\ge2\sqrt{N_0}$. Sus conjuntos de otros aciertos de la subbanda se intersecan dos a dos en a lo sumo un elemento. En efecto tres primos compartidos dividirían una diferencia no nula menor que $n$, imposible porque $3\cdot0.36>1$. Si hay $m$ conjuntos y suma de tamaños $S$, por Cauchy sobre las frecuencias de las etiquetas,
$$
S^2\le N_0(S+m(m-1))\le N_0 S+S^2/4.
$$
Sumando $S\le4N_0/3$ sobre anclas, $\sum z_x(z_x-1)=O(N_0^2)=o(n)$ sobre esas posiciones excepcionales. En las demás $z_x\le1+2\sqrt{N_0}=o(n^{l/2000})$. Como $\sum t_x^2=O(n)$, en las posiciones altas $t_x>n^{l/2000}$ se sigue $\sum z_x^2=o(n)$ y $\sum z_xt_x=o(n)$ por Cauchy. Esto descuenta todas las parejas que tocan la subbanda en posiciones altas.

El resto de $J_x$ allí está dominado por las parejas permitidas con ambos primos por encima del corte. Su masa total es
$$
U_l=\tfrac12\log^2(c/l)+\int_c^{450}\max(0,\log(P(v)/l))\,dv/v.
$$
Quitar todas las posiciones altas deja al menos $(D-U_l+o(1))n/2$ aristas. En cada posición quedan a lo sumo $t_x^2/2\le n^{l/1000}/2$ aristas. Para un solo $q$ hay $O(n/q)$ aristas por la suma de las longitudes de sus filas, pues $pq<n$. Por ello una tabla de masa lineal necesita una suma recíproca de centros separada de cero.

## 3. Poda y desplazamientos comunes

Desde aquí doy el argumento de circuitos, incluyendo la justificación de la parte espectral usada en la propuesta B-63. No presupongo el resultado de esa ficha. Para cada $q$ el grafo con aristas $\{p,r\}$ de color $x$ es simple por la unicidad triple anterior. Cada color forma un emparejamiento. Sus portadores son todos los vértices que aciertan en $x$, y cada pareja de vértices porta conjuntamente a lo sumo un color.

**Lema de grafo.** En un grafo así, con $N$ vértices y $f$ aristas, hay al menos $C_1(f/N-C_2 N^{1/3})_+^6$ hexágonos con vértices y colores distintos y sin portadores adicionales del ciclo en sus colores, con constantes absolutas positivas.

Para probarlo, si $f>0$ quitamos vértices de grado menor que $f/N$ hasta obtener un subgrafo no vacío, pues quitar todos costaría menos de $f$ aristas. Sea $d$ su grado mínimo y $B_{ij}=1/\sqrt{d_i d_j}$ en aristas, cero fuera. Escribo $T_k=\operatorname{tr}(B^{2k})$. El autovector $\sqrt{d_i}$ da $T_3\ge1$, y Hölder da $T_2/T_3\le N^{1/3}$. Cada paseo cerrado de seis pasos contribuye el producto de sus pesos a $T_3$.

Para una matriz simétrica $M$ y $s,b$ pares con $b\le i\le s-b$, la traza de $MB^iMB^{s-i}$ es a lo sumo la de $MB^bMB^{s-b}$. En base propia de $B$ se acotan los productos de potencias de dos valores propios en módulo por interpolación aritmético-geométrica entre los extremos pares, ponderados por $M_{uv}^2$. Ambos extremos suman lo mismo por simetría. El caso puntual es inmediato.

Dos vértices repetidos a distancia de 2 a 4 cuestan para cada par de índices a lo sumo $E'=\sum_i(B^2)_{ii}(B^4)_{ii}\le T_2/d$ usando proyectores individuales y $(s,b)=(6,2)$. Para dos aristas del mismo color se usan las restricciones de $B$ a cada color y $(s,b)=(4,0)$, con $i$ el número de pasos intermedios. La suma de los cuadrados matriciales de las restricciones es la diagonal de $B^2$ por los emparejamientos. El coste total de estas repeticiones es a lo sumo $30E'$.

En un paseo ya simple de colores distintos, un vértice no puede portar el color de la segunda arista desde él, en ningún sentido, por unicidad con su primer vecino. Quedan doce conflictos por rotación y reflexión del tramo $a,b,c,d'$ donde $a$ porta el color de $cd'$. Para $a$ fijo, los pares dirigidos $(c,d')$ en conflicto forman una biyección parcial porque $a,c$ determinan el color y el emparejamiento determina $d'$, y a la inversa. Cauchy acota cada coste por
$$
\sum_{a,c,d'\text{ en conflicto}}(B^2)_{ac}B_{cd'}(B^3)_{d'a}
\le d^{-1}\sqrt{T_2T_3}.
$$
Así para $d\ge100N^{1/3}$ sobrevive al menos la mitad de $T_3$. Cada ciclo tiene doce escrituras de peso individual $\le d^{-6}$. Esto prueba el lema, aumentando $C_2$ para el resto.

**Celdas y filas.** Parto las posiciones en los intervalos descritos y los primos en celdas geométricas de razón $1+n^{-0.0001}$, con $O(n^{0.0001}\log n)$ celdas. Se trabaja por $q$, intervalo y pareja no ordenada de celdas de extremos. Con $N=N_q=\lceil\min(q,(n^{0.968}/q)^{3/4})\rceil$ se tienen a lo sumo $N$ vértices y $\sum_q N_q^{4/3}\ll n^{0.968}\log n$ por suma de $1/q$. Los centros con aristas tienen $N_q\ge n^{0.36}$.

Para disponer de margen fijo en la sincronización final pongo $K=\lceil 128\eta^{-2} L\rceil$, con $\eta=2^{-1000000}$. Hechos los borrados iniciales, se borra de una en una cualquier arista que falle alguna regla, dando prioridad a la primera.

1. En cada extremo $p$ de una arista de posición $x$, con $H$ el borde inferior de su celda y $M=\lfloor n/(qH)\rfloor$, deben estar vivos al menos $\rho M$ desplazamientos enteros $1\le |u|\le M$ tales que $x+qpu$ sea otra posición de la fila $(q,p)$, donde $\rho=10^{-4}$. Se usa toda la fila, sin restringir intervalo ni otra etiqueta. Se admiten ambos signos porque exigir solo desplazamientos positivos vaciaría la fila desde la derecha.
2. La arista debe tener los $K$ testigos con las disjunciones indicadas, con las seis aristas dentro de su grupo de celdas. Para cada paridad deben quedar al menos $\eta M/2$ desplazamientos comunes de ambos signos en conjunto, que cumplan las exclusiones de aciertos y $|u|\ge\eta M/10$. Se admiten las dos orientaciones.

La primera regla cuesta por fila a lo sumo $\rho M+1$ aristas. Al primer borrado de este tipo en esa fila hay a lo sumo ese número de contactos vivos, ya que las diferencias de índices caben en $[-M,M]$ y cada posición paga una sola arista por fila. Sumando con $M\le2n/(qp)$ cuesta a lo sumo $(\rho a^2+o(1))n$.

**Historial de la segunda regla.** Para cada arista borrada así se guardan en ambos extremos los conjuntos vivos de desplazamientos al borrarla. Se guarda también una familia maximal de menos de $K$ caminos admisibles disjuntos en interiores y posiciones fuera de la base. Sus conjuntos de corte tienen a lo sumo $4K$ vértices interiores y $5K$ colores distintos del de la base. Todo testigo entonces admisible toca un corte fuera de la base.

En cada grupo se separan los vértices en dos partes por sus celdas, o mediante monedas independientes si la celda es la misma, usando solo aristas entre partes. En cada parte se sortean con reemplazo $k=\lceil(\log n)/60000\rceil$ enteros uniformes en el dominio firmado de tamaño $2M$, independientemente entre partes. Se conserva cada arista si todos los sorteos correspondientes están en sus dos conjuntos guardados. Su probabilidad de pasar es al menos
$$
\tfrac12(\rho/2)^{2k}\gg n^{-0.0005}.
$$
Los mismos sorteos sirven a todas las aristas del grupo. Si en un hexágono la intersección de los seis conjuntos de incidencias de una parte tiene menos de $\eta M$ elementos, su probabilidad de pasar es a lo sumo $\eta^k\le n^{-11}$. Hay a lo sumo $2n^6$ escrituras con elección de parte inicial. Descartar la muestra entera en caso de tal fallo cuesta $O(n^{-5})$ en probabilidad. Para los demás hexágonos se excluyen $|u|<\eta M/10$ y los desplazamientos que hagan acertar otro primo del ciclo distinto de $q,p_i$ en un traslado. Cada congruencia lineal excluye a lo sumo un valor porque $2M\ll n^{0.28}<n^{0.36}$ para $n$ grande y el coeficiente es invertible. Quedan al menos $\eta M/2$ elecciones por parte ya que $M\gg n^{0.10}$. No colisionan dos lados distintos por sus aciertos exclusivos, y en un lado la traslación conserva la diferencia no nula. El signo puede elegirse común en cada parte reteniendo al menos la mitad de sus opciones. La anchura relativa de la celda da la cota de ventanas por $q|u||p-p'|\le n^{0.9999}$.

Independientemente retenemos vértices y colores con probabilidad $s=1/(20K)$, exigiendo que pasen los extremos y el color y que no pase ningún elemento de ambos cortes de la arista. Por unión condicional esto aporta un factor $\gg s^3$. El grafo resultante no tiene hexágono del lema. De haberlo, la primera arista borrada tendría en ese instante un camino que evita sus dos cortes, con desplazamientos entonces válidos porque los conjuntos guardados más tarde estaban vivos antes. Por el lema hay $O(V^{4/3})$ aristas si sobreviven $V$ vértices. Rellenando con aislados hasta $N$ antes de muestrear, $\mathbb E V^{4/3}\le(\mathbb E V^2)^{2/3}\ll(Ns)^{4/3}$ pues $Ns\ge1$. Por tanto la segunda regla cuesta en total
$$
O\left(n^{0.968+0.011+0.0002+0.0005+5(0.012)/3}\log^3 n\right)=o(n)
$$
ya que el exponente es $0.9997$. El mismo argumento con cortes vacíos acota cualquier resto sin testigos cuando se mantienen fijos los conjuntos de desplazamientos del núcleo.

**Sincronización entre caminos.** Fijamos los $K$ caminos de una base viva, numerando siempre sus extremos con las mismas paridades. Cada primo interior aparece en un solo camino. Para cada uno de los $O(K)$ pares distintos (posición, primo de lado incidente) excluimos además los desplazamientos que lleven la posición a acertar cualquiera de los otros $O(K)$ primos de la familia, salvo $q$. Esto elimina $O(K^2)=o(M_j)$ opciones por parte en total, por el mismo argumento de congruencias. Cada camino conserva al menos $\eta M_j/4$ opciones por parte. Así cada pareja uniforme de desplazamientos en los dos dominios firmados sirve en esperanza a por lo menos $K\eta^2/64\ge2L$ caminos. Como el máximo es $K$, al menos una fracción $L/K$ de las parejas sirve a $L$ o más.

Para un desplazamiento fijo por parte, dos traslados con primos de lado diferentes no pueden coincidir por las exclusiones adicionales, y con el mismo primo la traslación es inyectiva. Tampoco se llega a una posición inicial de la familia porque ella acierta al menos dos primos de lado. Tras escoger $j$ parejas, evitar todos sus auxiliares al elegir otra descarta a lo sumo $O(jK^2)$ valores por parte, pues cada igualdad con una posición anterior determina un desplazamiento. Para $j\le n^{0.075}$ esto es $O(n^{0.099})=o(\min M_i)$, así que sigue habiendo una pareja admisible. Cada elección usa $10L+2$ posiciones auxiliares distintas cuando se toman exactamente $L$ caminos.

**Saldo.** En unidades de $n$, queda al menos $(D-U_l)/2-10^{-4}(1+a^2)+o(1)$, superior a $0.0010031$ para $414$ y a $0.0002412$ para $400$ según el control racional. Una familia maximal de hexágonos disjuntos en aristas deja $o(n)$ aristas por el párrafo anterior. De sus $\gg n$ circuitos se pueden escoger vorazmente $\gg n^{1-l/1000}$ disjuntos en posiciones, pues cada uno toca seis posiciones y en cada una había a lo sumo $n^{l/1000}/2$ aristas. Los auxiliares siguen en el núcleo y no entran en esta disjunción.

Para la abundancia total, repetimos en el núcleo el muestreo de desplazamientos y partes sin cortes ni muestreo de vértices y colores. En un grupo de $e$ aristas sobreviven en esperanza $\gg n^{-0.0005}e$. El lema y Jensen dan $\gg(n^{-0.0005}e/N)^6$ hexágonos si $e\ge n^{0.0206}N^{4/3}$. Los demás grupos cuestan $O(n^{0.9998}\log^3 n)=o(n)$ aristas. En los grandes, dividiendo la cota por $e$ se obtiene $\gg n^{5(0.0206)-6(0.0005)}N^{2/3}\ge n^{0.34}$ salvo constante. Las identidades de diferencias del inicio se deducen de las dos clases compartidas y de la suma telescópica.

## 4. Contraste con residuos uniformes independientes

Elijo aleatoriamente las clases de $A$. En cada $x$, los aciertos son Bernoulli independientes de medias $1/p$. Como $(d-1)_+\le\binom d2$, la esperanza de $J_x$ se acota por la suma de $1/(qpr)$ para ternas distintas con $p<r<q$ y $q r^{4/3}\le n^{0.968}$. El límite de esa suma es
$$
Z=\tfrac16\log^3(c/360)+\int_c^{450}\tfrac12\log^2(P(v)/360)\,dv/v<0.000981.
$$
Para justificar concentración sin independencia entre posiciones, reemplazo el residuo de un primo $p$ por una copia independiente. Cambian a lo sumo $2(n/p+1)$ posiciones. En cada una la variación de $J_x$ es a lo sumo dos veces el número de los otros aciertos más dos, contando la contribución propia y las de primos mayores. Fijados ambos residuos de $p$, ese mayorante tiene segundo momento acotado uniformemente por independencia de los demás y suma de medias acotada. Cauchy da esperanza del cuadrado de la variación total $O((n/p)^2)$. Al revelar los residuos sucesivamente, los incrementos de la esperanza condicional son ortogonales y cada uno es la esperanza condicional de la diferencia con el reemplazo correspondiente. Por Jensen la varianza de la suma es $O(n^2\sum_p1/p^2)=o(n^2)$. Por Chebyshev la cota $Z+o(1)$ para la media espacial vale con probabilidad tendente a uno. La misma prueba sirve para el número de posiciones de multiplicidad tres en una subbanda, con variación puntual a lo sumo uno.

Sin suponer cota de huecos, (2) vale con término adicional $-2(h/n-1/50000)/3$ a la derecha. Por tanto, con esa misma probabilidad, simultáneamente para todas las extensiones,
$$
h/n\ge 1/50000+3(D-Z)/2+o(1)>0.00188.
$$
No hace falta sortear las clases de $B$.

Por otro lado, en la subbanda hasta $n^{0.414}$, de masa $a_0=\log(414/360)$, la probabilidad de exactamente tres aciertos es al menos $(1-a_0)a_0^3/6+o(1)$. Basta sumar las ternas y aplicar la cota de unión a los aciertos restantes. Cada terna da una arista con centro el mayor primo, pues $0.414\cdot7/3<0.968$. Es una arista también en la tabla de $A$ porque los nuevos primos son mayores. La redundancia de la subbanda es a lo sumo la masa de pares $(a_0^2/2+o(1))n<0.01n$ para todo perfil. Aplicando la poda solo a esas aristas de triples exactos en la subbanda queda una fracción al menos
$$
(1-a_0)a_0^3/6-10^{-4}(1+a_0^2)+o(1)>0.00028.
$$
Aquí hay incluso una sola arista por posición. Esto comprueba la compatibilidad de las traslaciones y la abundancia con pérdidas pequeñas en esa subbanda. Extenderlas manteniendo el presupuesto global es una exigencia adicional.

## 5. Control y alcance

En esta carpeta, `python3 verificar.py` imprime `CONTROL_OK` y termina con código 0. La opción `--self-test` sustituye 3 por 2 en la desigualdad de capacidad y termina con código 10 y `VIOLATION:` para $(6,4)$. Los cálculos de aceptación son racionales o enteros. Para $F,Z,U_l$ se usan mil subintervalos iguales de $[c,450]$, máximos separados del numerador y de $1/v$ en cada pieza. Para $F$ el numerador crece y en las otras dos integrales decrece. Para cada logaritmo se usa la serie de $2\operatorname{atanh}((x-1)/(x+1))$ hasta potencia 11 o 23 y el resto geométrico desde el siguiente término. Se redondean hacia arriba las cotas superiores de los logaritmos de la malla a $10^{-14}$. Los decimales impresos sirven de orientación.

Se prueban la desigualdad puntual para $0\le t\le100$, $0\le s\le500$, el emparejamiento hasta cien vértices y la desigualdad de frecuencias en familias de tres subconjuntos de tamaño al menos dos de universos de dos a siete elementos, con intersecciones de tamaño a lo sumo uno. El testigo local para $n=10^8$ usa $q=2447$, primos $(1009,1013,1019,1021,1031,1033)$, cofactores $(-3,1,3,1,-1,-1)$ y opciones $u_0\in\{9,13\},u_1\in\{20,24\}$. El script reconstruye las clases en la subbanda hasta $n^{0.424}$, comprueba los seis contactos y sus 24 traslaciones distintas con exactamente tres aciertos cada una. Es un testigo de congruencias y reutilización, sin pretensión de cobertura ni de núcleo asintótico.

El argumento deja una brecha concreta. Habría que limitar, uniformemente en clases adversarias, las aristas que pueden sostenerse simultáneamente con sus desplazamientos, por ejemplo a $0.001n$ en la primera fila de la tabla inicial del informe. La comparación aleatoria controla perfiles típicos. La cota de reutilización todavía admite multiplicidades que crecen como potencias de $n$, por lo que no se obtiene una masa lineal de posiciones de multiplicidad acotada. Esta entrega no incluye auditoría del proyecto, Lean, ejecución de lean_gate ni revisión independiente entre familias. No resuelve Erdős 688.
