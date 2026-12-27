# B-264 · Qué pueden explicar muchos focos en seis tramos de una fila

Codex, producción independiente `agrupacion_filas`, 27 de diciembre de 2026 UTC. Prueba escrita de autor. Se mantiene abierta la mejora de $1/e$ para Erdős 688.

## 1. Pregunta, hipótesis y resultados

Parto de [B-262](../momento_filas/informe.md). Para tres franjas disjuntas $E=A,B,C$ de primos $n^{u_E}<p\le n^{v_E}$, sean
$$
 1/e<u=\min_E u_E,\qquad v=\max_E v_E<3/8,\qquad u_E<v_E.
$$
Pongo
$$
 a=(u_A+u_B)/2,\quad b=v_A+v_B,\quad c=v_C,\quad k=1-b,\quad
 l=\min(k,1-2c),\quad h=b+c-1,\quad \beta=6h/5 .
$$
En particular $k,l>1/4$, $3/e-1<h<1/8$ y $\beta<3/20<a$. Usaré $3/e-1>1/10$, por ejemplo por $e<30/11$ sumando su serie hasta $1/5!$ y mayorando la cola desde $1/6!$ por la geométrica de razón $1/7$. Cada primo tiene **una sola clase** $b_p$. En $I=\{1,\ldots,n\}$ sean $I_p$ sus indicadoras, $D_E=\sum_{p\in E}I_p$, $s_E=\sum_{p\in E}1/p$, $w_E=n^{-1}\sum_I(D_E-1)_+$. Omito el subíndice para la unión de las tres franjas.

Sea $\mathcal M=\{M=pq:p\in A,\ q\in B\}$, $K_M=n/M$, $L_{M,z}=\{x\in I:x\equiv z\bmod M\}$. Se distinguen todos los residuos $z\bmod M$ del único $z_M$ fijado por $b_p,b_q$. Para las seis funciones reales $\phi_j\in C^\infty_c(0,1)$, $0\le\phi_j\le1$, de integrales positivas, con soportes en seis intervalos disjuntos, pongo
$$
 X_j(f;M,z)=K_M^{-1}\sum_{x\in L_{M,z}}\phi_j(x/n) f(x),\qquad
 S_j(f)=X_j(f)-\mathbb E_z X_j(f).
$$
Aquí $\mathbb E_z$ usa todos los residuos para el mismo $M$, incluso cuando se aplique luego una máscara. Escribo $S_j=S_j(D_C)$ y $Y_{r,j}=S_j(I_r)$. Una lista admisible $\mathcal F$ consta de hasta $n^{a+o(1)}$ polinomios primitivos irreducibles enteros de grado positivo acotado y altura $n^{O(1)}$, sin repeticiones salvo signo. Los topes de grado y del exponente de altura se fijan de antemano. Se puede elegir la lista tras conocer todo el perfil. Sea $\mathcal B_M=\{z:M\mid F(z)\text{ para algún }F\in\mathcal F\}$. Uso la notación
$$
 \int_{\mathcal F} V=\sum_{M\in\mathcal M}\frac1M
                  \sum_{z\notin\mathcal B_M} V(M,z),\qquad
 \|V\|_{6,\mathcal F}^6=\int_{\mathcal F}|V|^6 .                         \tag{1}
$$
La lista vacía se indica por $\varnothing$. No hay un divisor adicional por el número de productos.

El ensayo inicial fue atribuir el crecimiento de (2), (3) o (15) de B-262 a muchos sitios de alto grado, sin que ninguno dominase. Para falsarlo distinguí un foco por etiqueta, muchos sitios elegidos por etiqueta y el perfil entero. El criterio de parada era una cota uniforme de primer orden o una separación demostrada entre mecanismos con la misma aritmética. El ensayo dio los siguientes resultados.

* **Retirada con coste acotado para todos los residuos**. Si $0\le g\le D_C$ es cualquier parte de masa $\sum_I g\le n^{\gamma+o(1)}$ con
  $$
           \gamma=1+2a/3-5b/6,
  $$
  una sola lista admisible de condiciones lineales hace $o(1)$ el sexto momento de sus medias de fila mayores que uno. En los seis tramos, el sexto momento de la segunda mayor de sus medias sin centrar es $o(1)$ sin umbral, con esa lista. Si además $\sum_I g\le n^{6k-5c/2}$, el sexto momento ordinario de $S_j(g)$ en cada tramo es $o(1)$. En §3 se aplica esto a $n^{0{,}447}$ sitios arbitrarios con toda su multiplicidad en unas franjas concretas. Sigue abierta la cota para el resto del perfil.
* **Un foco por primo**. Si $g$ registra un sitio elegido de la clase de cada $r\in C$ como máximo, se puede quitar su aportación al sexto momento ordinario con $n^{\beta+o(1)}$ centros. El exponente es óptimo. Incluso sin lista la segunda mayor de las seis medias de $g$ da $o(1)$ en sexto momento. Esto último sigue valiendo designando hasta $n^\delta$ sitios por primo, para cualquier $0\le\delta<3-5b/2-3c$, intervalo de longitud positiva.
* **Perfil aritmético que separa las pruebas**. En §§5–6 doy una asignación de clases para cada $n$ grande, con $m=n^{\beta+o(1)}$ centros, en que (15) de B-262 en cualquier tramo diverge tras **toda lista de tamaño $o(m)$**, y con las $m$ condiciones lineales pasa a $o(1)$. Al mismo tiempo la suma (3) de B-262, con signo y sin peso adicional, es $o(1)$ aun sin retirar centros. En ese mismo ejemplo, si en $Q_M$ se usa el momento positivo del mínimo de orden $0<q<2b/k$, en particular de orden cinco, la suma diverge incluso tras **la mejor lista admisible completa**. Los seis $S_j$ tienden uniformemente a cero. En el propio orden $2b/k$ se obtiene $o(1)$ aun sin lista. La pérdida de $C$ tiende a una constante positiva.
* **Restricción en cada sitio**. En §4 pruebo una cota cuadrática uniforme para la segunda mayor observación positiva al variar $M$ entre todas las filas que pasan por un sitio dado, aunque sea un foco de todas las clases. Esta parte no presupone ni pérdida pequeña ni elección de una lista.

La construcción distingue la sensibilidad de los momentos a muchos focos pequeños. No refuta una cota constante para (15) con $n^{a+o(1)}$ condiciones, ni para (3) con seis factores.

## 2. Reconstrucción de las premisas y del paso al 688

### 2.1. Masas, listas y filas verdaderas

Registro las pruebas usadas de [B-262, §§2–5](../momento_filas/informe.md), con la cuenta de masas de [B-259, §2](../espectro_farey/informe.md). Se tiene
$$
 s_E=\log(v_E/u_E)+O(1/\log n),\qquad \pi(t)\ll t/\log t\quad(t\ge2).
$$
Los primos de $(m,2m]$ dividen $\binom{2m}m\le4^m$. Sumando en escalas de dos resulta $\sum_{p\le t}\log p\ll t$, que da la segunda estimación separando en $\sqrt t$. Las potencias $p^i\le t$ con $i\ge2$ añaden $O(\sqrt t\log t)$ al contar $\log p$ por potencia. Contando en $\log(\lfloor t\rfloor!)=t\log t+O(t)$ el redondeo cuesta $O(t)$ y sustituir todas las potencias por los primos cuesta también $O(t)$ por la convergencia de $\sum_{j\ge2}\log(j)/(j(j-1))$. Así $\sum_{p\le t}(\log p)/p=\log t+O(1)$, y la sumación parcial contra $1/\log t$ prueba la fórmula, uniformemente en extremos dentro de un compacto positivo. En particular $R=|C|=n^{c+o(1)}$ y $|\mathcal M|=n^{b+o(1)}$, aplicando la fórmula a las partes superiores de anchura $1/\sqrt{\log n}$ en exponentes. También $\sum_M 1/M=s_A s_B$.

Supóngase $w\to0$ y póngase $\rho=n^{2v-1}+n^{-u}$. Para un polinomio admisible $F$, sea $E_F=\{r\in E:r\mid F(b_r)\}$, $\Phi_E(F)=\sum_{r\in E_F}1/r$. Fuera de los ceros de $F$ en $I$, el grado de esas clases es $O(1)$ por el número de divisores primos mayores que $n^u$ del entero no nulo $F(x)$ de tamaño polinómico. En los $O(1)$ ceros se usa $D\le n^v$. El segundo momento factorial de esas clases, con media en $I$, es así $O(w+n^{2v-1})$. Contar por parejas con el resto chino da
$$
             \sup_F\Phi_E(F)\ll\sqrt{w+\rho}.
$$
Se ha pagado $\sum r^{-2}\ll n^{-u}$ por la diagonal y $O(n^{2v-1})$ por los redondeos.

Dos polinomios distintos de la lista comparten $O(1)$ primos en sus conjuntos $E_F$. En efecto el mapa $(U,V)\mapsto UF+VG$, en grados de $U,V$ menores que los de $G,F$, tiene matriz cuadrada de orden acotado y determinante entero no nulo por coprimalidad, de tamaño polinómico. Una raíz común modular anula el determinante al evaluar toda la imagen en esa raíz, aun con caída de grado. Si $J$ condiciones se cumplen $m_r$ veces en cada primo de $E$, se deduce $\sum_r(m_r-1)_+^2\le C_0 J^2$. Por Cauchy, cobrando primero el primer uso y luego los demás, $\sum_{F}\Phi_E(F)\le s_E+J\tau_E$ en toda sublista de longitud $J$, donde $\tau_E=(C_0\sum_{r\in E}r^{-2})^{1/2}$. Aplicado a las condiciones con $\Phi_E>\tau_E$ da $\sum_F(\Phi_E(F)-\tau_E)_+\le s_E$. Por tanto
$$
 \sum_{M:z_M\in\mathcal B_M}1/M
 \le\sum_F\Phi_A(F)\Phi_B(F)
 \le s_A\sup_F\Phi_B(F)+\tau_A s_B+|\mathcal F|\tau_A\tau_B=o(1).       \tag{2}
$$
En el último paso se aplica la cota primero a $A,B$ recortados por abajo en $\epsilon>0$ fijo en exponentes. Entonces $\tau_E\ll n^{-(u_E+\epsilon)/2}$. El coste de los productos suprimidos es $O(\epsilon)+o(1)$ por las masas. Se envía $\epsilon$ a cero al final. Esta prueba admite la unión de un número fijo de listas de los tamaños indicados y no requiere ninguna tasa para $w$.

Sea $H=\{D\ge2\}$, $\theta=s_C/s$ y $\mathbb E$ la media en $I$. Para $d_r=1_{r\in C}-\theta$, el término de parejas distintas en $\mathbb E(\sum d_r I_r)^2$ es $O(\rho)$ por $\sum d_r/r=0$ y el resto chino. Solo se produce en $H$, donde la diagonal cuesta a lo sumo $2w$. Así
$$
 \mathbb E1_H(D_C-\theta D)^2\ll w+\rho,\qquad
 \mathbb E\frac{D_A D_B}{1+D_C}\ll w+\rho .                             \tag{3}
$$
Para la segunda cota, si $D_C\ge\theta D/2$ se usa $D^2/(1+D_C)\le2D/\theta$ en $H$. En caso contrario $D^2\le4(D_C-\theta D)^2/\theta^2$. Esta es la cancelación de grados de [B-196](../choque_entre_bandas/alcance.md).

La última media en (3) es la suma con pesos $1/M$ de $K_M^{-1}\sum_{x\in L_{M,z_M}}(1+D_C(x))^{-1}$. Para una familia de productos de masa $\gg1$ esta expresión de fila es $O(w+\rho)$, aun retirando (2). En cada fila el promedio con divisor $K_M$ de $\phi_j(x/n)$ es $\int_0^1\phi_j+O(1/K_M)$ por variación acotada. Cauchy aplicado a $\sqrt{\phi_j(1+D_C)}$ y $\sqrt{\phi_j/(1+D_C)}$ da entonces $X_j(D_C)\gg(w+\rho)^{-1}$ en los seis tramos a la vez. Puesto que $\mathbb E_z X_j(D_C)=s_C\int_0^1\phi_j+O(R/n)$ por el mismo recuento en cada clase, se sigue
$$
       \min_j S_j(M,z_M)\gg(w+\rho)^{-1}
                  \quad\text{en productos de masa }\gg1.               \tag{4}
$$
Este paso usa que $z_M$ viene de las clases elegidas en $A,B$.

### 2.2. Signo, repeticiones y umbral

Para seis familias $y_{r,i}$ la suma sobre $r_1,\ldots,r_6$ distintos de $\prod_i y_{r_i,i}$ se obtiene sumando sobre permutaciones de seis índices, con su signo, el producto sobre sus ciclos $B$ de $\sum_r\prod_{i\in B}y_{r,i}$. Al expandir, las permutaciones que conservan una tupla repetida se emparejan por una transposición, y para una distinta solo queda la identidad.

En un mismo tramo escribo $S=S_j$ y $T$ para esa suma distinta con $y_{r,i}=Y_{r,j}$. Como $Mr>n$, cada etiqueta acierta en a lo sumo un sitio de la fila. Así $|Y_{r,j}|\le1/K_M$ y $B_2=\sum_r |Y_{r,j}|^2\le(|S|+O(1))/K_M$. Para una permutación que mueve $d$ índices, el módulo de su término no excede $|S|^{6-d}B_2^{d/2}$ por monotonía de las normas de sumas de potencias. Si $|S|\ge L/\sqrt{K_M}$ con $L$ fijo suficientemente grande, $B_2/S^2\le 1/L+O(1/L^2)$ y las 719 permutaciones no triviales cuestan juntas a lo sumo $S^6/2$. En el resto todas cuestan $O(K_M^{-3})$. En consecuencia
$$
  \tfrac12 S^6-O(K_M^{-3})\le T\le 2 S^6+O(K_M^{-3}),\qquad
  \sum_M K_M^{-3}\le n^{4b-3}=o(1).                                    \tag{5}
$$
Esto admite un selector $j(M,z)$ y una máscara cualquiera de ceros y unos.

En los tramos diferentes sea $T_\times$ la suma distinta con $y_{r,i}=Y_{r,i}$. En $Q_M=\{z\notin\mathcal B_M:\min_j S_j\ge K_M^{-1/2}\}$ se tiene
$$
                   T_\times=(1+o(1))\prod_{j=1}^6 S_j .                  \tag{6}
$$
En un ciclo de tamaño $d\ge2$ la expansión en $X_j(I_r)$ y sus medias tiene a lo sumo un factor $X_j(I_r)$ por término no nulo, por los soportes disjuntos y $Mr>n$. La contribución del ciclo es $O(n^{-(d-1)u_C}(1+\sum_{j\in B}S_j))$ ya que $\mathbb E_z X_j(I_r)\le1/r+1/n$. Dividir por $\prod_{j\in B} S_j$ cuesta a lo sumo $O((K_M n^{-u_C})^{d-1})=o(1)$ en total para ese cociente. Esto prueba (6), uniformemente. Se mantienen los signos originales.

Por (4)–(6), para refutar $w\to0$ bastaría acotar (1) con $V=|S_j|^6$ para algún selector, o con $V=1_{Q_M} T_\times$, o con $V=1_{\{\min S_j>L\}}(\min S_j)^6$ para un $L>0$ fijo. Cada condición se pide tras alguna lista admisible. El último funcional es el de (3) de B-262 con el peso del §5 y un umbral fijo, salvo un factor $1+o(1)$. El primero con $j$ fijo es exactamente la derecha de la igualdad en (15) de B-262. En efecto, la transformada aditiva finita con normalización $1/M$ convierte la norma cuadrática con media en $z$ en la de suma de cuadrados, por ortogonalidad de caracteres. Quitar a $S_j^3$ las coordenadas de los residuos prohibidos equivale a proyectar su transformada fuera del espacio generado por sus respectivas masas puntuales transformadas. Ninguna de estas cotas generales se presupone.

Si se excluyera toda sucesión con $w\to0$, habría $\eta>0$ con $w\ge\eta$ para todo $n$ grande y toda asignación. Para $t<1/e$ fijo tan próximo que $\log(1/t)-1<\eta$, las tres franjas están disponibles. La capacidad de una clase por primo $n^t<p\le n$ es a lo sumo $n\log(1/t)+o(n)$ por las masas y $\pi(n)=o(n)$. El exceso total es al menos $n\eta$. Quedarían huecos en proporción positiva y, por monotonía, $\limsup\varepsilon_n\le t<1/e$. La deducción sigue siendo condicional.

## 3. Cuánta masa dispersa se puede ignorar

### 3.1. Dos posiciones diferentes fijan el paso

En esta sección no supongo pérdida pequeña. Sea $0\le g\le D_C$, con masa $G=\sum_I g$. Se pueden designar sitios distintos para cada primo y usar pesos fraccionarios. Para una fila escribo
$$
 A_g=K_M^{-1}\sum_{x\in L_{M,z}}g(x),\qquad
 B_g=K_M^{-2}\!\!\sum_{\substack{x,y\in L_{M,z}\\x\ne y}}g(x)g(y).
$$
El uso de $A_g$ no requiere alisado. Si $x\ne y$ pertenecieran a dos filas de productos diferentes, la diferencia no nula sería divisible por al menos tres primos mayores que $n^u$, absurdo. Un producto y un sitio fijan el residuo. Cobrar una vez cada pareja ordenada da
$$
              \int_\varnothing B_g\le n^{b-2}G^2,                       \tag{7}
$$
pues $1/(M K_M^2)=M/n^2$. Esta es una estimación en el espacio de todos los residuos.

Sea $J_g$ la segunda mayor de las seis $X_j(g)$. Se cumple $J_g^2\le B_g$, por dos soportes disjuntos, y $J_g\le A_g$. Al desarrollar $A_g^6$, fuera de la diagonal completa algún factor de los cinco últimos tiene sitio distinto al primero. Por tanto
$$
 J_g^6\le A_g^4 B_g,\qquad
 A_g^6\le K_M^{-6}\sum_{x\in L_{M,z}}g(x)^6+5A_g^4 B_g.                 \tag{8}
$$
La media que se resta para centrar $X_j(g)$ es $\le G/n$, luego el sexto momento agregado de esa constante es a lo sumo $n^b(G/n)^6$.

### 3.2. Lista elegida después de ver $g$

Pongo $P_0=n^a$ y $Q=P_0 L_n$ con $L_n\to\infty$ y $L_n=n^{o(1)}$. Existe una lista de $O(Q\log n)$ centros enteros de $I$ tal que, en todos los residuos restantes,
$$
                     A_g\le \frac{n^{b-1}G}{Q}.                          \tag{9}
$$
Si $G>0$, cada fila con suma $>G/Q$ recibe probabilidad $>1/Q$ al elegir un sitio con pesos $g/G$. Entre las filas de ese tipo aún pendientes, algún sitio acierta en más de su fracción $1/Q$. Quitamos con $F(X)=X-x$ todas las que contengan el sitio y repetimos. Hay menos de $n^2$ filas, así que bastan $\lceil3Q\log n\rceil$ elecciones, por $(1-1/Q)^j\le e^{-j/Q}$. El caso $G=0$ es inmediato. Esto permite determinar una misma lista para todos los tramos sin conocer las clases de $A,B$.

Sea $\gamma=1+2a/3-5b/6$. Para $G\le n^{\gamma+o(1)}$, se puede tomar, por ejemplo, $L_n=\log(2n)\max(1,G/n^\gamma)^2$. En efecto (7) y (9) implican
$$
        \int_{\mathcal F} A_g^4 B_g
        \le n^{5b-6-4a}G^6/L_n^4=o(1).                                \tag{10}
$$
Además $n^b(G/n)^6\le n^{4a-4b+o(1)}=o(1)$. Por (8), $\|J_g\|_{6,\mathcal F}=o(1)$. También se controla la segunda mayor de los $|S_j(g)|$, que es a lo sumo $J_g+G/n$.

Para tratar la diagonal añado a la misma lista los sitios con $D_C(x)\ge2\sqrt R$, recordando $R=|C|$. Si son $N_0$ y suman $V$ incidencias, dos sitios distintos comparten a lo sumo dos primos, de modo que
$$
 V^2/R-V\le2N_0(N_0-1)\le V^2/(2R).
$$
La primera cota es Cauchy sobre las etiquetas contando sus parejas de sitios. Por tanto $V\le2R$, $N_0\le\sqrt R$, dentro del presupuesto. En las filas supervivientes, la mayor contribución individual a $A_g$ es a lo sumo $2n^{c/2-k}=o(1)$. Si $A_g>1$, se sigue $B_g\ge A_g^2/2$ para $n$ grande, restando de $A_g^2$ la diagonal de dos factores. Por (10) se obtiene
$$
             \boxed{\quad\int_{\mathcal F}1_{\{A_g>1\}} A_g^6=o(1).\quad} \tag{11}
$$
Si se cumple también $G\le n^{6k-5c/2}$, por (8) el término de la diagonal completa en el sexto momento es a lo sumo
$$
 \frac{\sum_{M\in\mathcal M} M^5}{n^6} (2\sqrt R)^5 G
   \ll \frac{n^{6b-6+5c/2}G}{(\log n)^2}=o(1),
$$
usando $\pi(t)\ll t/\log t$ para contar los dos primos de $M$. De aquí
$$
       \boxed{\qquad \int_{\mathcal F} \max_j|S_j(g)|^6=o(1).\qquad}      \tag{12}
$$
Los términos de centrado se habían controlado ya. En (11) se puede cambiar uno por cualquier constante estrictamente positiva fija.

Estas estimaciones permiten una reducción uniforme. Para (15) de B-262 y para (2) con cualquier selector, bajo las hipótesis de (12), basta acotar el sexto momento del perfil $D_C-g$ tras alguna lista admisible. En efecto se unen las dos listas, se aplica la desigualdad triangular a las normas y se usa (5) para las etiquetas originales. También se admite la dirección inversa para la acotación de esos momentos después de unir las listas. Para el mínimo de seis tramos con umbral fijo basta (11). Si $\min_j S_j(D_C)>L+1$, o $A_g\ge\min_j S_j(D_C)/2$ o $\min_j S_j(D_C-g)\ge\min_j S_j(D_C)/2$. Para $L>1$ fijo se acota así la integral por $2^6$ veces la suma de (11) y del momento del mínimo del resto por encima de $(L+1)/2$. Para intercambiar los dos perfiles se usa además que $S_j(g)\ge-G/n$. No estoy intercambiando en este argumento un producto no ponderado con el sexto momento del mínimo.

Por ejemplo, en las franjas de exponentes
$$
 C=(0{,}3680,0{,}3682],\qquad A=(0{,}3682,0{,}3684],\qquad
 B=(0{,}3684,0{,}3686]
$$
resultan $a=0{,}3683$, $b=0{,}737$, $k=0{,}263$, $c=0{,}3682$, $\gamma=0{,}6313666\ldots$ y $6k-5c/2=0{,}6575$. Se puede tomar $g=D_C1_E$ para **cualquier** $E$ de hasta $n^{0{,}447}$ sitios. En efecto, por la misma cuenta de parejas sobre etiquetas,
$$
 \sum_{x\in E}D_C(x)\le R+\sqrt{2R}\,|E|=O(n^{0{,}6311}).
$$
También se pueden designar por cada primo hasta $n^{0{,}263}$ de sus incidencias. La estimación de (12) se extiende a estos dos casos aun cuando la cantidad de sitios sea mayor que la longitud autorizada de la lista. Las franjas tienen extremo inferior mayor que $1/e$ porque $\sum_{j=0}^{6}1/j!>1/0{,}368$.

### 3.3. Un sitio por primo y su frontera exacta

Supóngase que $g$ recoge a lo sumo $n^\delta$ sitios de cada clase $r\in C$, con peso a lo sumo uno por incidencia. Se cumple $G\le n^{c+\delta}$, pero en **cada fila** $A_g\le R/K_M\le n^h$ con independencia de $\delta$, pues $Mr>n$. Ya sin lista
$$
        \int_\varnothing A_g^4 B_g
        \le n^{4h+b-2+2c+2\delta}=n^{5b+6c-6+2\delta}.                \tag{13}
$$
Para $\delta<3-5b/2-3c$ esto tiende a cero. Hay margen en todas las franjas del §1 pues $b<3/4$, $c<3/8$. Se obtiene $\int_\varnothing J_g^6=o(1)$ por (8). En particular, si se ven al menos dos medias no centradas del foco que dominan cada una el mínimo positivo de las seis observaciones completas por un factor fijo, esa parte de la integral del mínimo a la sexta es $o(1)$. El argumento permite focos que comparten etiquetas de manera desigual.

Tómese ahora $\delta=0$, a lo sumo un foco elegido por etiqueta. Quito los $L=\lceil n^\beta\log(2n)\rceil$ sitios de mayor $g$ o todos los del soporte si hay menos. En el resto $g\le G/L$, así que la diagonal de (8) cuesta
$$
 \frac{\sum_M M^5}{n^6} \frac{G^6}{L^5}
       \ll \frac{n^{6h}}{L^5}=o(1).
$$
El centrado es despreciable y (13) da (12) con esta lista. En §5 pruebo que bajar el exponente $\beta$ es imposible en general, incluso permitiendo elegir los polinomios después de conocer las clases. Esta optimalidad se refiere a la eliminación de la parte de focos. El resto de una asignación arbitraria puede ser grande.

## 4. Una estimación independiente con el sitio fijado

Para cualquier $y\in I$, sean $C_y=\{r\in C:r\mid y-b_r\}$ y $s_y=\sum_{r\in C_y}1/r$. En la fila $z=y\bmod M$ se tiene
$$
 S_j(M,y)=\frac{D_C(y)}{K_M}\phi_j(y/n)-s_y\int_0^1\phi_j+E_j(M,y),
 \qquad
 \sup_{y\in I}\sum_M\frac1M\max_j |E_j(M,y)|^2
       \ll n^{-l}\log^4(2n).                                          \tag{14}
$$
En particular la segunda mayor de las seis partes positivas de $S_j(M,y)$ satisface esa misma cota cuadrática, incluso si todas las clases pasan por $y$. En un tramo dado, en el residuo de $y$, se debe conservar el término negativo de los primos ya usados en el foco.

**Prueba.** Separo los productos por $D\le M<2D$ en bloques por duplicación dentro de $[n^{2a},n^b]$ y pongo $K=n/D$. En los sitios $y+tM$, $0<|t|\le\lceil K\rceil$, solo pueden intervenir primos de $C\setminus C_y$. Para cada uno de ellos la condición de acierto es
$$
                       M\equiv (b_r-y)t^{-1}\pmod r.
$$
Los residuos obtenidos a partir de los $t$ son distintos para cada $r$, pues $2\lceil K\rceil<r$ eventualmente. Para un intervalo $J$ de tales índices de un solo signo, sea $F_{r,J}(M)$ la suma de estas indicadoras menos $|J|/r$. Se tiene
$$
 \sum_{D\le M<2D}\left|\sum_{r\in C\setminus C_y} F_{r,J}(M)\right|^2
       \ll (D+n^{2c}\log(2n))\,|J|.                                  \tag{15}
$$
En (15) se suman **todos los enteros** $M$ del bloque. Después se puede restringir a los productos por positividad de los cuadrados. En efecto, las frecuencias no nulas $m/r$ de los desarrollos aditivos son distintas y distan al menos $n^{-2c}$ en el círculo. La suma de los cuadrados de los coeficientes es a lo sumo $\sum_r|J|/r$ por Parseval en cada primo, pues se trata del centrado de una indicadora. Al expandir el cuadrado sobre $M$, la suma de módulos en cada fila de la matriz de productos escalares se acota por $O(D+n^{2c}\log(2n))$, ordenando por distancia, por la cota geométrica $1/(2\|\xi\|)$ para una diferencia no nula de frecuencias. Se aplica $2|uv|\le |u|^2+|v|^2$. Este uso elemental de la gran criba trata las clases en $M$ sin fijar por separado sus dos factores.

Para el máximo de los prefijos de índices, se rellenan con ceros hasta una potencia de dos. Cada prefijo se descompone en a lo sumo una pieza de la partición binaria por nivel. Cauchy y (15), sumando todas las piezas en cada nivel, cuestan $O((D+n^{2c}\log(2n))K\log^2(2n))$ por signo en la suma de los cuadrados. La variación en $t$ de $\phi_j((y+tM)/n)$ es acotada, de modo que se admite ese peso por sumación parcial. Se divide por $K_M^2\asymp K^2$ y se aplica $1/M\le1/D$. El resultado por bloque es $O((D+n^{2c}\log(2n))\log^2(2n)/n)$. La media del peso, omitiendo $t=0$, difiere de $\int\phi_j$ en $O(1/K_M)$. Restar $\mathbb E_z X_j(D_C)$ cuesta además el error $O(R/n)$ de §2. Sumando bloques y los seis tramos queda (14).

Para una lista de $J$ centros enteros, incluso adaptativa, la suma sobre sus residuos del cuadrado de la segunda mayor parte positiva queda acotada por $O(J n^{-l}\log^4(2n))$. El factor $J$ impide usar solo (14) con todo el presupuesto $n^{a+o(1)}$. Tampoco se puede cambiar en (14) el sitio $y$ de un producto a otro antes de sumar.

## 5. Una misma asignación aritmética para los ensayos de sensibilidad

### 5.1. Elección de las clases y control del resto

Fijo un entero $m=n^{\alpha+o(1)}$, donde $h<\alpha\le\beta$. Más adelante ajustaré también el factor de tamaño subpotencia. Tomo $m$ enteros $Y_i$ independientes y uniformes en $I$. Para cada primo $r\in C$ elijo, con independencia de todo lo anterior y de los demás primos, un índice uniforme $J_r\in\{1,\ldots,m\}$ y pongo
$$
 b_r=Y_{J_r}\bmod r,\qquad
 G_i=\#\{r:J_r=i\},\qquad
 g(x)=\sum_{i=1}^m G_i 1_{\{x=Y_i\}},\qquad U=D_C-g .
$$
En particular cada $I_r$ contiene **todos** los sitios de su clase en $I$. Las clases de $A,B$ pueden elegirse de cualquier forma para los ensayos sobre todos los residuos. Las estimaciones de probabilidad siguientes dan una existencia determinista para cada $n$ suficientemente grande.

Con probabilidad $1-o(1)$ se dan a la vez estas propiedades.

1. Los $Y_i$ son distintos, $G_i=(1+o(1))R/m$ uniformemente y cada tramo tiene al menos $\lambda m$ focos con $\phi_j(Y_i/n)\ge\lambda$, para cierta $\lambda>0$ fija. Se usa $m^2/n=o(1)$, Chebyshev y la unión de $m$ errores relativos de varianza $\le m/R$ con $m^2/R=o(1)$. Para cada tramo se usa un intervalo fijo en que el peso es positivo y acotado por abajo.
2. En cada fila hay a lo sumo dos $Y_i$. En efecto, por unión sobre ternas la probabilidad de fallo es $O(m^3\sum_M 1/M^2)=O(m^3 n^{-2a})=o(1)$.
3. El resto satisface
   $$
      \int_\varnothing\max_j |S_j(U)|^6=o(1),\qquad
      \max_{M,z,j}|S_j(U)|\le n^{-1/20}.                                \tag{16}
   $$

Demuestro la tercera propiedad. Las estimaciones con $o(1)$ en sucesos de probabilidad $1-o(1)$ pueden tomarse con tolerancias deterministas tendentes a cero, por ejemplo la raíz de la cota de la esperanza para variables no negativas de esperanza $o(1)$.

Para un solo entero uniforme $Y$ defino
$$
             U^Y(x)=1_{\{x\ne Y\}}\sum_{r\in C}1_{\{r\mid x-Y\}} .
$$
Se tiene $U^Y(x)\le2$ por el tamaño de tres primos. Fijada una fila y escrito $K=K_M$, resulta $X_j(U^Y)\le4$ y
$$
 \mathbf E_Y X_j(U^Y)=s_C\int_0^1\phi_j+O(1/K+R/n),\qquad
 \operatorname{Var}_Y X_j(U^Y)\ll 1/K+R^2/n\ll n^{-l}.                 \tag{17}
$$
Para la esperanza se cuentan las clases de $Y$ evitando el sitio mismo y se usa la suma de Riemann en la fila. Para la varianza, cada primo aporta una variable entre cero y $1/K$, así que las varianzas individuales suman $O(1/K)$. Para $r\ne r'$ y sitios $x,x'$ la probabilidad de las dos condiciones vale $1/(rr')+O(1/n)$ por el resto chino, aun suprimiendo $Y=x,x'$. El producto de las probabilidades separadas tiene la misma estimación. Al sumar sobre los sitios el divisor $K^2$ absorbe el número de parejas. Esto prueba (17) y vale igualmente para el peso $\phi_j^2$.

Para usar momentos superiores, si $Z_i$ son reales independientes centradas, $|Z_i|\le B$ y $\sum_i\mathbf E Z_i^2=V$, entonces para cada entero fijo $d\ge1$
$$
              \mathbf E|\textstyle\sum_i Z_i|^{2d}
                    \ll_d V^d+B^{2d-2}V.                               \tag{18}
$$
Al expandir desaparece cada término con un índice de multiplicidad uno. Para $t$ índices distintos queda a lo sumo $O_d(B^{2d-2t}V^t)$, dominado por los extremos $t=1,d$.

Condiciono ahora en todos los centros $Y_i$ y denoto por $\mathbf E_J$ la esperanza en las etiquetas $J_r$. Escribo
$$
 U_{r,j}=X_j\big(1_{\{x\ne Y_{J_r}\}}1_{\{r\mid x-Y_{J_r}\}}\big),\quad
 \bar U_j=\mathbf E_J X_j(U)=\frac1m\sum_i X_j(U^{Y_i}).
$$
Los $U_{r,j}$ para $j$ fijo son independientes en $r$, están entre cero y $1/K$ y su suma tiene esperanza $\le4$. Por (18) el momento de orden $2d$ de $X_j(U)-\bar U_j$ es $O_d(K^{-d})$. Para el promedio $\bar U_j$ se usa de nuevo (18), esta vez en los centros independientes con $B=4/m$ y $V\ll n^{-l}/m$ por (17). Por último $\mathbb E_z X_j(U)=s_C\int\phi_j+O(R/n)$ determinísticamente, al suprimirse solo un sitio por primo. Combinando,
$$
       \mathbf E |S_j(U)|^{2d}
         \ll_d K^{-d}+(n^{-l}/m)^d+n^{-l}m^{1-2d}+(R/n)^{2d}.          \tag{19}
$$
Para $d=3$ se puede multiplicar por $n^b$ y el resultado sigue siendo $o(1)$, pues $3k,3l>3/4>b$ y $l+5\alpha>1/4+5/10=3/4$. Para $d=20$, admitir el umbral $n^{-1/20}$ cuesta un factor $n^2$ en Markov y hay a lo sumo $6n^{2b}$ observaciones. Es suficiente porque $20k,20l>5$ y $l+39\alpha>4$. Se prueba (16).

### 5.2. Coste de las listas óptimas para la parte de focos

La escala precisa es
$$
         L_*=\left(\frac{R^6}{n^6}\sum_{M\in\mathcal M}M^5\right)^{1/5}
             = n^{\beta+o(1)}.                                         \tag{20}
$$
El exponente se obtiene con §2.1 aplicado a los extremos superiores, y la cota superior es inmediata. En toda realización que cumpla 1 y 2, para cualquier selector $j(M)$ que no cambie entre residuos del mismo producto y toda lista de tamaño $o(m)$,
$$
             \int_{\mathcal F}|S_{j(M)}(g)|^6
                     \asymp (L_*/m)^5.                                  \tag{21}
$$
En efecto, cada producto tiene al menos $\lambda m/2$ residuos de focos en el tramo indicado con peso $\ge\lambda$. Un polinomio primitivo de grado a lo sumo $d_0$ quita como máximo $d_0^2$ residuos por producto, por la cota de raíces sobre los cuerpos primos, válida aun si el grado desciende. Quedan $\gg m$ residuos con $X_{j(M)}(g)\gg R/(mK_M)$. El centrado $\le R/n$ es despreciable frente a ellos ya que $m/M=o(1)$. La cota superior se obtiene por los a lo sumo $m$ residuos con algún foco y sus a lo sumo dos focos de peso $O(R/m)$ cada uno. La contribución del centrado en todos los residuos, en comparación con $m M^{-1}(R/(mK_M))^6$ por producto, tiene cociente a lo sumo $(m/M)^5$. Se obtiene (21) con constantes independientes de la lista, aun permitiendo hasta $\lambda m/(4d_0^2)$ condiciones. La altura no interviene en esta cota.

Las mismas estimaciones superior e inferior valen para $D_C$ si $m=O(L_*)$ por (16), (21) y la desigualdad triangular. Por (5) valen también para la suma de etiquetas distintas (2) de B-262 con este selector. Para $h<\alpha<\beta$ el crecimiento es $n^{6h-5\alpha+o(1)}$. Para $\alpha=\beta$ se puede tomar, por ejemplo, $m=\lfloor L_*/\log(2n)\rfloor$, que todavía fuerza divergencia. En cambio, la lista de los $m$ polinomios $X-Y_i$ quita todas las contribuciones de los focos salvo el centrado. Tras ella (15) y (2) de B-262 son $o(1)$ para el perfil **entero**, para todo selector, por (16) y (5).

Para la familia de perfiles parciales con un foco por primo, §3.3 con cualquier $L\ge1$ da una cota $O((L_*/L)^5)+o(1)$ del momento tras $L$ condiciones. Para precisar la optimalidad, fíjese un tope de grado $d_0\ge1$ y permítanse al menos todas las lineales de centros en $I$.

* Si $L=o(L_*)$, tomo $m=\lceil\max(L_*/\log(2n),\sqrt{L L_*})\rceil$. Así $L=o(m)$, $m=o(L_*)$ y $m=n^{\beta+o(1)}$. Se fuerza divergencia para toda lista de hasta $L$ condiciones.
* Si $L=O(L_*)$, elijo $m=\lceil C_1 L_*\rceil$ con $C_1$ fijo tan grande que $L\le\lambda m/(4d_0^2)$. Resulta una cota inferior positiva independiente de $n$ para toda lista de hasta $L$ condiciones.

Aplicando también a subsucesiones, la escala necesaria y suficiente para una cota uniforme $O(1)$ de este momento parcial es $L\gg L_*$. Para una cota uniforme $o(1)$ es $L/L_*\to\infty$. Las dos obstrucciones inferiores valen también para clases completas por (16). La suficiencia para todas las clases completas queda sin demostrar. El presupuesto de B-262 supera ampliamente $L_*$.

### 5.3. La prueba simultánea y el coste real en pérdida

En toda realización de 1–3,
$$
       \max_{M,z,j}|S_j|\ll n^{h-\alpha+o(1)}+n^{-1/20}=o(1).
$$
En cualquier fila hay al menos cuatro tramos sin foco, en los que $|S_j|\le |S_j(U)|+R/n$. Para una fila con algún foco, (6) acota $|1_{Q_M} T_\times|$ por $O(n^{-1/5})$. Su integral sobre tales filas es $O(m n^{-1/5}\sum_M 1/M)=o(1)$. En las demás filas basta dominar el producto por $(\max_j |S_j(U)|+R/n)^6$ y aplicar (16). En suma,
$$
                 \int_\varnothing 1_{Q_M}|T_\times|=o(1)                \tag{22}
$$
ya con lista vacía. Esto se aplica a la suma con sus signos, después de la identidad de permutaciones de §2.2. No se ha sumado el módulo de cada sextupla por separado. También hay un selector dependiente de $(M,z)$ para el que (2) de B-262 es $o(1)$ sin lista, tomando siempre un tramo sin foco y usando (5) y (16). Esta dependencia en $z$ cambia efectivamente la prueba de (21).

Para la pérdida, escribo $s_*=\log(v_C/u_C)>0$. Se cumple con probabilidad $1-o(1)$
$$
                      w_C=s_*-1+e^{-s_*}+o(1).                          \tag{23}
$$
Ahora se condiciona en las etiquetas $J_r$ equilibradas según 1, dejando libres los $Y_i$. En un grupo $i$ pongo $s_i=\sum_{r:J_r=i}1/r$. Se tiene $\max s_i\le(\max G_i)n^{-u_C}=o(1)$ y $\sum_i G_i^2/n=o(1)$. Para $x$ fijo, la probabilidad de algún acierto del grupo es $s_i+O(s_i^2+G_i^2/n)$ por las dos primeras desigualdades de inclusión y exclusión y el resto chino. Los grupos son independientes. Por $\sum s_i=s_C\to s_*$ y $\sum s_i^2=o(1)$, la proporción esperada de sitios sin acierto tiende a $e^{-s_*}$. Al modificar solo $Y_i$ la proporción cambia en a lo sumo $2(s_i+G_i/n)$. Las diferencias sucesivas de las esperanzas condicionadas al revelar $Y_1,\ldots,Y_m$ están acotadas por esas cantidades y son ortogonales, pues cada una tiene media condicional previa cero. Su suma tiene varianza $o(1)$. Se concluye por Chebyshev y por $w_C=s_C+O(R/n)-1+n^{-1}|\{D_C=0\}|$. El límite es positivo porque $e^{-x}>1-x$ para $x>0$. En particular estas asignaciones quedan fuera de la hipótesis $w\to0$, aun eligiendo después las clases de $A,B$.

## 6. El orden de fluctuación que sobrevive a toda la lista

Defino $P=(\min_{1\le j\le6} S_j)_+$, $q_*=2b/k$. Como $b>2/e>5/7$ y $b<3/4$, se tiene $5<q_*<6$. Pruebo que se puede mantener todo lo anterior a la vez que
$$
          \int_{\mathcal F}1_{Q_M} P^q
                \gg n^{b-kq/2+o(1)}\longrightarrow\infty
                 \qquad(0<q<q_*)                                      \tag{24}
$$
para **toda lista admisible**, incluso de tamaño $n^{a+o(1)}$. Para $\alpha=\beta$ se obtiene además
$$
                  \int_\varnothing P^{q_*}=o(1),                       \tag{25}
$$
luego también para órdenes superiores por la cota uniforme del §5.3. La misma asignación sirve para los distintos órdenes. El umbral de $Q_M$ en (24) es $K_M^{-1/2}$ y la afirmación deja de valer en este ejemplo con cualquier umbral fijo positivo.

### 6.1. Uso de la variación de las etiquetas en una fila dada

Sea $\mathcal M_*$ el conjunto de productos con cada primo en los últimos $1/\sqrt{\log n}$ de su intervalo de exponentes. Por §2.1, $|\mathcal M_*|=n^{b+o(1)}$ y $K=K_M=n^{k+o(1)}$ uniformemente allí. Se fija un producto de ese conjunto y un residuo cualquiera. Se toman al azar primero los centros sin condicionar todavía en ninguno de los sucesos del §5.

Con probabilidad $1-o(1)$ en los centros, la fila no tiene ningún $Y_i$ porque $m/M=o(1)$. Además,
$$
 \sqrt K\,|\bar U_j-s_C\textstyle\int\phi_j|=o(1),\qquad
 K\sum_r\mathbf E_J U_{r,j}^2=s_*\textstyle\int\phi_j^2+o(1).           \tag{26}
$$
En la primera afirmación se usa (17), $\sqrt K R/n=o(1)$ y $K n^{-l}/m=o(1)$, pues $1-2a-l-\alpha<0$. En la segunda, $K U_{r,j}^2$ es la misma observación con peso $\phi_j^2$ por la unicidad del sitio de acierto. Se aplica (17) para ese nuevo peso.

Sean $\mu_{r,j}=\mathbf E_J U_{r,j}$. Se tiene también, con probabilidad $1-o(1)$,
$$
                        K\sum_r\mu_{r,j}^2=o(1).                        \tag{27}
$$
En efecto $\mu_{r,j}$ es promedio de $m$ observaciones independientes en los centros, de esperanza $O(1/r)$, entre cero y $1/K$. Por tanto $\mathbf E_Y\mu_{r,j}^2\ll 1/r^2+1/(mKr)$. Se suma y se usa Markov con $K n^{-u_C}+1/m=o(1)$. Todos los errores probabilísticos y tolerancias en (26) y (27) se eligen uniformes en la fila fijada. No se ha hecho una unión sobre las filas.

En una lista de centros con estas propiedades para la fila dada, sea $Z_r$ el vector de seis coordenadas $\sqrt K(U_{r,j}-\mu_{r,j})$. Son vectores independientes centrados respecto a $J$. Se cumple $|(Z_r)_j|\le1/\sqrt K$. La matriz de covarianza de su suma satisface
$$
 \Sigma=\sum_r\mathbf E_J Z_r Z_r^{\mathsf T}
            =\operatorname{diag}(d_1,\ldots,d_6)+o(1),\qquad
 d_j=s_*\int_0^1\phi_j^2>0.                                            \tag{28}
$$
Esto sigue de (26), (27) y Cauchy, ya que $U_{r,j}U_{r,j'}=0$ para tramos distintos. El producto de las medias en la covarianza tiene signo negativo y requiere (27).

### 6.2. Una inclinación acotada en segundo momento

Escribo $\mathbf 1$ para el vector de unos. Con $A_0>0$ fijo, cambio la probabilidad condicional de las etiquetas multiplicando por
$$
 L=\prod_r L_r,\qquad L_r=1+A_0\mathbf 1^{\mathsf T}Z_r .
$$
Para $n$ grande, $0<L_r\le2$, $\mathbf E_J L_r=1$, y
$$
                 \mathbf E_J L^2\le
                 \exp(A_0^2\mathbf 1^{\mathsf T}\Sigma\mathbf 1)
                 \ll_{A_0}1 .
$$
Bajo la nueva ley se conserva la independencia entre los primos. La media del vector $\sum_r Z_r$ es $A_0\Sigma\mathbf 1$ por expansión de cada $L_r$. La varianza de su coordenada $j$ es a lo sumo $2\Sigma_{jj}$ por $L_r\le2$. Por (28) se puede elegir $A_0$ fijo tal que, para $n$ grande, con probabilidad inclinada al menos $1/2$ las seis coordenadas estén entre $2$ y una constante fija $C_2$. En detalle, se elige $A_0$ tal que $A_0 d_j/4\ge2$ y $\sum_j 64/(A_0^2 d_j)<1/2$. Basta aplicar Chebyshev con desviación $A_0d_j/4$ para cada coordenada, usando media entre $A_0d_j/2$ y $2A_0d_j$ y varianza $\le4d_j$.

En la fila considerada no hay centro, luego $X_j(D_C)=X_j(U)$. Por (26) y la fórmula determinista para $\mathbb E_z X_j(D_C)$, el vector $\sqrt K(S_1,\ldots,S_6)$ difiere de $\sum_r Z_r$ en $o(1)$ uniformemente en $J$. Para el suceso
$$
       \mathcal E(M,z)=\{1\le \sqrt K S_j\le C_2+1,\ 1\le j\le6\}
$$
Cauchy da $\mathbf P_J(\mathcal E)\ge(\mathbf E_J L1_{\mathcal E})^2/\mathbf E_J L^2\gg1$ en la ley condicional original. El límite inferior positivo es uniforme en todos los centros que satisfacen las tolerancias para esta fila. Por tanto también lo es al promediar en centros.

### 6.3. Elección de una única asignación y retirada posterior

La esperanza de $|\mathcal M_*|^{-1}\sum_{M\in\mathcal M_*}\mathbb E_z 1_{\mathcal E(M,z)}$ está acotada por abajo por una constante positiva. La variable está entre cero y uno. Imponer 1–3 y (23) del §5 pierde $o(1)$ de esa esperanza. Queda una asignación con todas estas propiedades y con una proporción media $\gg1$ del suceso. Para cualquier lista admisible, la proporción que se elimina en cada producto es a lo sumo $d_0^2 n^{a+o(1)}/M\le n^{-a+o(1)}=o(1)$. Las observaciones restantes del suceso pertenecen a $Q_M$ y tienen $P\ge K^{-1/2}$. Se prueba (24) con la misma asignación para todos los $q$ indicados.

Finalmente supóngase $\alpha=\beta$. Se tiene $l+5\beta>1/4+6/10>3(1-2a)$ y $l+\beta>1-2a$. Por (19) con $d=3$, en cada fila de **todos** los productos, $\mathbf E|S_j(U)|^6\ll K_M^{-3}$. Por la propiedad 2 del §5.1 siempre queda algún tramo sin foco, luego $P\le\max_j |S_j(U)|$ cuando se cumple 2. Por la desigualdad entre momentos,
$$
 \mathbf E\int_\varnothing \max_j|S_j(U)|^{q_*}
    \ll \sum_M K_M^{-q_*/2}
    \ll n^{b-kq_*/2}/(\log n)^2=o(1).
$$
Aquí se usa la cota superior para $\pi$ del §2.1. Por Markov se puede añadir (25) a la selección anterior con otra pérdida $o(1)$ en la esperanza. Esto precisa la frontera de este ejemplo. La divergencia de un quinto momento con umbral de fluctuación proviene de la variación ordinaria de las etiquetas y sobrevive a cualquier lista, aunque (22) sea pequeño.

## 7. Primer fallo, alcance y ensayo siguiente

El primer intento suponía que, reduciendo el número de focos relevantes por debajo de $n^{\beta+o(1)}$, se podría pasar sin pérdida del momento ordinario de una misma prueba por producto a seis pruebas simultáneas. (21) frente a (22) lo refuta ya en clases auténticas. Para $\alpha=\beta$ y $m=\lfloor L_*/\log(2n)\rfloor$ no hay una sola observación macroscópica. Con todo, tras una lista de $o(m)$ condiciones, la primera suma crece al menos como $\log^5(2n)$ y la segunda tiende a cero. La retirada óptima de tamaño completo sí elimina el primer efecto. Por otra parte (24) muestra que bajar a orden cinco con el umbral original falla incluso con toda la lista. Ambas refutaciones son para perfiles de $C$ sin hipótesis de pérdida pequeña.

Para $w\to0$, los focos de §3 no pueden sostener por sí solos (4). Tras la lista de (11), sus filas con $A_g>1$ tienen masa $o(1)$ por (11), aun incluyendo cualquier elección de una fila por producto. Por (2) y (4), para masa $\gg1$ de productos sigue siendo necesario que el resto $D_C-g$ tenga las seis medias centradas $\gg (w+\rho)^{-1}$. No hay restricción de velocidad en este paso. El obstáculo para iterar es cuantitativo. El coste en (10) lleva una sexta potencia de la masa y el perfil entero tiene masa del orden de $n$. El exponente $\gamma$ de §3 es estrictamente menor que uno. Tampoco se pueden trasladar a un perfil determinista arbitrario la independencia de (18) ni la elección por promedio de §6.3. No se obtiene aquí una cota general tras la mejor lista completa, un contraejemplo a esa cota o una mejora de $1/e$.

**Ensayo siguiente.** Dividir $C$ en bloques $C_i$ con $\sum_i|C_i|^6\le n^{6k}$, conservar dentro de cada bloque las diferencias de clases e introducir un traslado entero común $\xi_i$ en las clases del bloque. Primero, con $\xi_i$ independientes y uniformes en $I$, separar en el sexto momento las particiones en bloques repetidos de tamaños $6$, $4+2$, $3+3$ y $2+2+2$ después de centrar en los traslados. Probar la cota constante usando (17) con desplazamientos en los restos chinos para las parejas y la fórmula de frecuencias de B-262 solo dentro de un bloque. Después contrastar la contribución $3+3$ al identificar dos traslados frente a mantenerlos independientes, conservando el término de la máscara en (14) de B-262. Es una prueba de correlación específica. La estimación promediada por sí sola no excluiría una asignación excepcional.

## 8. Procedencia y reproducción

Rama `r20/agrupacion_filas`, base de reserva `b22b60f9a6faac6d20b920e56c2117433c4a0cc2` y copia `2491ae8e94a5d2247bdf81b987310de0498b668b`. Versiones de estado, prioridad y catálogo 87/13/154. Reserva de productor `3a9996c42954fd2f14473e380dc4fab015639e3291d3386907eae78b732acf48`. La ficha, la reserva y las ocho fuentes coincidían también al cotejarlas con la revisión local `a5809bcf0019927fe53bcae1cbfb79dbc21b004d` de `main`, versiones 89/13/163. La revisión de B-262 usada aquí es el informe de autor. Se reconstruyeron sus premisas pertinentes en §2, sin presuponer la promoción de sus conclusiones.

SHA-256 de las fuentes de la ficha, seguidas de los dos informes auxiliares usados para las pruebas de §2 y del control de autor de este paquete.

```text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194 docs/research/bottleneck-brief.md
02d22488d9f26df6fe6e29a51b40106163c379c8d85ffa7497eb2e62d65c3f7c research/packets/momento_filas/informe.md
696a9f7fadb572c48666e3fb7b68c1e1d268077af405ba0b36cf824bfbe962b4 research/packets/incidencias_altas/alcance.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f research/packets/copias_filas/alcance.md
8742b75dcc81c0baac139d4f0c64dfa6f72a4293d26de47202aa000bfb10c32d research/reviews/lectura_superior/informe.md
d3d23c24f6b47c04d9f27c1900d39cb386002404f91c4ca70c4b940c583ca57d research/packets/espectro_farey/alcance.md
5a172873b0d3a2c77c879d2857e23fdc808b3b1a85cf3c555c2f4c9b9b5a333d research/packets/choque_entre_bandas/alcance.md
9936a9fb5c726392609408aa0926c52302cdbe29465c2969ce46f992fb815800 research/packets/paseo_doble/informe.md
488fca6078fef993845ff0f48a8002e24722447130463dc2123f89d3205c92b2 research/packets/espectro_farey/informe.md
76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59 research/packets/choque_entre_bandas/informe.md
db8225a4afe55b4446fd2a0d938e9a6025cbaad21288ed0e7b7d3b00f7e0060b research/packets/agrupacion_filas/verificar.py
```

Comandos desde la raíz de la copia con Python 3.12.14.

```sh
d=research/packets/agrupacion_filas
python3 "$d/verificar.py"
python3 -O "$d/verificar.py"
python3 "$d/verificar.py" --self-test
python3 -O "$d/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$d" --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
git diff --no-index --check /dev/null "$d/informe.md"
git diff --no-index --check /dev/null "$d/verificar.py"
```

Con y sin optimización se obtuvieron salidas idénticas byte por byte, sin mensajes por el canal de errores. En una ejecución de los cuatro modos, cada uno tardó menos de 0,2 segundos con un máximo registrado inferior a 16 MiB. El positivo devolvió 0 y la mutación 10.

```text
CONTROL_OK B-264 (34, 16, 130, 1, 5, 2) (84, 336, 8) (880, 4) (4096, 7316, 18232) 18 2187 3 12500/531441 20332
VIOLATION: media inclinada, tramo 1 predicha 5/9 real 4/9
```

El control reconstruye las parejas de sitios tanto por diferencias como por filas, incluida una con los seis tramos ocupados. De 130 filas ocupadas, cinco superan el umbral elegido y dos centros las recortan. Se comprueban 336 congruencias en sitios fijados, la energía modular y 880 máscaras de tres polinomios. Para un centro se recorren sus 4096 posiciones y se compara con el recuento por resto chino excluyendo los propios focos. Se prueban 18 disposiciones de exponentes. En otra fila se enumeran las 2187 elecciones de etiquetas de siete primos entre tres centros. Tres de ellas llegan a los seis tramos. Se verifican el sexto momento por convolución, la masa, el segundo momento y la media vectorial de la ley inclinada y el paso por Cauchy. La mutación suprime la covarianza negativa entre tramos diferentes, detectada ya en la primera coordenada.

Como antecedentes se ejecutaron con `python3` los `verificar.py` de `momento_filas`, `incidencias_altas` y `copias_filas`, los tres con `CONTROL_OK`. El `--self-test` de `momento_filas` detectó el término retirado de su (14) con salida 10. El filtro del paquete propio pasó con cero errores y cero avisos. El control público de la copia pasó con 2475 archivos, 482 módulos, 259 lemas y objetivos, 122 investigaciones y 7 reservas. La comprobación de blancos no dio diagnósticos, incluidos ambos archivos nuevos por separado. Los controles finitos no certifican los límites ni sustituyen la revisión matemática independiente. No se generó recibo.
