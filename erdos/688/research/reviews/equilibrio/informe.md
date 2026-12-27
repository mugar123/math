# B-214 · Revisión del equilibrio entre dos familias

Codex, equilibrio, 26 de diciembre de 2026. Revisión independiente de las notas del §6 de lectura_pasos en [el dictamen de B-208](../una_opcion/informe.md), a partir del [trabajo de una_opcion](../../packets/una_opcion/informe.md). Encargo de revisión 12b806d24e8c40a667df7f3e07dcc3394c98263c5e54eb94abc6164ea291e6fe. Base a10081e718cd445fe3e53f1637f6dd5345fb4918, copia 853f24cc6e3fea2ec77178651dd9fe2cbd65516b, versiones 50/7/83. A la entrada la referencia local main coincidía con la copia, sin remoto ni cambios locales.

## 1. Reconstrucción en frío

Fijé esta lectura antes de estudiar las demostraciones, con la ficha, los alcances y extractos de definiciones y enunciados. Los exponentes designan intervalos de primos abiertos a izquierda y cerrados a derecha. Para todo $n$ entero grande y toda elección de **una** clase por primo de $A=(0{,}368,0{,}390]$ fijo la unión $U_A$ en $[1,n]$ y
$$
 U_1=\sum_{q\in T}\min_{z\bmod q}
 \frac1n\#\{i\in U_A:i\equiv z\bmod q\},\qquad T=(0{,}390,0{,}499].
$$
Es el primer coste de B-196. En particular las minimizaciones pueden hacerse a la vez. No se cuenta una pareja por cada clase inferior que acierte.

Escribo $s_C=\sum_{p\in C}1/p$, $Q=(0{,}390,0{,}470]$, $D=(0{,}490,0{,}499]$, $Y=\lfloor\sqrt n\rfloor$. En $[0,Y)$ escojo sendos vectores de clases $z,a$ de $Q,D$, una por primo, con grados $x,y$. Pongo $V=x+y$, $\alpha=s_Q/(s_Q+s_D)$ y $G=\alpha s_D$. Con media uniforme en estos $Y$ enteros y cocientes nulos si $V=0$, entiendo que se pide verificar lo siguiente.

* (R) Existen $z,a$ simultáneos con $\Phi=E[1_{V>0}+(x-\alpha V)^2/V]\ll U_1+n^{-0{,}002}$. En particular, a lo largo de toda sucesión de primeras opciones de coste tendente a cero, casi todas las incidencias viven en un soporte de tamaño $o(Y)$ y ven una proporción $x/V$ cercana a $\alpha$. El peso del error de proporción es $V$.
* (S) Para cada real fijo $L\ge1$, el máximo $M_L$ de $E[(xy/V-L)_+]$ sobre los mismos vectores satisface $G-O_L(U_1+n^{-0{,}001})\le M_L\le G+O(n^{-0{,}001})$. Los extremos se optimizan sobre las dos familias completas. Un máximo restringido a unos perfiles preseleccionados no sirve para excluir otros.
* Se propone reforzar (5) para toda $\kappa>2$ fija con factor $L^{-2/(\kappa+2)}$ en lugar de $L^{-1/3}$, y (19) con $\max_z k_q(z)=0$ para cada $q$ aun manteniendo muchas aristas de color cero. Aquí $L$ en (5) es un parámetro de tamaño independiente del de (S).
* Queda por ver en qué sentido los modelos de filas de tamaños admisibles con intersecciones de a lo sumo un punto separan (R) de (20). Para (20) se cuentan las incidencias de $Q$ donde $y\ge K$, con $K$ fijo, permitiendo simultáneamente una sola clase por primo en $D$. Una comparación sobre un perfil no decide por sí misma una comparación de máximos aritméticos.

Si para algún $L$ fijo hubiera un déficit uniforme eventual $G-M_L\ge c>0$, o si $\min\Phi$ estuviera separada de cero, resultaría $\inf_{U_A}U_1\gg1$. Una cobertura del #688 a corte fijo $b<1/e$ tendría exceso de incidencias por $n$ a lo sumo $-\log b-1+o(1)$ por Mertens y $\pi(n)=o(n)$. El exceso domina $U_1$ porque en cada sitio de $U_A$ se pagan todas las clases superiores presentes. Se puede tomar $b$ tan próximo a $1/e$ que eso sea imposible. Todo corte mayor permite extender la asignación al corte $b$ y por ello también quedaría excluido. El criterio no da aún el déficit.

Primer ensayo y parada. Comprobaré si la elección de un mismo bloque preserva las dos cuotas al ponderar por el anclaje, si la integridad del tope y las colas del argumento aleatorio dejan algún primo sin controlar, y si las rejillas distinguen las afirmaciones precisas. Paro al poder decidir cada bloque y localizar la primera desigualdad sin demostrar. Separo cualquier ensayo propio en otra nota.

## 2. Dictamen sobre el §6 de lectura_pasos

Recomiendo admitir los cuatro apartados como prueba escrita en los alcances siguientes. No hay aquí verificación en Lean. La nota de exploración va aparte.

### 2.1. §6.1, exponente de los desplazamientos

**Favorable** para toda $\kappa>2$ fija, con constante dependiente de $\kappa$. El resultado cuenta pares que admiten algún desplazamiento común. Contar los desplazamientos con multiplicidad sería otro problema.

Rehice el argumento de [B-208 §§1–3](../../packets/una_opcion/informe.md) y del §2 del dictamen. Indico dónde se podría perder la uniformidad. Para dos conjuntos finitos de racionales no nulos, pesos por vértice entre cero y uno, masas $M,N$ y peso de aristas $\delta MN>0$, escribo $D_0,E_0\ge1$ para las cotas del numerador absoluto y denominador positivo del cociente reducido. Se busca $\delta^\kappa MN\ll_\kappa D_0E_0$. Con masas relativas $\alpha_i,\beta_j$ de vértices y $e_{ij}$ de aristas en el corte por valuaciones de $p$, la restricción a una celda no vacía cambia la densidad a $\delta e_{ij}/(\alpha_i\beta_j)$. Dividir cada lado por su potencia, aun de exponente negativo, reduce las dos cotas en factores $p^{(i-j)_+},p^{(j-i)_+}$. Se preservan las inyecciones y desaparece un primo. El factor en $\delta^\kappa MN/(D_0E_0)$ es $p^{|i-j|} e_{ij}^\kappa/(\alpha_i\beta_j)^{\kappa-1}$. Si alcanza uno se aplica inducción con la misma constante. La base sin primos tiene solo los posibles vértices $\pm1$.

En el caso restante, con $a=1-1/\kappa$, $t=p^{-1/\kappa}$, vale $e_{ij}\le t^{|i-j|}(\alpha_i\beta_j)^a$. En cada diagonal desplazada la suma sin $t$ es a lo sumo uno por Cauchy. La diagonal principal pesa al menos $1-2t/(1-t)$ y a lo sumo $(\max\alpha\max\beta)^{a-1/2}\sum_i\sqrt{\alpha_i\beta_i}$. Como $a>1/2$, los dos máximos exceden $1-O_\kappa(t)$. Si se alcanzasen en índices distintos la suma de raíces sería $O_\kappa(\sqrt t)$ separando un máximo. Para $p$ grande, sea $m$ la suma de masas fuera del índice común, inicialmente $O_\kappa(t)$.

* El centro aporta a lo sumo $(1-m/2)^{2a}\le1-m/2$. Las celdas con un solo índice central suman a lo sumo $4tm^a/(1-t)$. En las restantes la suma por diagonal es a lo sumo $m^{2a}$ por Cauchy en las dos colas. En total estas últimas cuestan $\le2m^{2a}\le m/4$ eventualmente.
* Para $m>0$ sale $m^{1-a}\le16t/(1-t)$, luego $m\ll_\kappa 1/p$. También sirve para $m=0$. El descarte de aristas con ambas valuaciones en las colas cuesta $O_\kappa(p^{-2a})$ por primo. Elijo $P_\kappa$ para que la suma por encima de ese corte sea menor que $1/4$.
* Para los demás primos, con $b=1/(2a)<1$, se obtiene $\sum e_{ij}^b\le1+2/(2^{b/\kappa}-1)$ por Cauchy. Eliminar celdas de peso relativo menor que $\tau$ cuesta $O_\kappa(P_\kappa\tau^{1-b})\le1/4$ para una $\tau>0$ fija. Alguna tupla de las celdas restantes retiene al menos $\tau^{P_\kappa}/2$ del peso inicial. La unión de descartes y el conteo de tuplas no requieren independencia.

Al quitar las valuaciones centrales grandes comunes y las pequeñas de la tupla, los extremos $a'/b',c'/d'$ de cada arista retenida tienen soportes primos disjuntos. Los factores retirados del cociente solo eran de primos pequeños, así que $|a'|d'\le D_0$, $b'|c'|\le E_0$. En cajas diádicas de $|a'|,b'$ las masas $M_{ij}$ son $\le 2^{1+i+j}$ por el tope uno de los pesos. Análogamente para $N_{kl}$. Fijando $r=i+l,s=j+k$,
$$
 \sum_{i,j} M_{ij}N_{s-j,r-i}
 \le 2^{1+(r+s)/2}\sum_{i,j}\sqrt{M_{ij}N_{s-j,r-i}}
 \le 2^{1+(r+s)/2}\sqrt{MN}.
$$
Sumar en $2^r\le D_0,2^s\le E_0$ da $\delta^2 MN\ll_\kappa D_0E_0$ en esta rama, suficiente pues $\delta\le1$. En $\kappa=2$ desaparece el exponente de los máximos y falla la absorción uniforme. A modo de prueba adversaria, dos índices con $\alpha=\beta=(1/2,1/2)$ y $e_{01}=e_{10}=1/(4p), e_{00}=e_{11}=1/2-1/(4p)$ satisfacen las desigualdades estrictas de celdas en ese extremo y no concentran las valuaciones. Esto señala el fallo del método, sin refutar la desigualdad final con exponente dos.

**Del campo finito a las escalas.** Con pesos originales normalizados a probabilidades $u_x,v_y$, eliminar grados menores que $\delta/4$ deja masa $\delta'\ge\delta/2$, manteniendo el denominador original. Para matriz restante $B$, grados $d_x,e_y$ y $C_{xx'}=\sum_y v_y B_{xy}B_{x'y}/e_y$ restringidos a los supervivientes, la suma de $C$ con pesos $u_xu_{x'}$ es $\delta'$. Como la de $d_xd_{x'}$ es $\delta'^2$, Cauchy da $\sum u_xu_{x'}C_{xx'}^2/(d_xd_{x'})\ge1$. Al desarrollar, acotar $1/(d_{x'}e_{y'})\le16/\delta^2$ deja la suma de las densidades entre vecindades con pesos de arista. Hay una arista base con densidad local al menos $\delta/16$.

Las etiquetas racionales $\theta$ del cociente modular son únicas si $2D_0E_0<q$. Para levantar la igualdad de productos de un rectángulo basta el margen usado $2(D_0E_0)^2<q$, al quitar los cuatro denominadores. Por ejemplo, $4$ y $-1/9$ coinciden módulo 37 aunque los factores de alturas $2,3$ sean únicos. Con la arista base $(x_0,y_0)$ se levantan los extremos a $\theta(x,y_0)$ y $\theta(x_0,y_0)/\theta(x_0,y)$. Sus reducciones son $x/y_0,y/y_0$ y el cociente es el indicado. Las masas originales conservadas son $\ge\delta M/4,\delta N/4$. Así se pagan exactamente dos potencias adicionales de $\delta$, dando $\delta^{\kappa+2} MN\ll_\kappa D_0E_0$.

Verifiqué también el ahorro de la criba (9). Para $Z=\lfloor n^{\gamma/8}\rfloor$, $G_0=\sum_{m\le Z}\mu(m)^2/\varphi(m)\gg_\gamma\log n$ al descontar de la suma armónica múltiplos de cuadrados, que cuestan una fracción $\le\sum_{j\ge2}j^{-2}\le3/4$. Con $u_m=\mu(m)/(\varphi(m)G_0)$ y $\lambda_d=d\sum_{d\mid m\le Z}\mu(m/d)u_m$, la inversión da $\lambda_1=1$, $|\lambda_d|\le Z$ y $\sum_{m\mid d,\ d\le Z}\lambda_d/d=u_m$. El cuadrado de la suma de pesos sobre divisores mayora la cuenta de enteros sin factor primo pequeño. Para una clase módulo $q>Z$ primo en longitud $H_0$, el resto chino y la expansión de $\gcd(d,e)$ dan
$$
 \frac{H_0}{q}\sum_{d,e}\frac{\lambda_d\lambda_e}{[d,e]}+O(Z^4)
 =\frac{H_0}{q}\sum_m\varphi(m)u_m^2+O(Z^4)
 =\frac{H_0}{qG_0}+O(Z^4).
$$
Si $H_0/q\ge n^\gamma$, el error $O(n^{\gamma/2})$ cabe en $O_\gamma(H_0/(q\log n))$.

Con longitud de referencia $H_*$, paso $m$ y $R_*=H_*/q$, un nivel $K\le H_*/m<2K$ tiene longitud para $m$ igual a $H_*/(2K)$. En los tres usos, los mínimos para esa longitud dividida por $q$ y los márgenes de levantamiento son los siguientes.

| Uso | Mínimo | Cota de $(H_*/m)^4/q$ |
|---|---|---|
| $H_*=qR,\ m$ producto de dos primos de $A_d$ | $n^{0{,}279}/2$ | $n^{-0{,}0232}$ |
| $H_*=n/p,\ m=h\in D$ | $n^{0{,}02}/2$ | $n^{-0{,}29}$ |
| $H_*=Y,\ m=h\in D$ | $n^{0{,}02}/2$ | $n^{-0{,}35}$ |

En la primera línea $A_1=(0{,}389,0{,}3895]$, $A_2=(0{,}3895,0{,}390]$, $R=\lfloor n^{0{,}78}q^{-0{,}77}\rfloor$ y $H_*/m\le n^{0{,}002}q^{0{,}23}$. En las demás se usan $n^{0{,}025}$ y $n^{0{,}01}$. Todos los pasos son distintos en cada lado y sus factores exceden el corte de (9) con $\gamma=1/100$. Al dar peso $1/(LR_*)$ por paso, cada residuo de nivel $K$ pesa $\ll1/(LK\log n)$. Dividiendo los pesos por esos topes y usando $D_0=2J,E_0=2K$ para dos niveles $K,J$, la cota modular da
$$
 O_\kappa\big((L\log n)^{-2\nu}(M_K N_J)^{1-\nu}\big),\qquad \nu=1/(\kappa+2).
$$
Aquí $M_K,N_J$ son las masas anteriores a la división. El cociente procede de $km\equiv l m'\pmod q$ con multiplicadores no nulos y se ignoran parejas adicionales del grafo modular al minorar su peso por el de los conflictos. Hay $O(\log n)$ niveles y masa total a lo sumo $C_0$ por lado. Hölder devuelve exactamente $(\log n)^{2\nu}$ como máximo, y al desnormalizar se obtiene $(LR_*)^2O_{C_0,\kappa}(L^{-2\nu})$. No se pierde ningún logaritmo, incluso con conjuntos adaptativos y $L\ge1$ real. Aproximar $\kappa$ a dos prueba la variante $L^{-1/2+\epsilon}$ para cada $\epsilon>0$ fija.

### 2.2. §6.2, contraejemplo con cupo cero

**Favorable** a la existencia de un mismo perfil para todos los $q,z$, con $N_q(0)\gg n^{0{,}49}$ y $k_q(z)=0$. La nueva construcción no precisa que el grado individual fuera de cero sea $\le27$.

Las masas usadas aquí y en los apartados siguientes son las finitas. Para recordar la entrada de [B-196 §1](../../packets/choque_entre_bandas/informe.md), la factorización del binomial central da $\sum_{m<d\le2m}\Lambda(d)\le2m\log2$ para las potencias primas con peso $\log p$. Por suma diádica el total hasta $x$ es $O(x)$. Al factorizar $\lfloor x\rfloor!$ se pueden quitar los pisos con ese coste y dividir por $x$. Las potencias mayores cuestan $O(\sum_{k\ge2}\log k/(k(k-1)))$ tras la división. La integral del logaritmo da $\sum_{p\le x}\log(p)/p=\log x+O(1)$. Por sumación parcial $s_{(a,b]}=\log(b/a)+O_{a,b}(1/\log n)$, y separando en $\sqrt x$ sale $\pi(x)=O(x/\log x)$. El margen $1/e<0{,}368$ se verifica con la suma de la serie de $e$ hasta grado ocho.

Uso una inyección uniforme de $Q$ en $D$. La especial asignada a $q$ lleva la clase de $t_q$. Cada ordinaria fuerza cero con probabilidad $1/100$ y en otro caso escoge clase uniforme, con elecciones condicionalmente independientes. Fijo los múltiplos $t_q$ de $q$ en la segunda mitad de $[0,Y)$ antes de sortear la inyección. Existen porque $J_q=Y/q\gg n^{0{,}03}$ y son distintos pues $qq'>Y$ para primos distintos de $Q$. Quedan $H=|D|-|Q|\gg n^{0{,}49}$ hojas ordinarias ya que $|D|\ge s_D n^{0{,}49}$, $|Q|\le n^{0{,}47}$. Condicionada la inyección, las monedas independientes que fuerzan cero dan al menos $H/200$ ceros salvo probabilidad $O(1/H)$, aun ignorando los ceros de la parte uniforme. La especial de $q$ acertará en $t_q$. Cada par de multiplicadores no nulos hasta $n^{0{,}01}$ en módulo prohíbe por conflicto a lo sumo $1+n^{0{,}499}/q$ candidatos ordinarios. Se pierden $O(n^{0{,}129})$. Todos los demás ceros producen aristas distintas del color cero. De haber otro color común, restar los testigos de cada hoja daría justamente un conflicto. Esto conserva la primera cota de (19).

El punto delicado es condicionar en el orden correcto. Para los $m\le J_q/2+1$ sitios **positivos** de un color en primera mitad, sea $Z$ el número de hojas que aciertan. Cada hoja acierta a lo sumo una vez ya que $qh>Y$. Dada toda la inyección, el momento a parámetro uno de la parte ordinaria está acotado por $\exp((e-1)m(1/100+s_D))$ independientemente de qué hojas queden. Cada sitio positivo tiene a lo sumo un divisor de $D$, y la parte uniforme cuesta a lo sumo $m/h$ por hoja. En la parte especial, al desvelar sucesivamente cada asignación, las $m$ diferencias con su $t_r$ son no nulas, de módulo menor que $Y$. Cada una prohíbe como máximo un divisor. La probabilidad condicional de acierto es $\le m/H$ aun con todas las elecciones anteriores dadas. Iterando estos momentos y usando $1+u\le e^u$ se obtiene
$$
 E e^Z\le \exp\big((e-1)m(1/100+s_D+|Q|/H)\big).
$$
No se ha supuesto independencia de las especiales ni independencia entre los dos subtotales.

Para $n$ grande, $s_D\to\log(499/490)<9/490<1/50$, $|Q|/H=o(1)$ y el paréntesis es menor que $1/20$. Por $e<3$, el exponente de Markov en $J_q/8$ es $\le-3J_q/40+1/10\le-J_q/20$ eventualmente. La unión sobre $\sum_{q\in Q}q\le n^{0{,}94}$ consultas sigue siendo $o(1)$. El punto cero añade a lo sumo **un sitio**, incluso cuando soporta muchísimas hojas. Quedan menos de $J_q/8+1<J_q/4$ sitios ocupados por color en la primera mitad. Falla ya el requisito 1 del cupo. Sin excluir el cero antes del momento exponencial la estimación sería falsa.

### 2.3. §6.3, equilibrio y puntuación

**Favorable** a (R), (S), su equivalencia en el régimen de saturación de los dos funcionales y la deducción de (20). El antecedente $U_1\to0$ es suficiente para la saturación. No se ha establecido la implicación recíproca desde los máximos libres al coste original.

**Transferencia que exige más cuidado.** En $I=[1,n]$ uso la media $E_I$ y los grados de las clases altas minimizantes, incluidas las de $P=(0{,}485,0{,}490]$ y los primos de $T$ no usados en $Q,P,D$. Para $l=D_A,m=D_T,d=l+m$, pongo $g=(l-1)_+$, $F=(d-1)_+-g$, $r=s_T/s_A$ y $W=E_I(d-1)_+$. Según $l=0$ o $l>0$ vale $F=(m-1)_+$ o $F=m$, y la expansión da
$$
 (F-rg)^2+F+r^2g
 =2(1+r)m1_{l>0}+m(m-1)+r^2 l(l-1)-2rlm.
$$
Para dos primos distintos el error en media del resto chino es de módulo a lo sumo $1/n$. El término principal de las tres últimas expresiones es $(s_T-rs_A)^2$ menos diagonales no negativas. En consecuencia
$$
 U_1\le W\le\max(1,r^{-2})
  \left(2(1+r)U_1+\frac{(|T|+r|A|)^2}{n}\right)\ll U_1+n^{-0{,}002}.
$$
Así queda reproducida la dependencia de B-196, sin suponer cobertura.

Para $c_p$ con $\sum c_p/p=0$, el cuadrado de $\sum c_pX_p$ recortado a $d\ge2$ tiene media a lo sumo
$$
 2\|c\|_\infty^2 W+\frac{(\sum|c_p|)^2}{n}.
$$
Los términos distintos ya tienen ese soporte y sus términos principales suman $-\sum c_p^2/p^2$. La diagonal se paga con $d1_{d\ge2}\le2(d-1)_+$. Omitir el recorte haría aparecer una masa constante. Este es el cálculo de [B-192 §3.1](../../packets/estrellas_criticas/informe.md) con coeficientes centrados exactamente.

Tomo ahora $x=D_Q,y=D_D,V=x+y,b=D_P$, $f=x-\alpha V$, $g'=b-\beta V$ donde $\beta=s_P/(s_Q+s_D)$. Ambos están centrados en el sentido anterior y sus coeficientes son acotados uniformemente. Solo interesa $bV>0$. Ahí $d\ge2$, $b\le d-1$, y
$$
 b f^2/V\le\beta f^2+|g'||f|\le(\beta+1/2)f^2+(g')^2/2.
$$
La primera desigualdad usa $|f|\le V$. Se puede pagar el grado completo de anclaje, no solo el indicador de su unión. Tampoco se requiere un tercer momento. Denotando por $\phi$ el integrando de $\Phi$,
$$
 E_I[b\phi(x,y)]\ll W+|T|^2/n.
$$

Para cada $p\in P$ uso representantes $1\le b_p\le p$ y $B_p=\lfloor n/(pY)\rfloor$. En el bloque $0\le j<B_p$ los enteros $i=b_p+p(jY+t)$ con $0\le t<Y$ están en $I$, incluso si $b_p=p$. El residuo de $t$ módulo cada $r'\in Q\cup D$ es $(b_{r'}-b_p)p^{-1}-jY$. La misma transformación sirve para las dos familias. Por primo no se repite una posición entre bloques. Entre primos sí puede repetirse y precisamente por eso se usa $b$. Al quitar las colas no negativas,
$$
 \frac Yn\sum_{p,j}\Phi_{p,j}\le E_I[b\phi],\qquad
 \Omega=\frac Yn\sum_p B_p\in[s_P-|P|Y/n,s_P].
$$
El extremo inferior es positivo y separado de cero eventualmente, con $|P|Y/n\le n^{-0{,}01}$. Hay al menos un bloque común con coste a lo sumo $E_I[b\phi]/\Omega$. Esto demuestra (R) con el error de potencia indicado. Sustituir en los cuadrados las masas finitas por límites sin retener el error logarítmico no justificaría ese error.

**Puntuación.** En el bloque libre, sean $h=xy/V$ y $A_L=E[(h-L)_+]$, con media $E$ en $[0,Y)$. La identidad exacta, también en el vacío, es
$$
 (1-\alpha)^2 E x+\alpha^2 E y-A_L
 = E[(x-\alpha V)^2/V+\min(L,h)].
$$
La combinación de las masas recíprocas del lado izquierdo da $G$ con error al sustituir las medias de módulo $\le((1-\alpha)^2|Q|+\alpha^2|D|)/Y=O(n^{-0{,}001})$. Ese redondeo puede tener ambos signos. Para $L\ge1$ fijo, la derecha está entre $c\Phi$ y $L\Phi$ para una constante uniforme $c>0$. Si $xy>0$, entonces $h\ge1/2$ por integralidad. Si hay una sola familia presente, el cuadrado dividido por $V$ vale al menos $\min(\alpha,1-\alpha)^2$, separado de cero. Esto permite pagar tanto el indicador como el propio cuadrado. En particular para el máximo
$$
 c\min\Phi-O(n^{-0{,}001})\le G-M_L
 \le L\min\Phi+O(n^{-0{,}001}).
$$
Se deducen (S) y la equivalencia de saturación. La presencia de dos grados mayores que $L$ es necesaria para puntuar, no suficiente.

**Comparación con (20).** Si $y\ge(1-\alpha)V/2$ y $V>0$ se paga $x/(1+y)\le2/(1-\alpha)$ por el soporte. Si $V=0$ todo es cero. En los demás casos $|f|>(1-\alpha)V/2$, y $x/(1+y)\le4f^2/((1-\alpha)^2V)$. El intercambio de papeles da $E[x/(1+y)+y/(1+x)]\ll\Phi$ para los mismos vectores. En los sitios $y<K$ el coste por incidencia de $Q$ es $\ge1/\lceil K\rceil$, también para $K$ no entero. Para $K=3/2,y=1$ falla $1/K$. Como $\lceil K\rceil\le2K$ y $|Q|/Y=O(n^{-0{,}03})$, se recobra (20) con el redondeo indicado en [el alcance](../../packets/una_opcion/alcance.md). En sentido inverso el redondeo de $D$ es $O(n^{-0{,}001})$. El paso usa el mismo vector de $D$ para todos los colores de $Q$ y cuenta multiplicidad por primo.

### 2.4. §6.4, una o dos rejillas

**Favorable** como contraste para perfiles fijos de conjuntos. Los tamaños predeterminados son los de una sola clase por primo. No se construyen particiones en residuos ni se realiza el paso primo.

Un primo $n^{0{,}20}<r\le n^{0{,}21}$ existe eventualmente por la estimación de masa. Dos planos de $r^2$ sitios caben pues $2r^2=o(Y)$. Cada fila tiene longitud $\le B=\lceil n^{0{,}11}\rceil=o(r)$. Al empaquetar sin fraccionar ninguna, cada pendiente agotada cubre al menos $r(r-B)$ sitios. Por tanto con $N\asymp Y$ incidencias bastan $\le1+N/(r(r-B))=O(n^{0{,}10})=o(r)$ pendientes. Reservar pendientes disjuntas por familia y no repetir sitios en cada recta impone a lo sumo un cruce por pareja.

En cada plano y familia, $\mu=N/r^2\to\infty$ y el máximo grado es $\le1+\mu/(1-B/r)$. De ahí
$$
 \sum|d-\mu|=2\sum(d-\mu)_+\le2r^2+2NB/(r-B)=o(N).
$$
Los sitios de grado menor que cualquier $K$ fijo son $o(r^2)$ y por el tope de la otra familia reciben $o(Y)$ incidencias suyas. Esto verifica los dos recuentos de umbral. Dividir por $1+K$ en el complemento y luego hacer $K\to\infty$ da las dos medias recíprocas pequeñas.

En un plano las masas de filas son $Ys_Q+O(|Q|)$ y $Ys_D+O(|D|)$. La suma de $|x-\alpha V|$ es $o(Y)$ por la variación anterior. Esto da $\Phi=o(1)$, pues $f^2/V\le|f|$. En dos planos se puede alcanzar la partición $1/4,3/4$ en la primera familia y $3/4,1/4$ en la segunda con error $o(Y)$ en incidencias. Cortar tras la primera fila que rebasa el objetivo cuesta como máximo $B$ si se cuentan longitudes. En el primer plano $\sum f=-GY/2+o(Y)$ y $\sum V=(s_Q+3s_D)Y/4+o(Y)$. Cauchy da una contribución a $\Phi$ al menos $G^2/(s_Q+3s_D)+o(1)$, separada de cero. Los dos umbrales simultáneos y el soporte pequeño permiten por tanto un desequilibrio local grave. La existencia del perfil de un plano impide inferir de este ejemplo una separación entre óptimos.

## 3. Fuentes, falsaciones y relevo

Trabajé en la copia asignada desde las 19:19 UTC del 26 de diciembre de 2026. La reconstrucción del §1 quedó escrita a las 19:20:38, antes de la lectura de las pruebas, después de ver la ficha y extractos que incluían el arranque de §§6.1–6.2. Cotejé las instrucciones, el estado, el obstáculo, las fichas, la reserva y los relevos pertinentes. Leí las seis fuentes íntegras de B-214, incluido el código de los dos controles de B-208. Para las dependencias externas a esa ficha usé [B-196 §§1 y 7](../../packets/choque_entre_bandas/informe.md), [B-192 §3.1](../../packets/estrellas_criticas/informe.md) y [B-204 §§2–3 y 5](../entera_cuarta/informe.md). En particular, con representante $1\le x_0\le ph$, la condición para que la clase de $r$ acierte en la fila es $((z-x_0)(ph)^{-1}\bmod r)<1+\lfloor(n-x_0)/(ph)\rfloor$ por $phr>n$. Los alcances de B-146 y B-152, el diario, los intentos y otros antecedentes se consultaron selectivamente. Los resultados analíticos de esos dos paquetes no hacen falta aquí. Se conserva el crédito de B-208 al método de Green y Walker para las valuaciones y a la criba de Selberg. Las versiones necesarias se justifican en el propio trabajo. No he consultado artículos externos ni revisado de nuevo resultados ajenos al §6.

### Fuentes exactas

Las líneas siguientes dan los SHA-256 de las seis fuentes de B-214, los tres informes adicionales y las huellas del estado y del catálogo de la copia. La última línea identifica el encabezado y el §1 hasta el salto de línea tras el último párrafo.

~~~text
d739e082dd046299eb98e491f9b9b0e39a29ee0a2f8a8b82b563dbe1330e579c  research/packets/una_opcion/alcance.md
896e291c3d65af45d84cea26b0ac9506319e83f2e4f1e25fca778df82baa4035  research/packets/una_opcion/informe.md
8f707bfd854d9b0e8654c66cfd9abcae9892994e778d19801f43446fc7790759  research/reviews/una_opcion/informe.md
c217d6e64e6e4114e755888e3410e5be53891bda6939ffac340aeb3216ce9c58  research/reviews/una_opcion/control.py
e807717c56cb266e746336a3656bb20e37ac7a789114aae7600d0071c459659c  research/packets/una_opcion/verificar.py
5a172873b0d3a2c77c879d2857e23fdc808b3b1a85cf3c555c2f4c9b9b5a333d  research/packets/choque_entre_bandas/alcance.md
76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59  research/packets/choque_entre_bandas/informe.md
663f71d22ecf5940824cf15da5acbfe060d08c1a340eb8d2305ee3dc8716f2b4  research/packets/estrellas_criticas/informe.md
ec8c9c9028ae6dbe8a09f4d385aa17ebbb62fcf77b87f887bb0ea769737dedf9  research/reviews/entera_cuarta/informe.md
c5ffd8e8620a1a3904df701b3767acfacff77083ee3dcdd460cb48964d8105c0  docs/STATE.md
13948dc9a0dfbaaf19f728be1b8c43947288df07ca454edcb975d6f15201b852  docs/research/priority-state.json
c1c9d80d497f15feccaac9efa282b3bfee1a6c266cfde94189ce540c9b90bbf0  Reconstrucción de equilibrio
~~~

El encabezado y el §1 de lectura_pasos dan la huella declarada b70ffdb8cc52a084ed54996a925195a0e49cf71d56dead2436543188ec17b895. Sus huellas históricas del estado y del catálogo coinciden en la copia 7a8096205c5a8aa8c61812bf829ca055cd437ce6. El recibo de una_opcion que figura en el relevo tiene huella 6a20569eb17726ed482473938d3fc5058328ce582895c1f3c09567b05bb64441. No se modificó.

### Ejecuciones y alcance de los controles

Con Python 3.12.14 ejecuté desde la raíz de la copia estas órdenes.

~~~sh
for f in research/packets/una_opcion/verificar.py research/reviews/una_opcion/control.py
do
  python3 -B "$f"
  python3 -B -O "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f" --self-test
done
d=research/reviews/equilibrio
python3 "$d/control.py"
python3 -O "$d/control.py"
python3 "$d/control.py" --self-test
python3 -O "$d/control.py" --self-test
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings "$d/control.py"
git --no-optional-locks diff --check
for f in "$d"/*; do git --no-optional-locks diff --no-index --check /dev/null "$f"; done
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

Cada programa devolvió 0 en modo ordinario y 10 al detectar su mutación. Las salidas se conservaron byte por byte al optimizar y no hubo texto por el canal de errores. Las huellas de las salidas ordinaria y de falsación, en ese orden por programa, fueron las siguientes.

~~~text
a41ee980f719744c8457c68f69b37b64e21f812f78f40a43e038a1b0c506a80d  una_opcion
455f6f58f1b53da133f196db6f382b49917d4df4174970be1787a6be55acd33c  una_opcion
7eb8d6963528426b67d26c59d0c1a313b350bb8481a234ec0e941b55c7934413  lectura_pasos
db6f39edce380036050f1a4a4352893f22435f28762f42527778f1f4ea1c56e6  lectura_pasos
ab60d1b7c5d10eefbe8e212c66266d47b45b66ac3ec40148bb6407a2be2baa98  equilibrio
fdb953445ac52b812f69ee6e4c9a0d2d9e11d14efa44395c5dd635f7a986470f  equilibrio
~~~

**Control de lectura_pasos.** Favorable en su alcance finito. Reproduje la diferencia entre el margen de un solo cociente y el del producto en 37 y 73, las 48 permutaciones de puntuación uno, los 899 perfiles que separan los órdenes de minimización y los 120 bloques. En la prueba de los cupos hay 24 primos seleccionados de $Q$, no toda la banda. Las hojas reservadas en segunda mitad y el único sitio ocupado en primera bastan para refutar el recuento por totales. La mutación declara cupo uno para 7949 pese a disponer de un sitio donde hacen falta cuatro. La prueba de rejillas usa el equilibrio simétrico y comprueba el paso de cero a 7396 para la suma de $(x-y)^2/(x+y)$. No prueba por cálculo la construcción eventual ni el exponente variable. El programa de una_opcion reproduce a su vez el recibo de 237 bytes y detecta la falsa elevación $1/4\equiv-4\bmod17$ a igualdad racional.

**[Control de esta revisión](control.py).** Las dos salidas son

~~~text
CONTROL_OK bloques (504, 3604, 1) cortes (16, [6, 8, 10]) inyección (2460, 951, 21) planos (3036, '33856/55') traslados (9, 126, 23683, 3)
VIOLATION: anclaje (0, 0) sitios múltiples 598 pago de bloques 7795962354648579217297/1339858783108702140 presupuesto 6887518980207083106107/1339858783108702140
~~~

* En $n=38819$ recorro las seis elecciones inferiores de una miniatura con tres primos de anclaje y un primo alto fuera de las tres subbandas. Comparo la suma de los bloques con la del intervalo incluidas las colas. En 504 bloques verifico la identidad exacta de puntuación a tres umbrales, con una puntuación positiva entre las consultas. La mutación reemplaza $D_P$ por el indicador de su unión. El primer perfil tiene 598 sitios de anclaje múltiple con grado positivo de las dos familias juntas y el presupuesto mutilado queda por debajo de lo transferido.
* Pruebo 16 cortes no vacíos con pesos desiguales y valuaciones positivas y negativas para $\kappa=5/2,3,9/2$, eliminando raíces mediante potencias enteras. Hay 6, 8 y 10 cortes que conservan o mejoran el cociente, respectivamente.
* En $Y=109$ contrasto el momento de base dos por enumeración de las 60 inyecciones para cada una de 41 consultas. La parte ordinaria se integra exactamente y la especial se contrasta con la cota condicional. Hay 951 casos con acierto especial. Los 21 términos con cero ordinario posible verifican el papel de los múltiplos positivos.
* En orden 23 las mismas 3036 filas por longitud y color, con $\alpha=3/5$, pasan el umbral dos en ambos sentidos. La suma de $f^2/V$ vale cero en un plano y $33856/55$ en dos. Esta miniatura usa grados $(12,8)$ y $(3,6),(9,2)$.
* Para la nota separada, el control de los tres bloques de longitud 5003 incluye nueve pasos y 23683 consultas de residuos. Tres dan coste a lo sumo $1/3$. La cuenta es finita, con máximos exactos de las clases y control de las divisiones en intervalos.

La inspección estática del programa propio pasó sin errores ni avisos. La comprobación de diferencias no produjo diagnósticos de espacios. En los archivos nuevos la comparación fuera del índice dio 1 por diferencia con el vacío. La comprobación pública local dio «1994 archivos, 383 módulos, 199 lemas y objetivos, 72 investigaciones y 6 reservas. Control local OK.». Los controles no certifican los límites asintóticos. No ejecuté Lean, no integré cambios ni modifiqué el catálogo.

**Cierre.** A las 19:35 UTC, main local era 07b4d69385f18fdab87c4c0bc02120ab15dc4ecc, versiones 50/7/87. La copia permanece en 50/7/83. Verifiqué en la base, copia y dicha referencia las seis fuentes de B-214, las siete de B-208, ambos relevos de B-208 con sus evidencias y los informes adicionales usados. Las fichas coinciden y la reserva de B-214 coincide en copia y main. La reserva se añadió después de la base. Dejo al orquestador la integración sobre la referencia que corresponda.

**Relevo.** Recomiendo aceptar los §§6.1–6.4 en el alcance precisado. Lo primero pendiente para la aplicación de (S) es probar un déficit fijo para un solo $L$, por ejemplo $L=1$, en todas las clases aritméticas. La [nota sobre traslados](traslados.md) queda separada para otra revisión. Ni el dictamen ni el ensayo cambian la cota general $1/e$ o resuelven las preguntas originales.
