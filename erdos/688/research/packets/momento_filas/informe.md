# B-262 · Seis tramos de una fila y la exclusión de centros algebraicos

Orquestador, 27 de diciembre de 2026 UTC. Base de reserva 03e256c715aa6c933da9d0137fe8d6a491c4e968, copia 95beec41a166dab31e5bbf399a4e071b6899b922 de la rama r20/momento_filas, versiones 85/13/151. Prueba escrita de autor.

## 1. Objetivo y resultados

Fijemos tres bandas **disjuntas** de primos $A,B,C$ de la forma $n^{u_E}<p\le n^{v_E}$, $E=A,B,C$, con
$$
 1/e<u:=\min_E u_E,\qquad v:=\max_E v_E<3/8,\qquad u_E<v_E.
$$
No importa el orden. Por ejemplo se pueden cortar en tres partes iguales los exponentes de $0{,}368$ a $0{,}374$. Sea $\mathcal R=A\cup B\cup C$ y tomemos una clase $b_p$ por primo de $\mathcal R$. En $I=\{1,\ldots,n\}$ usamos la media $\mathbb E$, los indicadores $I_p(x)=1_{p\mid x-b_p}$, los grados $D_E=\sum_{p\in E}I_p$ y las masas $s_E=\sum_{p\in E}1/p$. Se omite el subíndice para $\mathcal R$. Ponemos
$$
 w=\mathbb E(D-1)_+,\qquad \rho=n^{2v-1}+n^{-u}.
$$
Una pérdida $w\to0$ a lo largo de alguna sucesión es necesaria para que existan coberturas con cortes tendiendo a $1/e$. Sobre tal sucesión se prueban tres exigencias simultáneas. Todas las constantes implícitas pueden depender de los extremos de las bandas y de las funciones fijas de prueba.

**Primera exigencia.** Escribo $\mathcal M=\{pq:p\in A,\ q\in B\}$, $z_M\bmod M$ para el residuo de las dos clases elegidas y $K_M=n/M$. Doy a $M$ probabilidad $1/(M s_A s_B)$. Para toda lista de hasta $n^{(u_A+u_B)/2+o(1)}$ polinomios enteros primitivos irreducibles distintos salvo signo, de grado positivo acotado y altura $n^{O(1)}$, se tiene
$$
 \boxed{\quad\Pr_M\big\{M\mid f(z_M)\text{ para algún }f\text{ de la lista}\big\}=o(1).\quad}    \tag{1}
$$
La lista puede depender de **todas** las clases. El término $o(1)$ en el exponente debe ser uniforme y el grado y el exponente de altura se acotan de antemano. Esto incluye centros enteros y racionales de altura polinómica, así como condiciones sobre raíces de polinomios no lineales. En particular, al usar todos los centros enteros en que $D_C\ge2\sqrt{|C|}$, casi toda fila auténtica evita esos centros **en toda su longitud**.

**Segunda exigencia.** Fijemos seis funciones reales $\phi_j\in C_c^\infty(0,1)$, $0\le\phi_j\le1$, de integrales positivas, con soportes en seis intervalos disjuntos. Para $z\bmod M$ y $r\in C$ definimos
$$
 X_{r,j}(M,z)=\frac{1}{K_M}
 \sum_{\substack{x\in I\\x\equiv z\bmod M}}\phi_j(x/n)I_r(x),\qquad
 Y_{r,j}=X_{r,j}-\mathbb E_z X_{r,j},\qquad S_j=\sum_{r\in C}Y_{r,j}.
$$
Aquí $\mathbb E_z$ es la media **uniforme** entre los $M$ residuos, manteniendo $M$ fijo. A partir de esta línea solo hacen falta las clases de $C$ para calcular los $X,Y,S$ en todos los residuos.

Llamo $\mathcal B_M=\{z:M\mid f(z)\text{ para algún }f\text{ de la lista}\}$. Para todo selector $j(M,z)\in\{1,\ldots,6\}$, se tiene
$$
 \boxed{\quad
 \sum_{M\in\mathcal M}\mathbb E_z 1_{z\notin\mathcal B_M}
   \sum_{\substack{r_1,\ldots,r_6\in C\\\text{distintos}}}
      \prod_{i=1}^{6}Y_{r_i,j(M,z)}(M,z)
   \ \gg (w+\rho)^{-6}.
 \quad}                                                               \tag{2}
$$
Los seis primos son distintos, con orden. Se puede seleccionar para cada residuo el tramo que más perjudique al sumatorio. Los términos de (2) tienen signo. La cota es de primer orden en el sentido de que **una cota superior constante**, aun sin calcular su valor, bastaría para romper el límite $1/e$. La suma en $M$ no se normaliza de nuevo.

**Tercera exigencia.** Se puede usar una observación en **cada uno de los seis intervalos diferentes**. Con
$$
 Q_M=\{z\notin\mathcal B_M:\ S_j(M,z)\ge K_M^{-1/2}\ \text{para cada }j\}
$$
se cumple
$$
 \boxed{\quad
 \sum_{M\in\mathcal M}\mathbb E_z 1_{z\in Q_M}
   \sum_{\substack{r_1,\ldots,r_6\in C\\\text{distintos}}}
      \prod_{j=1}^{6}Y_{r_j,j}(M,z)
    \ \gg (w+\rho)^{-6}.
 \quad}                                                               \tag{3}
$$
El umbral de $Q_M$ tiende a cero. La suma admite además un recorte parcial dependiente de todos los $S_j$ que se detalla en §5. En §6 se escriben ambos sumatorios como sumas de frecuencias cortas de los primos de $C$ y una congruencia sobre $M$. En §7 se refuta el intento de acotar sin más el sexto momento ordinario y se dan las limitaciones de pasar a valores absolutos.

**Alcance.** (1)–(3) son consecuencias necesarias. El coste que se querría excluir puede crecer arbitrariamente despacio. En el ensayo inicial buscaba eliminar todas las repeticiones de etiqueta y todos los centros simultáneamente. En (2) las repeticiones se retiran por una desigualdad puntual con resto sumable porque $K_M^3$ domina al número de módulos. En (3) se usa que un primo de $C$ no puede aportar a dos de los intervalos en la misma fila. El siguiente paso es el signo de las contribuciones de seis primos distintos.

## 2. Cómo excluir muchas explicaciones de los residuos a la vez

### 2.1. Una condición polinómica

Supongamos que los grados de los polinomios están acotados por $d$ y los módulos de sus coeficientes por $n^L$, con $d,L$ fijos positivos. Para cada $f$ y $E\subseteq\mathcal R$ definimos
$$
 E_f=\{p\in E:p\mid f(b_p)\},\qquad \Phi_E(f)=\sum_{p\in E_f}\frac1p.
$$
Los primos de $\mathcal R_f$ que aciertan en $x$ dividen $f(x)$. Si $f(x)\ne0$, su número es $O_{d,L,u}(1)$ pues $|f(x)|\le(d+1)n^{L+d}$ y cada primo excede $n^u$. Los ceros enteros de $f$ son a lo sumo $d$. Fuera de ellos, si el grado de las clases alineadas es $k$, entonces $k(k-1)\ll(D(x)-1)_+$. En los ceros de $f$ se usa $D^2\le n^{2v}$. Por el teorema chino de los restos para las parejas,
$$
 \Phi_E(f)^2-\sum_{p\in E_f}p^{-2}
 =\mathbb E D_{E_f}(D_{E_f}-1)+O(n^{2v-1})
 \ll w+n^{2v-1}.
$$
El término de cuadrados de recíprocos es $O(n^{-u})$ por la serie de los enteros. En particular
$$
 \max_f\Phi_E(f)\ll\sqrt{w+\rho}.                                      \tag{4}
$$
Esto incluye el caso de masas tan pequeñas que la diagonal domina. No se suprime con un error relativo.

### 2.2. Parejas de condiciones distintas

Dos polinomios $f,g$ de la lista tienen resultante entera no nula. En efecto son coprimos en $\mathbb Q[X]$ al ser primitivos irreducibles y diferentes salvo signo. La aplicación $(U,V)\mapsto Uf+Vg$ con $\deg U<\deg g$, $\deg V<\deg f$ tiene núcleo cero por coprimalidad, y la matriz cuadrada de sus coeficientes es de tamaño a lo sumo $2d$. Su determinante tiene módulo a lo sumo $(2d)!\,n^{2dL}$. Si $p\mid f(b_p),g(b_p)$, la evaluación en $b_p$ sobre $\mathbb F_p$ anula toda la imagen y es una forma lineal no nula en el espacio de salida. Luego $p$ divide el determinante, incluso con descenso de grado módulo $p$. Así cualquier par de condiciones distintas comparte a lo sumo $C_0=C_0(d,L,u)$ primos.

Sea $\mathcal F'$ cualquier sublista de longitud $k$ y $m_p$ el número de sus condiciones que cumple $p\in E$. Poniendo $B_E=\sum_{p\in E}p^{-2}$ y $\tau_E=\sqrt{C_0B_E}$ se obtiene
$$
 \sum_{p\in E}(m_p-1)_+^2\le\sum_{p\in E} m_p(m_p-1)\le C_0 k(k-1),\qquad
 \sum_{f\in\mathcal F'}\Phi_E(f)\le s_E+k\tau_E .
$$
En la segunda desigualdad se usa Cauchy para los usos adicionales. Tomando precisamente las condiciones con $\Phi_E(f)>\tau_E$,
$$
 \sum_{f\in\mathcal F}(\Phi_E(f)-\tau_E)_+\le s_E .                    \tag{5}
$$
La idea de separar las masas por un umbral cuadrático proviene del §6 de la lectura de B-238 (`research/reviews/lectura_superior/informe.md`, revisión `95ebb1d2ab9050b8185caf8021ddb4c914373361`, incorporada después de la reserva), que estudia centros enteros y una sola familia. Aquí se reconstruye el argumento para dos franjas y se sustituye el conteo de raíces comunes por el de divisores de la resultante.

### 2.3. El tamaño admisible de la lista

Si $M=pq$ cumple la condición de $f$, entonces $p\in A_f$ y $q\in B_f$. Sumando y aplicando (5) primero en $A$ y después en $B$,
$$
 \sum_{M:z_M\in\mathcal B_M}\frac1M
 \le\sum_{f\in\mathcal F}\Phi_A(f)\Phi_B(f)
 \le s_A\max_f\Phi_B(f)+\tau_A s_B+|\mathcal F|\tau_A\tau_B .           \tag{6}
$$
La lista vacía se trata directamente. Las masas de las bandas fijas tienden a $\log(v_E/u_E)>0$ por las sumas elementales de recíprocos de primos, por ejemplo [B-259, §2](../espectro_farey/informe.md). Para evitar toda dependencia de tasas en el exponente de $|\mathcal F|$, retiramos de $A,B$ sus franjas iniciales de anchura fija $\epsilon>0$ en exponentes. El coste en la suma de la izquierda de (6) es a lo sumo $O(\epsilon)+o(1)$ ya antes de imponer las condiciones. En el resto, $\tau_E=O(n^{-(u_E+\epsilon)/2})$. Por (4) y (6) la masa restante tiende a cero. Se envía $\epsilon$ a cero al final, lo que prueba (1).

Para el ejemplo final de (1), sean $h$ los sitios $x$ con $D_C(x)\ge2\sqrt{|C|}$ y $R$ el total de incidencias de $C$ allí. Dos enteros distintos de $I$ comparten a lo sumo dos primos, pues el producto de tres excede $n$. Contando las parejas de sitios por primo y usando Cauchy,
$$
 R^2/|C|-R\le2h(h-1)\le R^2/(2|C|).
$$
Para $n$ grande, $|C|>0$, así $R\le2|C|$ y $h\le\sqrt{|C|}$. Se usan las condiciones $f(X)=X-x$ correspondientes a esos $h$ sitios. Como $v_C/2<(u_A+u_B)/2$, se pueden añadir a la lista sin cambiar (1). Si una fila pasa por alguno de ellos, su residuo es una raíz de la condición correspondiente.

## 3. Qué tamaño tiene que alcanzar cada una de las seis observaciones

Sea $H=\{D\ge2\}$, $\theta=s_C/s$ y $a_p=1_{p\in C}-\theta$. La siguiente cuenta de segundo momento utiliza la cancelación de [B-196](../choque_entre_bandas/alcance.md). Por la estimación de clases simples y dobles, $\mathbb E(\sum_p a_p I_p)^2=\sum_p a_p^2/p+O(\rho)$, pues la suma de $a_p/p$ es cero. Fuera de $H$ el cuadrado es la diagonal. De esta se retira a lo sumo $2w$ al restringirla al complemento de $H$, ya que $D1_H\le2(D-1)_+$. Así
$$
 \mathbb E1_H(D_C-\theta D)^2\ll w+\rho.
$$
Para $D_C\ge\theta D/2$ se tiene $D^2/(1+D_C)\le2D/\theta$. En el resto, $D^2/(1+D_C)\le4(D_C-\theta D)^2/\theta^2$. Como $\theta$ está separada de cero y $D_A D_B$ se anula fuera de $H$, se concluye
$$
 \sum_{M\in\mathcal M}\frac1M
  \frac1{K_M}\sum_{\substack{x\in I\\x\equiv z_M\bmod M}}\frac1{1+D_C(x)}
    =\mathbb E\frac{D_A D_B}{1+D_C}\ll w+\rho .                         \tag{7}
$$
Este es el lugar donde se usan las fases auténticas de $A,B$. La condición de una clase es imprescindible en esta cuenta.

Sea $m=\min_j\int\phi_j>0$. En toda fila, por suma de Riemann con paso $1/K_M$, se cumple $K_M^{-1}\sum_{x\equiv z}\phi_j(x/n)\ge m/2$ para $n$ grande. El error es a lo sumo $O(1/K_M)$ por la variación de cada función, uniformemente en el desplazamiento de la malla. Por (7) y Markov, en una familia de módulos de probabilidad al menos $3/4$ la media normalizada en esa fórmula es a lo sumo $C_1(w+\rho)$, con $C_1$ fijo. Por Cauchy, en cada una de sus filas auténticas y **en todos los tramos** se cumple
$$
 \frac{m^2}{4}\le
 \left(\frac1{K_M}\sum_{x\equiv z_M}\phi_j(x/n)(1+D_C(x))\right)
 \left(\frac1{K_M}\sum_{x\equiv z_M}\frac1{1+D_C(x)}\right).
$$
En estas sumas se mantiene $x\in I$. Como $\mathbb E_z X_{r,j}\le 1/r+1/n$ y $\sum_{r\in C}1/r=O(1)$, la primera expresión entre paréntesis difiere de $S_j(M,z_M)$ en $O(1)$. Por tanto, en la sucesión supuesta y para $n$ grande hay una familia $\mathcal M_0$ de probabilidad al menos $1/2$ tal que
$$
  z_M\notin\mathcal B_M,\qquad
  \min_{1\le j\le6} S_j(M,z_M)\ge c_0/(w+\rho)
                 \quad(M\in\mathcal M_0),                                \tag{8}
$$
donde $c_0>0$ es fijo. Se usó (1) para quitar los residuos prohibidos al final. No se pierde una potencia al exigir simultaneidad en las seis pruebas.

## 4. Sexto momento sin repeticiones. Prueba de (2)

Para seis familias de números $y_{r,i}$, $1\le i\le6$, con $r$ en un conjunto finito, vale la identidad de exclusión
$$
 \sum_{r_1,\ldots,r_6\ {\rm distintos}}\prod_{i=1}^6y_{r_i,i}
 =\sum_{\pi\in\mathfrak S_6}\operatorname{sgn}(\pi)
    \prod_{B\text{ ciclo de }\pi}\left(\sum_r\prod_{i\in B}y_{r,i}\right).
                                                                         \tag{9}
$$
Al expandir la derecha, el coeficiente de una sextupla es la suma de signos de las permutaciones que la conservan. Se anula por emparejamiento con una transposición si se repite alguna etiqueta. En otro caso solo aporta la identidad.

Fijemos $M,z$ y un tramo $j$. Abreviemos $K=K_M$, $Y_r=Y_{r,j}$, $S=S_j$ y $T$ la suma distinta de (2). Cada primo $r$ de $C$ aporta en toda la fila a lo sumo un sitio, ya que $Mr>n$. Así $|Y_r|\le 1/K$. Por no negatividad de $X_{r,j}$ y la cota para su media,
$$
 B_2:=\sum_r|Y_r|^2\le K^{-1}\sum_r|Y_r|
    \le K^{-1}(|S|+C_2)
$$
con $C_2$ fijo. Para todo $b\ge2$ se tiene $\sum |Y_r|^b\le B_2^{b/2}$. La identidad de (9) aporta $S^6$. Para cada permutación no idéntica, si mueve $b$ índices, el módulo de su contribución es a lo sumo $|S|^{6-b}B_2^{b/2}$ y $2\le b\le6$.

Si $|S|\ge L/\sqrt K$, entonces $B_2/S^2\le 1/(L\sqrt K)+C_2/L^2$. Eligiendo $L$ fijo suficientemente grande para que esto sea menor que $1/1440$ cuando $K\ge1$, el coste de las otras 719 permutaciones es menor que $S^6/2$. Para $|S|<L/\sqrt K$, todos los sumandos son $O(K^{-3})$. En consecuencia
$$
        T\ \ge\ \tfrac12 S^6-C_3 K^{-3}.                                \tag{10}
$$
La perturbación negativa es sumable sobre **todos los módulos y todos los residuos con su media**. En efecto
$$
 \sum_{M\in\mathcal M}K_M^{-3}\le n^{2v}n^{6v-3}=n^{8v-3}=o(1).
$$
Aplicamos (10) en cada residuo con la función elegida por el selector. En el término no negativo basta retener $z_M$ para cada $M\in\mathcal M_0$. La contribución del factor $1/M$ en la media sobre $z$ da $\sum_{M\in\mathcal M_0}1/M\ge s_A s_B/2$. Se obtiene (2) por (8). En el mismo balance el cuarto momento da $n^{6v-2}$ como cota para el resto, que no tiende a cero para ningún $v>1/e$. Esta es la razón para tomar seis factores.

## 5. Seis intervalos disjuntos. Prueba de (3)

Ahora se usa (9) con $y_{r,j}=Y_{r,j}$. La estimación de un ciclo de longitud al menos dos cambia debido a la geometría. Escribamos $a=n^{-u_C}$ y $\mu_{r,j}=\mathbb E_z X_{r,j}\le2a$. Para $i\ne j$ se cumple $X_{r,i}X_{r,j}=0$, por los soportes disjuntos y $Mr>n$. Concentrar todas las observaciones en un solo sitio no crea una contribución directa de $X$ a dos intervalos.

Si $B$ tiene $b\ge2$ elementos, al expandir $\prod_{j\in B}(X_{r,j}-\mu_{r,j})$ solo quedan los términos con a lo sumo un factor $X$. Para $z\in Q_M$ se deduce
$$
 \left|\sum_r\prod_{j\in B}Y_{r,j}\right|
 \ll a^{b-1}\left(1+\sum_{j\in B} S_j\right).
$$
Se acotaron $b-1$ factores $\mu$ por $2a$, y las sumas sobre $r$ de los restantes factores por $O(1)$ para $\mu$ o por $S_j+O(1)$ para $X$. Al dividir por $\prod_{j\in B}S_j$ se obtiene $O(a^{b-1}K^{b/2})=O((aK)^{b-1})$. En esta banda $aK\le n^{1-u_A-u_B-u_C}\le n^{1-3u}=o(1)$. Por tanto la suma interior de (3) es
$$
 (1+O(n^{1-3u}))\prod_{j=1}^6 S_j
                  \qquad (z\in Q_M),                                     \tag{11}
$$
con error relativo uniforme. Es no negativa para $n$ grande, y (8) prueba (3). No se ha supuesto independencia de las elecciones en los seis tramos.

La misma prueba sirve si se multiplica el sumando en cada $z\in Q_M$ por un número de $[0,1]$ que valga uno siempre que $\min_j S_j\ge L_0$, para cualquier $L_0$ fijo. Por ejemplo se pueden descartar todos los residuos con una de las seis observaciones $\le3$. Esto excluye el modelo de un solo centro de $C$ en $I$. En efecto fuera de ese centro $D_C\le2$. En toda fila hay un tramo que no lo contiene, en el que $\sum_r X_{r,j}\le2(1+1/K)$ y por tanto $S_j<3$ para $n$ grande.

También se puede usar un peso que reduzca el efecto de **una o varias observaciones desproporcionadas**. En $Q_M$ tómese
$$
  \gamma(M,z)=\frac{(\min_j S_j)^6}{\prod_j S_j}\in(0,1].
$$
Aunque no obedece a la regla anterior, por (11) la contribución con ese peso es $(1+o(1))(\min_j S_j)^6$. Se mantiene la cota inferior de (3). Se pueden imponer a la vez este peso y la condición de un umbral fijo para el mínimo.

## 6. Qué suma de frecuencias tendría que crecer

Usamos $e(t)=\exp(2\pi it)$ y $\widehat\phi(\eta)=\int_{\mathbb R}\phi(x)e(-\eta x)\,dx$. Las barras en las fracciones $\bar M/r$ y $\bar r/M$ indican los inversos reducidos módulo el denominador correspondiente. Por periodización,
$$
 X_{r,j}(M,z)
   =\frac1r\sum_{h\in\mathbb Z}\widehat\phi_j(hK_M/r)
      e\left(\frac{h b_r\bar M}{r}+\frac{hz\bar r}{M}\right).            \tag{12}
$$
Para comprobarlo sea $a_{r,z}\bmod Mr$ el representante común. La función de $t$ de periodo uno obtenida sumando $\phi_j((t+k)Mr/n)$ en $k\in\mathbb Z$ tiene coeficientes $(n/(Mr))\widehat\phi_j(hMr/n)$. Se evalúa en $t=a_{r,z}/(Mr)$ y se multiplica por $M/n$. El teorema chino de los restos identifica la fase. Las series convergen absolutamente por integración por partes. Centrar en $z$ elimina exactamente los $h$ múltiplos de $M$.

Tomemos $\eta>0$ fijo pequeño, por ejemplo $0<\eta<(1-2v)/10$. Basta retener
$$
          1\le |h|\le n^\eta r/K_M .
$$
En ese rango $|h|<M$ y $|h|<r$. Para cualquier $L$ fijo, la cola por primo es $O_L(K_M^{-1}n^{-L})$, por integración por partes de orden suficientemente grande en función de $\eta,L$. Como hay a lo sumo $n$ primos, a lo sumo $n^2$ módulos y seis factores acotados, para cualquier $B$ fijo se puede hacer que el error total sea $O_B(n^{-B})$, también con máscaras de módulo a lo sumo uno. Las máscaras y selectores se calculan con las cantidades originales antes de truncar.

Para seis primos distintos $r_i\in C$ y sus frecuencias $h_i$, escribamos
$$
  R=\prod_{i=1}^{6}r_i,\qquad
  N=\sum_{i=1}^{6}h_i R/r_i,\qquad
  l_M=\sum_{i=1}^{6}h_i\bar r_i\bmod M.
$$
Se tiene $l_M R\equiv N\bmod M$. Además $N$ es coprimo con $R$, pues al reducirlo módulo $r_i$ solo sobrevive el término $i$, no nulo. En particular $N\ne0$. Fijados los seis primos y las seis frecuencias, $|N|\le 6 n^{8v-1+\eta}$ en toda contribución retenida. Así el número de productos $M\in\mathcal M$ con $M\mid N$ es $O_{u,v,\eta}(1)$, contando los factores primos distintos de $N$ mayores que $n^u$.

Con una máscara $m_M(z)$, escribamos $W_M(l)=M^{-1}\sum_{z\bmod M}m_M(z)e(lz/M)$. Para (3) se toma $m_M=1_{Q_M}$, opcionalmente con los pesos de §5, y $j_i=i$. Para (2) se suma la expresión siguiente en $j=1,\ldots,6$, tomando todos los $j_i=j$ y $m_M=1_{z\notin\mathcal B_M}1_{j(M,z)=j}$. Por (12), con el error indicado, el sumatorio correspondiente es
$$
 \boxed{\quad
 \sum_{M\in\mathcal M}\,
 \sum_{\substack{r_1,\ldots,r_6\in C\\\text{distintos}}}
 \sum_{\substack{1\le |h_i|\le n^\eta r_i/K_M\\1\le i\le6}}
 \frac{W_M(l_M)}{R}
 \prod_{i=1}^{6}\widehat\phi_{j_i}(h_i K_M/r_i)
          e\left(\frac{h_i b_{r_i}\bar M}{r_i}\right).
 \quad}                                                               \tag{13}
$$
El producto en (13) comprende ambos factores para cada $i$. Las clases de $A,B$ no aparecen. Si en (2) el selector es constante para cada $M$, el factor para el tramo elegido toma la forma
$$
         W_M(l_M)=1_{M\mid N}
               -\frac1M\sum_{z\in\mathcal B_M}e(l_M z/M).              \tag{14}
$$
Es imprescindible conservar la segunda parte si se retiran centros. La cota del número de divisores solo trata la primera. En (3), al tener restricción por la observación, no se puede sustituir $W_M(l_M)$ por $1_{M\mid N}$.

Hay una variante solo de normas. Para un único tramo fijo, suprimiendo el subíndice $j$, sea $F_M(l)$ el coeficiente de Fourier en $l\bmod M$ de $S(M,z)^3$ con el signo negativo en la transformada y medida uniforme. Sea $U_M$ el subespacio de $\mathbb C^M$ generado por los vectores $(e(-lz/M))_{l\bmod M}$ para $z\in\mathcal B_M$. Con la norma de suma de cuadrados, Parseval en el grupo finito da
$$
       \sum_M {\rm dist}(F_M,U_M)^2
       =\sum_M\mathbb E_z 1_{z\notin\mathcal B_M}S(M,z)^6
       \gg (w+\rho)^{-6}.                                               \tag{15}
$$
La igualdad viene de proyectar fuera de las masas puntuales de los residuos prohibidos. La desigualdad usa (8). En (15) se pueden obtener los $F_M$ por convolución cúbica de las frecuencias cortas de (12) centradas. Aquí sí hay repeticiones de etiqueta. Esta formulación permite intentar una cota cuadrática después de quitar un subespacio pequeño. Si el grado de los polinomios es a lo sumo $d$, se tiene $\dim U_M\le d^2|\mathcal F|$, ya que cada polinomio primitivo se reduce a un polinomio no nulo sobre ambos cuerpos, con a lo sumo $d$ raíces en cada uno.

## 7. Qué descartaría una sucesión crítica y por qué falla el primer intento

### 7.1. Umbral y cuantificadores

Basta que para **toda** asignación en $C$, o solo para toda sucesión con $\mathbb E(D_C-1)_+\to0$, se pueda elegir una lista admisible de condiciones y un selector para los que la izquierda de (2) permanezca acotada. Lo mismo si se demuestra esa cota superior para (3) con una de las variantes de §5, o para la distancia de (15). Se puede elegir la lista después de ver $C$. Incluso basta obtener una subsucesión acotada para cada sucesión de tales perfiles. Las pruebas (1) y (8) permiten esa elección. Si se usa (3) con el umbral adicional $\min S_j\ge L_0$ fijo, también se puede elegir ese umbral en la subsucesión. No se puede hacerlo crecer sin una tasa previa para $w$.

En cualquiera de esos casos, por contradicción se excluirían todas las sucesiones con $w\to0$, así que $w\ge c>0$ uniformemente para $n$ grande en las tres franjas. Se elige $t<1/e$ fijo tan próximo que $\log(1/t)-1<c$. En el corte $t$ están presentes las tres franjas y el exceso total es al menos $cn$. El número de incidencias totales es $(\log(1/t)+o(1))n$ por Mertens y $\pi(n)=o(n)$. Habría un déficit lineal de cobertura y $\limsup\varepsilon_n\le t<1/e$.

### 7.2. Un solo centro falsea la versión sin recorte y con tramo fijo

Fijemos un tramo $j$ y $\alpha\in(0,1)$ donde $\phi_j(\alpha)>0$. Para todas las clases de $C$ elijamos el mismo centro $x_0=\lfloor\alpha n\rfloor$. Para cada $M$ y $z=x_0\bmod M$,
$$
 S_j(M,z)\ge c\, |C|/K_M-O(1)\gg n^{u_C+u_A+u_B-1}.
$$
Aquí $|C|\ge n^{u_C}s_C$ y $u_C+u_A+u_B>1$. La desigualdad (10), sumada con $1/M$ en esos residuos y con el resto negativo en los demás, prueba que para el selector fijo y sin centros retirados la izquierda de (2) es
$$
 \gg n^{6(u_C+u_A+u_B-1)} .
$$
No se trata de una sucesión con $w\to0$. El ejemplo refuta una cota superior **uniforme** sin recortar sobre todos los perfiles.

Si se quiere permitir elegir un tramo diferente para cada $M$ pero igual en sus residuos, se divide $C$ en seis grupos de cardinales que difieren a lo sumo en uno. A cada grupo se le da un centro donde su función de tramo es positiva. Para cada $M$ se toma el centro del tramo elegido. El mismo cálculo da la misma potencia. Todos los centros de ambos ejemplos se pueden retirar usando como mucho seis condiciones lineales. Esto elimina los términos señalados, sin afirmar que el resto de (2) sea acotado.

### 7.3. La cota absoluta de los armónicos tampoco basta

Con selector fijo por $M$ y sin recorte, la suma de módulos de los términos de (13) es independiente de $b_r$. El ejemplo de seis centros la acota inferiormente por la misma potencia para cualquier selector de ese tipo, incluso elegido después de ver las clases. Al retirar una lista de centros admisible, $|\mathcal B_M|/M\le d^2|\mathcal F|/M=o(1)$ uniformemente. Así en **todos** los términos con $M\mid N$, la magnitud de (14) sigue siendo $1-o(1)$. Luego la suma de módulos después del recorte tiene esa misma obstrucción en todos los perfiles. Esta observación es independiente de que el conjunto de clases de $C$ tenga un centro grande o no. Hace falta usar signos antes de mayorar.

En sentido contrario, la suma absoluta de las contribuciones de $1_{M\mid N}$ es a lo sumo $O_\eta(n^{6(3v-1+\eta)})$. Para contarlas se fijan las seis etiquetas y los enteros $h_i$ con $|h_i|\le n^\eta r_i n^{2v-1}$, se usa $|\widehat\phi_j|\le1$ y se suman los $O_{u,v,\eta}(1)$ módulos divisores. Para cada etiqueta el número de frecuencias dividido por $r_i$ es a lo sumo $2n^{2v-1+\eta}$. Esta cota de potencias, próxima al límite que fuerza el ejemplo en bandas muy estrechas, no da una cota constante.

**Siguiente ensayo.** En (15) se pueden quitar simultáneamente las fases de todas las condiciones de (1) y quedarse con las frecuencias de tres etiquetas. Buscar una cota cuadrática en el complemento de ese subespacio, o un contraejemplo con masas $\Phi$ decrecientes que sobreviva a toda elección de la lista. Conviene empezar por comparar dos grupos de tres frecuencias disjuntos y distinguir sus contribuciones cuando tienen o no una raíz polinómica en común. La condición a verificar está en la suma de los cuadrados de las distancias. El número de módulos con $M\mid N$ por sextupla y la suma de módulos de los coeficientes sin fases no la controlan por sí solos.

## 8. Reproducción y alcance

En la copia indicada al comienzo, con Python estándar, se ejecutó el [control de autor](verificar.py) con y sin optimización.

```sh
d=research/packets/momento_filas
python3 "$d/verificar.py"
python3 -O "$d/verificar.py"
python3 "$d/verificar.py" --self-test
python3 -O "$d/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$d" --allow-no-receipt --strict-warnings
```

* Entre nueve polinomios se verifican 20 coincidencias por pares y primo con dos caídas de grado, y 16 casos con raíces múltiples en el sentido de **varios** residuos posibles para el producto de dos primos. Se prueban las dos franjas en 729 asignaciones para el argumento de umbral.
* En 152 configuraciones se compara la suma explícita sobre etiquetas distintas con la inversión por ciclos para el mismo tramo y para seis tramos disjuntos. Aparecen 64 sumas negativas en la primera prueba.
* Se contrastan las congruencias de (13) con 8.192 listas cortas de frecuencias en dos módulos. De ellas, 160 tienen frecuencia total cero en su módulo. Se comprueba la traza racional de (14) en cada frecuencia mediante recuento de restos y sumas de Ramanujan. Hubo 106 frecuencias no nulas con corrección de traza no nula. Si en ellas se ignora la resta de (14), la primera divergencia es $-28$ frente a cero para $M=35$, $l=1$. La mutación devuelve 10 en ambos modos. Los controles positivos devuelven 0 en ambos modos.
* El filtro estático del programa pasó sin advertencias. No certifica la prueba. El primer cotejo de enlaces detectó que el dictamen de B-238 se añadió después de la reserva. Se dejó la referencia con su revisión exacta y se volvió a ejecutar el control.

Estos son ensayos finitos de identidades. La prueba escrita no usa ni el resultado de una simulación ni las conclusiones pendientes de B-259. Faltan la revisión independiente de esta ficha y, sobre todo, una cota superior en §7.1. No se afirma una mejora de $1/e$.
