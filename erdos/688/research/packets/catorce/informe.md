# B-59 · Ciclos de longitud exacta con símbolos y colores distintos

Codex-catorce · 26 de diciembre de 2026 · Demostración en papel para revisión

## Resultado

Sea G un grafo simple finito con N ≥ 1 vértices y grado medio d > 0. Cada vértice lleva un conjunto de dos símbolos. En cada vecindad cerrada los conjuntos de vértices distintos son disjuntos dos a dos. Las aristas tienen una coloración propia. Para todo entero k ≥ 2 escribamos

\[
 m=2k,\qquad C_k=\binom m2+m\max(0,m-5),\qquad D=2C_k N^{1/k}.
\]

El número de ciclos simples de longitud m con todos sus símbolos distintos y todas sus aristas de colores distintos, sin orientación ni raíz, es al menos

\[
 \boxed{\frac{(d/2)^m}{2m}\left(1-\frac Dd\right)_+}. \tag{1}
\]

Aquí \(x_+=\max(x,0)\). Basta **d > D**, sin factores logarítmicos. Si se conoce el grado mínimo positivo δ del grafo sin aislados, también vale la cota con δ en lugar de d/2 y \(C_k N^{1/k}/\delta\) en lugar de D/d. Se pueden usar los parámetros de cualquier subgrafo.

Para k = 7 se obtiene \(C_7=91+126=217\). Si \(N\le n^{87/100}\) y \(d\ge10^{-6} n^{13/100}\), entonces

\[
 D/d\le 434\cdot10^6 n^{-1/175},\qquad
 13/100-87/700=1/175.
\]

Por tanto **sí se fuerza longitud 14 para n suficientemente grande**. Basta \(n>(434\cdot10^6)^{175}\). Para \(n\ge10^{1575}\) el error es a lo sumo 0,434 y hay al menos
\(0{,}566(5\cdot10^{-7})^{14} n^{91/50}/28\) ciclos. El ejemplo no garantiza longitud 14 para todo n, como muestra una sola arista con n = 4.

## Demostración

Eliminamos sucesivamente vértices cuyo grado actual sea estrictamente menor que d/2, con d fijado al inicio. Si se eliminasen todos, se habrían quitado estrictamente menos de Nd/2 aristas contando cada una al quitar su primer extremo. Es imposible. El subgrafo restante H tiene h ≤ N vértices y grado mínimo δ ≥ d/2. Conserva ambas hipótesis locales. En lo sucesivo basta que H tenga grado mínimo δ > 0.

Sean A su adyacencia, \(d_x\) sus grados, \(Q=\operatorname{diag}(d_x)\) y \(B=Q^{-1/2} A Q^{-1/2}\). La matriz simétrica B tiene autovalor 1 con autovector de entradas \(\sqrt{d_x}\). Para \(T_j=\operatorname{tr}(B^{2j})\) tenemos
\[
 T_k\ge1,\qquad T_{k-1}\le h^{1/k}T_k^{(k-1)/k},
 \qquad \frac{T_{k-1}}{T_k}\le(h/T_k)^{1/k}\le N^{1/k}.
\]
La segunda desigualdad aplica la concavidad de \(t^{(k-1)/k}\) a los h números \(|\lambda_i|^{2k}\) de la base espectral de B.

La traza \(T_k\) suma sobre paseos cerrados con posiciones numeradas de 0 a m−1, con arista i de la posición i a la i+1 módulo m. El peso de cada paseo es
\(\prod_i B_{x_i x_{i+1}}=\prod_i d_{x_i}^{-1}\le\delta^{-m}\).
Rotar posiciones preserva el peso. Usaremos el extremo común
\[
 E=\sum_x(B^2)_{xx}(B^{m-2})_{xx}\le T_{k-1}/\delta,
 \qquad (B^2)_{xx}=\sum_{y\sim x}1/(d_xd_y)\le1/\delta .
\]

### Interpolación con signos

Para M real simétrica sea \(F_M(a)=\operatorname{tr}(M B^a M B^{s-a})\), con s par y \(0\le a\le s\) entero. Si r es par y \(r\le a\le s-r\), entonces \(F_M(a)\le F_M(r)\). En la base ortonormal de B, con U la matriz de M en esa base,
\[
 F_M(a)=\sum_{i,j} U_{ij}^2\lambda_j^a\lambda_i^{s-a}.
\]
Acotamos por valores absolutos. Para \(s>2r\), con \(t=(a-r)/(s-2r)\), cada producto absoluto se acota por la media aritmética con pesos \(1-t,t\) de los productos absolutos en r y s−r, por AM-GM. Los exponentes extremos son pares y las dos sumas coinciden por simetría. Las potencias de exponente cero valen 1 incluso para autovalores nulos. En los extremos se usa directamente la igualdad de las trazas extremas, y si s = 2r no hace falta interpolar.

### Conflictos

* **Aristas.** Sea \(B_c\) la restricción simétrica de B a las aristas de color c, con ceros fuera. Para dos posiciones de aristas a salto g, \(1\le g\le m-1\), el peso con igualdad de colores es
\[
 \sum_c\operatorname{tr}(B_c B^{g-1} B_c B^{m-g-1})
 \le\sum_c\operatorname{tr}(B_c^2 B^{m-2})=E.
\]
Se usó \(s=m-2,r=0\). Cada color forma un emparejamiento, luego cada cuadrado es diagonal y su suma es la diagonal de \(B^2\). Esto incluye el retroceso por la misma arista en cualquiera de los dos sentidos.

* **Vértices.** Para el símbolo σ sea \(P_\sigma\) la proyección diagonal sobre sus portadores. Dos portadores distintos no son vecinos ni tienen vecino común, pues en ambos casos pertenecerían a una misma vecindad cerrada. Por tanto \(P_\sigma B^2 P_\sigma\) es diagonal. Para \(2\le g\le m-2\), el peso de compartir algún símbolo se acota por
\[
 \sum_\sigma\operatorname{tr}(P_\sigma B^g P_\sigma B^{m-g})
 \le \sum_\sigma\operatorname{tr}(P_\sigma B^2 P_\sigma B^{m-2})=2E.
\]
Aquí \(s=m,r=2\). La suma cuenta con multiplicidad los símbolos comunes, incluidos ambos al repetir vértice. Con proyectores sobre vértices individuales se obtiene E como cota para igualdad de vértices, ya incluida. A distancia circular 1 no hay conflicto. A distancia circular 2 solo se puede repetir el mismo vértice, lo que fuerza dos aristas consecutivas del mismo color.

* **Unión.** Hay \(\binom m2\) pares no ordenados de posiciones de aristas. Para símbolos solo quedan los pares de distancia circular al menos 3. Cada posición tiene \(\max(0,m-5)\) compañeras de ese tipo, y dividimos por dos. Así se cuenta una sola vez cada par antipodal. Para m = 4 solo se pagan los seis pares de aristas. Para m = 6 quedan tres pares antipodales de vértices.

En total el peso malo es a lo sumo \(C_k E\). El peso bueno es al menos
\(T_k(1-C_k N^{1/k}/\delta)_+\).
Cada paseo bueno tiene vértices distintos y determina un ciclo con exactamente 2m escrituras, m raíces por dos sentidos, aunque haya cuerdas. Dividir por \(2m\delta^{-m}\) y usar \(T_k\ge1\) prueba (1).

## Borrados y selección de testigos

Tras borrar b aristas arbitrarias se conserva (1) con \(d'=d-2b/N>0\). En particular, si d > D, cualquier conjunto de aristas que destruya todos los testigos tiene tamaño al menos
\(R=N(d-D)/2\). Para \(D/d=o(1)\) se puede borrar cualquier fracción fija menor que 1 de las aristas y todavía quedan \(\Omega_k((d')^m)\) ciclos para n suficientemente grande. Los vértices borrados se pueden dejar aislados. Borrar q clases de color y t símbolos, suprimiendo todas las aristas incidentes a portadores de esos símbolos, cuesta a lo sumo \(qN/2+tN\) aristas. En efecto, para cada símbolo las vecindades cerradas de sus portadores son disjuntas, luego la suma de sus grados es a lo sumo N.

Una familia maximal de ciclos buenos disjuntos en aristas tiene al menos \(\lceil R/m\rceil\) miembros, pues borrar sus aristas agota los testigos. Si se exige también disjunción global en símbolos y colores entre ciclos, al borrar los 2m símbolos y m colores de cada ciclo gastamos a lo sumo \(5mN/2\) aristas por ciclo. Resultan al menos \(\lceil(d-D)/(5m)\rceil\) ciclos compatibles. Estas cotas se aplican cuando d > D.

## Listas dirigidas de colores vedados

A cada arista e se le puede asignar una lista de hasta L colores prohibidos en las demás posiciones del ciclo, sin cota de cuántas listas mencionan cada color. Se descarta de la lista el color propio de e porque la condición arcoíris ya lo excluye en todas las demás posiciones. Para L ≥ 1 seleccionamos cada color independientemente con probabilidad \(p=1/(L+1)\). Conservamos e si su color está seleccionado y ninguno de su lista lo está. Cada arista sobrevive con probabilidad al menos
\[
 \rho=p(1-p)^L\ge 1/(\mathrm e(L+1)),
\]
por \((1+1/L)^L\le\mathrm e\). Para L = 0 tomamos ρ = 1. Por esperanza existe un subgrafo de grado medio al menos ρd. Todo ciclo arcoíris de ese subgrafo respeta las listas. Se aplica (1) con ρd, o con ρd′ tras borrados previos. Basta ρd > D. En el ejemplo se admiten incluso \(L=o(n^{1/175})\).

Si los vetos de e dependen del salto a otra posición, se toma la unión sobre los saltos exigidos, con coste a lo sumo m−1 veces la longitud máxima de lista. Esto impone una condición más fuerte que la solicitada. Para listas absolutas por posición se pueden borrar directamente todas las clases de su unión, al coste anterior. Ninguno de estos argumentos permite vetos ilimitados sin controlar el grado restante.

## Comprobación y alcance

Desde este directorio se ejecuta `python3 verificar.py` y, por separado, `python3 verificar.py --self-test`. El segundo reduce a cero la cota de E en una arista aislada con k = 2. La comprobación real detecta 2 > 0, imprime `VIOLATION:` y sale con código 10. Restaurada la cota, el control normal sale con código 0 y `CONTROL_OK`.

El programa usa la matriz entera \(\operatorname{mcm}(d_x) Q^{-1} A\), similar a B multiplicada por ese mcm. La conjugación diagonal preserva las trazas con proyectores y transforma cada matriz de color con la misma regla. Se comprueban todos los grafos simples etiquetados sin aislados de 2 a 5 vértices para k en {2,3,7}, con una asignación voraz por grafo, en total 2.442 casos. Hay 1.245 casos con símbolos compartidos y 2.400 con colores repetidos. Se enumeran paseos para k = 2 y en los ciclos de 4, 6 y 14 vértices. Se comprueba también la multiplicidad con etiquetas y colores privados, la cota positiva de grado mínimo en el completo de 64 vértices para k = 2, todas las listas de tamaño a lo sumo uno de colores ajenos sobre cuatro aristas de colores privados y varias escalas del ejemplo. Las decisiones son exactas. Los decimales impresos solo facilitan la lectura.

Son controles finitos del argumento. Quedan pendientes la revisión independiente y cualquier formalización Lean. La aplicación a Erdős 688 sigue condicionada a justificar la densidad y obtener la contradicción aritmética. Este informe no resuelve esas premisas ni el problema original.
