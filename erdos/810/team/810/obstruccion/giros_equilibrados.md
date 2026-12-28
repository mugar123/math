# Familias de rectángulos con tres papeles activos y un hueco

28 de diciembre de 2026. Argumento de investigación sobre Erdős 810. El punto de partida es el grafo dirigido que el coordinador propuso asociar a cada fila. Se obtiene una selección simultánea en todos esos grafos, en los de columna y en los de color, con control adicional de los huecos. El paso de energía adapta el [acoplamiento de bloques](../../../notes/block-coupling.md).

## 1. Selección simultánea

En un tablero de lados \(X,Y\) de tamaño \(n\), sea \(A\subseteq X\times Y\) el conjunto de las posiciones ocupadas, también identificado con su indicador. Escribamos \(T\) para la tabla propia, con a lo sumo \(Cn\) colores, \(C\ge1\) fijo. Todo rectángulo completo no degenerado tiene cuatro colores distintos.

Para dos marcas distintas y ordenadas \(e=(x,v), f=(u,y)\) del mismo color escribamos
\[
             h=(x,y),\qquad h'=(u,v).
\]
Conservamos la pareja si \(h\in A\). Entonces \(h'\notin A\). Los cuatro **papeles** que distinguiremos son \(h,e,f,h'\), en este orden. En particular \(h'\) es el hueco opuesto a \(h\).

**Teorema.** Sean \(\epsilon>0\) y \(k\ge1\) fijos. Se pueden dar tipos arbitrarios \(\chi:A\to[k]\) a las marcas. Para \(n\) suficientemente grande hay al menos \(c_{\epsilon,C,k}n\) familias de estas parejas con las propiedades siguientes.

* Cada familia tiene por lo menos \(|A|-\epsilon n^2\) parejas.
* Dentro de cada familia, en **cada uno de los cuatro papeles por separado**, no se repite posición. Por ejemplo, cada hueco se usa a lo sumo una vez. Una posición activa sí puede intervenir una vez como \(h\), otra como \(e\) y otra como \(f\).
* En cada pareja se cumple \(\chi(e)=\chi(f)\). Entre todas las familias no se repite ninguna pareja.
* Se puede prohibir de antemano cualquier colección de hasta \(\gamma_{\epsilon,C,k} n^3\) parejas. Las constantes \(c_{\epsilon,C,k}\) y \(\gamma_{\epsilon,C,k}\) son positivas y uniformes.

La conclusión útil se da cuando \(|A|>\epsilon n^2\). En el régimen vacío se permiten familias vacías indexadas.

**Lectura de una familia.** En el grafo de la fila \(x\) se pone una flecha \(y\to v\) con etiqueta \(u\) siempre que \(T(u,y)=T(x,v)\) y las dos columnas estén ocupadas en la fila \(x\), con \(x\ne u\). La etiqueta \(u\) está presente en \(y\) y ausente en \(v\). En una familia del teorema estas flechas son una permutación parcial de las columnas ocupadas de cada fila, por la unicidad en los papeles \(h,e\). En la columna \(y\) se obtiene a la vez la permutación parcial \(x\to u\) por \(h,f\). En cada color, de las marcas de ese color se toma la permutación parcial \(e\to f\). En la permutación parcial de cada color no hay órbitas cerradas de longitud uno ni dos, pues las marcas son distintas y dos direcciones opuestas llenarían el rectángulo. La afirmación sobre longitud dos no se extiende a las filas y columnas. En la tabla de filas \((0,1,\cdot),(1,\cdot,\cdot),(\cdot,0,\cdot)\) se pueden tomar las dos flechas inversas de la primera fila, con huecos distintos y sin repetir ningún papel. Su traspuesta da el ejemplo para columnas. En cada uno de los tres sistemas se pierden a lo sumo \(\epsilon n^2\) entradas y otras tantas salidas en total, sumando todos sus grafos.

Además \(h\to h'\) es una inyección de casi todo \(A\) en el complemento. Las filas de los huecos elegidos son las de \(f\) y sus columnas son las de \(e\). Por ello el número de huecos elegidos en cada línea es a lo sumo el grado ocupado de esa línea y la suma de las diferencias por cada lado es a lo sumo \(\epsilon n^2\). Reemplazar el símbolo de \(h\) por el color común de \(e,f\), conservando sólo esas \(h\), da otra tabla propia que cambia todos esos símbolos y utiliza parejas fila-color y columna-color ya existentes en \(T\). No se afirma que la nueva tabla siga siendo arcoíris.

## 2. Un acoplamiento con pesos y dos pruebas sobre las marcas

Fijemos \(0<\nu<1/10\). Tomemos \(\tau=\nu\) y partamos \([\tau,1]\) en \(L=O_\nu(1)\) intervalos de longitud a lo sumo \(\tau\nu\), usando extremos apropiados para que no se solapen. Para el extremo izquierdo \(\beta\) del intervalo de \(d\) se tiene
\[
                   1\le d/\beta\le1+\nu.
\]
Fijamos \(\rho=\nu/(CLk)\).

Sea \(\mathcal P\) una partición de las filas en \(K\) clases. Para \(x\in S\in\mathcal P\) escribimos
\[
             F_{\mathcal P}(x,y)=|S|^{-1}\sum_{z\in S}F(z,y),
             \qquad d_{S,y}=A_{\mathcal P}(x,y).
\]
Cada marca \((x,y)\) con \(d_{S,y}\ge\tau\) se agrupa según la clase \(S\), el intervalo de \(d_{S,y}\), el color de la marca y su tipo \(\chi\). Cada grupo \(M\) es un emparejamiento. Si \(s=|M|\ge\rho |S|\), se conserva y se da el peso
\[
                     w(e,f)=1/(\beta s)
\]
a cada pareja ordenada \(e,f\in M\), incluida la diagonal. Las otras parejas tienen peso cero. Se omiten a lo sumo \(2\nu n^2\) marcas. En efecto las columnas de densidad menor que \(\tau\) cuestan como máximo \(\tau n^2\), y los grupos pequeños cuestan a lo sumo \(\sum_S Cn L k\rho |S|=\nu n^2\).

Para funciones \(F\) en el tablero y \(b,c\) en las marcas definimos, siempre sin normalizar,
\[
 \Phi_{\mathcal P}(F;b,c)=
     \sum_{e=(x,v),\,f=(u,y)} w(e,f) F(x,y)b(e)c(f).
\]
El peso depende de \(\mathcal P\). De momento no imponemos que la posición \((x,y)\) esté ocupada.

**Lema de energía.** Dada una lista de a lo sumo cinco ternas de funciones \(F,b,c\) con valores en \([0,1]\), se puede elegir \(\mathcal P\) de tamaño acotado sólo en función de \(\nu,C,k\) de modo que, en todas las ternas,
\[
        |\Phi_{\mathcal P}(F-F_{\mathcal P};b,c)|\le\nu n^2.       \tag{1}
\]

Para una terna y una partición fijas escribimos la forma como producto escalar de \(F\) con \(W=\sum_i W_i\), donde \(W_i\) contiene las parejas del color \(i\). Cada grupo añade, en sus filas y sus columnas, una matriz de rango a lo sumo uno con entradas \(b(e)c(f)/(\beta s)\). Por disjunción de los grupos de un color,
\[
                 \|W_i\|_F\le\sqrt{K L k}/\tau,\qquad
                 \|W\|_\infty\le1/(\rho\tau).                   \tag{2}
\]
Para la segunda cota, fijada \((x,y)\) con \(x\in S\), cada término usa una marca \(f\) distinta en \(S\times\{y\}\). Hay a lo sumo \(|S|\) posibilidades y cada una pesa a lo sumo \(1/(\rho\tau|S|)\).

Si falla (1), conservar estos \(W_i\) fijos. Sea \(\mathcal Q\) cualquier refinamiento de \(\mathcal P\) que todavía tenga
\[
                   \|F_{\mathcal Q}-F_{\mathcal P}\|_F^2
                      \le (\nu\rho\tau/2)^2 n^2 .
\]
Por (2) y Cauchy–Schwarz, \(|\langle F-F_{\mathcal Q},W\rangle|>\nu n^2/2\). Para algún color \(i\),
\[
                |\langle F-F_{\mathcal Q},W_i\rangle|>\nu n/(2C).
\]
En ese color redondear hacia abajo \(b(e)\) a múltiplos de \(\lambda=\nu\tau/(4C\sqrt{K L k})\) cambia la matriz en norma de Frobenius a lo sumo \(\nu/(4C)\), por la misma estimación que en (2). El producto escalar con la nueva matriz tiene valor absoluto mayor que \(\nu n/(4C)\). Refinamos \(\mathcal Q\) distinguiendo el grupo al que pertenece la fila en el color \(i\), si existe, y el valor redondeado. La matriz nueva ya es constante dentro de cada nueva clase en cada columna. El coste en número de subclases por clase es acotado en función de \(K,\nu,C,k\). Para este refinamiento \(\mathcal Q'\), por Cauchy–Schwarz y la ortogonalidad de las proyecciones,
\[
   \frac{\|F_{\mathcal Q'}\|_F^2-\|F_{\mathcal Q}\|_F^2}{n^2}
                      \ge\frac{\nu^2\tau^2}{16 C^2 K L k}.
\]
Repetir hasta superar el umbral anterior de \((\nu\rho\tau/2)^2\) en energía normalizada respecto de \(\mathcal P\). En esta repetición \(K\) es el tamaño de la partición inicial de la ronda. El número de repeticiones queda acotado antes de cambiar los pesos. Al terminar la ronda volver a determinar los grupos y probar (1) para las cinco ternas. La suma de las cinco energías no decrece al refinar y es a lo sumo cinco, luego hay un número acotado de rondas. Partiendo de la partición trivial se obtiene el lema.

## 3. Emparejamiento fraccionario

Formamos un hipergrafo de cuatro partes. Tres son copias de \(A\) y la última es su complemento. Sus aristas son \((h,e,f,h')\) de los rectángulos del enunciado con los tipos pedidos. Inicialmente no hay prohibiciones adicionales. Es lineal. Conocidos \(e,f\) se sabe todo. Conocida una de las marcas \(e,f\) y otra posición se recupera la otra marca por su color y una coordenada. Y \(h,h'\) fijan las cuatro posiciones.

Sea \(K_0(\nu,C,k)\) la cota del número de clases del lema, \(\sigma=\nu\tau/K_0\) y \(D=1/(\tau\rho\sigma)\). Consideremos el programa de emparejamiento fraccionario con capacidad uno en cada vértice y \(D/n\) en cada arista. Afirmamos que su masa óptima es al menos
\[
                            |A|-10\nu n^2                         \tag{3}
\]
para \(n\) suficientemente grande en función de \(\nu,C,k\).

Por dualidad de programación lineal basta considerar pesos de vértices \(a,b,c,g\) en los cuatro papeles, y pesos de arista \(\xi\), no negativos, con
\[
                  a(h)+b(e)+c(f)+g(h')+\xi_{ef}\ge1
\]
en cada arista. Se pueden truncar todos a uno. Extendemos \(a,g\) por cero a las demás posiciones, y \(\xi\) por cero a las parejas que no son aristas. El coste dual es
\[
                   B+\frac Dn\sum \xi,\qquad
                   B=\sum a+\sum b+\sum c+\sum g .
\]
Podemos suponer \(B\le |A|\). Aplicamos el lema de energía a las cinco ternas
\[
          (A,1,1),\quad (a,1,1),\quad (A,b,1),\quad
          (A,1,c),\quad (g,1,1).
\]
Se anulan ahora los pesos \(w(e,f)\) de todas las clases \(S\) de menos de \(\sigma n\) filas, obteniendo pesos \(\widetilde w\le D/n\). La pérdida de masa es a lo sumo \(K_0\sigma n^2/\tau=\nu n^2\). En cada pareja ordenada de peso positivo se tiene
\[
 A(h)\le a(h)+A(h)b(e)+A(h)c(f)+g(h')+\xi_{ef}+1_{e=f}.             \tag{4}
\]
Si \(h\) está ocupada y \(e\ne f\), la propiedad arcoíris hace de \(h'\) un hueco y se puede aplicar la condición dual. En los demás casos (4) es inmediata.

Sumamos (4) con pesos \(\widetilde w\). El primer miembro es al menos
\[
        \Phi_{\mathcal P}(A_{\mathcal P};1,1)-2\nu n^2
                       \ge |A|-4\nu n^2,
\]
pues cada marca \(f=(u,y)\) conservada antes del último recorte contribuye \(d_{S,y}/\beta\ge1\) a la forma con \(A_{\mathcal P}\).

En los cuatro primeros términos del segundo miembro volvemos a los pesos \(w\) por no negatividad. La suma con \(g(h')\) equivale a la de \(g(h)\) al intercambiar \(e,f\). Para \(F=a\) o \(g\) obtenemos
\[
     \Phi_{\mathcal P}(F;1,1)
      \le \nu n^2+\Phi_{\mathcal P}(F_{\mathcal P};1,1)
      \le \nu n^2+(1+\nu)\sum F .
\]
En efecto, para \(S,y\) de densidad al menos \(\tau\) hay como máximo \(|S|d_{S,y}\) segundas marcas \(f\) en esa columna, cada una de contribución \(F_{\mathcal P}(u,y)/\beta\) en la forma proyectada. Asimismo
\[
    \Phi_{\mathcal P}(A;b,1)\le \nu n^2+(1+\nu)\sum b,\qquad
    \Phi_{\mathcal P}(A;1,c)\le \nu n^2+(1+\nu)\sum c ,
\]
porque en cada grupo la densidad proyectada en la columna de cada \(f\) es a lo sumo \((1+\nu)\beta\). La suma de los términos diagonales cuesta a lo sumo \(Dn\). El peso total de los términos con \(\xi\) está acotado por \(D\sum \xi/n\).

En conjunto,
\[
              |A|-4\nu n^2\le (1+\nu)B+4\nu n^2+Dn+\frac Dn\sum\xi .
\]
Por \(B\le n^2\) y tomando \(n\ge D/\nu\) queda probado (3). Si se suprimen hasta \(\nu n^3/D\) aristas prohibidas, la masa de una solución óptima baja a lo sumo \(\nu n^2\). Así dispondremos de masa al menos \(|A|-11\nu n^2\) incluso con estas prohibiciones.

## 4. Redondeo y muchas familias

Elegimos \(\nu<\min(1/10,\epsilon/100)\), tomando \(0<\epsilon<1\) sin pérdida. Sea \(w_\tau^*\) una solución fraccionaria final sobre las aristas \(\tau\) del hipergrafo. Retenemos cada arista independientemente con probabilidad \(w_\tau^* n/D\). Sea \(q=n/D\). Cada grado esperado es a lo sumo \(q\), y el total de aristas esperado es al menos \(q(|A|-11\nu n^2)\). Si \(|A|\ge\epsilon n^2\), las cotas de Chernoff y una unión sobre los a lo sumo \(4n^2\) vértices dan una realización con grado máximo a lo sumo \(\Delta=\lceil q+q^{2/3}\rceil\) y al menos
\[
                             q(|A|-12\nu n^2)
\]
aristas. La linealidad se conserva.

Usamos el teorema de Pippenger y Spencer sobre el índice cromático de hipergrafos de uniformidad fija, grados asintóticamente iguales y codegrados de orden menor que los grados. Véase [*Asymptotic behavior of the chromatic index for hypergraphs*, JCTA 51 (1989), 24–42](https://doi.org/10.1016/0097-3165(89)90074-5). Para aplicar directamente la versión regular se puede tomar un primo \(p>3\Delta+3\) y hacer \(4p\) copias de nuestro hipergrafo, numeradas por \(j\in\{0,1,2,3\},z\in\mathbb F_p\). Para cada vértice original \(v\) de déficit \(t=\Delta-\deg v\), elegir \(t\) pendientes distintas \(a\in\mathbb F_p\). Por cada pendiente y cada ordenada \(b\in\mathbb F_p\) añadir la arista de las cuatro copias de \(v\) situadas en
\[
                         (j,aj+b),\qquad j=0,1,2,3.
\]
Se añaden exactamente \(t\) aristas en cada copia del vértice. Dos copias de \(v\) están en a lo sumo una arista nueva, por interpolación de una recta, y las aristas antiguas no contienen dos copias del mismo vértice. El hipergrafo resultante es \(\Delta\)-regular y lineal. El teorema da una coloración de sus aristas en \((1+o(1))\Delta=(1+o(1))q\) emparejamientos. La restringimos a una sola copia inicial.

Cada emparejamiento tiene a lo sumo \(|A|\) aristas. Para \(n\) suficientemente grande, al menos \(q/2\) de ellos tienen tamaño al menos \(|A|-\epsilon n^2\). De lo contrario el total sería a lo sumo
\[
            (1+o(1))q(|A|-\epsilon n^2)+(q/2)\epsilon n^2
            < q(|A|-12\nu n^2).
\]
Esto prueba el teorema, por ejemplo con \(c_{\epsilon,C,k}=1/(3D)\) y \(\gamma_{\epsilon,C,k}=\nu/D\).

## 5. Dispersión y alcance

Por la [estimación sobre prismas](../orquestador/prismas.md), para cualquier otra tabla propia \(G\) sobre el mismo tablero y listas \(J(h')\) cuya suma de longitudes es \(O(n^2)\), se pueden excluir las parejas con \(G(h)\in J(h')\) sin perder la conclusión. En efecto, esas parejas suman \(o(n^3)\). Así, para cualquier entero fijo \(b\), se pueden elegir sucesivamente \(b\) familias de tamaño al menos \(|A|-\epsilon n^2\) en las que los valores definidos de \(G(h)\) recibidos por un mismo hueco son distintos, incluso entre familias. Basta añadir a la lista los ya usados y prohibir las parejas seleccionadas. La tabla \(G\) puede ser \(T\) o una coloración propia completa. El argumento se extiende a una cantidad de familias que crezca suficientemente despacio.

El teorema da inyecciones de casi toda la máscara activa en el complemento, con balances simultáneos de las tres proyecciones. Al estimar meramente las cardinalidades se vuelve a \(|A|\le n^2/2+o(n^2)\). Las inyecciones pueden reutilizar los mismos huecos en distintas familias. El punto pendiente es aprovechar la combinación de las permutaciones parciales o los colores de origen dispersos para impedir tal reutilización. No se ha deducido la imposibilidad de densidad positiva.

## 6. El error no se puede suprimir en todo tamaño

En la [tabla de cuatro permutaciones de orden diez](../../../notes/probe-matchings.md) hay 40 posiciones ocupadas y 120 rectángulos admitidos por la regla del apartado 1 con un solo tipo. El óptimo del emparejamiento fraccionario cuando cada vértice tiene capacidad uno, incluso sin cota individual adicional para las aristas, es
\[
                            49201/1231 < 40 .
\]
Los vectores enteros PRIMAL y DUAL del [verificador](verifica_giros_equilibrados.py) dan certificados en unidades de \(1/1231\). Sus sumas coinciden, las cargas primales en cada vértice son a lo sumo 1231 y las sumas duales sobre los cuatro vértices de cada arista son al menos 1231. En consecuencia, que haya 60 huecos y 40 posiciones ocupadas no basta por sí solo para obtener una familia de tamaño 40. Los certificados se encontraron con HiGHS y se comprueban con enteros sin llamar al optimizador.

El verificador también comprueba en 50 restricciones las cotas finitas de los pesos, la linealidad, la conservación de los cuatro papeles en una coloración voraz y el balance de las proyecciones. En las dos tablas iniciales comprueba la regularización sobre copias. Usa la semilla 81028506 y sólo la biblioteca estándar de Python. El comando para repetirlo desde esta carpeta es

~~~sh
python3 -B verifica_giros_equilibrados.py
~~~

[Salida conservada](verificacion_giros_equilibrados.txt). Estos ensayos no intervienen en el argumento asintótico.
