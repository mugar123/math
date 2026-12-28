# B-373 · Revisión de los terceros segmentos

Codex, revisión independiente `lectura_terceros373`, lote 297 del 28 de diciembre de 2026 UTC. Los números de secciones y fórmulas sin otra atribución remiten al [informe de `terceros_segmentos`](../../packets/terceros_segmentos/informe.md).

**Dictamen favorable como prueba escrita de los teoremas 1–3, el lema 4, la proposición 5 y (20)–(23), con las precisiones siguientes.** He reconstruido §§1–10 y contrastado el §11 y el [cálculo del autor](../../packets/terceros_segmentos/verificar.py).

* En la primera justificación de §5.3 hay que tomar $E=2$ en vez de $E=1$ para usar §4.1 con todos los pasos primarios. El segundo argumento del mismo párrafo da directamente la cota correcta. Ningún exponente cambia.
* El cero se refiere a **tres sitios distintos**, en la realización original, sobre las aristas de $A$ que pasan la nueva selección. Para pasos auxiliares en los extremos se mantiene la lista previa del teorema 1.3. La conclusión sobre las rectas largas se refiere a la recta entre las dos visitas de una misma clase de la franja, aunque la etiqueta sea inactiva.
* La referencia más general de §7.4 sigue bajo la hipótesis escasa. La pérdida de aristas entre grupos racionales es $o(L_* M)$ en esa escala. Los testigos aún se buscan con el $L$ original. El teorema 3, con unión de tamaño $\gg M$, solo impone abundancia local de contactos a todas las posiciones de las etiquetas extremas.
* Queda abierta la exclusión de la unión escasa. La prueba no mejora por sí sola el $1/e$ del #688. Separo en el anexo A un ensayo propio sobre (23), ajeno al dictamen.

## 1. Hipótesis y falsación

Tomo $a=0.582$, $b=0.5821$ exactos y $M$ entero tendiendo a infinito. En $I=[1,M]\cap\mathbb Z$ hay una clase completa $X_p$ de representante $1\le c_p\le p$ por cada primo $M^a<p\le M^b$. Uso $U=\bigcup X_p$, $d(x)=\sum_p1_{X_p}(x)$ y $J=\sum_x\binom{d(x)}2$. Como $pq>M$, una pareja de etiquetas comparte a lo sumo un sitio y dos sitios distintos pertenecen juntos a lo sumo a una etiqueta. Para los teoremas 1 y 2, la proposición 5 y §9 se supone $|U|=o(M)$. Pongo
\[
 K_p=M/p,\quad H_p=\sqrt{K_p},\quad
 H_-=M^{0.20895}\le H_p<H_+=M^{0.209},\quad K_-=H_-^2,\quad
 L=\left\lfloor\min\left(M^{0.0001},\sqrt{M/|U|}\right)\right\rfloor .
\]
En ese supuesto $L\to\infty$ sin tasa mínima y $L|U|=o(M)$. En [B-365](../../packets/segmentos_propios/informe.md) (9) basta la cota diádica del binomial central para $\sum_{p\le X}\log p\ll X$. Así $\pi(X)\ll X/\log X$ y los pisos de las primeras potencias en $\log(\lfloor X\rfloor!)$ cuestan $O(X)$. Las potencias superiores cuestan $O(X)$ por $\sum_{k\ge2}\log(k)/(k(k-1))<\infty$. Se deduce $\sum_{p\le X}(\log p)/p=\log X+O(1)$ y por sumación parcial masa recíproca $\log(\beta/\alpha)+O(1/\log M)$ en toda subfranja fija de exponentes $0<\alpha<\beta$. En un tramo de longitud $\tau M+O(1)$ hay $(\tau\log(b/a)+o(1))M$ incidencias. Cauchy da $2J+\sum d\ge(\sum d)^2/|U|$, luego $J\gg M^2/|U|$ bajo la hipótesis escasa.

Probé primero si el tope de [B-365 §12.2](../../packets/segmentos_propios/informe.md) podía seguir alcanzándose por índices de contenido grande. Después busqué pérdida de uniformidad en las listas que dependen de los multiplicadores, reutilización indebida de un primo y ciclos contados varias veces en un mismo sitio. El criterio de cierre fue localizar el primer fallo en cada implicación o reconstruirla hasta sus cuantificadores originales. El [control independiente](control.py) incluye clases donde las dos primeras divisibilidades sí dan el tercer segmento y otras donde fallan con niveles opuestos.

## 2. De las clases a la altura de los índices

### 2.1. El lema 4

Si $h$ sitios de grado $>\sqrt M$ suman $T$ incidencias, Cauchy por etiquetas da $T^2\le M^b(T+h(h-1))$. Para $h>0$ uso $h<T/\sqrt M$, de donde $T(1-M^{b-1})\le M^b$. Así $h=O(M^{b-1/2})$. Hay $O(M^{2b-1})$ posibilidades para un tercero con las dos visitas en sitios grandes distintos.

Para los otros sitios reproduje la adaptación de [B-241 §§3–4](../../packets/curvatura/informe.md). Una etiqueta excepcional con al menos $B=\lceil M^{0.501}\rceil$ vecinos de grado de encuentro $\le\sqrt M$ da $\lfloor M^{0.4179}\rfloor$ puntos $(p,c_p+jp)$ distintos de altura $\le 2M$. Fijo $B$ vecinos y desplazo la marca de $x_{pr}=c_p+j_rp$ a $(r,l=j_r-j)$. Cumple $r\mid Y+lX-c_r$. Hay $O(M^{b+0.418})$ marcas posibles, una a lo sumo por primo en cada punto. Es importante que la traslación preserve el $x_{pr}$ que justificó la marca.

Con $R=\lceil M^{0.4994}\rceil$ y $H(k)=\binom{k+2}2$ para $k\ge0$, el rango completo que se intenta descartar es $N=H(R)$ en el plano o $N=H(4R)-H(4R-d)$ en una curva irreducible racional primitiva $F$ de grado $d\le R$. Los incrementos de dimensión por grado son a lo sumo $D=R+1$ o $D=d$, respectivamente. En la curva se apartan primero las marcas cuya recta divide a $F\bmod r$. La homogeneización sigue siendo no nula módulo $r$, incluso al bajar el grado afín. La multiplicación por cada potencia de la recta restante es inyectiva en el cociente, por coprimalidad, sin requerir reducción irreducible. Al filtrar por tales potencias hay a lo sumo $D$ columnas en cada nivel. Se levantan las columnas como múltiplos enteros de esa potencia y se completa con múltiplos de $F$ de evaluación cero. El cambio en el espacio entero completo es invertible en la localización en $r$. Al deshacerlo, cualquier menor en las $v$ filas de esa marca tiene valoración al menos $\sum_{i<v}\lfloor i/D\rfloor\ge v^2/(2D)-v/2$.

Para un primo fijo, Laplace permite sumar las cotas de los bloques disjuntos, con distinta base de prueba para cada bloque. Si hay entre $B/2$ y $B$ marcas por fila y un menor completo no nulo, su logaritmo en base $M$ es $O(NR)$. Por las valoraciones no negativas, $\log_M r\ge a$ y Cauchy sobre las marcas,
\[
 B^2/M^{1.0001}\ll D(R+B)/N\ll 1+B/R.
\]
Los exponentes $0.0019>0.0016$ lo impiden.

El caso plano da un polinomio de grado $\le R$. Asigno cada punto a un factor racional irreducible. Si uno recibe más de $100Rd$ puntos, la cota de intersección $dk$ con otro polinomio coprimo de grado $k$ garantiza el rango completo sobre más de $4Rd$ puntos para $k=4R$. Para esa cota basta separar las primeras coordenadas y asegurar los dos coeficientes principales con un cambio lineal racional genérico. El determinante de Sylvester tiene grado a lo sumo $2dk+\binom d2+\binom k2-\binom{d+k}2=dk$ y no es nulo.

* Para $d=1$, $F=AX+CY+E$ tiene altura polinómica por dos puntos. Con $C=0$ no se pierde ninguna marca. En otro caso una perdida exige $r\mid Cx_{pr}+E$, con $O(1)$ primos por sitio salvo en un posible cero, que cuesta $\le\sqrt M$. La pérdida es $O(M^{0.418}+\sqrt M)=o(B)$.
* Para $d\ge2$ uso $J'=H(4d)$ y rango $m\le J'-H(3d)$, así $m/(J'-m)\le7/9$. Con $T'=\lfloor M^{100d}\rfloor$, $(3J'(2M)^{4d})^m<(T'+1)^{J'-m}$ uniformemente. Restar dos vectores de coeficientes con las mismas evaluaciones en $m$ filas independientes da $FC'\ne0$ entero de altura $\le T'$ por intersección y Gauss. La medida univariante de Mahler es multiplicativa, está acotada por el máximo en el círculo al reflejar las raíces exteriores y domina los coeficientes salvo $2^{\deg}$. Aplicándola primero en $Y$ con $|X|=1$ y después en $X$ a cada producto $F_i C'_j$ con $C'_j\ne0$, cuya segunda parte tiene medida $\ge1$, resulta $\|F\|_\infty\le 2^{5d}J'T'$. La curvatura $K=F_Y^2F_{XX}-2F_XF_YF_{XY}+F_X^2F_{YY}$ no es múltiplo de $F$. Hay un punto racional con $F_Y\ne0$ por intersección, y de lo contrario la gráfica local tendría segunda derivada nula y tangente racional como factor. Se pierden $\le3d^2$ puntos por $K=0$. En los restantes cada recta que divide la reducción da $F_X=lF_Y$ y $F_{XX}-2lF_{XY}+l^2F_{YY}=0$ módulo $r$, luego $r\mid K$. Como $0<|K|\le M^{O(d)}$, se pierden $O(d)=o(B)$ marcas por fila.

Quedan más de $4Rd$ puntos y se contradice la cota de rango en la curva. Sumando $100Rd$ sobre los factores y dividiendo por las traslaciones salen $O(M^{2(0.4994)-0.4179})=O(M^{0.5809})$ excepciones.

### 2.2. Dos niveles y los contactos previos

Sean $x=x_{pq}$, $y=x_{pr}$, $z=x_{qr}$ distintos, $\xi=(y-x)/p$, $\eta=(z-x)/q$, $\kappa=(y-z)/r$. Con $g=\gcd(\xi,\eta,\kappa)$, $B_*=\max(|\xi|,|\eta|,|\kappa|)/g$, el signo correcto sale de $p\xi-q\eta=r\kappa$.

Con $Z(x)=(x,\lfloor\theta x+\rho\rfloor)$ y $\Phi(u,v)=(u/\sqrt M,\sqrt M(v-\theta u))$, el primer nivel $A$ de (5) exige $h\xi\equiv-A\bmod t$. Hay a lo sumo $(t,\xi)$ restos. Al fijar ambos restos y escribir $h=h_0+tu$, $h'=h'_0+t'u'$, los radios admisibles son $\alpha=E/(ptH_p)$, $\beta=E/(qt'H_q)$ para $E=M^{0.001}$. Ambos son $\ge1/M$ ya que $t\le EH_p$ y $t'\le EH_q$. El entero $qu-pu'$ recorre un intervalo de longitud $2pq(\alpha+\beta)$ y tiene $O(1)$ representaciones por los rangos de $u,u'$ y la coprimalidad. Por tanto la medida por par de restos es $O(pq\alpha\beta)$. Sumo usando $\sum_{t\le EH_p}(t,\xi)/t\le\tau(|\xi|)(1+\log M)$, y análogamente para $\eta$. Con $O(E^2)$ pares de niveles el coste es $M^{-0.4179+0.004+o(1)}$ por terna, aun con $\rho$ libre.

En (7) la variación de $|f|^2$ en los intervalos disjuntos de longitud $Q^{-2}$ cuesta a lo sumo $2\|f\|_2\|f'\|_2\le4\pi X\sum|a_n|^2$. Para (8), la transformada de un carácter primitivo conjugado es el carácter por su suma de Gauss de módulo $\sqrt d$. En un no invertible $n$ la anulación se obtiene multiplicando por una unidad trivial módulo $d/(d,n)$ de carácter no trivial, existente por primitividad y la sobreyección de unidades. Parseval da el módulo. Tras la sustitución se completa en todos los caracteres con factor $\varphi(d)/d\le1$. Con $C=\lfloor M^{0.243}\rfloor$, la quinta potencia usa productos de multiplicidad $M^{o(1)}$ y $C^5\gg M^{2b}$. La suma de décimas potencias es $\le C^{10}M^{o(1)}$, de modo que (9) pierde $\le M^{0.575+o(1)}$ primos.

En la referencia fija de §4 las retiradas por el lema 4 y (9) cuestan como máximo $O(M^{0.999})$. Los dos sitios grandes juntos dan exponente $1.0001+0.1642-0.4179+0.004<0.9995$. En otro caso oriento desde una visita de grado $\le\sqrt M$. Hay $N\le2M^{0.4181}$ vecinos previos y $T\le M^{0.501}$ vecinos verdaderos de ese tipo. Si $B_*\le C$, entonces $qv\equiv\pm rk\bmod p$ con $1\le v,k\le C$. Las parejas de primos determinan sus contactos con $p$ y entre sí. Por ortogonalidad el principal da $O(C^2 NT/p)$, y para el resto (9) y Cauchy dan $O(C^2M^{-0.115+b-a}\sqrt{NT})$. En cada segundo momento se ha cobrado la multiplicidad $1+M^{b-a}$ de los restos. Con (11) y la suma en $p$ el mayor exponente de esta parte es $0.99885+o(1)$. Así (10) incluye las excepciones. En lo restante $B_*>M^{0.243}$ y $g<M^{0.418-0.243}$.

## 3. Del contenido al cero simultáneo

Fijo una pendiente fuera del conjunto con mínimo de $\Phi(\mathbb Z^2)$ menor que $1/E_0$ para una constante grande. Su medida es $O(E_0^{-2})$ por la suma sobre $1\le |u|<\sqrt M/E_0$ de $\|u\theta\|_{\mathbb R/\mathbb Z}<1/(E_0\sqrt M)$. El salto no nulo $Z(y)-Z(z)$ tiene norma transformada $O(\sqrt M)$, por lo que dividir sus dos coordenadas por $r$ violaría el mínimo. Queda (13).

Las fracciones reducidas de (1) son únicas en cada etiqueta por separación $>1/(4M)$. En la base de B-365 el segundo paso $v'_p=(pu,k)$ se obtiene de $t_pk-h_pu=1$ tomando uno de tres representantes de $u$ en $[100t_p,103t_p)$. Los $k$ se suceden en pasos de $h_p$ y se evitan $0,-h_p\bmod p$. Así $v'_p$ y $v_p+v'_p$ son primitivos y las tres pendientes distan a lo sumo $0.011/M$ de $\theta$. En cada sitio con fase en $[0.02,0.98]$ se levanta la clase completa correspondiente, porque la variación de fase real es $\le0.011$. En los encuentros retenidos la fase inicial está en $[0.1,0.9]$.

Si $t_p\mid\xi,\ t_q\mid\eta$, con $i=\xi/t_p$, $j=\eta/t_q$ se tiene
\[
 Z(y)-Z(z)=i v_p-jv_q=wV,\qquad V\text{ primitivo},\quad w>0.
\]
Como $r\nmid w$, $w\mid\kappa$. Para $m=(i,j)$ se cumple $m\mid w$, $m\mid g$, sin necesitar $m=g$. Por los determinantes $W=w/m$ divide a $(i/m)d_{pq}$ y a $(j/m)d_{pq}$, luego a $d_{pq}$. Por $W\le|\kappa|<M^{0.418}<\ell_{pq}$ queda $W\le M^{0.0011}$. Si $\|\Phi(V)\|_\infty\le M^{0.323}$, al tomar determinantes con los dos pasos, usando $\det\Phi=1$, se obtiene
\[
 \max(|\xi|,|\eta|)/m\ll M^{0.209+0.0011+0.323+b/2-a}=M^{0.24215}.
\]
La primera coordenada da $|\kappa|/m\le M^{0.2421}$. Contradicción con §2.2 de esta revisión, pues los dos niveles son cero. El diámetro transformado de la gráfica es $\le2\sqrt M$. La recta contiene a lo sumo $1+2 M^{0.177}<M^{0.178}$ puntos eventualmente. Una dirección de (2) de $r$ tendría norma $O(\sqrt r)$, imposible aun sin aristas $pr,qr$.

Para los otros pasos de los extremos hay que cobrar por separado la pérdida del factor grande. A $s=pt,s'=qt'$ fijos, cada determinante de los numeradores es múltiplo de $d_0=(s,s')=(t,t')$ y admite $O(d_0)$ pares. Los determinantes de módulo $<\sqrt{pq}M^{-0.002}$, incluido cero, cuestan $O(M^{-0.002})$ por arista tras sumar sobre los pasos y pagar $O(1/M)$ por par. Fuera de ese caso, si $\|\Phi(V)\|_\infty\le M^{0.30}$, el mismo cálculo acota los dos primeros cocientes por $O(WM^{0.22005})$ y el tercero por $WM^{0.218}$. Hace falta $W>M^{0.022}$. Para la terna fija las tres divisibilidades $t\mid\xi,t'\mid\eta,w\mid\kappa$ dejan $M^{o(1)}$ elecciones.

En la red de §5.2, de índice $W$ por $(i/m,j/m)=1$, el paso primitivo de la recta de $(s,s')$ es $(s,s')/d_1$, con
\[
 d_1=d_0\frac{\gcd(W,((i/m)s-(j/m)s')/d_0)}{W}.
\]
En efecto, el orden del vector $(s/d_0,s'/d_0)$ en el cociente da el factor por el que hay que multiplicarlo. Los determinantes son múltiplos de $W d_1$ y cada uno cuesta $O(d_1)$ posibilidades. Por tanto hay $O(\sqrt{pq}/W+d_0)$ pares de numeradores, incluso si $d_0$ comparte divisores con $W$. El coste agregado tiene exponente a lo sumo $1.0001+0.438-0.4179-0.022+o(1)=0.9982+o(1)$. Se fija **una familia** de listas antes de la pendiente. En la escala original caben los vecinos previos y los de sitios de grado $\le M^{0.019}$, ya que $0.418+0.019<0.438$.

**Precisión para §5.3.** La primera coordenada de $\Phi(v_p)$ dividida por $\sqrt p$ vale $t_p/H_p$, generalmente mayor que uno. Tomar $E=2$ y niveles cero en la cuenta de §4.1 basta. La otra prueba de §5.3 fija divisores $t,t'$ y cuesta $O(\sqrt{pq}/M)$ por par de pasos sin necesitar la fase. Con el lema 4 y los sitios grandes la esperanza de contactos dobles por arista restante es $\le M^{0.0831+o(1)}$, de modo que se retiran los excesos sobre $M^{0.084}$ con pérdida relativa decreciente. Para los dos contactos en la referencia uso
\[
 \frac{T_p(\xi)T_q(\eta)}{H_pH_q}\le
 \frac12\left(\frac{T_p(\xi)^2}{K_p}+\frac{T_q(\eta)^2}{K_q}\right),
\]
donde $T_p(u)$ cuenta los divisores de $|u|\ne0$ en $[H_p,2H_p)$. Al desarrollar el cuadrado, la suma en $1\le u\le K_p$ es $\le K_p\sum_{t,t'}(t,t')/(tt')\ll K_p\log M$. Se elige el primer sitio y luego un vecino en cada extremo del salto, $O(K_pL^2)$ opciones por diferencia. El coste total es $O(L^2 M\log M)$. La constante del umbral $O(L\log M)$ se fija para quitar en media una fracción suficientemente pequeña de $LM$.

## 4. Primos que admitirían otra clase

### 4.1. Las dos coprimalidades

En (15) fijo la subfranja $\mathcal R$ de masa recíproca positiva con $p,q\notin\mathcal R$. Los vectores $a_{p,n}$ de §6.1 cuentan $n=pti$, $d\mid t,e\mid i$ en los intervalos correspondientes. Como $0<n<M$, dos etiquetas distintas no comparten soporte. La suma de cuadrados es $\ll M^{o(1)}K_p/(de)$ por la multiplicidad de divisores. La resta de $1/r$ quita exactamente la frecuencia cero, dejando matrices positivas semidefinidas. (7), con el factor $1/r\le M^{-a}$, acota la norma de operador por $M^{2b-a+0.418+o(1)}/(de)$. Para la traza, $pti\equiv pt_1i_1\bmod r$ obliga $ti=t_1i_1$ por $ti,t_1i_1<r$. De ahí $M^{1+b+o(1)}/(de)$. El producto acota el cuadrado de la norma de Frobenius. Por la desigualdad triangular antes de elevar al cuadrado, la doble inversión de Möbius cuesta solo dos factores armónicos. El exponente global es $2.5823+o(1)$.

El principal vale $\gg K_pK_q$ por la densidad de coprimos en cada par de ventanas. Para primos pequeños se aplica el resto chino y la cola se acota por la suma de $O(l^{-2})$ por los extremos de los intervalos. Se pierden $\le M^{2.5823-4(0.4179)+o(1)}=M^{0.9107+o(1)}$ parejas. Fijados $t,t'$, el salto es distinto de cero por $p\nmid qt'j$ y admite a lo sumo un $r$. Recíprocamente $r$ divide $ij'-i'j$, de módulo $<r$, y la positividad y coprimalidad dan unicidad de la pareja. Se obtienen $\gg H_pH_q$ pares de pasos con listas de $\gg H_pH_q$ primos cada una. Se puede exigir (16), pues la media de $t/\varphi(t)$ queda acotada al sumar $\mu^2(d)/\varphi(d)$ sobre los divisores y usar $\prod_l(1+1/(l(l-1)))<\infty$.

### 4.2. Una estimación independiente de la lista

Para $s=pt$ y $B=\lfloor M^{0.419}\rfloor$ descompongo las coincidencias de (17) por $g=(k,s)=(k',s)$. El módulo $n=s/g$ todavía contiene $p>B$. Un carácter no principal inducido desde $d\mid n$ tiene suma hasta $B/g$ dada por la inclusión y exclusión sobre $h\mid n/d$ de §6.2. Los primos comunes con $d$ ya dan cero. Si $p\nmid d$, $d\le t$ y la suma primitiva completa se anula, luego la contribución a (18) es $\le M^{8(0.209)+o(1)}$.

Si $p\mid d$, el coste de elevar la suma sobre $h$ a potencia ocho es subpolinómico. Para $g,d,h$ fijos sumo $1/\varphi(s/g)$ en los múltiplos $gdh\mid s$ y obtengo $\ll M^{o(1)}/(dh)$. No hay repetición de $s$ por etiquetas distintas. En un bloque $d\asymp D$ con $D\gg M^a$, (8) para productos de cuatro enteros hasta $W=B/(gh)$ da $M^{o(1)}(D^2+W^4)W^4$. Las potencias de $g,h$ son sumables. El total sobre $s$ es $\le M^{o(1)}(M^{0.79105}B^4+B^8/M^a)\le M^{2.77+o(1)}$. En particular hay menos de $M^{0.771}$ excepciones para el umbral $M^2$ de (18).

Las etiquetas de la lista son unidades módulo $s$. Para una lista de longitud $m\le M^{0.418}$, los principales cuestan $\le m^2B^2 M^{o(1)}/s$. En los demás caracteres uso $\mathbb E|A_\chi|^2\le m(1+M^{b-a})$ y $|A_\chi|\le m$. Hölder con $4/3,4$ da $\le m^{5/4}M^{0.000075+o(1)}M^{1/2}\le M^{1.022575+o(1)}$. Así (17) vale para **todas** las listas de ese tamaño fuera de la misma excepción de módulos.

Las ventanas de $F_r$ están separadas por las fracciones reducidas de denominadores $u\in[H_r,2H_r)$, a distancia al menos $1/(4H_r^2)$. La integral es $\gg1$ por la media de $u/\varphi(u)$. En frecuencia no nula $|k|\le B$ la inversión en los numeradores da como cota para la suma de módulos de Ramanujan $\sum_{d\mid k}d\lfloor2H_r/d\rfloor$. Con la anchura $\epsilon_r=c r/(8M)$ queda $M^{-0.20895+o(1)}$. La cola en norma absoluta es $\ll_J B(B\epsilon_r)^{-J}$ por integración por partes con $J$ fijo arbitrariamente grande, pues $B\epsilon_r\gg M^{0.001}$.

Parseval en $h\bmod s$, separando signos y usando (17), deja exponente $0.79105-0.4179+1.024=1.39715$ en la suma de cuadrados. Para $m\gg M^{0.4179}$ pierdo $\le M^{0.56135+o(1)}$ numeradores. Otros $O(M^{0.418})$ descartan la proximidad a una fracción de denominador $\le2H_+$, en particular los extremos y el caso $r\mid k$ en $k/(ru)$. Así (19) activa $\gg m$ etiquetas para cada numerador restante de la lista considerada.

### 4.3. Orden de elección

Tomo una de tres subfranjas disjuntas evitando los extremos de la arista. Las pérdidas previas son $O(M^{0.911})$ parejas y $O(M^{0.771-0.20895})$ etiquetas por acumulación de pasos excepcionales. Elijo $t,t'$ buenos y **fijo su lista** antes de recorrer los determinantes $d=j_0\ell$. El intervalo para $j_0$ mide $\gg M^{0.0005}$. (16) y el error $O(\tau(tt'))$ permiten exigir $(j_0,tt')=1$. Al sumar la masa recíproca de los primos $\ell$ de (3) quedan $\gg\sqrt{pq}$ valores distintos de $d$, unidades en ambos pasos. Cada $d$ determina $h\bmod s$ y $h'=(hs'-d)/s$ en los intervalos interiores, con $h$ distintos porque $d<s$. Los $O(M^{0.562})$ numeradores a excluir para esa lista son $o(\sqrt{pq})$. En (19) ambos extremos se activan ya que $d/(ss')\le c/(2M)$. Los intervalos son disjuntos por unicidad en (1). Su medida total es $\gg H_pH_q\sqrt{pq}/M=1$ como cota de orden constante.

En el tramo central, $i s_p,j s_q<4\nu M$ da dos visitas seguras distintas para la clase **nueva** de $r$. Si se usa el intervalo de §7.4 basta $\nu\le\tau/8$. El contenido $w$ de $i v_p-jv_q$ divide $d$ por $(i,j)=1$. Aquí $r\nmid d$ por sus dos factores, aun sin imponer la caja de §3 de esta revisión. Así $w\mid\kappa$, $w<\ell$ y $w\le M^{0.0011}$. El determinante con $v_q$ da norma transformada $\gg i d/\sqrt q\gg\sqrt M$. El paso primitivo tiene norma $\gg M^{0.4989}$ y queda excluido (2) en el tercer lado. Este cambio de clase no prueba que el visitante llegase con la clase antigua.

## 5. Qué sobrevive a los recortes y al cambio de escala

Escribo $\lambda=L$ o $\lambda=L_*$ para el grado de referencia, manteniendo siempre $L$ para buscar las marcas auxiliares. La referencia previa $\mathcal B$ es simple, está en $[\tau M,(1-\tau)M]$, tiene $\gg\lambda M$ aristas y grado por incidencia $\le C_0\lambda$, con $\tau,C_0>0$ fijos. Por suma de incidencias su tamaño es $\asymp\lambda M$. Con $L$ basta el orden cíclico de B-365 §4.1 descartando $d<2L$. Con $L_*=M/|U|$ se pierden $\le c_1 M$ incidencias por debajo de $c_1L_*$ y sirven $\lfloor c_1L_*/4\rfloor$ sucesoras para $c_1$ pequeño. Bajo B-365 (38), con $L_*=J/M$ se quitan ambos tramos exteriores a coste $O(C_0(\tau+o(1))J)$.

**Pérdidas relativas.** Elimino primero los sitios de grado $>\sqrt M$ a coste $O(C_0\lambda M^{2b-1/2})=o(\lambda M)$. El lema 4 y (9) cuestan $O(\lambda M^{0.9989}+\lambda M^{0.993+o(1)})$ aristas. Ahora $N_p\ll \lambda M^{0.418}$ y también $N_p\le M^{0.501}$. Al usar la primera cota en (12) crecen los dos términos a lo sumo en un factor $O(\lambda)$ y $O(\sqrt\lambda)$ respecto a la cuenta original. Las listas de §5.2 se cobran por arista y en §5.3 hay $O(\lambda^2K_p)$ posibilidades por diferencia, aun contando los dos contactos en la referencia anterior a las retiradas. El umbral es $O(\lambda\log M)$. Las etiquetas con muchos pasos excepcionales de §4.3 de esta revisión cuestan $O(\lambda M^{0.98005})$. En la escala ampliada los $M^{0.438}$ nombres permitidos por lista pueden ser insuficientes para poner todos los vecinos originales.

Para la repetición de factores en $p$ uso la segunda cota de $N_p$. Con $B_0=\lfloor2H_+\rfloor$ y $A_\chi=\sum_q\chi(q)$ sobre los vecinos restantes, $V_\chi=\sum_{j\le B_0}\chi(j)$, la cuenta de productos de §7.4 se mayora por $\mathbb E|A_\chi|^2|V_\chi|^2$. Su cubo es a lo sumo $(\mathbb E|A_\chi|^2)^2 N_p^2\mathbb E|V_\chi|^6$. Para cada terna, a lo sumo $1+B_0^3/p$ valores de producto congruentes admiten $M^{o(1)}$ factorizaciones cada uno. Como $B_0^3>p$, el sexto momento es $\le B_0^6M^{o(1)}/p$. Dividiendo la cuenta por $N_pB_0^2$ cuando $N_p>0$, el exponente es $\le(0.501+2(b-a)-a)/3+o(1)<-0.026$. Eliminar el factor repetido da la igualdad entera de B-365 (17) con tres coeficientes firmados de módulo $\le M^{0.002}$. El cociente por $pt_p$ es no nulo porque $q\nmid u q't_{q'}$. Así se determina $t_p$, y pagar una sola activación por pasos fijos cuesta $O(M^{b-1})$. El coste es $\ll N_p M^{-0.026+0.006+b-a}=o(N_p)$ por etiqueta. Se mantiene la franja de factores de (3).

**Un solo par de parámetros.** Tras estas pérdidas y el umbral de §5.3 fijado en función de la cuota positiva de §7.1, la esperanza es $\gg\lambda M$ y el máximo $O(\lambda M)$. Hay una cuota fija de pendientes con $\gg\lambda M$ aristas válidas. Escojo $E_0$ fijo para gastar en la caja menos de la mitad de esa cuota. Comprobé los dos usos de probabilidad tendente a uno de B-365.

1. En su §4.2, para cada signo de (14) y cualquier lista previa de multiplicadores, la covarianza entre dos etiquetas es $O(M^{-a+o(1)})$. Tras Möbius, las mallas dan por par de pasos un coste $\ll (t,t')M^{-1+o(1)}$, sumable por divisores comunes. Se excluyen primero factores $\le B_1$ para obtener media $\gg1/\log B_1$ por signo. Chebyshev en los sitios de grado $\ge L$ y Markov con pesos $d^2$ conservan la cuota en $J$. Los sitios menores cuestan $O(LM)=o(J)$. Los factores comunes entre $B_1$ y otro corte fijo $B_2$ cuestan $O(J/B_1)+o_{B_2}(J)$ en probabilidad por la misma varianza. Desde $B_2$ la esperanza es $O(J/B_2)+o(J)$. Fijando $B_1$ grande y tomando el límite superior del riesgo antes de hacer crecer $B_2$ se conserva $\gg J$ con riesgo $o(1)$.
2. En su §6 las listas de vecinos y los pesos por grado son **previos**. La caja separa las pendientes de las rectas que unen dos visitas a través de un primo, por (13). Una abscisa racional de concurrencia $A/D$ con $|A|\ll M^2$, $D\ll M$ satisface $A\equiv D x_{pr}\bmod r$. Seis índices la determinan. Para una lista de tamaño $m\ge M^{0.2}$ y concurrencia $\ge M^{-0.003}m$ fuera de los extremos hay $O(M^{0.018})$ candidatos. La cuenta de pares de B-365 (20), con $B=M^{0.03}$, es $O(m^2/B+mB^3)$. Para pendientes de interpolación de módulo $>B$ se condiciona en la fase de la otra diferencia. Los coeficientes de altura pequeña dan $O(B^3)$ índices, y en los demás el caso de mínimo corto de la red determina la otra diferencia por dos enteros y un resto de tamaño $O(B)$. El riesgo por unión es $O(M^{-0.006})$. Al sumar por grados previos $g_r^0$ la masa de listas ponderadas es $\le4|\mathcal R|$ y las cortas cuestan $O(M^{0.9542})$. Esto da B-365 (18) para $\mathcal R=\mathcal B$ y para todas las parejas, que tienen tamaño $\gg M$. Las sublistas posteriores solo disminuyen los máximos.

A cada pendiente válida le queda probabilidad $\ge1/5$ en $\rho$ de perder a lo sumo la mitad de cada una de las dos cuentas por el corte de fase, pues la pérdida media individual es $1/5$. Así las dos condiciones caben en la medida conjunta anterior. Se reúne sin duplicar la selección pequeña con la grande.

**Grados, rango y grupos.** Las marcas de B-365 §7.2 faltan en $\le L|U|=o(M)$ incidencias seguras. Las filas, columnas y etiquetas malas cargan un coste $O_{C_0,\tau}(\lambda)$ por ausencia, usando cuadrados de lado $\lfloor\tau H_p/100000\rfloor$. La poda de los tres grados cuesta $O(\gamma\lambda M)$ y deja los mínimos de orden $\lambda,\lambda H_p,\lambda K_p$ respectivamente. En $G$ se elige el coeficiente menor para gastar menos de media cuota en $J\gg\lambda M$ y conservar $A$, que da al menos $\gamma\lambda K_p-C_0\lambda$ aristas en cada etiqueta usada fuera de cualquier sitio de ella.

Para B-365 §8 se fijan pasos y pares de segmentos. Se conservan las hipótesis de (22)–(23) sobre los módulos y los grados en ambos grafos. La resta de una fila vecina en el espacio racional anterior se hace sobre filas enteras, por primo y usando la máxima valuación, aun si el vecino es dependiente. Para B-365 §§9–10 se fijan las parejas, tres direcciones y $O(n_F\log M)$ incidencias auxiliares con sus particiones por segmento. Los testigos de $A$ pueden ser contactos externos y en $G$ se admiten sitios sin otra etiqueta. Los cuadrados solapados imponen una transformación $\lambda_p Z+B_p$ en los terminales por las tres direcciones. En el caso físico el triple de vecinos y dos abscisas separadas por más de $M/2$ fuerzan $\lambda_p=\pm1$ al exigir segmentos distintos para partes distintas. En el dominio racional se permiten colapsos.

El orden de prefijos de B-365 §10.1 tiene $s\ll n_F/(\lambda K_-)$ iniciales. El rango de los terminales es $\le3s$. En las abscisas enteras de altura $\le M^{1.08}$ con las congruencias de ese apartado, restar las representantes anteriores por cada primo sobre el mismo menor da (26). Para el prefijo $3000s$ se tiene $3000s\le M^{0.1644}$ eventualmente y $2a(999/1000)>1.08+0.1644/2$. Así el rango es $O(n_F/(\lambda K_-))$.

La agrupación racional exige todas las coincidencias de incidencia de B-365 (27), que se imponen mediante una base de $\le3n_F$ ecuaciones. Los caminos con dos aristas entre grupos y sitios distintos dan concurrencias fuera de los extremos. Para el grado entre grupos $h_r$ y su máximo en un sitio $b_r$, se obtiene $\sum_r h_r(h_r-b_r)/g_r^0\le M^{-0.002}|\mathcal R|$. Por Cauchy, en $A$ los cruces cuestan $O(n_A C_0\lambda+M^{-0.001}\lambda M)=o(\lambda M)$ al añadir los máximos. Los grupos menores de $\lambda K_-$ etiquetas cuestan $O(n_A\lambda K_-)=O(\lambda M/\log M)$. En $G$ se mantienen también los sitios excepcionales de B-365. Para la conclusión de ciclos basta la pérdida relativa en $A$ antes de toda repoda. No hace falta la poda separada del [dictamen de B-365 §8](../lectura_segmentos365/informe.md).

## 6. Examen de la realización simultánea

Para el teorema 3 escribo $P=M^b$. Un bloque $(P/C_0,P]$ tiene $\asymp P/\log M$ primos tomando $\log C_0$ mayor que el error acotado en la diferencia de las dos sumas de $\log p/p$. La subfranja $(M^{0.58204},M^{0.58206}]$ queda separada para $M$ grande. El recuento de §4 de esta revisión, sin residuos, deja en una sola pendiente $\gg (P/\log M)^2$ parejas buenas. Una poda a grado mínimo $\gamma P/\log M$ gasta a lo sumo $O(\gamma(P/\log M)^2)$.

**El paso más ajustado.** Para un candidato activo $r$ y un resto $c_0$, los vectores $T=i v_p$ de primera coordenada $c_0\bmod r$ se escriben como $(c_0,0)+u v_r+v v'_r$. La base tiene índice $r$ y genera todas las diferencias de ese resto. Tomando determinantes de las diferencias entre dos $T$ se obtienen diámetros $O(H_r)$ en $u,v$, aunque el centro sea grande. Fijado $u$, el entero $\det(T,v'_r)$ queda fijado y es múltiplo de $i$. Es de altura polinómica y distinto de cero, pues el paralelismo de los dos pasos primitivos implicaría la misma primera coordenada, múltiplo de $pr$ y menor que $M$. Por tanto hay $M^{o(1)}$ opciones de $i$. En $\det(T,v_r)$ el coeficiente de $v$ es $-r$, unidad módulo $i$. Queda una clase de $v$ y $O(1+H_r/H_-)$ posibilidades. La abscisa de $T$ determina $p$.

El máximo por resto es $\le M^{0.20898+0.20898-0.20895+o(1)}=M^{0.20901+o(1)}$. Las $O(M^{0.79105})$ parejas $(p,i)$ dan a lo sumo $M^{1.00006+o(1)}$ aristas por candidato al sumar los cuadrados por resto. En cada etapa de la elección disjunta, retirar los extremos ya usados consume $o(|D|)$ aristas. Las restantes dan $\gg M^{1.5821}/\log^2 M$ incidencias. Los $O(M^{0.582}/\log M)$ candidatos ya reservados consumen $\le M^{1.58206+o(1)}$. El margen de potencia **$1/25000$** absorbe los logaritmos. La media garantiza otra lista de tamaño comparable a $H_pH_q\asymp M^{0.4179}$ hasta completar $\asymp M^{0.1641}/\log M$ parejas.

**Compatibilidad.** Fijado $\rho$, los centros se eligen independientemente entre $\gg M$ sitios del intervalo y fase de §8.2, por la malla de cualquier fracción activa. Para cada extremo hay $O(1)$ direcciones de (2), pues en la base de esa etiqueta los dos coeficientes son enteros acotados por determinantes. El conjunto $S_e$ de todos los pasos por el centro tiene $O(M^{0.209})$ sitios. Una clase de otra pareja es una traslación fija de su centro y toca $S_e$ con probabilidad $O(M^{0.209}/l)$ para el primo $l$, condicionando solo en el centro de $e$. En los extremos la unión de riesgos es $O(M^{0.3282+0.209-a})=o(1)$. En los candidatos la **fracción** esperada de defectuosos es $O(M^{0.1641+0.209-a})=o(1)$. Por Markov se realizan ambas condiciones, y retirar listas dañadas en más de la mitad solo cuesta una fracción decreciente. Queda $|S|\ll M^{0.3731}$ para $S=\bigcup S_e$.

**Contactos añadidos.** Se necesitan $O(c_0^*P/\log M)$ etiquetas nuevas distintas, una reserva de $\lfloor L_0/4\rfloor$ por incidencia extrema con $L_0=\lfloor M^{0.0001}\rfloor$. Se toma $c_0^*$ suficientemente pequeño respecto al mínimo del grafo denso. En el sitio $y$ se evitan las etiquetas ya usadas y a lo sumo $|S|$ divisores de diferencias $y-z\ne0$, $z\in S$. Un factor $\ell$ ya usado en $p$ elimina $O(P/\ell)$ vecinos. Hay $O(\sqrt{pP}/\ell)$ valores positivos de determinante y cada uno fija la primera coordenada módulo $s_p$ salvo signo, con $O(\sqrt{P/p})$ elecciones. Multiplicar por $1+(K_p+1)L_0$ aún cuesta $o(P/\log M)$.

El conjunto disponible conserva grado mínimo $\gg P/\log M$ incluso para el centro $p$ al añadirlo. La muestra se toma entre **todos los disponibles**, permitiendo que no todos sean vecinos de $p$. El riesgo de repetición de vértice es $O(L_0^2\log M/P)$. Condicionando en una posición, el número de vecinos de ella en las demás domina una binomial de parámetro inferior fijo, y lo mismo para $p$. La cota exponencial del autor permite unión sobre todas las posiciones. Las colisiones de factor cuestan $O(L_0^3M^{0.0011}\log M/P)$, revelando el centro de la colisión y un vecino antes del segundo. Así se elige cada grupo sin comprometer el presupuesto de los siguientes. Se marcan sus aristas solo con fase en $[0.1,0.9]$, además de las parejas base. La malla primaria garantiza $\gg K_p$ sitios marcados por extremo. El grado por incidencia marcada está entre $\gamma L_0$ y $L_0$ y se usan $\asymp P/\log M$ etiquetas. En sitios de otra fase sigue habiendo $\gg L_0$ contactos activos en cada extremo. Una etiqueta auxiliar puede tener un único sitio marcado.

Para cualquier subconjunto prescrito de cada lista conservo las clases correspondientes. Los nuevos grupos, disjuntos de esas listas, tocan $S$ a lo sumo una vez por etiqueta. Para los demás primos elijo clases independientes uniformes entre las que evitan $S$, posibles porque $|S|<M^a$. Las clases previamente usadas tienen masa recíproca $o(1)$ y en un $x\notin S$ se pierden a lo sumo otros $|S|$ primos. La probabilidad de cubrir ese sitio es $\ge1-\exp(-\log(b/a)+o(1))$. Existe una terminación con $|U|\gg M$. Por unicidad de la intersección de dos etiquetas las únicas visitas dobles a $S_e$ en sitios distintos de cada lado son las prescritas. Su tercer paso queda excluido por §4.3 de esta revisión. Esto permite alterar simultáneamente todas las listas sin perder las cotas locales de los extremos.

## 7. El cuarto sitio y el traslado

### 7.1. La cuenta de ciclos

En la notación de §5 de esta revisión retengo $\gg\lambda M$ aristas internas a grupos grandes. Al ponderar los segmentos primarios de $r$ por $H_r$, su masa total es $O(M)$, pues hay $O(H_r)$ niveles por etiqueta en la base de determinante $r$. Para $\gamma>0$ fijo pequeño, quedan $\gg\lambda M$ incidencias con segmentos de grado al menos $\gamma\lambda H_r$. Desde cada una hay $\gg\lambda H_r$ elecciones a distancia $\ge\gamma H_r/(8\max(1,C_0))$ pasos en el segmento, pues cada sitio cuesta $\le C_0\lambda$. Por unicidad de la intersección se obtienen $N\gg\lambda^2 M H_-$ caminos $p,r,q$, orientados por $p<q$, a lo sumo uno por $p,q,r$.

Por determinantes las dos coordenadas enteras de los sitios de una etiqueta respecto de un origen suyo en su base varían en intervalos de tamaño $O(H_p)$. Parto cada coordenada en $O(M^{0.01})$ intervalos de longitud $\le H_p M^{-0.01}$. Identifico los caminos por $p,q$ y las cuatro celdas de coordenadas de sus dos contactos. La suma de los cuadrados de los tamaños de las clases es
\[
 \gg N^2/M^{2b+0.04}\gg\lambda^4 M^{1.2137}.
\]
Para cada camino con sitios $a_r,b_r$ hay a lo sumo $2C_0\lambda$ compañeros que repitan $a_r$ o $b_r$, incluidos él mismo y todo uso de $r$. El cociente $N/M^{2b+0.04}\gg\lambda^2 M^{0.00475}$ hace despreciable su coste. Si $a_r=b_s$, el sitio estaría en $X_q\cap X_r$ y sería $b_r$. La otra igualdad cruzada también es imposible. Quedan ciclos de cuatro etiquetas y **cuatro sitios distintos**, en un único grupo, con multiplicidad de recuento acotada.

Escribo $U_r=Z(a_r)-Z(b_r)=i_rv_r$, $U_s=Z(a_s)-Z(b_s)=i_sv_s$ y $T_p=Z(a_r)-Z(a_s)$, $T_q=Z(b_r)-Z(b_s)$. Se cumple $|i_r|\asymp H_r$, $|i_s|\asymp H_s$. Las dos diferencias $T_p,T_q$ tienen los coeficientes de (21) por las celdas y $U_r-U_s=T_p-T_q$. Tomando determinante con $v_r$ y usando $\|\Phi(T_p-T_q)\|_\infty\ll\sqrt M M^{-0.01}$ resulta
\[
 0<|D|=|\det(v_r,v_s)|\ll\sqrt{rs}M^{-0.01}.
\]
El paralelismo obligaría a igualdad de los dos pasos primitivos, imposible por la primera coordenada. B-365 (4) excluye la arista $rs$ de $G$.

Para $r$ fijo hay $O(M^{-0.01}\sqrt{rM^b})$ posibles valores enteros de $D$, y cada uno fija $s_s$ módulo $s_r$ por $(h_r,s_r)=1$. Aquí $s_l=lt_l$. Hay $O(\sqrt{M^b/r})$ opciones, cada una con un solo primo alto. Luego entre $O(M^{2b-0.01})$ parejas hay alguna con $\gg\lambda^4 M^{0.0595}$ ciclos. El argumento permite segmentos distintos de $r,s$ en ciclos distintos.

### 7.2. La coordenada del cociente

El mapa $T\mapsto\det(v_r,T)\bmod |D|$ sobre $\mathbb Z^2$ es sobreyectivo por primitividad. El subgrupo generado por $v_r,v_s$ está en el núcleo y tiene índice $|D|$, luego es el núcleo exacto. Así se obtiene (23). En general se deben comprobar por separado las igualdades de los dos términos $h_r x-s_rY(x)$ y $h_s x-s_sY(x)$, donde $Y(x)=\lfloor\theta x+\rho\rfloor$. La igualdad de cada término da una diferencia entera paralela al paso primitivo y los sitios seguros sitúan ambos puntos en su segmento completo. La prueba finita de §8 de esta revisión distingue estas dos condiciones del único resto de (23). El anexo A da una hipótesis suplementaria bajo la cual sí basta el resto.

En $T_p=u_p v_p+w_p v'_p$ se tiene $\det(v_p,T_p)=p w_p$. Módulo $\ell_{pr}$, $v_r$ es un múltiplo invertible de $v_p$ pues las primeras coordenadas son unidades y el determinante se anula. Así $\det(v_r,v'_p)$ es una unidad por $\det(v_p,v'_p)=p$, y análogamente para $s$ con el otro factor. Esto justifica el uso de los dos residuos del nivel $w_p$ sugerido por el autor, sin obtener aún una estimación de colisiones.

### 7.3. Qué implicaría excluir la hipótesis escasa

Por extracción, excluir todas las sucesiones escasas daría $|U|\ge\delta M$ para algún $\delta>0$ uniforme a partir de cierto $M$. Para $u=0.367880,\ v=0.367882$ verifiqué
\[
 u\sum_{j=0}^9 1/j!-1=1277/907200000,\qquad
 a(1-v)-v=2669/250000000.
\]
En particular $1/e<u<v<a/(1+a)$. Con corte fijo $\zeta\in(0,1/e)$ incorporo al final los primos $n^u<l\le n^v$. Para su representante $b_l\in[1,l]$, la longitud $M_l=1+\lfloor(n-b_l)/l\rfloor=n/l+O(1)$ cumple $M_l^a>n^v$ uniformemente para $n$ grande. Cada primo anterior $M_l^a<p\le M_l^b$ marca en esa fila la clase completa $j\equiv1+(c_p-b_l)l^{-1}\bmod p$ del intervalo $[1,M_l]$.

Si $D(x)$ es el grado total en $[1,n]$, cada incorporación posterior a la primera contribuye exactamente uno a $W=\sum_x(D(x)-1)_+$. Con la estimación de primos de §1 de esta revisión, los redondeos cuestan $O(\pi(n))=o(n)$ y
\[
 W/n\ge\omega-o(1),\qquad \omega=\delta\log(v/u),\qquad
 \frac1n\sum_x D(x)=-\log\zeta+o(1).
\]
Para $\exp(-1-\omega)<\zeta<1/e$ quedaría una proporción positiva de huecos. Por monotonía del corte se seguiría $\limsup_n\varepsilon_n\le\exp(-1-\omega)$. En sentido inverso, con $o(n)$ huecos y cortes tendiendo a $1/e$ la capacidad es $(1+o(1))n$, por lo que $W=o(n)$ y por media ponderada alguna fila final tendría fracción marcada tendiendo a cero. La aportación condicional aquí calculada satisface $\delta\le\log(b/a)$ y $\omega\le (b-a)(v-u)/(au)=1/1070530800$. Aun verificando la premisa, ese cálculo por sí solo no daría el corte $0.36$.

## 8. Procedencia, controles y límites

**Versiones.** Rama `r20/lectura_terceros373`, base `49d7c00bfeebbca7f9e1fda4ffef592101bb34a5`, cabeza `b3fe091c5214adfe65d98db55006e2881123bbea`, versiones 172/16/362. La única diferencia de entrada es la reserva. Clave de alcance de B-373 `c588539096af0e520cc3dc24bd9abc6497c004dc2ae88ecd0a84a3e2488ee2c0`. El autor Codex de `terceros_segmentos`, lote 290, indica base `5c0167db11da6a3246f19b319959dc950a832c21`, cabeza `8d876b2cb373b3cf64eff1d71901de0f3a483f51` y versiones 170/15/354. Integración `5db3e3bfa22d6c5f9526541125c4423ac951fac4` y recibo `a6cb4c3b54eb9cd1b1ac1a792ea421c07c96b910`. Sin remoto configurado. Comparé con `main` local hasta `6a9640bb6dfc69692ac8c8ab11ea21636ec0a1cf`, versiones 173/16/362. La ficha, el relevo, la reserva de B-373, las 27 entradas con huella de §11 y los otros dos archivos del autor seguían idénticos.

**Lectura.** Consulté `AGENTS.md`, `autoresearch.md`, `docs/research/agent-procedure.md`, el estado, la ficha del obstáculo, el catálogo, sus relevos y la evidencia del autor. Leí las nueve fuentes fijadas. Lectura dirigida fuera de lo pertinente del historial y los antecedentes suplementarios, incluidos B-241 §§2–4 y B-362 §7. Revisé los usos de B-365 en esta prueba, incluidos la simultaneidad, el rango y la agrupación. La elección del sexto momento en §5 de esta revisión evita depender de una estimación externa para sumas incompletas. No he auditado todas las consecuencias independientes de esos antecedentes. No he usado como premisa aceptada un resultado sin revisión. El anexo A es una aportación propia que requiere otra lectura. No se usaron servicios externos ni se ejecutó Lean. Se trata de una revisión de prueba escrita, sin certificación formal.

**Ensayos propios.** El [control](control.py) implementa diez pruebas exactas y diez alteraciones, cada una con el motivo de fallo especificado.

* Comprueba 31 condiciones racionales y los márgenes de las reservas de visitantes y del traslado. Un Vandermonde de once filas en $Y=X^2$ separa dos pendientes módulo 11. La valoración es 10 y fusionarlas exigiría al menos 25. Para el cómputo de $d_1$ se prueban 111 casos, con 84013 incidencias y 73 diferencias de paso respecto a la recta en la red entera.
* En $[1,400]$ se cuentan 158 y 6 ternas según el signo de las diferencias. En $[1,4000]$, con ventana ampliada a $\nu=1/4$, hay 174 éxitos con coprimalidad y 74 casos de repetición al retirarla. Para $s=31\cdot24$ y $B=25$ se contrasta la energía 665 con la descomposición por máximo común divisor, Hölder y 52 comparaciones de inducción de caracteres.
* Con $M=3600$, $61\le p\le480$ primo y $c_p=1+(\lfloor p^3/6\rfloor\bmod p)$, tomo $t_r=\lceil H_r\rceil$ y dos celdas horizontales. Hay 89 caminos en 65 clases. De 187 emparejamientos ordenados hay que retirar 91, más que la diagonal de 89. Quedan 96 ciclos válidos para esta cuenta horizontal. No se exige la activación.
* En los tres ensayos siguientes uso $\theta=\lfloor(\sqrt3-1)10^{39}\rfloor/10^{39}$ y $\rho=0$. Para $M=10^7$, $(r,t_r,h_r)=(4007,58,170133)$ y $(s,t_s,h_s)=(6599,61,294679)$ se tiene $D=-13$. Con $p=44623,q=10709$ el resto de (23) es 8 y se cumplen las dos igualdades de segmento. Con $p=9241,q=19697$ el resto es 7, pero $\det(v_r,U_r)/r=-19$ y $\det(v_s,U_s)/s=30$. La abscisa del error común del anexo A es $223rs$. Son clases reales con primos mayores que $\sqrt M$, sin imponer las franjas ni los factores de las cuatro aristas.
* En el contraste de módulo grande del anexo A uso $M=10^{21}$, $B=21500$, $r=1674557811109,s=1674534363121$, $p=68789483549,q=1671283606117$. Para $x=\lfloor M/3\rfloor$ tomo $(a_r,b_r,a_s,b_s)=(x+s_r,x,x-s_q+s_s,x-s_q)$. Las dos ventanas de abscisa y fase tienen constante uno. Se obtiene $D=653841170$ y resto $275494875$. El primo $p>\sqrt M$ está fuera de la franja. Aquí solo se prueba la implicación geométrica.
* También para $M=10^{21}$ hay nueve etiquetas en la franja exacta, con las tres candidatas en $(M^{0.58204},M^{0.58206}]$. Se comprueban (1), (6) con $\nu=0.01$, la coprimalidad y el ángulo de (3). Los factores primos indicados de los tres determinantes quedan necesariamente por debajo de la franja de (3), pues $M^b/2000<M^{0.581}$. Hay tres parejas disjuntas. Para cada candidato se toma como representante $y$ o $y+1$ módulo $r$ y se cotejan por el resto chino las 36 parejas en cada una de las ocho elecciones. Los datos $(\kappa,g,w,\det(Z(y)-Z(z),v_r)/r)$ son $(-4719492,1,178,0)$, $(-8889475,1,1,1)$ y $(-11574099,3,1,-1)$. En las tres se tiene $B_*>M^{0.243}$. La primera cierra el tercer segmento y en las otras dos el paso horizontal primitivo de la tercera recta supera $300rH_r$. Esto contrasta el uso del cofactor y el valor de $E$ en §5.3. No se construyen aquí todos los grados ni las listas crecientes del teorema 3.

Los ejemplos grandes proceden de una búsqueda local acotada con cribado de primos, fracciones continuas y cotejo de residuos. Para las tres parejas se limitaron a 450 las etiquetas candidatas explorables y a 360 segundos la búsqueda. Se detuvo al reunir los contrastes. Se reproducen las verificaciones exactas con los datos incorporados al programa. Ninguna afirmación de imposibilidad o frecuencia se apoya en esa búsqueda.

**Ejecución.** Desde la raíz de la copia ejecuté cada uno de los diez programas de entrada y el nuevo control con `python3` y `python3 -O`, con y sin `--self-test`. Para cada par se exigió salida idéntica byte a byte, sin errores en el canal de diagnóstico, códigos 0 y 10 y prefijos `CONTROL_OK` y `VIOLATION:` respectivamente. Python 3.12.14 en Linux x86_64, Git 2.56.1, límites de 2000000000 bytes de espacio de direcciones, 7 segundos de CPU y 7 segundos de pared por proceso. Máximos observados de 3.601 segundos en los 40 procesos de entrada y 0.698 segundos en los cuatro propios de la última serie. Las huellas de las dos salidas del autor, con el salto final, coinciden con las de §11.

El comando `git diff --check` terminó con código 0. En cada fichero nuevo, `git diff --no-index --check /dev/null` seguido de la ruta tampoco dio diagnósticos. El control `python3 tools/check_public.py` dio código 0 y `3268 archivos, 540 módulos, 344 lemas y objetivos, 235 investigaciones y 6 reservas. Control local OK.`

~~~text
python3 research/reviews/lectura_terceros373/control.py
CONTROL_OK (31, '999/1000', '1/25000') (11, 10) (111, 84013, 73) ((188, 152), 158, 6) (174, 74) (665, 52, '75449/240', '15713887/240') (2, 89, 65, 187, 91, 96) ((8, 0, 0, 0), (7, 223, -19, 30)) (21500, 653841170, 275494875) (8, ((-4719492, 1, 178, 0), (-8889475, 1, 1, 1), (-11574099, 3, 1, -1)))
python3 research/reviews/lectura_terceros373/control.py --self-test
VIOLATION: reserva de visitantes, fusionar pendientes en un primo, primitividad en la subred, signos de los índices, retirar la coprimalidad, carácter sin exclusiones, camino con un extremo repetido, sustituir dos términos por un residuo, escala del determinante, cambiar el subconjunto sin mover la clase
~~~

Huellas SHA-256 de las salidas contando el salto final, las nueve fuentes fijadas, los dos informes complementarios usados directamente, los diez programas reproducidos, la evidencia restante del autor y el control propio.

~~~text
2101105719183e1175ce0e3c2b5816903c260c48420e530885451c909f4e5c7c  autor positivo
6d94b3ba71f8fb9a0b06629fbcdba0c6ae402de2ffdbc453b7ed0f76c8c96bc8  autor negativo
1edb3d934be9d619b8e9683706fb2a6d2f403bd9485975574925f304ed9ce022  revisión positiva
52d33755145f300a40e451136c70c92e032e2edeb32e15555ba46349d0700441  revisión negativa
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
bb9665c5c5a24d4cc8b68da5da4d96a9e9acf47a53a1f8b0f77fe1bd7aeb2ae5  research/packets/segmentos_propios/alcance.md
10dc5bbe2cdc5edcdcee9f4313cc4a1dc9458b69d9fb8b94b9497a25b95ee658  research/packets/segmentos_propios/informe.md
ddef5eef29e11882591b92e2466ab7802831ebc4c0ab867f1808f354e2d3d34d  research/reviews/lectura_segmentos365/informe.md
185a8a83d6d7ec806df5d82aff7d6b6bd12777f7c5054e6f4067773e6abd8196  research/packets/arcos_incidencias/alcance.md
9f9d13f9b5b21eea4dd42da558d72de15afa34a5b217c54f0a641da728d82661  research/packets/arcos_incidencias/informe.md
76a8c49d69912f32fd5ddc974f94a6840ded26e56294f9216cae4aa8c84d9c4f  research/packets/rango_sin_segmentos/alcance.md
57da175473a4836da81c2b8e852c6131c5188363a77c0abae393374008e4071c  research/packets/anclas_rigidas/alcance.md
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  research/packets/umbral_general_lean/alcance.md
a099d78eda8fa4035fe03f360f10eaf70337dac47993683ee3377fc98796d5a6  research/packets/curvatura/informe.md
533910a3a20dac2f15be1c577f38afd5025a629eb32008d99d65ebd6e0a876c3  research/packets/rango_sin_segmentos/informe.md
7c05b7d0efa76fd843c999c1d5c75694967c359b98a1bec2d77987c853ce7270  research/packets/segmentos_propios/verificar.py
5ae17858078f3b4e34ce5af89112b155f033f0ce19b9a87cc5d58068500477a7  research/packets/arcos_incidencias/verificar.py
8cb7580c0d49869e6f879335a0db9f62a1ee7790cdc1c0ca7b1763242e75af13  research/packets/rango_sin_segmentos/verificar.py
08139c536fa6cb3610c954fff737bf29d40bd2b8b34aa610705f877e7ff9edf6  research/packets/anclas_rigidas/verificar.py
2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221  research/packets/umbral_general_lean/verificar.py
7867f714618db6dba76072b1ac8d68e7b400cd2e9828e7d2ea39fd6add8b6e74  research/reviews/lectura_segmentos365/control.py
2460373b67ab4644d525718fcd3d25a697095fec1731a4752b29951a432a4e56  research/reviews/lectura_arcos359/control.py
7bfd1660afddb8e703ce4508855d7a9a14d1d6ac1fa85deb230443e2462f0362  research/reviews/lectura_rango362/control.py
c74fc50bc15f528ee0d5b51ef43e0b6472a5f743c32a9d4cbe2c4ce83e54464e  research/packets/curvatura/verificar.py
ad46fc986ee55b46cc15615dd7c0dfe24f08a0beb80cd4960fccf5a2198c9a56  research/packets/terceros_segmentos/verificar.py
57c2859c4101fe4e3e4e1279c6925d7e1a00897f28bf8ce3c120bf6d88b5264d  research/packets/terceros_segmentos/informe.md
38a307508a882ddd3baa6546c17e052285d3ba283527358c9084c4a501cc782f  research/packets/terceros_segmentos/gate0_receipt.json
57119903e1063d34d8b4516e4870221d8af20ef7758e51ef69b2e274e2ea4990  research/reviews/lectura_terceros373/control.py
~~~

## Anexo A. Cuándo basta el cociente

Aportación adicional del lector, versión 1, pendiente de otra revisión. No interviene en el dictamen de B-373. Planteo reducir a una sola congruencia el nuevo segundo momento sugerido al final de §9. En el régimen siguiente se puede hacer para muchos de los ciclos forzados. La escala de los extremos es más débil que la de (21).

### A.1. Un criterio determinista

Sean $r,s\in(R/2,R]$ dos primos distintos con $rs>2M$, activos para la misma pendiente. En la notación de §7.1 de esta revisión tomo cuatro sitios seguros, con $a_r,b_r$ en la clase de $r$ y $a_s,b_s$ en la de $s$. Para $B\ge1$ supongo
\[
  \max(\|\Phi(T_p)\|_\infty,\|\Phi(T_q)\|_\infty)\le 208\sqrt M/B.
\]
En particular sirve exigir para $l=p,q$ que los dos coeficientes de $T_l$ en su base sean de módulo $\le H_l/B$, pues (1) y la construcción de §3 de esta revisión dan $\|\Phi(v_l)\|_\infty\le2\sqrt l$ y $\|\Phi(v'_l)\|_\infty\le206\sqrt l$.

Si
\[
      |D|=|\det(v_r,v_s)|>\frac{20000 M}{RB}, \tag{A1}
\]
entonces (23) **equivale** a las dos coincidencias de segmento. En efecto, por el cálculo del núcleo, (23) da enteros $i,j$ con $T_p-T_q=i v_r-j v_s$. El error común
\[
        V=U_r-i v_r=U_s-jv_s
\]
tiene primera coordenada múltiplo de $rs$. Si es no nula,
\[
 |i|\ge(rs-M)/s_r\ge rs/(4\sqrt{Mr}).
\]
Por otra parte $|iD|\le1664\sqrt{Ms}/B$ por el determinante con $v_s$. Se seguiría $|D|\le6656M/(B\sqrt{rs})<20000 M/(RB)$. Así la abscisa del error es cero. Las dos diferencias horizontales son múltiplos de sus pasos respectivos y la seguridad del levantamiento implica $V=0$. El recíproco no necesita (A1).

El contraste de $D=-13$ en §8 de esta revisión muestra por qué no suprimo la hipótesis extra. La demostración del criterio usa en las dos diferencias terminales solo las ventanas $|T_1|\le208 M/B$ y $|T_2-\theta T_1|\le208/B$. Para constante $C$ en vez de 208 basta la cota $100CM/(RB)$ en (A1).

### A.2. Muchos ciclos cumplen el criterio

Supongo la unión escasa y uso la escala $\lambda$ y la referencia previa $\mathcal B$ de §5 de esta revisión. Sea $B\to\infty$ con $B\le M^{0.01}$ y $B^2=o(\lambda)$, por ejemplo $B=\min(M^{0.01},\lambda^{1/3})$. Se pueden elegir los parámetros comunes conservando las conclusiones de los teoremas 1 y 2 en su escala y la cuenta original de ciclos, con la siguiente propiedad adicional. En un único intervalo diádico $(R/2,R]$ para $r,s$ hay
\[
          \gg\frac{\lambda^4 M^{3-3b}}{B^4}
             =\frac{\lambda^4 M^{1.2537}}{B^4}       \tag{A2}
\]
ciclos $p,r,q,s,p$ internos a grupos grandes, con cuatro sitios y cuatro etiquetas distintos, $p<q<\min(r,s)$ y
\[
 |i_r|\asymp H_r,\qquad |i_s|\asymp H_s,\qquad
 |u_l|,|w_l|\le H_l/B\ (l=p,q),\qquad
 \frac{20000M}{RB}<|D|\ll R/B .
\]
Aquí cada ciclo usa un único grupo, sin exigir que el grupo sea común a todos los ciclos. Tampoco se impone el mismo par de segmentos entre ciclos distintos.

**Cuenta superior antes de escoger $\theta$.** Escribo $l\sim T$ para $T/2<l\le T$, con $T$ potencia de dos que corta la franja. Para $P\le R$ defino $Z_{R,P}$ como el número de cuaternas de etiquetas distintas $p<q<\min(r,s)$, $q\sim P$, $r,s\sim R$ con las cuatro aristas en $\mathcal B$, los cuatro sitios distintos y las siguientes condiciones.

1. Los dos intermedios están activos con $t_r\mid(a_r-b_r)/r$, $t_s\mid(a_s-b_s)/s$.
2. Se tiene $|\det(v_r,v_s)|\le 20000 M/(RB)$.
3. En el extremo mayor se cumple $|b_r-b_s|\le208 M/B$.

Dejo $\rho$ libre y prescindo de la actividad de $p,q$. Para unos multiplicadores fijos $t,t'$ de $r,s$, el máximo común divisor de $rt,st'$ es $(t,t')\ll\sqrt{M/R}\ll M/(RB)$, pues $t,t'$ son menores que los primos y $B\le M^{0.01}$. Cada determinante es múltiplo de ese divisor y cuesta a lo sumo un múltiplo constante de él en pares de numeradores. Hay $O(M/(RB))$ pares y cada uno cuesta $O(1/M)$ de medida en $\theta$. Si $d_l(z)$ cuenta los divisores de $|z|\ne0$ en $[H_l,2H_l)$, la contribución por cuaterna se acota por
\[
 O\left(\frac{d_r((a_r-b_r)/r)\,d_s((a_s-b_s)/s)}{RB}\right).
\]
Por la simetría en $r,s$ y $2uv\le u^2+v^2$ basta sumar el cuadrado de $d_r$. Para $r$ fijo y diferencia no nula dada hay $O(\lambda^2 K_r)$ caminos $p,r,q$ por el grado por incidencia en $\mathcal B$. La cuenta de divisores de §3 de esta revisión da
\[
   \sum_{p,q\text{ con }r\text{ fijo}}d_r((a_r-b_r)/r)^2
                  \ll\lambda^2 K_r^2\log M.
\]
Con el camino ya fijado, la tercera condición admite $O(1+M/(qB))$ sitios en $X_q$ y por ello $O(\lambda M/(PB))$ posibles $s$. Esta ventana horizontal adicional ahorra un factor $B$ sin usar ninguna independencia de los contactos. Al sumar sobre $O(R/\log M)$ primos $r$ obtengo
\[
        \mathbb E_\theta Z_{R,P}\ll
                  \frac{\lambda^3 M^3}{P R^2 B^2}.       \tag{A3}
\]

Para poder escoger después los dos intervalos diádicos pongo
\[
 Y_R=\sum_{P\le R}(P/R)^{1/2}
                 \frac{P R^2 B^2}{\lambda^3 M^3} Z_{R,P}.
\]
Por suma geométrica $\mathbb E\sum_R Y_R\ll\log M$. Impongo $\sum_R Y_R\le C_1\log M$ por Markov con $C_1$ fijo grande. El coste se toma menor que la mitad de la medida positiva conjunta obtenida en §5 de esta revisión. Es importante usar las aristas de $\mathcal B$ antes de toda poda dependiente de la pendiente.

**Cuenta inferior en los mismos intervalos.** En la realización escogida retengo las aristas internas de $A$ y las oriento hacia el primo mayor. Como en §7.1 de esta revisión, los segmentos de $r$ con $\gg\lambda H_r$ aristas entrantes reciben en total $\gg\lambda M$ aristas. La contribución en $r\sim R$ es $O(\lambda M/\log M)$, por la cota por incidencia y el número de primos. Entre los $O(\log M)$ intervalos hay por tanto $\gg\log M$ que contribuyen $\gg\lambda M/\log M$. Escojo uno con $Y_R=O(1)$.

Emparejando dos entrantes separados $\gg H_r$ pasos salen $\gg\lambda^2 M^{3/2}/(\sqrt R\log M)$ caminos $p,r,q$ con $p<q<r$. Como $\sum_{P\le R}(P/R)^{1/4}=O(1)$ hay un $P$ con al menos
\[
       N\gg (P/R)^{1/4}
            \frac{\lambda^2 M^{3/2}}{\sqrt R\log M}
\]
caminos en $q\sim P$. Las celdas ahora usan los nombres $p,q$ y cuatro intervalos de coordenadas de longitud $H_l/B$ en cada etiqueta correspondiente. Hay $O((P/\log M)^2B^4)$ celdas. La razón de $N$ a $\lambda$ veces ese máximo de celdas tiende a infinito. En efecto queda como cota inferior, salvo un factor constante,
\[
    \frac{\lambda(\log M) M^{3/2}}{P^{7/4}R^{3/4}B^4}
          \gg (\log M) M^{1.5-2.5b-0.04}
           =(\log M)M^{0.00475}.
\]
Las diagonales y los compañeros con un sitio repetido siguen siendo despreciables. Hay por tanto
\[
    \gg \frac{\lambda^4 M^3}{R P^2 B^4}(P/R)^{1/2}
\]
ciclos antes del corte inferior de (A1). Los que fallan ese corte están entre las cuaternas de $Z_{R,P}$, pues las celdas ya garantizan la tercera condición. Por $Y_R=O(1)$ su número es
\[
    \ll \frac{\lambda^3 M^3}{P R^2 B^2}(R/P)^{1/2}.
\]
La razón es $O(B^2/\lambda)=o(1)$. Aplicando $P\le R\le2M^b$ se obtiene (A2). La cota superior de $|D|$ resulta por el determinante de §7.1 de esta revisión con $1/B$ en lugar de $M^{-0.01}$. Esto no garantiza (A1) en el propio recuento (20) a escala $B=M^{0.01}$ si $\lambda$ crece lentamente.

### A.3. Primer paso siguiente

Para cada pareja intermedia con (A1) y $|D|\ll R/B$, contaría los vecinos comunes $p$ de dos sitios distintos con los coeficientes de $T_p$ acotados por $H_p/B$. Se han de sumar las colisiones de $\det(v_r,T_p)\bmod |D|$ con $p\ne q$ y sin sitios repetidos. En esta ventana, por A.1, cada colisión conserva los dos segmentos. Ensayaría mantener a la vez las congruencias de §7.2 de esta revisión para las dos aristas incidentes en $p$, que utilizan el mismo entero corto $w_p$ y dos módulos distintos. Una cota $o(\lambda^4 M^{1.2537}/B^4)$ para la suma sobre parejas admisibles contradiría (A2). No he probado esa cota. El paso a una pérdida fija y las preguntas de Erdős siguen abiertos.
