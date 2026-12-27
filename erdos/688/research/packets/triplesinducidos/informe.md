# B-115 · Muchos saltos primos entre extremos emparejados

Codex, trabajador triplesinducidos. Propuesta escrita para revisión, 26 de diciembre de 2026. Sin consulta en red, revisión independiente ni Lean.

## Resultado y límite

Propongo el siguiente lema de recuento. En todo el texto \(L=\log\log n\), \(E_b=\exp(bL)\), con logaritmos naturales. Las constantes en los exponentes son fijas, aunque grandes.

**Lema.** Para cada \(a\ge1\) existe \(b=b(a)\) tal que, para \(n\) suficientemente grande, si \(X,Y\subset[1,n]\) admiten al menos \(n/E_a\) parejas disjuntas por lado con diferencias primas distintas mayores que \(n/2\), entonces
\[
  \sum_{x\in X,y\in Y} \lambda(y-x)\ \ge n^2/E_b,
  \qquad \lambda(d)=1_{n/2<d\le n,\ d\ {\rm primo}}\log d .
\]
En particular, entre cualesquiera dos listas emparejadas de la ficha hay muchos saltos primos adicionales, aun al restringir a **cualquier** subfamilia de tamaño \(n/E_a\). En una familia inducida todos los saltos adicionales pertenecen al complemento de la lista original. El lema no supone densidad absoluta constante de los extremos ni equidistribución de una sublista de primos.

**Consecuencia que usa la lista seleccionada.** Sea \(P\) la lista e \(h=\lambda 1_P\). Para cada \(A\ge1\) hay \(B=B(A)\) con la siguiente propiedad si \(m\gg n/\log n\). Considérese cualquier modelo real \(w(d)\ge0\) en la mitad superior. Si el conjunto de parejas con \(w(y-x)\ge E_{-A}\) y \(n/2<y-x\le n\) contiene a \(n/E_A\) parejas diagonales cubiertas por a lo sumo \(E_A\) rectángulos contenidos en ese conjunto, entonces
\[
 \sup_{\theta\in\mathbb R/\mathbb Z}
 \left|\sum_d (h(d)-\lambda(d)w(d))e^{2\pi i d\theta}\right|
 \ \ge n/E_B. \tag{1}
\]
Los rectángulos pueden elegirse después de conocer las listas. Basta aplicar el lema a las parejas diagonales de un rectángulo con al menos \(n/E_{2A}\) de ellas, restringiendo ambos extremos a esas parejas. Allí la suma de \(h\) es a lo sumo \(n\log n\) por la exclusión de soluciones mixtas, y la de \(\lambda w\) es al menos \(n^2/E_{A+b(2A)}\). Inversión y Cauchy–Schwarz acotan la diferencia por el supremo de (1) multiplicado por \(\sqrt{|X'||Y'|}\le n\).

Por ejemplo, se excluyen listas con error de Fourier menor que toda potencia inversa del logaritmo frente a un perfil positivo constante, o de altura al menos \(E_{-a}\) en clases de un módulo polilogarítmico que contengan en conjunto al menos \(n/E_a\) primos elegidos para algún \(a\ge1\) fijo. Para este último ejemplo se recortan las diferencias junto a \(n/2\) en una banda de longitud \(n/E_{a+2}\) y se agrupan los \(x\) en intervalos de esa longitud y clases del módulo, agrupando también por clase de \(p\). La inyectividad de los primos permite el recorte. El mismo argumento funciona para perfiles en fases reales, positivos con margen en cajas que capturan suficientes diagonales, si el número total de celdas necesarias para los \(x\) y los saltos es polilogarítmico. En particular una lista que ocupe casi toda la mitad superior debe omitir al menos \(n/E_{B+1}\) primos, aplicando (1) con \(w=1\) y aumentando \(B\) si procede. La condición significativa es que (1) vale para **todos** esos modelos, incluso los que incorporan los sesgos observados.

No deduzco de la densidad relativa la existencia de semejante aproximación. Queda abierta la cota \(o(n/\log n)\). La reducción lleva el problema a controlar una discrepancia cuantitativa frente a modelos de los primos elegidos. Una cota de discrepancia para todos los primos frente a su densidad media tampoco bastaría, por los obstáculos locales.

## Una condición local que se puede comprobar sin buscar modelos

Para todo \(A\ge 1\) hay \(B'=B'(A)\) que sirve simultáneamente para lo siguiente. Elíjanse un intervalo \(D'\subset(n/2,n]\), una clase módulo \(q\le E_A\) y, opcionalmente, arcos \(U_j\) para fases \(\alpha_j d\bmod 1\) de frecuencias arbitrarias. Llámese \(S\) a la intersección de las condiciones. Si se usan arcos, se piden márgenes \(0<\eta_j<1/2\) con \(\prod_j\lceil 2/\eta_j\rceil\le E_A\). Supóngase que hay al menos \(n/E_A\) primos de la lista en \(S\) a distancia circular \(\ge\eta_j\) de los extremos de cada arco. Sin arcos solo se pide el tamaño. Sea
\[
 \delta_S=\frac{\sum_{d\in S} h(d)}{\sum_{d\in S}\lambda(d)},\qquad
 r_S=1_S(h-\delta_S\lambda).
\]
Entonces necesariamente
\[
 \max_{\theta}\left|\sum_d r_S(d)e^{2\pi i d\theta}\right|\ge n/E_{B'}. \tag{12}
\]
En particular, ni siquiera tras ajustar la densidad exacta dentro de **cada** progresión suficientemente poblada desaparece el sesgo. Las frecuencias \(k/q\) dan cero y el módulo de la transformada es periódico de periodo \(1/q\). La frecuencia testigo puede depender de la celda.

En efecto, se pierden a lo sumo \(2n/E_{A+2}+O(1)\) primos de la lista recortando los dos extremos del intervalo en \(n/E_{A+2}\). Se agrupan los \(x_i\) restantes según su clase módulo \(q\), su intervalo de longitud \(n/E_{A+2}\) y las celdas iguales de cada fase \(\alpha_j x_i\) con \(\lceil2/\eta_j\rceil\) celdas por círculo. Queda un grupo de al menos \(n/E_{4A+4}\) diagonales. Todas sus diferencias cruzadas \(p_i+x_i-x_k\) pertenecen a \(S\). Como \(\delta_S\ge E_{-A}/2\), el lema y Cauchy como en (1) prueban (12) con \(B'=b(4A+4)+A+3\). El argumento no requiere distribución de los primos en las cajas.

Esto fuerza también un incremento de densidad relativa. Tras rotar la fase testigo para que la correlación sea real positiva, se integra sobre los umbrales de su coseno en \([-1,1]\). Como \(\sum r_S=0\), para algún umbral la suma de \(r_S\) en el arco superior es al menos \(n/(2E_{B'})\), y en el complemento es la opuesta. Cada parte tiene masa de \(\lambda\) al menos esa cantidad. Sus densidades relativas se separan de \(\delta_S\) en sentidos opuestos por al menos \(1/(2 E_{B'+1})\), usando \(\sum\lambda\le n\log n\). El incremento puede ser demasiado pequeño para poder iterar. En particular no se garantiza que los nuevos arcos conserven márgenes suficientes para otra aplicación a la misma escala.

## Plan de la prueba del lema

Se conservan muchas parejas haciendo que ambas listas tengan poca masa en las clases de módulos aún libres. Para los primos pequeños se separan residuos mediante una partición aleatoria. Se necesita una estimación del **peso** que sobrevive en cada lado. Para los mayores se usa una expansión truncada de las particiones, que permite tomar momentos sin suponer independencia de todos los residuos de un entero. La expansión puede tener signo. El apartado 5 controla su parte negativa antes de usar la estimación de peso. Finalmente se compara el núcleo promediado con los primos mediante arcos mayores y menores.

### 1. Recorte y condiciones de masa

Se descartan los saltos hasta \(n/2+n/E_{a+2}\) y se agrupan los \(x\) en intervalos de longitud \(n/E_{a+2}\). Queda un grupo de tamaño al menos \(n/E_{2a+4}\), por inyectividad de los saltos. Todas las diferencias cruzadas del grupo pertenecen a la banda. En cada primo \(p\le L\) se colorean los residuos de rojo y azul con monedas independientes. Se retienen las parejas rojo-azul. Se puede conservar una proporción al menos \(1/4\) en cada paso porque los residuos de una pareja son distintos. Quedan al menos \(n/E_{a_0}\) con \(a_0=2a+7\).

Fijemos \(c=1/4\), \(D=200\), \(P_0=L^D\). Se usará un parámetro fijo \(H\) arbitrariamente grande en función de \(a\), elegido al final. Para cualquier producto no vacío \(d\le E_{2H}\) de primos libres de \((L,E_H]\), si en uno de los lados una clase módulo \(d\) lleva una fracción mayor que \(d^{-c}\), se conservan las parejas de esa clase. Sus primos divisores quedan retirados del conjunto libre. En esos primos todas las diferencias cruzadas son unidades, pues un lado es fijo y el otro evita su residuo. Se repite mientras sea posible.

Si los productos fijados en los dos lados son \(d_1,d_2\) y \(d=d_1d_2\), quedan al menos \(n E_{-a_0}d^{-c}\) parejas y a lo sumo \(n/\sqrt d+1\). Por inducción \(d\le E_{4(a_0+1)}\), pues en el primer paso que excediera esta cota aún sería \(\le E_{4(a_0+1)+2H}=o(n)\), y las dos desigualdades lo impiden. Así quedan \(M\ge n/E_{a_1}\) con \(a_1=2a_0+2\). En adelante \(X,Y\) denotan esos extremos y cada lado lleva masa uniforme \(1/M\). En los productos libres \(d\le E_{2H}\) la masa de una clase es \(\le d^{-c}\).

Sean \(I\) los primos libres hasta \(P_0\), \(W=\prod_{p\in I}p\) y \(J\) los libres mayores hasta \(E_H\). Se tiene \(W\le\exp(O(L^D\log L))=n^{o(1)}\). Los productos sobre subconjuntos de \(J\) se denotan \(d_T=\prod_{p\in T}p\), con producto vacío 1.

### 2. Peso de una partición en los primos de \(I\)

He aquí el hecho finito asintótico necesario. En el producto de los residuos de \(I\), sea \(\nu\) una probabilidad con
\[
  \nu(z_S=b)\le 4d_S^{-c}\quad(|S|\le r),
  \qquad \nu(z)\le E_A/W
\]
para \(A\) fijo y \(r=\lceil K L/\log L\rceil\), \(K=A+5\). Basta tomar \(H\) suficientemente grande en función de \(K,D\). Elíjanse independientemente subconjuntos uniformes \(R_p\) de tamaños \(t_p=\lfloor p/2\rfloor\) o \(\lceil p/2\rceil\). Con probabilidad \(1-o(1)\),
\[
 \nu(\prod R_p)\ge E_{-C}\prod_{p\in I}t_p/p,\qquad C=C(A,D). \tag{2}
\]
Las constantes y el error son uniformes en la probabilidad.

Primero se toma en cada coordenada un conjunto uniforme \(V_p\) de tamaño \(s_p=\lfloor p/8\rfloor\), y después se completa hasta \(R_p\) de modo uniforme. Para \(z\sim\nu\) independiente de \(V\), sea \(U_p=V_p\cup\{z_p\}\). Condicionado a los tamaños de \(U_p\), la ley de \(U\) es la uniforme de esos tamaños multiplicada por \(\nu(\prod U_p)/\prod(|U_p|/p)\). Esto se ve condicionando en qué coordenadas \(z_p\in V_p\), sucesos de probabilidad independiente del valor de \(z\). Por tanto, salvo probabilidad \(\le e^{-L}\), la masa de \(U\) es al menos \(e^{-L}\prod s_p/p\).

Para cualquier \(z,V\), la masa en \(U\) de \(z'\) que salen de \(V\) en al menos \(r\) coordenadas está acotada por
\[
 E_A \prod (|U_p|/p)\,\frac{(\sum 1/s_p)^r}{r!}.
\]
Se usa la unión sobre los subconjuntos de \(r\) coincidencias con \(z\). Como \(\sum 1/s_p=O_D(\log L)\) por la suma armónica y \(\prod |U_p|/s_p\le\exp(O_D(\log L))\), esta cota es \(o(e^{-L}\prod s_p/p)\) tomando \(K>A+4\).

Para casi todo \(V\), por Markov, al menos la mitad de los \(z\) por masa satisfacen la cota inferior anterior. A cada uno se le asigna un conjunto \(F(z)\) de menos de \(r\) pares \((p,z_p)\) tal que los \(z'\) que usan exactamente esos valores fuera de \(V\) llevan masa al menos
\(e^{-L}\prod(s_p/p)/(2N_r)\), donde \(N_r=\sum_{j\le r}\binom{|I|}{j}\le E_{O_D(K)}\). Se elige el patrón de salidas de mayor masa. La ley de \(F\) restringida y renormalizada satisface
\[
 \Pr(S\subset F)\le 8 L^{-c|S|}\le (L^{c/2})^{-|S|}
\]
para \(S\ne\varnothing\), pues \(P_0^r\le E_H\) con \(H>2DK\). Si hay dos valores distintos en una coordenada la probabilidad es cero.

Justifico que la ampliación aleatoria contiene algún \(F\) con probabilidad \(1-o(1)\). Basta una muestra Bernoulli de parámetro \(1/8\) fuera de \(V\), que cabe en la ampliación por acoplamiento con permutaciones uniformes salvo \(O(L^D e^{-\Omega(L)})\) por Chernoff. Uso el argumento siguiente para una ley de conjuntos de tamaño \(\le r\) con cotas de inclusión \(\kappa^{-|S|}\), \(\kappa=L^{c/2}\).

* En una ronda se toma una muestra Bernoulli \(B\) de parámetro \(\delta=1/(20\lceil\log_2(2r)\rceil)\). Para un conjunto \(F\) de la ley, en \(U=B\cup F\) se elige un representante \(G(U)\subset U\) del soporte por una regla fija. Se pasa a \(G(U)\setminus B\subset F\).
* Si el tamaño máximo antes de la ronda es \(k\), la masa esperada que pasa de \(k/2\) es a lo sumo \(2^k\delta^{-k}\kappa^{-k/2}\). En efecto para \(U\) fijo la probabilidad de \(B\cup F=U\) dado \(F\subset U\) fijo es \(\Pr(B=U)\delta^{-|F|}\). Una salida grande exige que \(F\) contenga más de \(k/2\) puntos del representante. Se suma sobre sus subconjuntos y sobre \(U\).
* Se desechan esas salidas sin renormalizar, manteniendo las cotas de inclusión porque cada salida está contenida en la entrada. La suma de las pérdidas esperadas es \(o(1)\) en las \(O(\log r)\) rondas independientes hasta tamaño cero. Si queda masa, la unión de las muestras contiene algún conjunto original por la definición de los representantes. La unión está dominada por el muestreo de parámetro \(1/8\).

Esto da la cota de masa con \(\prod s_p/p\) para puntos de \(R\) con menos de \(r\) salidas de \(V\). Para recuperar el factor correcto se condiciona en \(R\). Cada punto de \(R\) tiene probabilidad a lo sumo
\[
  \prod(s_p/t_p)\,N_r\, 10^r
\]
de tener tan pocas salidas por la unión sobre las posiciones excepcionales. Para casi todo \(R\) el éxito condicionado tiene probabilidad al menos \(1/2\). Comparando las dos cotas para la masa esperada se obtiene (2), por ejemplo con \(C=10+10DK\). Esta recuperación es importante porque \(\prod s_p/t_p\) puede ser mucho menor que cualquier potencia inversa del logaritmo.

### 3. Estimación de momentos en los primos de \(J\)

Doy los detalles porque se necesitan errores mucho menores que el inverso de \(L\) al descartar excepciones. Todos los espacios de residuos auxiliares llevan probabilidad uniforme producto. Para una medida positiva \(\mu\) sobre enteros, \(f_T\) es la proyección de su densidad en los residuos de \(T\) sobre las funciones centradas en **cada** coordenada de \(T\). Se obtiene aplicando \(\prod_{p\in T}(1-\mathbb E_p)\) a \(d_T\mu(z_T=\cdot)\). Así \(f_\varnothing=\|\mu\|_1\). Solo se necesitan \(d_T\le E_H\).

Trabajamos en los enteros de \([1,n]\) en una progresión de módulo \(Q\) coprimo con los primos considerados, \(Q\le W E_{O(1)}\). Supóngase que la masa total es \(\le1\), cada entero pesa \(\le Q E_F/n\), y cada clase de producto \(d_T\le R\le E_H\) pesa \(\le d_T^{-c}\), con \(F\) fijo. Para \(t=2\lceil L\rceil\) se tiene uniformemente
\[
  \sum_{1<d_T\le R} \rho_T\|f_T\|_2^2=O_F(L^{-20}),
   \qquad \rho_T=L^{4|T|}/d_T. \tag{3}
\]
Los umbrales de validez pueden depender de \(H,F\). También se puede omitir cualquier subconjunto de primos.

Usamos esta desigualdad para una suma \(g=\sum g_T\) de componentes centradas, con valores incluso en un espacio de Hilbert real de dimensión finita. Escribamos \(u=10t\). Entonces
\[
 \|g\|_t^t\le\sum_S u^{t|S|}\mathbb E_{z_S}
 \left(\sum_{T\supset S}u^{2|T\setminus S|}
      \|g_T(z_S,\cdot)\|_2^2\right)^{t/2}, \tag{4}
\]
donde \(\supset\) permite igualdad. En una coordenada, para \(b\) centrado,
\(\mathbb E\|a+b\|^t\le(\|a\|^2+u^2\mathbb E\|b\|^2)^{t/2}+u^t\mathbb E\|b\|^t\).
En la expansión de la potencia par desaparece el término lineal y los de grado \(j\ge2\) están acotados por \(\binom tj\|a\|^{t-j}\|b\|^j\). Para \(t\|b\|\le\|a\|\) su suma es \(\le 3t^2\|a\|^{t-2}\|b\|^2\), y en el resto es \(\le (2t\|b\|)^t\). Se itera, tomando en la primera rama el vector \((a,u b)\) en la suma directa con el espacio \(L^2\) de la coordenada eliminada, y en la segunda rama fijando su valor. Esto prueba (4).

Sea \(\mathcal M\) el máximo de la energía del lado izquierdo de (3) **incluido** el vacío, sobre la medida original y todas las obtenidas fijando residuos en \(B\), multiplicando por \(d_B^c\), suprimiendo esas coordenadas y reduciendo el límite a \(R/d_B\). Todas satisfacen las mismas hipótesis con módulo \(Qd_B\) y el mismo \(F\). Tomemos una que realice el máximo y escribamos \(g_T=\rho_T f_T\) para \(T\ne\varnothing\) admisible, cero en otro caso. Denótese por \(H_S\) la raíz de la suma interior de (4). Para \(S\ne\varnothing\),
\[
 H_S\le \sqrt{\mathcal M}\,(2L^4)^{|S|}d_S^{-c}.
\]
En efecto, antes de centrar en \(S\), cada sección de \(f_T\) es \(d_S^{1-c}\) veces la correspondiente proyección de la medida restringida y reescalada. Se aplica la definición del máximo, \(u^2\rho_{\{p\}}\le1\), y la desigualdad triangular a los \(2^{|S|}\) términos del centrado. Además
\[
 \sum_S\mathbb E H_S^2
  =\sum_{T\ne\varnothing}(1+u^2)^{|T|}\rho_T^2\|f_T\|_2^2
  \le O(L^{6-D})\mathcal M .
\]
En particular \(H_\varnothing\) es pequeño. Para \(S\ne\varnothing\), \(u^{t|S|}H_S^{t-2}\le (L^{-30}\sqrt{\mathcal M})^{t-2}\) para \(L\) grande, pues \(Dc=50\). Por (4), \(\|g\|_t\le O(L^{-25})\sqrt{\mathcal M}\).

El momento de orden \(t\) de \(g\) en la progresión, normalizado por \(Qd_B/n\) para la restricción que se esté usando, difiere del momento producto en \(o(n^{-1/2})\). Al expandir, cada término depende de un módulo \(\le E_H^t\), con error de una unidad por clase en la cuenta por CRT. Hay a lo sumo \((1+E_H)^t\) términos y cada factor está acotado por \(2^{|T|}L^{4|T|}\) por la masa total. Todos esos factores juntos y el módulo de la progresión son \(n^{o(1)}\). Por Hölder la integral de \(g\) contra la medida maximizadora es
\(\le E_F^{1/t}(\|g\|_t+o(n^{-1/(2t)}))\).
Esa integral es exactamente la energía sin el vacío, por ortogonalidad. Resulta \(\mathcal M\le 1+O_F(L^{-25})\sqrt{\mathcal M}+o(L^{-25})\), luego \(\mathcal M\le2\). Repitiendo la estimación de la integral para la medida inicial se obtiene (3).

### 4. Particiones en \(J\) y truncamiento

En cada primo \(p\in J\) se permutan uniformemente los residuos y se agrupan en pares y una terna. En cada grupo de tamaño \(j\) se elige uniformemente un elemento para el lado \(X\), dándole peso \(j\), y se da a los otros peso \(j/(j-1)\) para \(Y\). Los demás pesos son cero. Las elecciones son independientes por grupo y por primo. Para cada lado escribimos el peso como \(1+\xi_p\). Tiene media espacial 1 y media aleatoria 1 aun con los grupos fijados. Los dos pesos en un mismo residuo tienen producto cero. Por simetría el producto cruzado esperado para residuos distintos es \(p/(p-1)\).

Definimos para cualquiera de los lados
\[
 Z_R(\mu)=\sum_{d_T\le R}\int \prod_{p\in T}\xi_p(z_p)\,d\mu(z).
\]
Para las medidas de (3),
\[
  \|Z_R(\mu)-\|\mu\|_1\|_{L^t(\mathrm{azar})}=O_F(L^{-10}). \tag{5}
\]
Para verlo, condicionemos en los grupos. En una coordenada de azar uniforme de tamaño \(\le3\), la desigualdad unidimensional de (4) da \(\|a+b\|_t^2\le\|a\|^2+4u^2\mathbb E\|b\|^2\), usando \(\|b\|_\infty\le\sqrt3\|b\|_2\). Se itera en los grupos. Cada término de índice \(T\) usa un grupo por primo de \(T\) al expandir y es centrado en cada uno. Su segundo momento es \(\le 12^{|T|}\|f_T\|_2^2/d_T\), pues la matriz de covarianza en cada primo es por bloques de tamaño \(\le3\) y entradas de módulo \(\le4\), y anula constantes. En particular la suma de las cotas ponderadas por \((4u^2)^{|T|}\) está dominada por (3). Esto prueba (5). Sin hipótesis de masa en clases, para cualquier probabilidad la misma cuenta da la cota más rudimentaria \(\|Z_R\|_t\le 1+E_H(4u)^{\log E_H/\log P_0}\) por la desigualdad triangular y \(|\xi|\le 2\). Para ambos lados originales usaremos (5), que es mucho mejor.

### 5. Cómo conservar positividad al truncar

Los siguientes detalles evitan interpretar una expansión con signo como probabilidad. Para cada lado se construye primero una submedida \(\mu\) de la uniforme original, con pérdida \(o(1)\). Ya no se necesita emparejar los puntos que queden. En cada clase \(z\) de \(W\) se trabaja mientras queden al menos \(n/(W E_f)\) puntos, \(f=a_1+3\). En ese resto se repite la poda del apartado 1 en **un solo lado** sobre primos de \(J\), con productos de prueba \(\le E_H\). Se extrae como pieza el subconjunto resultante y se vuelve al resto de la clase. Lo descartado al final tiene masa \(\le E_{a_1-f}\) en total.

Cada pieza tiene fijado un producto \(d_B\le E_g\), con \(g=2(f+1)\), por comparación de su tamaño
\(\ge n d_B^{-c}/(W E_f)\) con \(n/(W d_B)+1\), usando de nuevo el primer paso que excediera la cota. Su probabilidad uniforme \(\sigma\) cumple las hipótesis de (3) con \(Q=W d_B\), \(F=f\), en \(J\setminus B\). Se toma \(H>2g\). En lo que sigue la norma es respecto del azar de los grupos y sus elecciones.

Para la pieza, \(Z_{E_H}(\sigma)\) se aproxima por
\[
  \prod_{p\in B}(1+\xi_p(z_p))\,
        Z^{J\setminus B}_{E_H}(\sigma). \tag{6}
\]
La diferencia solo contiene términos con \(d_{T\setminus B}>E_{H-g}\). En la expansión del segundo factor, para todo \(d_U\le E_H\) la densidad de la proyección tiene supremo \(\le2 E_f\) por el conteo en la progresión, luego \(\|f_U\|_2^2\le2E_f\). Se usa la misma ortogonalidad de grupos que en (5), con los factores fijados de \(B\) acotados por 2 en valor absoluto para \(\xi\). La norma \(L^t\) del error al cuadrado es a lo sumo
\[
 (1+16u^2)^{|B|}\,
 2E_f\sum_{E_{H-g}<d_U\le E_H}
 \frac{(48u^2)^{|U|}}{d_U}.
\]
En esta fórmula **no basta** sumar las cotas individuales. Para obtener el ahorro necesario se usa la siguiente cota agregada en lugar de \(2E_f\) por término.
\[
 \sum_{d_U\le E_H}\|f_U\|_2^2\le 3E_f. \tag{7}
\]
En efecto, sea \(G=\sum f_U\) sobre esos índices. Su integral contra \(\sigma\) es el lado izquierdo. El segundo momento en la progresión normalizado por \(Q/n\) es ese mismo lado más \(o(1)\) por la cuenta de CRT del apartado 3. Cauchy y la cota puntual \(Q E_f/n\) dan (7). Usando (7) antes de sumar, la norma del error al cuadrado queda acotada por
\[
 (1+16u^2)^{|B|}\,3E_f
       \max_{d_U>E_{H-g}}(48u^2)^{|U|}/d_U
 \ \le\ 3 E_{f+3g/D-(1-3/D)(H-g)} . \tag{8}
\]
Así puede hacerse \(\le E_{-2N}\) para cualquier \(N\) prefijado. No se está usando (7) para productos mayores que el corte.

En (6) se recorta el segundo factor al intervalo \([0,2]\). Por (5) y Markov, el coste en \(L^2\) es menor que \(E_{-N}\) para todo \(N\) fijo y \(n\) grande, incluso multiplicando por \(3^{|B|}=\exp(o(L))\). En efecto la cola al cuadrado está dominada por el momento de orden \(t\) de la desviación respecto de 1. Se suma por piezas con sus masas originales. El vector firmado de masas por clase \(z\) de \(W\),
\(v(z)=Z_{E_H}(\mu|_z)\),
admite pues un vector positivo \(v^+\) tal que
\[
 \left\|\sum_z|v(z)-v^+(z)|\right\|_{L^2}\le 2E_{-N},
 \qquad 0\le v^+(z)\le E_{a_1+1}/W. \tag{9}
\]
La última cota usa \((n/W+1)/M\) y el recorte de (6). Además \(\|\sum_z v^+(z)\|_{L^2}\le 2\) por (5) para \(\mu\), que hereda las cotas de clases del apartado 1.

Con probabilidad \(1-o(1)\) el vector \(v^+\) tiene masa entre \(3/4\) y \(5/4\) y, normalizado, satisface (2) en sus hipótesis con \(A=a_1+2\). Para verificar la condición de clases solo hacen falta los \(S\) con \(|S|\le r\), de donde \(d_S\le P_0^r\), en la prueba de (2). Para cada una se aplica (5) a \(d_S^c\mu|_{z_S=b}\) en la progresión de módulo \(d_S\). La poda inicial incluye productos mixtos hasta \(E_{2H}\), de modo que controla \(d_S d_T\) para todo \(d_T\le E_H\). Así (5) vale con \(R=E_H\), \(F=a_1\) para esas medidas. Hay a lo sumo \(E_{4DK}\) clases a comprobar para \(n\) grande. La probabilidad de desviación mayor que \(1/4\) para cualquiera de ellas es \(o(1)\) por la potencia \(t\) de (5). El error de (9) multiplicado por \(P_0^{cr}\) es despreciable si \(N>2DK\). La afirmación para la masa total se sigue del mismo cálculo sin fijar clases.

### 6. Promedio de las particiones

Sea
\[
 K_I(h)=\prod_{p\in I}\frac{p}{p-1}1_{p\nmid h},\qquad
 K_J(h)=\sum_{T\subset J,\ d_T\le E_H}\prod_{p\in T}
       \left(\frac{p}{p-1}1_{p\nmid h}-1\right).
\]
Por independencia entre primos, al multiplicar los dos truncamientos y promediar solo sobreviven índices iguales, dando exactamente \(K_J(y-x)\). En \(I\) se toman particiones uniformes complementarias de tamaños suelo y techo de la mitad, normalizando los indicadores por sus densidades. El producto cruzado esperado da \(K_I\).

Aplicando (2) a los dos vectores positivos buenos simultáneamente, el promedio de \(\sum_{z,z'} v_X^+(z)v_Y^+(z')K_I(z'-z)\) sobre el azar de \(J\) es al menos \(E_{-2C}/4\) para \(n\) grande. No se necesita independencia entre los sucesos buenos de ambos lados. Volver a los vectores firmados cuesta \(O(E_{-N}\|K_I\|_\infty)\) por (9) y Cauchy. Como \(\|K_I\|_\infty\le 2P_0\) por telescopado sobre todos los enteros, queda
\[
 \iint K_I(y-x)K_J(y-x)\,d\mu_X(x)d\mu_Y(y)\ \ge E_{-2C}/8. \tag{10}
\]
Aquí \(N>2C+2DK+10\) basta. El orden de elecciones es \(a_0,a_1,f,g,A\), después \(K,C,N\) y finalmente \(H\) tan grande como sea necesario, también para (8) y el apartado siguiente.

### 7. Transferencia a los primos

Se reincorporan los primos retirados hasta \(E_H\) mediante el producto \(K_0\) de sus factores \(p1_{p\nmid h}/(p-1)\). En todas las diferencias estudiadas es una constante \(\ge1\). Sea \(K_*=K_0K_IK_J\). Para \(T_0>2C+2a_1+10\) fijo y \(H\) suficientemente grande,
\[
 \sup_{\theta}\left|\sum_{n/2<h\le n}(\lambda(h)-K_*(h))e^{2\pi i h\theta}\right|
 \le n/E_{T_0}. \tag{11}
\]

Explico los insumos clásicos exactos utilizados y la comparación. Uso Siegel–Walfisz en la forma
\(\sum_{m\le x,\ m\equiv b\bmod q}\Lambda(m)=x/\varphi(q)+O_{U,V}(x/\log^V x)\)
para \(q\le\log^U x\), \((b,q)=1\), con \(U,V>0\) fijos. Uso también la estimación de Vaughan para \(\Lambda\) (por ejemplo Davenport, *Multiplicative Number Theory*, capítulo sobre el método de Vinogradov), en su forma
\[
 \left|\sum_{m\le x}\Lambda(m)e^{2\pi i m\theta}\right|
 \ll (x q^{-1/2}+x^{4/5}+\sqrt{xq})\log^4(2x)
\]
si \((a,q)=1,\ |\theta-a/q|\le q^{-2}\), \(1\le q\le x\). Aquí \(\Lambda\) es la función de von Mangoldt. Las potencias de primos de exponente \(\ge2\) cuestan \(O(\sqrt n\log^2 n)\).

Sea \(U>4(T_0+10)\), \(H>U\). En arcos \(|\theta-a/q|\le 2E_U/n,\ q\le E_U\) la suma con \(\lambda\) es
\[
 \frac{\mu_{\rm Mob}(q)}{\varphi(q)}
 \sum_{n/2<h\le n}e^{2\pi i h(\theta-a/q)}
 +O(n/E_{T_0+2}).
\]
Esto se obtiene por suma parcial con Siegel–Walfisz de exponentes \(U+1,V>2U+T_0+5\), sumando sobre clases reducidas. Las no reducidas solo aportan potencias de divisores de \(q\). El paso de integral a suma geométrica cuesta \(O(1+E_U)\). Fuera de esos arcos, Dirichlet con límite \(\lfloor n/E_U\rfloor\) da un denominador \(E_U<q\le n/E_U\) y Vaughan da \(O(n/E_{T_0+2})\) por diferencia de las dos sumas parciales.

Cada factor centrado en \(K_J\) es \(-\sum_{b=1}^{p-1}e^{2\pi i bh/p}/(p-1)\). Por CRT la expansión de \(K_*\) contiene las fracciones reducidas de denominador cuadrado libre formado con los primos admitidos y parte de \(J\) a lo sumo \(E_H\), cada una con coeficiente \(\mu_{\rm Mob}(q)/\varphi(q)\). Incluye todos los denominadores cuadrados libres hasta \(E_U\). Los denominadores son \(\le W E_H E_{4(a_0+1)}\prod_{p\le L}p=n^{o(1)}\). Hay \(n^{o(1)}\) frecuencias y su separación es \(\ge n^{-o(1)}\). Salvo la fracción más cercana a \(-\theta\), la suma de las contribuciones geométricas es \(n^{o(1)}\). En arco mayor se obtiene el mismo término principal, cero si el denominador tiene un cuadrado. En este último caso la propia fracción del arco dista al menos \(n^{-o(1)}\) de todas las frecuencias presentes, por la cota del producto de denominadores. Fuera, una frecuencia de denominador pequeño cuesta \(O(n/E_U)\) y para \(q>E_U\) basta \(\varphi(q)\ge\sqrt{q/2}\). Esto prueba (11) aumentando \(n\).

Finalmente, por inversión y Cauchy, el error de sustituir \(K_*\) por \(\lambda\) en (10) es a lo sumo \(n/(M E_{T_0})\). Los puntos de las submedidas pesan \(1/M\). Por positividad de \(\lambda\), multiplicando por \(M^2\) se concluye el lema, por ejemplo con \(b=2a_1+2C+5\).

### 8. Qué requiere revisión

Los pasos más delicados son la recuperación del peso en (2), la desigualdad matricial iterada (4), la aproximación por piezas en (8)–(9) y las dos escalas de productos en la poda inicial. La elección de \(H\) es fija antes de pasar al límite. Los momentos se comparan por CRT solo para productos de \(O(L)\) módulos de tamaño polilogarítmico, además de \(W\) y la progresión base. No se identifica la ley de todos los residuos libres con un producto. Los teoremas clásicos se usan para la lista completa de primos y las constantes de Siegel–Walfisz no son efectivas aquí.

### 9. Controles finitos

Desde esta carpeta, `python3 -O verificar.py` da `CONTROL_OK 16241` y salida 0. Con `--self-test` se cambia a cero la covarianza cruzada esperada en residuos 0 y 1 módulo 3. La rutina efectiva detecta \(1/2\) frente a 0 y devuelve `VIOLATION: covarianza_cruzada` con salida 10. Se ejecutó también con `packet_gate.py run` (10 s, 2 GB) y `check`, ambos con PASS para el control ordinario. El recibo local es `gate0_receipt.json`.

* Para \(8\le n\le20\) se enumeran todas las familias inducidas de dos y tres parejas en orden creciente de saltos, 310 en total. Se controla la poda por 2 y 3, la cuenta del complemento y la identidad de rectángulos sobre clases de módulos 1, 2 y 3. Para el centrado y los umbrales se usan pesos racionales positivos y una puntuación discreta.
* En el producto \(3\times5\) se comprueban la ley condicionada usada en (2) para una medida no uniforme, el recuento al recuperar el peso y, por separado, las particiones en grupos con todas las permutaciones y elecciones. Se evalúan el signo del truncamiento, su promedio y el error de una pieza fijando la primera coordenada. Se ensaya la reducción de fragmentos para todas las familias no vacías de pares de cuatro símbolos.
* En \(2\times3\) se prueban los 64 indicadores, la descomposición ortogonal, (4) en momentos 2, 4 y 6 y la identidad de energía en cinco cortes. Se cotejan los factores locales con las sumas de Ramanujan para todo residuo módulo 210 en cinco cortes.
* Se ensayan los márgenes de los exponentes para seis valores de \(a\), con \(K=a_1+7\), \(N=2C+2DK+11\), \(T_0=2C+2a_1+11\), \(U=4(T_0+10)+1\), \(H=10(N+U+g)\). Un primer control de \(48u^2\le L^3\) falló en \(L=100\). La estimación de (8) es asintótica. Para \(L\) entero positivo y \(t=2L\) el umbral exacto es \(L\ge19200\). Se comprueban ambos lados del umbral en la versión entregada.

Son controles de identidades y márgenes en dominios finitos. No prueban el lema asintótico, los insumos clásicos ni la validez de la reducción en general. No se ha hecho auditoría Lean del proyecto, ejecución de lean_gate ni revisión entre familias. Las dos preguntas originales de Erdős 688 siguen abiertas en este trabajo.

