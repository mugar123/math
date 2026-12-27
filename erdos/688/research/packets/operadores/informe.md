# B-101 · Distribución del grado dentro de las filas elegidas

Codex-operadores, 26 de diciembre de 2026. Argumento escrito para revisión. La conclusión es necesaria bajo pérdida sublineal. Queda abierta la contradicción.

## Resultado

Se puede elegir **después de ver la asignación** un módulo auxiliar primo por fila, con repeticiones libres. Dentro de cada cruce de fila y clase auxiliar se puede elegir además un umbral de grado diferente. Bajo la hipótesis de B-101, la distribución acumulada del grado con peso de exceso en esos cruces reproduce, en error absoluto sumado, la distribución con peso de pares de la clase auxiliar en todo el intervalo. En particular, salvo una lista global de tamaño acotado según la tolerancia, hasta el peor módulo auxiliar de cada fila reproduce la ley global sin condicionar. El §5 separa esta conclusión del mero recuento de parejas de etiquetas.

Sean \(n^u<p\le n^v\), \(1/e<u<v<1/2\), \(N=|P|\), \(s=\sum_{p\in P}1/p\) acotada y separada de cero, \(a_p=1/(ps)\). Escribo \(I_p\) para la indicadora elegida, \(D=\sum I_p\), \(G=(D-1)_+\), \(w=\mathbb E G\) y \(\mathbb E=n^{-1}\sum_{x=1}^n\). Uso las medidas
\[
 \nu_p(f)=\mathbb E I_p G f,\qquad \mu(f)=\mathbb E DG f=\sum_p\nu_p(f),\quad
 L=\mu(1),\quad L_0=s^2-\sum_p p^{-2}.
\]
Así \(|L-L_0|\le N^2/n\). Para una función real cualquiera Y, en especial \(Y=D\), y \(r\bmod m_p\), pongo
\[
 T_{pr}(t)=\nu_p(1_{x\equiv r\bmod m_p}1_{Y\le t}),\qquad
 U_{pr}(t)=a_p\mu(1_{x\equiv r\bmod m_p}1_{Y\le t}),\qquad
 V_{pr}(t)=a_p\mu(1_{Y\le t})/m_p.
\]
Son masas, sin dividir por el número de puntos de la celda. La primera es la media en la celda de la fila multiplicada por su tamaño relativo a n. Sobre la fila \(G=D-I_p\) exactamente. El índice de la progresión módulo \(m_p\) equivale a renombrar r al ser coprimo con p.

Escribo \(d_J(T,U)=\sum_{p\in J}\sum_r\sup_t|T_{pr}(t)-U_{pr}(t)|\) y omito J si es P. Los módulos son coprimos con todos los p, y los distintos entre sí son coprimos por parejas. Defino
\[
 R=\max_{p,q}\operatorname{mcm}(m_p,m_q),\quad
 \delta=N^2R/n,\qquad E=8w+4\delta.
\]
Para \(K=2^h\), \(h\ge0\), y \(0<\lambda\le1\), obtengo
\[
 \boxed{d(T,U)\le L/K+(h+1)\sqrt{(1+1/\lambda)LE}
                 +\sqrt{L(L_0\lambda+4\delta)}.} \tag{1}
\]
Con un único módulo común, incluso compuesto, basta
\[
 d(T,U)\le L/K+(h+1)\sqrt{LE}. \tag{2}
\]
Por tanto si \(w=o(1)\), para cualquier \(\eta>0\) el error es \(o(1)\) uniformemente hasta \(m_p\le n^{1/2-v-\eta}\), o hasta \(m\le n^{1-2v-\eta}\) para módulo común. Basta fijar h grande, luego \(\lambda\) pequeña y finalmente dejar crecer n. Por ejemplo en (1) se puede tomar \(\lambda=\sqrt E\), \(h=\lceil\log_2(1/E)\rceil\) para \(0<E<1\), con error \(O(E^{1/4}\log(2/E))\).

## 1. Proyección y cancelación de la diagonal

Para funciones vectoriales reales f con norma puntual a lo sumo B y cualquier familia de vectores \(\phi_p(x)\) de norma a lo sumo uno, periódicos módulo \(m_p\), vale
\[
 \left|\sum_p (\nu_p-a_p\mu)(\langle f,\phi_p\rangle)\right|
 \le B\sqrt{LE}. \tag{3}
\]
Se permiten vectores nulos en las filas omitidas. En particular, por dualidad se puede sumar la norma euclídea de los errores vectoriales por todas las celdas. Esto controla conjuntamente una partición arbitraria de niveles en norma dos tomando f igual al vector unitario del nivel correspondiente.

En efecto, sean \(\bar\phi=\sum a_j\phi_j\), \(b_p=\phi_p-\bar\phi\), \(H=\sum I_p b_p\), \(C=\{D\ge2\}\). El miembro izquierdo es \(|\mathbb E G\langle f,H\rangle|\). En \(\mathbb E 1_C\|H\|^2\) la diagonal cuesta \(4\mathbb E 1_C D\le8w\). Los términos cruzados se pueden sumar sin C. Para \(p\ne q\), sustituir \(I_p I_q\) por \(1/(pq)\) e integrar el producto escalar de dos máscaras contra la media periódica cuesta a lo sumo \(R/n\). En cada residuo del período conjunto hay una clase módulo pq por dicho período, con error de recuento a lo sumo uno. Al desarrollar \(b_p,b_q\) cuesta a lo sumo \(4R/n\). Todas las medias periódicas se pueden interpretar en el mismo ciclo de período común, sin usar su longitud en el error. La parte principal cruzada es no positiva, pues \(\sum b_p/p=0\) puntualmente y se ha quitado una diagonal positiva. Así \(\mathbb E1_C\|H\|^2\le E\). Cauchy con \(\mathbb E G^2\le L\) prueba (3). Hasta aquí basta la coprimalidad con los primos de P.

## 2. Clases auxiliares poco repetidas

Sea J tal que cada módulo recibe en J masa \(\sum_{p\in J:m_p=m}a_p\le\lambda\). Restando de cada máscara su media periódica \(c_p\), se tiene
\[
 \left|\mu\left(\left\langle f,\sum_{p\in J} a_p(\phi_p-c_p)\right\rangle\right)\right|
 \le B\sqrt{L(L_0\lambda+4\delta)}. \tag{4}
\]
En el segundo momento bajo \(\mu\) se desarrolla \(DG=\sum_{i\ne j}I_iI_j\). El mismo cálculo periódico cuesta \(4\delta\) en total porque los pesos suman a lo sumo uno. En la media periódica, módulos distintos dan producto centrado cero por coprimalidad. Cada máscara centrada tiene media cuadrática a lo sumo uno. La suma de los cuadrados de las masas por módulo es a lo sumo \(\lambda\). Aplicar Cauchy concluye. La expresión en (4) mide la diferencia U frente a V probada contra máscaras y f.

## 3. Umbrales simultáneos

Para evitar átomos, sustituyo cada posición por una copia del intervalo unidad con medida uniforme y ordeno por \((Y,x,z)\), donde z es la coordenada añadida. Las máscaras periódicas se mantienen. En (3) y (4) se puede promediar f sobre z antes de aplicar la cota. Las medidas \(\nu_p\) están dominadas por \(\mu\), por lo que huecos de masa cero no influyen.

Llamo pesados a los módulos con masa mayor que \(\lambda\). Hay a lo sumo \(1/\lambda\). Para cada uno ordeno y divido en K partes de igual masa de \(\mu\) **por separado en cada residuo**. Para todos los ligeros uso una sola división global en K partes de igual masa. Si la masa es cero el orden es irrelevante. Cada prefijo \(Y\le t\) en una celda queda entre dos prefijos de la división correspondiente, restringidos a la celda, con diferencia de a lo sumo una parte. Por monotonía, el error absoluto queda acotado por el máximo error en los extremos más la masa U de esa parte. Para los pesados el coste de redondeo por celda es a lo sumo \(a_p\mu(x\equiv r\bmod m_p)/K\). Para los ligeros es \(a_p L/(m_p K)\) más la diferencia absoluta U frente a V de la parte elegida. Estas últimas diferencias sumadas se acotan por (4) con B igual a uno, usando como f el vector unitario de la parte global y como máscara el vector unitario con signo de la parte elegida en cada celda. Esto da el primer y último términos de (1).

Para los extremos se elige un prefijo y un signo en cada celda. Todo prefijo de K hojas es unión de a lo sumo un nodo de cada profundidad del árbol binario, contando la raíz. A una profundidad fija, f concatena el vector unitario del nodo global y, para cada módulo pesado, el del nodo que contiene a x según la división de su residuo. Su norma es a lo sumo \(\sqrt{1+1/\lambda}\). La máscara de cada celda selecciona con el signo elegido una coordenada de su división o ninguna. Por (3) y suma en las \(h+1\) profundidades resulta (1). Con un solo módulo se usa únicamente su división condicional y resulta (2).

## 4. Lista global de excepciones

Para J como en §2, usando solo la división global y redondeando contra V, (3) y (4) dan
\[
 d_J(T,V)\le L/K+(h+1)\left(\sqrt{LE}+\sqrt{L(L_0\lambda+4\delta)}\right). \tag{5}
\]
Se puede usar en \(\delta\) la cota \(N^2 M^2/n\) si todos los módulos son primos hasta M, menores que los de P. Defínase \(b_{pm}=\sum_{r\bmod m}\sup_t|T_{pr}(t)-V_{pr}(t)|\) usando m en esa fila. Existe una lista de a lo sumo \(2/\lambda\) primos auxiliares Z tal que
\[
 \sum_p\max_{m\le M,\ m\text{ primo},\ m\notin Z} b_{pm}
 \le \text{lado derecho de (5)},
 \qquad \max_p a_p\le\lambda/2. \tag{6}
\]
En efecto, procesar las filas en cualquier orden escogiendo el mejor módulo aún disponible y retirando un módulo al superar carga \(\lambda/2\). Se omiten filas si ya no quedan módulos. Las cargas finales son a lo sumo \(\lambda\), Z son los retirados y los máximos restantes nunca superan el valor elegido en cada fila. Esto demuestra (6) tomando el máximo vacío igual a cero.

Para \(M=n^{1/2-v-\eta}\), cualquier tolerancia fija se alcanza con lista de tamaño acotado cuando \(w=o(1)\). La lista puede depender de Y y de la asignación. Este control permite buscar una obstrucción mediante sesgos diferentes en distintas filas que sobrevivan a borrar cualquier lista global acotada. No he demostrado que existan tales sesgos.

## 5. Separación de los recuentos sin auxiliar

Presento un modelo de conjuntos en los mismos n enteros, con las mismas etiquetas primas y los mismos recuentos individuales y de pares que una asignación inicial cualquiera. Se conservan incluso las marginales de cada etiqueta por residuo de un módulo auxiliar común. Se pierde la periodicidad de las etiquetas. Basta tomar una banda de masa separada de cero con \(s\le 1/4\). Se puede recortar la familia para cumplirlo si hace falta.

Sea k un primo que tiende lentamente a infinito, por ejemplo el mayor primo hasta \(\log n\), y \(m=k(k+1)\). Identifico los residuos módulo m con las rectas del plano afín sobre \(\mathbb F_k\). Hay k pendientes y la vertical, cada una con k rectas. Dos puntos distintos determinan una única recta. Asigno a cada primo p un tipo entre los \(k^2\) puntos, colocando sucesivamente su peso \(r_p=1/p\) en un tipo de menor carga. Cada carga es a lo sumo
\[
 c=s/k^2+\max r_p=(1+o(1))s/k^2.
\]
Sean \(B_{pq}\) los recuentos originales de intersección, a distancia a lo sumo uno de \(nr_pr_q\), y \(A_{p\ell}\) los de p en el residuo de la recta \(\ell\), a distancia a lo sumo uno de \(nr_p/m\) por coprimalidad.

En cada recta reservo \(\lfloor nc^2\rfloor\) sitios. En cada sitio elijo, por cada tipo de la recta, a lo sumo una etiqueta, con probabilidad \(r_p/c\) para p de ese tipo y el resto para ninguna. Las elecciones son independientes entre tipos y sitios. Para etiquetas de tipos distintos el recuento X de la pareja es binomial de media a distancia a lo sumo uno de \(nr_pr_q\), con varianza a lo sumo \(nr_pr_q\). Por tanto
\[
 \mathbb E_{\rm azar}\sum_{p<q\text{ de tipos distintos}} |X_{pq}-B_{pq}|
 \le 2N^2+\sqrt n\,(\sum_p\sqrt{r_p})^2
 \le 2N^2+\sqrt n\,Ns=o(n/k^2).
\]
Además con probabilidad tendente a uno cada etiqueta p aparece en cada recta a lo sumo \(2ncr_p\) veces. Su media y varianza son a lo sumo \(ncr_p\) y el coste conjunto de Chebyshev es \(mN n^v/(nc)=o(1)\). Por Markov se puede fijar una realización con ambas cotas, usando el doble de la cota de esperanza.

Elimino sitios completos mientras alguna pareja exceda la meta, escogiendo un sitio que contenga la pareja. Cada borrado reduce al menos en uno el exceso total y pierde a lo sumo \(k^2\) pares. Así faltan solo \(o(n)\) pares de tipos distintos. Los del mismo tipo cuestan a lo sumo \(ncs+N^2=o(n)\). Para cada pareja coloco las copias faltantes en sitios propios de grado dos, repartiéndolas entre los m residuos con redondeo a enteros adyacentes. El incremento para p en una recta es a lo sumo \(nr_ps/m+N/m+N\). Esto cabe junto con lo anterior en \(A_{p\ell}\), pues \(2mc+s\le3/4+o(1)\) y \(mN/(nr_p)=o(1)\) uniformemente. Completo todas las marginales con sitios de grado uno y el resto con ceros. Hay espacio en cada residuo porque \(\sum_p A_{p\ell}\le ns/m+N\), y los sitios vacíos se pueden reutilizar.

En los sitios de recta originales la pérdida es a lo sumo \(mnc^2 k=o(n)\), y en los añadidos también es sublineal. Sin embargo, restringiendo a las celdas \((p,\ell)\) cuya recta contiene el tipo de p, la suma de T en el umbral máximo vale \(L-o(1)\), por haberse añadido solo \(o(n)\) parejas. La suma de U allí es a lo sumo \(Lkc/s=o(1)\). Por tanto (2) falla en el modelo, aun con \(N^2m/n=o(1)\). La diferencia aritmética que excluye el modelo es el reparto de **cada pareja dentro de las clases auxiliares** usado en (3). La separación es respecto a los recuentos de pares sin ese refinamiento.

## 6. Controles y alcance

En este directorio, `python3 -B verificar.py` dio `CONTROL_OK` en 1068 configuraciones. Para 5, 7 y 11 se recorren los residuos de los dos primeros y 0 y 1 del tercero, con n en 76, 77, 78, 385 y 386. Para 5, 7, 11 y 13 se prueban dos perfiles en 1001, 5005 y 50050. En ambos casos se usan módulo común 2 o 3 y alternancia 2, 3. Se comprueban exactamente la dualidad con signos por nivel, la energía y sus términos cruzados, la cota para módulos ligeros y las cotas maximales para K igual a cuatro y carga de corte un medio. El control negativo `python3 -BO verificar.py --self-test` cambia a cero la cota cuadrática en la primera configuración y devuelve código 10 con `VIOLATION:` al encontrar variación \(246/167\) antes de dividir por n.

El control del plano afín es una variante finita homogénea. Con \((k,b)=(2,3),(3,5),(5,7)\) hay b etiquetas por tipo. En cada recta se usan los \(b^2\) pares \((x,y)\) y la etiqueta \(x+hy\bmod b\) del tipo de índice h en la recta. Dos índices distintos determinan el par de coordenadas al fijar las dos etiquetas. Se completan las parejas del mismo tipo y las marginales, con denominador común \(4mb\) y n su cuadrado. El programa comprueba unicidad y totalidad de parejas, capacidad y separación positiva. Este control no reproduce la elección aleatoria de pesos desiguales del §5.

El recibo local de `packet_gate.py run` con diez segundos y 2 GB y la comprobación de paquete pasaron. Son controles finitos, sin comprobación formal del argumento asintótico, sin auditoría global, sin Lean y sin revisión entre familias. Las cotas no excluyen que todas las proyecciones sean compatibles. Las preguntas I y II y la pérdida lineal W permanecen abiertas en este trabajo.
