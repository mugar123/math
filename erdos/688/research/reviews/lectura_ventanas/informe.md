# B-274 · Revisión de la selección de numeradores y de los denominadores compuestos

Codex, lectura_ventanas, lote 140, 27 de diciembre de 2026 UTC. Base de reserva 528c30f588c4fb525a1d4cfcaae881636f8d98df. Copia y rama local main dae1c743437d31b6e2e80687d33084cde001cb03, versiones 95/13/182. Encargo explícito de revisión independiente.

**Dictamen favorable como prueba escrita de (1)–(21)** del [informe de ventanas_farey](../../packets/ventanas_farey/informe.md). Hay una precisión sobre el sentido del factor dos en la descripción del [control de autor](../../packets/ventanas_farey/verificar.py), §9. En los 143 casos se ensaya el cociente entre dos energías. La cota absoluta de §3.2 admite incluso un factor menor que uno. Lo pruebo en §2 de esta lectura. No cambia ninguna conclusión de (1)–(21).

**Pregunta y prueba de tensión.** El operador se fija antes de elegir las señales. Examiné primero si el tamaño del factor común hacía inservible la criba en (10). Busqué después una tabla que impidiera acertar todas las esquinas con un mismo numerador auxiliar, una pérdida de signo al pasar al dual positivo y un conjunto de compuestos que bloquease la elección en (20). El criterio de parada fue poder reconstruir cada implicación en su dominio o delimitar el primer paso falso. La lectura cubre las nueve secciones y el programa completo.

**Consecuencia para el #688.** En esta familia triangular, la retención de masa fija impide la cota de norma de [B-270](../../packets/multiplicador_primos/alcance.md) para cualquier exponente fijo mayor que dos. Para un símbolo general, el autor obliga a retener valores altos en muchos denominadores compuestos. Sigue pendiente demostrar pérdida lineal uniforme en una franja. El ejemplo escoge la señal después de la tabla y no le exige la regularidad del cuadrado de [B-273](../../packets/energia_breve/alcance.md). La cota general sigue en $1/e$.

Los **anexos A y B son aportaciones de esta lectura pendientes de otra revisión**. En A, eligiendo $t$ antes del cubo, consigo aciertos simultáneos y una cota para una sola aplicación de $T$ aun con fases. En B propongo exigir en (20) una media sobre los numeradores del compuesto. Ningún anexo se necesita para el dictamen.

## 1. Símbolo, masa y recorte de pasos pequeños

Fijo $1/e<u<d<1/2$, $2d<\alpha<1$, $N=\lfloor n^\alpha\rfloor$, $I=[1,n]\cap\mathbb Z$ y $J_R=[1+R,n-R]\cap\mathbb Z$. En $\mathcal P=\mathbb P\cap(n^u,n^d]$ se admiten pesos $|\beta_{p,a}|\le1$ para $1\le a<p$. Se usa $E=n^{-1}\sum_I$, también al insertar indicadores de subconjuntos, y prolongación por cero. La dualidad que da $U$ usa el producto hermítico con esta misma media en los dos lados. Para $H$ fijo se hace dualidad en la salida cuadrática recortada a $H$ y luego se elige la fase puntual de la entrada acotada. Así se obtiene $E|S^*g|$ para $\|g\|_{2,I}=1$ sobre $H$. Con $g\ge0$ queda la minoración por $L^+$. Para $h>0$ fijo y los radios usados, hay soportes no vacíos para todo $n$ grande.

La cuenta de diferencias de dos índices de $[0,N-1]$ da la transformada del triángulo $W(j)=(N-|j|)_+/N^2$. Multiplicar por $e(aj/p)$ traslada su símbolo $F_N$ al centro $a/p$, lo que verifica (1) con el signo indicado. En el círculo, las fracciones reducidas se separan por $\Delta=n^{-2d}$. Aparte de la más próxima, la $j$-ésima distancia es $\ge j\Delta/2$. La serie geométrica da $F_N(t)\le\min(1,(2N\|t\|_{\mathbb T})^{-2})$. Por ello el resto en módulo es $O(\Gamma)$, $\Gamma=n^{4d}/N^2=o(1)$, también para fases arbitrarias. Valen $\|m\|_\infty\le1+O(\Gamma)$, $m(a/p)=\beta_{p,a}+O(\Gamma)$ y $\int |m|^2\le\|m\|_\infty n^{2d}/N=o(1)$ porque $\int F_N=1/N$.

Por Mertens para primos, $s=\sum_{\mathcal P}1/p=\log(d/u)+o(1)>0$ eventualmente. Uso la suma por partes de [B-260, §2](../../packets/segmentos_crt/informe.md), que parte de $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Esta última sale de contar factores en $\lfloor x\rfloor!$ con error $O(x)$ por los suelos y las potencias de orden $\ge2$, usando $\sum_{p^j\le x}\log p=O(x)$ por el binomio central. En particular
$$
 \sum_{p\in\mathcal P}p^{-2}\sum_{a=1}^{p-1}|m(a/p)|^2
       =s\,\mu_n(|\beta|^2)+O(s\Gamma).
$$
En (2) se divide por $p$, aunque haya $p-1$ numeradores. Si la media tiende a cero desaparece esta energía y también la discrepancia lineal de B-270 por Cauchy, $\int m=o(1)$ y $\sum_{p\in\mathcal P}p^{-2}=o(1)$. Para una masa con límite inferior $\mu>0$, la incompatibilidad con la norma se prueba en §5. Los argumentos se restringen sin cambio a una subsucesión con ese límite inferior.

**Pasos cortos.** Con la notación de (5), uso representantes reales de las fases afines y $A_\omega=q_\omega(\xi+\sum_i\omega_i t_i)$. Sean $\partial_i$ las diferencias en la base. Se cumple exactamente
$$
 2h_1h_2\partial_3 A-(q+h_3)
 (h_2\partial_{13}A+h_1\partial_{23}A-h_3\partial_{12}A)
       =2h_1h_2h_3\xi
$$
porque $\partial_{ij}A=h_it_j+h_jt_i$. Cada $A_\omega$ dista $O(P\rho)$ de un entero. Todos los coeficientes exteriores son enteros, así que el coste en el círculo es $O((H^2+PH)P\rho)$ más $O(H^3\rho)$ al sustituir $\xi$ por $a/q$. Vale (5) para ambos signos de los pasos. Si $q$ es primo grande y $0<|h_i|\le H\le P/10$ con $P\le q\le 2P$, el multiplicador $2h_1h_2h_3$ permuta los residuos no nulos. A distancia $\le v$ de un entero hay a lo sumo $2\lfloor qv\rfloor$ de esos residuos divididos por $q$. Así no se acumula un término $1/q$ al unir $O(H^3)$ elecciones.

Para $\rho=1/N$, $H=C(P^3/N)^{1/2}$ el coste es $O_C(P^8/N^3)$, sin pasos si $H<1$ y con $H=o(P)$ en la banda. En particular desaparece uniformemente con $8d<3\alpha$. Los pasos de [B-273, §4](../../packets/energia_breve/informe.md) con $u(3-2\tau)>1$ satisfacen $P^\tau=o((P^3/N)^{1/2})$ en las escalas correspondientes. Los bits 1, 3 y 5 con los restantes cero tienen signo positivo en los ocho casos. El recorte evita conservar ese cubo completo de tres direcciones para $k\ge5$. La argumentación no exige que los demás numeradores sean pequeños y no descarta detección parcial.

## 2. Promedio de numeradores y coste del factor común

En $[P,2P]$ escribo $L=\log P$, $D=\log L$, $X=P^{0,999}$, $Y=P^{1/20}$, $\mathcal T=\mathbb P\cap(Y,2Y]$ y $\gamma=3/1000$. Uso el teorema de los números primos solo en su forma clásica de recuento en un intervalo de razón dos, con $\gg Y/L$ y $\gg X/L$ primos en las dos escalas.

**Reproducción de (7)–(8).** Con $c_l$ soportados hasta $B$, al agruparlos por residuos en $C_a$ módulo $p$, la suma de cuadrados sobre caracteres no principales es
$$
 (p-1)\sum_{a\ne0}|C_a-\overline C_{\rm un}|^2
 \le p\sum_a|C_a-\overline C_{\rm todos}|^2
 =\sum_{b=1}^{p-1}\Big|\sum_l c_l e(bl/p)\Big|^2,
$$
donde las barras en $C$ denotan medias. Se minimiza primero sobre constantes en las unidades. Las fracciones están separadas por $1/(4P^2)$. Para $A(t)=\sum_l c_l e(lt)$, se cobra en cada centro la media de $|A|^2$ en un arco de esa longitud y la integral de $2|A A'|$ allí. Sumando, la segunda partida es $\le4\pi B\sum|c_l|^2$ por Cauchy y Parseval. Es (8), sin necesidad de prohibir los $l$ divisibles por $p$.

Para los productos ordenados de 40 primos de $\mathcal T$, $B\le2^{40}P^2$, $\sum c_l=|\mathcal T|^{40}$ y $c_l\le40!$ aun con repeticiones. La suma de momentos de orden 80 de las medias de caracteres es $\ll P^2/|\mathcal T|^{40}\ll L^{40}$. Una sola infracción por primo aporta más de $P^{-80\gamma}$, de modo que se pierden $O(P^{0,24}L^{40})=o(P/L)$ primos.

**Precisión sobre el dos.** Para el resto de los primos defino
$$
 H_p(y)=\mathbb E_{t\in\mathcal T} z_{p,t/y}-z_p,\qquad
 z_p=(p-1)^{-1}\sum_{a\ne0}z_{p,a},\qquad 0\le z_{p,a}\le1 .
$$
Por Parseval en las unidades, cada coeficiente no principal se multiplica, salvo conjugación o inversión de índice, por una media de carácter de módulo $\le P^{-\gamma}$. El coeficiente constante se anula. Como $y\mapsto y^2$ tiene a lo sumo dos preimágenes,
$$
 \mathbb E_y |H_p(y^2)|^2
 \le 2\mathbb E_y |H_p(y)|^2
 \le 2P^{-2\gamma}\operatorname{Var}_{a\ne0}(z_{p,a})
 \le \tfrac12 P^{-2\gamma}.                                      \tag{R1}
$$
La última desigualdad usa $\mathbb E z^2-z_p^2\le z_p(1-z_p)$. El carácter cuadrático está incluido aunque su cuadrado sea constante. El primer factor dos de (R1) sí es alcanzable. Para $p=5$, menú $\{1,2\}$ y $z=1_{\{1,2\}}$ salen $1/4$ a la izquierda y $1/8$ antes de duplicar a la derecha. Los 143 casos del §9 del autor se refieren a este cociente. Interpretar que son necesarios dos delante de $P^{-2\gamma}$ sería falso. Los menús finitos tampoco presuponen (7).

Incluso con la cota más holgada del autor, a lo sumo $2pP^{-\gamma}$ residuos dan error mayor que $P^{-\gamma/2}$. Los primos $\ell\in[X,2X]$ son residuos distintos y no nulos pues $2X<P$ eventualmente. La fracción mala es $O(P^{-0,002}L)$. Promediar el **número** de primos malos en $P'$ sobre $\ell$ permite elegir un solo $\ell$ y conservar $(1-o(1))|P'|$ de cualquier conjunto de $\gg P/L$ primos. Esto prueba (9) para la tabla fijada.

## 3. Criba de (10) y exclusión de enteros designados

Fijo $k\ge1$ y $S\subseteq\{0,1\}^k$ antes de $P\to\infty$. Pongo $m_0=2^k$, $w_0=\sqrt L$, $W=\prod_{p\le w_0}p=P^{o(1)}$, $z=P^{1/D^2}$ y
$$
 M=\left\lfloor\frac{P}{100k L^2 W\ell}\right\rfloor
    =P^{1/1000+o(1)},\qquad
 U_0=\prod_{w_0<p\le z}(1-1/p)\asymp D^3/L .
$$
Aquí $U_0$ es la densidad de criba. Por Mertens, $W/\varphi(W)\asymp D$. Quitar $P/(10L^2)$ por extremo pierde $o(P/L)$ candidatos. Hay una clase reducida $c\bmod W$ con $\gg P/(\varphi(W)L)$ primos retenidos. Elijo $j$ uniforme donde $P\le c+Wj\le2P-kW\ell M$ y los $3k$ valores $x_i^a$, $a=0,1,2$, uniformes en $\{1,\ldots,M\}$, todos independientes entre sí y de $j$. El intervalo de $j$ tiene $\asymp P/W$ enteros, más de $M$. Cada desplazamiento de $c+Wj$ por $W\ell\sum_i x_i^{a_i}$ está entre cero y $kW\ell M\le P/(100L^2)$. Para cada elección fija de los $x$ cada forma $L_a$ recorre los primos retenidos una vez en $j$. Por eso la indicadora normalizada $f$ de esos primos tiene media $\gg W/(\varphi(W) L U_0)\gg D^{-2}$. La indicadora normalizada $\nu$ de los supervivientes de la criba la mayora. Ambas normalizaciones dividen por $U_0$.

**Promedio de las formas.** Para dos índices distintos de $\{0,1,2\}^k$, la columna de $j$ y la de una variable que solo usa uno dan determinante $\pm W^2\ell$. Es invertible para todos los primos de la criba porque $\ell>z$. En una caja uniforme módulo $p$, si se miran $m$ formas distintas, la probabilidad $\rho_p$ de algún cero está entre $m/p-\binom m2/p^2$ y $m/p$. Para $r$ producto de primos distintos de la criba, la probabilidad de que cada uno divida alguna forma es $\prod_{p\mid r}\rho_p+O_k(r/M)$ por el resto chino. Cada variable entera tiene al reducir módulo $r$ error de variación total $O(r/M)$ o menor. Se suma sobre $3k+1$ variables, antes de aplicar las formas. Así la presencia de $\ell$ reduce $M$ una vez y no multiplica de nuevo el error.

Los órdenes consecutivos $J,J+1$, $J=\lceil C_kD\rceil$, encierran por Bonferroni la probabilidad de que no ocurra ningún cero. Cada $r$ aparece una sola vez, así que se paga $O_k(z^{2(J+1)}/M)=P^{-1/1000+o(1)}$. Para variables independientes con las mismas probabilidades locales la distancia de los truncamientos cumple
$$
 \sum_{\substack{\mathcal D\subseteq\{p:w_0<p\le z\}\\|\mathcal D|=J+1}}\prod_{p\in\mathcal D}\rho_p\le\frac{(\sum_{w_0<p\le z}\rho_p)^{J+1}}{(J+1)!}
 \le\left(\frac{O_k(D)}{J+1}\right)^{J+1}
 \le L^{-3^k-3}
$$
con $C_k$ suficientemente grande. Al dividir por $U_0^m$ los dos errores son $o_k(1/w_0)$. El producto de los factores $(1-\rho_p)/(1-1/p)^m$ es $1+O_k(1/w_0)$ por la suma de $O_k(p^{-2})$. Se obtiene para toda subfamilia la media $1+O_k(1/w_0)$ de las mayorantes, incluida la vacía.

**Retirada.** Tras intercambiar variables para situar en cero la esquina distinguida, acoto $|\mathbb E[(\nu(L_0)-1)\prod_{a\in\mathcal E} f(L_a)]|$ para cualquier conjunto $\mathcal E$ de otras esquinas. Al duplicar $x_i^0$, sea $A$ el producto de los factores cuyo índice lleva un uno en $i$, y $B$ el resto. $A\ge0$ y no depende de $x_i^0$. Antes de abrir el cuadrado uso
$$
 |\mathbb E AB|^2\le (\mathbb E A)\,
        \mathbb E[A|\mathbb E_{x_i^0}B|^2]
 \le O_k(1)\,\mathbb E[A_\nu|\mathbb E_{x_i^0}B|^2],
$$
donde $A_\nu$ cambia cada $f$ por $\nu$. El primer factor se acota en la caja entera, sin condicionar $j$. Las copias distinguidas no pasan por $A$. Al abrir el cuadrado cada cero tratado se sustituye por cero o dos, y cada uno se conserva sin duplicar en ese paso. Cambiar todos los doses por ceros recupera el índice inicial. Los descendientes de un mismo índice se distinguen por sus elecciones de copia. Tras $k$ pasos hay $m_0$ centrados distintos y los demás son mayorantes porque cada índice restante tenía algún uno. Las constantes se cancelan al expandir por $(1-1)^{m_0}$. Queda $O_k(w_0^{-1/m_0})$ tras extraer raíces.

En el cubo completo, condicionando $j$ y las primeras $k-1$ parejas de variables, la última pareja independiente da el cuadrado de una media en una copia. Jensen lo minora en promedio por el cuadrado de la media del cubo menor con esa copia común. Inducción para cada valor común y Jensen en él y en $j$ dan $\mathbb E\prod f(L_a)\ge(\mathbb E f(L_0))^{m_0}$. Retirar una esquina cuesta como máximo el error anterior, pues se la mayora por $\nu$ y se reemplaza $\nu$ por uno. Como $w_0^{-1/m_0}=o_k(D^{-2m_0})$, resulta
$$
 \Pr(L_\omega\text{ retenido para todo }\omega\in S)
       \gg U_0^{|S|}D^{-2m_0}.                                       \tag{R2}
$$
Una esquina adicional prima pasa la criba, luego el coste conjunto con las de $S$ es $O_k(U_0^{|S|+1})=o_k(U_0^{|S|}D^{-2m_0})$. En $q=L_0$, $b_i=W(x_i^1-x_i^0)$ se tiene $|b_i|\le WM\le P^{1/1000}$. Para cada relación no trivial prohibida, una variable queda determinada por las otras. La unión cuesta $O_k(P^{1/4000}/M)=P^{-3/4000+o(1)}$, también despreciable. Así queda (10) incluso en los casos $S$ vacío y completo.

**Excepciones adicionales de (20).** Si un conjunto $E_0$ del bloque se fija antes de elegir $c$, puedo exigir además que las esquinas compuestas eviten $E_0$ cuando $|E_0|\le P/L^{m_0+3}$. Si $\kappa>0$ es una constante suficientemente pequeña, las clases con al menos $\kappa P/(\varphi(W)L)$ candidatos reúnen $\gg P/L$ de ellos. Como cada clase contiene $\le 2P/W$ enteros, hay $\gg W/L$ clases así. Alguna contiene $O(|E_0|L/W)$ excepciones. En esa clase, para variables $x$ fijas, la inyectividad en $j$ da probabilidad $O(|E_0|L/P)$ de caer en $E_0$ por esquina. El coste total $O_k(L^{-m_0-2})$ es de orden menor que (R2), aun con la pérdida en $D$. El argumento resta probabilidades **sin condicionar en el éxito** de las esquinas primas.

## 4. Frecuencias y orden de la selección en (11)–(14)

Para $S$ no vacío, todos los $q_\omega$ son congruentes módulo $\ell$ con un primo mayor que $\ell$. Llamo $v$ a la inversa de $q$ módulo $\ell^2$, para distinguirla del numerador del vértice cero. Si $h_\omega=\sum_i b_i\omega_i$, multiplicar por $q+\ell h_\omega$ da
$$
 (q+\ell h_\omega)(v-\ell v^2 h_\omega)
       \equiv 1+\ell v h_\omega(1-qv)\equiv1\pmod{\ell^2}.
$$
Para $t$ primo que no divide a ningún vértice, sea $a_\omega\equiv t/\ell^2\bmod q_\omega$ entre 1 y $q_\omega-1$. Es una unidad. Entonces $(a_\omega\ell^2-t)/q_\omega\equiv-tv+\ell tv^2h_\omega\bmod\ell^2$. Esta es (12) con las pendientes de (11). El error $t/(q_\omega\ell^2)\ll P^{-2,948}$ es $o(1/n)$ en $n^u/2\le P\le n^d$ porque $2,948>e$.

Para un carácter fijo no trivial de las $k+1$ ondas, el numerador sobre $\ell^2$ es $-l_0tv+\ell tv^2\sum_i l_i b_i$. Si $l_0\ne0$, no es múltiplo de $\ell$ eventualmente. Si $l_0=0$, la suma de los $l_i b_i$ es no nula por (10) y de módulo $<\ell$. La media del carácter es por tanto $O(\ell^2/n)=o(1)$. Por aproximación trigonométrica hay convergencia a Haar producto, uniforme en las elecciones para cada función continua fija y $k$ fijo. También sirve para funciones acotadas con discontinuidades en un conjunto de medida nula y después de retirar $o(n)$ sitios. Las combinaciones de un número fijo de funciones con coeficientes acotados, aun variables, se tratan término a término.

**Orden del autor.** Fijados $\epsilon\in(0,\mu/4)$ y $z=|\beta|^2$, la media recíproca de $z_p$ es al menos $\mu_n(z)\ge\mu-\epsilon$ eventualmente. Los primos con $z_p\ge\mu-2\epsilon$ tienen masa recíproca al menos $\epsilon s$, usando $z_p\le1$. Alguno de $O(\log n)$ bloques diádicos contiene $\gg P/\log P$ de esos primos, con las constantes de densidad fijas. El orden es tabla, bloque, $\ell$ y $P''$ por (9), cubo por (10), y solo entonces $t$. Fuera de a lo sumo $O_k(\log P)$ divisores primos de los vértices, todos los $t$ son admisibles, a coste $o(1)$ en las medias. Se promedia (9) en las esquinas de $S$ y se toma un $t$ que alcance la media, lo que da (13). La elección del cubo no se condicionó en esos $t$. En §7 doy un ejemplo en que una media favorable del cubo ya fijado no implica el acierto simultáneo.

En una esquina prima, $N$ veces el error angular tiende a cero y el pico propio vale $1+o(1)$. Si la esquina es compuesta, su fracción reducida dista al menos $1/(2n^{2d})$ de cada centro, por diferencia de fracciones de denominadores $\le2n^d$ y $\le n^d$. Tras el desplazamiento aún queda $\gg n^{-2d}$. Aplicar §1 da $m(\xi_\omega)=\beta_{q_\omega,a_\omega}+o(1)$ en $S$ y $o(1)$ fuera. Así se obtiene (14) para $|m|^2$ y, haciendo la selección con $z=\beta\in[0,1]$, para $m$.

## 5. Positividad, normas y bordes en (3), (4) y (15)–(18)

Con los signos $\sigma_\omega=(-1)^{\sum_{i<k}\omega_i\omega_{i+1}}$ tomo $S=\{\sigma_\omega=1\}$. En la recurrencia de Rudin y Shapiro del autor, el segundo polinomio tiene los coeficientes del primero multiplicados por $(-1)^{\omega_i}$ en el paso $i$. De ahí por inducción el producto de signos entre bits vecinos. Por el paralelogramo la suma de cuadrados de módulos del par es $2m_0$. Así $|R_k|\le\sqrt{2m_0}$ y $\bigl|2\,|S|-m_0\bigr|\le\sqrt{2m_0}$ por evaluación en unos.

Con $z_0=e(\xi x)$, $z_i=e(\xi_i x)$ y $z^\omega=\prod_i z_i^{\omega_i}$, pongo
$$
 f=\frac{z_0R_k}{\sqrt{2m_0}},\qquad
 Y=\frac{z_0\prod_{i=1}^k(1+z_i)}{\sqrt{m_0}},\qquad Z=\operatorname{Re}Y .
$$
Se tiene $|f|\le1$. En $J_{2N}$ el operador $S_*=T^*T$ actúa sobre cada onda como en la recta completa porque su radio es $\le2(N-1)$. En la variante de símbolo real no negativo uso $S_*=T$ en $J_N$. Basta que la tabla sea real no negativa, sin simetría en los numeradores. La convolución puede ser compleja. La fórmula (14) y la desaparición de las esquinas negativas dan (15). El coste de los $O(N)$ sitios de borde en las correlaciones es $O_k(\sqrt{N/n})$ por la acotación de $Y$ para $k$ fijo y $\|S_*\|_{2\to2}\le1+o(1)$ en la recta.

Por ortogonalidad en el toro y (13),
$$
 c_n=\operatorname{Re} E\overline Y S_*f
      =\frac{\sum_{\omega\in S} z_{q_\omega,a_\omega}}{m_0\sqrt2}+o(1)
      \ge\frac{|S|}{m_0\sqrt2}(\mu-2\epsilon)-o(1).
$$
En la variante se usa el límite inferior de $\mu_n(\beta)$. Para verificar (17) sin hacer real el operador, fijo las variables salvo la portadora $w=z_0$. Si $A,B$ son las dos amplitudes complejas, la simetría $w\mapsto-w$ da
$$
 \int (\operatorname{Re}(w A))_+\,w B
 =\tfrac12\int \operatorname{Re}(w A)\,wB
 =\tfrac14\overline A B,
$$
porque $\int w^2=0$. Asimismo $\int(\operatorname{Re}(w A))_+^2=|A|^2/4$. En consecuencia $\operatorname{Re} E Z_+S_*f=c_n/4+o(1)$ y $E Z_+^2=1/4+o(1)$. La portadora independiente importa, como muestra $w=A=B=1$ sin promediar. Por producto e integración de $|1+e(t)|=2|\cos(\pi t)|$ se obtienen $E|Y|^2=1+o(1)$ y $E|Y|=\lambda^k+o(1)$, $\lambda=2\sqrt2/\pi<1$.

Retengo en el interior $|Y|\ge1$ para la señal compleja y $Z\ge1$ para la positiva. En cada caso el soporte cuesta $\le\lambda^k+o(1)$ por Markov y la energía retirada $\le\lambda^k+o(1)$ por la cota puntual del cuadrado descartado por $|Y|$ y el borde. Las dos normas conservadas son positivas si $\lambda^k<1/4$ y $n$ es grande. Sus cotas superiores respectivas son $1+o(1)$ y $1/2+o(1)$. El coste en la correlación es $\le\lambda^{k/2}+o(1)$ por Cauchy. Tras normalizar, las minoraciones de $U,L^+$ son al menos $c_n-\lambda^{k/2}-o(1)$ y $c_n/2-2\lambda^{k/2}-o(1)$ para $k$ grande. Elijo $h\in(0,1)$, $\epsilon$ y luego $k$ fijo grande con $\lambda^k<h$. Primero tomo límite inferior en $n$, después $k\to\infty$ y al final $\epsilon\downarrow0$. Esto da exactamente las dos constantes de (3).

**Producto y borde en (18).** El operador antilineal $Cf(x)=\overline{f(n+1-x)}$ es isométrico en la recta y conserva $I,J_N$ y el tamaño de los soportes. Se cumple $T^*=CTC$, de modo que $\|T^*\|_r=\|T\|_r$ en el mismo exponente y $U(T^*,N,h)=U(T,N,h)$. Hölder sobre $\le hn$ sitios da
$$
 U(T^*T,2N,h)\le h^{1/2-1/r}\|T\|_r^2 .
$$
Contradice cualquier subsucesión de normas acotadas al tomar $h$ fijo suficientemente pequeño. Es (4).

En $J_{2N}$ solo se consulta $1_{J_N}Tf$. La parte de módulo $>B$ en ese interior ocupa $\le 2n/B^2$ sitios por Parseval para $n$ grande, luego su norma cuadrática normalizada es $\le U(T,N,2/B^2)$. Al aplicar $T^*$ se pierde a lo sumo un factor $1+o(1)$. El resto cuesta $\le B U(T,N,h)$ al recortar la salida final. Esto verifica (18). Con integrabilidad uniforme, eligiendo primero $B>2$ grande y luego $h$ pequeño ambas partidas tendrían suma de límite superior menor que $\mu/(2\sqrt2)$, en contradicción con (3). No se pidió integrabilidad a la salida fuera de $J_N$.

## 6. Exigencia sobre los compuestos en (19)–(21)

Supongo ahora soporte $[-n,n]$ y norma de convolución $\le M_r$ en $\ell^r$, $2<r<\infty$ fijo, sin hipótesis triangular. El símbolo de prueba es $\psi=\operatorname{Re}[\eta(m-\int m)]$ con $|\eta|=1$ común por bloque o $\psi=|m|^2-\int|m|^2$. Las ondas sobre intervalos crecientes dan $\|m\|_\infty\le M_r$. La primera convolución es la semisuma del operador rotado y su adjunto, restando la constante. La segunda usa el producto con el adjunto. Sirven radio $2n$ y cota $C_0=2\max(M_r,M_r^2)$ para la norma y para $\|\psi\|_\infty$. El caso nulo no alcanza (19). Multiplicando el polinomio de Laurent por la potencia $2n$ queda un polinomio ordinario de grado $\le4n$. Por el máximo en el disco y en el polinomio recíproco, su módulo es $\le C_0\max(1,|z|^{4n})$. En los círculos de radio $1/(4n)$ centrados en la circunferencia unidad es $\le e C_0$. Cauchy da $\|\psi'\|_\infty\ll n C_0$, incluido el factor retirado. Así (12) cuesta $o(1)$ aquí.

Sea $b>0$ fijo y haya $\gg P/\log P$ primos con media de $\psi$ sobre todos los numeradores al menos $b$. Al quitar el cero y renormalizar se pierde $O(C_0/P)$. Aplico (9) a $(\psi+C_0)/(2C_0)$ en las unidades primas. Fijo $b'<b$. Si en una subsucesión hubiera $\le P/L^{m_0+3}$ denominadores compuestos con **alguna fracción reducida** de valor $>b'$, tomo precisamente esos denominadores como $E_0$ en §3. La elección de clase se hace después de conocerlos. Por §4 se obtiene un mismo $t$ con media de $\psi$ en $S$ al menos $b-o(1)$. Fuera de $S$ todas las fracciones son reducidas con denominador compuesto fuera de $E_0$, de modo que se tiene la cota superior $b'$ en cada una.

Extiendo la entrada de §5 a $[1-2n,3n]$ con las mismas ondas y la anulo fuera. Son exactamente $5n$ sitios, suficientes para toda la salida en $I$. Por ortogonalidad y (12),
$$
 \operatorname{Re}E\overline Y S_\psi f
   =\frac{\sum_\omega\sigma_\omega\psi(a_\omega/q_\omega)}{m_0\sqrt2}+o(1)
   \ge\frac{b|S|-b'(m_0-|S|)}{m_0\sqrt2}-o(1).
$$
Esta es (21). Por Hölder el límite superior para $k$ fijo es a lo sumo
$$
 5^{1/r}C_0\,\rho^k,\qquad
 \rho=\left(\int_{\mathbb T}|(1+e(t))/\sqrt2|^{r'}\,dt\right)^{1/r'},
 \quad r'=r/(r-1).
$$
Se tiene $\rho<1$ por concavidad estricta de la potencia $r'/2$ y media cuadrática uno. Se fija un $k$ suficientemente grande para que esta cota sea menor que el miembro derecho de (21) sin el error, que tiende a $(b-b')/(2\sqrt2)$. Basta ese único $k$, con $C=2^k+3$, para excluir la subsucesión. Así se obtiene el recuento estrictamente mayor de (20). El argumento también serviría con $r' =1$ si se admitiese $r=\infty$.

Para el enlace con [B-270, (1) y (3)](../../packets/multiplicador_primos/informe.md), una suma recíproca de módulos separada de cero, con sumandos interiores acotados y $s=O(1)$, da masa fija de primos por encima de un umbral fijo. Dividir los argumentos en sectores de anchura $\le\pi/2$ y rotar el más pesado produce una única $\eta$ y proyección real positiva de tamaño fijo. Se extrae el bloque por §4. En (3) de B-270, la integral de energía es $o(1)$ y el cero suma $O(\sum_p 1/p^2)$, por lo que funciona directamente la prueba de energía positiva. El caso de una discrepancia negativa de energía usaría el símbolo de signo opuesto. La obligación sobre compuestos no construye ni descarta por sí sola el operador general.

## 7. Control de autor, falsación y reproducción

**Programa de autor.** La cuenta de 108 pasos usa la identidad de §1 con permutaciones de tres pasos positivos. El factor que multiplica el máximo de distancias es la suma de las cotas triangulares de las diferencias. En las 44 proyecciones, si $A$ y $B$ son las energías aditiva y multiplicativa sin constantes, $(p-1)A-pB=((p-1)C_0-\sum_{a\ne0}C_a)^2$ para las entradas reales ensayadas. La cuenta doble de las 438 varianzas expande el cuadrado de la suma sobre $t$ y cambia $a$ por $a/t$. La única precisión es la de (R1).

En el cubo de base $2000464759$, factor $15000017$ y saltos $(6,24,96)$, comprobé los signos, la primalidad por división y las identidades de fase. Los dos compuestos son $2450465269=7\cdot350066467$ y $3800466799=4801\cdot791599$. Para $Q_*=\max q_\omega$, si el error angular es $e_*<1/(2Q_*^2)$, se puede añadir como referencia el centro de la esquina compuesta. El $j$-ésimo otro centro dista al menos $j/(4Q_*^2)$ de la onda. Para $j=1$ se usa $Q_*^{-2}-e_*$ y para $j\ge2$ se usa $j/(2Q_*^2)-e_*$. La cola completa cuesta a lo sumo $8Q_*^4/N^2$. En la esquina prima el centro propio cuesta en error $\le(7Ne_*)^2/2$ por $1-\cos t\le t^2/2$. Es lo que el programa contrasta con $1/100$ para $N=50Q_*^2$, $n=10N$, $t=2,3,5$. Las relaciones de ese ensayo se prueban hasta coeficientes de módulo tres. Los tamaños finitos comprueban identidades y el error angular, sin modelar todas las escalas asintóticas. El mutante del autor cambia la pendiente y falla en $q_\omega=2090464861$, $t=2$, $a_\omega=25743403$.

**[Control de esta lectura](control.py).** Uso enteros y fracciones, sin importar el verificador de autor. Para cada vértice calculo la fase $r_\omega=-t/q_\omega\bmod\ell^2$ por separado y verifico su afinidad desde la base y las aristas simples. Recupero $a_\omega$ dividiendo $r_\omega q_\omega+t$ por $\ell^2$. Además de las 24 pruebas del cubo del autor se obtienen los siguientes contrastes.

* En $[19000,38000]$, con $\ell=307$, tomo la tabla indicadora de los cuadrados no nulos por primo y el menú $\{11,13\}$. Cada primo de los dos cubos siguientes tiene media exacta $1/2$ tanto en la tabla como en el menú. Para $q=20963$, $b=(2,-6,18)$, los seis primos de $S$ en orden binario son $20963,21577,19121,26489,27103,25261$. Con $t=11$ hay cinco aciertos y con $t=13$ solo uno. Ningún $t$ del menú acierta todas las esquinas de ese cubo. Para $q=19121$, $b=(6,24,20)$, se obtienen seis y cero, respectivamente. Cambiar el cubo permite aquí acertar a la vez con $t=11$. Estos son dos ensayos algebraicos de (13) y del orden del anexo A.
* En el primer cubo el programa añade $t=5$ antes de retirar divisores. El mutante revisa solo las esquinas primas y deja pasar ese $t$. En la esquina compuesta $19735$ se obtiene $1030/19735=206/3947$, con $3947$ primo. Se pierde precisamente el denominador compuesto requerido en (14) y (20). La verificación de la fracción reducida detecta el error en los dos intérpretes.
* Al calcular directamente las dos medias de cuadrados de (R1), en 143 de los 438 casos la primera excede la segunda sin el factor dos. La mayor primera media fue $5/16$. Los 1092 recuentos de pares de valores de formas incluyen el caso prohibido $p=\ell$, que concentra las parejas en la diagonal.
* Con $P=5000$, $W=30$, $\ell=7$, $M=3$, $k=2$, tres esquinas primas retenidas en $[6260,8740]$ y la cuarta compuesta, se exige que las cuatro sean distintas. El conjunto $E_0=\{6973,7543,8143\}$ bloquea los 16 éxitos de la clase 13 y deja los 80 de la clase 19. El programa comprueba además la cota por el número de elementos prohibidos de la clase para cada desplazamiento fijo. Elegir una clase cualquiera antes de conocer $E_0$ no justifica la estimación de §3.
* En las cuatro raíces de la unidad por variable, incluidas las cuatro portadoras, se verifica el paralelogramo, el producto complejo de (17), los signos de (16) y (21) y la cota de recorte discreta. La media unidimensional del módulo normalizado en la malla es $(2+\sqrt2)/4<7/8$. Las sumas firmadas con el doble de los pesos de las dos filas del primer cubo y pesos cero o uno en los compuestos son $10,8,2,0$. Se añade una tabla de 32 pesos de ambos signos. Con un núcleo asimétrico en 29 sitios, la salida del producto coincide en $J_{2N}$ al truncar la salida intermedia a $J_N$, pero discrepa en seis sitios al ampliar la comparación a $J_N$.
* Para el anexo B se comprueban 356 proyecciones con módulos entre 2 y 90 por inclusión y exclusión sobre divisores. Para cada divisor se agrupan los coeficientes por residuos, se usan en la cuenta multiplicativa solo los de unidades del módulo original y se retiran los caracteres inducidos por Möbius. En otras 321 pruebas de caracteres cuadráticos inducidos se contrasta la suma directa con el desarrollo sobre divisores. En 167 cambia el valor si se ignora la restricción a unidades. El máximo de raíces de uno es ocho, ya alcanzado módulo 24.

**Ejecución.** Python 3.12.14 en esta copia. Para cada programa los cuatro modos dieron códigos 0, 10, 0, 10. Las salidas coinciden byte a byte entre intérpretes para el mismo modo, sin errores en la salida de diagnóstico. Se impuso un máximo por ejecución de ocho segundos y 2 GiB de espacio de direcciones. La primera serie conjunta terminó en menos de un segundo por modo y con menos de 20 MiB de memoria residente máxima de los hijos. Desde la raíz se comprobaron los dos paquetes, el control público y las diferencias. El paquete del autor tiene recibo y esta lectura se comprobó sin recibo.

~~~sh
a=research/packets/ventanas_farey
r=research/reviews/lectura_ventanas
for p in "$a/verificar.py" "$r/control.py"
do
    python3 "$p"
    python3 "$p" --self-test
    python3 -O "$p"
    python3 -O "$p" --self-test
done
python3 tools/verification/packet_gate.py check --packet-dir "$a" --allow-no-receipt --strict-warnings
python3 tools/verification/packet_gate.py check --packet-dir "$r" --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
~~~

~~~text
CONTROL_OK vértices 16 16 24 varianzas (438, 143, '5/16') pares 1092 clases {13: (16, 0), 19: (80, 80)} correlaciones [10, 8, 2, 0] bordes 6 proyecciones 356 inducidos (321, 167, 8)
VIOLATION: t 5 fracción 1030 / 19735 denominador reducido 3947
~~~

## 8. Procedencia, huellas y relevo

El orquestador produjo B-274 en el lote 135 y atribuye la discusión del polinomio de prueba al agente de B-272. Las ideas de criba y de señal positiva vienen de B-273. No se usa un teorema de B-272. Cotejé los dos objetos del relevo de B-274, las siete fuentes de la tarjeta y las fuentes auxiliares siguientes con la base, HEAD y main mediante git show. La única diferencia de la reserva a esta cabeza es la asignación del catálogo. Huellas SHA-256, incluyendo al final el nuevo control.

~~~text
ce84edb4d1776f3ca590d52848c2c8b42ebaf87ef2fa2065c15166713ebafdb5  research/packets/ventanas_farey/informe.md
50e40dfc0bbec03c3ec3a622215d940d9666e0f7c81215ea718becf15811501b  research/packets/ventanas_farey/verificar.py
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
ef80960b4e33fc2145db74419e3caf2f64b6187d0380ab49c85000a0938d8ddb  research/packets/energia_breve/informe.md
ad215fc288f837c48631e63f23d20718a6be0bee9d68bbcad8be0358abd07ed9  research/packets/multiplicador_primos/informe.md
8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b  research/packets/operador_filas/alcance.md
d3d23c24f6b47c04d9f27c1900d39cb386002404f91c4ca70c4b940c583ca57d  research/packets/espectro_farey/alcance.md
be4882b62782c27791f047c6ab62c43908ed136bead1304bc7111da21dd91d21  research/packets/estructura_filas/alcance.md
81f88d9f3ecb75ee5fd60da7047aaafaa6c637a003a2defdd277507812778ed6  research/packets/energia_espectral/alcance.md
9689132968ba93d2984f281783fdf28f3b4d6dc93ebd15aa108002f1535fd1b8  research/packets/segmentos_crt/informe.md
504c43a8669967f1409c0042c0e5d58396e09545e227875e6046648623c836a6  research/packets/multiplicador_primos/alcance.md
5c9108a1a6b0245bd0b8b47778ab1518462b06ba17d8d4083a11ed727b0984a4  research/packets/energia_breve/alcance.md
74aaffe58ff2b93751488a6196bfe471dc80ca28bf63e40f2f59b8b741b9477c  research/reviews/lectura_energia_breve/informe.md
ea6f83439e28fe68f670be31b27bd903710312e015863ed80c157134a1e18d81  research/packets/energia_breve/inicial/verificar.py
b31285cd43abd35e9713bb1e3027ddf372155a529c8c6c0d083684b48c2afbd2  research/packets/energia_breve/verificar.py
6123a826fdba4a1e6b377f13b9eb498b5980bc724b4ec8b8905fdff13b9281a8  research/reviews/lectura_ventanas/control.py
~~~

Leí los informes de B-270 y B-273, el §2 de B-260, el [dictamen sobre B-273, §§1–6](../lectura_energia_breve/informe.md) en las partes pertinentes y los alcances de la tarjeta. Las firmas de los dos programas de B-273 distinguen el ensayo original de la malla y la corrección documentada. No dependo de ese ensayo ni he repetido aquí su auditoría. Los demás alcances de la tarjeta sitúan las hipótesis del problema. No se importan de ellos nuevas estimaciones. Sin red, servicios ni Lean.

**Primer paso siguiente.** Para la vía de operador fijo conviene confrontar el exceso de muestreo en primos con los promedios en múltiplos de compuestos del anexo B, previa revisión independiente de ese anexo. En la vía adaptativa queda por controlar el mínimo sobre mitades de B-273 para una señal común con la regularidad de (6) y la masa distribuida de (27). La elección del cubo tras los pesos no decide ese mínimo. No se ha construido una asignación de clases ni se ha excluido una sucesión de pérdida sublineal.

## Anexo A · Una sola aplicación con fases arbitrarias

**Resultado adicional, pendiente de revisión.** En el marco de (1)–(2), supóngase que para cierto $0<\theta\le1$ fijo
$$
      \liminf_n\mu_n(1_{\{|\beta|\ge\theta\}})>0 .
$$
Entonces para todo $h\in(0,1)$ fijo se tiene
$$
 \liminf_n U(T,N,h)\ge\frac{\theta}{2\sqrt2},\qquad
 \liminf_n L^+(T,N,h)\ge\frac{\theta}{4\sqrt2}.                       \tag{A1}
$$
También se puede usar $\theta=\sqrt\mu$ en la conclusión si $\mu=\liminf_n\mu_n(|\beta|^2)>0$. En efecto para cada $\theta<\sqrt\mu$ la hipótesis se sigue de $\mu_n(|\beta|^2)\le\theta^2+\mu_n(1_{\{|\beta|\ge\theta\}})$ y se toma supremo en las cotas. Para una selección de ceros y unos de masa fija sirve directamente $\theta=1$.

**Prueba.** Fijo $k$ y un semiancho angular $\delta\in(0,\pi/2)$. Divido los argumentos en un número fijo de sectores de ancho a lo sumo $2\delta$. Para cada $n$ escojo uno con masa separada de cero entre los pesos de módulo $\ge\theta$. Llamo $z$ a la indicadora de esa parte y $\eta$ a la rotación que centra el sector en el eje real positivo. En $z=1$ se tiene $\operatorname{Re}(\eta\beta)\ge\theta\cos\delta$. Como en §4 hay un bloque con $\gg P/\log P$ primos de $z_p\ge c>0$ con $c$ fijo. Por (9) puedo elegir un $\ell$ común con
$$
       \mathbb E_t z_{p,t/\ell^2}\ge c/2
$$
en un subconjunto $P''$ del mismo orden de tamaño. Ahora promedio en $p\in P''$ y **fijo $t$ antes de elegir el cubo**. Conservo solamente los primos para los que $z_{p,t/\ell^2}=1$, al menos $c|P''|/2$ de ellos. El conjunto $E_0$ de múltiplos de $t$ en el bloque tiene tamaño $O(P^{19/20})\le P/L^{2^k+3}$ eventualmente. Aplico §3 con estos primos, el mismo $\ell$, la $S$ de Rudin y Shapiro y esta exclusión adicional. El criterio de criba depende del tamaño del subconjunto de primos y de los límites de $\ell$. Es uniforme al reducir el subconjunto de esta manera.

Así $t$ es coprimo con **todos** los vértices y en **cada** esquina de $S$ se cumple la condición angular. (11)–(12) y la equidistribución de §4 siguen valiendo. Para la entrada $\eta f$ en $J_N$, el coeficiente de la salida después de quitar la normalización es $\eta\beta_{q_\omega,a_\omega}+o(1)$ en $S$ y $o(1)$ fuera. Por tanto
$$
 \operatorname{Re} E\overline Y T(\eta f)
    \ge\frac{|S|}{2^k\sqrt2}\theta\cos\delta-o(1).
$$
La identidad de la portadora de §5 vale para amplitudes complejas. El recorte y la normalización de allí prueban (A1) tomando primero el límite inferior en $n$, luego $k\to\infty$ y al final $\delta\downarrow0$. La misma isometría $C$ de §5 conserva señales no negativas, de modo que el supremo positivo para $E|T^*g|$ coincide con el de $E|Tg|$. En el orden nuevo el cubo puede depender de $t$. El primer ejemplo de §7 explica por qué hace falta esta distinción.

## Anexo B · Promedio sobre los numeradores del compuesto

**Resultado adicional, pendiente de revisión.** En §6 con cualquiera de los dos símbolos reales $\psi$ y las hipótesis de (19), para todo $b'<b$ fijo propongo la siguiente conclusión más fuerte. Hay $C$ fijo tal que en esos bloques, eventualmente, más de $P/(\log P)^C$ denominadores compuestos $q\in[P,2P]$ cumplen a la vez
$$
 \frac1{\varphi(q)}\sum_{\substack{a\bmod q\\(a,q)=1}}\psi(a/q)>b',
 \qquad
 \frac1q\sum_{a=0}^{q-1}\psi(a/q)>b'.                                \tag{B1}
$$
En particular, aplicando el resultado con $(b+b')/2$ y usando $|\psi|\le C_0$, una proporción fija de los numeradores coprimos de cada uno de esos módulos supera $b'$. En el caso lineal la segunda media de (B1) vale $\operatorname{Re}[\eta\sum_{j\ne0,\,q\mid j}K(j)]$ por ortogonalidad. Esto proporciona una condición de muestreo en múltiplos de compuestos. No da una contradicción con la norma por sí sola.

### B.1. Criba de caracteres incluyendo módulos compuestos

Adapto (8). Si $\chi$ es un carácter primitivo módulo $a$, extendido por cero fuera de las unidades, su transformada aditiva se anula en los índices $b$ no coprimos con $a$. En efecto $e(bx/a)$ depende solo de $x$ módulo $a/(a,b)<a$. La proyección de grupos de unidades al de cualquier divisor es sobreyectiva por el resto chino. Como $\chi$ es primitivo, es no trivial sobre el núcleo de esa proyección, de modo que suma cero en cada fibra. El subespacio de caracteres primitivos extendidos está pues contenido en el de frecuencias aditivas de índice coprimo. Los cuadrados de las normas de los vectores de las dos familias ortogonales son $\varphi(a)$ y $a$ en medida de conteo. Proyectar los coeficientes agrupados por residuos, como en §2, da
$$
 \sum_{\chi\ {\rm primitivo}\bmod a}\left|\sum_l c_l\chi(l)\right|^2
 \le \frac{\varphi(a)}a
       \sum_{\substack{b\bmod a\\(a,b)=1}}
         \left|\sum_l c_le(bl/a)\right|^2 .
$$
Para $2\le a\le2P$ las fracciones reducidas se separan por $1/(4P^2)$. El mismo argumento de arcos prueba (8) para esa suma sobre **todos** los módulos en el rango y sus caracteres primitivos.

En este anexo tomo $\mathcal T$ igual a **todos los enteros** de $(Y,2Y]$, $Y=P^{1/20}$, y $\delta_0=1/10000$. Para cada entero $1\le d_0\le P^{1/200}$ pongo $V=Y/d_0\ge P^{0,045}$. Aplico la cota anterior a los números de representaciones como producto ordenado de 50 enteros de $(V,2V]$. El soporte llega a $B=\lfloor(2V)^{50}\rfloor$, con $V^{50}\ge P^{2,25}$. El número de representaciones de $l$ es $\le\tau(l)^{49}=P^{o(1)}$ uniformemente, pues cada uno de los primeros 49 factores divide a $l$. Aquí $\tau(l)$ cuenta divisores. Para todo $\epsilon>0$, $j+1\le p^{\epsilon j}$ para todos los $j\ge0$ si $p$ es suficientemente grande, y en los finitos primos menores se admite un factor constante por primo. Multiplicar da $\tau(l)\ll_\epsilon l^\epsilon$. Así $\sum_l |c_l|^2\le P^{o(1)}\big|\mathbb Z\cap(V,2V]\big|^{50}$ y
$$
 \sum_{2\le a\le2P}\sum_{\chi\ {\rm primitivo}\bmod a}
       |\mathbb E_{V<t\le2V}\chi(t)|^{100}
 \le P^{o(1)} .
$$
Los extremos enteros no cambian la cota porque $|\mathbb Z\cap(V,2V]|\asymp V$. El número de conductores con alguna media $>P^{-\delta_0}$ en módulo para algún $d_0$ del rango es $\le P^{0,005+100\delta_0+o(1)}=P^{0,015+o(1)}$. De los conductores excepcionales $a>P^{1/40}$ retiro todos los múltiplos en $[P,2P]$. Cuesta $\le P^{0,015+0,975+o(1)}=P^{0,99+o(1)}$ módulos.

En cada módulo $q$ restante, un carácter no principal es inducido por un primitivo $\chi^*$ de conductor $a>1$ que divide a $q$. Se puede tomar el divisor mínimo por el que factorice en las unidades. Extendiendo por cero en las no unidades y usando la función de Möbius $\mu_{\mathrm M}$ se obtiene
$$
 \sum_{Y<t\le2Y}\chi(t)
  =\sum_{d_0\mid q}\mu_{\mathrm M}(d_0)\chi^*(d_0)
                    \sum_{Y/d_0<v\le2Y/d_0}\chi^*(v).                 \tag{B2}
$$
En efecto, al evaluar $\chi^*(t)$ se inserta $1_{(t,q)=1}=\sum_{d_0\mid(t,q)}\mu_{\mathrm M}(d_0)$. Si $a\le P^{1/40}$, cada suma interior cuesta $\le a$ por periodicidad y media cero. Para $a>P^{1/40}$ y $d_0\le P^{1/200}$ se usa la cota anterior de la media. Para $d_0>P^{1/200}$ basta la longitud $O(YP^{-1/200}+1)$. Hay $P^{o(1)}$ divisores. Dividir (B2) por $|\mathcal T|\asymp Y$ da uniformemente
$$
 \max_{\chi\ne1\bmod q}|\mathbb E_{t\in\mathcal T}\chi(t)|
                  \le P^{-\delta_0+o(1)}.                            \tag{B3}
$$

### B.2. Un factor común para módulos de ambos tipos

En todas las unidades de cada $q\in[P,2P]$ tomo una tabla dada $0\le z_{q,a}\le1$, de media $\bar z_q$, y la extiendo por cero. Escribo $f_q=\Pr_{t\in\mathcal T}((t,q)=1)$. La media del carácter principal en $\mathcal T$ es $f_q$. Para $y$ uniforme en las unidades módulo un $q$ no excepcional, Parseval y (B3) dan
$$
 \mathbb E_y\left|\mathbb E_t z_{q,t/y^2}-f_q\bar z_q\right|^2
                \le P^{-2\delta_0+o(1)} .
$$
En efecto primero uso $t/y$ y retiro el término principal. El paso a $y^2$ cuesta a lo sumo el número de soluciones de $x^2=1\bmod q$, que es $\le2^{\omega(q)+1}\le2\tau(q)=P^{o(1)}$, donde $\omega(q)$ cuenta los primos distintos. Por el resto chino hay a lo sumo dos raíces por potencia prima impar y cuatro en la parte de dos, pues $(x-1,x+1)$ divide a dos.

Ahora $X=P^{1-\delta_0}$. Los primos $\ell\in[X,2X]$ son distintos módulo cada $q$ y hay $\gg X/L$ de ellos. A umbral $P^{-\delta_0/4}$, el número de residuos **invertibles** malos módulo $q$ es $\le P^{1-3\delta_0/2+o(1)}$. Hay a lo sumo $O(L)$ primos adicionales que dividan a $q$. La proporción mala de $\ell$ es por ello $\le P^{-\delta_0/2+o(1)}$. Promediar sobre todos los módulos permite fijar un solo primo $\ell$ y un conjunto de excepciones $E_1$ de tamaño $\le P^{1-\delta_0/2+o(1)}$, incluidos los $P^{0,99+o(1)}$ retirados. Para cada $q\notin E_1$ en el bloque se cumple
$$
 (q,\ell)=1,\qquad
 \left|\mathbb E_t z_{q,t/\ell^2}-f_q\bar z_q\right|
                   \le P^{-\delta_0/4}.                              \tag{B4}
$$
Se aplica a la tabla $z_{q,a}=(\psi(a/q)+C_0)/(2C_0)$ en las unidades. Si hay (19), se puede tomar $C_0>0$.

### B.3. Promediar el contraste firmado en el cubo

Para que los $t$ no invertibles cuesten poco incluso en los compuestos, tomo en §3
$$
 w_0=L/\sqrt D,\qquad z=P^{1/D^2},\qquad
 W=\prod_{p\le w_0}p,\qquad
 M=\left\lfloor P/(100k L^2 W\ell)\right\rfloor .
$$
Por Chebyshev $\log W=O(w_0)=o(L)$. Se mantienen $U_0\asymp D^3/L$, $W/\varphi(W)\asymp D$, $\ell>z$, y ahora $M=P^{\delta_0+o(1)}$. El error de caja pasa a $P^{-\delta_0+o(1)}$ y el de retirada sigue siendo $o_k(D^{-2m_0})$. En (10) basta prohibir relaciones con $\|l\|_\infty\le P^{\delta_0/(4k)}$, a coste $P^{-3\delta_0/4+o(1)}$. Entonces $|b_i|\le P^{\delta_0}$, suficiente para la equidistribución de §4. El error angular de (12) pasa a $O(P^{-2,9498})=o(1/n)$. Esto comprueba las modificaciones de la criba y de las fases.

En cada esquina $q_\omega\equiv c\bmod W$ con $(c,W)=1$. Para cualquier $q$ así,
$$
 1-\frac{\varphi(q)}q\le\sum_{p\mid q}\frac1p
 \le\frac{\log(2P)}{w_0\log w_0}=O(D^{-1/2}),\qquad
 1-f_q\ll D^{-1/2}+L/Y=o(1).
$$
La última cota cuenta los múltiplos de cada primo en el menú, con un error de redondeo por primo. Ambas son uniformes. En consecuencia las dos medias de (B1) difieren en $o(1)$, y para un cubo fijo se pueden retirar a la vez todos los $t$ no invertibles en alguna esquina a coste $o_k(1)$. Para los restantes valen (11)–(12) aunque $t$ no sea primo. Basta que $t<\ell$ y que sea una unidad en cada vértice.

Supongo ahora que en una subsucesión hay a lo sumo $P/L^{m_0+4}$ compuestos que satisfacen ambas desigualdades de (B1). A los primos de (19) les quito $E_1$, perdiendo $o(P/L)$ de ellos. Como exclusión de §3 uso la unión de $E_1$ y todos esos compuestos, de tamaño $\le P/L^{m_0+3}$ eventualmente. Construyo el cubo y **después** promedio el contraste firmado sobre $t$ admisible. Por (B4) y las pérdidas uniformes anteriores, en cada esquina su media de $\psi(a_\omega/q_\omega)$ difiere en $o_k(1)$ de la media en unidades del correspondiente módulo. En $S$ es $\ge b-o_k(1)$. En el complemento es $\le b'+o_k(1)$, pues al menos una de las dos desigualdades de (B1) falla y las medias difieren en $o(1)$. Por linealidad hay un mismo $t$ con
$$
 \sum_\omega\sigma_\omega\psi(a_\omega/q_\omega)
      \ge b|S|-b'(m_0-|S|)-o_k(1).
$$
No se exigen cotas individuales para ese $t$. Se repite ahora exactamente el argumento de (21) de §6. Elegir $k$ fijo por el margen y $C=m_0+4$ descarta la subsucesión. Con esto queda la propuesta de (B1) para otra revisión.
