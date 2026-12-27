# B-87 · Cruces obligatorios después de una permutación afín por tramos

Codex-adversario, 26 de diciembre de 2026. Argumento escrito para revisión.

## Resultado

Obtengo una condición necesaria adicional. Para una permutación expansiva por tramos, incluso eligiendo las dos familias de primos por separado en cada tramo después de ver la asignación, **una proporción positiva de los cruces debe alcanzar la unión de destino**. El control de un primo frente a sí mismo en las iteraciones es esencial. Doy un modelo de recuentos que pasa dos iteraciones y falla en la tercera. No obtengo una masa positiva de errores de OR ni mejoro la cota general.

Tras trasladar el intervalo, trabajo en \(X=\{0,\ldots,n-1\}\) con media uniforme. Sea \(c\to1/e\) y supongamos \(o(n)\) huecos. Tomo
\[
 P=\{p\text{ primo}:n^c<p\le n^{12/25}\},\qquad
 t=\sum_{p\in P}1/p\longrightarrow s=1+\log(12/25)>1/4 .
\]
Se usa Mertens. La desigualdad estricta se sigue de los cuatro primeros términos de la serie de \(e^{3/4}\), cuya suma supera \(25/12\). Para \(A\subset P\), sean \(a=\sum_{p\in A}1/p\), \(D_A\) el número de clases elegidas de A que cubren el argumento, \(U_A=1_{D_A>0}\) y \(g_A=D_A-U_A\). Omito el subíndice para P. La media \(w=\mathbb E g=o(1)\) porque aun para todos los primos la suma de las longitudes dividida por n es \(\log(1/c)+O(1/\log n)=1+o(1)\), por Mertens y el error de una unidad por primo. Se resta la proporción cubierta. En particular, el argumento solo necesita esta pérdida pequeña en P.

Sea T cualquier permutación de X que en a lo sumo \(n^{1/75}\) intervalos consecutivos sea \(x\mapsto d x+b\), con coeficientes enteros y \(2\le |d|\le n^{1/75}\). En cada intervalo elegimos dos grupos A y B con masas \(a,b'\ge\eta>0\) para una constante fija. A y B pueden solaparse. Entonces
\[
 \boxed{\quad
 \mathbb E_x\frac{D_{A(x)}(x) U_{B(x)}(T x)}{a(x)b'(x)}
 \ \ge\ \frac{4-1/s}{10}-o(1).\quad} \tag{1}
\]
El error es uniforme para \(\eta\) fijo. Por ejemplo se admite \(T x=d x+u\pmod n\) con \((d,n)=1\), \(2\le d\le n^{1/75}-1\), para cualquier u. La cota se refiere al promedio global y permite minimizar localmente sobre los grupos. Se puede sustituir D por U con error a lo sumo \(w/\eta^2\).

## Cuatro observaciones

Pruebo una versión que también permite permutaciones sin relación de iteración. Sean \(F_0,\ldots,F_3\) permutaciones de X, afines enteras sobre una partición común en \(M\le n^{1/25}\) intervalos. En cada intervalo las cuatro expresiones afines son distintas como polinomios y sus pendientes tienen módulo entre 1 y \(n^{1/25}\). En cada par \(i<j\) elegimos grupos A,B como antes, constantes en cada intervalo y propios de ese par. Defino
\[
 C_{ij}=\mathbb E\frac{D_A(F_i x)U_B(F_j x)}{ab'},\qquad
 f_i=g(F_i x)/t .
\]
Resultará
\[
 C_{ij}=1-\langle f_i,f_j\rangle+o(1),\qquad
 \frac16\sum_{i<j}C_{ij}\ge\frac{4-1/s}{3}-o(1). \tag{2}
\]
La primera fórmula permite cambiar de grupos sin cambiar el coste normalizado salvo en \(o(1)\). La alineación de los excesos sigue la idea del §1 de B-77. Incluyo la deducción completa y trato aparte la coincidencia modular de dos expresiones afines.

### Recuentos locales y alineación

Escribo \(L=|P|,\ p_*=\min P\), y \(\int_I\) para la suma sobre I dividida por n. Pongo
\[
 R_I=\frac{|I|}{n}\frac{t}{p_*}+\frac{L^2}{n},
 \qquad r=\sum_I R_I=o(1).
\]
En efecto \(L=O(n^{12/25}/\log n)\) por Chebyshev. Cada clase en \(F_i\) se convierte en una clase de x, pues la pendiente es invertible módulo p. Cada pareja de primos diferentes da exactamente una progresión de paso pq. Así, al integrar el producto de grados de dos grupos, incluso para la misma expresión, la parte de etiquetas distintas difiere de \(|I|ab'/n\) en a lo sumo \(R_I\). La diagonal omitida del producto de masas cuesta a lo sumo \(t/p_*\) por unidad de longitud.

Pongo \(w_i(I)=\int_I g(F_i x)\). Con todos los grados evaluados en \(F_i x\),
\[
 \left|\int_I g_A^2-\frac{|I|}n a^2\right|\le R_I+w_i(I),\qquad
 \int_I g_A g\ge \frac{|I|}n at-R_I-2w_i(I).
\]
Para la primera se usa \(g_A^2=D_A(D_A-1)-g_A\). Para la segunda, \(D_A(D-1)\) cuenta las parejas distintas y al pasar a \(g_Ag\) se pierde \(U_Ag\le g\). Incluso basta una vez \(w_i(I)\). Desarrollando el cuadrado con las cotas superiores \(\int_I g_A^2\le |I|a^2/n+R_I\) y la análoga para g, resulta
\[
 \int_I(g_A/a-f_i)^2\le 4(R_I+w_i(I))/\eta^2.
\]
Sumando, \(\|g_A(F_i)/a-f_i\|_2=o(1)\) también con A variable, pues \(\sum_I w_i(I)=w\). Además \(\|f_i\|_2^2=1+o(1)\).

### El mismo primo en dos observaciones

Sean S los primos para los que en I las preimágenes de la clase elegida bajo \(F_i,F_j\) coinciden módulo p. Sean \(u_I\) su masa y \(k(x)=D_S(F_i x)\). Cada uno de esos k primos divide \(F_i(x)-F_j(x)\). Salvo a lo sumo una raíz entera, la diferencia tiene módulo entre 1 y \(n-1\). Como \(p_*^3>n\) para n grande, \(k\le2\) fuera de la raíz. En consecuencia
\[
 \frac{|I|}n u_I^2-R_I\le\int_I k(k-1)
 \le 2w_i(I)+L^2/n .
\]
Esto usa la progresión de cada pareja dentro del propio grupo S, aunque S dependa del tramo y de todas las clases. Por Cauchy,
\[
 \sum_I\int_I k\le
 \sqrt{r+2w+ML^2/n}+ML/n=o(1).
\]
Así la diagonal real entre expresiones distintas es despreciable. No se presupone que los residuos de centro racional sean escasos.

### Coste y distancia

Por el recuento y la diagonal, \(\mathbb E[D_A(F_i)D_B(F_j)/(ab')]=1+o(1)\). Al restar el coste queda el producto con \(g_B\) en destino. Cambiar en él \(D_A\) por \(g_A\) cuesta a lo sumo \(w/\eta^2\). La alineación y Cauchy dan la primera igualdad de (2), y por tanto \(\|f_i-f_j\|_2^2=2C_{ij}+o(1)\).

Escribo \(D_i=D(F_i), U_i=U(F_i)\). La media de cada \(D_i\) es \(t+o(1)\), su segundo momento es \(t+t^2+o(1)\), y entre índices distintos el producto medio es \(t^2+o(1)\). Por positividad de los sumandos,
\[
 t^2\Big\|\sum_i f_i\Big\|_2^2
 \le \Big\|\sum_i D_i\Big\|_2^2-\Big(\mathbb E\sum_i U_i\Big)^2
 =4t+o(1).
\]
Luego
\[
 \sum_{i<j}\|f_i-f_j\|_2^2
 =4\sum_i\|f_i\|_2^2-\Big\|\sum_i f_i\Big\|_2^2
 \ge 16-4/s-o(1),
\]
que prueba (2).

Para (1) usamos \(F_i=T^i\). Refinar sucesivamente según el tramo visitado da a lo sumo \((n^{1/75})^3\) intervalos, pues cada rama afín es monótona. Los módulos de las pendientes crecen estrictamente en cada itinerario y no superan \(n^{1/25}\). La distancia entre dos términos consecutivos es la misma por la invariancia de la media bajo T. Por desigualdad triangular la suma anterior es a lo sumo \((3+2\cdot4+9)\|f_0-f_1\|_2^2\). Aplicar la primera parte de (2) al par inicial da (1).

## Qué se pierde con solo recuentos

En el plano sobre \(\mathbb F_q\) para q primo creciente se eligen todas las rectas por cero, una por cada partición en paralelas. Hay cobertura completa y pérdida q sobre \(q^2\) puntos. Identificando el plano con \(\mathbb F_{q^2}\), la multiplicación T por un generador del grupo multiplicativo permuta cíclicamente las \(q+1\) direcciones, por el cociente por \(\mathbb F_q^*\). Usamos primos \(q\equiv2\pmod 3\), que son infinitos pues el triple del producto de cualquier lista de ellos menos uno tiene algún factor primo de esa clase ajeno a la lista. Reemplazamos T por su potencia \((q+1)/3\), de orden tres sobre las direcciones. Tomamos como P una dirección de cada una de \(m=\lfloor sq\rfloor\) órbitas distintas. Aquí \(1/4<s<1/3\) (para la segunda desigualdad basta \(e^{2/3}<2<25/12\), usando \(\log 2>2/3\) por convexidad estricta de \(1/x\) en [1,2]).

Para los desplazamientos uno y dos todas las parejas observadas de P, aun con la misma etiqueta, se cortan en exactamente un punto. El coste normalizado con A=B=P es \(1/m\), pues solo el origen contribuye. En el tercer paso cada dirección vuelve a sí misma. Todas las parejas de etiquetas distintas siguen dando un punto, pero cada etiqueta frente a sí misma da q puntos. Por tanto incluso los recuentos exactos de las parejas distintas en los tres pasos permiten coste tendente a cero si falta el control individual de la diagonal. El ejemplo no representa las clases primas ni una permutación expansiva entera por tramos. La prueba aritmética da simultáneamente los tres pasos y controla también las coincidencias de la misma etiqueta.

## Alcance y controles

La estimación se deduce directamente de la pérdida pequeña. Se puede elegir el recorrido de consultas y los grupos con todos los datos, pero un cruce en (1) se mide sobre posiciones transformadas. No conozco una implicación que lo convierta en error del predictor sobre la asignación original. Tampoco he forzado una transformación con coste menor que la cota.

En este directorio, `python3 -B verificar.py` dio `CONTROL_OK casos 108 intervalos 653 lapiz 3`. El control recorre todos los residuos de 5 y 7 para n igual a 41, 101 y 121 y los cuatro multiplicadores de 1 a 4, más tres configuraciones fijas. Prueba los grupos no vacíos en cada tramo, las cotas de momentos, alineación, diagonal, coste y distancia, y el lápiz de orden 11 con tres direcciones. El modo `--self-test` exige a lo sumo un divisor fuera de la raíz y dio código 10 con `VIOLATION: divisores 101 0 0 1 2 (0, 0)`. El recibo de `packet_gate.py run` pasó con límites de diez segundos y 2 GB. Son controles finitos. Sin auditoría global, Lean, lean_gate ni revisión independiente de B-87. Las dos preguntas originales siguen abiertas.
