# B-377 · Lectura de la reconstrucción y del ejemplo de soporte disperso

Codex, revisión matemática `lectura_entropia377`, lote 303, 28 de diciembre de 2026 UTC. Revisé de principio a fin el [informe de entropia_maximo](../../packets/entropia_maximo/informe.md) del lote 296 y su [programa](../../packets/entropia_maximo/verificar.py). Las referencias numéricas sin otra indicación son las del informe de autor.

**Dictamen favorable como prueba escrita en los dominios declarados.** Considero válidos (1)–(38), con (2) como enunciado equivalente a una cota abierta y (4) como implicación desde una premisa abierta. En §8.4 la segunda observación procede de una idea que comuniqué al autor. Para esa observación consta la [comprobación independiente de otro par](../../pares/relaciones_enteras.md) en la versión identificada en §5 de esta lectura. El anexo A es una propuesta propia separada del dictamen.

* Con todas las partes de tamaño $1\le r\le M^{0.336-\epsilon}$ en (5) se recupera una clase casi entera **por cada primo**. Los dos ciclos de §4 deben probarse sobre las mismas probabilidades. Los conjuntos auxiliares pueden depender de la frecuencia.
* Con los intervalos largos de los dos órdenes del informe se admite una probabilidad común de soporte disperso, incluso al probar simultáneamente todas las frecuencias reales. La elección del segundo orden es parte de la construcción. El ejemplo no se refiere a todos los órdenes ni a las pruebas con dos nodos de §8.
* Con (27) y (31) el error al recuperar las clases es $O(M^{-0.1679}\sqrt{\log M})$ en **media recíproca**. Hay $8M$ controles fijados antes de saber el soporte. Esta vez se prueba la diferencia de dos nodos por etiqueta. En §9 basta un nodo por prueba, con un número mayor de pruebas y posibilidad de aislar etiquetas.

El informe no prueba la cota de entropía de la ficha ni la positividad de la mínima proporción ocupada. La mejor cota general sigue siendo $1/e$.

## 1. Objetivo, cuantificadores y transferencia

Tomé $M$ entero, $a=291/500$, $b=5821/10000$, $I=[1,M]\cap\mathbb Z$, y los primos $\mathcal P$ de $(M^a,M^b]$. Cada clase $X_p$ tiene $K_p=\lfloor M/p\rfloor$ o $K_p+1$ sitios. Denoto por $D$ los grados de una asignación, $s=\sum_p1/p$, $N=|\mathcal P|$ y por $u_p$ la mayor densidad de $U$ en una clase completa de $p$. El conjunto $U$ es no vacío. Busqué pérdidas de uniformidad en la dependencia respecto del carácter, la simultaneidad de los intervalos y el paso de la malla a las frecuencias reales. Para (27) comprobé los signos, la masa fuera de $I$ al desplazar cada ley y la posibilidad de identificar dos frecuencias de primos distintos.

Cada $u_p$ es al menos la media con pesos $|X_p|/M$ de las densidades, que es $\delta=|U|/M$. Por tanto la diferencia entre $A\log(1/\delta)$ y $E$ es $\sum_p u_p\log(1/u_p)/p\in[0,s/e]$. Para cada clase, pasar de la densidad dividida por $p$ al número de aciertos dividido por $M$ cuesta a lo sumo $1/M$ en módulo. Tomar máximos conserva la cota. Se obtiene (1), aunque el resto de mayor densidad pueda diferir del de mayor población.

La cota superior de $\pi(x)$ sale de sumar en escalas diádicas $\sum_{m<p\le2m}\log p\le\log\binom{2m}m$. Para la inferior, cada primo aporta $\le\log(2m)$ al logaritmo por la fórmula de los pisos y $\binom{2m}m\ge 4^m/(2m+1)$. Al tomar $\log\lfloor x\rfloor!$, los errores de redondeo en los primeros exponentes suman $O(x)$ y las potencias superiores cuestan $O(x\sum_{j\ge2}\log j/(j(j-1)))=O(x)$. La comparación integral da $\sum_{p\le x}\log(p)/p=\log x+O(1)$. La suma por partes con $1/\log x$ da (3) y $s\to\log(b/a)>0$. Para $C$ fijo suficientemente grande hay $\gg x/\log x$ primos en $(x/C,x]$.

Si $U=\{D\ge T\}$ tiene masa, $\delta\le (s+N/M)/T$. Así $\log T\le\log(1/\delta)+O(1)$ y se obtiene (2) desde la cota fuerte. Inversamente, para la asignación de máximo número de aciertos en $U$, corto en $T=\delta^{-1/2}$ cuando $\delta<1/4$. La parte baja da $\le\sqrt\delta$, la alta cuesta $O(1/\log(1/\delta))$ por (2) y el error de (1) multiplicado por $\log M$ es $o(1)$. Para la versión débil basta dividir por $\log(1/\delta)$ antes de pasar al límite. Los conjuntos vacíos de la cola no aportan. La entropía condicional citada en §1 usa una incidencia uniforme. Su acotación bastaría por $D\log T\le D\log D$ en la cola y $\sum D=O(M)$. En el ejemplo con centro común el punto de grado $N$ es único por $pq>M$, $N^2/M\to\infty$ y $N\log N=o(M)$.

Si la unión tiene densidad decreciente a lo largo de una sucesión, entonces $u_p=1$ en todas las etiquetas y $E/\log(1/\delta)=s$ en esa sucesión. Por tanto cualquiera de las versiones de la cota de entropía excluiría que $F_{a,b}=0$. Verifiqué la primera transferencia de [B-356, §§1–2](../../packets/umbral_general_lean/informe.md). Para $v=a/(1+a)=291/791$ se tiene $\sum_{i=0}^7 1/i!-1/v=1/24444>0$. Si $0<d<F_{a,b}$, todas las longitudes suficientemente grandes tienen ocupación mínima de al menos $d$ en proporción. En el problema original a corte $0<c\le1/e$, para $n^{1/e}<q\le n^v$ la longitud $M_q=\lfloor n/q\rfloor+1$ cumple $q\le M_q^a$. Cada primo local marca una clase de índices porque es mayor que $q$. En el recorrido decreciente se repiten al menos $dM_q-1$ sitios de esa fila. Se pierde como máximo un índice de la unión local por el borde. Cada acierto salvo el primero en su sitio se cuenta una vez en la pérdida total. Esta es al menos $(d\log(ev)+o(1))n$ por (3), frente a capacidad $(-\log c+o(1))n$. Cada corte fijo entre el lado derecho de (4) y $1/e$ queda excluido eventualmente. La monotonía da (4) con la premisa indicada.

## 2. Reconstrucción por partes de tamaño fijo

La cota $\tau(m)=M^{o(1)}$ para $m\le M^2$ se obtiene separando los primos grandes, donde $j+1\le p^{\xi j}$, de los finitos restantes, donde $\sup_{j\ge0}(j+1)p^{-\xi j}$ es finito. En cualquier ventana de $h$ enteros se cuentan $h\varphi(m)/m$ coprimos con error de módulo $\le \tau(m)$ por inclusión y exclusión. Como $m/\varphi(m)\le\tau(m)$, el $H$ de §3.1 permite buscar en cada uno de los dos sentidos, dejando al menos un paso de separación del objetivo. Todo $R_p,L_p$ queda por debajo de cualquier primo de la franja. Basta exigir en el segundo miembro de la pareja coprimalidad con las dos longitudes anteriores. La elección de signos por separado mantiene cada prefijo entre $\pm H M^b$ y da (6).

Puesto que $H M^b=o(M/\log M)$, se tiene $R_p+L_p=(1-o(1))K_p\le K_p$ uniformemente. La suma de los dos índices con las uniformes independientes desde cero varía entre $0$ y $R_p+L_p-2$. Desde el primer sitio de una clase auténtica cabe en la clase. Tras trasladar, la transformada tiene módulo $\Phi_p$, lo que verifica (5) por la desigualdad triangular.

En el intervalo $(M^a,Q]$, $Q=C M^a$, hay $\gg Q/\ell$ primos para $\ell=\log M$ y $C$ suficientemente grande por (3). Si los malos de (8) superan $2Q/\ell^2$, se encuentran dos a distancia $d\le\ell^2$. Escribo $\Delta=\|dt\|\le2\ell^{-4}$. Para $\Delta\le1/(8Q)$ y cualquier malo $q$, los enteros $c,k$ más próximos a $dt,qt$ dan $|qc-dk|<1$, por tanto $d\mid c$ ya que $q>d$ es primo. Resulta $\|t\|\le 1/(8Q)$, imposible. Si $\Delta>1/(8Q)$, los malos verifican $\|q\Delta\|\le d\ell^{-4}$. Hay a lo sumo $O((1+Q\Delta)(1+d\ell^{-4}/\Delta))=O(Q/\ell^2)$ enteros posibles. Esto prueba el suministro aun excluyendo el primo señalado $p$.

Para $t=h/(pR_p)$ con $R_p\nmid h$ se tiene $\Phi_p=0$. En la identidad de reemplazos de §4.1 cada etiqueta auxiliar aparece $r-1$ veces con signo positivo y otras tantas con signo negativo. El coste tras dividir por $r$ es $\le2(r-1)\max_T\Phi_q$. Para $1/(4Q)<|t|\le1/2$ el inverso de cada denominador de los cocientes de seno en $q$ cuesta $O(Q\ell^4/M)$ por (8). En el resto, $qR_q$ dista de $pR_p$ en $O(HM^b)$ y $|qt|\le1/4$. El factor con $R_q$ cuesta $O(HM^{b-1})$ y el otro $O(1/|h|)$. Lo mismo vale intercambiando las longitudes. El cuadrado sumado da (9), pues $2g+4a-3=0$ y $g+b<1$, donde $g=3/2-2a$. Hay un margen de potencia para $r\le M^{g-\epsilon}$.

En el ciclo de tamaño $pN'$ con $N'=R_p$ o $L_p$, la energía en el lado derecho de (10) antes de la raíz es exactamente $pN'\sum_{c,j}|V^{N'}_{cj}-m_c/N'|^2$. Las frecuencias múltiplos de $N'$ dan la media sobre $j$ y solo ellas sobreviven a la proyección. Así se cancela la longitud en Cauchy. La suma de las dos normas uno es la esperanza con ley $m_c$ de los dos defectos condicionales sumados. Hay por tanto un mismo resto con los dos defectos pequeños. Si cambiasen las probabilidades de una frecuencia a otra, esta elección ya no estaría justificada.

En el grafo con todos los vértices, incluidos los aislados, cada componente tiene la misma masa a ambos lados. Al sumar las dos discrepancias de los márgenes se obtiene (11). Para cada $B$ fijo, la condición $1\le i+j\le B$ y el límite irracional $\sqrt2$ garantizan $|i/R_p-j/L_p|\gg_B1/K_p$ uniformemente. El número de componentes de ese tamaño es $o_B(K_p)$. El de las restantes es $\le(R_p+L_p)/B$. Tomando primero el límite en $M$ y luego en $B$ quedan $o(K_p)$ componentes en total. Cada una tiene al menos tantos sitios de soporte como vértices menos uno. El error de una posible clase de $K_p+1$ sitios es despreciable y se obtiene (7). Rellenar una clase por primo cuesta $o(1)\sum M/p=o(M)$, lo cual prueba (12).

## 3. Una sola probabilidad para los dos órdenes

### 3.1. Mayoración en todas las partes largas de los dos órdenes

En §§5–7 leo $0<\epsilon<0.01$ fijo y $d=\epsilon/100$. Para $h=\lfloor M^{g+10d}\rfloor$ se cumple $h<\min(R_p,L_p,|R_p-L_p|)$ por $g+10d<1-b$ y el límite de la razón de las longitudes. En (14), al cancelar los denominadores comunes queda la desigualdad
$$
 |\sin A\sin B|\ge \sin^2 A\sin^2 B\sin^2 C
$$
con $A=\pi pR_pt$, $B=\pi pL_pt$, $C=\pi pht$. Los puntos removibles se tratan por continuidad. En $W_p$ la única contribución constante es $1/(4h)$ por la separación respecto de $0$ de las frecuencias del producto de senos cuadrados. Los soportes no constantes de primos distintos son disjuntos, ya que cada frecuencia no nula tiene módulo $\le2M<pq$. La norma de suma de módulos de coeficientes es a lo sumo uno. La varianza de cada $W_p$ es $\le\int W_p=1/(4h)$. Al promediar en una parte $J$ se divide por $|J|$ por ortogonalidad. El factor de la derivada es $\le4\pi M$. Queda (15).

En cada celda de longitud $1/M$ tomo un punto de valor cuadrático a lo sumo la media e integro desde él la derivada de $|F_J|^2$. La suma sobre celdas de los supremos queda en $O(M/(h|J|))$. Un descenso del promedio por debajo de $1/(8h)$ cuesta $\gg1/h^2$. Por los bloques completos de tamaño $B=\lfloor M^{(b+g)/2+\epsilon}/4\rfloor$ se pierden $O(1+MhN/B^2)$ celdas, incluyendo las dos que tocan cero. El exponente es $\le1-190d$. Todo intervalo natural permitido pierde a lo sumo dos bloques parciales y conserva al menos la mitad en bloques completos. La lista entera tiene tamaño suficiente y al quitar un posible primo sobrante la pérdida $O(1/N)$ es $o(1/h)$.

Para (17) consideré la media simétrica elemental normalizada de los $e^{t v_i}$. Sustituir dos por su media conserva los términos que contienen uno al sumarlos por parejas y aumenta débilmente los que contienen ambos. Repetir con los extremos hace tender a cero el rango, por el descenso de la suma de cuadrados. Para valores en $[0,1]$, la cuerda de $e^{-x}$ y Markov dan como exponente $-(1/2-1/e)m\bar v$. Para valores en $[-A,A]$, tras centrar y dividir por $A$, la variable tiene módulo $\le2$ y esperanza cero. Para $|t|\le1/2$ el segundo término de la cota exponencial da una esperanza $\le\exp(8t^2)$. Con $t=\pm u/16$ queda la probabilidad $\le 2\exp(-m u^2/32)$.

En las parejas completas de cualquier intervalo de posiciones del orden sorteado se tiene una muestra sin reemplazo. Para $W_p$ promediado por parejas el exponente en valor absoluto es $\gg M^{90d}$ y basta sumar sobre los intervalos y la malla de paso $M^{-3}$. Las derivadas son $O(M)$, así que el coste de interpolar es $O(M^{-2})$. Para las dos desviaciones de longitud, $g>0.30$ permite $u=M^{-0.15}$. La media general y los extremos de cada intervalo cuestan $O(H M^b/|S|)$ por (6) y porque se omiten a lo sumo tres etiquetas en los extremos. Al dividir por las medias de módulos, al menos $M^a$, se obtiene $O(HM^{b-a-0.15})=o(M^{-0.14})$. En las celdas buenas, el promedio de $W_p$ es $\gg1/h$ para todos los intervalos pedidos y (14) da $hM^{2a-2}\asymp M^{-1/2+10d}$ como minorante salvo constante. Se ha obtenido (18) con una sola permutación, antes de elegir las leyes.

### 3.2. Celdas malas y margen de la medida de referencia

En cada intervalo hay alguna pareja completa de (6). Si en cada etiqueta de esa pareja uno de los dos argumentos de seno, en unidades de $\pi$, distase de un entero menos de $|t|/(3M)$, Bézout entre los dos enteros multiplicadores daría $\|t\|<2|t|/3$. Para $1/M\le|t|\le1/2$ es imposible. Una etiqueta tiene los dos numeradores $\gg M^{-2}$ y los dos denominadores $\le M$. Al dividir su contribución por $|S|\le M$ se obtiene (19).

Para $u=M|t|\le M^{1/10}$, el mayor de los dos senos de referencia tiene módulo $\gg\min(u,1/u)$ si $u>0$. Para $u\ge1/2$ esto usa $|i-\sqrt2 j|\ge1/(|i|+\sqrt2|j|)$ salvo $i=j=0$, junto con $R_0-\sqrt2 L_0=O(1)$. Si ambos enteros más próximos son cero la cota sale de la distancia misma a cero. La perturbación del mayor es relativamente $O(H M^{b-1}(1+u^2))=O(M^{-0.2})$. Para el menor, digamos $\sin w$, el incremento angular $z_p$ satisface $\max|z_p|\ll HM^{b-0.9}$. Al promediar el término lineal se gana $M^{-0.14}$ por (18) y el resto cuesta $O(\max|z_p|\mathbb E_S|z_p|)$. Si $|\sin w|\ge\mathbb E_S|z_p|/3$ el error es relativo. En el otro caso $|\cos w|=1-o(1)$ y se usa la desigualdad triangular inversa en cada término. Los denominadores son $\le\pi|t|(R_0+HM^b)$ y el análogo con $L_0$. Su comparación con los de referencia pierde $O(HM^{b-1}+t^2)$, lo cual justifica (20) incluso cerca de ceros.

En la referencia $\sigma$, con $l=\lceil 300/d\rceil$ fijo, la longitud sobrante $M/\ell$ basta para los $l$ sumandos auxiliares de longitud $m$. Tras derivar hasta dos veces sobreviven al menos $l-2$ factores $B_m$ sin derivar, lo que da (21). En la expansión cuadrática la diferencia útil es $l(m^2-1)/M^2\gg_\epsilon\ell^{-2}$ frente a $O(HM^{b-1})$. El resto de orden cuatro se absorbe cuando $u\le\ell^{-2}$. Luego $1-|B_m(t)|\gg\min(1,m^2t^2)$ por los pares de índices con diferencia entre $m/4$ y $m/2$ si $|t|\le1/m$, y el cociente de senos si $|t|\ge1/m$. De aquí se gana $\gg_\epsilon\ell^{-6}$ respecto de $\Phi_S$ por (20) hasta $u=M^{1/10}$. Más allá basta (19) con (21). Esto prueba (22).

### 3.3. La corrección positiva

La ampliación de cada celda mala añade $O(M^{2d})$ caracteres. La simetría da un proyector real $P$ con diagonal $\beta\le M^{-180d}$, módulo máximo de entrada $\le\beta$ y suma cuadrática por fila igual a $\beta$ por $P^2=P$. En (23), condicionando en etapas previas correctas, se cumple $|r_{j-1}|\le\lambda_j M^{-20d}$. Por ello $v_j>0$, y las entradas de $f_j$ son centradas e independientes con módulo $\le2\lambda_j/\rho$ y varianza $\le4\lambda_j^2/\rho$. Para una fila del proyector, el cuadrado del umbral dividido por la cota de varianza es $\gg M^{96d}$ y el umbral sobre el máximo sumando es $\gg M^{136d}$. Para partes real e imaginaria de un coeficiente normalizado se obtienen respectivamente $\gg M^{2d}$ y $\gg M^{1/2-d}$. Basta la desigualdad exponencial de §7.1, que sigue de multiplicar las cotas de los momentos exponenciales para ambos signos como en (17). La población esperada en cada clase de cada muestra es $\gg M^{1-b-4d}$. La unión de las excepciones sigue teniendo probabilidad $o(1)$ porque $J$ es fijo y el número de pruebas es polinómico.

En (23) queda $w-1=\sum_j(r_{j-1}-f_j)$. Aplicar $P$ cancela todos los residuos salvo $-r_J$. Se tiene $20d(J-1)+40d>70$, suficiente en las frecuencias malas. En las restantes no intervienen los $r_j$ y se suman los $\lambda_j$ con suma uno. Queda (25). En (26) la suma de las cotas desplazadas de (21) es $O_\epsilon(\ell)$ y el error global antes de normalizar es $o(M^{-1/2+4d})$, incluso para las derivadas divididas por $M^j$, $j\le2$. En celda mala o a distancia $\le1/M$ del origen, los caracteres a distancia $\le M^{2d-1}$ pertenecen a $\mathcal B$ y el resto cuesta $O_\epsilon(M(C_\epsilon\ell/M^{2d})^{l-2})$. Ambos términos juntos son $o(M^{-55})$.

Estas dos cotas con $o$ permiten el factor dos de §7.2 tras normalizar, aunque una derivada normalizada de la referencia pueda exceder uno. Cerca de cero la diferencia de módulos cuadrados tiene valor y derivada nulos en cero y segunda derivada $O(M^{2-55})$. Como $|\widehat\sigma|\ge1/2$ en ese tramo, el error de módulos es $O(M^{-55}u^2)$. En el resto, (19)–(20) en las celdas malas y (18) en las buenas dejan el margen de (22) por encima del error. Así (13) vale para todo $t$ real con la misma $\mu$. Si se quiere el soporte exacto se puede sustituir $\bigcup E_j$ por el soporte de $\sigma w$, pues las densidades solo disminuyen. La entropía de esa probabilidad queda bajo $(1-4d)\log M+O_\epsilon(1)$ mientras $E(U)=o(1)$ por (1). El ejemplo refuta inferir ocupación a partir de esos intervalos de (5).

## 4. Dos frecuencias próximas y máximo medio

Para (27) se elige la uniforme sobre toda la clase. La diferencia $g_p^\sigma$ tiene dos masas de módulo $\le1/K_p$, una de las cuales puede quedar fuera de $I$. Ambas distan $\le p$ de un extremo $0,M$ y el seno vale en módulo $\le\pi p/M$ allí. Esto da el factor $2\pi/K_p^2$. Multiplicar por el seno resta las dos transformadas en $t\pm1/(2M)$ y divide por $2\mathrm i$. El factor por desplazamiento es $1-e(\sigma ps)$ en cada frecuencia $s$ respectiva. El número de combinaciones es $2\cdot4M$.

Al multiplicar por $D_p^\sigma(t)$ e invertir, el coeficiente asociado a $y$ se apoya en $x+\sigma jp=y$ sin vueltas ya que $|x+\sigma jp-y|\le2M+p<4M$. Aunque los dos signos coincidan en algunas frecuencias se pide la cota para cada uno. La media del cuadrado de $D_p^\sigma$ es $\sum a_j^2\le\eta^{-2}+M/(p\eta)\ll K_p/\eta$ por integral y $\eta K_p\to\infty$. La media del cuadrado del otro factor del emparejamiento es $|A|\le M$. Por (3) y Cauchy, el exponente en (29) es $1/2-3(1-b)/2=-0.12685$ antes del coste $\eta^{-1/2}$.

Al restar las dos partes de $g_p^\sigma$ en el emparejamiento, $j=0$ no contribuye para las masas de partida porque $A$ es disjunto de $U$. En la parte desplazada el índice final $K_p+1$ daría una diferencia mayor que $M$. El coeficiente restante en $-T_\sigma$ es $w(x+\sigma p)a_{j-1}-w(x)a_j$ como en (30). Para $y$ interior uso $z=x/M$, $v=y/M+\eta$ en la orientación positiva y $z=1-x/M$, $v=1-y/M+\eta$ en la otra. El caso $x=M$ en esta última permite $z=0$. En todo el tramo del incremento $0\le z\le v-\eta<v\le1-\eta$. Si $s_0(z)=\sin(\pi z)$, la tangente da
$$
 \frac{d}{dz}\frac{s_0(z)}{v-z}
 =\frac{s_0(z)+(v-z)s_0'(z)}{(v-z)^2}
 \ge \frac{s_0(v)}{(v-z)^2}\ge 2\eta.
$$
Al sumar en los signos se cuenta una vez cada hueco interior en cada clase de partida. Para comparar con el tamaño de la clase falta añadir a lo sumo $4\eta M/p+2$ sitios de borde y usar $|X_p(x)|=M/p+O(1)$. Así se obtiene (28), porque $-0.12685+3/40<-1/20$. El primer miembro de (28) es menor o igual al central por la definición de máximo.

Para (31) la función es ahora $f(z)=s_0(z)/(v-z)-s_0(z)/2$. Si $z\le1/2$, entonces $f'\ge s_0+s_0'/2\ge1$ por concavidad de seno y coseno en ese tramo y los valores en los extremos. Cuando $s_0'\le-1/4$, la tangente anterior deja $f'\ge-s_0'/2\ge1/8$. En los restantes puntos $1/2<z<3/4$, $s_0\ge\sqrt2/2$ y $s_0'\ge-1/4$, así que $f'\ge\sqrt2/2-1/4$. Esto prueba la minoración uniforme del incremento en las dos orientaciones.

Por Abel con los pesos decrecientes positivos de las dos versiones, $|D_p^\sigma(t)|\le \eta^{-1}\min(K_p+1,1/(2\|pt\|))$. En el mayor diádico $H\le \min(K_p,1/(2\|pt\|))$ se cumple $H|B_H(pt)|^2\gg H$ por seno, también por continuidad cuando $pt$ es entero. La suma $G_p$ de los núcleos hasta $K_p$ domina por tanto $|D_p^\sigma|\eta$ salvo constante. Cada núcleo tiene media uno y supremo $H$ en la malla, luego $\|G_p\|_2\ll\sum_H\sqrt H\ll\sqrt{K_p}$. Sus frecuencias no constantes son $jp$ con $0<|j|<K_p$. La diferencia de dos de estas frecuencias tiene módulo $<2M$. Ser iguales módulo $4M$ exigiría igualdad entera, imposible entre primos distintos porque $pq>M$. Por ortogonalidad después de centrar,
$$
 \left\|\sum_p G_p/p\right\|_2
 \ll \ell s+\sqrt{\sum_p K_p/p^2}\ll\ell .
$$
Como los núcleos son no negativos, se extrae $K_*^{-2}$ con $K_*=\min K_p$ en (33). Cauchy da entonces $|T_\sigma|\ll M^{-0.3358}\ell/\eta$ y el nuevo signo permite sumar solo $O(\eta+M^{b-1})$. Al tomar $\eta=M^{-0.1679}\sqrt{\ell}$ queda (32). Rellenar una clase en cada etiqueta cuesta en proporción a lo sumo $\sum(1-u_p)/p+N/M$, suficiente para la diferencia entre mínimos.

## 5. Alcance y procedencia de §8.4

Con $\{y\}$ como prueba en (30) para cada $y\in A$ se obtiene $-M(R_+(y)+R_-(y))\ge W(y)/8$. Aplicar Parseval a la inversa del agregado antes del módulo da (34) con $M^2\ell^2/(\eta^2 K_*^4)$ por (33), es decir $O(M^{0.3284}\ell^2/\eta^2)$. Con las cotas iniciales queda $O(M^2/(\eta^3 K_*^3))=O(M^{0.8963})$ al tomar $\eta=M^{-1/20}$. La independencia de los restos al sortear da $\mathbb E[D(y)(D(y)-1)]\le W(y)^2$. El número esperado de huecos por rellenar, con multiplicidad, es a lo sumo el déficit medio multiplicado por $M$, más $N$. El doble uso de Markov con factor cuatro permite una misma elección.

Para la segunda observación mi aporte previo motivó pedir otra lectura. El contraste favorable consta en `research/pares/relaciones_enteras.md`, sección «Contraste del apartado 8.4 de B-377», commit `0fd53ed9c8141949071342783fd810ad9f10065c`, SHA-256 `6d4953699f94e559393f53ed79c3e256e9f03b04a1837b7f89c252839f2894e9`. El par leyó §§8–8.4 del informe de autor en la misma copia de esta revisión. La cuenta de los coeficientes interiores y extremos es $\le(\pi+3)/\eta$, aun cuando la función de prueba no se anule en el origen de la masa. Si en $h$ sitios de grado $>2\sqrt N$ hay $L$ incidencias de las clases, $L^2/N-L\le h(h-1)\le L^2/(4N)$ por Cauchy y por $pq>M$. Luego $L\le4N/3$ y $h=o(K_*)$. La variación de cada uniforme al quitar $b_p$ sitios y renormalizar es $2b_p/|X_p|$ en norma uno. El error en $T_\sigma$ queda en $O(N/(M\eta))$. Esta conclusión es sobre el emparejamiento.

Finalmente, si se exige que $\sum_p(\mu_p-P_p\mu_p)/p$ sea cero en cada sitio, fuera de $U$ cada sumando es no positivo. La media en la clase allí debe anularse etiqueta por etiqueta. Por tanto una clase con masa positiva queda entera en $U$. Es la comparación espacial de §8.4. No aporta por sí sola una cota de ocupación.

## 6. Pruebas a un solo nodo

Para (35) la uniforme real se toma sobre los primeros $K_p$ sitios. Al invertir sobre el ciclo $N_p=pK_p$, la suma completa de (36) por cada $x$ del soporte encuentra al propio $x$ y puede encontrar otro sitio. Los múltiplos de $K_p$ cuentan los sitios de su clase módulo $p$ divididos por $K_p$, a lo sumo $u_p(1+1/K_p)$. El coste agregado de redondeos es $O(M^{b-1})$. Así se obtiene (36) con la desigualdad en el sentido declarado.

Con $G=\lceil64 M^{b+1/2}\ell^2\rceil$ y $\gamma=M/G$, los nodos $h/N_p$ de cada primo están separados más que $1/G$. El entero más próximo a $Gh/N_p$ identifica a lo sumo una raíz de cada primo. En las dos interpolaciones de 33 puntos la norma de las combinaciones está acotada en $|z|\le1/2$. Aplicar Rolle al error corregido por un múltiplo del producto de las diferencias da en cada parte real e imaginaria las cotas $O(\gamma^{33})$ y $O(M\gamma^{33})$. Si el punto es nodo la fórmula es exacta. La suma de los pesos de las raíces es $\le s$, y por tanto el error global es $O(M\gamma^{33})=o(1)$. Al agrupar por $g,i,j$ se separan las partes positiva y negativa de los coeficientes reales del producto. El factor $\overline{F(y_j)}$ es común, y solo $\widehat\mu_p(y_i)$ entra en la prueba de (35). Todo queda fijado antes de saber $F$ y hay a lo sumo $2\cdot33^2(G+1)$ pruebas.

Con $h=rK_p+k$, $0<|k|\le K_p/2$ y desempate como en el informe, $K_p\|ph/N_p\|=|k|$. El cambio al nodo altera la distancia reescalada en $O(\gamma)$ y el numerador del seno queda $O(\gamma)$. Se sigue (37). Para $r=0\bmod p$ el coste de (38) es $O(\gamma\ell)$ mediante $|F|\le M$. En una escala $P/2<p\le P$, con $k$ fijo, los demás puntos distan $O(1/M)$ de $r/p+k/M$ porque $|k|(M-N_p)/(MN_p)\le1/(2M)$. Las fracciones reducidas $r/p$ son distintas en el círculo y se separan en $P^{-2}$. La multiplicidad por celda de longitud $1/M$ es $O(1+P^2/M)$. El cálculo de supremos de §3.1 da una suma de cuadrados sobre celdas $\ll M|U|$, por lo que la suma sobre nodos es $O(P^2 M)$. En $O(P^2)$ términos Cauchy da el coste $O(\gamma P/(\sqrt M|k|))$. Tras sumar resulta $O(\gamma M^{b-1/2}\ell)=O(1/\ell)$. Esto prueba la conclusión media de §9.

## 7. Primer fallo y siguiente ensayo

La reconstrucción de §8 emplea huecos en todo el soporte. Al aplicar (30) a una parte de $U$ vuelve el coeficiente $-a_0(p)w(x)\mu_p(x)/p$ en la diagonal de $-T_\sigma$. Para clases uniformes toda la parte interior de $g_p^\sigma$ es cero. Por tanto los términos de la clase pueden compensar esa diagonal incluso si el sitio tiene muchas etiquetas. La reducción a una suma de términos del mismo signo no se prolonga así a los sitios de grado alto. El ejemplo de §7 tampoco satisface las pruebas de reemplazo de §4, pues su máximo decrece.

El primer intento útil sería contar en un bloque $T<D\le2T$ las incidencias que regresan a ese bloque por su propio paso tras quitar de cada clase el sitio de mayor grado, conservando el tramo de índices de §10. Hay que comparar la fracción de regresos exigida por una unión de densidad decreciente con la compatible con concentraciones ordinarias. Una cuenta válida también para una concentración de masa despreciable no basta para una pérdida de orden $n$. Quedan sin resolver la ocupación positiva, la cota de entropía de la ficha y las preguntas del #688.

## 8. Versión y comprobaciones

La base de reserva es `db38a9a37abd08ceb75a5f2b1955af2e487c8e05` y la copia aislada `915e1b4d54b5eba96d85b72befa7ab41ddbaf625` en `r20/lectura_entropia377`. Versiones de estado, prioridad y catálogo 178/16/367. Clave de B-377 `b71912d71fc95f8e7535277ae7575d9782bd0ca51483204c69f23c70acb10726`. La entrega de autor de la copia `37ccb9431ec780075d6c22312473ca510f6db765` se integró en `58da8b6ccadbac9139212cab1ad16fa910c412de`, con recibo en `1b501878963cd07e66505fd17046fc8b4b12db28`.

Leí las seis fuentes de la ficha, los apartados de transferencia citados y el relevo de autor. En el diario, los intentos y la evidencia histórica la lectura fue parcial, por temas. Las pruebas aceptadas aquí se reconstruyen en esta lectura. No invoqué resultados de las hojas exploratorias para establecer (1)–(38). El contraste externo del recorte de §8.4 se identifica en §5. No se recompiló Lean ni se modificó el manuscrito.

En el contraste con `main` local `0fd53ed9c8141949071342783fd810ad9f10065c`, versiones 178/16/367, no cambian la ficha, sus fuentes, las pruebas citadas ni sus programas respecto a la copia. No hay un remoto configurado. Huellas SHA-256 de la versión revisada, el control independiente y las fuentes de la ficha con sus comprobaciones, más la transferencia citada.

~~~text
d3c67b1fa4093e265337a961441b668f836fd4a446b60cf26b0ce442cf6b487d  research/packets/entropia_maximo/informe.md
155c253163f262e2b355d85d760ada3c60820b55eb5c9c16e8860cb0a0bc935c  research/packets/entropia_maximo/verificar.py
0cdafd3268e469fa62224c6180cf2f6ccaf01e7916c24d29796060e2959c2e77  research/packets/entropia_maximo/gate0_receipt.json
2e51d8c0bb0fc8c310c453d7d3d00e0d1dd58f2237c453235157d579028765de  research/reviews/lectura_entropia377/control.py
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  research/packets/umbral_general_lean/alcance.md
2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221  research/packets/umbral_general_lean/verificar.py
e5b2446dd6d41dbff2722825c63565f435c0a1570c078221c6379202fd5287c5  research/packets/union_escalas/alcance.md
6b7d434d2df8a91f020c94b71761074618a45455a1df0b76ae275b21d381e793  research/packets/union_escalas/verificar.py
c8715ad9bc84e0d36d9acdab26a1c45351654ecddee5afe92f5172f63292ea1f  research/packets/entropia_p/alcance.md
c56bd96953314556d0cefb8b714ebcbb29d8b6f0ab35b14de4ee885c51c621d0  research/packets/entropia_p/verificar.py
da386f25389da7c3f7fc3ddfe90a75771486a1389d9d516f5d667b468f8874af  research/packets/paso_primo/alcance.md
70d48b57ba1c40c8ad03b30bd70a93b0de467d7f02507870614f5e47cca81e34  research/packets/paso_primo/verificar.py
d3d23c24f6b47c04d9f27c1900d39cb386002404f91c4ca70c4b940c583ca57d  research/packets/espectro_farey/alcance.md
9cbb11c121a12e7e0ee36f9f5475c116a4f9f29d99d73247b2fd36e2d51532db  research/packets/espectro_farey/verificar.py
b1c4d1a5b3f5a513b3428a7fafaa1efe5154c32e717b6b1a4260cf0732367e30  research/packets/umbral_general_lean/informe.md
~~~

Con Python 3.12.14 ejecuté para cada uno de los siete programas las cuatro variantes de las líneas siguientes, sustituyendo el nombre del archivo. Cada proceso se lanzó con límite de 7 segundos y 2 000 000 000 bytes de memoria virtual.

~~~sh
python3 -B research/reviews/lectura_entropia377/control.py
python3 -B -O research/reviews/lectura_entropia377/control.py
python3 -B research/reviews/lectura_entropia377/control.py --self-test
python3 -B -O research/reviews/lectura_entropia377/control.py --self-test
~~~

Las 28 ejecuciones dieron código 0 con `CONTROL_OK` o 10 con `VIOLATION:` según correspondía. Las salidas normales y con optimización fueron idénticas byte a byte, sin mensajes de error. Las de autor coinciden con §11.1. Las del [contraste propio](control.py) fueron

~~~text
CONTROL_OK margenes=23/2000 caracteres=18 componentes=255 proyector=420 nucleos=78 dos_bordes=108 nodos=246 soporte=10743
VIOLATION: cuatro_nodos subgrupo aislados interseccion alias longitud traslado redondeo
~~~

El contraste usa enteros y racionales. Comprueba los márgenes de exponentes, la identidad de caracteres de (10), componentes con vértices aislados, una proyección sobre la unión de dos subgrupos, la disjunción de los núcleos centrados de (33), los extremos de una clase truncada, las identidades de (30) y (A4) mediante coeficientes formales y el error de redondeo en (36). Las ocho mutaciones deben detectarse por el motivo especificado. Son verificaciones de identidades y casos de frontera. La prueba asintótica es la escrita.

~~~sh
git diff --check
python3 -B tools/check_public.py
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/entropia_maximo --strict-warnings
~~~

Sin avisos de espacios en los archivos seguidos ni al comparar los dos nuevos con el archivo vacío. El control local dio «3328 archivos, 550 módulos, 350 lemas y objetivos, 236 investigaciones y 2 reservas. Control local OK.». El análisis estático del programa de autor y su recibo pasó sin errores ni avisos, sin manifiesto de constantes.

## Anexo A. Reconstrucción exacta con cuatro frecuencias y dos bordes libres

Este anexo es un resultado propio, separado del dictamen de los §§1–11 de B-377. Uso la idea del ensayo y la función derivada de su §8.3. Contrasté con su autor la necesidad de forzar masa en el interior y la opción de elevar a una potencia creciente. Una versión preliminar quedó en la hoja `research/pares/desviacion_negativa.md`, SHA-256 `f49882e5b8f9349b6608111e16d005e0529fcc96bee26b4c52825fdaf5f5b335`.

**Proposición.** Fijadas las etiquetas originales $M^{0.582}<p\le M^{0.5821}$, para todo $M$ suficientemente grande sea
$$
 J=\lceil M^{0.975}\rceil,\quad L=M+2J,\quad G=2L+\lceil M^b\rceil+1,\quad
 K_p=\lfloor L/p\rfloor,\quad \eta=L^{-0.026},\quad d=3 .
$$
Para todo $U\subset[1,M]$ son equivalentes las afirmaciones siguientes.

1. Por cada primo de la franja, $U$ contiene todos los elementos de alguna clase suya en $[1,M]$.
2. Hay probabilidades $\mu_p$ soportadas en $[1,J]\cup(J+U)\cup[L-J+1,L]$ que satisfacen (A1) y (A2) de abajo.

Se piden $M+O(M^{0.975})$ controles prefijados en valor absoluto de combinaciones lineales sobre toda la franja, de a lo sumo cuatro frecuencias cercanas por control. Las etiquetas se definen usando $M$. El alargamiento del intervalo afecta solamente a las leyes auxiliares y a los parámetros de las pruebas. Se permiten masas en los dos bordes sea cual sea $U$. No se conoce ninguna clase de antemano.

### A.1. Masa lejos de los extremos

Enumero los $N$ primos como $p_i$ en orden creciente. Impongo, para $0\le h<N$,
$$
 \left|\sum_{i=1}^{N}e(hi/N)
 \left(\widehat\mu_{p_i}(1/L)-B_{K_{p_i}}(p_i/L)\widehat\mu_{p_i}(0)\right)\right|
 \le4\pi\sum_p K_p^{-2}.                                             \tag{A1}
$$
La uniforme auténtica elegida será siempre la de los primeros $K_p$ sitios de la clase trasladada a $[1,L]$. Los sitios en $[J+1,J+M]$ pertenecen a $J+U$. El primer sitio $c_p$ cumple $1\le c_p\le p$. Por $0\le L-K_pp<p$ se tiene
$$
 |B_{K_p}(p/L)|\le \frac{\pi p/L}{2K_p p/L}=\frac{\pi}{2K_p}.
$$
La fase $e(c_p/L)$ dista de uno a lo sumo $2\pi/K_p$, por lo que su coste es $\le\pi^2/K_p^2<4\pi/K_p^2$. Esto prueba (A1).

Para cualquier familia que cumpla (A1), la inversión en el índice $i$ da en cada paréntesis una cota $O(\sum_p 1/K_p^2)=O(M^{3b-2})=o(1)$. Luego $\widehat\mu_p(1/L)=o(1)$ uniformemente. Tomando parte real, fuera de $I_0=[L/8,7L/8]$ el coseno es $\ge\sqrt 2/2$ y dentro es $\ge-1$. Se sigue $\mu_p(I_0)\ge1/4$ para todas las etiquetas.

### A.2. Una combinación de las dos orientaciones

Con $\sigma\in\{1,-1\}$ tomo
$$
 w(x)=\sin^d(\pi x/L),\quad g_p^\sigma(x)=\mu_p(x)-\mu_p(x-\sigma p),\quad
 a_j(p)=\left(\frac1{\eta+jp/L}-\frac12\right)^d,\quad
 D_p^\sigma(t)=\sum_{j=0}^{K_p} a_j(p)e(\sigma jpt).
$$
Prolongo las probabilidades por cero. Para $t=k/G$, $0\le k\le\lfloor G/2\rfloor$, exijo
$$
 \left|\sum_{p,\sigma}\frac{D_p^\sigma(t)}p
                      \widehat{(w g_p^\sigma)}(t)\right|
 \le 2(2\pi)^d\sum_{p,\sigma}\frac{|D_p^\sigma(t)|}{p K_p^{d+1}}.        \tag{A2}
$$
Los $d+1$ nodos son $s_i=t+(d-2i)/(2L)$, $0\le i\le d$. En efecto, cada transformada vale
$$
 (2\mathrm i)^{-d}\sum_{i=0}^d(-1)^i\binom di
                  (1-e(\sigma p s_i))\widehat\mu_p(s_i).
$$
Para la uniforme elegida en A.1 cada diferencia $g_p^\sigma$ da dos masas de módulo $1/K_p$ en sitios a distancia $\le2p$ de $0$ o de $L$. Por tanto $\|w g_p^\sigma\|_1\le2(2\pi)^d/K_p^{d+1}$. Queda la implicación de 1 a 2.

### A.3. Un solo hueco de la clase obligaría a incumplir (A2)

Para la dirección contraria, sea $R(y)$ la transformada inversa de la suma de (A2) antes de tomar módulos, en el ciclo de longitud $G$. La conjugación da la otra mitad de las pruebas por ser reales los coeficientes espaciales. Los pesos $a_j(p)$ son positivos y decrecientes para $M$ grande. Por Abel,
$$
   |D_p^\sigma(t)|\le\eta^{-d}\min(K_p+1,1/(2\|pt\|)).
$$
Con $\|pt\|=0$ se toma el primer término. Los $pt$ de la malla recorren $G/(G,p)>K_p$ nodos equiespaciados con la misma multiplicidad. La suma armónica da $\mathbb E_t|D_p^\sigma(t)|\ll\eta^{-d}\log L$. Para $d=3$ y por (3),
$$
 |R(y)|\ll (\log L)\eta^{-3} M^{-4(1-b)}
          \ll M^{-1.5936}\log M=o(1/(L M^b)).                       \tag{A3}
$$

Si $y\in J+([1,M]\setminus U)$, la identidad de (30) vale con la prueba puntual $\{y\}$ y la suma de las orientaciones. En efecto $|x+\sigma jp-y|\le2L+p<G$ para $x$ del soporte de $g_p^\sigma$ y $j$ en el rango. El término diagonal es cero. Se obtiene
$$
 -R(y)=\sum_p\frac1p\!\!\!\sum_{\substack{x\in[1,L],\ x\ne y\\ p\mid y-x}}
 \mu_p(x)\big[w(x+\sigma p)a_{j-1}(p)-w(x)a_j(p)\big],
 \qquad j=|x-y|/p,\quad \sigma=\operatorname{sgn}(y-x).              \tag{A4}
$$
Aquí $2\eta L\le y\le(1-2\eta)L$ para $M$ grande porque $J/(\eta L)\to\infty$. Si $\sigma=1$ pongo $z=x/L$, $v=y/L+\eta$. Si $\sigma=-1$ uso $z=1-x/L$, $v=1-y/L+\eta$. Cada corchete es el incremento en $p/L$ de
$$
 f(z)^d,\qquad f(z)=\sin(\pi z)\left((v-z)^{-1}-1/2\right).
$$
En el tramo usado $0\le z\le v-\eta<v<1$. Se tiene $f\ge0$ y $f'\ge1/8$ por la comprobación de (31) en el dictamen. Para $x\in I_0$ además el tramo queda en $[1/16,15/16]$ al ser $p/L=o(1)$, y por $\sin(\pi z)\ge2\min(z,1-z)$ vale $f\ge1/16$. Así todos los términos de (A4) son no negativos, con corchete $\ge d\,16^{1-d}p/(8L)$ para los de $I_0$.

Por A.1, para cada $p$ existe una clase con masa de $\mu_p$ en $I_0$ al menos $1/(4p)$. Si faltase en $J+U$ siquiera un sitio $y$ de esa clase en $[J+1,J+M]$, (A4) daría
$$
                  -R(y)\ \ge\ \frac{d\,16^{1-d}}{32Lp}.               \tag{A5}
$$
Esto contradice (A3). Se resta $J$ para concluir 1. La cuenta de pruebas es $N+\lfloor G/2\rfloor+1$.

### A.4. Bordes más cortos

La misma afirmación vale con
$$
 J=\lceil 2^{17}M^b\rceil,\qquad d=\lceil\log L\rceil,\qquad
 \eta=2^{15}/K_*,\quad K_*=\min_p K_p .
$$
Son $M+O(M^b)$ controles de a lo sumo $d+1$ nodos. Se mantiene $J\ge2\eta L$ por $K_*\ge L/M^b-1$. En vez de (A3) uso $|D_p^\sigma|\le (K_p+1)\eta^{-d}$ directamente en (A2). Resulta
$$
                  |R(y)|\le8s(2\pi/2^{15})^d ,
$$
con $s=O(1)$. Esta cota es menor que (A5) uniformemente, dado que $32\pi/2^{15}<e^{-5}$. Las demás pruebas son idénticas.

Ambas variantes deciden la existencia de las clases por factibilidad exacta de unas leyes. No proporcionan una cota positiva de la densidad de $U$. Tampoco afirman que los cuatro nodos sean imprescindibles. La ocupación mínima de la franja sigue abierta.
