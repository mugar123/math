# Independencia máxima en el grafo de permutaciones marcadas

28 de diciembre de 2026. La construcción sólo trata la relajación del [grafo de permutaciones marcadas](../../../notes/marked-theta.md) sin límite de filas.

En \(G_q\) los vértices son \((\sigma,x)\) con \(\sigma\) una permutación de un alfabeto de tamaño \(q\) y \(x\) una letra. Dos vértices distintos \((\sigma,x),(\tau,y)\) son adyacentes si \(\sigma y=\tau x\).

**Proposición.** Para todo \(q\ge4\) y \(k\ge1\),
\[
                  \alpha(G_q^{\boxtimes k})=q^{2k}.
\]
En particular la capacidad de Shannon es \(q^2\). En una coordenada, los otros valores son \(\alpha(G_1)=1,\ \alpha(G_2)=2,\ \alpha(G_3)=6\).

## Construcción por árboles

Las fibras de \((\sigma,x)\mapsto (x,\sigma x)\) son cliques. Los productos de estas fibras particionan la potencia en \(q^{2k}\) cliques. Basta conseguir \(q^2\) vértices independientes en una coordenada y tomar su producto cartesiano.

Para \(x\ne y\) elegiremos conjuntos \(S_{xy}\) de dos letras con dos propiedades.

* Para cada \(x\), las aristas \(S_{xy}\) al variar \(y\ne x\) forman un árbol generador del alfabeto.
* Se cumple \(S_{xy}\cap S_{yx}=\varnothing\).

Para cada \(x,z\), orientamos las aristas del árbol de \(x\) desde la raíz \(z\) hacia las hojas. Definimos \(\sigma_{xz}x=z\) y para \(y\ne x\) ponemos \(\sigma_{xz}y\) igual al extremo hijo de la arista \(S_{xy}\). Cada vértice distinto de la raíz recibe una única arista, de modo que \(\sigma_{xz}\) es una permutación. En la familia de los \(q^2\) vértices \((\sigma_{xz},x)\), dos con la misma marca \(x\) tienen imágenes distintas en \(x\). Dos con marcas \(x\ne y\) satisfacen \(\sigma_{xz}y\in S_{xy}\) y \(\sigma_{yw}x\in S_{yx}\), imágenes necesariamente distintas.

Para \(q\ge5\), tomamos \(\mathbb Z/q\mathbb Z\) y la permutación de los residuos no nulos dada por
\[
 a_d=\begin{cases}-d&d=\pm1,\\d&d\ne\pm1.\end{cases}
 \qquad
 S_{x,x+d}=\{x+a_d,\ x+a_d+1\}.
\]
Para \(x\) fijo son las aristas del ciclo de paso uno salvo \(\{x,x+1\}\). La disyunción de \(S_{x,x+d}\) y \(S_{x+d,x}\) equivale a \(a_d-a_{-d}-d\notin\{0,1,-1\}\). La diferencia es \(d\) cuando \(d\ne\pm1\), y \(-3d\) cuando \(d=\pm1\). Ambas posibilidades valen para todo \(q\ge5\).

Para \(q=4\), dados \(x,y\) distintos completamos a la única permutación par \((x,y,z,w)\) del alfabeto ordenado \((0,1,2,3)\). Usamos \(S_{xy}=\{x,z\}\). Al fijar \(x\), las tres permutaciones posibles son rotaciones cíclicas en las últimas tres posiciones, de forma que las aristas forman una estrella. La permutación \((y,x,w,z)\) es par, luego \(S_{yx}=\{y,w\}\).

## Número de permutaciones empleadas

En esta construcción para \(q\ge5\) las \(q^2\) permutaciones son distintas. En efecto, una permutación marcada en \(x\) debe enviar \(x+1\) a \(\{x-1,x\}\). Si además se marca en \(u\ne x\), debe cumplirse \(u\in\{x+1,x+2\}\), pues para los demás \(u\ne x\) se tiene \(S_{u,x+1}=\{x+1,x+2\}\). Aplicando el mismo argumento en \(x-1\), cuya imagen pertenece a \(\{x+1,x+2\}\), se necesita \(u\in\{x-1,x-2\}\). Son condiciones incompatibles.

En \(q=4\), cada permutación con \(z=x\) fija \(x\) y permuta cíclicamente las otras tres letras. Las demás son ciclos de longitud cuatro, pues el cambio de raíz de \(x\) a \(z\) intercambia los valores \(x,z\) en la permutación anterior. Cada ciclo de longitud cuatro aparece con dos marcas. Para comprobarlo, si el ciclo es \((x\,y\,z\,w)\), la marca \(x\) es válida precisamente cuando la lista \((x,y,z,w)\) es par, ya que el ciclo de los otros tres al eliminar \(x\) debe ser \(y\mapsto z\mapsto w\mapsto y\). Al rotar una posición cambia la paridad. Se usan por tanto diez permutaciones.

Por ello las potencias cartesianas de estas familias tampoco resuelven el problema con un límite lineal de filas. Si \(N=q^k\) y se conservan \(O(N)\) permutaciones del producto, se conservan a lo sumo \(O(N)\) marcas para \(q\ge5\) y \(O(N^{3/2})\) para \(q=4\).

## Alfabetos pequeños

Para una familia independiente cualquiera definimos \(S_{xy}\) como el conjunto de imágenes de \(y\) en las permutaciones marcadas en \(x\). Se mantiene la disyunción con \(S_{yx}\) si \(x\ne y\). Si hay \(q\) permutaciones marcadas en \(x\), sus imágenes en \(x\) recorren el alfabeto, por lo que \(|S_{xy}|\ge2\) para todo \(y\ne x\). Para \(q=2\) esto elimina cualquier otra marca. La cota dos se alcanza marcando las dos letras en la identidad.

Para \(q=3\), si la familia tiene más de seis vértices, alguna letra \(x\) tiene tres marcas y las otras \(y,z\) tienen a lo sumo dos cada una, pues \(|S_{yx}|,|S_{zx}|\le1\). Deben tener dos cada una. Las dos permutaciones marcadas en \(y\) coinciden en \(x\) y discrepan en \(y\), luego discrepan también en \(z\). Así \(|S_{yz}|=2\), y simétricamente \(|S_{zy}|=2\), imposible. Para llegar a seis, en \(\mathbb Z/3\mathbb Z\) tomamos para cada \(x\) las dos permutaciones marcadas en \(x\) que envían \(x+1\) a \(0\). Las imágenes de \(x-1\) siempre pertenecen a \(\{1,2\}\), lo que verifica la independencia. El caso \(q=1\) es inmediato.

## Verificación

El [programa determinista](verifica_marcadas.py) comprueba por pares todos los vértices construidos para \(1\le q\le32\) y halla por búsqueda exhaustiva el máximo para \(q\le3\). Se ejecuta con

~~~sh
python3 -B verifica_marcadas.py
~~~

[Salida conservada](verificacion_marcadas.txt). No intervienen semillas aleatorias.
