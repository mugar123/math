# B-279 · Revisión de la aproximación por denominadores y la energía en una clase

Codex, `lectura_suave`, lote 147, 27 de diciembre de 2026 UTC. Dictamen independiente sobre el [informe del orquestador](../../packets/operador_suave/informe.md) y su [verificador](../../packets/operador_suave/verificar.py), `operador_suave`, lote 144. Las dos huellas revisadas son, en ese orden,

~~~text
2d9cb6b9d1093da9857d3ddbffe74399f7211e1ebd028ac37aa76d537fc49ec2
eb172ecd24f4f71fb24eca11b03a08e01d578729b0a9ecd40e510f4d7ae451a7
~~~

**Dictamen favorable como prueba escrita de (1)–(39)** con las precisiones de los §§5–7 de esta lectura. No encuentro una implicación inválida entre las fórmulas. En (39) se demuestra la suficiencia de la hipótesis, y esta sigue abierta para una entrada común y clases arbitrarias. También permanece abierta la condición de (2) en la recta. No hay un nuevo exponente de cobertura. Los anexos A, B y C siguientes son propuestas de este revisor, pendientes de lectura independiente. No son premisas del dictamen.

| Pasos del autor | Resultado de la comprobación |
|---|---|
| (1)–(5) | Si existe $0<h<1$ fijo con $\limsup U_n(h)<a_*$, se obtiene un corte fijo inferior a $1/e$. |
| (6)–(14) | La medida de control puede mantenerse al cambiar la portadora. Se admiten módulos locales en el rango declarado. |
| (15)–(21) | Para los períodos largos y los errores allí especificados, la masa mínima del mayorante común diverge. Interviene la suma de los supremos esenciales. |
| (22)–(30) | La potencia para la máxima raíz de la energía media por clase es la indicada, con pérdida arbitrariamente pequeña en la cota inferior y con las excepciones de (24). |
| (31)–(32) | La pérdida sublineal exigiría divergencia en masa recíproca con una misma entrada y en los residuos elegidos. |
| (33)–(36) | Un centro común produce gran amplificación simultánea sin recorte. No presenta pérdida sublineal. |
| (37)–(39) | La cola tiene la potencia y el logaritmo indicados. Se conservan la necesidad (38) y el criterio suficiente (39). |

**Ensayo y falsación.** Busqué primero un cambio de portadora que forzase una nueva medida en cada fibra y una relación aditiva con denominadores distintos que invalidase la cuenta de excepciones. En la aplicación probé a quitar una exclusión del retardo y a intercambiar el orden de las elecciones en (39). El criterio de parada era identificar la primera deducción falsa o reconstruir los pasos, sus cuantificadores y la consecuencia para el #688. La revisión abarca las diez secciones y el programa completo.

## 1. De las clases al criterio débil

Fijo $1/e<u<v<b<c<d<\alpha/2<1/2$, las familias completas de primos $A=(n^u,n^v]$, $C=(n^c,n^d]$ y un perfil continuo real $|W|\le1$, uno en $[u,v]$ y cero en $[b,\infty)$. Hay una clase por primo. Uso $I=[1,n]\cap\mathbb Z$, $N=\lfloor n^\alpha\rfloor$, $J=[N,n+1-N]\cap\mathbb Z$. Las normas locales llevan suma de cuadrados **dividida por $n$**, también en un resto de $J$. En el círculo y en los grupos finitos las medias usan masa uno. Escribo $s_U=\sum_{p\in U}1/p$, $a_n=\min(s_A,s_C)$, $a_*=\min(\log(v/u),\log(d/c))>0$. Para los límites de masas basta Mertens para primos. También sale del teorema de los números primos $\pi(x)\sim x/\log x$ por sumación parcial en intervalos de potencias fijas. Uso este último resultado clásico igualmente en $(P,2P]$ y $(D/2,3D/4]$. No hay estimación sobre intervalos de razón tendente a uno ni sobre progresiones de primos.

En (1) el coeficiente triangular en el retardo $j$ es $(N-|j|)_+/N^2$, por pares de índices. Las fracciones reducidas se separan por $n^{-2b}$, incluida la única fracción cero. En los puntos distintos de un centro, $F_N(t)\le(2N\|t\|)^{-2}$. Las distancias ordenadas después de retirar el centro más próximo son al menos $k/(2n^{2b})$ para $k=1,2,\ldots$. Vale la cota $1+O(n^{4b}/N^2)$ incluso para la suma sin pesos. En $l/p$, $0<l<p$, el centro propio tiene peso uno en $A$. En $C$ no hay centro propio y la distancia al primero es al menos $n^{-b-d}$. El error uniforme tiende a cero porque $2b<b+d<\alpha$. Así Plancherel da norma de operador a lo sumo $1+o(1)$ en $\ell^2(\mathbb Z)$.

Sean $D_U$ los grados de cada familia, $D$ la suma, $H=\{D\ge2\}$ en $I$ y $w=n^{-1}\sum_I(D-1)_+$. Entonces $|H|/n\le w$ y $n^{-1}\sum_H D\le2w$. Los términos distintos de $D_U D_V$ se cuentan exactamente en todo $I$ salvo un redondeo de módulo menor que uno por pareja ordenada. En el caso $U=V$ la diagonal quitada del producto de masas cuesta $\sum_{p\in U}p^{-2}=O(n^{-u})$ y la real en $H$ cuesta $\le2w$. Se obtiene (3). Bajo $w\to0$, el cuadrado de $a_n(D_A/s_A-D_C/s_C)$ tiene media $o(1)$ sobre $H$ porque los tres términos principales dan $a_n^2(1-2+1)$. Fuera de $H$ el módulo es $\le1$. El recorte de $f_0$ para dar $f$ incluye prolongación por cero fuera de $I$.

La componente constante de $f_0$ en la recta es exactamente cero. Los otros coeficientes del primo $p$ tienen módulos $\le1/p$, con suma de cuadrados $\le1/p$. En $J$ cabe todo el soporte del núcleo al aplicar $T$ a $1_I f_0$. Multiplicar los coeficientes por los errores en los centros deja suma de cuadrados $o(1)$. Para convertirla en media de cuadrados en $I$ uso la matriz de los caracteres. En cada fila el coste fuera de la diagonal es $\ll n^{2d-1}\sum_{k\le n^{2d}}1/k=o(1)$ por separación y la suma geométrica. Basta $2|xy|\le |x|^2+|y|^2$ en los productos cruzados. Tras pagar el recorte por Plancherel se tiene (4). En $I\setminus J$ la misma cuenta de pares y simples en los dos tramos cuesta $O(N/n+n^{2d-1})$ para la media de $D_A^2$. En $H\cap J$ restar la constante de (4) cuesta $O(\sqrt w)$ en norma, lo que da (5).

Queda así reproducida para (1) la implicación de [B-270, §5.2](../../packets/multiplicador_primos/informe.md). Una cota estricta de (2) para algún $h$ fijo excluye cualquier subsucesión con $w\to0$. Si el mínimo de $w$ tiene límite inferior mayor que $\delta>0$, en el corte $c_0=\exp(-1-\delta)$ ambas franjas están disponibles completas. La capacidad por sitio de todos los primos de $(n^{c_0},n]$ es $\le1+\delta+o(1)$, incluido el coste $\pi(n)/n$ de los redondeos. Cubrir exigiría un exceso total por sitio $\le\delta+o(1)$, imposible por monotonía al agregar clases. Ningún corte mayor permite cubrir, luego $\limsup\varepsilon_n\le c_0$. Una cota de norma dos por sí sola no controla las colas exigidas en (2).

## 2. Un mayorante en todas las fibras

En $\mathbb Z/p^a$ la uniforme sobre múltiplos de $p^i$ tiene transformada $1_{\operatorname{den}\mid p^i}$ porque el carácter debe anular al subgrupo. Para un carácter de orden $p^s$, sumar las masas de los niveles $i\ge s$ telescopa a $p^{-st}$, incluso con $t=0$ y en el nivel $s=0$. El producto por resto chino prueba (6), pues los órdenes locales son coprimos. La proyección de una probabilidad a un divisor conserva los coeficientes de los caracteres elevados y por tanto da la probabilidad del divisor. Para $L=\operatorname{mcm}(Q,\operatorname{den}\lambda)$ la medida
$$
 \mu(y)=\sum_{x\equiv y\ (Q)}e(-\lambda x)\nu_{L,t}(x)
$$
tiene exactamente los coeficientes de (7) por multiplicación de caracteres. La desigualdad triangular precede a la proyección sin fase. Da el mismo $\nu_{Q,t}(y)$ para toda $\lambda$, aunque cambie $L$.

La función $W(-\log x)$, completada con cero en $x=0$, es continua, pues ya vale cero cerca del origen. En la aproximación uniforme por $\sum_j a_jx^j$ pueden usarse polinomios de Bernstein. En efecto la masa binomial de $|k/m-x|>\delta$ es $\le1/(4m\delta^2)$, y en el resto se usa la continuidad uniforme. El grado se fija según el error antes de elegir $n,Q,\lambda$. El término $j$ usa $t=j/\log n$. El núcleo inverso de la aproximación a (8) está dominado por $\sum_j|a_j|\nu_{Q,j/\log n}$, de masa $C_\epsilon=\sum_j|a_j|$. El error en norma dos es $\le\epsilon$ por Parseval. Para un conjunto de proporción $h$, la parte acotada cuesta $C_\epsilon\sqrt h$. Este paso no identifica el símbolo de la recta con la tabla exacta de órdenes.

En (9) proyecto los centros módulo $1/Q$. La separación de las clases diferentes es $\ge1/(Qn^{2b})$ al escribir la diferencia con denominador común $Qqq'$. El centro ajustado $\lambda$ y el desplazamiento $\delta=\xi-\lambda$, $|\delta|\le1/(2Q)$, se eligen una sola vez por fibra. Si falta $\lambda+l/Q$, su peso es cero. Otro punto de esa clase queda a distancia $\ge1/(2Q)$. Otra clase queda a distancia $\ge1/(2Qn^{2b})$ por la elección más próxima y la desigualdad triangular. Se cobra el primer centro restante con esta última cota y los demás por la separación en el círculo completo. Resulta $O((Qn^{2b}/N)^2)$ uniformemente, incluso en los empates. Hay una selección medible por tratarse de listas finitas. Multiplicar la aproximación de (8) por $F_N(\delta)$, común a todos los índices y entre cero y uno, prueba (10).

Para $\theta\in[0,1)$, transformar en $y$ el vector $f_\theta(y)=\sum_z f(y+Qz)e(-\theta(y/Q+z))$ produce $\widehat f((\theta+l)/Q)$. Por Parseval en $z$ su norma en $L^2(d\theta)$ es $V_f(y)$. La identidad se prolonga por densidad a las salidas $\ell^2$. Al aplicar el símbolo aproximado, se toma primero el módulo de la convolución finita en $y$, después la norma en $\theta$. Solo porque el mismo $\rho_Q$ domina en todas las fibras se obtiene (11). Recíprocamente, para entradas en el residuo cero, $f_\theta(0)$ recorre un conjunto denso de $L^2$ y (11) obliga a que el supremo esencial del coeficiente en $y$ sea $\le\rho_Q(y)$. Así (15) es exactamente la masa mínima en el sentido de (11). Para ver el orden de las operaciones, en $Q=4$ usemos las tablas $e(-jl/4)$ en los cuatro cuartos consecutivos $j$ del intervalo de $\theta$. Cada núcleo es una masa unitaria en $j$. El supremo de las masas es uno y la masa de los supremos es cuatro.

Para una entrada acotada en un intervalo de $M$ sitios se tiene $V_f\le\sqrt{M/Q+1}$. La parte de error se estima en toda la recta antes de dividir por $\sqrt M$, de donde (12). En cada intervalo local se puede truncar la entrada al ampliado de longitud $M_i+2N$ por el soporte de **$T$**. No hace falta soporte acotado para $T^\natural$. Al sumar las cotas locales por la desigualdad triangular en el índice $i$, las sumas correspondientes son $\le3n$ y $\sum_i(M_i+2N+Q_i)|B_i|/Q_i\le (3+n^\eta/N)nh$. Esto da (13), incluso con elección posterior al conocer la señal. Para (14) una modulación periódica usa una sola tabla en $J$. El error se estima por su norma dos en el grupo y el máximo de $n/Q+1$ visitas a cada resto. Cambiar $\xi$ por $\xi+j/Q$ solo rota las fases del núcleo. Para $\xi=0$ el primer centro ajeno dista $\ge 1/(Qn^b)$ y se obtiene el rango ampliado del autor.

## 3. El contraste y la divergencia del funcional

En (16) se toma $b=\sup\operatorname{supp}W$, $Q\ge n^\eta$, $0<t<b$ con $2t+\eta>\alpha$, $W(t)\ne0$ y $0\le\epsilon<|W(t)|/2$. Uso $P=n^t$, $B=\lceil LN\rceil$ con $L\ge1$ fijo. El recuento en (17) es $R\asymp_t P^2/\log n$. La masa de $\Psi$ es uno. El coeficiente no constante de índice $k$, $0<|k|<B$, lleva el factor $(1-|k|/B)/R$ y la suma de $q1_{q\mid k}-1$ en los primos del bloque. Como $|k|\le O_L(n^\alpha)$ solo $O_{t,L}(1)$ de ellos lo dividen. La suma es $O_{t,L}(P)$ y vale (18). Para el coeficiente $y$ de $\Psi_\theta-1$ aparecen los índices $k\ne0$ con $k\equiv y\bmod Q$ y fase $e(k\theta/Q)$. Dos índices diferentes en ese residuo difieren en un múltiplo no nulo de $Q$. Al integrar en $\theta$ solo quedan cuadrados, lo que prueba (19) **también para $y=0$**. Caben $O_L(1+N/Q)$ índices. La norma dos es por tanto
$$
 O_{t,L}(\Delta),\qquad \Delta=(1+N/Q)^{1/2}\frac{\log n}{P}=o(1).
$$

En la integral de (20) el triángulo de anchura $N$ tiene masa de coeficientes uno y primer momento absoluto
$$
 \frac{2}{N^2}\sum_{k=1}^{N-1}k(N-k)=\frac{N^2-1}{3N}.
$$
Como $B\ge N$, esto da exactamente $1-(N^2-1)/(3NB)$. Cada fracción de (17) está en (1) eventualmente. Dentro del arco de radio $n^{-2b}/3$ aporta el centro propio y el resto es $O(n^{4b}/N^2)$. El peso de $B F_B$ fuera del arco es $O(n^{2b}/B)$. Ambas cotas son uniformes y los pesos de los centros tienden uniformemente a $W(t)$ por continuidad. Así se obtiene (21), manteniendo $L$ fijo al pasar al límite.

Puesto que $\int|m|\ll n^{2b}/N=o(1)$ y $\|m\|_\infty\le1+o(1)$, el término $\int\bar m_\theta\bar\Psi_\theta$ es $o(1)$ por (19) en cero, escribiendo $\bar\Psi_\theta=1+(\bar\Psi_\theta-1)$. Aquí la barra denota promedio de la fibra. En el funcional $\mathcal D$ del autor el cambio de $m$ a $M$ cuesta $\le2\epsilon$ por la positividad de $\Psi$ y la masa de cada uno de los dos sumandos. Se escoge $L$ para que $|W(t)|(1-1/(3L))>2\epsilon$. La expansión en Fourier del producto sin conjugación empareja índices opuestos. El índice cero desaparece y en cada otro se usa el supremo esencial del coeficiente de $M$ y la norma uno del de $\Psi_\theta-1$, acotada por su norma dos. Resulta
$$
 0<c_{W,t,\epsilon}\le|\mathcal D(M)|
 \ll_{t,L}\Delta\mathcal L_Q(M),\qquad
 \mathcal L_Q(M)\gg_{W,t,\epsilon}
 \frac{n^t}{\sqrt{1+N/Q}\log n}.
$$
Se aplica incluso si $M$ se escoge separadamente para cada $Q$. Para $Q\in A$ y el ejemplo de §1 del autor, $0{,}369-(0{,}998-0{,}368)/2=0{,}054$. Si $0\le W\le1$, el símbolo constante $1/2$ tiene masa $1/2$ y error $\le1/2+o(1)$. El teorema impide una extensión de (11) a esos períodos con masa acotada y error menor que $1/2$ fijo. Por sí solo no da una entrada acotada que viole (2).

## 4. Comparación de las dos potencias de una clase

Sigo en el rango del §6 del autor, con $S=n^\sigma$, $S<Q\le2S$ primo, $\sigma$ en un compacto del intervalo abierto allí fijado y $b=\sup\operatorname{supp}W$. Pongo
$$
 A(\sigma)=\frac{\sigma+2b-\alpha}{2},\qquad X=\frac{S n^{2b}}{N}\asymp n^{2A(\sigma)} .
$$
Por el margen del compacto, $A(\sigma)$ está separado de cero.

**Cota superior.** Si $Q\nmid q$, la multiplicación por $Q$ permuta los numeradores reducidos de denominador $q$. En el círculo de longitud $Q$, las réplicas a paso uno de todas las imágenes distintas están separadas por $n^{-2b}$. La suma de los módulos del símbolo parcial en una fibra es $\ll 1+\sum_{j\ge1}\min(1,(Qn^{2b}/(jN))^2)\ll1+X$. Como el máximo es acotado también para sublistas, queda (25) para la suma de cuadrados. Por Parseval,
$$
 \sum_{y\bmod Q}|K_\theta^0(y)|^2\ll (1+X)/Q .
$$
Cauchy en la convolución de la fibra y la integración contra $\sum_y |f_\theta(y)|^2$, cuya integral es $\le n$, dan energía de conteo $\ll n(1+X)/Q$ en cualquier clase.

Si $q=Qh$, se cumple $h<Q$ porque $2\sigma>b$. Al fijar $r=a/h$ reducido, se pierde exactamente un índice $i$ de $(r+i)/Q$, el que cumple $Q\mid a+hi$, también cuando $h=1$. Con todos los índices la suma es constante en $l$ y solo da coeficiente en $y=0$. El índice omitido cuesta a lo sumo $H_r/Q$ en cada $y$. Las fracciones $r$ se separan por $Q^2/n^{2b}$ y al sumar las réplicas resulta $\sum_r H_r\ll1+n^{2b}/(QN)\ll1$. El mayorante de (26) tiene masa acotada, de modo que (11) y $V_f\le\sqrt{n/Q+1}$ dan $O(1)$ después de multiplicar la norma local por $\sqrt Q$. Como $X\to\infty$ se obtiene (23).

**Cota inferior y excepciones.** Elijo $t<b$ cercano a $b$, con $W(t)\ne0$, $2t+\sigma>\alpha$ en todo el compacto y $2(b-t)<\epsilon/2$. Puedo además exigir $2(b-t)<\min A(\sigma)$. Para $P=n^t$ el bloque de primos de (17) da un conjunto de
$$
 k\asymp\frac{P^2 S}{N(\log n)^2}
$$
fracciones en una sola celda de longitud $\le S/(N\log n)$, reteniendo solo las necesarias por palomar. La celda se fija **antes de variar $Q$**. No caben dos fracciones del mismo denominador porque $\sigma+t<\alpha$. Los primos $Q$ iguales a un denominador cuestan $\le k=o(S/\log n)$ por $2t<\alpha$.

Para los demás primos, de $a+l_r q\equiv0\bmod Q$ sale $(r+l_r)/Q=((a+l_r q)/Q)/q$ con numerador no divisible por $q$. Dos posibles fracciones nuevas con el mismo $l_r$ distarían $\le1/(N\log n)$, frente a la separación $\ge1/(4P^2)$. Los índices son distintos. Tomando $\theta$ en el centro de la celda se tiene (28), pues el pico propio se evalúa a distancia $O(1/(N\log n))$ y los demás centros suman $o(1)$.

La diagonal exacta de la cuarta potencia normalizada es $2k^2-k$ por los dos órdenes con una sola copia en las parejas constantes. Para otra cuádrupla el numerador de $r_1+r_2-r_3-r_4$ con denominador producto de los primos **distintos** no es cero. Tras agrupar las repeticiones, en un primo con coeficiente neto $\pm1$ o $\pm2$ queda un solo término no nulo módulo ese primo, que es impar para $n$ grande. El entero tiene módulo $O(P^4)$ y por tanto solo $O(1)$ divisores primos mayores que $S$, uniformemente en el compacto. Toda relación de índices obliga a que $Q$ sea uno de esos divisores. Hay $O(k^4)$ relaciones no triviales sumadas en el bloque y $O(k^2)$ primos adicionales que exceden el tope de (29). En concreto,
$$
 \frac{k^2\log n}{S}\ll\frac{n^{4t+\sigma-2\alpha}}{(\log n)^3}=o(1),
$$
por $\sigma<2(\alpha-2b)$. No se usa un control para un primo individual deducido de un promedio sin excepciones.

Con $U=QK_\theta^0$ y normas de probabilidad en $\mathbb Z/Q$, $\|U\|_2\ll\sqrt X$, $\|U\|_1=\sum_y|K_\theta^0(y)|$ y la correlación contra $P_Q$ es la suma de los $k$ valores de (28). Como $\|P_Q\|_4\ll\sqrt k$, Hölder e interpolación dan $k\ll\sqrt k\,\sqrt{\|U\|_1\|U\|_2}$. Se concluye
$$
 \sum_y|K_\theta(y)|\ \ge\ c_{W,t}\frac{k}{\sqrt X}-O(1)
 \ \gg_{W,t} \frac{n^{A(\sigma)-2(b-t)}}{(\log n)^2}.
$$
La segunda parte del núcleo cuesta $O(1)$ por (26). La elección del término $g(y)=0$ en el resto prescrito pierde solo $|K_\theta(0)|\le1+o(1)$. En todos los demás residuos se alinea la fase de la entrada de (14) con el núcleo plegado. La amplitud compleja queda constante en módulo en toda la fila interior. Hay $(1+o(1))n/Q$ sitios en ella, uniformemente en el residuo. Se absorben constantes y logaritmos en el margen de $\epsilon$. Para entradas reales basta tomar la mejor parte real o imaginaria en norma dos. Esto da (24) y la razón entre la cota superior y la inferior es a lo sumo $O_\epsilon(n^\epsilon)$ para los primos conservados. Al quitar el factor $\sqrt Q$ de (22), la cota superior vale $O(n^{b-\alpha/2})=o(1)$, de modo que tampoco aquí se ha refutado (2).

## 5. Una misma entrada, una unión y un centro

Fijo una tercera franja de primos $R=(n^{r_0},n^{r_1}]$, $1/e<r_0<r_1<1/2$, disjunta de $A,C$. Los sitios múltiples $H$ y la pérdida $w$ se toman ahora sobre las tres franjas. La entrada de (4) sigue usando solo $A,C$ en $f_0$ y corta en este $H$. Es nula en cada fila elegida de $R$, tanto en sus simples como en sus múltiples. En la cuenta de parejas sirve el error $O(w+n^{2d'-1}+n^{-u'})$, donde $d'=\max(d,r_1)$ y $u'=\min(u,r_0)$. Para toda $S'\subseteq R$ con $s_{S'}\ge h>0$ fijo se tiene por expansión
$$
 \|D_A/s_A-D_{S'}/s_{S'}\|_{2,H}^2\ll_h w+n^{2d'-1}+n^{-u'}.
$$
Esta estimación es uniforme en $S'$, aun elegida al final. Fuera de la unión de las filas de $S'$ dentro de $J$ se anula $D_{S'}$. Allí el coste de la constante de (4) sobre $H$ es $O(\sqrt w)$. Al restar la parte de norma despreciable de (5) queda (31).

Si una masa recíproca $\lambda>0$ de primos buenos para una constante $K>0$ persistiera en una subsucesión, fijaría $h<\lambda/2$ con $2hK^2<a_*^2$. Basta añadir primos buenos hasta alcanzar $h$. Los saltos son a lo sumo $n^{-r_0}=o(1)$, así que para $n$ grande la masa obtenida es $\le2h$. La energía en la unión de sus clases es a lo sumo la suma de las individuales, $\le 2hK^2$, frente a (31). Esto prueba (32) para cada $K$ fijo bajo $w\to0$, con **la misma entrada para todo $R$**. Si para cada entrada se obtiene en cambio una masa fija favorable, la misma deducción por capacidad de §1 da una mejora estricta. El máximo de (22) escoge otra entrada al variar el primo. En las franjas numéricas del autor las excepciones de (24) tienen masa recíproca total $o(1)$ porque hay $O(\log n)$ bloques y el error $o(1/\log n)$ por bloque es uniforme, incluidos los bloques extremos cubiertos por bloques enteros.

**Comprobación de (33)–(36).** Para el perfil específico (33), $b<r_0$ y $x_0=\lfloor n/2\rfloor$, las filas de $R$ son las clases de $x_0$. Con $D=n^b$ como en §8 del autor, el coeficiente aritmético de retardo $h$ es
$$
 \mathcal R_D(h)=\sum_{q\le D} W(\log_n q)
           \sum_{d\mid(q,h)}d\mu(q/d),
$$
por inversión de la suma sobre todas las raíces de la unidad. Esto da (34), también para $h=0$. En cada pareja $D/2<p\le3D/4$, $D<p'\le2D$, para $1\le j\le B=\lfloor N/(5D)\rfloor$ con $p\nmid j$, los divisores $\le D$ de $pj$ que no dividen a $j$ se reducen al solo $p$. Los de $p'j$ son exactamente los de $j$ hasta $D$. En $d=p$ el multiplicador interior de (34) solo permite $l=1$. Por tanto la diferencia es $pW(\log_n p)\gg D/\log n$, pues $p>n^v$ y $\log(D/p)\ge\log(4/3)$ eventualmente. Si $p\mid j$ la diferencia sería **cero**, como detecta el ensayo negativo.

Además de $p\nmid j$, se quitan los múltiplos de los primos de $R$. El número de $j$ conservados es $\ge B(1-1/p-s_R)\gg B$, porque $s_R\to\log(r_1/r_0)<\log(e/2)<1$. Todos los primos de las parejas son ajenos a $R$ eventualmente. La entrada es nula en las clases prescritas, ya que cada retardo es coprimo con todos sus primos. Está dentro de $I$ pues el retardo máximo es $\le2N/5$ y $N=o(n)$. Un retardo admite a lo sumo dos de los primos usados por $3b>1>\alpha$, y para cada uno el cociente fija $j$. Cada sumando cuesta $\le5/12$, incluso con colisiones. Al multiplicar por el factor triangular se cancela $N-h$ y queda el mismo divisor $4N$ en las dos ramas. Hay $\gg D/\log n$ parejas disjuntas, luego
$$
 Tf(x_0)\gg \frac1N\frac{D}{\log n}\frac ND\frac{D}{\log n}
           =\frac{D}{(\log n)^2}.
$$
El solo sitio $x_0$ da (36) por $\sqrt{Q/n}\ge n^{(r_0-1)/2}$. La energía global de la entrada sin prolongación adicional es $O(N/n)$ y la de la salida también. Se puede añadir una entrada de módulo uno en el complemento de las filas lejos del centro porque la unión de las filas tiene tamaño $\le n s_R+|R|$.

Para $x\ne x_0$ como máximo dos primos de $R$ dividen $x-x_0$ por $3r_0>1$. Allí el exceso coincide con el número de parejas no ordenadas. El coste del centro en las parejas divididas por $n$ es $O(|R|^2/n)=o(1)$ por $2r_1<1$. Luego $w_R\to(\log(r_1/r_0))^2/2>0$. El ejemplo no satisface la hipótesis de (31).

**Precisión sobre el §8.** La energía de una unión nunca supera la suma de las energías de las filas. El paso usado para deducir (32) es válido. Lo que impide el ejemplo es controlar en sentido inverso la suma a partir de la energía global sin pagar multiplicidad. En el centro se cobra un mismo valor $|R|$ veces.

## 6. La potencia de B-253 y los límites del recorte

Usé el [resultado finito B-253](../../packets/copias_filas/alcance.md), tras reconstruir [su prueba](../../packets/copias_filas/informe.md), §§1–6, y sus precisiones en la [lectura independiente](../lectura_copias/informe.md). Para $P\ge2$, $n<P^3$, $s$ primos en $(P,2P]$, $K=\lceil n/P^2\rceil$ y una clase por primo, se usa
$$
 \sum_{x\in I}d(x)(d(x)-1)\min((d(x)-2)_+,2K)
 \le24s^2\sqrt{sK}.
$$
No se sustituye la izquierda por la suma de ternas sin recortar. La condición adicional $s\le K^2$ corresponde a B-253 (2), que aquí no se usa.

**Reconstrucción de la premisa.** Para la pareja no ordenada de producto $M$ las visitas son $z+tM$, $1\le z\le M$, $0\le t<K$. Se eligen hasta $2K$ terceras marcas por visita. Cada primo ajeno aparece a lo sumo una vez en la fila por $n<P^3$. Duplicar el total de marcas recupera la izquierda. Sea $B=\sqrt{sK}$. Si $K\ge s$ o $B<5$ basta la cota $s^3$, incluido $s=0$. En el resto $K<B<s\le P$. En las filas de más de $23B$ marcas hago las $K$ copias $(M,z+jM)$ con etiqueta $(r,t-j)$, de modo que hay $2K-1$ pendientes admisibles.

Para $\ell=\lfloor B/5\rfloor$, $J_0=(\ell+1)(\ell+2)/2$, un menor no nulo de evaluación en los $J_0$ monomios hasta grado $\ell$ tendría $\log_P|\det|/J_0\le5\ell+4$ por coordenadas $\le P^5$ y $J_0\le P^4$. Las $v_r$ filas marcadas en $r$ tienen rango módulo $r$ a lo sumo $(2K-1)(\ell+1)$ por sustitución de las rectas. Restando combinaciones de una base modular se extraen al menos $v_r-(2K-1)(\ell+1)$ factores $r$ cuando es positivo. La suma de los defectos en los primos distintos daría $\log_P|\det|/J_0>23B-4B^2/(\ell+2)>3B$, contradicción. Hay por tanto una relación no nula $G$.

Los puntos base anulan los $G(X,Y+jX)$. Aparte de los ceros de su máximo común divisor, anulan todos los cocientes. Una combinación racional de estos coprima con el primer cociente existe evitando los subespacios de divisibilidad por cada factor irreducible. Si hay un cociente constante no nulo no quedan esos puntos. Para dos coprimos de grados $a,b$ la cuenta de Bézout usada aquí sigue por separar las abscisas con un cambio lineal genérico y hacer constantes no nulos los coeficientes líderes en $Y$. El determinante de Sylvester es no nulo por coprimalidad, se anula en las abscisas comunes y tiene grado $\le2ab+\binom a2+\binom b2-\binom{a+b}2=ab$ por grados de filas y columnas. Se descartan así $\le\ell^2$ puntos y $\le\ell$ más por factores verticales, pues los productos son distintos.

Las órbitas de factores dependientes de $Y$ son libres por comparar los dos coeficientes superiores en $Y$. Cada factor **del máximo común divisor** en una de ellas proporciona $K$ índices consecutivos de factores de $G$. La clase menos poblada módulo $K$ en cada órbita permite escoger un producto de grado $d\le\ell/K$ que anula una copia por fila superviviente. Si hay alguna, $d\ge1$. En grado $2d$ los múltiplos por monomios de grado $\le d$ dan una razón rango/nulidad $\le3d/(d+2)<3$. Con $J'=\binom{2d+2}2\le6P$, las imágenes de la caja de coeficientes $[0,M_0]$, $M_0=\lfloor P^{48d}\rfloor$, en $m$ filas independientes son a lo sumo $((M_0+1)P^{16d})^m<(M_0+1)^{J'}$. La diferencia de dos preimágenes produce la relación entera no nula de altura $\le P^{48d}$ en las copias seleccionadas.

La parte superior evaluada en $(1,-\tau)$ tiene a lo sumo $2d$ ceros enteros, y cada valor no nulo tiene módulo $\le P^{52d}$. Por fila los costes excepcionales son $\le4dK+104dK\le108\ell<23B$. En cada etiqueta regular hay $\le2d$ raíces y por cada una $\le s/2$ parejas porque al fijar un extremo el otro queda determinado módulo $r>P$. Solo se cuenta una copia por pareja. El coste global de las etiquetas regulares es $\le2s^2\ell$. Las filas descartadas cuestan $\le(\ell^2+\ell)s$. La suma de todos los costes es $\le(23/2+2/5+2/25)s^2B<12s^2B$ antes de duplicar. Se recupera la premisa, con la potencia $s^{5/2}$ y la raíz de $K$.

**Aplicación a (37).** Fijo $v<3/8$, $\gamma=(3v-1)/2$ y $G_n=n^\gamma/(\log n)^{5/2}$. Para $P_i=2^{-i-1}n^v$ se corta el último bloque por debajo, de modo que $P_i\ge n^u/2$. Uniformemente $n<P_i^3$ eventualmente porque $3u>1$, $K_i\asymp n/P_i^2$ y $s_i^{\#}\ll P_i/\log n$ para el **número** de primos. El lado derecho de B-253 tras dividir por $n$ es
$$
 O\left(\frac{P_i^{5/2}}{(\log n)^{5/2}}\frac{\sqrt n}{P_i n}\right)
   = O(2^{-3i/2}G_n).
$$
Este es el ahorro frente al recuento por máximo de [B-266, §3](../../packets/operador_filas/informe.md). Con $1\le L\le\log n$ y $T_i=2^{-i}LG_n/4$, el mínimo es $\gg n^{(v+2u-1)/2}/(\log n)^{5/2}\to\infty$ y
$$
 \max_i\frac{T_i}{K_i}\ll n^{(7v-3)/2}(\log n)^{-3/2}=o(1).
$$
Si $d_i>T_i\ge4$, entonces $d_i(d_i-1)\ge d_i^2/2$ y $\min(d_i-2,2K_i)\ge T_i/2$. De ahí $\|d_i1_{d_i>T_i}\|_{2,I}^2\ll 2^{-i/2}/L$. En $D_A>LG_n$ los bloques pequeños suman $\le LG_n/2$, por lo que bastan dos veces los restantes. La suma de sus normas cuesta $O(L^{-1/2}\sum_i2^{-i/4})$, y al cuadrar sale (37) con $C_0$ independiente de $L,n$ y de todas las clases. Esta prueba admite $L$ fijo y $L=\log n$ sin intercambiar límites.

**Desde (38).** Dentro de $H\cap J$, $|Tf|$ difiere de $a_nD_A/s_A$ en norma dos $o(1)$ por (4) y la constante sobre $H$. En la unión de (31) el último perfil tiene norma $a_*+o_h(1)$. Aplicar $v\mapsto\min(v,LG_n)$ es una contracción puntual. La diferencia entre el perfil y su recorte cuesta $\le\sqrt{C_0/L}$ por $a_n/s_A\le1$. Se escoge primero $L$ fijo con $\sqrt{C_0/L}<a_*/4$. Esto da (38). Si $L=\log n$, el coste tiende a cero y queda $a_*-o_h(1)$ como en el informe.

La hipótesis suficiente de (39) precisa constantes $K<\infty$ y $\lambda>0$ **independientes** de $n$, de las clases y de la entrada común. Para toda elección y todo $n$ grande se pide que los primos favorables, elegidos al final, sumen al menos $\lambda$ en peso $1/p$. Basta pedirlo a las entradas de §7 del autor. Si $w\to0$, extraer masa entre $h$ y $2h$ con $h<\lambda/2$ y $2hK^2<(3a_*/4)^2$ contradice (38). Se concluye como en §1. El caso $K=0$ se cubre aumentando $K$.

En el ejemplo de centro común la media recortada del solo centro cuesta $\le n^{r_1-1}L^2G_n^2=o(1)$ porque $r_1+3v<2$. Fuera de él la multiplicidad es $\le2$. La suma de (39) con pesos $1/p$ es $\le2\|Tf\|_{2,J}^2+|R|L^2G_n^2/n=O(1)$ para toda entrada acotada. Markov deja masa recíproca fija. En el ejemplo numérico con $0{,}373<r_0<r_1<0{,}378$ se tiene $r_0+2b-\alpha>0{,}119>3v-1=0{,}110$. Al citar el §6 del autor tomo $b=\sup\operatorname{supp}W$. Si el límite declarado de soporte en §1 no es el exacto, se usa en (23)–(24) el verdadero extremo $b_0\in(v,b]$. Se mantienen las desigualdades estrictas del ejemplo porque $r_0+2b_0-\alpha-(3v-1)>r_0-v+1-\alpha>0$ y el intervalo de $\sigma$ sigue conteniendo la franja. Para los primos buenos de (24), la amplitud compleja de (30) supera $LG_n$ en toda la fila una vez escogido el margen. La mejor parte real o imaginaria conserva al menos la mitad de la **media** recortada porque $\min(a^2,T^2)+\min(b^2,T^2)\ge\min(a^2+b^2,T^2)$.

**Precisión sobre el §9, línea 471.** Ese último ejemplo cambia la entrada con el primo y solo impone el cero en la fila propia. Por sí solo no establece la necesidad lógica de cada uno de los ceros simultáneos para una entrada común. El anexo C muestra que incluso con todos los ceros, permitir entradas distintas es excesivo. El caso con una entrada común sigue sin resolverse.

## 7. Ensayos exactos y alcance de la reproducción

**Programa del autor.** Reproduje la salida de su recibo, incluido el SHA-256 de la salida ordinaria `cbfc5b6a84bc6a918747baa4d1790c705fc724115a04c57e024bc43462ca1ed2`. En el ensayo negativo se invierte el signo de $l_r$ y se obtiene `VIOLATION: signo de la proyección 5/11 3 1 16/33`. Las cuentas de medidas con fase, dos anchuras, Parseval, cancelación del centro y recorte corresponden a las unidades descritas por el autor. Preciso dos recuentos.

* Hay 619 elecciones distintas de $(D,Q,\theta)$, 307 de ellas con empate en la fracción proyectada. Al desplegar $l$ hay 3.030 posiciones de tabla, 1.522 procedentes de una fibra con empate. Faltan 2.242 centros propios en esas 3.030 posiciones. Los 307 empates se cuentan antes del despliegue.
* En las 116 combinaciones de lista y primo de prueba de `aliases` hay nueve con índices repetidos, que el programa salta. Entre las 107 restantes hay otras nueve con cuarta potencia superior a $3k^2$ y 98 dentro del tope. Las primeras nueve se identifican por el primer denominador de la lista y los primos $Q$ afectados, respectivamente $11$ con $3$, $17$ con $3,5,7$ y $43$ con $3,5,7,11,13$. Las otras nueve son $11$ con $5$ y $43$ con $17,19,23,29,31,37,41,101$. No se deben sumar las dos clases como si ambas fueran excepciones de (29) dentro del régimen asintótico. Los registros son pruebas finitas, con listas pequeñas para las que no se exige (27).

**[Control de esta lectura](control.py).** SHA-256 `9804e8490ed9775c371766a998f946da8098835eb3154c45be82d8e57a17d5e4`. Usa enteros y fracciones, sin importar el programa revisado.

1. Para $t=0,1,2,3$ construyo la ley de $\sum_{j=1}^t X_jY_j$ con variables uniformes independientes módulo $L$. Al promediar primero en cada $Y_j$, un carácter de orden $d$ conserva probabilidad $1/d$ por pareja, luego la transformada es $d^{-t}$. Son 964 cotejos de masa y 16.064 de proyección con fase, 4.341 con más de una fase de peso positivo en el mismo residuo. Para certificar la anulación de una suma de raíces calculo la traza de su módulo al cuadrado sumando sobre las raíces primitivas. Cada término es no negativo. La suma de potencias sobre raíces primitivas se obtiene restando las de órdenes propios a la de todas las raíces.
2. En la malla de 60 puntos evalúo directamente pares de índices para los dos cuadrados de Dirichlet, con pesos de ambos signos. Todos los denominadores y módulos ensayados dividen a 60. La suma de grados es menor que 60, por lo que promediar sobre la malla integra el producto y sus traslaciones. Comparo la resta de la media por fibra con la supresión de los índices múltiplos de $Q$. De 24 contrastes, seis dan signo positivo, 16 negativo y dos cero. En 20 cambiar esa media por la integral global altera el resultado.
3. En las réplicas hay 733 listas con una omisión y 103 completas en la ampliación del anexo B. Para la cuarta potencia uso los diez primos de $(50,100]$ y los 114 primos $Q$ de $(100,800]$. Comparo la energía por diferencias de índices con el número de divisores de los numeradores enteros de las cuádruplas. Entre las cuádruplas no triviales hay 1.890 con repetición en al menos un lado. Se cuentan 2.380 relaciones no triviales acumuladas y un primo que supera $3k^2$.
4. En (35) uso perfiles enteros de prueba y la recurrencia de las trazas. Hay 2.298 diferencias, 29 descartes por $p\mid j$ tras las otras exclusiones, 35 descartes por las filas de $R$ y 200 retardos compartidos. El mutante conserva $j=p$ en la prueba de la diferencia. En $D=47,p=29,p'=53,j=29$ la diferencia es cero y la fórmula improcedente daría $29(47-29)=522$.
5. Con 8.147 sitios, radio $478$ y las clases $0,8,30,30,2$ de $23,29,31,37,41$, respectivamente, calculo el adjunto sobre una clase alternante, impongo todos los ceros y vuelvo a calcular la convolución en cada sitio de salida de la clase. Hay 5.289 sitios interiores disponibles para la entrada. Con los 19 denominadores y pesos $\min(19-d,9)$ se repiten algunas entradas y quedan dos distintas para los cinco primos. Conservando solo los denominadores desde 10 se obtienen cinco entradas distintas. En los dos casos se prueba la desigualdad de Cauchy del anexo C y el coste tras el recorte, con 1.026 y 994 sitios por encima o en el umbral respectivo. Los pesos enteros sirven para comprobar identidades y pueden dividirse por su máximo.
6. Rehago la expansión en $H$ sobre tres sistemas de clases y ocho comparaciones por sistema. En ocho uniones la suma individual excede estrictamente la energía de la unión. Por último uso $n=1\,170\,002$, primos de $(213,384]$ y $(384,768]$, dos centros y topes $4,8$ para los bloques respectivos. En el bloque superior $T_i=K_i=8$. Entre 220.168 sitios ocupados se activa una vez la truncación de las marcas de B-253. Para el umbral total 32, la suma de cuadrados sobre su cola es 4.225 y el coste cuadrático de limitar a 32 es 1.089. Estos son ensayos del paso algebraico, sin imponer que 32 sea $LG_n$ para los parámetros del artículo.

~~~text
CONTROL_OK medidas (964, 16064, 4341) contrastes (24, 6, 16, 20) réplicas (733, 103) cuartas (114, 1, 2380, 1890) centro (2298, 29, 35, 200) filas (2, 5289, 1026, 137, 133) (5, 5289, 994, 169, 133) uniones (24, 8, 9) recorte (220168, 4225, 1089, 1, 1)
VIOLATION: diferencia (35) 47 29 53 29 0 522
~~~

El SHA-256 de la salida ordinaria es `7205c5f650fb52c83643f1a7db5c0005fb9d01b82968bc75e43d3a0f9b4128cb` y el de la negativa es `69d866991582b294c5abe1168ce810cc03ef911c6386562389bfbf114334fb24`.

## Anexo A · Error óptimo para un mayorante común de masa acotada

**Propuesta del revisor, separada del dictamen.** El régimen de transición dejado abierto después de (16) se puede tratar para errores arbitrarios **fijos positivos**. Doy también la expresión para perfiles de ambos signos. Sean $Q_n$ enteros positivos, $\eta=\limsup_n\log_n Q_n\in[0,\infty]$ y
$$
 \mathcal S=\overline{\{0\}\cup\{W(t):0<t<b,\ 2t+\eta>\alpha\}},\qquad
 r=\frac{\max\mathcal S-\min\mathcal S}{2}.
$$
Para los símbolos $m_n$ de (1) propongo
$$
 \inf_{(M_n):\ \sup_n\mathcal L_{Q_n}(M_n)<\infty}
       \limsup_n\|m_n-M_n\|_\infty=r. \tag{A1}
$$
La masa permitida puede depender de la precisión. No afirmo que el ínfimo se alcance.

**Cota inferior.** Tomo una subsucesión con $\log_n Q_n\to\eta$. Sea $a_n'=\int M_n$. Por (15), $|a_n'|\le\mathcal L_{Q_n}(M_n)$, luego puedo suponer $a_n'\to a$. Denoto $e_*=\limsup_n\|M_n-m_n\|_\infty$. Como $\int|m_n|=o(1)$ se tiene $|a|\le e_*$. Fijados $t$ de la definición de $\mathcal S$ y $L\ge1$, el cálculo de (19) **incluyendo $y=0$** da
$$
 \left|\int M_n(\Psi-1)\right|
 \ll_{t,L}\frac{\sqrt{1+N/Q_n}\log n}{n^t}\mathcal L_{Q_n}(M_n)=o(1).
$$
El margen $2t+\eta>\alpha$ basta sobre esa subsucesión. Entonces $|W(t)(1-1/(3L))-a|\le e_*$ por (21), positividad de $\Psi$ y masa uno. Haciendo $L\to\infty$ se obtiene $|W(t)-a|\le e_*$. El mismo $a$, incluso si es complejo, cubre $\mathcal S$ en un disco de radio $e_*$. Por su diámetro $e_*\ge r$.

**Cota superior.** Sea $c_*=(\max\mathcal S+\min\mathcal S)/2$, de modo que $|c_*|\le r$. Para $\eta<\alpha-2b$ basta (10) con tolerancia arbitraria y $r=0$. Para $\eta\ge\alpha$ todo el perfil está en $\mathcal S$ por continuidad. Tomo $M_n=c_*$, de masa $|c_*|$. Si $F$ denota la suma de todos los picos sin peso, $0\le F\le1+o(1)$, luego el error es $\le r(|1-F|+F)\le r+o(1)$.

En el resto de casos $\tau=(\alpha-\eta)/2$ cumple $0<\tau\le b$. Dado $\epsilon>0$, por continuidad se cumple $|W(t)-c_*|\le r+\epsilon$ en $[\tau-2\delta,b]$ para algún $0<2\delta<\tau$. Esto incluye $\tau=b$ por $W(b)=0$. Tomo $\chi$ continua entre cero y uno, uno hasta $\tau-2\delta$ y cero desde $\tau-\delta$. Para el perfil $W_0=\chi(W-c_*)$, la prueba de (6)–(10) solo requiere continuidad y soporte hasta $b'=\tau-\delta$, con constante de cola multiplicada por $\|W_0\|_\infty\le2$. Como $\eta+2b'<\alpha$, el símbolo $m_{0,n}$ que usa $W_0$ tiene aproximantes de masa acotada con error $\le\epsilon+o(1)$. Por la elección del corte,
$$
 |m_n-m_{0,n}-c_*|
 \le |c_*||1-F|+(r+\epsilon)F\le r+\epsilon+o(1).
$$
Sumar $c_*$ a esos aproximantes cuesta a lo sumo $|c_*|$ de masa adicional. Haciendo $\epsilon\downarrow0$ se obtiene (A1). Los tamaños finitos iniciales pueden cubrirse con el símbolo cero.

En particular, $Q_n=n^{\alpha-2b+o(1)}$ da $r=0$. Para cada error fijo positivo se consigue un mayorante de masa acotada desde cierto tamaño. Esto no controla $\mathcal L_{Q_n}(m_n)$ sin aproximación. Si $b=\sup\operatorname{supp}W$ y $\eta>\alpha-2b$, alguna altura no nula pertenece a $\mathcal S$ y $r>0$.

## Anexo B · Dos ampliaciones de rango

**Propuestas del revisor, separadas del dictamen.**

**B.1. La potencia de una clase en un intervalo mayor.** Mantengo $b=\sup\operatorname{supp}W$. Pongo $\Delta_0=\alpha-2b>0$, $\sigma_0>0$ fijo y $\sigma_0\le\sigma\le2\Delta_0$. Con el orden de elección de (23)–(24), propongo las mismas cotas con exponente
$$
 A_+(\sigma)=\max\{0,(\sigma-\Delta_0)/2\}.
$$
Para la cota superior se conserva $1+X$ en (25). La única aparición de $2\sigma>b$ en la prueba es la omisión de una réplica en (26). Para $h\ge Q$ y $Q\nmid h$ sigue habiendo exactamente una omisión. Si $Q\mid h$, entonces $Q\nmid a$ por la reducción de $a/h$ y **no se omite ninguna**. En este último caso la contribución es solo diagonal. La lista de fracciones $a/h$ con $h\le n^b/Q$ conserva la separación $Q^2/n^{2b}$ cuando no es vacía, independientemente de los factores de $h$. Quedan las mismas cotas para $\sum_r H_r$ y para $K^1$, luego $A_Q\ll\sqrt{1+X}$.

Para la cota inferior, dado $\epsilon>0$ elijo $0<t<b$ con $b-t<\sigma_0$, $W(t)\ne0$, y después $0<\kappa<\min\{b-t,\epsilon,\Delta_0\}$. Si $\sigma\le\Delta_0+\kappa$, tomo un primo $p\ne Q$ de $(n^t,2n^t]$. En $\xi=1/p$ el símbolo vale $W(t)+o(1)$. En $\xi'=\xi+1/Q$ el denominador reducido $pQ>n^b$ queda fuera del listado y la distancia al centro más cercano es $\ge1/(Qpn^b)$. Como $Qpn^b/N\ll n^{t-b+\kappa}=o(1)$, la primera contribución y el resto de la cola son $o(1)$. Para cualquier resto prescrito $z$ uso
$$
 f(x)=\tfrac12\,1_I(x)\big(e(\xi x)-e(\xi'x-z/Q)\big).
$$
Vale cero en ese resto, y la amplitud de la salida allí dentro de $J$ es $|m(\xi)-m(\xi')|/2\to |W(t)|/2>0$. Como $A_+(\sigma)\le\kappa/2<\epsilon$, esto da la cota inferior uniforme para **todos** esos primos. Tomar la mejor parte real o imaginaria en norma dos sigue bastando.

Para $\Delta_0+\kappa\le\sigma\le2\Delta_0$ se usa §4 de esta revisión, volviendo a elegir $t$ suficientemente próximo a $b$. Se cumple $2\Delta_0<\alpha-b$ por $\alpha<1<3b$, y la estimación de las excepciones sigue uniforme en el extremo superior porque $\sigma+4t-2\alpha\le4(t-b)<0$. Se mantiene la pérdida arbitraria $\epsilon$ y el conjunto excepcional $o(S/\log n)$.

**B.2. La cola hasta $v=3/7$.** En (37)–(39) puede conservarse $1/e<u<v\le3/7$ en los pasos que exigen $v<3/8$, con las demás hipótesis del criterio. En la prueba de §6, $\max_i T_i/K_i\ll n^{(7v-3)/2}(\log n)^{-3/2}=o(1)$ incluso en $v=3/7$. La condición $v+2u>1$ se mantiene y $r_1+3v<2$ por $r_1<1/2$. El criterio usa la estimación de colas de B-253 y no las leyes de sumas de B-266 que sí exigen $v<3/8$. La observación no extiende esas leyes ni proporciona los primos favorables de (39).

## Anexo C · Cambiar la entrada por primo aun con todos los ceros prescritos

**Propuesta del revisor, separada del dictamen.** En el ejemplo de §1 del autor supongo $b=\sup\operatorname{supp}W$ y $0{,}373<r_0<r_1<0{,}378$. Fijo **todas** las clases $z_p\bmod p$ de $R$ de antemano y llamo $U_R$ a su unión en $I$. Para todo primo $Q$ de $R$ salvo un conjunto de masa recíproca $o(1)$ se puede elegir una entrada real $|f_Q|\le1_{I\setminus U_R}$ para la cual la media recortada de (39) tiende a infinito. Las excepciones y la cota son uniformes en esas clases. La entrada varía con $Q$.

Tomo un bloque $S<Q\le2S$ de (24) y el valor de $\theta$ de (30). Para $z=z_Q$ uso la prueba
$$
 g(x)=1_{E_{Q,z}}(x)e(\theta x/Q),\qquad
 J'=[2N-1,n+2-2N]\cap\mathbb Z .
$$
En $J'$ el adjunto solo consulta $J$. El núcleo $K$ del operador da
$$
 T^*g(y)= e(\theta y/Q)\overline{
       \sum_{h\equiv z-y\ (Q)}K(h)e(-\theta h/Q)}
       = e(\theta y/Q)\overline{K_\theta(z-y)}.
$$
Para cada resto $r\ne z$ módulo $Q$ quedan en $J'\setminus U_R$ al menos
$$
 \frac{|J'|}{Q}\left(1-\sum_{p\in R\setminus\{Q\}}\frac1p\right)-O(1+|R|)
 \ \ge\ (1-s_R^*-o(1))\frac nQ
$$
sitios de ese resto. Se aplica el resto chino a cada otra fila y se suman los redondeos. Aquí $Q|R|/n\le n^{2r_1-1}=o(1)$, $N/n=o(1)$ y $s_R^*=\log(r_1/r_0)<1$.

Elijo $f_Q$ con la fase de $T^*g$ en $J'\setminus U_R$ y cero fuera o donde se anule el adjunto. Por dualidad de la suma de conteo, (30) y $|K_\theta(0)|=O(1)$,
$$
 \frac Qn\sum_{x\in E_{Q,z}}|Tf_Q(x)|
 \ge\frac Qn\left|\sum_x Tf_Q(x)\overline{g(x)}\right|
 \ge (1-s_R^*-o(1))\sum_{a\ne0}|K_\theta(a)|
 \gg_\epsilon n^{A(\sigma)-\epsilon}.
$$
Se puede elegir la parte real o imaginaria de $f_Q$ con mayor suma de módulos y perder a lo sumo un factor dos. Por (23) la media de cuadrados con divisor $n/Q$ es $\ll n^{2A(\sigma)}$. Como $|E_{Q,z}|=(1+o(1))n/Q$, Cauchy obliga a que en $\gg_\epsilon n^{-2\epsilon}n/Q$ sitios el módulo exceda $c_\epsilon n^{A(\sigma)-\epsilon}$ para cierta constante positiva pequeña. En efecto la parte inferior al umbral aporta menos de la mitad de la suma mínima anterior.

Elijo $\epsilon>0$ menor que $\gamma=(3v-1)/2$ y que el mínimo de $A(\sigma)-\gamma$ en un compacto que contenga los exponentes de los bloques con margen. Ambas cantidades son estrictamente positivas en el ejemplo. Esos sitios saturan el recorte para $1\le L\le\log n$, así que
$$
 \frac Qn\sum_{x\in E_{Q,z}}\min(|Tf_Q(x)|^2,L^2G_n^2)
 \gg_\epsilon n^{-2\epsilon}L^2G_n^2\ \longrightarrow\ \infty .
$$
Se suman las excepciones sobre los bloques como en §5. Esta variante solo garantiza los sitios contados por Cauchy tras imponer los ceros. No afirma saturación en toda la fila ni contradice el criterio con una entrada común.

## Procedencia, reproducción y relevo

Trabajé únicamente en la copia asignada con base `d0fa5d5285b2d5214cc79eb4c134171e560a114d`, cabeza `440f11fee7ee429e16cedb847bb19f9194e0b7b8` y versiones 99/13/191. La diferencia era la reserva. Al inicio `main` coincidía con la cabeza, sin remoto y con árbol limpio. En un cotejo posterior `main` estaba en `30f754625d9bc36c058e89fd3c9b47834e3fe6a4`, versiones 99/13/192, con cambio solo en el catálogo, ajeno a las fuentes de B-279. El relevo de producción y la reserva de revisión comparten la clave `dac7ee8a364199eaa1a0854634e34dfdfa45f292d41c2afc3a5f1906e6f33583` de la ficha. Se comprobaron las siete fuentes de la ficha, los dos objetos de producción y las 18 huellas de antecedentes del informe de autor.

Leí las instrucciones de entrada, estado, procedimiento, obstáculo, ficha, asignaciones y relevos pertinentes. Consulté el diario y busqué las referencias en los intentos previos. Leí las siete fuentes de la ficha, incluidos el informe de signos y el dictamen de ventanas. Leí también el informe de B-270 y el de B-253. Para las comparaciones de B-266 y B-278 la lectura adicional de los informes se limitó a §§1–3 y §9, respectivamente, y a los alcances. El dictamen de B-253 se usó para sus precisiones sobre la prueba finita. Los demás controles de antecedentes se reprodujeron como ensayos, sin una nueva auditoría completa de cada trabajo. No se usó ningún anexo pendiente como premisa. La aproximación por polinomios del caso periódico aparece también en [B-278, §9.1](../../packets/todos_denominadores/informe.md). La obstrucción de [B-272](../../packets/signos_primos/alcance.md) y [B-274](../../packets/ventanas_farey/alcance.md) exige otras familias de símbolos. Los picos en compuestos de (1) cambian ese ensayo. El resultado fuerte de [B-278](../../packets/todos_denominadores/alcance.md) no resuelve la integrabilidad uniforme para entradas acotadas.

Huellas SHA-256 de antecedentes y programas reproducidos. Las rutas que siguen empiezan en la raíz de la copia.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
504c43a8669967f1409c0042c0e5d58396e09545e227875e6046648623c836a6  research/packets/multiplicador_primos/alcance.md
ad215fc288f837c48631e63f23d20718a6be0bee9d68bbcad8be0358abd07ed9  research/packets/multiplicador_primos/informe.md
7e597760faa3edd82ec20c4a232242933ea91050c99dc1c8cc68d8a6f4365ff1  research/packets/multiplicador_primos/verificar.py
8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b  research/packets/operador_filas/alcance.md
f1154041c9fb0fe99ef83c8008ada28a1f07c9f5c26b39122228544ef7a89121  research/packets/operador_filas/informe.md
1ad56da9018b9b67d90b7c08ca5fd7be23b8a0eb5d75df7720d209396e3bfda1  research/packets/operador_filas/verificar.py
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4  research/packets/copias_filas/verificar.py
2fc746060b0c5c1305f06a7a26f28ab3efb479526446046e7b94117a450273dc  research/packets/todos_denominadores/alcance.md
95c556cc05fcf897d31a5d1d46cfa362ea44e81b9193288f8f12bae61ed3192b  research/packets/todos_denominadores/informe.md
8036632c00a5beb36560d046b8242171ed4df13dabf4109654c8c10f7ce87dc9  research/packets/todos_denominadores/verificar.py
75d114106043c1d71acabbdbf0a05fabc5760d8e31f7e3ba58d8568e16ce9219  research/packets/ventanas_farey/alcance.md
50e40dfc0bbec03c3ec3a622215d940d9666e0f7c81215ea718becf15811501b  research/packets/ventanas_farey/verificar.py
5c9108a1a6b0245bd0b8b47778ab1518462b06ba17d8d4083a11ed727b0984a4  research/packets/energia_breve/alcance.md
b31285cd43abd35e9713bb1e3027ddf372155a529c8c6c0d083684b48c2afbd2  research/packets/energia_breve/verificar.py
8b9006a5be1f0138b1df9e48b6120adf4cae45d3d93b02fe21b98fd4d819298a  research/packets/ondas_exactas/alcance.md
0c5436f387e7825dac7d218aee05c31cc10acefd05d7d4449bf0a8f0ded56c79  research/packets/ondas_exactas/verificar.py
0820026361d28e8ca714aa03eed88da430ff7d7d237a70567af999c9759d2619  research/packets/signos_primos/alcance.md
c71f96d295b544ffb4482a9d7821f7707261fadfdc05e0b172b286c1dfbd4bf2  research/packets/signos_primos/informe.md
c244cfba40ddb662f5581f9a3501d6552afc9f1f316c3e0d0f1f587ddd13bbfe  research/packets/signos_primos/verificar.py
d896a1193d93a847a381879f6c5911d661689fcda05040e668fb1c03628dbe98  research/reviews/lectura_ventanas/informe.md
60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334  research/reviews/lectura_copias/informe.md
a278431a9c0f21179c69d836115ffa1c759d9ff431849969b674638b6d87cf48  research/reviews/lectura_copias/control.py
c4216b53f4d18ddaa44922f5db542cf8d0fd59500d50575846fd7abebff4fbf6  research/reviews/lectura_operador/control.py
51fef88802129091fb1b67dd9277ef106c8d47a406083370d613b55ba968ba41  research/reviews/lectura_denominadores/control.py
~~~

Con Python 3.12.14 y Git 2.56.1 ejecuté los 13 programas en ambos intérpretes con sus negativos. Impuse un máximo de ocho segundos y 2.000.000.000 bytes de espacio de direcciones por ejecución mediante `subprocess.run` y `resource.setrlimit`. Los 52 resultados tuvieron los códigos esperados, 0 con `CONTROL_OK` y 10 con `VIOLATION:` en la salida normal, con diagnóstico vacío y salidas idénticas byte a byte al optimizar. En la serie medida cada modo del programa nuevo tardó menos de 1,6 s y los de antecedentes menos de 2,5 s. Estas órdenes reproducen los cuatro modos desde la raíz de la copia.

~~~sh
for f in research/packets/{operador_suave,multiplicador_primos,ventanas_farey,energia_breve,signos_primos,ondas_exactas,copias_filas,operador_filas,todos_denominadores}/verificar.py research/reviews/lectura_{copias,operador,denominadores,suave}/control.py
do
    python3 -B "$f"
    python3 -B -O "$f"
    python3 -B "$f" --self-test
    python3 -B -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/operador_suave --strict-warnings
python3 -B tools/verification/packet_gate.py check --packet-dir research/reviews/lectura_suave --allow-no-receipt --strict-warnings
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_suave/informe.md
git diff --no-index --check /dev/null research/reviews/lectura_suave/control.py
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

Pasaron ambos análisis estáticos sin errores ni avisos, con recibo del autor y sin recibo nuevo para esta lectura. `git diff --check` pasó y las dos comparaciones con `/dev/null` terminaron sin diagnóstico de espacios, código 1 por archivos nuevos. El control público de la copia contó 2.585 archivos, 482 módulos, 271 lemas y objetivos, 139 investigaciones y tres reservas. El cálculo finito comprueba identidades y falsaciones locales. El argumento asintótico es escrito, sin ejecución de Lean. No se usaron servicios externos ni se cambió el catálogo.

**Primer paso siguiente.** En (39) preservar una sola entrada y trabajar con la suma recortada sobre un subconjunto de filas escogido después. Un ensayo concreto es acotar, para dicho subconjunto $S'$ de masa fija, la diferencia entre la suma de las energías individuales y la energía de la unión. Es exactamente
$$
 \frac1n\sum_{x\in J}(D_{S'}(x)-1)_+
      \min\{|Tf(x)|^2,L^2G_n^2\}.
$$
Una cota uniforme $O(1)$ de este término para algún $S'$ de masa separada de cero bastaría por Plancherel en la unión y Markov en $S'$. Para distinguir el caso del centro común del caso general conviene empezar por los sitios de grado intermedio en $S'$, tras retirar los grados $>L^2G_n^2$ cuyo coste ya es $O(1)$ por $n^{-1}\sum_I D_{S'}^2=O(1)$. Esta estimación intermedia sigue pendiente. Corresponde al orquestador decidir la integración y cualquier promoción.
