# B-338 · Revisión independiente de las proyecciones periódicas

**Dictamen favorable como prueba escrita** a (1)–(19) del [informe de filas_periodicas](../../packets/filas_periodicas/informe.md), con las precisiones de dominio que siguen. He reconstruido también el apéndice A y el argumento de eliminación de los §§4–5. Para (1) en todos los tamaños mantengo como entrada externa el teorema de los números primos. La comparación opcional con Burgess de §3.1 sigue condicionada al enunciado citado.

La densidad se refiere a **una máscara que contiene la unión**. Para $H\le N^2$ resulta al menos $1/3-o(1)$ y para $H\le5N^2$ al menos $1/7-o(1)$. Un bloque de primos cuya unión tiene tamaño $o(N^3)$ ya obliga a ambas conclusiones. No se ha establecido la hipótesis de [B-336](../../packets/umbral_filas/alcance.md) sobre la propia unión, ni se ha mejorado $1/e$ para el #688.

Revisor Codex, lote 232, 27 y 28 de diciembre de 2026 UTC. Mi ensayo inicial fue separar los divisores del período, buscar colisiones perdidas en la parte no invertible y tratar de concentrar varias proyecciones sobre una intersección escasa. Consideré refutaciones el fallo de la estimación de caracteres en un conductor pequeño, una pérdida dependiente del número de períodos ensayados o una hipótesis global de continuidad absoluta en §5. El criterio de parada fue verificar cada una de esas dependencias o identificar la primera inferencia inválida y el alcance que quedara en pie.

## 1. Qué cuenta la proyección

Para $N$ entero que tiende a infinito sea $M=N^3$. Se elige cualquier clase por cada primo $N^2<p\le M$ en $[1,M]\cap\mathbb Z$. Denoto por $U$ la unión, por $H$ un entero positivo y por $x=H/N^2$. Para cada $C>0$ fijo el enunciado comprobado es
$$
 \inf_{\text{clases},\,1\le H\le C N^2}
 \left(\frac{|U\bmod H|}{H}-g(x)\right)\ge-o_C(1),
 \qquad
 g(x)=\max\left(\frac1{1+4x},\frac1{2+x}\right).
$$
En particular se puede elegir $H$ tras observar las clases. Si $B_H$ contiene $U\bmod H$, contando los bloques completos y el sobrante la densidad de la máscara en el intervalo difiere de $|B_H|/H$ en a lo sumo $H/M\le C/N$. La primera rama de $g$ domina hasta $x=1/3$, la segunda desde ahí. Así $g(1)=1/3$, $g(5)=1/7$ y $g(x)\to1$ al tender $x$ a cero.

### 1.1. Dos leyes de índices con las mismas filas

En $\mathbb Z/H$ tomo etiquetas de paso unidad $p$, orígenes arbitrarios, $K\asymp N$ índices consecutivos $0\le i<K$ y ley de etiquetas con $\max_b\Pr(p=b\bmod H)\le C_0 N^\kappa/H$, $\kappa=10^{-6}$. Se admiten pasos repetidos. Escribo $E(\rho)=H\sum_y\rho(y)^2$. El soporte relativo de una probabilidad es al menos $1/E(\rho)$. Para una parte de masa $\lambda$ la misma cuenta da $\lambda^2/E(\rho)$.

Si $H\le K$ cada fila llena el ciclo, incluso si $H=1$. Para índices uniformes $E(\mu)\le H\lceil K/H\rceil/K\le2$. Considero ahora $H>K$. Por inyectividad, para dos etiquetas independientes con reemplazo, $E(\mu)=H\mathbb E m/K^2$ donde $m$ cuenta sus residuos comunes. Fijado el encuentro de índices $(i_0,j_0)$ mínimo en la primera fila, cada otro encuentro $(i,j)$ da un par distinto $(i-i_0,j-j_0)$ de (5). El segundo incremento puede ser negativo. Si $\nu$ es la ley de $tp$ para $1\le t<K$ uniforme independiente y $\nu^-(y)=\nu(-y)$, resulta
$$
 E(\mu)\le H/K^2+(1-1/K)^2
 \left(E(\nu)+H\sum_y\nu(y)\nu^-(y)\right)
 \le H/K^2+2(1-1/K)^2E(\nu).
$$
Esto incluye filas iguales y parejas sin encuentros. El uno de (5) es necesario incluso para prefijos de clases reales. Por ejemplo, con $N=8$, $K=4$, $H=320=5N^2$, pasos $67,71$ y primer término $1$ hay un encuentro y ningún incremento común de los permitidos. Las diferencias de signo opuesto tampoco dan $320$. Con (6) se obtiene (7).

Para (8), $R=\lfloor(K+1)/2\rfloor$ da $2R-2\le K-1$. El índice $R-1+j-k$ de dos sorteos uniformes independientes entre $0$ y $R-1$ usa sólo sitios disponibles. En cada frecuencia aditiva, la transformada de la fila centrada es un módulo al cuadrado. Trasladarla multiplica por una fase, de modo que la norma de la media de las transformadas es máxima con todos los centros alineados. Por Parseval basta la ley centrada
$$
 \rho=R^{-1}\delta_0+(1-R^{-1})\,(\eta+\eta^-)/2,
 \quad
 \eta=\operatorname{ley}(tp),\qquad \Pr(t=u)=\frac{2(R-u)}{R(R-1)}
 \quad(1\le u<R).
$$
Para $H>K$ el segundo término no carga el cero. Por convexidad y (6),
$$
 E(\widetilde\mu)\le E(\rho)\le H/R^2+(1-1/R)^2 E(\eta)
 \le 1+4H/K^2+O(N^{-1/100000}).
$$
Pueden maximizarse las **dos cotas de soporte**. Para una fracción de índices uniformes se usa directamente (7). No he trasladado a esos índices la masa triangular.

**Precisión para períodos pequeños.** El desglose exacto del átomo de §2.2 se hace bajo $H>K$ como allí se supone. Si se lee la remisión de §2.3 a (8) también para $H\le K$, en la cota anterior hay que añadir $2H R^{-1}(1-R^{-1})\eta(0)$. Es $O(1/R)$ porque sólo cuentan los múltiplos de $H$ y los pesos son $O(1/R)$. La demostración de (6) que sigue permite $d=H$ con masa. La estimación final se conserva, y para (1) bastaba el ciclo lleno.

### 1.2. La energía sobre divisores

Sea $w$ cualquiera de las dos leyes de índices positivos anteriores o una probabilidad sobre $1\le t<K$ de máximo y variación total $O(1/N)$ extendida por cero. Para $d\mid H$ pongo $m=H/d$. El estrato $(tp,H)=d$ equivale a $t=dj$ con $(j,m)=1$. Dividir el residuo por $d$ da una biyección sobre el grupo de unidades de $m$. La medida allí es la convolución multiplicativa de la ley $P_m$ del paso y de $V_d$ de §3, de masa $\alpha_d$. El grupo de módulo uno es trivial.

El error de contar múltiplos de cualquier entero positivo $l$ hasta un extremo respecto a su longitud dividida por $l$ está acotado por uno. Sumación parcial y después inclusión y exclusión dan
$$
 \alpha_d=\sum_{a\mid m}\mu_{\rm Mob}(a)\left(1/(da)+O(1/N)\right)
 =\varphi(m)/H+O(\tau(m)/N).
$$
Además $\alpha_d\ll1/d$ por conteo. Esto vale también en el estrato del cero. Restar la uniforme da en la frecuencia principal $\alpha_d-\varphi(m)/H$ y en las demás $\widehat P_m\widehat V_d$. La ortogonalidad de caracteres de un grupo abeliano finito, obtenida por productos de sumas geométricas, da exactamente (10), incluyendo el factor $H/\varphi(m)$. Las energías de las discrepancias en todos los estratos suman $E(\nu)-1$.

Cada residuo módulo $m$ tiene a lo sumo $d$ preimágenes. Por ello $\sum_\chi|\widehat P_m(\chi)|^2\le\varphi(m)d C_0N^\kappa/H\ll N^\kappa$. La variación de $(w_{dj})_j$ está acotada por la de $w$. Aplicando (9) hasta $K/d$ y sumando por partes se obtiene, para $\chi$ no principal,
$$
 |\widehat V_d(\chi)|\ll\min(1/d,N^{-1/40000}).
$$
Para enteros de altura polinómica los factores $\tau(m),m/\varphi(m),A^{\omega(m)}$ con $A$ fijo son $N^{o(1)}$. Para cada potencia positiva arbitraria se absorben los primos grandes localmente y los pequeños con una constante por primo, uniforme en su valuación. De ahí $H/\varphi(m)\le d N^{o(1)}$.

En unidades de una millonésima del exponente de $N$, para $d\le N^{20/10^6}$ el término no principal cuesta a lo sumo $20+1-2\cdot25=-29$ antes del $o(1)$ del exponente. El error principal cuadrático es menor. Para $d>N^{20/10^6}$ las dos partes cuestan juntas $\ll N^{\kappa+o(1)}/d$, con exponente a lo sumo $-19$ en las mismas unidades. Los $N^{o(1)}$ divisores dejan margen para $-10$, que prueba (6). No se suma sobre $H$.

La comparación adicional de §3.1 es correcta bajo la cota primitiva de Burgess allí citada. El conductor es $\le m=H/d$ y la longitud es $O(N/d)$. Con el coste de divisores de la reducción del §2.3 de este dictamen se llega a $N^{-1/8+o(1)}d^{-11/16}$ para la transformada. El término no principal resulta $\ll N^{\kappa-1/4+o(1)}d^{-3/8}$, suficiente para $\kappa<1/4$ fijo. Si la ley de pasos es uniforme sobre todas las unidades se proyecta uniformemente por cada reducción sobreyectiva y basta la parte principal. Ninguna de estas dos alternativas es necesaria para el valor $10^{-6}$ del informe.

### 1.3. Primos disponibles y orden de los límites

En $(N^2,BN^2]$, $B>1$ fijo, cualquier familia de $S\ge N^{2-\kappa}$ primos da $K=\lfloor N/B\rfloor$ puntos iniciales por clase, ya que el primero está en $[1,p]$ y $Kp\le M$. Sólo se retiran los primos que dividen $H$, a lo sumo uno para $N$ grande porque dos tendrían producto $>N^4>C N^2$. El tamaño restante es $\ge S/2$ y una dirección reúne a lo sumo $1+B N^2/H$ etiquetas. Esto da (4) aun tras elegir la familia o las clases. El mismo argumento funciona para cualquier segmento de $K$ índices por fila. Como $H/K^2=B^2x+O_{B,C}(1/N)$, el resultado es $g(B^2x)-o_{B,C}(1)$.

La cota elemental diádica del autor es suficiente para $B=2$. Con $\theta(y)=\sum_{p\le y}\log p$, al usar $\binom{2h}h$ con $h=\lfloor y/2\rfloor$ se pierde a lo sumo un primo en el extremo. Sumando se obtiene $\theta(y)\le2y\log2+O(\log^2 y)$. En sentido inverso $\binom{2h}h\ge4^h/(2h+1)$. Las potencias superiores cuestan $O(\sqrt h\log^2 h)$ y en $(2h/3,h]$ la primera potencia tiene exponente cero. Restar $\theta(2h/3)$ deja $\theta(2h)-\theta(h)\ge(2\log2/3-o(1))h$. Esto da $\gg N^2/\log N$ etiquetas con $h=N^2$ y por (7) una densidad $1/6-o(1)$ para $H\le N^2$. «Todo $N$» se entiende asintóticamente en la sucesión completa.

Para toda razón fija $B>1$, el teorema clásico $\pi(y)\sim y/\log y$ implica
$$
 \pi(BN^2)-\pi(N^2)\sim (B-1)N^2/(2\log N).
$$
Basta fijar primero $B$ con $4C(B^2-1)$ arbitrariamente pequeño, porque $g$ es $4$-Lipschitz. Después se hace crecer $N$. Así se obtiene (1) sin invocar distribución en intervalos de razón variable. El umbral para $N$ es común a todas las elecciones y períodos.

Sin esta entrada se divide $(4^j,2\cdot4^j]$ en $j$ partes iguales. Una contiene $\gg4^j/j^2$ primos. Para $N_j$ el techo de la raíz del extremo izquierdo se pierden $O(2^j)$ al imponer $p>N_j^2$. Los demás cumplen $p\le (1+1/j)N_j^2$. Aquí sí vale $B_j=1+1/j$ porque ya se comprobó el número de pasos y son uniformes las comparabilidades de $K$ y la constante de (4). Los $N_j$ crecen estrictamente y $\log N_j=j\log2+O(1)$. Sus cubos sirven para el traslado de tamaños de B-336.

Si se ofrece un menú de a lo sumo $N^{\kappa/2}$ máscaras y cada fila entera entra en una, alguna recoge $\gg_B N^{2-\kappa/2}/\log N$ etiquetas, más de las exigidas. Para el límite en $B$ se toma el máximo, sobre el menú, de la densidad de la máscara menos $g(H/N^2)$. Puede cambiar la máscara ganadora. Para la sucesión elemental basta reemplazar $\log N$ por $O(\log^2 N)$ en esta cuenta.

## 2. Reconstrucción del apéndice A

### 2.1. Cuarto momento y componentes primitivas

Para un carácter primitivo no principal módulo $m$ y $J=\lfloor m^{1/40}\rfloor$, abro el cuarto momento con signos $+,+,-,-$. Las cuaternas con uno o dos valores distintos cuestan $O(mJ^2)$. En toda otra cuaterna fijo un índice simple $j$ **común a todas las componentes**. El resto chino factoriza la suma y cada carácter local es primitivo, pues una reducción local propia induciría una global.

Para $p^l\Vert m$, $l\ge2$, sea $r=\lfloor l/2\rfloor$. La aplicación $z\mapsto1+p^{l-r}z$ es un isomorfismo del grupo aditivo módulo $p^r$ sobre su imagen porque $2(l-r)\ge l$. La restricción del carácter es $e(cz/p^r)$ y $p\nmid c$, ya que de otro modo sería trivial sobre el núcleo de la reducción a $p^{l-1}$. Esto incluye $p=2$. Al trasladar $x$ en cada órbita por $p^{l-r}z$, los factores no invertibles anulan la órbita completa. En las demás la razón de los productos de caracteres es
$$
 e\left(\frac{cz}{p^r}\sum_i\sigma_i(x+b_i)^{-1}\right).
$$
Sólo pueden contribuir las raíces del polinomio $R$ de A.1 módulo $p^r$. La suma de signos nula da grado $\le2$ y $0<|R(-b_j)|\le J^3$.

Sea $a$ el mínimo entre $r$ y las valuaciones de los coeficientes. Si $t=r-a>0$, el polinomio dividido por $p^a$ tiene algún coeficiente unidad. Tres raíces distintas módulo $p^{\lceil t/2\rceil}$ que procedieran de raíces módulo $p^t$ lo impedirían. En la interpolación de grado dos, cada denominador tiene valuación a lo sumo $2(\lceil t/2\rceil-1)<t$ y cada valor tiene valuación al menos $t$. Todos los coeficientes serían divisibles por $p$. De ahí la proporción de raíces $\le2p^{-t/2}$, también suficiente si $t=0$.

Para $m_2$ producto de las potencias de exponente $\ge2$ resulta una cota para la suma completa dividida por $m$ de
$$
 2^{\omega(m_2)}m_2^{-1/6}\sqrt{\prod p^a}
 \le m^{o(1)}m_2^{-1/6}J^{3/2},
$$
por $r\ge l/3$ y $\prod p^a\mid R(-b_j)$. Si $m_2\ge J^{24}$, tras sumar hasta $J^4$ cuaternas esto cuesta $\le m^{1+o(1)}J^{3/2}$ antes de normalizar. Es suficiente.

### 2.2. Parte libre de cuadrados y multiplicidades

En el otro régimen se conservan los primos de exponente uno que evitan todas las diferencias no nulas. Se elimina por las diferencias un producto $\le J^6$. El producto conservado $n$ es $>J^{10}$, pues $m\ge J^{40}$. Agrupo primero por $n\mid m$. Hay $m^{o(1)}$ grupos. Cada factor omitido cuesta a lo sumo su módulo.

Con tres valores distintos, el repetido de signos opuestos deja un cociente de dos formas y un punto borrado. La suma completa del cociente cuesta uno por el cambio de variable, y el punto a lo sumo uno. Si se repiten signos iguales en $b$, se cambia a $1/(x+b)$. Las otras dos formas se vuelven lineales con raíces distintas y queda, salvo un punto y un factor de módulo uno, una suma de Jacobi de dos caracteres iguales no principales. En el cuadrado de módulo los cocientes $s=y/z$, $t=(1-y)/(1-z)$ dan $p-2$ posibilidades para $(1,1)$, una si $s,t$ son distintos entre sí y de $0,1$, y ninguna más. Por tanto
$$
 |J_\psi|^2=p-1-\sum_{s\ne0,1}\psi(s)^2=
 \begin{cases}1&\psi^2=1\ \text{en las unidades},\\p&\text{en otro caso}.\end{cases}
$$
La contribución por grupo es $\ll m^{1+o(1)}J^3 n^{-1/2}$.

Con cuatro valores distintos uso las letras $u,v,w,\lambda$ del autor. El cuarto punto va a $t=w(u-v)/(u(w-v))=1/(1-\lambda)$. El punto infinito va a $y_\infty=(u-v)/u$. El cociente inicial vale uno en infinito, luego el factor que multiplica a $y(y-1)/(y-t)$ es $(y_\infty-t)/(y_\infty(y_\infty-1))$. Así la suma local es exactamente $F_p(t)$ por el carácter de ese factor **menos uno**. La omisión se ha cobrado en la mayorante. Para dos traslaciones, sumar el cociente da $-1$ fuera de la diagonal y $p-1$ en ella. Se obtiene la identidad
$$
 \sum_{t\bmod p}|F_p(t)|^2
 =p(p-2)-\left|\sum_y\chi_p(y(y-1))\right|^2\le p^2.
$$
Por el resto chino, la suma de cuadrados del producto de las mayorantes $1+|F_p|$ en módulo $n$ es a lo sumo $4^{\omega(n)}n^2$. Distintas razones racionales del mismo grupo dan polos distintos módulo $n$, pues los denominadores y $1-\lambda$ son unidades y el determinante de los dos pares de productos tiene valor absoluto $\le2J^4<n$. No se pide inyectividad primo a primo.

Verifiqué (18) con la siguiente cuenta. Si $\lambda=a/b$ reducida, $ab(a-b)\ne0$, la ecuación equivale a
$$
 ((a-b)v-au)((a-b)w+bu)=-ab u^2.
$$
Fijados $b_1,u$ hay $J^{o(1)}$ opciones por los divisores con signo del producto no nulo, de tamaño $\le J^6$. Esto da multiplicidad máxima $J^{2+o(1)}$. Para máximo común divisor de los dos productos $\le J^{4/5}$, el par sin reducir se recupera con un factor entero con signo de ese tamaño. Sus descomposiciones determinan $v,w,u$ con $J^{o(1)}$ opciones y queda la traslación. La multiplicidad de esta parte es $\le J^{9/5+o(1)}$.

En la parte restante algún máximo común divisor entre un factor de cada producto es $>J^{1/5}$. En efecto, en cada primo la suma de los cuatro mínimos de las valuaciones cruzadas domina el mínimo de las dos sumas. Las dos diferencias así elegidas corresponden a aristas distintas. Para exigir que un $d\le J$ divida ambas se elige un vértice por componente y luego los otros dos en clases fijadas, con $\le J^2\lceil J/d\rceil^2$ elecciones. Sumar en $d>J^{1/5}$ deja $O(J^{19/5})$ cuaternas. Separando los cuadrados de las dos partes, los exponentes son $4+9/5=19/5+2=29/5$. Se sigue (18).

Por Cauchy, en cada grupo de módulo $n$ las cuatro entradas distintas cuestan a lo sumo
$$
 (m/n)\,J^{29/10+o(1)}\,2^{\omega(n)}n .
$$
Sumar sobre divisores y reunir los casos anteriores da (16). Esta demostración usa la media sobre razones en (17), sin requerir una estimación individual de Weil.

### 2.3. Amplificación, completado y conductor

En la ventana de (19), $V=m^{1/2+\delta}$, $|\delta|\le1/2500$, y $A=\lfloor V/J^{51/50}\rfloor\asymp V/J^{51/50}$. Es una potencia positiva de $m$ en todo el rango. El número de $a\le A$ invertibles es $A\varphi(m)/m+O(\tau(m))\ge A m^{-o(1)}$. La cota clave para la cuenta entera es
$$
 AV\ll m^{1+2/2500-51/2000}=m^{0.9753}.
$$
Así $ta'\equiv t'a$ implica igualdad entera. Agrupando por el producto común hasta $AV$ y usando dos veces la cota de divisores se obtiene $\sum W^2\le AV m^{o(1)}$ para el peso local $W$ del apéndice.

Cada desplazamiento $ab$ cuesta a lo sumo $2AJ$ sitios de diferencia simétrica. Para $x=ta^{-1}$ se extrae $\chi(a)$ antes de tomar el módulo de la suma sobre $b$. La cota para la suma trasladada, antes de dividir por el número de traslaciones y por $V$, es por Hölder
$$
 (\sum W)^{1/2}(\sum W^2)^{1/4}
 \left(\sum_x\left|\sum_{b\le J}\chi(x+b)\right|^4\right)^{1/4}.
$$
Al dividir se obtiene el segundo término de (19). En la peor esquina $AVJ^{11/10}\gg m^{1-2/2500+(11/10-51/50)/40}=m^{1.0012}$. La ganancia en el exponente es $0.0003$ antes del $o(1)$, mientras $AJ/V\ll m^{-0.0005}$. Queda la potencia $-1/5000$.

Para longitudes mayores, la reducción de unidades a cualquier divisor es sobreyectiva por el resto chino. Si $(h,m)>1$, la primitividad da una unidad congruente con uno módulo $m/(h,m)$ en la que el carácter no vale uno. Multiplicar por ella anula la transformada aditiva en $h$. En las unidades todas las transformadas tienen igual módulo y Parseval lo fija en $\sqrt m$. Inversión y suma geométrica dan $O(\sqrt m\log(2m))$, válido también al rebasar períodos completos. Para $V\ge m^{1/2+1/2500}$ basta para (19).

Para un carácter no principal módulo $m\le C N^2$, su menor divisor de inducción $r$ da un carácter primitivo no principal $\chi^*$. Reponer la condición $(j,m)=1$ por Möbius produce exactamente la fórmula de A.2, incluidos los factores $\chi^*(d)$ que se anulan. Con $V=\lfloor X/d\rfloor$ basta el tamaño si $V\le N^{1-1/20000}$. En otro caso, para $r\le N$ sirve el completado. Si $r>N$, entonces
$$
 r^{1/2-1/2500}\ll_C N^{1-2/2500}=o(N^{1-1/20000}).
$$
Se aplica (19) con módulo $r$, que ahorra al menos $N^{1/5000}$ como factor frente a $V$. El número de divisores $N^{o(1)}$ permite el exponente uniforme $1-1/40000$ de (9) para todo $0\le X\le C' N$, con $C'$ fijo. Esto cierra la dependencia de (6).

## 3. Varias máscaras

### 3.1. Constante con dos períodos

Para $H_1,H_2\mid M$ sea $h=(H_1,H_2)$, $L=\operatorname{mcm}(H_1,H_2)$. En la uniforme en $[1,M]$ cada par compatible de residuos aparece exactamente $M/L$ veces. Dado $z\bmod h$ las dos coordenadas son independientes y uniformes sobre sus fibras. Si $b_i(z)$ es la fracción permitida de la fibra, la densidad de la intersección es $\mathbb E_z b_1 b_2$ con $z$ uniforme.

Tomo **una misma ley de incidencia** $\mu$ para ambas proyecciones, tras retirar los primos divisores de $L$. Si ambas máscaras contienen su soporte, $g_0(z)=h\,\mu(z\bmod h)$ se anula donde algún $b_i=0$. En cada fibra la masa $g_0(z)/h$ se distribuye sobre a lo sumo $b_iH_i/h$ residuos. Por Cauchy, $\mathbb E_z(g_0^2/b_i)\le D_i=E_{H_i}(\mu_i)$ con cociente cero en fibras vacías. Jensen y Hölder dan
$$
 1=(\mathbb E_z g_0)^4\le(\mathbb E_z g_0^{4/3})^3
 \le \mathbb E_z(g_0^2/b_1)\,\mathbb E_z(g_0^2/b_2)\,\mathbb E_z(b_1b_2).
$$
Esto prueba (12). Para todas las filas, aplico (7) en un bloque de razón $B$ y luego $B\downarrow1$ como en §1.3. La cota es $1/((2+H_1/N^2)(2+H_2/N^2))-o(1)$, en particular $1/9-o(1)$ si $H_i\le N^2$, y $1/7-o(1)$ bajo la condición de producto del informe. Para una familia arbitraria limitada al bloque de razón fija $B$ se conservan los factores $B^2$ en las cotas obtenidas con su prefijo común. El paso a razón uno requiere suficientes filas cerca del extremo inferior. La igualdad de densidad con la media en fibras usa $L\mid M$. Por ejemplo, con $M=8$ y máscaras de múltiplos de $2$ y de $3$ sólo hay un sitio de la intersección, de densidad $1/8$ frente a $1/6$ en el ciclo.

### 3.2. El hecho de eliminación en productos

Rehice el argumento del §5 para $s$ condiciones en un producto de $d$ espacios finitos, con $s,d$ fijos. Su hipótesis es una ley testigo que las satisface y que, sobre **todas las coordenadas de cada condición juntas**, tiene densidad de segundo momento $\le C_0$ respecto del producto uniforme. El resultado es una cota positiva uniforme en los tamaños, aquí sin valor efectivo.

Supóngase que la probabilidad de las condiciones simultáneas bajo los productos $P_n$ tiende a cero. Paso a una subsucesión con los mismos conjuntos de coordenadas $e_j$ y conservo las leyes testigo $Q_n$. Las condiciones de conjunto vacío son verdaderas. Sólo se necesitan etiquetas contenidas en algún $e_j$. Las listas de bits que se añaden dependen de $P_n$ y de los indicadores, sin exigir que $Q_n$ sea producto.

1. **Refinamiento.** Para un cilindro de etiqueta $S$ e indicador $F$, parto en el nivel $k$ de la partición de $k-1$ de ese mismo cilindro. Si falla (13), la intersección de las caras testigo es medible en la nueva partición y la diferencia entre las nuevas y antiguas medias condicionales tiene correlación de módulo $>1/k$ con esa intersección. Por Cauchy y Pitágoras el segundo momento aumenta en más de $1/k^2$. No puede superar uno. Se rellenan con indicadores cero los pasos sobrantes hasta $k^2$ y se obtiene una lista común en cada nivel. Las etiquetas nuevas son subconjuntos propios de $S$. La iteración numerable funciona porque cada solicitud involucra sólo un número finito de bits y en la etapa siguiente pueden atenderse todos los cilindros de la lista previa. Para un cilindro de etiquetas que no contienen a $S$, fijo las coordenadas externas. Cada factor deja libre al menos una coordenada de $S$. Agrupar por una de las que deja libre da exactamente una prueba de (13). La independencia de las coordenadas bajo $P_n$ permite integrar de nuevo.

2. **Límites simultáneos.** Extraer una diagonal para las dos leyes de todos los cilindros da leyes $P,Q$ de los registros $X_S$. Las probabilidades consistentes de prefijos definen esas leyes por subdivisión de un intervalo. Para sucesos observables en todas las etiquetas $S\subseteq e_j$ vale (14) por Cauchy bajo $P_n$ y paso al límite primero en el álgebra y luego por aproximación en $P+Q$. No se necesita tal cota en la lista global.

3. **Independencia condicional.** Para cada partición finita de (13) se puede pasar al límite en la integral de la media condicional contra cualquier cilindro. En átomos de masa límite positiva se toma el cociente, y las contribuciones de los demás tienden a cero. En la ley límite las medias para un mismo $F$ son proyecciones sobre espacios crecientes. Los incrementos son ortogonales y la suma de los cuadrados de sus normas está acotada. El límite en norma dos de las medias es medible en las etiquetas estrictamente menores, y por (13) tiene las integrales de $F$ contra cualquier cilindro de etiquetas que no contienen a $S$. Por aproximación esto da (15). El refinamiento importa. En tres bits uniformes $x,y,z$, la correlación de $1_{x=y}-1/2$ con $1_{x=z}1_{y=z}$ es $1/8$. Condicionar sólo por las otras dos igualdades ya determina si $x=y$. Sin añadir datos de las caras, la ley de los tres indicadores carece de la propiedad (15) para $S=\{x,y\}$.

4. **Generación.** En orden creciente del tamaño de $S$, la información pasada contiene todas las etiquetas propias inferiores y está contenida en la del lado izquierdo de (15). Por la propiedad de torre se puede usar un núcleo de probabilidades de los prefijos de $X_S$ que sea función sólo de los registros estrictamente inferiores. Hay una sola excepción nula en esos registros para todas las condiciones de consistencia, por numerabilidad. Se fija allí una ley constante. Así se obtienen funciones medibles de uniformes independientes $U_S$ por particiones sucesivas de $[0,1)$. La inducción por turnos da la ley $P$ y funciona también sobre cualquier familia cerrada por subconjuntos.

5. **Sorteo inverso.** Dados los registros, en cada turno se sortea en la intersección de las clausuras de los intervalos de prefijos. Cuando la longitud límite es positiva la preimagen es ese intervalo salvo extremos. Hay a lo sumo numerables átomos. Si la longitud es cero se recupera el punto original casi seguramente. Los extremos de prefijos forman un conjunto condicionalmente nulo. Se puede definir un valor fijo en casos imposibles, incluido un punto límite igual a uno. Las elecciones son medibles porque los extremos lo son. El núcleo inverso conjunto bajo $P$ es el producto de los inversos de los turnos, dados los registros. En efecto, en la generación directa toda dependencia de los turnos siguientes respecto de una uniforme previa pasa por los registros. Reemplazar primero la última uniforme por su inversa y después las anteriores conserva las integrales de productos de funciones de las uniformes y los registros. Esto prueba la identidad conjunta y la de cada familia cerrada por subconjuntos.

6. **Uso de $Q$.** Se generan registros con $Q$ y se aplica ese mismo núcleo inverso. Restringido a $S\subseteq e_j$, el núcleo sólo usa los registros de esa familia. Por (14) cualquier conjunto nulo para la ley local de registros y uniformes bajo $P$ sigue siendo nulo, integrando su probabilidad condicional. En particular las uniformes locales tienen ley absolutamente continua respecto del producto de Lebesgue y la generación directa recupera los bits locales casi seguramente. Se obtienen todas las condiciones a la vez por finitud de $s$.

7. **Cubo común.** Las condiciones generadas son sucesos medibles en las uniformes locales y su intersección tiene medida producto cero por el límite de cilindros. Para cada indicadora, sus medias en cubos diádicos convergen en norma dos por densidad de las funciones escalonadas y contracción. Hay una subsucesión común con errores cuadráticos sumables. Por tanto hay convergencia puntual casi en todas partes en cada espacio local. Bajo la ley de uniformes obtenida de $Q$ se puede tomar un punto que satisface todo y donde esas medias tienden a uno. En un único cubo diádico global suficientemente fino la fracción de fallo de cada condición es menor que $1/(2s)$, pues la proyección del producto uniforme del cubo es la uniforme del cubo local. La intersección tiene entonces medida positiva, contradicción. El caso $s=0$ es inmediato.

### 3.3. De los cilindros al intervalo de (11)

Fijados $B,C>1$, el número $r$ de máscaras y $\lambda>0$, se usan $\ge N^{2-\kappa}$ etiquetas y $K=\lfloor N/B\rfloor$ puntos por etiqueta. Se retiran los primos divisores de $L\le C M$, a lo sumo uno eventualmente. Conservamos una fracción fija de los aciertos. Para cada proyección módulo $H_j\le C N^2$, (7) da energía acotada, uniformemente en todas las elecciones. Si se condiciona por un suceso de probabilidad $\tau$, la densidad de cada proyección sube a lo sumo por un factor $1/\tau$ y su segundo momento por $1/\tau^2$.

Basta una celda aceptada de las $2^r$ posibles respuestas, usando los complementos que procedan. Para $L\le M$, se elige con probabilidad al menos $\lambda/2^{r+1}$ para $N$ grande. En un período las cifras de cada potencia prima son uniformes independientes bajo la ley producto dada por el resto chino. Agruparlas según qué máscaras las leen deja $\le 2^r$ coordenadas. Leer las coordenadas completas de una prueba equivale por biyección a conocer su residuo. Se satisfacen exactamente las hipótesis del §3.2 y la densidad positiva pasa al intervalo por los períodos completos que ocupan al menos la mitad.

Si $M<L\le C M$ se retiran primero los extremos de longitud $\sigma M$ con $\sigma>0$ fijo pequeño. Cada fila tiene allí a lo sumo $2(\sigma M/p+1)$ sitios, fracción $O_B(\sigma+1/N)$. Queda masa fija para escoger la celda. La identidad del resto chino da $x/L$ módulo uno como suma de funciones separadas de las $d$ coordenadas agrupadas, al expandir cada residuo de potencia prima en sus cifras. Se retiene una combinación de arcos de longitud $\le\sigma/(2Cd)$ con probabilidad todavía separada de cero. Cada coordenada pertenece a alguna prueba por minimalidad de $L$, luego el segundo momento de su marginal está acotado por el de esa prueba por Cauchy. Se puede aplicar el §3.2 con las condiciones unarias adicionales. Cualquier solución dista en fase a lo sumo $\sigma/(2C)$ de una observada, situada entre $\sigma M/L$ y $(1-\sigma)M/L$. Como $M/L\ge1/C$, todas están en $[1,M]$. Se obtiene (11), con constante dependiente sólo de $B,C,r,\lambda$.

Para el bloque diádico las longitudes están entre $\lfloor N/2\rfloor$ y $N$. Se recubren por a lo sumo tres segmentos de $K$ índices cada una, permitiendo solapamientos. Escoger el mejor por fila preserva al menos la tercera parte de la fracción global de incidencias señaladas. El argumento de energía ya permitía mover el origen. En el ejemplo de tres máscaras de §4, $h,h+1,2h+1$ son coprimos dos a dos, así que sus cubos dan tres alfabetos independientes de tamaño comparable con $N=h(h+1)(2h+1)$. Sus productos por parejas son $O(N^2)$ y el mínimo común múltiplo es $M$. El resultado no requiere que las condiciones por parejas sean independientes.

## 4. Aplicación al #688 y límites

### 4.1. La condición suficiente sigue abierta

Cotejé los §§1 y 5 de [B-336](../../packets/umbral_filas/informe.md), la [revisión de su hipótesis](../lectura_septima/informe.md) en §§1 y 5 y §1 de [B-324](../../packets/descuento_general/informe.md). Para $0<a<1$ fijo uso $f_m(a)$, el mínimo de la densidad de la unión en $[1,m]$ eligiendo una clase de cada primo de $(m^a,m]$, y $f(a)=\liminf_m f_m(a)$.

La cota de $\theta$ da $\pi(y)\ll y/\log y$ separando en $\sqrt y$. En $\log(\lfloor y\rfloor!)$, quitar los pisos de las primeras potencias cuesta $O(\theta(y))$ y las potencias siguientes cuestan a lo sumo $y\sum_{j\ge2}\log j/(j(j-1))=O(y)$. La comparación con la integral da $\sum_{p\le y}(\log p)/p=\log y+O(1)$. Por sumación parcial contra $1/\log y$, en $2\le X\le Y$,
$$
 \sum_{X<p\le Y}\frac1p=\log\frac{\log Y}{\log X}+O(1/\log X),\qquad
 \prod_{X<p\le Y}(1-1/p)=\frac{\log X}{\log Y}(1+O(1/\log X)).
$$
El coste de los cuadrados al tomar logaritmos es $O(1/X)$. Esta forma de (2) vale para intervalos que se contraen y para la aplicación a longitudes cortas.

En una sucesión estrictamente creciente de enteros $m_j$ con $\log m_{j+1}/\log m_j\to1$ tomo $r=m_j\le m/\log m<m_{j+1}$. Entonces $r/m\to0$, $\log r/\log m\to1$ y al final $m^a<r$. En cada bloque completo de longitud $r$ se trasladan las clases de $(m^a,r]$. Completar las de $(r^a,m^a]$ cuesta a lo sumo $\log(\log m/\log r)+o(1)$ en densidad, incluido el redondeo $O(\pi(r)/r)$. Esto da $f_m(a)\ge f_r(a)-o(1)$ y por restricción a la subsucesión se obtiene igualdad de límites inferiores. Se aplica a los cubos de $2^j$, de $j!$ y de los $N_j$ de §1.3. Sólo se transfiere un dato de **unión real**.

En el intervalo original $[1,n]$ ordeno los primos $n^c<r\le n$ en sentido decreciente. Con primer punto $s_r\in[1,r]$ la fila tiene longitud entera $m=1+\lfloor(n-s_r)/r\rfloor$. Un primo anterior $p$ induce la clase de índices $1+(z_p-s_r)r^{-1}\pmod p$. La suma de los tamaños de las uniones anteriores en los índices de cada fila es $W=\sum_x(D(x)-1)_+$, pues se cobra cada acierto posterior al primero una vez. Con $h$ huecos se tiene
$$
 h/n=1+\log c+W/n+o(1)
$$
uniformemente sobre las clases para cada $0<c<1$ fijo por (2).

Si $f(a)\ge d>0$ con $a>1/(e-1)$, se eligen $1/e<c_0<c_1<a/(1+a)$. Para $c_0<t=\log r/\log n\le c_1$ se tiene $m^a>r$ uniformemente para $n$ grande, de modo que está disponible toda la franja auxiliar. Se cobra al menos $d-o(1)$ de **cada** fila del tramo porque el mínimo de las longitudes tiende a infinito. La suma de $m/n=1/r+O(1/n)$ da $W/n\ge d\log(c_1/c_0)-o(1)$ para cada $0<c<1/e$. Excluir todos los cortes fijos estrictamente entre $\exp(-1-d\log(c_1/c_0))$ y $1/e$ basta para la cota del informe por monotonía.

Para $a=2/3$, suponiendo $f(a)\ge1/7$, en $9/25<t\le7/16$ se tiene $r<m$ eventualmente. Falta completar en los índices los primos de $(m^a,r]$, incluido el propio $r$ si procede, con clases independientes sólo para esa fila. Si la parte disponible de la franja ocupa una fracción $u$, el hueco medio tras completar es
$$
 (1-u)\left(\min(1,a(1-t)/t)+o(1)\right)\le6/7+o(1).
$$
El mínimo permite el redondeo en $t=2/5$ en ambas direcciones. El producto está separado de cero y el error es uniforme porque $\log m/\log n=1-t+o(1)$. De ahí $u\ge1/7-o(1)$ hasta $2/5$ y $u\ge1-9t/(7(1-t))-o(1)$ hasta $7/16$. Al sumar, (2) permite integrar por aproximación por escalones con peso $dt/t$. La integral total coincide con (3),
$$
 B_*=\tfrac17\log(10/9)+\log(35/32)+\tfrac97\log(15/16).
$$
El control da $B_*+1+\log(0.35999)>0.000006536625$. Restringir una asignación en el corte $0.35999$ a los primos del corte $9/25$ sólo puede disminuir $W$. Así, bajo la hipótesis, quedarían huecos lineales en el corte menor y $\limsup\varepsilon_n\le0.35999$ aun si no se alcanza el supremo finito.

### 4.2. Pruebas adversas de §6

El bloque $(N^2,2N^2]$ por sí solo suma a lo sumo $N\pi(2N^2)=O(M/\log N)$ incidencias, también con un centro común. Basta para (1) usando $B\le2$ y para (11) en las subfamilias del bloque. Si se quiere un solo ejemplo que contenga los ensayos de **todo $B$ fijo** de (11), basta tomar $(N^2,N^2\sqrt{\log N}]$. Suma a lo sumo $N\pi(N^2\sqrt{\log N})=O(M/\sqrt{\log N})$ incidencias y acaba incluyendo cada uno de esos bloques. Por tanto una unión escasa puede forzar todas las cotas sobre máscaras aquí auditadas. Permitir $o(M)$ errores de pertenencia por sitios podría borrar todos esos ensayos.

En la franja completa $N^2<p\le N^3$ las incidencias suman $(\log(3/2)+o(1))M$. Con centro común las demás posiciones son disjuntas porque el producto de dos pasos supera $M$ y sólo cuesta $O(\pi(M))$ el centro. Con clases uniformes independientes el hueco medio es $2/3+o(1)$ por el producto de (2). Ninguno de estos ensayos establece el mínimo.

Para $k\to\infty$ y $Y=\exp((\log k)^2)$, en cada primo $\ell\in(k,Y]$ se evitan a lo sumo $k$ orígenes para cualquier paso. El resto chino da un origen módulo el producto $H$ de esos primos. La densidad de unidades en el ciclo es $(1+O(1/\log k))\log k/\log Y$. En $M\ge kH$ el error de densidad del intervalo es $\le1/k$. Para $M/k<p\le M$ el representante en $[1,H]$ es $\le p$ y la clase entera tiene a lo sumo $\lceil M/p\rceil\le k$ puntos, todos permitidos. La cota diádica da $\log H\gg Y$, luego $k=M^{o(1)}$ y la masa recíproca de esa franja tiende a cero. Si $k\ge M^\theta$ con $\theta>0$ fijo y $H\le M$, como mucho $1/\theta$ factores primos distintos superan $k$ y prohibir un residuo por cada uno cuesta $o(1)$ de densidad. Para un factor menor o igual que $k$, toda progresión de $k$ términos con paso unidad pasa por el residuo prohibido.

**Primer paso siguiente.** En los cubos de $N=h(h+1)(2h+1)$ conservar las tres coordenadas coprimas del §3.3 y añadir al bloque diádico las filas de $(M^{3/4},M^{4/5}]$, de masa recíproca fija. Bajo $|U|=o(M)$ se puede ensayar si las relaciones por parejas de cifras de las filas añadidas, recortadas por multiplicidad, capturan una fracción fija de las incidencias diádicas con intersección de densidad decreciente. (11) excluiría esa consecuencia. Se necesita demostrar ambas propiedades usando las filas nuevas. Los bloques de razón fija cerca de $N^2$ por sí solos fallan en la prueba anterior.

## 5. Fuentes, controles y alcance

Reserva $232$ en `2e7877925e12f7c1a750ef47609df58fd94b60ea`, copia `7c12a441e003e5af0c2786759815662de8c68717` de `r20/lectura_periodos338`, versiones `138/15/291` del estado, prioridad y catálogo. Entre reserva y copia sólo cambió el catálogo. Leí las instrucciones de entrada, el procedimiento, el estado, el obstáculo, la ficha y el relevo de B-338. Consulté parcialmente el diario y la tabla de intentos. `main` coincidía con la copia al principio. En el cotejo con `268a1573338e292fb77de18b86e472a79a82e7fe`, versiones `138/15/294`, permanecían iguales la ficha, la reserva, el relevo y las siete fuentes de la tabla. Sin remoto configurado.

Producción de `filas_periodicas` en `3d46ef3b3cdc56f14dfcf9b93e88781405f32664`. Comprobé los dos archivos contra ese objeto Git y contra las huellas del relevo. Los otros cinco archivos se cotejaron con la ficha.

| Fuente | SHA-256 |
|---|---|
| [Informe de B-338](../../packets/filas_periodicas/informe.md) | `67ccb4e71c582ee3554c8f4708fccd264fe20e89af72139b7bb870ae6d331744` |
| [Control de autor](../../packets/filas_periodicas/verificar.py) | `a41eaf8a43b88d78d5ea6e64333d3e0cfc9c407b5ef4620fb1faf182d06aac2b` |
| [Obstáculo](../../../docs/research/bottleneck-brief.md) | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| [B-336](../../packets/umbral_filas/informe.md) | `acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756` |
| [Alcance de B-333](../../packets/rectas_digitos/alcance.md) | `054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d` |
| [Alcance de B-324](../../packets/descuento_general/alcance.md) | `c8a68a4cbb627fd143c4c30e4dd15018886f9bfbfd103057f8fab66cdc0fb3ed` |
| [Kakeya aritmética](../../../concentracion/ronda6/kakeya.md) | `a1586f015cb105e430ba6eeb000247bfddaa20367c7c8c4acbd1115c53dcc6ac` |

La revisión matemática cubre los §§1–6 y el apéndice A completos de B-338. El apéndice B se cotejó en fuentes, programas y resultados reproducibles. Verifiqué la aplicación del teorema de los números primos de Hadamard y de la Vallée Poussin en la formulación explícita de §2.3. No revisé las demostraciones históricas de ese teorema o de Burgess, ni cuestiones de prioridad. Tampoco se presupone el resultado sobre grupos rígidos de B-333, la construcción de listas de B-324 o estimaciones de Kakeya de otros trabajos. Los resultados adicionales de esos antecedentes quedan fuera de este dictamen. No hay verificación en Lean.

**Control de autor.** Revisé los dos signos de (5), las dos elecciones de índices, las cuentas de intersección, el incremento de energía, las razones dobles, las sumas cuadráticas y los traslados en potencias de primos. El resto de la serie logarítmica está acotado por la cola geométrica desde grado 69 con el denominador mínimo de la cola. En el caso adverso elimina la orientación negativa, que era necesaria para los pasos $37,47$ módulo $12$. El ensayo de estratos del autor calcula la parte no principal como diferencia de cuadrados. Por ello elegí reconstruir los caracteres individualmente.

**[Control independiente](control.py).** SHA-256 `dc95ab23efeaf8baf05d4b88154957505f1a05c4bd1fc4eb8b7e928f20ff5f24`. Sólo usa enteros y racionales de la biblioteca estándar.

* Para cada divisor de $240$, reconstruye el dual por descenso de los caracteres de $C_2\times C_4\times C_2\times C_4$. Contrasta (10) con el cuadrado directo en 160 leyes que incluyen períodos menores que $R$ y pesos no uniformes. En `--self-test` omite sólo las frecuencias no principales de estratos $d>1$. Con $H=12$, pasos $67,71,73$ e índices positivos $1,2,3$ el valor de $E(\nu)-1$ pasa indebidamente de $25/27$ a $7/9$. Los estratos $d=2,3$ aportan cada uno $2/27$ de diferencia.
* Para $4\le H\le26$ y $3\le K<H$ recorre los 62 580 casos de paso relativo invertible y traslación. En 148 parejas de longitud y paso para sus períodos no hay diferencia común. Verifica además que, entre todas las traslaciones, alinear los centros maximiza el producto escalar triangular.
* Recorre 1 649 polinomios primitivos de grado a lo sumo dos en los módulos ensayados y 86 órbitas de caracteres en potencias primas, 29 estacionarias y 57 con cancelación. Para caracteres de orden cuatro en $101$ y $113$ comprueba la igualdad de sumas complejas con el punto omitido. De 123 razones distintas sólo hay 87 imágenes en $101$, y se recuperan las 123 en el producto. Es una comprobación de la inyectividad por altura $2J^4<101\cdot113$ con $J=8$, sin exigir el tamaño asintótico de (16).
* Comprueba los 63 caracteres no principales módulo $240$ en 241 longitudes por inclusión y exclusión, y la autocorrelación de los primitivos frente a la suma de Ramanujan. En un ejemplo de amplificación con $A=7,V=15,J=3$ el cuadrado de pesos suma 34 y el cuarto momento completo 288. Con $A=17$ se pierde la igualdad entera, pues $15\cdot17\equiv15\cdot1\bmod240$.
* Para (12) prueba la intersección en $M=1000$ con 175 sitios y el fallo de la igualdad de densidad al recortar en $M=8$. En $M=25^3$ con períodos $554,12,15$ y $L=16620$ verifica todas las fases y la separación del borde mediante 160 arcos por coordenada. Se ocupan 6 794 celdas de arcos con puntos del tramo central, con hasta dos de ellos por celda. Incluye la correlación previa al refinamiento del §3.2.
* Para (3) compara exponenciales de racionales con $(10/9)(35/32)^7(15/16)^9$ y $100000/35999$. Para $0<x\le2$ se corta la serie de $\exp(x)$ en el grado 25 y se acota la cola por el último término por $x/(26-x)$. Las cotas certifican el margen en el §4.1. Los casos finitos no demuestran los pasos asintóticos ni la eliminación en el límite.

Con Python 3.12.14 y Git 2.56.1 ejecuté desde la raíz de la copia los siguientes comandos, equivalentes a las llamadas con tope de tiempo y memoria.

~~~sh
for f in research/packets/filas_periodicas/verificar.py research/reviews/lectura_periodos338/control.py
do
    python3 -B "$f"
    python3 -B -O "$f"
    python3 -B "$f" --self-test
    python3 -B -O "$f" --self-test
done
for f in research/packets/umbral_filas/verificar.py research/packets/rectas_digitos/verificar.py research/packets/descuento_general/verificar.py research/reviews/lectura_septima/control.py
do
    python3 -B "$f"
done
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_periodos338/informe.md
git diff --no-index --check /dev/null research/reviews/lectura_periodos338/control.py
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

Con límite de siete segundos y 2 GiB de espacio de direcciones por proceso, las ocho ejecuciones del primer bucle dieron códigos 0 y 10 según correspondía. Ambos modos de optimización coincidieron byte por byte y no hubo diagnósticos en la salida de error. El máximo de tiempo observado en esa serie fue 1,033 s y el pico de memoria residente de los hijos fue 14 408 KiB. La salida ordinaria del autor coincide con su recibo. Se obtuvieron estas cuatro salidas distintas.

~~~text
CONTROL_OK (21685562321, 21679025695) [(150, 161, 23, 26), (90, 85, 34, 26), (870, 1335, 190, 180), (752, 919, 215, 180)] (75, 510) 15 13 (4, 4, 4, 3, 3, 2) (123, 31680) (14, 34, 142, 254) 395
VIOLATION: primer indice 12 3 37 47 3 0
CONTROL_OK 160 25/27 (62580, 148) (1649, 29, 57) (123, 87, 123) (15183, 34, 288) (175, 6794, 2) 6536625
VIOLATION: estratos 12 7/9 25/27
~~~

Los cuatro controles del segundo bucle dieron `CONTROL_OK` y código 0. En B-336 se reprodujo `(98376869711, 21685562321, 114224719) (-7773, 21648047880) 30800 (33, 37, 33) 113 4`, en B-333 `rango (42, 49, 6, 49)`, en B-324 `diferencias (144, 45)` y en el control de lectura de B-336 el comienzo `(21685562321, 6536625, 98376869711, 114224719)`.

`git diff --check` terminó con código 0. Los dos cotejos de archivos nuevos contra el vacío dieron 1 por diferencia de contenido, sin errores de espacios. El control local dio `3002 archivos, 515 módulos, 310 lemas y objetivos, 198 investigaciones y 4 reservas. Control local OK.` Los dos archivos de la revisión quedan sin añadir al índice ni confirmar.
