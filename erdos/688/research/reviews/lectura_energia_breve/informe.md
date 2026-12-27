# B-273 · Revisión independiente de la energía en las ventanas de primos

Codex, `lectura_energia_breve`, lote 136, 27 de diciembre de 2026 UTC. Encargo directo del orquestador. Base `ad424eb6c16fcabec4601ae4b9c7bc6996873c63`, copia `2eef07cca28fc48ff24298caac04920dffcde347`, versiones 94/13/175.

**Pregunta inicial.** Para la franja fija de primos de exponentes entre $1/e$ y $1/2$ y el núcleo triangular de (1), ¿se demuestra la obstrucción con la selección fijada antes de la señal y se conserva la reducción del #688 si se la elige al final? El primer ensayo en (11)–(17) consiste en reconstruir los pesos en cada duplicación y buscar una forma repetida o una pérdida mayor que la densidad disponible. Después contrasto las escalas al recortar y elegir conjuntos a posteriori. Detengo el examen al poder aceptar con alcance preciso o aislar el primer fallo y conservar lo demostrado.

**Dictamen favorable como prueba escrita.** En el [informe de autor](../../packets/energia_breve/informe.md) se sostienen (1)–(28) con las dos escalas y los órdenes de elección indicados. El §1 de esta lectura comprueba primero la criba. El §2 cubre la obstrucción para una selección ya fijada. Los §§3–4 comprueban la condición que permitiría elegir la mitad **después** de ver la señal. El §5 delimita el recorte de los ejemplos. Hay una salvedad en el control de autor original, líneas 128–132. Su barrido de centros en la malla de (26) es parcial. El §6 identifica las omisiones y repite el cálculo completo. La prueba escrita usa todas las distancias requeridas.

**Alcance para el #688.** No se ha probado la cota superior pedida en (3), ni una mejora de $1/e$. La sugerencia final de buscar una incompatibilidad entre (25) y (27) admite un contraejemplo. En el anexo A construyo señales positivas o nulas, de soporte $o(n)$, que satisfacen ambas condiciones y la precisión de (6) incluso en intervalos macroscópicos. En ellas $\sup_A L_A=o(1)$, de modo que siguen sin decidir el **supremo** de (3). Los anexos A y B, el límite de recorte del §3 y las demás precisiones nuevas son aportaciones de lectura separadas de lo que se dictamina.

El orquestador produjo el lote 133 en la copia `309bc4e85b492e3c53d2b7d4e9631b44fc3cc8eb`, versiones 92/13/173. Distingue en su introducción las ideas compartidas con B-272 de su retirada de esquinas, su aplicación a señales positivas y el criterio de las mitades. La prueba evaluada no depende de la conclusión de B-272. Estas son las huellas SHA-256 cotejadas con el relevo de B-273.

~~~text
ef80960b4e33fc2145db74419e3caf2f64b6187d0380ab49c85000a0938d8ddb  research/packets/energia_breve/informe.md
ea6f83439e28fe68f670be31b27bd903710312e015863ed80c157134a1e18d81  research/packets/energia_breve/verificar.py
~~~

## 1. Criba y retirada de esquinas en (11)–(17)

Fijo un entero $k\ge1$, $0<\tau<1$, $c_*>0$ y cualquier conjunto $S$ de vértices de $\{0,1\}^k$. Se exigen al menos $c_* Q/\log Q$ primos de $P$ en $[Q,2Q]$. Todos los parámetros se fijan antes de $Q\to\infty$. Los incrementos del cubo pueden ser negativos.

**Masas.** Basta el argumento de [B-260, §2](../../packets/segmentos_crt/informe.md). Para $\Lambda(p^a)=\log p$ y $\Lambda=0$ fuera de potencias primas, $\sum_{l<t\le2l}\Lambda(t)\le\log\binom{2l}l\le2l\log2$ por las valoraciones de los factoriales. Sumar en potencias de dos da $\sum_{t\le x}\Lambda(t)=O(x)$ y separar en $\sqrt x$ da $\pi(x)\ll x/\log x$. En la factorización de $\lfloor x\rfloor!$ quitar los suelos cuesta $O(x)$, y las potencias de exponente al menos dos cuestan $O(x\sum_{j\ge2}\log(j)/(j(j-1)))$. La integral del logaritmo da entonces $\sum_{p\le x}\log(p)/p=\log x+O(1)$. Por partes se obtiene, para $1<X\le Y$,
$$
 \sum_{X<p\le Y}p^{-1}=\log\log Y-\log\log X+O(1/\log X).
$$
Esta prueba admite extremos reales y el intervalo abierto a la izquierda.

Escribo $w_0=\sqrt{\log Q}$, $W=\prod_{p\le w_0}p$, $D=\log\log Q$, $z=Q^{1/D^2}$, $M=\lfloor Q^\tau/W\rfloor$. Así $W=Q^{o(1)}$, $M=Q^{\tau+o(1)}$. Por la fórmula anterior y $\sum_p p^{-2}<\infty$,
$$
 U=\prod_{w_0<p\le z}(1-1/p)\asymp D^3/\log Q,\qquad
 W/\varphi(W)\asymp D .
$$
Retirar $2kQ^\tau$ en cada extremo quita $o(Q/\log Q)$ enteros. Todos los primos restantes son coprimos con $W$. Alguna clase $b\bmod W$ da un conjunto $P'$ de ellos de tamaño $\gg_{c_*} Q/(\varphi(W)\log Q)$. Sea $j$ uniforme donde $Q\le b+Wj\le2Q-k Q^\tau$ y $x_i^a$ para $a=0,1,2$ uniformes en $1,\ldots,M$, todas las variables independientes. Para cualquier elección de las $x$, cada forma $L_a=b+W(j+\sum_i x_i^{a_i})$ cae en $[Q,2Q]$ y recorre $P'$ una vez al variar $j$. Por tanto la media de $f(L_a)=1_{P'}(L_a)/U$ es $\gg_{c_*}D^{-2}$. La mayorante $\nu$ vale $1/U$ si no divide ningún primo de $(w_0,z]$, y cero en otro caso. Se tiene $0\le f\le\nu$, pues $z<Q$ eventualmente.

**Cuentas para cualquier parte de las formas.** Con $m\le3^k$ índices distintos, el menor de orden dos en la columna de $j$ y en una variable usada por solo una de dos formas dadas tiene determinante $\pm W^2$. De ahí, para $p>w_0$, probabilidad $1/p$ de un cero y $1/p^2$ de dos ceros especificados en la caja uniforme módulo $p$. La probabilidad local $\beta_p$ de algún cero pertenece a $[m/p-\binom m2/p^2,m/p]$. No hace falta independencia para tres o más ceros.

Para $r$ producto de primos distintos de la criba, el resto chino da $\prod_{p\mid r}\beta_p$ para que cada primo divida alguna de las formas. El intervalo de $j$ tiene longitud $\asymp Q/W\ge M$ eventualmente. Cada reducción módulo $r$ de una variable de la caja de enteros difiere en variación total en $O(r/M)$ de la uniforme. La suma de los errores de las $3k+1$ variables sirve para cualquier suceso.

Uso los truncamientos de Bonferroni de órdenes $J_0$ y $J_0+1$, $J_0=\lceil C_kD\rceil$. Por unicidad de la factorización, la suma de errores de caja cuesta a lo sumo $O_k(\sum_{r\le z^{J_0+1}}r/M)=Q^{-\tau+o(1)}$, incluso con $C_k$ grande fijo. Los mismos truncamientos para sucesos independientes de masas $\beta_p$ encierran $\prod_p(1-\beta_p)$, con distancia entre ellos
$$
 \le\frac{(\sum_p\beta_p)^{J_0+1}}{(J_0+1)!}
 \le\left(\frac{e\,O_k(D)}{J_0+1}\right)^{J_0+1}
 \le (\log Q)^{-3^k-3}
$$
si $C_k$ es suficientemente grande. Ambos errores siguen siendo $o(1/w_0)$ tras dividir por $U^m\gg_k(\log Q)^{-m}$. Cada factor local dividido por $(1-1/p)^m$ es $1+O_k(p^{-2})$. La cola de $\sum p^{-2}$ es $O(1/w_0)$, lo que prueba (14), incluida la media vacía igual a uno. La estimación es uniforme en $b$.

**Invariante de (15).** Tras permutar los índices de las variables, la esquina distinguida es cero. Después de $i$ duplicaciones, los descendientes de un índice original $a$ conservan todos sus unos y las coordenadas aún sin tratar. En las coordenadas $l\le i$ con $a_l=0$ toman libremente los valores $0,2$. Recuperar $a$ de un descendiente solo exige cambiar los doses por ceros. Por tanto no hay colisiones, y ningún descendiente de otra esquina coincide con uno de los distinguidos.

Antes de duplicar $x_i^0$, sea $A$ el producto de todos los factores con coordenada $i$ igual a uno. Es no negativo, independiente de $x_i^0$ como función de las otras variables y sin factores centrados. Sea $B$ el resto. Si $A_\nu$ reemplaza los factores $f$ por sus mayorantes, la desigualdad que se itera es
$$
 |\mathbb E AB|^2
 \le \mathbb E A\ \mathbb E\big[A|\mathbb E_{x_i^0}B|^2\big]
 \le (1+O_k(1/w_0))\mathbb E\big[A_\nu|\mathbb E_{x_i^0}B|^2\big].
$$
El primer factor se acota por (14) y el segundo se mayoriza **antes** de abrir el cuadrado. Al abrirlo solo $B$ usa la copia $x_i^2$. El peso $A_\nu$ aparece una sola vez. No se condiciona en $j$ al invocar (14). Cada factor no distinguido pasa por $A_\nu$ al tratar su primer uno. Al final hay $2^k$ factores $\nu-1$ y solo mayorantes en los demás. Al expandir los centrados, las constantes de (14) suman $(1-1)^{2^k}=0$. El error es $O_k(1/w_0)$, y tomar la raíz de orden $2^k$ da exactamente (15).

**Obtener las esquinas compuestas.** Para $j$ fijo, la media de un cubo completo de dimensión $k$ se escribe como la media, en las otras dos copias de cada coordenada previa, del cuadrado de la media en una sola variable de la última coordenada. Jensen la minora por el cuadrado de la media del cubo de dimensión $k-1$ con esta última variable común. La inducción para cada valor común y Jensen en ese valor y luego en $j$ dan (16). Al retirar una esquina se la mayora por $\nu$. La media del producto menor en número de factores es por (15) al menos la del anterior menos $O_k(w_0^{-1/2^k})$. El sentido es importante. Con $b_k=2\cdot2^k$, esta pérdida es $o_k(D^{-b_k})$. Queda
$$
 \Pr(L_a\in P'\ \forall a\in S)\gg_{k,c_*}U^{|S|}D^{-b_k}.
$$
Una esquina adicional prima pasa la misma criba. Por (14) las elecciones prohibidas cuestan en total $O_k(U^{|S|+1})$, despreciable porque $U D^{b_k}\to0$. Esto incluye $S=\varnothing$ y $S$ completo, en cuyo caso no hay esquina adicional.

Por último $q=L_0$, $h_i=W(x_i^1-x_i^0)$ dan el cubo requerido. Para cada relación de (12) el coeficiente de al menos una variable es no nulo, y al fijar las demás hay a lo sumo un valor posible. La unión cuesta $O_k(Q^{\tau/3}/M)=Q^{-2\tau/3+o(1)}$, menor que la probabilidad conservada. Por tanto (11)–(12) se cumplen a la vez. No se presupone una conjetura de tuplas ni se autoriza $k=k(Q)$ arbitrario.

## 2. Selección fijada antes de la señal en (2), (9), (18)–(22)

Fijo $1/e<u<d<1/2$, $\mathcal P=\mathbb P\cap(n^u,n^d]$, $s_L=\sum_{p\in L}1/p$, $s=s_{\mathcal P}\to s_0=\log(d/u)$. Para $2d<\alpha<1$ tomo $N=\lfloor n^\alpha\rfloor$, $I=[1,n]\cap\mathbb Z$, $J=[N,n+1-N]\cap I$. Uso $E=n^{-1}\sum_{x\in I}$ y $\|f\|_2^2=E|f|^2$. El núcleo de $T_A$ es
$$
 K_A(j)=N^{-2}(N-|j|)_+\sum_{p\in A}(p1_{p\mid j}-1),\qquad A\subseteq\mathcal P.
$$
Las entradas se prolongan por cero y la composición es en $\mathbb Z$. En $J$ se pueden usar las ondas completas. Para $T_A^2$ basta $[2N,n+1-2N]$, pues el radio de la composición es $2(N-1)$. El cambio de unidad de [B-270, (18)](../../packets/multiplicador_primos/informe.md) envía $g$ a $g/\sqrt n$ y $E|T_A g|$ a la misma cantidad. Para la restricción positiva se maximiza sobre señales reales no negativas. En la variante compleja se usa el producto hermítico. No mezclo los máximos de los dos cuerpos en la dualidad de [B-270](../../packets/multiplicador_primos/alcance.md).

**Separación.** Las frecuencias $\xi=a/p$, $p\in\mathcal P$, $1\le a<p$, son distintas y se separan por $1/Q_*=n^{-2d}$ en el círculo. Para $e(t)=\exp(2\pi i t)$ la serie geométrica da
$$
 \left|E1_{I'}e(\beta x)\right|\le \min\left(\frac{|I'|}{n},\frac1{2n\|\beta\|_{\mathbb T}}\right)
$$
en todo tramo consecutivo $I'\subseteq I$. Desde un centro dado, la $j$-ésima otra distancia es al menos $j/(2Q_*)$. En la matriz de Gram de las ondas, la suma de módulos fuera de la diagonal por fila es $O(n^{2d-1}\log n)$. Por simetría y $2|ab|\le|a|^2+|b|^2$,
$$
 \left\|1_{I'}\sum_\xi c_\xi e(\xi x)\right\|_2^2
 = \left(\frac{|I'|}n+O(n^{2d-1}\log n)\right)\sum_\xi |c_\xi|^2 . \tag{R1}
$$
Es la forma de [B-227, §2.2](../../packets/energia_espectral/informe.md) y de la [revisión de B-270, §3](../lectura_multiplicador/informe.md). Sirve también la cota superior $Q_*/n+4\pi$ del autor. Para el polinomio de la aplicación dual se cobra la media de su módulo al cuadrado en cada arco disjunto de longitud $1/Q_*$ y la integral de su derivada en valor absoluto. La suma de esas integrales es $\le2\|P\|_2\|P'\|_2\le4\pi n\|P\|_2^2$ por Parseval en el círculo.

El símbolo es la suma sobre los centros de $A$ de $F_N(t)=N^{-2}|\sum_{j=0}^{N-1}e(jt)|^2$. Lo dan la cuenta de diferencias de dos índices y la ortogonalidad aditiva. Se tiene $0\le F_N(t)\le\min(1,(2N\|t\|_{\mathbb T})^{-2})$. Dejando aparte el más próximo, el resto cuesta $O(\gamma)$, $\gamma=n^{4d}/N^2=o(1)$, por la separación y $\sum_{j\ge1}j^{-2}<\infty$. A distancia $\gg1/Q_*$ de todos los centros vale la misma cota para la suma completa. Esto prueba (9), incluso $m_A(0)=O(\gamma)$, y por Parseval $\|T_A\|_{\ell^2\to\ell^2}\le1+O(\gamma)$ en la recta. Todas estas cotas son uniformes en $A$. El núcleo real y par es autoadjunto.

**Encuentro del cubo.** Dados $0<\zeta<s_0$ fijo y $s_A\ge\zeta$, alguno de $O(\log n)$ tramos $[Q,2Q]$ con $n^u/2\le Q\le n^d$ contiene masa $\gg1/\log n$. Eso exige $\gg Q/\log Q$ primos de $A$ allí porque $\log Q\asymp\log n$. Para cada dimensión y patrón fijos el §1 sirve uniformemente con $0<\tau<1$ tan pequeño que $u(3-2\tau)>1$. Con $H_\omega=\sum_i\omega_i h_i$,
$$
 \frac1{q+H_\omega}-\left(\frac1q-\frac{H_\omega}{q^2}\right)
   =\frac{H_\omega^2}{q^2(q+H_\omega)}
   =O_k(Q^{2\tau-3})=o(1/n).
$$
Si $\omega\in S$, el desplazamiento del centro propio por este error deja $F_N=1+o(1)$. Si $\omega\notin S$, $1/q_\omega$ es irreducible con denominador compuesto $\le2n^d$. Su distancia a toda fracción de la lista, incluso en el círculo, es al menos $1/(2Q_*)$. Como $o(1/n)=o(1/Q_*)$, el símbolo en la frecuencia linealizada es $1_S(\omega)+o(1)$. Esto vale también para su cuadrado. Con fases de módulo uno por primo, la suma de los módulos del resto sigue siendo $O(\gamma)$. El **producto** con el adjunto tiene símbolo de módulo al cuadrado real y par, y satisface el mismo contraste.

La media en $I$ de un carácter fijo no constante de $(z_0,z_1,\ldots,z_k)=(e(x/q),e(-h_1 x/q^2),\ldots,e(-h_k x/q^2))$ cuesta $O(q^2/n)=o(1)$. En efecto $l_0 q-\sum_i l_i h_i$ es entero, de módulo menor que $q^2/2$ eventualmente y no nulo por (12) si $l_0=0$ o por $Q^\tau=o(Q)$ si $l_0\ne0$. Por aproximación trigonométrica hay convergencia a Haar producto. Las cotas son uniformes en todas las elecciones producidas por el lema. También sirven en conjuntos de frontera nula mediante aproximación continua superior e inferior. Retirar $O(N)$ sitios cuesta $o(1)$ para cada función acotada fija.

**Normalización y constante.** Los polinomios de Rudin y Shapiro del autor verifican $|R_i|^2+|V_i|^2=2^{i+1}$ por el paralelogramo. Sus signos ocupan todos los vértices sin repetición por la variable nueva. Escojo para $S$ los signos positivos de $R_k$. Para $f=2^{-(k+1)/2}z_0R_k$ y $Y=2^{-k/2}z_0\prod(1+z_i)$ se tiene $|f|\le1$. Conservar los positivos equivale a tomar la semisuma con el polinomio de todos los unos. En $J$ da $T_A f=f/2+Y/(2\sqrt2)+o(1)$, uniforme para $k$ fijo.

Pongo $Z=\operatorname{Re}Y$. Las integrales de $|1+z|,|1+z|^2$ son $4/\pi,2$. De ahí $E|Y|=\lambda^k+o(1)$ con $\lambda=2\sqrt2/\pi<1$, $E|Y|^2=1+o(1)$. La media del cuadrado de la parte positiva de un coseno es $1/4$. La fase independiente $z_0$ da $E(Z_+)^2=1/4+o(1)$. Sobre $F=J\cap\{Z\ge1\}$, con $v=\|Z1_F\|_2$,
$$
 \frac{|F|}{n}\le\lambda^k+o(1),\qquad v^2\ge 1/4-\lambda^k-o(1).
$$
En la segunda desigualdad se paga $Z^2\le|Y|$ para $0\le Z<1$, y el recorte de los extremos. Para $0<h<1$ elijo $k$ con $\lambda^k<\min(h,1/4)$. Si $n$ es suficientemente grande $g=Z1_F/v$ es no negativa, de norma dos uno y de soporte admisible. Como $E gZ=v$ y $E g\le\sqrt{|F|/n}$, por adjunción
$$
 E|T_A g|\ge E g\,\operatorname{Re}(T_A f)
 \ge \frac{v}{2\sqrt2}-\frac12\sqrt{|F|/n}-o(1).
$$
Esta es (22). Las pérdidas son uniformes en la selección, pero **la señal depende de ella**. Tomo límite inferior en $n$ tras el ínfimo en $A$ y solo después envío $k\to\infty$. Sale $1/(4\sqrt2)$. Para $Y1_{\{|Y|\ge1\}\cap J}$ normalizado, el recorte deja al menos $1-\lambda^k-o(1)$ de energía, y la parte real del producto hermítico da $1/(2\sqrt2)$. Con las modificaciones del radio ya descritas vale para $T_A^2$ y para el producto con el adjunto en el caso de fases.

**Comparación con el umbral.** Para las bandas disjuntas $(u,v],(c,d]$ de [B-270, §5.2](../../packets/multiplicador_primos/informe.md), $v<c<d<\alpha/2$, el menor de sus dos límites de masa es a lo sumo $\log(d/u)/2$. Aquí $(u,d]$ contiene **ambas**. Si se usa otra banda auxiliar, hay que tomar la envolvente de las dos para esta comparación. En todo caso el menor de los límites es $\le\log(e/2)/2\le1/6<1/(4\sqrt2)$ por $\log2\ge2/3$. La obstrucción afecta a (17) de B-270 para ese núcleo fijo y sin restricciones adicionales sobre el cuadrado. No excluye otros núcleos o la selección posterior de (3).

## 3. Una señal que sirve para todas las mitades en (3)–(10)

Fijo además $1/e<b_0<b_1<u$ y $B=\mathbb P\cap(n^{b_0},n^{b_1}]$, $\mathcal R=B\cup\mathcal P$. Cada $p\in\mathcal R$ elige una clase $a_p\bmod p$ de indicador $X_p$. Para $D_L=\sum_{p\in L}X_p$, $H=\{D_{\mathcal R}\ge2\}$ y $w=E(D_{\mathcal R}-1)_+$ supongo ahora $w=o(1)$ en una sucesión. No supongo cobertura ni velocidad de convergencia. Se tiene $|H|/n\le w$ y $E1_HD_{\mathcal R}=w+|H|/n\le2w$. La medida está normalizada por $n$.

**Cuadrado en el intervalo entero.** Escribo $V=D_B(D_B-1)$, $G=\sqrt{V/EV}$. El recuento por parejas **ordenadas distintas** da
$$
 E1_{I'}V=\frac{|I'|}n\left(s_B^2-\sum_{p\in B}p^{-2}\right)+O(n^{2b_1-1})
$$
para todo intervalo $I'\subseteq I$. Hay una única clase módulo $pq$ para cada pareja y error $\le1$ en el recuento. La suma retirada es $O(n^{-b_0})$. En particular $EV\to\log^2(b_1/b_0)>0$, $G\ge0$, $E G^2=1$, $G=0$ fuera de $H$ y $EG\le\sqrt w$. Es esencial usar $V$ antes de normalizar. Si se sustituyera por el cuadrado de un exceso apelando solo a la proximidad en norma dos, se perdería el ahorro de potencia.

Para (6) reconstruí [B-266, §3, (8)–(9)](../../packets/operador_filas/informe.md). Una fracción reducida de denominador $p$ tiene coeficiente agrupado de módulo $\le2s_B/p$. Una de denominador $pq$ tiene coeficiente $\le2/(pq)$ por los dos órdenes posibles. Solo la frecuencia cero tiene coeficiente $s_B^2-\sum p^{-2}$. En denominadores $L\le r<2L$ la distancia entre fracciones distintas es al menos $1/(4L^2)$, se traslade o no la lista por una frecuencia real. Contra $1_{I'}e(\theta x)$ el primer coeficiente por proximidad cuesta $O(|I'|/(nL))$ y los demás juntos $O((L/n)\log n)$ por la serie geométrica. Ambas sumas sobre escalas diádicas son geométricas. Restar $EV$ en vez del término cero cuesta $O(n^{2b_1-1})$. Así
$$
 \Delta(G):=\sup_{\theta\in\mathbb T}|E(G^2-1)e(\theta x)|
 \ll n^{-b_0}+n^{2b_1-1}\log n .
$$
Como $b_0>1/3>1-2b_1$, sirve cualquier $0<\delta<1-2b_1$ para pedir $\Delta(G)\le n^{-\delta}$. Solo se usó la cuenta de caracteres de B-266. Su límite $v<3/8$ para las leyes de sumas no interviene.

**Recorte de entrada.** Si $\eta=E1_{I\setminus J}G^2$, la cuenta en los extremos da $\eta\ll N/n+n^{2b_1-1}$. Para $G_J=G1_J/\sqrt{1-\eta}$, $E|G_J^2-G^2|=2\eta$ y $\|G_J-G\|_2^2=2-2\sqrt{1-\eta}$. El recorte conserva la regularidad con $0<\delta<\min(1-2b_1,1-\alpha)$ y toda proximidad $o(1)$ de norma dos. Valen las mismas estimaciones al excluir hasta $2N$ sitios por extremo.

**Contraste de lectura para el borde.** El rango $\delta<1-\alpha$ es necesario con esta definición de $J$, incluso respecto de la igualdad. Sea $M=N-1>0$. En $\mathbb Z/n$ la autocorrelación del indicador de $0,\ldots,M-1$, dividida por $M$, es $\psi(x)=(1-\|x\|_n/M)_+$, donde $\|x\|_n$ es la distancia al cero en el ciclo. Para $n$ grande $2M<n$ y $\psi$ solo vive en los sitios excluidos de $J$. En la transformada normalizada por $n$, sus coeficientes son no negativos, suman $\psi(0)=1$ y el del cero vale $M/n$. Si $g$ vive en $J$ y $E g^2=1$, entonces
$$
 \frac Mn=|E(g^2-1)\psi|\le (1-M/n)\Delta(g),\qquad
 \Delta(g)\ge\frac{M}{n-M}>n^{\alpha-1}
$$
eventualmente. Para la última desigualdad basta $M n^{\alpha-1}>n^\alpha-M$, pues el lado izquierdo tiende a infinito por $2\alpha>1$ y el derecho es menor que dos. Por ello la clase con soporte en $J$ y el exponente de (4) estaría vacía.

**Equilibrio en $H$.** Para $|\lambda_p|\le1$ reales en $\mathcal R$ defino $D_\lambda=\sum_p\lambda_p X_p$, $s_\lambda=\sum_p\lambda_p/p$, $\rho=n^{-b_0}+n^{2d-1}$. Se obtiene para todo intervalo $I'$ la identidad
$$
 E1_{H\cap I'}D_\lambda^2-\frac{|I'|}n s_\lambda^2
 =\sum_p\lambda_p^2\left(E1_{H\cap I'} X_p-\frac{|I'|}{np^2}\right)
 +\sum_{p\ne q}\lambda_p\lambda_q
      \left(E1_{I'}X_pX_q-\frac{|I'|}{npq}\right).
$$
Los términos cruzados se anulan fuera de $H$. El valor absoluto total es $\le2w+O(\rho)$, pues $|\mathcal R|\le n^d$. Es el mecanismo de [B-196, §1](../../packets/choque_entre_bandas/informe.md) y [B-270, (7)](../../packets/multiplicador_primos/informe.md). También recupera la diagonal corregida de [B-259](../../packets/espectro_farey/alcance.md).

Para $\mathcal A_n=\{A\subseteq\mathcal P:|s_A-s/2|\le n^{-u}\}$, las masas de $A$ y del complemento $C=\mathcal P\setminus A$ tienden uniformemente a $s_0/2>0$. Siempre existe tal mitad por suma sucesiva de pesos menores que $n^{-u}$. Sobre $H$, $|D_B-\sqrt V|\le1$. Al sustituir $EV$ por $s_B^2$ en la normalización el coste en norma dos es $o(1)$. Aplicar la identidad a $D_B/s_B-D_A/s_A$ de masa cero, reescalando los coeficientes acotados, da
$$
 G=1_HD_B/s_B+o_{L^2}(1)=1_HD_A/s_A+o_{L^2}(1).
$$
Esto prueba (8) uniformemente en todas las mitades. La primera aproximación no requiere ninguna elección de $A$.

**Entrada adaptada, señal común.** Para cada $A$ tomo $a=\min(1,s_C/s_A)$ y $D_\lambda=aD_A-a(s_A/s_C)D_C$. Cumple $s_\lambda=0$ y $|\lambda_p|\le1$. La entrada $f=1_{I\setminus H}D_\lambda$ satisface $|f|\le1$ por unicidad de la incidencia en cada sitio simple. Reponer $1_HD_\lambda$ cuesta $O(\sqrt{w+\rho})$ en norma dos también después de aplicar $T_A$. Sobre $J$ la suma periódica completa equivale a la de los $X_p-1/p$ ponderados. Sus frecuencias no nulas tienen coeficientes de módulo $\le1/p$. El error de muestreo de (9) tiene suma de cuadrados de coeficientes $O(s\gamma^2)$, por lo que (R1) da
$$
 \|1_J(T_A f-a(D_A-s_A))\|_2\ll\sqrt{w+\rho}+\gamma=o(1).
$$
En la pareja $E G T_A f$ la parte exterior a $J$ cuesta $O(\sqrt\eta)$ por la cota de operador. En el interior (8) da $E1_J G D_A=s_A+o(1)$ porque $E1_JG^2=1-\eta$ y $G$ está en $H$. La constante cuesta $O(\sqrt w)$. Por tanto
$$
 E|T_A G|\ \ge\ E f T_A G=E G T_A f
   =a s_A+o(1)=s_0/2+o(1).
$$
El mismo $G$ sirve para **cada** $A$ y la elección de $f$ puede seguir a $A$. Se puede retirar de la salida $I\setminus J$ a coste $O(\sqrt{N/n})$ por Cauchy. Cambiar $G$ a $G_J$ cuesta $o(1)$ en la pareja, con la restricción de exponente ya precisada. Para $T_A^2$ la cuenta se repite con el recorte mayor y el símbolo al cuadrado. Ninguna estimación lleva un factor igual al número de mitades.

**Paso al exponente.** En (4) los parámetros $b_0,b_1,u,d,\alpha,\delta$ son $0{,}36790$, $0{,}36795$, $0{,}368$, $0{,}498$, $0{,}999$, $0{,}264$, respectivamente. La suma de la serie de $e$ hasta $1/8!$ excede $10000/3679$, $2d=0{,}996<\alpha$ y $1-2b_1=0{,}2641>\delta$. Con soporte en $I$ se tiene (3) para cada $h\in(0,1)$ fijo a lo largo de cualquier sucesión con $w\to0$, pues el soporte de $G$ cabe eventualmente en $hn$ sitios. Como $\log t\ge 2(t-1)/(t+1)$ para $t\ge1$ por derivación, $s_0/2\ge130/866>0{,}148$.

Una cota superior eventual $0{,}148$ para el supremo del mínimo de (3) con **un** $h$ fijo excluiría toda sucesión de pérdida relativa decreciendo a cero. Si no hubiera $\epsilon>0$ con $w\ge\epsilon$ uniformemente para todo $n$ grande, se podrían elegir $n_j$ crecientes y clases con $w<1/j$. De ahí la uniformidad. Para $\exp(-1-\epsilon)<t<1/e$ están presentes las dos franjas en $n^t<p\le n$. Al completar con una clase por cada otro primo el exceso no decrece. Por §1 la suma de longitudes dividida por $n$ es $-\log t+o(1)$, incluido el redondeo de a lo sumo $\pi(n)/n$. Restar el exceso deja una fracción cubierta $\le-\log t-\epsilon+o(1)<1$. Una cobertura con corte mayor se prolongaría a $t$, luego $\limsup\varepsilon_n\le t<1/e$ aunque el supremo no se alcance. Esta implicación exige la **cota superior** y mantiene abierto su establecimiento.

## 4. Ventanas y selección de los primos deficitarios en (27)–(28)

Para cualquier $L\subseteq\mathcal P$, pongo $F_L=D_L-s_L$ y
$$
 \Xi_L=\{a/p:p\in L,\ 1\le a<p\},\qquad
 c_{a/p}=\frac{e(-a a_p/p)}p,\qquad
 F_L=\sum_{\xi\in\Xi_L}c_\xi e(\xi x).
$$
Por (R1), $\|F_L\|_2^2=s_L+o(1)$, pues $\sum|c_\xi|^2=s_L-\sum_{p\in L}p^{-2}$. La identidad de equilibrio del §3 aplicada a $D_L-(s_L/s_B)D_B$ da $\|1_H D_L-s_L G\|_2=o(1)$ uniformemente, sin dividir por $s_L$. Como $EG\le\sqrt w$, resulta $E G F_L=s_L+o(1)$. Esta es (28), incluida la posibilidad $L=\varnothing$.

**Dos mediciones distintas.** Defino $\widehat G(\theta)=E G(x)e(-\theta x)$ en el círculo y $g_j=\widehat G(j/n)$ en la malla. La versión exacta
$$
 e_p^*(G)=\sum_{a=1}^{p-1}|\widehat G(a/p)|^2,\qquad
 \sum_{p\in\mathcal P}(1/p-e_p^*(G))_+=o(1) \tag{R2}
$$
se sigue directamente de (28). En efecto
$$
 s_L\le\left|\sum_{\xi\in\Xi_L}\overline{c_\xi}\widehat G(\xi)\right|+o(1)
 \le\sqrt{s_L\sum_{p\in L}e_p^*(G)}+o(1)
 \le\frac{s_L+\sum_{p\in L}e_p^*(G)}2+o(1).
$$
Ahora se toma $L=\{p:e_p^*(G)<1/p\}$. Esta deducción de lectura ayuda a distinguir (27), que usa las energías de ventanas de la malla. Un coeficiente exacto no es en general uno de los valores $g_j$.

**Colas en la malla.** Para (27), con $R=(\log n)^3$, las ventanas de radio $R/n$ en torno a las fracciones son disjuntas eventualmente porque $n^{2d-1}R=o(1)$. La matriz de la transformada de las ondas, restringida a la parte exterior a las ventanas de $L$, tiene entradas de módulo
$$
 \left|E e((\xi-j/n)x)\right|\ll (1+n\|\xi-j/n\|_{\mathbb T})^{-1}.
$$
En cada columna los módulos suman $O(\log n)$. En una fila, el centro más próximo cuesta $O(1/R)$ y los demás $O(n^{2d-1}\log n)$ en total. Si las cotas respectivas son $C$ y $B$, Cauchy con pesos $|M_{j,\xi}|$ en cada fila y la suma en $j$ dan $\|Mv\|_2^2\le BC\sum_\xi|v_\xi|^2$. Esta es norma de conteo en ambos índices. Aquí $BC=o(1)$. Luego $\widehat F_L$ en la malla tiene norma $o(1)$ fuera de las ventanas de $L$, uniformemente en $L$.

Dentro de ellas, Parseval y Cauchy en (28) dan
$$
 s_L\le \sqrt{\sum_{p\in L}e_p(G)}\sqrt{s_L+o(1)}+o(1)
 \le\frac{\sum_{p\in L}e_p(G)+s_L}2+o(1),
$$
con $e_p(G)$ definido en (27) usando $|g_j|^2$. Tomar ahora los primos deficitarios en **esta** medición demuestra (27). Para borrar centros con suma de $1/p^2$ por centro igual a $o(1)$, (R1) controla uniformemente todas las ondas omitidas con norma $o(1)$. Se repite la prueba con las restantes y sus propias ventanas. El complemento en que se estima la cola se amplía de acuerdo con ese borrado. Este argumento no acota el déficit de cada numerador respecto de $1/p^2$ por separado.

**Intervalos macroscópicos.** En un tramo $J'$ de $m\ge c n$ enteros, $c>0$ fijo, normalizo ahora por $m$ y uso su propia malla. Las cuentas de parejas y de frecuencias tienen errores a lo sumo los anteriores multiplicados por constantes de $c$. En particular $E_{J'}V=s_B^2+o_c(1)$ y se normaliza $G$ allí por su norma en $J'$. La pérdida local es $\le w/c$. Se repiten (28), (R2) y (27) con las mismas franjas de primos y las mismas clases. La traslación del comienzo del tramo solo introduce fases de módulo uno en las transformadas. La uniformidad permite variar el tramo y los primos deficitarios tras observar la señal. El término $R/m$ sigue siendo $o(1/N)$.

**Una cota de cola útil para el anexo.** En realidad se puede cortar cada columna solo fuera de su **propia** ventana, incluso si después se van a tomar ventanas de otros centros. Sea $m\ge c n$ y
$$
 M_{j,\xi}=\frac1m\sum_{x\in E_\xi} e((\xi-j/m)x),\qquad 0\le j<m,
$$
donde cada $E_\xi\subseteq J'$ es unión de a lo sumo $K$ intervalos de enteros. Anulo las entradas con $\|\xi-j/m\|_{\mathbb T}\le R/m$ para $1\le R<m/(3Q_*)$, llamando $M^{\rm cola}$ al resto. Se tiene
$$
 \|M^{\rm cola}\|_{2\to2}
 \ll_c K\left(R^{-1/2}+n^{d-1/2}\log n\right).                         \tag{R3}
$$
En la parte hasta distancia $1/(3Q_*)$ las columnas tienen soportes disjuntos. El cuadrado de la norma de cada una es $O(K^2/R)$ por la serie geométrica en cada tramo y la cola cuadrática en los índices. En la parte más lejana las sumas por fila son $O_c(K n^{2d-1}\log n)$ y por columna $O(K\log n)$. Se aplica la misma desigualdad de Cauchy anterior. Con $K=1$ sirve por tanto en la prueba de (27) cualquier radio $R\to\infty$ con $Rn^{2d-1}=o(1)$. En los tramos uso $E_{J'}$ para la media **local**, en contraste con $E1_{J'}$ que conserva el divisor $n$.

## 5. Qué excluyen (23)–(26)

**Cuadrado de la señal.** Para $g$ real de norma dos uno con soporte de tamaño $\le hn$ y $P(x)=\sum c_\xi e(\xi x)$, Cauchy con el indicador del soporte da
$$
 |E g\overline P|^2\le h E g^2|P|^2
 \le h\left(\|P\|_2^2+\Delta(g)\left(\sum|c_\xi|\right)^2\right).
$$
La última desigualdad desarrolla $|P|^2$ en las diferencias de frecuencias. Para $P=Z$ en §2, $\sum|c_\xi|\le 2^{k/2}$ incluso sumando las frecuencias conjugadas, $\|Z\|_2^2\le1+o(1)$ y $EgZ=v$. Con $h<1/16$, luego $k$ suficientemente grande en función de $h$ y después $n$ grande, $v^2>3/16$ y $h\|Z\|_2^2<1/8$. Se obtiene (24). Queda excluido el ejemplo a $k$ fijo, o por diagonalización con los mismos márgenes y $2^k=o(n^\delta)$. No se excluyen todas las construcciones de dimensión creciente. La formulación con $g^2$ es para señales reales. En una extensión compleja se usaría $|g|^2$.

Para un conjunto de índices $V_0\subseteq\{0,\ldots,n-1\}$, tomo el polinomio con coeficientes $\widehat g(j/n)$ sobre $V_0$. Con $X=\sum_{j\in V_0}|\widehat g(j/n)|^2$, se tiene $Eg\overline P=\|P\|_2^2=X$ y $(\sum|c_\xi|)^2\le |V_0|X$. Dividir por $X$ si es positivo demuestra (25) cuando $\Delta(g)\le n^{-\delta}$. La desigualdad es simultánea para todos los subconjuntos, incluido el vacío.

**Elección posterior.** Si salvo $o(1)$ la energía de la señal de norma dos uno queda en $o(n^u)$ índices de la malla, se retiran los primos de **todos** los centros a distancia $\le n^{-2d}/3$ de alguno de ellos. La separación permite a lo sumo un centro por índice. El coste en masa recíproca es $o(1)$ y el resto aún permite llegar a $s/2$ con exceso menor que $n^{-u}$. El símbolo en los índices retenidos de la señal es $O(\gamma)$ para esa elección. La convolución cíclica sobre la malla tiene por tanto norma dos de salida $o(1)$ por Parseval. Coincide con la convolución sobre la recta en $J$. En el borde uso la cota de norma dos sobre la recta y Cauchy, que da un coste de media absoluta $O(\sqrt{N/n})$. Esto prueba (26) también para entradas con valores en el borde. Si para cada $\epsilon>0$ fijo bastan $O_\epsilon(1)$ índices salvo energía $\epsilon$, la misma estimación da límite superior $\le\sqrt\epsilon$ antes de dejar $\epsilon\downarrow0$.

Para $k$ fijo, la función del toro $Z1_{\{Z\ge1\}}$ es acotada y el nivel $Z=1$ tiene medida cero por la portadora $z_0$. La aproximación en norma dos por polinomios trigonométricos pasa al intervalo por el cálculo de caracteres del §2 aplicado al error cuadrático. La normalización es estable y el borde tiene densidad decreciente. Cada onda en el intervalo pierde $O(1/L)$ de energía al conservar los $2L+1$ índices más próximos de la malla, por la misma cola cuadrática de (R3). Fijado el polinomio, la desigualdad triangular da la aproximación por $O_\epsilon(1)$ índices. Las constantes dependen de $k$ y de la precisión, uniformemente en los cubos producidos. Así el ejemplo excluido por (24) pierde también su fuerza al permitirse elegir la mitad después, aun sin la hipótesis del cuadrado.

## 6. Revisión de los controles y falsación independiente

**Salvedad sobre el barrido de autor.** En las líneas 128–132 de la versión con SHA-256 que empieza por `ea6f8343` se ensayan solo $\lfloor na/p\rfloor$ y su sucesor. El radio es $n/(3\cdot59^2)=19231/10443>1$ en unidades de malla. Para $p=19$, $a=1$ y $j=1011$ se tiene $\lfloor n/19\rfloor=1012$ y
$$
 10443\,|19\cdot1011-19231|=229746\le19\cdot19231=365389 .
$$
El programa deja $(17,19,23,29)$ cuando el mismo orden de selección con retirada completa da $(17,23,29,31,37)$. Es una omisión en la comprobación finita, no en la deducción del §5.

Mi [control independiente](control.py) toma en cada $j$ y cada $p$ el entero más próximo a $jp/n$ y exige que esté entre $1$ y $p-1$ y satisfaga la desigualdad exacta. Basta ese entero porque el radio multiplicado por $p$ en el círculo es $p/10443<1/2$. Se contrastan las dos reglas en la misma malla.

| Cuenta | Dos índices por centro | Todo el radio |
|---|---:|---:|
| Índices con centro entre 19 231 | 776 | 1 438 |
| Retiradas no vacías entre los 6 411 múltiplos de tres, incluido cero | 261 | 479 |
| Mitades que retienen indebidamente el primo próximo | 42 | 0 |

Las 261 retiradas del control original son genuinas. No son exhaustivas ni siquiera en la submuestra de paso tres. Las tres primeras partes de ese programa se sostienen. El paralelogramo se prueba por los $3+\cdots+3^7=3279$ coeficientes de Laurent, y en las 1024 configuraciones se comprueban las etiquetas y la cancelación formal de las unidades de (15). El segundo cubo con $q=1001893177$ prueba una escala angular concreta. Para las distancias se puede añadir el centro virtual $1/q_\omega$ si la esquina es compuesta. Con $D_*=\max_\omega q_\omega$ la distancia del $j$-ésimo otro centro a la frecuencia linealizada es $\ge j/(4D_*^2)$ al ser el error menor que $1/(2D_*^2)$. Para $j=1$ se usa directamente $D_*^{-2}$ menos el error, y para $j\ge2$ se usa $j/(2D_*^2)$ menos el error. La cola cuesta así a lo sumo $8D_*^4/N^2$. El ensayo de relaciones cortas de ambos cubos llega a coeficientes de módulo dos y no sustituye (12) en el límite.

**Pruebas discriminantes del lector.**

* En $Q=8192$, $k=2$, $\tau=1/2$ e incrementos $6,30$, se prueban los 1359 valores $q\equiv1\bmod6$ admisibles para las cuatro esquinas. Los 16 patrones de primalidad ocurren de 10 a 272 veces. El radio de relaciones enteras es dos y ninguna relación no trivial de ese radio se anula. En la criba local de dos direcciones y tres copias por dirección recorro las 512 subfamilias en cada uno de los módulos $5,7,11$ con $W=6$. Se absorben en $j$ las dos variables de la primera esquina, quedando cinco variables libres módulo $p$. Verifico los dos lados de Bonferroni y las igualdades para una y dos formas.
* Para los pesos de (15), $j=11,\ldots,27$, $x_i^a=1,\ldots,4$, uso formas $t=1+6(j+x_1^a+x_2^b)$, $f=(35/24)1_{t\ \mathrm{primo}}$ y $\nu=(35/24)1_{(t,35)=1}$. Para las ocho subfamilias de las otras tres esquinas, con la distinguida fijada en $00$, compruebo numéricamente las dos desigualdades ponderadas antes de tomar raíces. Las 16 son estrictas. El último cuadrado coincide con la expansión de los cuatro factores centrados obtenida por una segunda cuenta de las $17\cdot4^6$ elecciones de la caja. También se acota por 16 veces la máxima discrepancia de los productos de $\nu$ frente a uno. La caja prueba el álgebra con pesos no constantes.
* En el modelo ortogonal sobre una portadora de cuatro raíces y $k$ signos independientes tomo $k=2,4,6,8$. En los $1360$ puntos de esos cuatro grupos compruebo la proyección sobre los vértices positivos y ambas frecuencias de portadora $\pm1$, la parte real positiva y la pareja por adjunción. Aquí $Y=2^{k/2}z_0$ cuando todos los signos son $+1$ y cero fuera. La entrada positiva normalizada es $2Z_+$ y $E Z_+^2=1/4$. En $k=8$ los cuadrados de la pareja y de la media absoluta proyectada son $289/8192$ y $289/4096$. Es una prueba finita de la normalización de (22), sin pretender producir por sí sola el límite continuo.
* Para los órdenes de elección, tomo el propio núcleo (1), $n=8192$, $u=5/13$, $d=11/26$, $\alpha=23/26$, $N=2896$, $h=1/100$. En $\mathcal P=\{37,41,43\}$ hay seis mitades admisibles. Como familia finita $\mathcal F$ de señales uso las tres indicadoras normalizadas de los múltiplos de cada primo en $J$. Sus soportes tienen 65, 59 y 56 sitios. Para una indicadora de $m$ sitios, si la suma de módulos de su convolución con $N^2 K_A$ es $t$, la salida normalizada al cuadrado es $t^2/(nm N^4)$. La enumeración da
$$
 \begin{aligned}
 \min_A\max_{g\in\mathcal F} L_A(g)^2
    &=117439766529183/4501675687542784>(0{,}16)^2,\\
 \max_{g\in\mathcal F}\min_A L_A(g)^2
    &=7560619523023329/9363485430088990720<(0{,}029)^2 .
 \end{aligned}
$$
El mutante intercambia esos dos órdenes en el segundo cálculo. Fracasa la cota superior. La separación se refiere a $\mathcal F$, sin exigir $\Delta$, y no establece el valor del supremo de (3).
* El control del borde prueba el triángulo cíclico en 1952 pares $(n,N)$ y la desigualdad estricta de frontera en 20 potencias con $\alpha=9/10$. En la cuenta de (R3), para $p=5,7,11,13$, $n=3960,4099$ y $R=4$, se recorren 257 888 distancias enteras escaladas, incluidas 14 coincidencias y 480 entradas de cola dentro de la celda propia. Se contrastan las cotas de filas, columnas y cuadrados de las colas próximas con redondeo hacia arriba a múltiplos de $2^{-29}$.
* Para el anexo, $n=2^{21}$, $u=8/21$, $d=17/42$, los 18 primos de la franja se reparten en $K=2,3,4,5$ grupos y se usa la clase de 1. Se comprueban cuatro intervalos por reparto, incluidos cortes dentro de los bloques. Para la **señal lineal** $D/\sqrt{E_{J'}D}$, con $m=|J'|$ y $T=\sum_{J'}D$, se evalúa la suma de energías en las fracciones exactas por la identidad
$$
 \frac1{mT}\sum_{p\in\mathcal P}
 \left(p\sum_{b\bmod p}\left(\sum_{x\in J',\,x\equiv b\ (p)}D(x)\right)^2-T^2\right).
$$
En los cuatro intervalos completos se obtienen, truncando por abajo a cuatro decimales, $0{,}4996$, $0{,}3332$, $0{,}2498$ y $0{,}2003$. En los 16 casos se compara la suma anterior con la contribución de cada columna en su propio centro y se contrasta la energía total de esas ondas antes de retirar las colas. El control finito no reemplaza el paso de la señal lineal a la raíz cuadrada ni la prueba asintótica de las ventanas.

## Anexo A. La regularidad del cuadrado y (27) pueden coexistir

Esta parte es un contraste nuevo, fuera del dictamen sobre la autoría de B-273. El orquestador y yo encontramos independientemente la idea de repartir grupos de primos entre bloques. La repetición por ciclos se usa para cubrir todos los intervalos macroscópicos. La aproximación por un grado centrado se relaciona con [B-227, §7.1](../../packets/energia_espectral/informe.md), que usaba una sola subfamilia de masa decreciente.

### A.1. Resultado y construcción

Mantengo los exponentes fijos de los §§2–3. Para $R=(\log n)^3$ existen señales $g\ge0$ con $E g^2=1$, soporte $o(n)$ en $I$ y $\Delta(g)=O(n^{-b_0}+n^{2b_1-1}\log n)$, que cumplen simultáneamente
$$
 \sum_{p\in\mathcal P}\left|e_p(g)-\frac{1-1/p}{s p}\right|=o(1),
 \qquad
 \sup_{A\subseteq\mathcal P}E|T_A g|=o(1).
 \tag{A1}
$$
La primera cumple en particular (27), incluso tras borrar cualquier colección de centros de masa total $o(1)$ con peso $1/p^2$ por centro. La regularidad da (25) para cada $h>0$ fijo y $0<\delta<1-2b_1$. Estas propiedades se conservan al restringir a **cualquier** intervalo de longitud $\ge c n$, $c>0$ fijo, normalizar allí y usar su propia malla. En cambio falla (R2). Tampoco se logra el mínimo grande de (3). El resultado se refiere a las condiciones impuestas a una señal. El grado que se usa en la construcción variará por bloques, algo que no es una asignación legal de clases completas del #688.

Tomo $K=\lfloor(\log n)^{1/3}\rfloor$. Reparto $\mathcal P$ en $K$ grupos $S_0,\ldots,S_{K-1}$ con masas $s/K+O(n^{-u})$ sumando en cualquier orden y cortando al cruzar cada múltiplo de $s/K$. Cada peso es menor que $n^{-u}=o(1/K)$. Divido $I$ en $K^2$ bloques consecutivos
$$
 I_l=\{x:\lfloor ln/K^2\rfloor<x\le\lfloor(l+1)n/K^2\rfloor\},
 \qquad 0\le l<K^2 .
$$
En $I_l$ activo solo los primos de $S_{l\bmod K}$. Para cada primo mantengo una clase fija arbitraria en todos sus bloques activos. Defino $D(x)=D_{S_{l\bmod K}}(x)$ en $I_l$ y $g(x)=\sqrt{D(x)/(ED)}$ en $I$.

Sea ahora $J'\subseteq I$ cualquier intervalo de $m\ge cn$ enteros, $E_{J'}=m^{-1}\sum_{x\in J'}$, $r=E_{J'}D$. La señal normalizada en $J'$ es $g'=\sqrt{D/r}$ en ese intervalo. Si $E_p$ es la intersección de $J'$ con los bloques activos de $p$, tiene a lo sumo $K$ componentes y
$$
 t_p:=\frac{|E_p|}m=\frac1K+O_c(K^{-2}).
 \tag{A2}
$$
En cada ciclo completo de $K$ bloques hay uno activo y cada longitud difiere de $n/K^2$ en menos de uno. En los dos ciclos posiblemente incompletos la discrepancia por ciclo es $O(n/K^2+1)$. El error total por redondeo $O(K)$ también cabe en (A2).

### A.2. Soporte, cuadrado y linealización

En cada bloque una sola clase tiene el recuento esperado con error $\le1$. Una pareja distinta tiene la misma propiedad por el resto chino. Sumando en las intersecciones con $J'$,
$$
 r=s/K+O_c(n^{-u}+K^2 n^{d-1})\sim s_0/K,\qquad
 E_{J'} D(D-1)\ll_c K^{-2}+K^2 n^{2d-1}=O_c(K^{-2}).
 \tag{A3}
$$
Así el soporte de $g'$ tiene a lo sumo $mr=o_c(m)$ sitios. Por $(j-\sqrt j)^2\le j(j-1)$ para enteros $j\ge0$,
$$
 \big\|g'-D/\sqrt r\big\|_{2,J'}^2=O_c(1/K).
$$
Aquí y en el resto del anexo la norma en $J'$ es la de la media local.

Para todo subintervalo de bloque de longitud $b$, la suma de $(D_{S_i}-s_{S_i})e(\theta x)$ tiene módulo $O(b n^{-u}+n^d\log n)$, uniformemente en $\theta$. Es la cuenta del §3 aplicada solo a denominadores primos, con las frecuencias agrupadas por escala, como en [B-152, §2](../../packets/estructura_filas/informe.md). Sustituir cada $s_{S_i}$ por $r$ cuesta en media $O_c(n^{-u}+K^2 n^{d-1})$ por (A3). Dividiendo por $r$ se obtiene
$$
 \Delta_{J'}(g')\ll_c K n^{-u}+K^3 n^{d-1}\log n
 \ll_c n^{-b_0}+n^{2b_1-1}\log n .                                    \tag{A4}
$$
Se usan $u>b_0$ y $d<2b_1$. Esta estimación se verifica en la raíz cuadrada original, sin utilizar para ello la aproximación en norma dos.

### A.3. Energía distribuida y fracciones exactas

Al quitar de $D/\sqrt r$ la constante $s_{S_i}/\sqrt r=O_c(K^{-1/2})$ en cada bloque queda
$$
 F(x)=\sum_{\xi=a/p\in\Xi_{\mathcal P}}
       v_\xi\,1_{E_p}(x)e(\xi x),\qquad
 v_{a/p}=\frac{e(-a a_p/p)}{p\sqrt r}.
$$
Se cumple $\|g'-F\|_{2,J'}=O_c(K^{-1/2})$ y $\sum|v_\xi|^2=O_c(K)$. Para cada columna de la transformada de $1_{E_p}e(\xi x)$ en la malla de $m$ puntos conservo solo su propia ventana de radio $R/m$. Por (R3) el coste en norma de conteo de restar las demás entradas de todas las columnas juntas es
$$
 O_c\left(K^{3/2}(R^{-1/2}+n^{d-1/2}\log n)\right)=o_c(1).
$$
El argumento contempla incluso las colas que caigan en la ventana de **otro** centro. Las columnas recortadas son ahora disjuntas. Una columna sin el factor $v_\xi$ tenía energía $t_p$ por Parseval. Pierde $O(K^2/R)$ por la serie geométrica en sus $K$ intervalos y la cola cuadrática desde $R$. Su energía conservada con el factor es, por (A2)–(A3),
$$
 |v_\xi|^2(t_p+O(K^2/R))=\frac{1+o_c(1)}{s p^2},
$$
con error relativo uniforme porque $K^3/R\to0$. La diferencia de dos vectores de normas acotadas y distancia $o(1)$ altera la lista de cuadrados de módulos en $\ell^1$ en $o(1)$ por Cauchy. Por tanto, si $e_{p,a}$ cuenta solo la ventana del centro $a/p$, resulta incluso
$$
 \sum_{p\in\mathcal P}\sum_{a=1}^{p-1}
       \left|e_{p,a}(g')-\frac1{s p^2}\right|=o_c(1).                   \tag{A5}
$$
Esto prueba la primera parte de (A1). Como $s_0<1$, $(1-1/p)/s>1$ para todos los primos de la franja eventualmente. El coste de borrar centros de masa $o(1)$ es $o(1)$ por (A5). Se mantienen (A1) en su primera parte y (27).

En los **centros exactos** la conclusión es distinta. La transformación de $F$ evaluada en $\Xi_{\mathcal P}$ lleva los coeficientes $v_\xi$ a una matriz con diagonal $t_p=O_c(1/K)$ y entradas fuera de la diagonal de módulo $\ll K/(m\|\xi-\eta\|_{\mathbb T})$. Las sumas por filas y columnas fuera de la diagonal son $O_c(K n^{2d-1}\log n)$ por separación. Multiplicando por $\|v\|_2=O_c(\sqrt K)$, la norma total es $o_c(1)$. Por la dual de (R1), sustituir $F$ por $g'$ cuesta $O_c(K^{-1/2})$ en norma de conteo de esas muestras exactas, usando $m$ en lugar de $n$ en el divisor. Se obtiene $\sum_p e_p^*(g')=o_c(1)$, incompatible con (R2).

Incluso en las ventanas de **radio fijo** $R_0/m$ sobre la malla la energía total es $o_c(1)$. Pertenecen eventualmente a las ventanas de (A5). En la columna propia cada entrada sin $v_\xi$ tiene módulo $\le t_p=O_c(1/K)$. Los $O(1+R_0)$ índices por centro suman en total $O_c((1+R_0)/K)$ de energía para las columnas recortadas. El coste de volver a la transformada de $g'$ ya se probó $o_c(1)$. Por el contrario, para cada radio prescrito $R=R_n\to\infty$ con $Rn^{2d-1}=o(1)$, la misma construcción sirve en (A5) tomando por ejemplo $K=\lfloor\min((\log n)^{1/3},R^{1/4})\rfloor$. La elección de $K$ puede depender de esa sucesión.

### A.4. La salida de todas las selecciones

Prolongo $g'$ por cero fuera de $J'$. Divido el tramo en sus intersecciones con los bloques, descartando $N$ sitios por extremo de cada pieza para medir la salida. La proporción retirada es $O_c(K^2N/n)$ y su coste de media absoluta para $T_A g'$ es $O_c(K\sqrt{N/n})$ por la norma de operador. El cambio de $g'$ a $F$ cuesta $O_c(K^{-1/2})$ en norma dos. En el interior de cada pieza $T_A F$ usa exactamente la suma de ondas del grupo activo $S_i$. Reemplazar cada multiplicador por $1_{p\in A}$ deja como referencia
$$
 \frac{D_{A\cap S_i}-s_{A\cap S_i}}{\sqrt r}.
$$
Para un $i$ fijo, el error de multiplicadores en **todo** $J'$ sobre las ondas de ese grupo tiene cuadrado de norma $O_c(\gamma^2 s_{S_i}/r)=O_c(\gamma^2)$ por (R1) y (9). Las piezas donde se usa ese error son disjuntas. Sumando sobre los $K$ grupos el coste en norma dos es $O_c(\sqrt K\,\gamma)=o_c(1)$. El módulo de la referencia se acota punto a punto por $(D+s_{S_i})/\sqrt r$ en el bloque correspondiente, de media total $O_c(K^{-1/2})$ por (A3). Esto prueba la segunda parte de (A1) uniformemente en $A$. También sirve con el radio que resulta de sustituir $N$ por $\lfloor m^\alpha\rfloor$.

Por tanto una incompatibilidad uniforme entre (25) y (27) para señales abstractas con la regularidad de (6) es falsa, incluso al imponerlas en todos los intervalos macroscópicos. El ejemplo cumple esa regularidad sin imponer la identidad aritmética (5) para una banda inferior de clases completas. Para avanzar por esta vía conviene ensayar (R2) junto con (3) y la regularidad, o explotar la identidad de las fases de clase en (28). El reparto en bloques explica por qué retener solo las ventanas ensanchadas perdería información.

### A.5. Varios periodos para intervalos más cortos

Se puede extender la falsación a una escala de longitudes que decrece respecto de $n$. Fijo $R=(\log n)^3$, un entero $q\ge1$ con $q s_0\le1$ y cualquier $0<\epsilon_n\le1$ con $R^q\epsilon_n\to\infty$. Hay una misma señal que en todos los tramos $J'$ de longitud $m\ge\epsilon_n n$, normalizada en cada uno como antes, cumple (A4) en su cota final, (25), (27), la segunda parte de (A1) y
$$
 \sum_{p\in\mathcal P}\sum_{a=1}^{p-1}
       \left(\frac1{q s p^2}-e_{p,a}(g')\right)_+=o(1).
 \tag{A6}
$$
Puede borrarse antes del cálculo cualquier colección de centros de masa $o(1)$ como en §4. En (4) se puede tomar $q=3$, ya que $1+1/3+(1/3)^2/2>498/368$ implica $\log(498/368)<1/3$. Así se cubren conjuntamente los tramos de longitud al menos $\epsilon_n n$ siempre que $\epsilon_n(\log n)^9\to\infty$. Tampoco en esos tramos se da (R2).

**Reparto.** Escribo $v=\epsilon_n^{-1/q}=o(R)$, $K=\lfloor(R/v)^{1/3}\rfloor\to\infty$. Por el método de A.1 etiqueto cada primo con una $q$-tupla en $\{0,\ldots,K-1\}^q$, cada tupla de masa $s/K^q+O(n^{-u})$. Para cada capa $i=1,\ldots,q$ divido la recta desde el punto 1 en periodos de longitud
$$
 P_i=\left\lfloor n/(K v^i)\right\rfloor.
$$
Cada periodo consta de $K$ bloques consecutivos de longitudes iguales salvo el redondeo por suelos de A.1. En su bloque $j$ activo los primos con etiqueta $j$ en la coordenada $i$. Las capas se interrumpen al final de $I$. Para $x\in I$ sea $w_p(x)$ el número de capas donde está activo $p$. Uso **la misma clase** en cada aparición y ahora
$$
 D(x)=\sum_p w_p(x)X_p(x),\qquad r=E_{J'}D,\qquad
 g=\sqrt{D/(ED)},\quad g'=\sqrt{D/r}\ \text{en }J'.
$$
El refinamiento común da $W\ll_q K^2 v^q$ piezas en $I$. Tanto $W$ como $K$ y $n/m$ están acotados por potencias fijas de $\log n$. En cada pieza la masa por capa es $s/K+O(K^{q-1}n^{-u})$ y la de la intersección de dos capas distintas es $s/K^2+O(K^{q-2}n^{-u})$. Aplicando el recuento por piezas de A.2,
$$
 r=q s/K+O_q(K^{q-1}n^{-u}+W n^d/m),\qquad
 E_{J'}D(D-1)\ll_q K^{-2}+W n^{2d}/m .
$$
Para la segunda cota los términos del mismo primo en dos capas se pagan con las masas de intersección y los de primos distintos con los productos de masas. En ambos casos basta un error de redondeo por pareja y pieza. Por tanto el soporte sigue siendo $o(m)$ y la linealización tiene error $O_q(1/\sqrt K)$. El cálculo directo para $D/r$ da $\Delta_{J'}(g')\ll_q K^q n^{-u}+K W n^d\log n/m$, que cumple la última cota de (A4).

La segunda parte de (A1) se conserva por A.4. Ahora la proporción de borde es $O(W N/m)$. En cada pieza, sobre las ondas activas con sus multiplicidades, la suma de módulos al cuadrado de los coeficientes es $O_q(1)$ por $w_p^2\le q w_p$. Por (R1) el coste total en norma dos de los errores de símbolo es $O_q(\sqrt W\,\gamma)$. El módulo de la referencia queda acotado por $(D+\sum_p w_p/p)/\sqrt r$, de media $O_q(1/\sqrt K)$.

**Elegir la capa.** Dado $m$, elijo $i$ con $n/v^i\le m\le n/v^{i-1}$, tomando cualquier capa si $v=1$. Sea $E_{i,p}$ el conjunto de actividad de $p$ en esa capa dentro de $J'$. Tiene $O(Kv)$ componentes pues $m/P_i\ll K v$. En periodos completos el error de longitud activa por redondeo es $\le1$ por periodo. Cada periodo parcial cuesta $O(P_i/K+1)$ en la discrepancia. Por ello
$$
 |E_{i,p}|/m=1/K+O(1/K^2).
$$
Pongo $v_{a/p}=e(-a a_p/p)/(p\sqrt r)$ como en A.3. Para cualquier conjunto $U$ de centros, defino
$$
 F_{i,U}=\sum_{\xi=a/p\in U} v_\xi 1_{E_{i,p}}e(\xi x),\qquad
 F=\sum_{\xi=a/p\in\Xi_{\mathcal P}}v_\xi w_p(x)e(\xi x),\qquad
 b_U=\sum_{a/p\in U}\frac1{q s p^2}.
$$
Se tiene $\|g'-F\|_{2,J'}=O_q(1/\sqrt K)$ por la linealización y el coste de quitar el término constante por pieza. Con el producto interno local,
$$
 \|F_{i,U}\|_{2,J'}^2=b_U+o(1),\qquad
 \operatorname{Re}\langle F,F_{i,U}\rangle_{J'}\ge b_U-o(1).
 \tag{A7}
$$
En efecto, la diagonal del primer cálculo es $\sum_{\xi=a/p\in U}|v_\xi|^2|E_{i,p}|/m=b_U+o(1)$. En el segundo, $w_p1_{E_{i,p}}\ge1_{E_{i,p}}$ y la fase común hace no negativa la aportación adicional de las otras capas. En ambos cálculos cada entrada fuera de la diagonal antes de multiplicar por los coeficientes se acota por $O_q(W/(m\|\xi-\eta\|_{\mathbb T}))$. Por separación y $\sum|v_\xi|^2=O_q(K)$ el error total es $O_q(KW n^{2d}\log n/m)=o(1)$.

**Colas en la capa elegida.** Para la columna $f(x)=1_E(x)e(\xi x)$ de un conjunto de $L\ge1$ intervalos de $J'$ uso una mejora en el número de intervalos. Para la traslación cíclica $S_h f(x)=f(x+h\bmod J')$ y $1\le h\le H=\lceil m/R\rceil$,
$$
 \|S_h f-e(\xi h) f\|_{2,J'}^2\le(2L+4)h/m.
$$
Fuera de los $h$ sitios de vuelta cíclica solo contribuyen cambios del indicador, como mucho $2Lh$. En la malla, para $\|j/m-\xi\|_{\mathbb T}>R/m$, la media sobre $h=1,\ldots,H$ de $|e(jh/m)-e(\xi h)|^2$ es al menos uno por la serie geométrica. Por Parseval la columna pierde $O(L/R)$ de energía al recortarla a su propia ventana. Las partes próximas hasta distancia $1/(3Q_*)$ siguen siendo disjuntas y la parte lejana se acota como en (R3). Por tanto la transformada de $F_{i,U}$ tiene norma fuera de sus ventanas
$$
 \ll_q \sqrt K\left(\sqrt{Kv/R}+Kv\, n^d\log n/\sqrt m\right)=o(1),
$$
ya que $K^2v/R\to0$. La estimación es uniforme en $U$ y en el tramo.

Ahora (A7) y Cauchy en las ventanas dan
$$
 b_U\le\frac{\sum_{a/p\in U} e_{p,a}(g')+b_U}{2}+o(1).
$$
Elegir todos los centros deficitarios prueba (A6). El paso a (27) usa $\sum_p p^{-2}=o(1)$ y $(1-1/(qs))_+=o(1)$, también en caso de igualdad $q s_0=1$. Los centros borrados solo aumentan el déficit de (A6) en $o(1)$.

**Cómo fallan las muestras exactas.** Si $t_p=E_{J'}w_p$, entonces $\sum_p t_p/p=O_q(1/K)$. Los primos con $t_p>K^{-1/2}$ tienen masa $O_q(K^{-1/2})$. En todos los demás centros la diagonal del muestreo exacto de $F$ tiene energía
$$
 \sum_{p:\ t_p\le K^{-1/2}}\sum_{a=1}^{p-1}|v_{a/p}|^2t_p^2
     \le\frac{K^{-1/2}}r\sum_p t_p/p=O_q(K^{-1/2}).
$$
El operador fuera de la diagonal tiene norma $O_q(W n^{2d}\log n/m)$ por la cuenta de (A7), y pasar de $F$ a $g'$ cuesta $o(1)$ por la dual de (R1). Por tanto la suma de déficits exactos tiende a $s_0$ en todos esos tramos. En $I$ todos los $t_p$ son $O_q(1/K)$ y la energía exacta total tiende a cero.

**Soporte en $J$.** En A.1–A.5 se puede recortar la señal global a $J$ si se acepta el exponente reducido de §3. La masa de su cuadrado perdida en cada tramo $J'$ es $O_q(N/m+K W n^d/m)$ por las cuentas de los dos extremos, usando $W=K^2$ en A.1. Así el coste en $\Delta$ al normalizar cabe en cualquier exponente estricto $\delta<\min(1-2b_1,1-\alpha)$. La distancia en norma dos es $o(1)$, que conserva las conclusiones de energía y de media absoluta por Parseval, (R1) y la cota de operador.

**Prueba finita con tres capas.** Sobre los 18 primos y las clases de A.1 ensayadas en §6, uso $n=2^{21}$, $K=2$, $v=2$, $q=3$. Hay ocho etiquetas y periodos $n/4,n/8,n/16$. Para cada $i$ se ensayan $m=2P_i,3P_i,4P_i$ con inicio $1+\lfloor(n-m)/3\rfloor$. La capa $i$ activa cada primo la mitad del tiempo. En los nueve casos el producto interior de (A7) con $U$ completo difiere de su diagonal en menos de $1/1000$. La diagonal supera estrictamente la de la capa propia. El producto interior de $g'$ con $F_{i,U}$ excede $0{,}44$ en todos los casos, usando para $\sqrt{D(x)}$ redondeo certificado en múltiplos de $2^{-20}$ con el signo que da cota inferior. Este ensayo comprueba la contribución coherente y el efecto de tomar la raíz. La escala finita no se usa para la separación de ventanas.

## Anexo B. Dependencia de la prueba de (3) respecto de la energía exacta

Esta precisión también es de lectura. Para $A\subseteq\mathcal P$, pongo $a=s_A$, $r=s_{\mathcal R}=s+s_B$ y $\tau_A(g)=E g T_A g$ para una señal real $g$ prolongada por cero. En esta notación $a$ es una masa y $r$ no es la media de (A3). Se tiene la identidad y cota finitas
$$
 \tau_A(g)=\frac1n\sum_{\xi\in\Xi_A}\sum_{y=2-N}^n
    \left|\frac1N\sum_{j=0}^{N-1}g(y+j)e(-\xi(y+j))\right|^2
 \ \ge\ \frac{n}{n+N-1}\sum_{p\in A} e_p^*(g).                           \tag{B1}
$$
En efecto, al abrir cada cuadrado, cada pareja de puntos a distancia $l$ está en $(N-l)_+$ tramos de los que se suman, y la suma de las fases para un primo da $p1_{p\mid l}-1$. Para la desigualdad aplico Cauchy a los $n+N-1$ promedios en $y$ de cada centro, cuya suma es $n\widehat g(\xi)$. En el control de §6 se verifica esta identidad y la desigualdad sobre las tres indicadoras y los tres primos por separado, con extremos derechos de tramo $y+N-1$ desde 1 hasta $n+N-1$. Para contar la energía del tramo se usan sus multiplicidades en cada residuo, sin pasar por el núcleo triangular.

Supongo ahora la hipótesis $w=o(1)$ de §3 y uso $G$ de (5). Escribo $\tau=\tau_A(G)$. Se obtiene para todos los $A$ simultáneamente
$$
 L_A(G)\ \ge\ 2\max\{a(1-\tau),(r-a)\tau\}-o(1)
      \ \ge\ 2a(1-a/r)-o(1).                                             \tag{B2}
$$
Para verlo, para cualquier $L\subseteq\mathcal R$ se tiene $\|1_H D_L-s_L G\|_2=o(1)$ aplicando (7) a $D_L-(s_L/s_B)D_B$ como en §4. Además
$$
 E G T_A 1_I=o(1),\qquad E G T_A D_L=s_{A\cap L}+o(1).
$$
En el interior basta (9), también para los primos de $B$ con valor principal cero por la misma separación, y el valor $m_A(0)=O(\gamma)$. El error de la suma de ondas se controla con (R1). Se usa $E G (D_{A\cap L}-s_{A\cap L})=s_{A\cap L}+o(1)$. Fuera de $J$ se paga $O(\sqrt\eta)$ pues $\|D_L\|_2=O(1)$ por el recuento en parejas.

Las entradas $2\,1_{I\setminus H}D_A-1_I$ y $1_I-2\,1_{I\setminus H}D_{\mathcal R\setminus A}$ tienen módulo a lo sumo uno. Sus parejas con $T_A G$ dan los dos términos del máximo de (B2) por las tres aproximaciones anteriores y la cota de operador. La envolvente superior de las dos rectas en $\tau$ tiene un mínimo en $a/r$, lo que prueba la segunda desigualdad. En particular para las mitades se puede subir el umbral condicional $s_0/2$ del término derecho de (3) a
$$
 s_0\left(1-\frac{s_0}{2(s_0+\log(b_1/b_0))}\right)>s_0/2
$$
con esos mismos exponentes fijos y esa misma sucesión hipotética. El margen sigue siendo condicional. No aporta la cota superior para resolver el #688. La ventaja de conservar $\tau$ en (B2) es que mide la energía de las frecuencias exactas en tramos de longitud $N$, sin tener que elegir primero una anchura en la malla global.

## Registro de reproducción y relevo

**Cobertura.** Leí íntegros el informe y el programa de B-273 y cotejé su recibo original, SHA-256 `438bb4b020f6f5afe6628df1d46c98cc39abbb49ca6d713e453509e8ca2effa1`. Las siete fuentes de la [ficha B-273](../../../docs/research/priority-state.json) concuerdan con la copia. Además de los alcances leí los informes de B-152, B-196, B-227, B-259, B-260, B-266 y B-270 y la lectura independiente de B-270. Usé las precisiones de radio entero y cuerpo de la dualidad de esta última. El dictamen se circunscribe a las dependencias reconstruidas aquí. No se presupone la validez de las demás partes de esos trabajos. Las consultas históricas al diario y a los intentos fueron selectivas.

**Referencia.** Sin remoto configurado. Al inicio `main` y la copia coincidían. Frente a la base del encargo la copia incorpora únicamente la reserva. Al contrastar antes de entregar, `main` estaba en `75b083117bb6c20d70986cda7e28643364895dbe`, versiones 94/13/181. Cambiaron las fichas y relevos de B-271, B-272 y B-274, los encargos B-275 a B-277 y los paquetes de B-271, B-272 y B-274 con su registro. Sin cambios en la ficha, reserva o fuentes de este dictamen. No revisé las pruebas de esos nuevos paquetes ni correcciones posteriores del control de B-273.

**Reproducción desde la copia indicada al inicio.** El SHA-256 de `control.py` es `d24a481a3b0b12339ebda32558a65b017213987412104112e8d106bf14727a93`. Usé Python 3.12.14 y solo la biblioteca estándar. Para ambos programas ejecuté estas órdenes, capturando por separado la salida normal, la de error y el código. Los códigos 10 son esperados en los dos modos de falsación.

~~~sh
a=research/packets/energia_breve
b=research/reviews/lectura_energia_breve
for f in "$a/verificar.py" "$b/control.py"
do
    python3 "$f"
    python3 "$f" --self-test
    python3 -O "$f"
    python3 -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py check --packet-dir "$a" --allow-no-receipt --strict-warnings
python3 -B tools/verification/packet_gate.py lint-verifier "$b/control.py" --strict-warnings
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
git diff --check
sha256sum "$a/informe.md" "$a/verificar.py" "$a/gate0_receipt.json" "$b/informe.md" "$b/control.py"
~~~

Ambos dieron 0, 10, 0, 10. Tanto las salidas positivas como las negativas fueron idénticas byte por byte con y sin optimización, sin mensajes en la salida de error. Repetí desde los directorios de los programas con rutas absolutas y `-B`. Con máximos por proceso de 8 segundos de CPU y de reloj y 2 000 000 000 bytes de espacio de direcciones, medí en esta serie de 16 ejecuciones menos de 1,64 segundos por proceso y hasta 19 704 KiB residentes. Salidas de la copia revisada, una positiva y una negativa por programa, en ese orden.

~~~text
CONTROL_OK cubos [6, 6] 6 2055761793268026017792 200757987623830665800 Laurent 3279 retirada 1024 27 malla 776 261
VIOLATION: proyección de (20) q 257 esquina 3 den 287 doble -2 objetivo 0
CONTROL_OK orden (65, 59, 56) 6 117439766529183/4501675687542784 7560619523023329/9363485430088990720 esquinas 1359 10 272 criba 1536 Cauchy 8 16 positivo 1360 289/8192 289/4096 borde 1952 malla 1438 776 6411 479 261 42 (1011, 19) ventanas 257888 14 480 bloques 18 16 (4996, 3332, 2498, 2003) periodos 9 4450 4498
VIOLATION: orden de elección, cuadrados 117439766529183/4501675687542784 117439766529183/4501675687542784
~~~

También ejecuté con `python3 -B` y `python3 -B -O`, con y sin `--self-test`, los siete programas `research/packets/<nombre>/verificar.py` de `multiplicador_primos`, `operador_filas`, `espectro_farey`, `segmentos_crt`, `estructura_filas`, `choque_entre_bandas` y `energia_espectral`. Los 28 controles dieron igualmente 0 y 10 según correspondía y coincidieron las salidas. Pasaron los controles de formato del autor y de la lectura sin advertencias, el control público y la revisión de espacios, incluida la comparación individual de los dos ficheros nuevos frente a `/dev/null`. Sin Lean, sin modificar las fuentes del autor y sin actualizar el estado.

**Relevo.** Favorable a (1)–(28) como prueba escrita en la versión identificada. Corresponde corregir aparte el barrido finito de (26). La aplicación al #688 conserva ambos cuantificadores y sigue necesitando la cota superior de (3) u otra contradicción. El anexo A descarta buscarla en la incompatibilidad aislada de (25) y (27), incluso imponiendo la precisión de (6) y las longitudes allí indicadas. Aún cabe explotar las fases de clase de (28) o ensayar la persistencia de (R2) a longitudes entre $n^{2d+\epsilon}$ y $n$ con $0<\epsilon<1-2d$. Ni el anexo ni los cálculos finitos dan una elección de clases de pérdida sublineal. Las aportaciones nuevas de lectura quedan para contraste independiente.
