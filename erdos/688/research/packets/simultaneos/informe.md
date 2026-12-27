# B-103 · Seis productos comunes y una séptima pareja variable

Codex, simultáneos, 26 de diciembre de 2026. Argumento escrito del autor. Sin revisión independiente ni comprobación Lean.

**Resultado parcial.** Para la suma propuesta se pueden exigir seis aristas disjuntas y contar también sus extensiones disjuntas, sin perder potencia. Una cota uniforme sobre los seis productos que ahorrase una potencia en cualquiera de esos dos recuentos es falsa. Construyo una sola asignación por cada n grande, con los mismos seis productos en más módulos de los exigidos, incluso contando una séptima arista y exigiendo destinos altos. En otro grupo de módulos del mismo ejemplo el número de aristas crece como una potencia. Los dos grupos de módulos cuyo tamaño controlo tienen menos aristas que la media que exigiría la hipótesis global. Doy una poda adicional que excluye el ejemplo en el muestreo de raíces. **Queda abierta la mejora de W.**

## 1. Qué exige la suma

Sean \(0<\eta\le 0.00025\) fijo, \(P=n^{0.369}\), \(K=\lfloor n^{0.262}\rfloor\), \(t=\lfloor n^a\rfloor\), \(a=0.0535-\eta\), e I los primos de \((P,2P]\). Usaré la estimación clásica del teorema de los números primos \(|I|\asymp P/\log n\), también a las demás escalas diádicas. Los exponentes decimales se refieren a n.

En una raíz x tomamos t primos S que aciertan allí. Para cada primo exterior r con \(b_r=a_r-x\ne0\pmod r\) marcamos parejas distintas de S con
\[
 jpq\equiv b_r\pmod r,\qquad 0<|j|\le K .
\]
Se permiten subgrafos, en particular conservar solo destinos reales de grado al menos t. Hay un solo j por arista porque \(2K<P\). Escribimos \(m_r\) para el número de aristas conservadas. Supongamos
\[
 \sum_r m_r\gg Kt^3\asymp n^w,\qquad w=0.4225-3\eta.                 \tag{1}
\]

**Poda de estrellas.** En todos los grafos borrar las aristas que toquen un vértice de grado al menos \(D=n^{0.05245}\) cuesta \(O(Kt^{11}/D^9)=o(n^w)\). En efecto, fijado p, para cada r con grado d en p usamos todas las quíntuplas sin orden de vecinos distintos q. Las sumas de sus cinco inversos racionales tienen denominador reducido igual al producto de los cinco primos, reduciendo el numerador por cada uno. Son distintas. Módulo r y multiplicadas por \(b_r/p\) son sumas de cinco j, con a lo sumo \(10K+1\) valores. Cauchy da al menos \(\binom d5^2/(10K+1)\) pares ordenados de quíntuplas coincidentes. Restar la diagonal deja \(\gg d^{10}/K\) si \(d\ge D\), pues \(D^5/K\to\infty\). Cada diferencia racional no nula tiene numerador de tamaño \(n^{O(1)}\), con a lo sumo un número acotado de divisores primos mayores que P. Hay a lo sumo \(t^{10}\) pares de quíntuplas para p. Sumando primero en r y luego en p sale la cota, ya que \(d\le d^{10}/D^9\). El ahorro es al menos 0.04405.

Descartar después los grafos con menos de \(c n^w/P\) aristas cuesta a lo sumo \(2cn^w\), admisible para c pequeño según (1). En los restantes cada arista escogida excluye a lo sumo \(2D\) aristas incidentes, y \(w-0.369\ge0.05275\). Por tanto, con m aristas tras la poda hay \(\gg m^k\) listas ordenadas de k aristas disjuntas para k igual a 6 o 7. Por convexidad, sumadas en r dan \(\gg n^{kw}/P^{k-1}\).

Para una lista E de seis parejas disjuntas llamemos \(R(E)\) al número de r que la ven y \(T(E)\) a la suma, sobre esos r, del número de séptimas parejas disjuntas de sus doce etiquetas. En ambos casos podemos contar en los grafos podados. Hay a lo sumo \(t^{12}\) listas E. Se fuerza
\[
 \max_E R(E)\gg n^{0.048-6\eta},\qquad
 \max_E T(E)\gg n^{0.1015-9\eta}.                                 \tag{2}
\]
Los máximos pueden ser distintos. Cada r del primer recuento podado admite de hecho \(\gg n^{w-0.369}\) extensiones. Este último requisito individual es más fuerte que controlar los dos máximos sin poda.

## 2. Transferencia y una exclusión por proximidad

En una sucesión con \(W=o(n^{1-a}/\log^2 n)\) escribamos \(S_x\) para todos los aciertos y \(d_x=|S_x|\). Cada pareja e tiene \(\asymp K\) aciertos comunes \(X_e\) por el resto chino, luego \(A=\sum_x\binom{d_x}2\asymp n/\log^2 n\). Las posiciones con \(d_x<t\) aportan a lo sumo \((t+1)W/2=o(A)\). Sorteamos x con peso \(\binom{d_x}2/A\), condicionamos a \(d_x\ge t\) y tomamos S uniforme de tamaño t en \(S_x\).

Una pareja uniforme de S es uniforme en \(S_x\) dado x. Sin el condicionamiento, escoger una pareja uniforme de \(S_x\) y luego y uniforme de \(X_e\) reproduce la ley de x, pues cada e recibe peso \(|X_e|/A\). Por ello tras condicionar sigue habiendo probabilidad \(o(1)\) de grado menor que t en y, y \(y=x\) cuesta \(O(1/K)\). Por Markov casi todo (x,S) da \(\gg Kt^2\) elecciones (e,y) altas distintas de x. Cada una aporta al menos \(t-2\gg t\) primos exteriores, ya que tres primos comunes a x e y dividirían su diferencia y \(P^3>n\). Para e y r fijos hay a lo sumo una y por el mismo argumento. Se obtiene (1) con destinos altos y una sola clase por r.

**Restricción adicional.** Con probabilidad \(1-o(1)\) en ese mismo sorteo, para cualesquiera dos productos disjuntos U,V de S y cualesquiera enteros \(1\le l,h\le L=\lfloor n^{0.075}\rfloor\),
\[
                    |lU-hV|>L.                                   \tag{3}
\]
Hay \(O(P^2)\) opciones para U. Dado h, la comparabilidad de los productos deja \(O(h)\) opciones de l y, para cada una, \(O(1+L/h)\) enteros V. Por factorización única esto da \(O(P^2 L^2)\) cuádruplas infractoras. Cada una coincide en a lo sumo una x. Su peso en el sorteo es \(O(d_x^2(t/d_x)^4/A)=O(t^2/A)\), incluyendo el condicionamiento. El coste total es \(O(n^{-0.005-2\eta}\log^2 n)\). Aquí se controla la muestra incluso si el grado original es muy grande. Así, bastaría excluir los umbrales de (2) en grafos podados con (3), para deducir por subsucesiones \(W\gg n^{1-a}/\log^2 n\). No demuestro esa exclusión.

## 3. Un testigo simultáneo contra las cotas uniformes sin poda

Para todo n suficientemente grande existe una asignación en I con raíz 1 de grado exactamente t y una lista fija E de seis parejas disjuntas de la raíz, con las propiedades siguientes.

* Al menos \(\lfloor n^{0.104}\rfloor\) primos exteriores ven E. Para cada una de las seis parejas sus destinos son distintos al variar r.
* Al menos \(\lfloor n^{0.103}\rfloor\) de esos primos admiten además una séptima pareja disjunta con destino alto. Tienen entre 7 y 67 aristas en el grafo completo de j con ambos signos.
* Para al menos \(\lfloor n^{0.049}\rfloor/2\) de los primos, con \(M=\lfloor n^{0.003}\rfloor\), hay M parejas adicionales disjuntas entre sí y de E, y a lo sumo \(2M\) aristas en el grafo completo.
* Todos los destinos indicados tienen grado entre t y \(t+O_\eta(1)\). También lo tienen **todos** los retornos dentro de \([2,n]\) de un emparejamiento de \(\lfloor t/2\rfloor\) parejas de la raíz que contiene E y las parejas plantadas de tamaño M.

Por tanto incluso los dos recuentos de (2) antes de la poda, restringidos a destinos altos, son superados en potencia para una misma E. El ejemplo no alcanza \(n^{0.05275}\) aristas en los dos grupos controlados. Tampoco satisface (3). No afirma (1) ni una cota superior para W.

### 3.1. Seis productos con muchos módulos comunes

Poner \(H=\lfloor (K/8)^{1/5}\rfloor\), \(Q=\lceil\log^4 n\rceil\), \(B_0=\lfloor H/(8Q)\rfloor\). Agrupar los productos de dos primos distintos de I en intervalos de longitud Q, y dentro de cada intervalo en grupos disjuntos de seis, perdiendo a lo sumo cinco productos por intervalo. Quedan \(\gg P^2/\log^2 n\) grupos. En cada uno el menor producto A será el ancla. Los seis productos \(A=A_1<\dots<A_6\) no comparten factores pues una diferencia positiva menor que Q no tiene divisor en I.

Formar los enteros dA con d primo en \((B_0,2B_0]\). Son distintos por factorización única. Hay \(N\gg B_0P^2/\log^3 n\) de ellos y caben en \(O(B_0 P^2/H)\) intervalos de longitud \(H/2\). Cauchy, restando la diagonal y ordenando el mayor primero, da \(\gg NH/\log^3 n\) pares \(0<dA-fB\le H/2\) con B otra ancla o la misma. Con \(d=f\) se pierden \(O(NQ)\), pues entonces \(|A-B|\le H/(2B_0)\). Para alguna A quedan \(\gg B_0 H/\log^4 n=n^{0.1048-o(1)}\) pares con \(d\ne f\).

Tomar r el menor factor primo de B y \(u_i=dA_i-fB\). Se tiene \(0<u_i\le H\), así que r no divide ningún \(A_i\). Un mismo r determina el par. En efecto \(u_1/d\equiv A\pmod r\), y dos representaciones satisfacen \(|u_1d'-u'_1d|<r\) por \(4HB_0<P\). Son fracciones reducidas pues \(d\nmid fB\). Recuperados d y \(u_1\), la factorización de \(dA-u_1=fB\) da f y B. Elegir
\[
 b_r=d^{-1}\prod_{i=1}^6 u_i\pmod r,\qquad
 j_i=\prod_{k\ne i}u_k.
\]
Se cumple \(j_i A_i\equiv b_r\ne0\), y \(1+j_i A_i\le n\) por \(H^5\le K/8\). Es una sola clase por r.

Para i fijo cada valor de \(j_i\) aparece a lo sumo \(n^{o(1)}\) veces. Dos factores de índices distintos del producto determinan d por resta y luego \(u_1\). Cada factor es divisor de \(j_i\). Recordemos que para cualquier \(\epsilon>0\), \(e+1\le p^{\epsilon e}\) si \(p\ge 2^{1/\epsilon}\), y para los finitos primos menores el cociente está acotado uniformemente en e. Multiplicar da \(\tau(j)\ll_\epsilon j^\epsilon\). Eligiendo vorazmente cada r y borrando coincidencias en cualquiera de las seis coordenadas quedan suficientes para fijar un conjunto R de \(\lfloor n^{0.104}\rfloor\) módulos con destinos distintos por coordenada.

### 3.2. Parejas disponibles en cualquier clase

En lo que sigue un acierto positivo corto usa \(1\le j\le J=\lfloor K/8\rfloor\), por lo que siempre da un destino en el intervalo. En cualquier conjunto U de \(s\asymp P/\log n\) primos de I que omita r, y para cualquier \(b\ne0\pmod r\), hay \(\gg KP/\log^2 n\) parejas ordenadas distintas con acierto positivo corto. En el grafo con ambos signos cada grado es a lo sumo \(2K\), pues p y j fijan q módulo r y el intervalo tiene longitud menor que r.

Para la primera afirmación, los inversos de los primos de U son distintos módulo r. Sea V su conjunto y \(e_r(z)=\exp(2\pi iz/r)\). Por la suma geométrica, el número de aciertos incluyendo la diagonal vale
\[
 \frac1r\sum_{h\bmod r}\Big(\sum_{j=1}^J e_r(-hj)\Big)
                     \sum_{v,w\in V}e_r(hbvw).
\]
El término cero es \(Js^2/r\). Para \(h\ne0\), Cauchy en v y extensión a todos los residuos en la suma de cuadrados acotan la doble suma por \(s\sqrt r\), pues al expandir solo quedan los pares de w iguales. El primer factor tiene módulo a lo sumo \(r/(2\min(h,r-h))\) por la suma geométrica y \(\sin(\pi x)\ge2x\) en \([0,1/2]\). El error es \(O(s\sqrt r\log r)\), menor que el principal porque \(0.262>0.369/2\). Se quitan a lo sumo s pares diagonales.

### 3.3. Una sola raíz con extensiones

Reservar las doce etiquetas iniciales y excluir R de las etiquetas disponibles. Elegir \(R_0\subset R\) de tamaño \(\lfloor n^{0.049}\rfloor\). Para cada r de \(R_0\) tomar M parejas ordenadas, una tras otra, uniformes entre las de acierto positivo corto en su clase, retirando sus dos etiquetas cada vez. Llamarlas parejas plantadas. Caben porque \(0.049+0.003<a\). Completar S hasta t con etiquetas uniformes sin reemplazo, llamadas libres. Todas aciertan en 1. Para r de R usar la clase \(1+b_r\).

Detallamos las estimaciones de probabilidad para esta elección. Escribimos \(n^{o(1)}\) para factores a lo sumo polilogarítmicos en estas cuentas. Condicionada a toda la historia anterior, cada coordenada de una pareja plantada tiene probabilidad puntual \(\le n^{o(1)}/P\) por el grado máximo y el número de opciones del §3.2. La pareja entera tiene probabilidad puntual \(\le n^{o(1)}/(KP)\). Cada plaza libre también tiene la primera cota. Para r fijo, la probabilidad de arista con ambos signos entre dos plazas de pasos distintos, al menos una posterior a las doce iniciales, es \(\le n^{o(1)}K/P\) exponiendo la última. Para las dos plazas de una misma pareja plantada para otro módulo s, cada elección de sus dos índices j en r y en s fija el producto módulo rs, luego deja a lo sumo cinco productos en \([1,4P^2]\) y dos órdenes por producto. El coste es de nuevo \(O(K^2)n^{o(1)}/(KP)\).

Por tanto, fuera de las 66 parejas iniciales y de las M propias, el número esperado de aristas adicionales por r es \(\le n^{-2\eta+o(1)}\). La probabilidad de que más de la mitad de \(R_0\) tengan más de \(2M\) aristas es \(O(n^{-0.003-2\eta+o(1)})\) por Markov, usando \(M-66\ge M/2\) para n grande.

Para \(r\in R\setminus R_0\), con probabilidad \(1-o(1)\) no hay aristas entre las etiquetas ya tomadas antes de las libres, salvo entre las doce iniciales. Fijada cualquier historia así, hay \(\asymp t^2\) parejas de plazas libres. Cada una tiene probabilidad \(\gg K/P\) de acierto positivo corto por §3.2. Condicionada a ese acierto, sus dos etiquetas son uniformes entre las parejas cortas disponibles, con las mismas cotas marginales que antes. Las demás plazas son uniformes sin reemplazo en el resto. Así la probabilidad de otra arista con alguna plaza libre es \(O(t^2 n^{o(1)}K/P)=o(1)\), por unión, exponiendo las dos etiquetas condicionadas en primer lugar. Los sucesos de que la pareja elegida sea la única arista que toca plazas libres son disjuntos al variar la pareja. Se obtiene una probabilidad \(\gg t^2 K/P\) de tener una séptima pareja disjunta y a lo sumo 67 aristas. La esperanza del número de tales r es \(\gg n^{0.104-2\eta}\).

Imponemos además que ningún destino de una pareja de S que contenga una etiqueta no inicial sea compartido por dos módulos de R. Para r y s distintos y un mismo j con signo, el producto queda fijado módulo rs, con \(O(1)\) posibilidades como antes. Para dos plazas aleatorias de pasos distintos, la probabilidad por producto ordenado es \(\le n^{o(1)}/P^2\), y para una pareja plantada es \(\le n^{o(1)}/(KP)\). Para una etiqueta inicial p y otra aleatoria hay a lo sumo una posibilidad de q **al variar j**: los enteros jq tienen módulo a lo sumo \(2KP\), con \(4KP<rs\), y están fijados módulo rs tras dividir por p. Un entero no nulo de esa forma determina q porque \(K<P\). En conjunto la probabilidad de fallo es
\[
 \ll |R|^2t^2 n^{o(1)}/P\le n^{-0.054+o(1)} .
\]
Al descartar este fallo y el fallo de Markov anterior, se pierde en la esperanza de séptimas parejas a lo sumo la suma de ambas probabilidades por \(|R|\), despreciable frente a \(n^{0.104-2\eta}\). Como \(0.104-2\eta>0.103\), existe una elección simultánea con todo lo prometido.

### 3.4. Grados en las posiciones originales

Completar las seis parejas y las plantadas con parejas arbitrarias de las etiquetas libres hasta \(\lfloor t/2\rfloor\). Marcar todos sus retornos positivos en el intervalo y los destinos de las séptimas parejas libres elegidas en §3.3. Una posición marcada determina su pareja de S, pues tres primos de S no pueden dividir su diferencia con 1. Aciertan allí exactamente dos etiquetas de S y a lo sumo un módulo de R, por §3.1 para las seis iniciales y §3.3 para las demás. El número de marcas distintas es \(O(Kt+|R|)\). Asignar t primos auxiliares diferentes por marca, sin reutilización, con la clase de esa posición. Caben porque
\[
 t(Kt+|R|)\ll n^{0.369-2\eta}+n^{0.104+a}=o(|I|).
\]
Ninguno acierta en 1 pues el cofactor j es menor que P.

Para acotar los aciertos accidentales, sortear los auxiliares sin reemplazo entre los primos restantes. En una posición z, cada plaza destinada a otra posición exige uno de a lo sumo dos divisores primos de la diferencia. Si hay F plazas en total, por unión sobre posiciones y listas de l plazas la probabilidad de l aciertos accidentales en algún z es a lo sumo \(n(CF/|I|)^l=o(1)\) para entero fijo \(l>1/(2\eta)\). Finalmente cada primo aún libre puede elegir una clase que evite 1 y todas las marcas, pues \(1+O(Kt+|R|)<P\). Esto completa la asignación y demuestra las afirmaciones de grado. No se controla el grado máximo fuera de las posiciones especificadas.

## 4. Qué queda y cómo repetir los controles

El testigo supera los umbrales de máximos considerados por separado incluso usando la misma E, en grafos completos o restringidos a destinos altos. La construcción usa seis productos en un intervalo de longitud polilogarítmica. Por (3) ese mecanismo no puede explicar el caso típico bajo pérdida pequeña. Para mejorar W aún se requiere un argumento agregado o una cota que aproveche la separación y las muchas extensiones **por módulo**. El emparejamiento completo de la raíz solo cubre una fracción de orden \(1/t\) de sus parejas.

Desde este directorio, ejecutar `python3 verificar.py` y `python3 verificar.py --self-test`. El primero dio `CONTROL_OK` y código 0. El segundo exigió nueve parejas en la misma lista de ocho y dio `VIOLATION:` y código 10. Para \(n=10^{10}\) se verifican ocho parejas disjuntas comunes a 4903, 4909 y 4919 con \(b_r=1\), los 24 destinos distintos de grado 16 o 17 y raíz de grado 16. Otra instancia con dos productos comprueba la identidad de multiplicadores de §3.1. Son ejemplos a tamaños adaptados, sin identificar 16 con la potencia asintótica de t. El programa comprueba también la poda en los 1024 grafos sobre cinco vértices, las sumas quíntuples en diez etiquetas y los márgenes afines de exponentes en los extremos del intervalo de η. Son controles finitos, sin sustituir la prueba escrita.
