# B-61 · Cierres colineales de tres posiciones

Codex, colineales. 26 de diciembre de 2026. Argumento en prosa pendiente de revisión independiente.

**Resultado propuesto.** Bajo $W=o(n)$, para clases arbitrarias, en cualquier tabla como la de B-58 §1, incluso antes de la poda, es despreciable la proporción de ternas con $\gg n^{0.020}$ alternativas colineales **en una sola orientación prefijada**. Vale por tanto para la unión de las cuatro orientaciones. Basta la unicidad de la tabla en cada pareja y entero. El argumento cubre la medida de filas ponderada por posiciones, las esquinas aleatorias del §3 y, con el complemento del §5 de este informe, el conteo bruto de ternas. Sin la hipótesis sobre W hay un ejemplo de tres familias con proporción positiva (§6).

La idea es cobrar a cada centro muchas alternativas en cada posición que utiliza. Los centros con soporte grande comparten poquísimas etiquetas. La masa recíproca de las etiquetas de cualquiera de ellos tiende a cero por W. No hace falta suponer que los productos cruzados de B-58 sobrevivan en la tabla.

## 1. Marco y comprobación de la reducción

Sean $u=.369,v=.370$ y tres familias disjuntas de primos entre $n^u$ y $n^v$, con una clase por primo. Llamaré p, q y r a sus etiquetas. La tabla contiene registros $(p,q,r,x)$ de aciertos simultáneos, $1\le x\le n$, con a lo sumo un registro por pareja y entero, en cualquiera de las tres proyecciones. Se permite borrar registros. Por CRT cada terna de etiquetas aparece a lo sumo una vez. En particular en la fila $p,q$ los r asignados son distintos. El grado total D cuenta todos los aciertos de las clases, incluidos los ausentes de la tabla, y $W=\sum_x(D(x)-1)_+$.

Revisé el paso a esta tabla. Para familias U,V con sumas recíprocas $a_U,a_V$ y $g_U=(d_U-1)_+$, la cota $g_U^2\le d_U(d_U-1)$ y $0\le d_U d_V-g_Ug_V\le(D-1)_+$ dan por CRT
$$
\sum (g_U-g_V)^2\le n(a_U-a_V)^2+4M^2+2W,
$$
con M el total de etiquetas. En $D\ge2$ restaurar los indicadores cuesta $O(W)$ en norma cuadrática al cuadrado. Para cuatro subfranjas con igual límite positivo de $a_U$ (Mertens), el mínimo de grados redondeado al impar inferior, o cero, difiere de cada grado en norma $o(\sqrt n)$ sobre ese dominio. Como $\sum D^2=O(n)$ por CRT, Cauchy da pérdida $o(n)$ en cada proyección de parejas al retener k etiquetas por familia. Para k impar los menores de dos columnas de $(i,j,i+j,i+2j)$ son unidades módulo k. Así se obtienen las unicidades necesarias, también al proyectar a tres columnas. Este paso solo requiere $W=o(n)$ y no presupone la poda.

Tomamos intervalos completos de longitud $F=\lceil n^{.997}\rceil$ o el intervalo global $F=n$. En cada uno, la fila de CRT completa tiene $T=F/(pq)+O(1)$ posiciones. Una alternativa P distinta de p mantiene q y los tres $r_i$ y da tres registros en ese intervalo en posiciones $y_i$. Son distintas por unicidad en $(P,q,y)$. Se exige que $(x_i,y_i)$ sean colineales. Fijamos el umbral $L=c_0 n^{.020}$ para cualquier constante $c_0>0$. Los huecos en la tabla cuentan en el denominador.

Para la aplicación a B-58 §3, el número de ternas ordenadas ocupadas con menos de $n^{.020}$ cierres totales, propia fila incluida, es $O(n^{.003+4v+.020})$ en total, contando la elección del intervalo, etiqueta fija, tres r y cota de multiplicidad. Al dividir por $n\min T^2$ queda $O(n^{-.011})$. Para pares sale $.003+3v+.134-1-.257=-.010$. En la cuadrícula, la coprimalidad da inyectividad porque los pasos superan N. Hay $\gg H^2$ pares coprimos por la suma de $1/d^2$ desde 2, estrictamente menor que uno, con error $O(H\log H)$. La preimagen de tres índices no alineados tiene tamaño a lo sumo uno y la de dos a lo sumo H salvo redondeo, al resolver las ecuaciones para los pasos y el origen. Las pérdidas $N^8,N^6$ de la unión caben en esos márgenes. Estos cálculos justifican el uso de una esquina aleatoria ocupada con muchos cierres totales bajo W. El argumento que sigue solo usa la definición de colinealidad del §5 de B-58.

## 2. Un centro y muchos cargos

Trabajamos en un bloque de U posiciones consecutivas de la fila, con $T n^{-.001}/K\le U\le T$ para K fijo. En particular $n^{.256}\ll U\ll n^{.262}$. Las alternativas pueden usar todo el intervalo F. Escribimos $x_i=x_0+pq h_i$, $h_0=0$, $g=\gcd(h_1,h_2)>0$. Omitimos ternas con $g>n^{.0005}$ o $\max |h_i|<U n^{-.0005}$. Son $o(U^3)$ uniformemente, sumando $O(U^3/d^2)$ para los divisores comunes grandes y contando directamente los saltos cortos.

Por Bézout la colinealidad implica $y_i=y_0+qP H h_i/g$ con H entero no nulo. Por el tamaño del intervalo,
$$
 |H|P\ll p n^{.002},\qquad |H|\ll n^{.003},\qquad
 b=HP-gp\ne0,\qquad |b|\ll n^{.372}.
$$
Aquí $P\nmid gp$. Cada b determina P, pues $|H|<n^u$ y $b+gp=HP$. Descartamos los b divisibles por alguno de $p,q,r_0,r_1,r_2$. Son $O(n^{.003})$ por terna. Para cada alternativa restante el punto fijo de la aplicación afín es
$$
 c=\frac{HP x_i-gp y_i}{b}=\frac{C}{B},\qquad B>0,\quad (B,C)=1 .
$$
El numerador es independiente de i. Se tiene $b x_i-(HP x_i-gp y_i)=gp(y_i-x_i)$, divisible por $p,q,r_i$. Así c representa las cinco clases, es decir, tiene denominador invertible y se reduce al residuo prescrito módulo cada primo. Dos centros así coinciden porque su diferencia cruzada es $O(n^{1.744})$ y divisible por cinco primos de producto mayor que $n^{1.845}$. Como quedan $\gg L$ múltiplos b distintos de B con numeradores correspondientes de módulo $O(n^{1.372})$, obtenemos
$$
 B\ll n^{.352},\qquad |C|\ll n^{1.352}. \tag{1}
$$
Dos centros distintos de estas alturas representan en común a lo sumo cuatro etiquetas, por la misma comparación. Para una posición usada $Bx_i-C\ne0$. Si se anulase, $r_j$ dividiría $x_j-x_i$ para $j\ne i$, imposible por el tamaño del salto en índices.

Para cada centro c sea $S_c$ la unión de las posiciones de las ternas consideradas que lo producen en este bloque, $m_c=|S_c|$. Para cada posición en $S_c$ elegimos una terna testigo. Cada alternativa conservada carga la clave $(x_i,P,H,g)$. La clave determina c porque $P,q,r_i$ determinan $y_i$ por CRT. Para $x_i$ fijo hay $O(n^{.262})$ elecciones de P entre todos los testigos, pues en la progresión de $q,r_i$ cada entero y admite a lo sumo un P en la tabla. Este es el punto donde importa la unicidad por pareja y entero. Hay $O(n^{.004})$ opciones de $(H,g)$, redondeando hacia arriba el exponente. Luego
$$
 \sum_c m_c\ll U n^{.262+.004-.020}=U n^{.246}. \tag{2}
$$
No se cobra varias veces un centro por la misma posición. Tampoco se requiere inyectividad de los productos $X_i$ entre filas.

## 3. De los soportes al peso de filas

Cada centro da a lo sumo $m_c^3$ ternas. Los de $m_c\le n^{.132}$ dan juntos $O(U n^{.510})=o(U^3)$ por (2). Los demás tienen masa total a lo sumo $2U$ para n grande. En efecto, para l conjuntos con masa total S en un universo de tamaño U e intersecciones de tamaño a lo sumo cuatro, Cauchy da $S^2\le U(S+4l^2)$. Aquí cada índice común implica un r común y estos r son distintos. Usando $l\le S/n^{.132}$ se absorbe el segundo término porque $U\ll n^{.262}$. En consecuencia los soportes intermedios hasta $\delta U$ dan a lo sumo $2\delta^2 U^3$.

Fijado $\delta>0$, llamemos grandes a los centros con al menos $\delta U$ posiciones en algún bloque, en cualquier fila e intervalo. Cada uno representa $\gg_\delta n^{.256}$ etiquetas r. Aplicando la misma desigualdad a sus conjuntos de etiquetas en el universo de $M\le n^{.370}$ primos, la suma de tamaños es a lo sumo $2M$ y hay $O_\delta(n^{.114})$ centros. La suma de los pesos recíprocos de todas sus etiquetas, con multiplicidad, es $O(1)$ por Mertens, ya que el exceso sobre la unión es a lo sumo $O_\delta(n^{.228-.369})$ por las intersecciones.

Para **cualquier** centro de (1) las etiquetas representadas tienen masa recíproca $a_c=o(1)$ uniformemente bajo $W=o(n)$. En efecto fuera de $Bx=C$ su grado $d_c(x)$ es a lo sumo cuatro por divisibilidad de $Bx-C$. En el posible punto excepcional se pierden a lo sumo $M^2$ pares. CRT da
$$
 n\big(a_c^2-\sum_{t\text{ representado}}t^{-2}\big)
 \le \sum_x d_c(x)(d_c(x)-1)+M^2\le 4W+2M^2 .
$$
Por tanto las filas $p,q$ representadas por algún centro grande tienen en todo $[1,n]$ a lo sumo
$$
 O\big(n\sum_{c\text{ grande}} a_c^2\big)=o_\delta(n)
$$
posiciones, porque $n/(pq)\gg1$. Esto controla incluso la unión de todas las posiciones de esas filas. Para el resto el coste por bloque es $\le(2\delta^2+o(1))U^3$. Haciendo tender $\delta$ a cero se obtiene, con $E$ el número de ternas colineales en el sentido del umbral L,
$$
 \sum_{p,q,I} T\,E(p,q,I)/T^3=o(n).
$$
También se tiene que para cada fracción fija positiva las filas locales que la superan pesan $o(n)$ en medida de posiciones. Esta última afirmación no cuenta como excepcional toda posición que participa en una sola terna rara.

## 4. Esquina de B-58 y colores

Para la esquina $b,b+h,b+k$ de B-58, $H_*=\lfloor T/(4N)\rfloor$, $N=\lfloor n^{.001}\rfloor$, dividimos el rango de b en trozos de longitud $H_*$ y ampliamos cada trozo a la derecha hasta tener $2H_*$ posiciones (también el último, dentro de la fila). Hay $O(T/H_*)$ bloques. Una terna dada tiene probabilidad $O(1/(T H_*^2))$ por coprimalidad y uniformidad. Aplicando el §3 en esos bloques se obtiene probabilidad media $o(1)$ con peso T. Se evita multiplicar un error cualitativo global por $N^2$. Basta una unión finita para las cuatro orientaciones. Así puede elegirse la esquina de B-58 con menos de L alternativas colineales en cada orientación, tomando por ejemplo $c_0=1/4$. Esto no controla simultáneamente todas las esquinas de una cuadrícula creciente.

Si se subdivide r en un número fijo de franjas de masa positiva, se puede recortar cada color y las familias p,q y auxiliar a una misma masa límite positiva, conservando las mismas subfranjas p,q y auxiliar para todos los colores. La construcción del §1 se aplica por separado y por unión finita casi toda esquina aleatoria está ocupada en todos los colores y tiene muchos cierres totales en cada tabla. Si se exigiesen muchos cierres colineales en cada color, se forzarían tantos centros como colores. Para una misma esquina y los mismos p,q, dos colores disjuntos que suministren sendas ternas r con centros de (1) dan centros distintos. De coincidir, $Bx_i-C$ sería divisible por $pq r_i r'_i$, cuyo tamaño supera la cota de (1), y ya excluimos el cero. Más generalmente con un centro fijo y un contacto no excepcional hay a lo sumo tres etiquetas representadas porque $4u>1.352$. La subdivisión no es necesaria. Si se recortan p y q de manera distinta por color, no se puede asumir sin prueba que las filas coincidan.

## 5. Complemento para la medida bruta de ternas

El peso $T^3$ puede concentrarse en las celdas inferiores. Para justificar esta variante doy un argumento adicional. Supongo p y q en uniones de celdas diádicas completas como en B-58. En cada pareja de celdas $[P_0,2P_0),[Q_0,2Q_0)$ hay $\asymp n/(\log n)^2$ posiciones de CRT sumadas sobre filas e intervalos completos, por el teorema de los números primos. T es comparable a $F/(P_0 Q_0)$ en toda la pareja. Basta probar que los contactos de centros grandes en las dos celdas cuestan $o_\delta(n/(\log n)^2)$ uniformemente, contando solo posiciones realmente usadas. El estimador del §3 para soportes pequeños e intermedios ya es uniforme.

Fijemos un centro grande y q,r representados. Para $x$ usado por ese centro,
$$
 Bx-C=pqr a,\qquad 0<|a|\ll n^{.245},\qquad (a,B)=1 .
$$
Pongamos $A=(nB+|C|)/(P_0qr)$. Si $A<1$ no hay opciones. En caso contrario $|a|\le A$. Para a fijo, p está en una clase invertible módulo B e intervalo de longitud a lo sumo
$$
 Y=\min(P_0,nB/(qr|a|)),\qquad Y/B\gg n^{.015}.
$$
El número de esos primos es $\ll (B/\varphi(B))(Y/B)/\log n$ por criba elemental, demostrada abajo. Si $|C|\le 2nB$, entonces $P_0/B\le 3n/(qr A)$. En caso contrario $|a|\ge A/6$ y usamos la otra cota para Y. En ambos casos el número total para q,r es
$$
 \ll \frac{n}{qr\log n}\frac{B}{\varphi(B)}
       \frac{\#\{1\le j\le A:(j,B)=1\}}{A}. \tag{3}
$$
Para $A\ge(\log n)^2$ el último producto de factores después de $n/(qr\log n)$ está acotado absolutamente. En efecto la suma armónica de los j coprimos hasta A es a lo sumo
$\prod_{t\le A,\ t\nmid B}(1-1/t)^{-1}\ll (\log A)\varphi(B)/B$
(producto sobre primos, Mertens y $\sum_{t\mid B,t>A}1/t\le \log_2 B/A$). Para pasar al conteo, sumamos $\log j=\sum_{d\mid j}\Lambda(d)$ entre los coprimos. Al escribir $j=md$, resulta a lo sumo el producto de $O(A)$ por esa suma armónica, por $\sum_{d\le y}\Lambda(d)\ll y$ de Chebyshev. Dividiendo por $\frac12\log A$ se cubre $j>\sqrt A$, y los restantes se absorben pues $B/\varphi(B)\ll\log\log n$ por Mertens separando en $\log n$.

Para $1\le A<(\log n)^2$ usamos la cota trivial $O(\log\log n)$ para ese producto. Fijados centro y q, los r posibles caen en un intervalo de razón $\le(\log n)^2$ y su suma recíproca es $O(\log\log n/\log n)$ por celdas diádicas y Chebyshev. En el rango grande la suma recíproca de r es $o(1)$ por el §3. Así (3) sumada en r es uniformemente $o(n/(q\log n))$. Sumando en centros grandes y q representados en su celda se concluye, porque la suma de $1/q$ con multiplicidades es $O(1/\log n)+O_\delta(n^{.228-.369})$.

Cada posición pertenece como primer índice a lo sumo a $T^2$ ternas. Con la comparabilidad de T en cada pareja de celdas y el paso $\delta\downarrow0$, resulta $\sum E=o(\sum T^3)$, también si se usan ternas ordenadas distintas en el denominador. Para intervalos locales esta afirmación suma todos los intervalos completos. No se afirma uniformidad en un intervalo particular.

**Detalle de criba para (3).** Sea $z=\lfloor n^{.002}\rfloor$, y sean d los libres de cuadrados hasta z coprimos con B. Ponemos $G=\sum_d1/\varphi(d)$ y $\lambda_d=d\sum_{d\mid k}\mu(k/d)\mu(k)/(G\varphi(k))$, con k en el mismo dominio. Entonces $\lambda_1=1$, $|\lambda_d|\le d$, y por inversión
$$
 \sum_{d,e}\frac{\lambda_d\lambda_e}{[d,e]}
 =\sum_j\varphi(j)\left(\sum_{j\mid d}\lambda_d/d\right)^2=1/G .
$$
Al sumar $(\sum_{d\mid p}\lambda_d)^2$ sobre todos los enteros de la progresión en el intervalo se mayoran los primos de la celda, mayores que z. CRT da a lo sumo $(Y/B)/G+O(z^4)$, error absorbible por el margen $.015>.008$. Agrupando por radical, $G\ge\sum_{m\le z,(m,B)=1}1/m\ge(\varphi(B)/B)\log z$, pues los factores de m soportados en B dan una serie de suma $B/\varphi(B)$. Esto prueba la cota usada sin uniformidad adicional en la distribución de primos.

## 6. Por qué importa W y qué se reutiliza

Sin la condición de W, para tres familias fijas con masa recíproca positiva, tomemos B potencia de dos en $[n^{.2},2n^{.2})$ y C impar uniforme entre 1 y $nB$. Prescribimos todas las clases por $C/B$. Como $0<|Bx-C|\le nB<n^{4u}$, hay a lo sumo tres aciertos por entero. La tabla de todos los contactos p,q,r cumple las tres unicidades. Para x y tres etiquetas fijas, la probabilidad de contacto es $1/(pqr)+O(1/(nB))$ por conteo de impares. El error relativo tiende a cero uniformemente.

Agrupamos los p por intervalos de razón $1+n^{-.004}$ y residuo módulo B. Los grupos con menos de $2n^{.020}$ miembros contienen en total $O(n^{.224}\log n)$ primos, de masa despreciable, incluso dentro de cada celda diádica completa. Lo mismo para q. Descartemos también x a distancia menor que $4n^{.996}$ de los bordes de cada intervalo F. El promedio en C deja $\gg n$ contactos utilizables. Para cualquier terna de ellos en la misma fila local y cualquier P del grupo de p,
$$
 y_i=x_i+(P-p)(Bx_i-C)/(pB)
$$
es entero en el intervalo, con $By_i-C=(P/p)(Bx_i-C)$ y etiquetas $P,q,r_i$. La situación es idéntica para q y para el cruce de las dos sustituciones. Todos los contactos están en la tabla. Para algún C, por convexidad con pesos T, una proporción positiva de las ternas en medida de filas tiene ambas familias de cierres. Para el conteo bruto se puede elegir C maximizando la suma de contactos utilizables ponderados por $T^2$, cuyo promedio es $\gg\sum T^3$ por el mismo cálculo dentro de cada pareja de celdas (el conteo de x interiores es independiente de las etiquetas). Se aplica de nuevo convexidad, y las repeticiones de índice cuestan $O(1/\min T)$ en proporción. Este ejemplo tiene W lineal y no pretende realizar una tabla simultánea de cuatro familias.

Para un centro dado, recuperar el producto cruzado a partir de las dos nuevas etiquetas y r puede olvidar las dos etiquetas de partida y las otras posiciones de la terna. El modelo finito usa $B=3,C=1,n=10^6$, tres p, tres q y siete r. Los 63 contactos $x=(1+pqr)/3$ generan 315 ternas no ordenadas en nueve filas. El mismo $(P,Q',r,X)$ aparece 60 veces, por dos elecciones de p, dos de q y quince parejas de los otros r. Es una prueba de la reutilización, sin pretensión de reproducir a esta escala los exponentes asintóticos.

## 7. Alcance y controles

Ejecutar en este directorio con Python 3

~~~sh
python3 -O verificar.py --self-test
python3 -O verificar.py
~~~

El negativo impone cota uno al mismo contador de productos y da código 10 con una línea VIOLATION:. El normal da CONTROL_OK y código 0. Comprueba el modelo anterior, la reconstrucción por pendientes, las clases de los cruces, las 32768 familias de subconjuntos no vacíos de cuatro posiciones para el paso de intersecciones, y los pesos de criba para $1\le B\le40$, $2\le z\le16$, todas las clases invertibles y 31 términos desde el representante positivo mínimo. Revisa las holguras de exponentes en milésimas. Son controles finitos, sin comprobación automática del argumento asintótico.

La conclusión depende de la tabla con unicidad por pareja y entero, disponible bajo W. No se ha estimado el número de cierres si se admiten simultáneamente todos los aciertos sin seleccionar tabla bajo W. Queda abierta la otra rama de B-58, así como la pérdida lineal W, la mejora de $1/e$, el corte $9/25$ y el límite cero. No se han ejecutado auditoría global, Lean, lean_gate ni revisión entre familias.
