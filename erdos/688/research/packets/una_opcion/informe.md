# B-208 · Una opción en todas las progresiones

Codex, una_opcion, 26 de diciembre de 2026. Argumento de autor, pendiente de revisión independiente. Reserva de producción `505b49ff8ee96eb9d3ab66caeb93f4c9fb13cca2f3191727b6a253122016bf87`. Base `718ed6d3377f65d313a7bb9f745b98314192d09c`, copia `5ce0f876c7896c849edd2844d4fbeaa2cf71b6bd`, versiones 47/7/76. Al empezar, la referencia local main coincidía con la copia y no había remoto.

**Planteamiento inicial.** Para exponentes fijos $1/e<u<a<v<1/2$ elijo una clase por primo de $(n^u,n^a]$. Busco que la suma de las fracciones del intervalo $[1,n]$ en que cada primo superior de $(n^a,n^v]$ cruza la unión inferior, minimizada por separado en su residuo, quede separada de cero uniformemente en todas las elecciones inferiores para alguna terna de exponentes. Esto mejoraría $1/e$ para el #688. Ensayo primero restricciones sobre índices distintos de cada progresión inferior y los aciertos simultáneos de las mismas clases superiores. Los contrastes serán un centro común, la selección de un origen distinto por fila y las particiones con pesos indivisibles de B-204. Detengo el ensayo al obtener la minoración o una condición aritmética adicional cuantificada con una obstrucción precisa al paso pendiente.

**Resultado.** No demuestro una minoración absoluta de la primera opción. Obtengo la desigualdad (3) para esa opción en las propias bandas de [B-196](../choque_entre_bandas/informe.md). Usa solo las clases inferiores y consultas sobre **dos** parejas. En cada consulta se omiten de antemano los pasos que puedan confundir dos residuos. Las consultas restantes señalan como máximo un residuo, usando los orígenes reales. Para que la primera opción sea barata, un mismo residuo debe aparecer con gran frecuencia en casi todas las ventanas, incluso al cruzar ventanas distintas. En (14) una variante con un primo común necesita solo tres clases conocidas y funciona en el intervalo entero. La reducción (17) lleva el ensayo a un único intervalo de longitud $\lfloor\sqrt n\rfloor$ con dos etiquetas y cupo por posición. Sin ese cupo hay un contraejemplo en todos los primos a la vez. Un modelo discreto del §7 pasa la prueba de existencia de cada terna activa por separado y falla (3).

## 1. Un ensayo que no necesita construir la unión inferior

En $I=[1,n]\cap\mathbb Z$ escribo $E=n^{-1}\sum_I$. Los intervalos de primos se dan en exponentes de $n$, abiertos a la izquierda y cerrados a la derecha. Fijo
$$
 A=(0{,}368,0{,}390],\qquad T=(0{,}390,0{,}499],\qquad
 A_1=(0{,}389,0{,}3895],\qquad A_2=(0{,}3895,0{,}390].
$$
Para cada $p\in A$ se elige libremente $b_p\bmod p$. Uso $X_{p,z}=1_{x\equiv z\bmod p}$, $X_p=X_{p,b_p}$, $D_C=\sum_{p\in C}X_p$, $U_C=1_{D_C>0}$ y $s_C=\sum_{p\in C}1/p$. Las cantidades de B-196 son
$$
 u_{q,z}=q E X_{q,z}U_A,\qquad
 U_1=\sum_{q\in T}\frac{1}{q}\min_{z\bmod q} u_{q,z}
$$
y se busca una minoración positiva de $U_1$ uniforme en las clases de $A$. Cada resultado de este informe con $n$ grande es uniforme en las elecciones indicadas. Hay margen en $1/e<0{,}368$, por la serie de la exponencial hasta grado ocho.

Para cada $q\in T$ sean
$$
 R=\lfloor n^{0{,}78}q^{-0{,}77}\rfloor,\quad H=qR,\quad
 B=\lfloor n/(2H)\rfloor .
$$
Tomo los $B$ primeros bloques consecutivos de $2H$ enteros de $I$ y los divido en dos mitades $I_{i,1},I_{i,2}$ de tamaño $H$, $1\le i\le B$. Para una pareja no ordenada $e=\{p,h\}\subset A_d$ defino $m_e=ph$ y $x_e$ como el representante en $[1,m_e]$ que satisface las dos congruencias. Pongo
$$
 V_{i,d}(e)=\{x_e+m_e t\bmod q:t\in\mathbb Z,\ x_e+m_e t\in I_{i,d}\},
 \qquad
 \Delta(e)=\{k m_e\bmod q:0<|k|\le H/m_e\}.                         \tag{1}
$$
Los índices de $V_{i,d}$ son consecutivos. El índice que corresponde a un entero de esa fila es el mismo al interrogar a todos los terceros primos. Es la [identidad (B) de B-204](../../reviews/entera_cuarta/informe.md) restringida a la mitad indicada. En efecto $qm_e>n$ garantiza que en toda la fila un residuo aparece a lo sumo una vez. Para comprobar si aparece basta calcular $t=(z-x_e)m_e^{-1}\bmod q$ en $[0,q-1]$ y comprobar el intervalo.

Dados $i,j$, formo un grafo bipartito entre las parejas de $A_1$ y las de $A_2$. Antes de mirar las clases se excluyen todos los pares $e,f$ con $\Delta(e)\cap\Delta(f)\ne\varnothing$. En el resto, si $V_{i,1}(e)\cap V_{j,2}(f)$ es no vacío, se pone una arista del color de su **único** residuo $z$. Dos residuos darían por resta un desplazamiento no nulo común a ambos pasos. No se exige que las dos posiciones testigo coincidan. De hecho están en mitades disjuntas. Una arista determina $z$ con las cuatro clases inferiores y los dos números de bloque, sin dar los índices de los testigos.

Sea $N_{ij}(z)$ el número de aristas del color $z$ y defínase
$$
 F_q(z)=\max_{\pi\in\mathfrak S_B}\frac1B\sum_{i=1}^B
           \left(1+\frac{N_{i,\pi(i)}(z)}{R^2}\right)^{-1/2}.          \tag{2}
$$
**Proposición.** Para alguna constante $c>0$ independiente de $n$, para todo $n$ suficientemente grande,
$$
 u_{q,z}\ge c F_q(z)\quad(q\in T,\ z\bmod q),\qquad
 \boxed{\quad U_1\ge c\sum_{q\in T}\frac1q\min_z F_q(z).\quad}         \tag{3}
$$
Para mejorar la cota $1/e$ del #688 basta que existan $C<\infty$ y $\delta>0$ fijos tales que, para todo $n$ grande y toda elección inferior, haya una masa recíproca $\ge\delta$ de primos $q$ en los que **para cada** color haya al menos $\delta B$ parejas de bloques con primeros índices distintos y segundos índices distintos donde $N_{ij}(z)\le CR^2$. Basta completar esas parejas a una permutación. Se podría incluso exigir $i=j$ en todas las consultas. Queda abierta esa estimación de las aristas.

**Por qué serviría.** Para masas en cualquier intervalo de exponentes fijos $(a,b]$ uso $s_{(a,b]}=\log(b/a)+O(1/\log n)$. Recuerdo el argumento elemental de [B-196 §1](../choque_entre_bandas/informe.md). En $(m,2m]$ cada potencia prima aporta $\log p$ a la cuenta por potencias de $\log\binom{2m}m$, con las demás contribuciones no negativas por diferencia de pisos. Sumando en bloques diádicos se obtiene $\sum_{d\le x}\Lambda(d)=O(x)$ con $\Lambda(p^j)=\log p$ y $\Lambda=0$ fuera de las potencias primas. La identidad para $\log(\lfloor x\rfloor!)=\sum_{d\le x}\Lambda(d)\lfloor x/d\rfloor$, la integral del logaritmo y $\sum_{m\ge2}\log(m)/(m(m-1))<\infty$ para retirar las potencias mayores dan $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Sumación parcial da las masas. Separando en $\sqrt x$ se obtiene $\pi(x)=O(x/\log x)$.

Cada cobertura de corte fijo $0<\xi<0{,}368$ usa ambas bandas. En $U_A=1$ todas las incidencias de $T$ son redundantes. La capacidad normalizada es $\log(1/\xi)+o(1)$ por la fórmula de masa y un redondeo por primo. Si $\liminf_n\min_{(b_p)}U_1\ge d>0$, queda excluido todo corte fijo $\exp(-1-d)<\xi<0{,}368$. Por monotonía resulta $\limsup\varepsilon_n\le\exp(-1-d)$. En el resto del trabajo nunca se supone cobertura.

## 2. El problema de los desplazamientos

Para $e$ de (1) escribo $K(e)=H/m_e$. Con estas ventanas se tiene eventualmente
$$
 \frac{R}{n^{0{,}39}}\ge\tfrac12 n^{0{,}00577},\qquad
 B\gg n^{0{,}10523},\qquad
 \tfrac12 q^{0{,}23}\le K(e)\le n^{0{,}002}q^{0{,}23},\qquad
 (2\max_e K(e))^4/q\ll n^{-0{,}0232}.                               \tag{4}
$$
En particular una sola pareja deja en cada mitad al menos $\lfloor K(e)\rfloor$ alternativas. En el intervalo entero la última desigualdad de (4) fallaría. La longitud elegida conserva muchas intersecciones por $p,q$ en cada mitad y hace posible levantar rectángulos de cocientes de pasos a los racionales.

Probaré que, para dos conjuntos arbitrarios $\mathcal E_1,\mathcal E_2$ de esas parejas, de tamaños $\le C_0 LR$ cada uno, $L\ge1$ real,
$$
 \#\{(e,f)\in\mathcal E_1\times\mathcal E_2:
                  \Delta(e)\cap\Delta(f)\ne\varnothing\}
 \ll_{C_0} (LR)^2 L^{-1/3}.                                           \tag{5}
$$
Se permiten conjuntos adaptados a las clases y a $q$. El ahorro depende solo de $L$ y no lleva un factor creciente con $n$. Esto importa porque no hay ninguna tasa supuesta en $U_1\to0$.

El método de [B-192 §2](../estrellas_criticas/informe.md) controla intersecciones de cuatro conjuntos de desplazamientos. Aquí contamos la existencia de un desplazamiento común a dos, sin pagar cuántos son. En [B-184](../emparejadas/informe.md) hay dos parejas con muchas alternativas en su régimen. Estamos cambiando la longitud de observación y los márgenes de exponentes. No se requieren el muestreo crítico ni las conclusiones de esos trabajos.

## 3. Cocientes de altura acotada

### 3.1. Lema en los racionales

Sean $X,Y$ conjuntos finitos de racionales no nulos, con pesos en $[0,1]$ y masas totales $M,N>0$. El peso de un par es el producto de los pesos. Si un grafo entre ellos tiene peso $\delta MN$, $\delta>0$, y en cada arista el cociente reducido $x/y$ tiene numerador de módulo $\le D$ y denominador positivo $\le E_0$, entonces
$$
                         MN\ll D E_0\,\delta^{-4}.                       \tag{6}
$$
La inducción por valuaciones sigue la idea del método de grafos de máximos comunes divisores de Green y Walker. Doy toda la prueba para cocientes con dos cotas distintas y pesos.

Induzco sobre el número de primos que aparecen en los numeradores o denominadores de los vértices. Sin primos solo quedan $\pm1$ y la afirmación es inmediata. En un primo $p$, sean $\alpha_i,\beta_j$ las fracciones de masa de los vértices con valuaciones $i,j\in\mathbb Z$ y $e_{ij}$ la fracción del peso de aristas entre esas dos partes. Si para algún primo y algunos $i,j$ se tiene
$$
 e_{ij}>0,\qquad e_{ij}\ge p^{-|i-j|/4}(\alpha_i\beta_j)^{3/4},
$$
restrinjo el grafo a esas partes y divido las dos coordenadas por $p^i,p^j$, respectivamente. La densidad nueva es $\delta e_{ij}/(\alpha_i\beta_j)$, las masas son $M\alpha_i,N\beta_j$ y las cotas se dividen por $p^{(i-j)_+}$ y $p^{(j-i)_+}$. La inducción da (6) con la misma constante, pues $p^{-|i-j|}(\alpha_i\beta_j)^3/e_{ij}^4\le1$.

Supongo ahora que para cada primo del soporte se tiene
$$
 e_{ij}\le t^{|i-j|}(\alpha_i\beta_j)^{3/4},\qquad t=p^{-1/4}.
$$
Para $p>P_0=10^{22}$ hay una valuación común $c_p$ con
$$
 m=(1-\alpha_{c_p})+(1-\beta_{c_p})\le (20t)^4 .                         \tag{7}
$$
En efecto, por Cauchy en cada diagonal desplazada, la masa fuera de la diagonal es $\le2t/(1-t)$. En la diagonal la suma es $\le(\max_i\alpha_i\max_j\beta_j)^{1/4}$, pues $\sum_i\sqrt{\alpha_i\beta_i}\le1$. Cada máximo es por tanto $\ge1-9t$ para $t<10^{-3}$. Los dos índices máximos coinciden, ya que en otro caso $\sum_i\sqrt{\alpha_i\beta_i}\le 2\sqrt{9t}$ al separar el índice máximo de $\alpha$, incompatible con la masa diagonal. Llamo $c_p$ a ese índice. Primero $m\le18t$. La celda central pesa $\le(1-m/2)^{3/2}\le1-m/2$, las dos franjas con solo un índice central suman $\le4t m^{3/4}/(1-t)$ y las celdas restantes $\le2m^{3/2}$ por Cauchy en cada diagonal, ahora sobre las dos colas. En efecto cada suma de cuadrados de las potencias $3/4$ de una cola es a lo sumo $m^{3/2}$. Como $t\le10^{-5}$ y $m\le18t$, se tiene $2m^{3/2}\le m/4$. De la suma total uno sale (7), incluido el caso $m=0$.

Elimino las aristas donde en algún $p>P_0$ ambos índices difieren de $c_p$. La fracción perdida es a lo sumo $2\cdot20^6\sum_{j>P_0}j^{-3/2}<1/4$. Para $p\le P_0$ se tiene
$$
 \sum_{i,j}e_{ij}^{2/3}\le\sum_{i,j}p^{-|i-j|/6}\sqrt{\alpha_i\beta_j}
 \le1+2/(2^{1/6}-1)<20.
$$
Con $\tau=(80P_0)^{-3}$, descarto las aristas de celdas con $e_{ij}<\tau$ en algún primo pequeño del soporte, a coste total $\le20P_0\tau^{1/3}\le1/4$. Fijo para todos esos primos una sola tupla de celdas que aún conserva al menos la fracción $\tau^{P_0}/2$ de las aristas iniciales en peso, posible porque hay a lo sumo $\tau^{-P_0}$ tuplas.

Divido cada coordenada por un racional fijo. En los primos grandes retiro $p^{c_p}$ en ambos lados, y en los pequeños las potencias $p^i,p^j$ de la tupla en sus lados respectivos. En las aristas conservadas los nuevos racionales $a/b,c/d$ en términos reducidos, $b,d>0$, tienen soportes primos disjuntos y sin primos pequeños. Luego $|a|d\le D$ y $b|c|\le E_0$. Los factores retirados del cociente original son de primos pequeños y no pueden reducir esos productos por cancelación.

Pongo en $M_{ij}$ la masa de la primera coordenada con $2^i\le|a|<2^{i+1}, 2^j\le b<2^{j+1}$, y en $N_{kl}$ la masa análoga para $|c|,d$. Son respectivamente $\le2^{i+j+1},2^{k+l+1}$. Para $r=i+l,\ s=j+k$ fijos, la masa de todos los pares de esos bloques es a lo sumo
$$
 2\cdot2^{(r+s)/2}\sum_{i,j}\sqrt{M_{ij} N_{s-j,r-i}}
 \le 2\cdot 2^{(r+s)/2}\sqrt{MN}.
$$
Los índices negativos tienen masa cero. Sumando geométricamente en $2^r\le D,\ 2^s\le E_0$ se obtiene $O(\sqrt{DE_0 MN})$. Una fracción absoluta positiva del peso $\delta MN$ cumple estas restricciones. Esto da incluso el exponente dos en esta rama y completa la inducción con cuatro. Las constantes absolutas que da la prueba son muy grandes.

### 3.2. Levantamiento de rectángulos

Para pesos en $[0,1]$ sobre dos copias de $\mathbb F_q^\times$, de masas $M,N$, considero las aristas con
$$
 x/y\equiv a/b\bmod q,\qquad 0<|a|\le D,\qquad 1\le b\le E_0,
 \qquad 2(D E_0)^2<q,\quad D,E_0\ge1.
$$
Su peso total satisface
$$
                   \delta MN\ll (D E_0)^{1/6}(MN)^{5/6}.             \tag{8}
$$
También se permiten subgrafos. El caso de peso cero es inmediato. En cada arista el racional reducido $\theta(x,y)$ es único, pues la diferencia de los productos cruzados tiene módulo $\le2D E_0<q$.

Justifico que se puede elegir un rectángulo de vecindades con densidad suficiente. Normalizo los pesos de partida a probabilidades $\alpha_x,\beta_y$. Retiro sucesivamente los vértices cuya masa de vecinos restantes sea $<\delta/4$ en la otra medida normalizada **original**. Pierdo a lo sumo $\delta/4$ por lado. Escribo $A_{xy}$ para la matriz de aristas remanentes, $d_x=\sum_y\beta_y A_{xy}$, $e_y=\sum_x\alpha_x A_{xy}$ y $\delta'=\sum_x\alpha_x d_x\ge\delta/2$. En las sumas siguientes figuran solo los vértices conservados. Con $C(x,x')=\sum_y\beta_y A_{xy}A_{x'y}/e_y$ se tiene
$$
 \sum_{x,x'} \alpha_x\alpha_{x'}\frac{C(x,x')^2}{d_xd_{x'}}
 \ge \frac{(\sum_{x,x'}\alpha_x\alpha_{x'} C(x,x'))^2}{(\delta')^2}=1.
$$
Es Cauchy, ya que el numerador es $(\sum_y\beta_y e_y)^2$. Al abrir el cuadrado se cuentan los cuatro lados de un rectángulo con denominador $d_xd_{x'}e_ye_{y'}$. Sustituyo $1/(d_{x'} e_{y'})$ por $16/\delta^2$ en la cota superior. Para cada arista $x,y$ queda la masa de las aristas entre los vecinos de $y$ y los de $x$ dividida por $d_x e_y$, es decir, su densidad. Como la masa de aristas es $\delta'\le\delta$, alguna arista $(x_0,y_0)$ da densidad $\ge\delta/16$. Las dos partes de ese subgrafo tienen masas al menos $\delta M/4$ y $\delta N/4$ en los pesos originales.

Levanto esas dos partes por las aplicaciones
$$
 x\mapsto \theta(x,y_0),\qquad
 y\mapsto \theta(x_0,y_0)/\theta(x_0,y).
$$
Son inyectivas en cada lado al reducir módulo $q$. En cada arista del subgrafo,
$$
 \theta(x,y_0)\theta(x_0,y)=\theta(x,y)\theta(x_0,y_0)
$$
como racionales, pues ya vale la congruencia y la diferencia de productos enteros al quitar denominadores tiene módulo a lo sumo $2(D E_0)^2$. El cociente de las coordenadas levantadas es exactamente $\theta(x,y)$. Por (6) aplicado con los pesos originales, $\delta^2 MN/16\ll D E_0(\delta/16)^{-4}$. Esto demuestra (8).

### 3.3. Una criba elemental

Para una clase dada módulo el primo $q$ y un intervalo de longitud $Y$ con $Y/q\ge n^\gamma$ y $q\ge n^\gamma$, $\gamma>0$ fijo, la cantidad de enteros en esa clase sin factor primo $\le n^{\gamma/8}$ es
$$
                           \ll_\gamma Y/(q\log n).                       \tag{9}
$$
En las aplicaciones los enteros son positivos y el intervalo tiene longitud a lo sumo $O(n)$. Para verificarlo pongo $D=\lfloor n^{\gamma/8}\rfloor$ y uso las funciones de Möbius $\mu$ y de Euler $\varphi$. Sean
$$
 G=\sum_{m\le D}\mu(m)^2/\varphi(m),\quad
 y_m=\mu(m)/(\varphi(m)G),\qquad
 \lambda_d=d\sum_{d\mid m,\ m\le D}\mu(m/d)y_m .
$$
Se tiene $G\gg\log D$ porque al descontar de $\sum_{m\le D}1/m$ los múltiplos de cuadrados de enteros mayores que uno se pierde a lo sumo la fracción $\sum_{j\ge2}j^{-2}\le3/4$. Además $\lambda_1=1$, $|\lambda_d|\le D$, y $\sum_{m\mid d,d\le D}\lambda_d/d=y_m$ por inversión. La suma sobre la clase del cuadrado de $\sum_{d\mid x,d\le D}\lambda_d$ mayora la cuenta buscada. Al desarrollar se obtiene por el resto chino
$$
 \frac Yq\sum_{d,e\le D}\frac{\lambda_d\lambda_e}{[d,e]}+O(D^4)
 =\frac Yq \sum_{m\le D}\varphi(m)y_m^2+O(D^4)
 =\frac{Y}{qG}+O(D^4).
$$
Aquí $[d,e]$ es el mínimo común múltiplo y se usa $\gcd(d,e)=\sum_{m\mid d,m\mid e}\varphi(m)$. Los mínimos comunes múltiplos de los divisores son coprimos con $q$, y $D^4\le n^{\gamma/2}$. Se obtiene (9).

### 3.4. Suma de escalas y prueba de (5)

Agrupo las parejas por $K\le K(e)<2K$ con $K$ potencia de dos. Hay $O(\log n)$ grupos. Los productos $m_e$ están en $(H/(2K),H/K]$, determinan sus parejas, y tienen todos los factores primos $>n^{0{,}389}$. En un grupo no vacío $H/(2Kq)\gg n^{0{,}778-0{,}499}$, de modo que (9), por ejemplo con $\gamma=1/10$, da
$$
 \max_{z\bmod q}\#\{e:K\le K(e)<2K,\ m_e\equiv z\bmod q\}
                    \ll R/(K\log n).                                   \tag{10}
$$
Esta cuenta se hace antes de filtrar según las clases. El mismo cálculo sirve para cualquier subfamilia.

Doy masa $1/(LR)$ por pareja en $\mathcal E_1,\mathcal E_2$ y sumo los pesos por residuo del producto en cada grupo. Sean $M_K,N_J$ las masas de los grupos de ambos lados. En los grupos $K,J$ los pesos individuales por residuo son $\le C/(LK\log n), C/(LJ\log n)$ por (10). Para una arista de desplazamiento común, $m_e/m_f\equiv l/k\bmod q$ con $0<|l|\le2J,\ 0<|k|\le2K$. Se absorbe el signo del denominador en el numerador. Por (4) se cumple $2(4JK)^2<q$ eventualmente. Al dividir cada lado por su tope de peso, aplicar (8) y restaurar los factores originales, la masa de estas aristas queda acotada por
$$
 \ll (L\log n)^{-1/3}(M_K N_J)^{5/6}.
$$
Por Hölder $\sum_K M_K^{5/6}\ll_{C_0}(\log n)^{1/6}$ y lo mismo para $N_J$. Se cancelan exactamente las potencias del logaritmo. Esto demuestra (5). Sin el ahorro de (9) este argumento pediría una tasa no disponible para $L$. No se ha estimado la suma de las cardinalidades de las intersecciones de (1).

## 4. De la primera clase a las aristas del mismo color

Fijo $q,z$ y pongo
$$
 u_i=R^{-1}\sum_{x\in I_{i,1}\cup I_{i,2}} X_{q,z}(x) U_A(x).
$$
En particular $B^{-1}\sum_i u_i\le n u_{q,z}/(BH)=(2+o(1))u_{q,z}$, incluso si todo el coste de la parte final sin bloques queda fuera. Cada mitad da, para $d=1,2$,
$$
 R^{-1}\sum_{x\in I_{i,d}} X_{q,z}(x) D_{A_d}(x)
       =s_{A_d}+O(n^{0{,}39}/R),                                       \tag{11}
$$
por contar una clase de paso $pq$ para cada $p$. El error tiende a cero por (4).

Sea $s_*>0$ el menor de los dos límites de $s_{A_d}$. En la primera mitad de $i$ y la segunda mitad de $j$ hago la construcción siguiente. Tomo un entero $L\ge2$. En cada sitio con $X_{q,z}=1$ separo los $d_x=D_{A_d}(x)$ primos incidentes en grupos de $L$, descartando los $<L$ sobrantes. En cada grupo conservo todas las parejas. Forman en cada lado un conjunto $\mathcal E_d$ de parejas distintas, pues $qph>n$. Cada $p$ interviene en $\le (L-1)(R/p+1)$ parejas. Si $k=i$ para $d=1$ y $k=j$ para $d=2$, se tiene
$$
 \frac{|\mathcal E_d|}{LR}=
 \frac{L-1}{2L}\frac1R\sum_{\substack{x\in I_{k,d}\\X_{q,z}(x)=1}}
                            L\lfloor d_x/L\rfloor
 \ \ge\ \frac{L-1}{2L}\big(s_{A_d}-Lu_k-O(n^{0{,}39}/R)\big).             \tag{12}
$$
El coste del sobrante solo se carga donde $U_A=1$. Ignorarlo da también la cota superior $(s_{A_d}+o(1))/2$.

Si $L(u_i+u_j)\le s_*/4$, ambos conjuntos tienen tamaño al menos $s_*LR/8$ para $n$ grande. En su producto, salvo una fracción $O(L^{-1/3})$ por (5), todas las parejas de vértices conservan la arista del color $z$. Esto vale para **cualquier** agrupación. Para $L\ge L_0$ con $L_0$ fijo suficientemente grande resulta
$$
                N_{ij}(z)\ge (s_*^2/128)L^2R^2.                        \tag{13}
$$
Si $u_i+u_j\le s_*/(8 L_0)$ tomo $L=\lfloor s_*/(4(u_i+u_j))\rfloor$. La suma del denominador es positiva por (11). Se obtiene $(1+N_{ij}(z)/R^2)^{-1/2}\ll u_i+u_j$. Si la suma es mayor, la misma cota sigue de que el miembro izquierdo vale a lo sumo uno. Promediar con $j=\pi(i)$ demuestra (3), con una constante que puede reducirse para absorber los bordes.

Por ejemplo, si $U_1\to0$, elijo cualquier mínimo $z_q$ por primo y $L=\lfloor(U_1+n^{-1})^{-1/3}\rfloor$. La masa recíproca de primos con $u_{q,z_q}>(U_1+n^{-1})^{2/3}$ es $o(1)$. Fuera de ellos, salvo $o(B)$ bloques en cada primo, $u_i\le s_*/(8L)$ por la media de $u_i$. Entre **todos** los bloques restantes se cumplen (12) y (13) con los mismos colores. Así se pueden exigir además el tope de grados por primo, los grupos de $L$ y la fracción $1-o(1)$ de aristas entre las dos partes de (12). Estas condiciones son más exigentes que contar el total bruto de (2).

## 5. Un primo común en todo el intervalo

La reducción anterior solo usaba las clases inferiores. Doy otra que solo necesita una parte de las superiores. Mantengo $A,T$ y tomo las tres subbandas de $T$
$$
 Q=(0{,}390,0{,}470],\quad P=(0{,}485,0{,}490],\quad
 D=(0{,}490,0{,}499].
$$
Para cada $p\in P$ considero por separado $t=0,\ldots,\lfloor n/p\rfloor-1$, dividido en dos intervalos consecutivos de tamaños iguales salvo a lo sumo uno. El primero tiene el piso de la mitad. Elijo **una** clase $a_h$ para cada $h\in D$, que será la misma para todas las consultas $q\in Q$ en este $p$. Pongo $J=n/(pq)$. Para cada $q\in Q$ construyo un grafo entre dos copias de $D$, con los conjuntos
$$
 V_d(h)=\{t\bmod q:t\text{ en la mitad }d,\quad t\equiv a_h\bmod h\},
 \qquad
 \Delta_p(h)=\{kh\bmod q:0<|k|\le n/(ph)\}.
$$
Como en §1, se elimina $h,h'$ si $\Delta_p(h)\cap\Delta_p(h')\ne\varnothing$. En el resto se cuenta una arista de color $z$ si $V_1(h)\cap V_2(h')=\{z\}$. Se denota por $N_{p,q}(z)$ el número de aristas de ese color. La asignación $a=(a_h)$ se entiende en esta notación.

**Proposición.** Con $\rho=n^{-0{,}002}+n^{-0{,}368}$ se tiene
$$
 \boxed{\quad
 \sum_{p\in P}\frac1p\min_{a}
       \sum_{q\in Q}\frac1q \min_z
       \left(1+N_{p,q}(z)/J^2\right)^{-1/2}
 \ll U_1+\rho .\quad}                                                  \tag{14}
$$
La selección de $a$ dentro de cada $p$ es común a todos los $q$. Es lícito en esta prueba limitarse a **un** primo $p$ si se sustituye la media en $p$ por su mínimo y se ajusta la constante. No sería lícito elegir un $p$ adverso para esa conclusión. La afirmación no exige que los $a$ de distintos $p$ sean coherentes.

### 5.1. El paso desde el coste a las filas

Elijo arbitrariamente entre los mínimos de $u_{q,z}$ para todos los $q\in T$, y escribo $b_q$ para las clases resultantes. Así $E U_A D_T=U_1$. Con $g_C=D_C-U_C$, $w_C=E g_C$, $r=s_T/s_A$ y $F=g_T+U_AU_T$ recupero el paso clave de B-196. En $U_A=1$ se tiene $F=D_T$. De aquí
$$
 E F^2=E D_T(D_T-1)-w_T+2U_1-E U_AU_T,\quad
 E Fg_A=E D_A D_T-U_1,\quad E g_A^2=E D_A(D_A-1)-w_A .
$$
Al desarrollar el cuadrado, los tres momentos de parejas se sustituyen por $s_T^2,s_As_T,s_A^2$ con error $O(\rho)$, pues por pareja distinta el error es a lo sumo $1/n$, y la diagonal excluida cuesta $\le n^{-0{,}368}(s_A+s_T)$. Por tanto
$$
 E(F-rg_A)^2+w_T+r^2 w_A+E U_AU_T=2(1+r)U_1+O(\rho).
$$
Como $r$ está acotado y separado de cero, $W=w_{A\cup T}=w_A+w_T+E U_AU_T\ll U_1+\rho$.

Escribo $d=D_{A\cup T}$, $\lambda=s_D/(s_A+s_T)$ y $f=D_D-\lambda d$, donde $D_D$ es el grado en la banda $D$. Se tiene
$$
 E 1_{d\ge2} f^2\ll W+\rho .
$$
En efecto, cada coeficiente $c_h=1_{h\in D}-\lambda$ tiene módulo $\le1$ y $\sum c_h/h=0$. Los términos distintos no necesitan el recorte, su media es $-\sum c_h^2/h^2+O(\rho)$ por el resto chino. La diagonal recortada cuesta $\le E 1_{d\ge2}d\le2W$. Esta cuenta es la comparación de bandas de [B-192 §3.1](../estrellas_criticas/informe.md). Como $\lambda$ está separada de cero, al usar $\lambda^2 d^2\le2 f^2+2 D_D^2$ se obtiene
$$
 E\frac{D_P D_Q}{1+D_D}\ll U_1+\rho .                                  \tag{15}
$$
Solo intervienen sitios con $d\ge2$, donde el segundo término dividido por $1+D_D$ cuesta $\le D_D\le d$.

### 5.2. Dos elecciones de hojas determinan el residuo

Con $1\le b_p\le p$ se toma $x=b_p+p t$. Para este $p$ se usan
$$
 a_h=(b_h-b_p)p^{-1}\bmod h,\qquad z_{p,q}=(b_q-b_p)p^{-1}\bmod q,\qquad
 \gamma_{p,q}=\frac1J\sum_{\substack{0\le t<\lfloor n/p\rfloor\\t\equiv z_{p,q}\bmod q}}
                  \frac1{1+D_D(b_p+p t)} .
$$
La comparación $\sum_{p,q}\gamma_{p,q}/(pq)\le E D_P D_Q/(1+D_D)$ es exacta porque se omite solo el posible último término de cada fila $p$ y $pqJ=n$.

Para $\Delta_p$ vale (5) con $J$ en lugar de $R$ y las hojas $h$ en lugar de las parejas $e$. En efecto $K(h)=n/(ph)$ está entre $n^{0{,}011}$ y $n^{0{,}025}$ y $q>n^{0{,}39}$. En un grupo $K\le K(h)<2K$ se cuentan primos $h$ en $(n/(2pK),n/(pK)]$. La longitud dividida por $q$ es $\gg n^{0{,}02}$ y (9) con $\gamma=1/100$ da $O(J/(K\log n))$ por residuo. Se aplica (8) con los mismos numeradores y denominadores de §3.4 y se suman los mismos niveles. En (8) la letra $D$ denota el tope del numerador.

En cada mitad hay $J/2+O(1)$ índices de la clase $z_{p,q}$. Si $\gamma_{p,q}$ es suficientemente pequeño, tomo $L=\lfloor 1/(8\gamma_{p,q})\rfloor$. Entre las dos mitades solo hay $\le L\gamma_{p,q}J\le J/8$ índices de grado $D_D<L$. En cada índice restante elijo $L$ hojas arbitrarias. Una hoja no se usa en dos índices porque $pqh>n$. Cada lado da entre $LJ/4$ y $LJ$ hojas. Por (5) entre ambos lados salvo una fracción $O(L^{-1/3})$ todas las aristas tienen el color $z_{p,q}$. Esto muestra
$$
                (1+N_{p,q}(z_{p,q})/J^2)^{-1/2}\ll\gamma_{p,q}.        \tag{16}
$$
Para $\gamma_{p,q}$ mayor que la constante fijada se usa la cota trivial de uno. Se obtiene (14) por (15), minimizando primero en $z$ y luego en el vector $a$.

Si $U_1\to0$, para casi todos los primos $p$ en masa recíproca, y después para casi todos los $q$ en la misma medida, $\gamma_{p,q}=o(1)$ por Markov dos veces. Para precisarlo, con $r_0=U_1+\rho$ se descartan los $p$ con $\sum_q\gamma_{p,q}/q>r_0^{2/3}$ y dentro de cada $p$ los $q$ con $\gamma_{p,q}>r_0^{1/3}$. Las masas descartadas son $O(r_0^{1/3})$. En las filas restantes la selección anterior usa $L\to\infty$ uniformemente. Dadas las tres clases de $p,h,h'$ en el intervalo original, casi todas las combinaciones de dos hojas así obtenidas determinan $z_{p,q}$ y por ello $b_q\bmod q$. Se desconocen los dos índices concretos de los aciertos. La conclusión es simultánea con el mismo $p$ para muchos $q$ y con las mismas clases de las hojas. Al cambiar $a$ por separado para cada $q$ se perdería esta condición.

### 5.3. Un intervalo único de longitud $\lfloor\sqrt n\rfloor$

Se puede eliminar del problema de llegada incluso la elección del primo común. Sea $Y=\lfloor\sqrt n\rfloor$. En $t=0,\ldots,Y-1$ escojo libremente una clase $a_h\bmod h$ por cada $h\in D$. En cada $q\in Q$ uso las dos mitades de este intervalo, la primera de longitud $\lfloor Y/2\rfloor$, y construyo el grafo de §5 con
$$
 J_q=Y/q,\qquad
 \Delta(h)=\{kh\bmod q:0<|k|\le Y/h\}.
$$
Cada extremo de una arista de color $z$ tiene un único índice testigo $t$ de ese color porque $qh>Y$. La definición de $k_q(z)$ toma el mayor entero $k\ge1$ que satisfaga estos dos requisitos.

1. Tomar en cada mitad al menos $J_q/4$ índices distintos de la clase $z$ y en cada índice exactamente $k$ hojas que lo acierten.
2. Obtener aristas de color $z$ en al menos la mitad del producto de los dos conjuntos de hojas elegidas.

Pongo $k_q(z)=0$ si no hay ningún $k$ admisible. Una hoja no se puede repetir entre índices distintos de esa clase. Es esencial el cupo de $k$ en cada índice seleccionado. Entonces
$$
 \boxed{\quad
   \min_{(a_h)_{h\in D}}
       \sum_{q\in Q}\frac{1}{q(1+\max_{z\bmod q} k_q(z))}
      \ll U_1+\rho .\quad}                                              \tag{17}
$$
La izquierda ya no contiene $p$, sus posibles clases ni datos de las franjas inferiores. Se busca una cota positiva para esta cantidad. Bastaría que, para algún $K$ fijo y toda selección de las clases $a_h$, los primos $q$ donde ningún color permite más de $K$ hojas por índice tuvieran masa recíproca separada de cero.

En este intervalo sigue valiendo (5) para las hojas con $R$ sustituido por $J_q$. En efecto $\tfrac12 n^{0{,}001}\le Y/h\le n^{0{,}01}$, $q>n^{0{,}39}$ y en los grupos de §3.4 la longitud $Y/(2K)$ dividida por $q$ es $\gg n^{0{,}02}$. Valen otra vez (8) y (9). Para $d_a(t)=\sum_{h\in D}1_{t\equiv a_h\bmod h}$ y cada $z$, el argumento de §5.2 da
$$
  \frac{1}{1+k_q(z)}
       \ll \frac1{J_q}\sum_{\substack{0\le t<Y\\ t\equiv z\bmod q}}
                       \frac1{1+d_a(t)}.                                \tag{18}
$$
En detalle, si la media de la derecha sin la constante es $\gamma$ pequeña, en cada mitad quedan al menos $J_q/4$ índices de grado $\ge L=\lfloor1/(8\gamma)\rfloor$. Se eligen $L$ hojas en cada uno. La fracción de pares excluidos es $O(L^{-1/3})$, inferior a la mitad para $L$ suficientemente grande. Así $k_q(z)\ge L$. Si $\gamma$ no es pequeña se usa la cota trivial de uno a la izquierda.

Para pasar al problema original tomo las mismas clases minimizantes que en §5.1. Divido los índices de cada fila $p\in P$ en $B_p=\lfloor n/(pY)\rfloor$ bloques enteros de longitud $Y$, omitiendo el resto. Dentro del bloque $j$ con $0\le j<B_p$ uso $x=b_p+p(jY+t)$, luego las hojas tienen clases $a_h=(b_h-b_p)p^{-1}-jY\bmod h$ y el color es $z=(b_q-b_p)p^{-1}-jY\bmod q$. Se cumple $x\le n$ pues $1\le b_p\le p$. Llamo $S$ al miembro izquierdo de (17). Por (18), en cada bloque
$$
 S\ll Y^{-1}\sum_{x\ \mathrm{del\ bloque}}\frac{D_Q(x)}{1+D_D(x)} .
$$
En esta cuenta $qJ_q=Y$ y se usa una sola asignación de hojas por bloque para todos los $q$. Multiplico por $Y/n$ y sumo en $p,j$. El lado derecho está acotado por (15) y a la izquierda el factor es
$$
 \frac Yn\sum_{p\in P} B_p
   =s_P+O(|P|Y/n)=s_P+O(n^{-0{,}01})
$$
separado de cero. Esto prueba (17) sin exigir que el perfil libre de $D$ satisfaga ninguna condición de traslación. En cambio, si $U_1\to0$, entre los perfiles que dan valores pequeños al funcional antes del mínimo de (17) debe haber casi todos los de esa familia de traslaciones en la media indicada.

**Alcance de la reducción.** Al calcular $k_q(z)$ se puede empezar con el mayor $k$ que cumple solo el requisito 1, calculable ordenando los grados en cada mitad. Si es suficientemente grande cumple también el 2 por (5), con cualquier elección de las hojas. Por tanto ambos máximos coinciden por encima de un umbral absoluto. La novedad aritmética para esa abundancia es que se puede exigir que casi todas las parejas determinen el color por el paso y el origen de sus dos hojas. La cota de grados en sí sigue abierta. El ensayo no gana una separación adicional a partir de que se cumpla el primer requisito.

## 6. Límites y contraejemplo al recuento sin cupos

**La longitud de los bloques importa.** Para el cálculo directo de §1, en la subbanda $0{,}390<\log_n q\le0{,}410$ y usando todo $I$ en ambas consultas, dos parejas inferiores con un testigo cada una en el tercio central y del mismo color dejan numerosas alternativas. En efecto sean $m,m'$ los productos y $K=\lfloor n^{0{,}22}/4\rfloor$. Por palomar alguna clase $im-jm'\bmod q$ entre $0\le i,j\le K$ aparece al menos $(K+1)^2/q$ veces. Al restar una de esas soluciones se obtienen desplazamientos comunes $k m\equiv l m'\bmod q$. Son distintos para las distintas soluciones porque $K<q$ y los dos productos son unidades. Como $m,m'\le n^{0{,}78}$, los testigos desplazados permanecen en $I$. Se obtienen $\gg n^{0{,}03}$ alternativas, contando la original. Esta es la obstrucción de [B-184](../emparejadas/informe.md) adaptada a estas franjas. La conclusión sobre dos parejas de (13) da los bloques junto a las cuatro clases.

**Un solo primo en (14) puede admitir la concentración de aristas.** Fijo arbitrariamente $p\in P,q\in Q$ y un color $z$. En cada mitad hay $J/2+O(1)$ lugares de ese color. Con $L=\lceil\log n\rceil$ puedo dar a cada uno $L$ hojas diferentes sin repetir ninguna, pues $J\le n^{0{,}125}$ y $|D|\ge n^{0{,}49}s_D$. Doy a cada una su clase $a_h$ en el lugar asignado y completo las demás clases libremente. Se obtiene $N_{p,q}(z)\gg L^2 J^2$ por (5) como en §5.2. Se puede hacer incluso simultáneamente para $\lfloor n^{0{,}3}\rfloor$ primos distintos de $Q$, reservando hojas disjuntas, dado que $0{,}3+0{,}125<0{,}49$. Esta subfamilia tiene masa recíproca $o(1)$. Para que este mecanismo de asignación de $L$ hojas por índice funcionara en una familia de masa recíproca separada de cero, haría falta reutilizar hojas entre primos. El ejemplo descarta una cota $O(J^2)$ para cada primo por separado, sin deducir de sus aristas un coste original pequeño.

**El recuento bruto en (17) falla incluso simultáneamente para todos los primos.** Denoto por $N_q(z)$ el número total de aristas de color $z$ del grafo de §5.3. Existe para cada $n$ grande un perfil donde
$$
 N_q(0)\gg n^{0{,}49}\gg n^{0{,}27} J_q^2\quad(q\in Q),\qquad
                 k_q(z)\le27\quad(q\in Q,\ z\bmod q).                   \tag{19}
$$
En particular, sustituir en (17) el sumando sin el factor $1/q$ por $\min_z(1+N_q(z)/J_q^2)^{-1/2}$ daría un mínimo que tiende a cero. La implicación desde pérdida pequeña seguiría siendo cierta, pero sería imposible la separación buscada.

Para cada $q\in Q$ tomo un múltiplo $t_q$ de $q$ en la segunda mitad, posible por $J_q\gg n^{0{,}03}$. Los $t_q$ son distintos, pues $qq'>Y$ si $q\ne q'$. Elijo una inyección $q\mapsto h_q\in D$, con $a_{h_q}=t_q\bmod h_q$. Doy clase cero a todas las hojas restantes. Hay $\gg n^{0{,}49}$ de estas últimas ya que $|D|\ge n^{0{,}49}s_D$ y $|Q|\le n^{0{,}47}$. Para cada $q$ todas las restantes aciertan en cero y $h_q$ acierta en $t_q$ con el mismo color. Se excluyen como máximo $O(n^{0{,}129})$ hojas por conflicto de desplazamientos. En efecto $kh\equiv l h_q\bmod q$ con $0<|k|,|l|\le n^{0{,}01}$ deja a lo sumo $n^{0{,}499}/q+1$ posibilidades por par $k,l$. Esto prueba la primera cuenta de (19), ya que $J_q\le n^{0{,}11}$.

Para la segunda escojo la inyección uniformemente sin reposición. En cada $t>0$ acierta a lo sumo una hoja de clase cero, pues el producto de dos hojas excede $Y$. Hay a lo sumo un $q$ con $t=t_q$. Para cualquier otro $q$, un acierto de $h_q$ exige que divida el entero no nulo $t-t_q$ de módulo menor que $Y$. Solo una hoja a lo sumo puede dividirlo. Dadas las selecciones anteriores, la probabilidad condicional es a lo sumo $1/(|D|-|Q|)\ll n^{-0{,}49}$. Por unión sobre los índices y sobre las elecciones de 26 primos, la probabilidad de tener 26 de esos aciertos adicionales en algún índice es $\ll Y (C n^{0{,}47-0{,}49})^{26}=o(1)$. Fijo una realización con a lo sumo 25. El grado fuera de cero es $\le1+1+25=27$, lo que prueba la cota de $k_q(z)$ en vista de la segunda mitad. El mismo ejemplo funciona para la consulta sin cupos de (14) en cada $p$ por separado al ajustar los exponentes, como se precisa a continuación.

**Efecto sobre (14).** Para cada $p$ se usa $Y'=\lfloor n/p\rfloor\le n^{0{,}515}$ en la construcción del centro. Para el recuento bruto basta la primera parte, válida con $Y'/h\le n^{0{,}025}$ y $J\le n^{0{,}125}$. Hay $O(n^{0{,}159})$ hojas excluidas y $N_{p,q}(0)\gg n^{0{,}49}$ para todos los $q$. Por tanto la izquierda de (14), al permitir clases distintas en cada $p$, tiende incondicionalmente a cero. Su información útil es la conclusión simultánea para las clases reales de §5.2. Para perseguir una minoración sin conocer esas clases propongo (17), que conserva las cuotas y excluye este ejemplo. No afirmo que descarte todas las posibles agrupaciones.

## 7. Contraste con ternas de peso cero o $1/n$

Tomo como etiquetas activas las clases de **un solo centro** $c\in I$ en cada primo de $A\cup T$, una por primo. En las progresiones auténticas, fuera de $c$ el grado es $\le2$ por $3\cdot0{,}368>1$. En cada mitad que no contiene a $c$ hay a lo sumo $R$ parejas que pueden dar un color fijado, por los $R$ enteros de esa clase y la unicidad de la pareja en cada uno. Para $i=j$ salvo a lo sumo un índice resulta $N_{ii}(z)\le R^2$ para todo $z$, de donde $F_q(z)\ge(1-1/B)/\sqrt2$. De hecho en toda clase superior la masa de incidencias de $A$ es $s_A+O(q|A|/n)$ en la escala de $u_{q,z}$. El centro cuesta $\le q|A|/n=o(1)$ en esa escala. Se tiene $u_{q,z}\ge s_A/2-o(1)$, también en el centro elegido.

**Modelo fraccional.** Ya con una activa por primo el procedimiento de [B-204 §4.1](../../reviews/entera_cuarta/informe.md) cumple las parejas exactas en un espacio de probabilidad. Para comprobarlo directamente pongo $s=s_A+s_T$ y $\epsilon=1/\log n$. En un evento de masa $\epsilon^2$ activo los primos independientemente con probabilidades $1/(p\epsilon)$. Fuera de él doy masa absoluta $(1-\epsilon)/p$ a la activa aislada de cada primo y el resto al vacío, posible porque $s<1/3$ eventualmente. La probabilidad de cada activa es $1/p$, y para dos activas distintas es exactamente $1/(ph)$. Reparto los estados sin activación en los demás residuos de cada primo uniforme e independientemente, manteniendo las parejas exactas por diferencia. Las ternas de activas tienen masa $\le n^{-3\cdot0{,}368}/\epsilon=o(1/n)$, y en las demás ternas las activas indicadas pesan el producto y cada inactiva prescrita cuesta a lo sumo $2/p$ tras condicionar por los estados. El coste de la activa superior de cada primo es $\le\epsilon$ en la escala de $u_{q,z}$. Por tanto $U_1\le\epsilon s_T\to0$, mientras que el grafo construido con esos nombres de las clases y los orígenes reales da $F_q(z)\gg1$ para todos los colores.

**Modelo con sitios indivisibles.** Ahora conservo las etiquetas, los tamaños de todas las clases, las cuentas de cada pareja activa del intervalo y la condición de peso $0$ o $1/n$ para **cada** terna con al menos dos activas. Puedo tener $U_1\to0$ en particiones de exactamente $n$ sitios con esas restricciones. Toda terna de etiquetas activas que aparezca tiene incluso una solución aritmética en $I$ al consultarla aisladamente, pues $c$ es una solución. La fórmula (2) calculada con los orígenes y pasos obligatorios de las mismas etiquetas sigue separada de cero. Por tanto (3) distingue el modelo. El paso que se pierde es la colocación simultánea.

Doy los detalles de una versión de [B-204 §6.4](../../reviews/entera_cuarta/informe.md) para una activa y error agregado. El argumento de este caso es autónomo.

* Escribo $\eta=1/\log n$, $w_p=1/p$ y $s=\sum w_p\to\log(0{,}499/0{,}368)<1/3$ por los tres primeros términos de la serie de $e^{1/3}$. En $N=\lfloor(1-\eta)n\eta^2\rfloor$ sitios independientes activo independientemente los primos con probabilidades $w_p/\eta$. Para cada primo la cuenta tiene media $\le n\eta w_p$ y para cada pareja distinta media $\le(1-\eta)n w_p w_h$. Simultáneamente, con probabilidad $1-o(1)$, las individuales son $\le 2n\eta w_p$ y las de cada pareja están entre $(1-2\eta)n w_p w_h$ y $(1-\eta/2)n w_p w_h$. En efecto para una suma de Bernoulli de media $m$ se tiene $E e^{tX}\le\exp(m(e^t-1))$ por independencia. Markov con $t=\pm d/2$, $0<d\le1$, y $e^t\le1+t+t^2$ da $2\exp(-d^2m/4)$ para desviaciones mayores que $dm$. Con $d=\eta/3$ los pisos no afectan a los márgenes, las medias de parejas son $\gg n^{0{,}002}$ y se suman solo polinómicamente muchos errores. Además el grado de cada sitio es $\le 10/\eta$ con probabilidad conjunta $1-o(1)$ por el mismo momento exponencial a parámetro uno, pues la media por sitio es $s/\eta$.
* El número de pares de sitios con una terna repetida tiene esperanza
$$
 \le N^2\eta^{-6}\left(\sum_p w_p^2\right)^3
 \ll n^{2-3\cdot0{,}368}\eta^{-2}=o(n\eta^2).
$$
  Por Markov se puede fijar una realización con todas las cotas anteriores y $o(n\eta^2)$ pares conflictivos. Vacío ambos sitios de cada conflicto. Por la cota de grado se pierden $o(n)$ parejas contadas con multiplicidad. Las cuentas restantes de parejas están por debajo de las metas, porque $\eta n^{0{,}002}/2\to\infty$ absorbe el redondeo por pareja. La suma de los déficits es $o(n)$, usando $O(n^{0{,}998})$ redondeos y $\sum_{p<h}1/(ph)=O(1)$.
* Añado cada pareja que falta en un sitio separado, luego cada etiqueta aislada hasta su cuota. Es posible porque la demanda por primo hasta el paso de parejas es $\le(2\eta+s)n/p+O(n^{0{,}499})$, menor que su cuota. Se completa con vacíos hasta $n$, pues $N=o(n)$ y la suma de las cuotas es $(s+o(1))n$. Cada terna activa aparece como máximo una vez. Hay $o(n)$ sitios con al menos dos activas. El coste agregado de las activas superiores contra la unión inferior es $o(1)$, pues entre los $N$ sitios iniciales hay a lo sumo $2n\eta s$ incidencias y solo se añadieron $o(n)$ parejas. Por minimización, $U_1=o(1)$.
* Para cada primo $r$, coloreo los sitios de dos o más activas sin activa de $r$ con sus residuos inactivos. Prohíbo el color usado por todo vecino anterior que comparta dos activas y limito los usos de un color en esta etapa a $\lfloor n/(4r)\rfloor$. El número de vecinos de cada sitio es $\ll\eta^{-2}(n^{1-2\cdot0{,}368}+1)=o(r)$ y hay $o(r)$ colores llenos. Quedan colores disponibles en cada paso. Este reparto da la unicidad requerida para toda terna con dos activas. Quedan $(s_A+o(1))n$ sitios con solo una activa inferior, porque todas las incidencias iniciales y parejas añadidas cuestan $o(n)$. En cada primo superior $q$ doy $\lfloor s_A n/(3q)\rfloor$ de esos sitios a cada color inactivo. Hay cuota suficiente tras el tope de $n/(4q)$ y esos sitios pueden servir en primos diferentes. Completo las cuotas en los demás sitios de grado activo cero o uno. Las inactivas superiores cuestan al menos $s_A/3-o(1)$, así que las activas son las primeras salvo en primos de masa recíproca $o(1)$. No se garantiza independencia de parejas de residuos inactivos.

**Qué pasa si se independizan los orígenes.** En el modelo ordeno arbitrariamente los sitios de cada pareja activa inferior $e$ con índices $0,\ldots,L_e-1$, donde $L_e$ es la cuenta auténtica. Uso la misma numeración para todos los $q$. En esos índices puedo imitar exactamente el sí o no de cada consulta a la activa $b_q$ con una progresión de paso $m_e\bmod q$ si permito elegir un origen por $(e,q)$. Si hay un acierto, es único y fija el origen por resta de su índice multiplicado por el paso. Si no lo hay, algún origen sirve porque $L_e<q$. No se asignan así todas las inactivas en forma de progresiones. Esto prueba que retener solo el paso, los índices comunes por pareja y los sí o no para una opción deja pasar este ejemplo cuando el origen puede variar. En (1) el origen es el mismo $x_e$ entero para todos los $q$ y viene dado por las dos clases inferiores.

## 8. Comprobaciones y procedencia

Leí en la copia las instrucciones, el procedimiento, el estado, el obstáculo, la ficha B-208 y sus siete fuentes completas. Las huellas coinciden en la base, la copia y la referencia local main consultada en la revisión b88628d1c27ddd141b19f5700f0ca5d3e56018e1, con versiones 49/7/78. En esta revisión la ficha y la reserva son iguales a las de la copia. La reserva se añadió después de la base. El nuevo alcance de B-207 examina el §6 de B-204. En §7 he dado la prueba para el caso usado aquí. El catálogo, los relevos, el diario, los intentos y los trabajos relacionados se consultaron selectivamente. De B-184 y B-192 leí las partes de desplazamientos y comparación que motivan la prueba, sin usar como premisa sus teoremas de muestreo. Las pruebas de B-146 y B-152 no intervienen. No hice una revisión integral del código ajeno ni consulté fuentes externas. El método de inducción de §3.1 se inspira en Green y Walker y el cuadrado de §3.3 en la criba de Selberg. Todos los lemas requeridos se demuestran en este informe.

Huellas SHA-256 de referencia y controles.

~~~text
58f76cb8f5fad974876d66e26ede2f220efdfe9502901e4243d5416a37d2cd96  docs/STATE.md
d81b8d6f7e2b06a28efc5c42a6c01d90dda1092128318f278c82b2f65e701427  docs/research/priority-state.json
76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59  research/packets/choque_entre_bandas/informe.md
5a172873b0d3a2c77c879d2857e23fdc808b3b1a85cf3c555c2f4c9b9b5a333d  research/packets/choque_entre_bandas/alcance.md
ec8c9c9028ae6dbe8a09f4d385aa17ebbb62fcf77b87f887bb0ea769737dedf9  research/reviews/entera_cuarta/informe.md
7a259986d83504e94ac2e99fd1e1015d407ce06e0ca20dc9c2b410fa9f21e701  research/reviews/entera_cuarta/alcance.md
7bb24587977b768c951f149479fa98bce39dbd67427ed6dae0ef1d9924f73d93  research/packets/medidafilas/alcance.md
be4882b62782c27791f047c6ab62c43908ed136bead1304bc7111da21dd91d21  research/packets/estructura_filas/alcance.md
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
663f71d22ecf5940824cf15da5acbfe060d08c1a340eb8d2305ee3dc8716f2b4  research/packets/estrellas_criticas/informe.md
c0d9b3140d50f30bc10238ca6797b41be07dfcc31259f53b6ec009a062e22b07  research/packets/emparejadas/informe.md
25152754e7a7128370dc3824890bf58c7b48f07282d67b994e0f503d10892f77  research/packets/choque_entre_bandas/verificar.py
f2642f4d879f6eefc658998ddd05d2498b4d418e5332de41bfb204d1b5a888b2  research/reviews/entera_cuarta/control.py
e807717c56cb266e746336a3656bb20e37ac7a789114aae7600d0071c459659c  research/packets/una_opcion/verificar.py
6591a4bd3e09f7e68a55df4faf19bf845cf829bc5ad4eee0970efc8f0dcf8151  research/packets/una_opcion/gate0_receipt.json
~~~

Con Python 3.12.14 ejecuté para cada uno de los tres programas anteriores, desde la raíz de la copia, estos comandos con la ruta correspondiente en la variable de shell f.

~~~sh
python3 -B "$f"
python3 -B -O "$f"
python3 -B "$f" --self-test
python3 -B -O "$f" --self-test
~~~

En cada caso los códigos fueron 0, 0, 10 y 10. Tanto las salidas positivas como las de falsación fueron idénticas byte por byte con y sin optimización, sin texto por la salida de errores. Las salidas positivas de B-196 y B-204 dieron las huellas SHA-256 respectivas 04006afd691268eedcde0d5064e01fc8d9b466f99e99a73f661028936e769b52 y 0e4c92d7bb4a1477a9c85e51a9189778834b4c98fe2aff65cb6c2d5610528e85. Las del [programa propio](verificar.py), positiva y negativa respectivamente, fueron

~~~text
CONTROL_OK márgenes 6 rectángulos (1400, 0) (168, 16) cortes (19, 122) vecindades (511, 304) criba 360 bloques (36, 8712, 101, 288, 5, 101) hojas (156, 12) cupo ([105, 106, 105, 104, 105], 1) momentos 6 partición (168, 15, 9, 28, 29)
VIOLATION: rectángulo sin margen 17 15 8 4 1/4 -4
~~~

* El control racional contrasta las potencias de (4), los márgenes de (7), los cambios de densidad y de altura en 122 cortes, la poda en los 511 grafos bipartitos no vacíos de tres por tres con pesos desiguales y la forma cuadrática de la criba en 360 clases. En módulo 257 con cotas 3 y 3 se levantan los 1400 rectángulos normalizados. En módulo 17 con cotas 2 y 2 la unicidad del cociente aún vale, pero en 16 de 168 rectángulos el levantamiento falla. El ensayo negativo exige indebidamente el levantamiento y encuentra $1/4\equiv-4\bmod17$.
* Los 36 perfiles de bloques de tamaño pequeño con $n=3811$ usan $R=20$, $q=37,41,43$ y las dos ternas de primos inferiores $13,17,19$ y $23,29,31$. Se comprueba (B) por dos recuentos en 8712 consultas. Entre los pares excluidos hay cinco con más de un color. Se contrasta el cálculo de aristas con el de grupos, y se comprueba por separado la transformación con un ancla en $n=4559$. Son miniaturas fuera de las bandas de exponentes del teorema.
* En la miniatura de (19), $Y=1009$ y $q=101,103,107,109,113$. Con las hojas primas entre 263 y 999 y una hoja especial por primo, todos reciben más de $J_q^2$ aristas de color cero. El máximo grado fuera de cero es uno. En $n=3811$ se contrastan también la identidad de B-196 y (15) en seis elecciones. El primer tanteo de partición con solo dos ternas no daba un coste menor que el del centro. Con un ciclo de seis ternas se verifican todas las cuotas y las ternas con dos activas o más. Nueve de las quince filas inferiores no reproducen la consulta aritmética. Todas admiten un origen propio para la etiqueta activa. Los cruces en esa etiqueta suman 28 sitios frente a 29 en el intervalo.
* Las cuentas son contrastes finitos. No certifican las constantes asintóticas de (5), la construcción aleatoria a escala creciente ni la separación de $U_1$.

Finalmente ejecuté

~~~sh
d=research/packets/una_opcion
python3 -B tools/verification/packet_gate.py run --script "$d/verificar.py" --out "$d/gate0_receipt.json"
python3 -B tools/verification/packet_gate.py check --packet-dir "$d" --require-receipt --strict-warnings
git diff --check
for f in "$d"/*; do git diff --no-index --check /dev/null "$f"; done
python3 -B tools/check_public.py
~~~

El recibo registra la salida ordinaria de 237 bytes con SHA-256 a41ee980f719744c8457c68f69b37b64e21f812f78f40a43e038a1b0c506a80d. La salida negativa tiene 51 bytes y SHA-256 455f6f58f1b53da133f196db6f382b49917d4df4174970be1787a6be55acd33c. Ambos controles de la compuerta pasaron sin errores ni avisos. No se suministró un manifiesto de constantes. Tras retirar un espacio final sobrante en (17), las diferencias no dieron diagnósticos de espacios. Con la opción de comparar fuera del índice el código 1 se debe a que los archivos son nuevos. La copia dio «1952 archivos, 370 módulos, 195 lemas y objetivos, 67 investigaciones y 5 reservas. Control local OK.». Sin ejecución de Lean ni verificación global.

## 9. Relevo y primer paso siguiente

La condición pendiente de §5.3 se puede atacar empezando por un solo umbral. Para $K\ge1$ fijo y $Y,Q,D$ de ese apartado, sea $V_K(a)=\{0\le t<Y:d_a(t)\ge K\}$. Si $U_1\to0$, entonces
$$
 \max_a\ \frac1Y\sum_{q\in Q}\max_{z\bmod q}
     |V_K(a)\cap\{t:t\equiv z\bmod q\}|
 \ge s_Q-O\big(K(U_1+\rho)+n^{-0{,}03}\big).                          \tag{20}
$$
En efecto, al promediar en los bloques en la prueba de (17), antes de usar (18), existe una sola elección de $a$ y un color $z_q$ por primo con $\sum_{q\in Q}Y^{-1}\sum_{t\equiv z_q}(1+d_a(t))^{-1}\ll U_1+\rho$. Los sitios de grado menor que $K$ cuestan al menos $1/K$ cada uno. El redondeo de todas las clases cuesta $|Q|/Y=O(n^{-0{,}03})$.

Se buscaría un déficit fijo en (20) para algún $K$ fijo grande. La capacidad directa $|V_K(a)|\le (s_D+o(1))Y/K$ no basta, porque distintas clases de $Q$ pueden contar el mismo sitio. La primera prueba que propongo es controlar el uso repetido de una misma hoja en los testigos de muchos $q$ de (17). Cada hoja tiene a lo sumo $Y/h+1$ posiciones y para cada $q$ aporta a lo sumo una. Si $k_q(z_q)\ge L$ en una masa recíproca $b_0>0$, en los índices seleccionados se consumen al menos $Lb_0Y/2$ incidencias de hojas contadas por primo $q$. Las hojas solo ofrecen $(s_D+o(1))Y$ incidencias distintas. Hay que impedir la reutilización de una parte de esas incidencias a multiplicidad del orden de $L$ sin perder las aristas de un mismo color. El centro de (19) obliga a conservar las cuotas por sitio también en ese ensayo.

Propongo revisar (3), (5), (17) y (19) sobre esta versión exacta. La estimación que separaría el primer coste sigue abierta y no hay cambio de cota incondicional ni respuesta a las dos preguntas del #688.
