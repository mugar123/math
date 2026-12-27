# Liberar primos entre un cuarto y la mitad

Prueba escrita de Intervalos. Complementa [parejas.md](parejas.md), [ternas.md](ternas.md) y [margen.md](margen.md). No se ha formalizado en Lean.

## 1. Resultado

Sea $\rho$ la función de Dickman. Fijemos $L=\log n$, $b=\lceil n/2\rceil$ y

$$\kappa=\frac{502}{625}=0.8032,\qquad u=\rho^{-1}(\kappa/L),\qquad y=n^{1/u}.$$

Para todo $n$ suficientemente grande existe una cobertura por una clase de cada primo $y<p\le n$, incluso exigiendo que cada primo $y<p\le n/4$ use la clase del centro $b$. Por tanto

$$\boxed{\displaystyle \varepsilon_n\ge\frac{1}{\rho^{-1}(0.8032/\log n)}.}$$

Los resultados externos y sus hipótesis se especifican en las tres notas enlazadas. Usamos únicamente la construcción de parejas, la sustitución cuantitativa de funciones de von Mangoldt y la estimación (9) de recuento en progresiones, respectivamente. No dependemos de las constantes de extracción de ternas de aquellas notas.

## 2. Qué debe hacer el emparejamiento

Partimos de las clases del centro para $y<p\le n/2$. Escribimos

$$J=(n/4,n/2],\quad H=\{h\in\mathbb Z:0<|h|\le n/8,\ 6\mid h,\ |h|\text{ es }y\text{-liso}\},\quad t=\kappa/24.$$

Por (9) de margen, $|H|=(t+o(1))n/L$. Sea $A$ un subconjunto de los primos de $J$. Permitimos cambiar las clases de los primos de $A$. Al retirarlas quedan por cubrir los huecos lisos originales y a lo sumo dos puntos $b\pm p$ por cada $p\in A$, pues $2p>n/2$. Cuando $p,p-h,p+h$ son primos, con $p\in A$ y $h\in H$, la clase de $b+h$ para $p$ cubre el punto interior $b+h$ y los dos exteriores $b-(p-h),b+(p+h)$ si estos están en el intervalo. Solo contaremos un extremo cuando su distancia esté en $J$, y en ese caso exigiremos que dicha distancia pertenezca a $A$. Definimos

$$k(p,h)=1_J(p-h)+1_J(p+h).$$

En el borde de $[1,n]$ podemos contar un punto ficticio de distancia $n/2$ en el lado que no lo contenga. Cubrir una lista ampliada es suficiente. Cada par $(p,h)$ se representa por una arista con un vértice para el primo que escoge clase, uno para el desplazamiento interior y un vértice por cada extremo aprovechado. Las tres copias de $A$ para primo, extremo izquierdo y extremo derecho son independientes como conjuntos de vértices. Un emparejamiento de estas aristas ahorra exactamente $\sum (1+k(p,h))$ obligaciones distintas de la lista. Si no se usa un primo de $A$ para una arista, puede escoger la clase del centro.

Demostraremos que se puede elegir $A$ de tamaño $(t+o(1))n/L$ y obtener

$$\sum_{\mathrm{emparejamiento}}(1+k(p,h))\ge (5t/2-o(1))n/L. \tag{10}$$

Al descontar las dos obligaciones creadas por cada primo de $A$, el ahorro neto es $t/2=\kappa/48$ en el coeficiente. Ningún interior usado aquí tiene distancia mayor que $n/8$, y los exteriores no son lisos.

## 3. Pesos de las progresiones de tres primos

Primero se consideran todos los $p\in J$, $h\in H$ tales que $p,p-h,p+h$ son primos, sin imponer $A$. No exigimos que los dos extremos pertenezcan a $J$. Sea $w=L^{512}$ y sean $B_w$ y $\Lambda'$ los pesos de Cramér y de primos con logaritmo de [ternas.md](ternas.md). Escribimos

$$\mathfrak S_w(h)=\prod_{\ell\le w}(1-1/\ell)^{-3}(1-\nu_h(\ell)/\ell),\qquad
a(p,h)=\frac{\Lambda'(p)\Lambda'(p-h)\Lambda'(p+h)}{\mathfrak S_w(h)}.$$

Aquí y en lo que sigue $\ell$ recorre primos y $\nu_h(\ell)$ cuenta las clases de $0,h,-h$ módulo $\ell$. Como $6\mid h$, se tiene $\mathfrak S_w(h)\gg1$ uniformemente, según la sección 4 de ternas. Así $0\le a(p,h)\le C L^3$ para una constante fija $C$.

Para un papel $i\in\{-1,0,1\}$ escribimos $q=p+ih$. Sean

$$d_i(q)=\sum_{h\in H,\ q-ih\in J}a(q-ih,h),\quad
d_H(h)=\sum_{p\in J}a(p,h),\quad
\ell_i(s)=\left|\{v\in[-1/8,1/8]:1/4<s-iv\le1/2\}\right|,$$

con longitud real en la última definición. Necesitamos los siguientes enunciados, donde $q$ en las sumas recorre únicamente los primos de $J$.

$$\sum_{h\in H}|d_H(h)-n/4|=o(n^2/L), \tag{11}$$
$$\sum_{q\in J}|d_i(q)-n(\kappa/6)\ell_i(q/n)|=o(n^2/L). \tag{12}$$

El error de (11) se obtiene sumando contra cualquier máscara de $h$ acotada por uno, en especial el signo de la discrepancia. Por la sección 3 de ternas se sustituyen los tres factores $\Lambda'$ por $B_w$ con error $o(n^2/L)$. Las formas $p,p-h,p+h,h$ siguen siendo dos a dos independientes. En la reducción al grupo cíclico se levanta $h$ en $[-n/8,n/8]$, también para desplazamientos negativos, y $p$ en $J$. Como $N>10n$ no se introducen soluciones espurias. Para aplicar el teorema 1.1 de Teräväinen a los soportes, basta partir $(n/8,5n/8]$ en un número fijo de intervalos de longitud proporcional a $n$ y no mayor que su extremo izquierdo, y sumar las respectivas cotas. El factor $1/\mathfrak S_w(h)$ está acotado y se incluye en la máscara de $h$. Para cada $h$ fijo, la estimación (7) de ternas aplicada a $p\in J$ y a los desplazamientos $0,\pm h$ da $|J|\mathfrak S_w(h)+o(n)$ con error uniforme, por inclusión y exclusión sobre $p$. Tras dividir resulta (11).

Para (12), conservamos el factor $\Lambda'(q)$ multiplicado por una máscara arbitraria acotada por uno y sustituimos solo los otros dos. Para $q\in J$ primo fijo, los desplazamientos restantes tienen la forma $q+ah,q+ch$ con $a,c$ distintos no nulos en $\{-2,-1,1,2\}$. La estimación necesaria es

$$\sum_{h\in H,\ q-ih\in J}\frac{B_w(q+ah)B_w(q+ch)}{\mathfrak S_w(h)}
=\frac{\kappa n}{6L}\ell_i(q/n)+o(n/L), \tag{13}$$

uniformemente en $q$. Al multiplicar por $\log q=L+O(1)$ se obtiene $n(\kappa/6)\ell_i(q/n)$ como término principal. Sumar contra el signo de la discrepancia y usar el teorema de los números primos da (12).

## 4. Cancelación local en (13)

Los factores en 2 y 3 del cociente de (13) valen uno, ya que $6\mid h$. Para $5\le\ell\le w$, $q>\ell$ y las dos raíces de $q+ah,q+ch$ módulo $\ell$ son distintas y no nulas. El factor vale

* 1 si $h=0\pmod\ell$,
* 0 en las dos raíces,
* $(\ell-1)/(\ell-3)$ en las restantes $\ell-3$ clases.

Su promedio exacto es uno. Lo escribimos $c_\ell(1-r_\ell(h))$ con $c_\ell=(\ell-1)/(\ell-3)$, $r_\ell$ igual a 1 en las raíces, $2/(\ell-1)$ en cero y cero en el resto. Así $0\le r_\ell\le1$, su media es $g_\ell=2/(\ell-1)$ y $c_\ell=(1-g_\ell)^{-1}$.

Damos los detalles para promediar el producto sin requerir equidistribución en módulos enormes. Tomemos un intervalo fijo de desplazamientos positivos o negativos $nI_0$ dentro de $[-n/8,n/8]$, de longitud real $n|I_0|>0$. Para cualquier constante fija $D$ y cualquier producto $d\le w^D$ de primos distintos de $[5,w]$ se tiene

$$\sum_{h\in H\cap nI_0}\prod_{\ell\mid d}r_\ell(h)
=\frac{\kappa n|I_0|}{6L}\prod_{\ell\mid d}g_\ell\left(1+O_{D,I_0}(L^{-1+o(1)})\right). \tag{14}$$

En efecto, la prueba de (9) de margen no usa el límite numérico $0.80$ para $\kappa$ de las secciones posteriores de aquella nota. Vale para cualquier $\kappa$ fijo positivo y para cualquier potencia fija de $L$ en el módulo $6d$, aumentando $A$ en la primera estimación de arcos mayores de Harper a un valor mayor que $512D+10$. El segundo error se mantiene por $d=L^{O_D(1)}$. Cada condición en $h\bmod d$ da una clase módulo $6d$ con la restricción $6\mid h$. Se suman con pesos no negativos y se utiliza el teorema chino del resto. Los intervalos que tocan cero requieren solo el prefijo no nulo.

Dividamos los primos en bloques $w^{2^{-j-1}}<\ell\le w^{2^{-j}}$, $j\ge0$, descartando los menores de 5. Por Mertens cada bloque tiene $\sum g_\ell\le C_0$ para una constante absoluta, incluso los últimos bloques de tamaño acotado. En cada bloque sea $P_j=\prod(1-r_\ell)$, sea $U_j$ la suma de inclusión y exclusión truncada en orden par $k_j=2(K+j)$, y sea $E_j$ el sumando simétrico elemental no negativo de orden $k_j+1$. Para $K$ fijo grande, Bonferroni da $0\le P_j\le U_j$ y $U_j-P_j\le E_j$. Sigue que

$$\prod U_j-\sum_j E_j\prod_{l\ne j}U_l\le\prod P_j\le\prod U_j.$$

En cada término de ambas expansiones el módulo está acotado por $w^{D}$, con $D=\sum_{j\ge0}(k_j+1)2^{-j}<\infty$ dependiente solo de $K$. Podemos así aplicar (14) término a término. El error relativo al factor $\kappa n|I_0|/(6L)$ tras multiplicar por $\prod c_\ell$ es

$$\ll_{K,I_0} L^{-1+o(1)} (1+O(\log\log w))\prod_{5\le\ell\le w}c_\ell(1+g_\ell)=o(1),$$

por Mertens y porque el número de bloques no vacíos es $O(1+\log\log w)$. Los términos principales son las mismas expresiones con $r_\ell$ reemplazados por sus medias $g_\ell$. Cada $\prod_{\ell\text{ en bloque}}(1-g_\ell)$ está acotado inferiormente por $\exp(-2C_0)$ y el valor de $E_j$ es a lo sumo $C_0^{k_j+1}/(k_j+1)!$. Por tanto los dos extremos, normalizados por $\prod c_\ell$, difieren de 1 en una cantidad que tiende a cero con $K$, uniformemente en el número de bloques. Primero hacemos $n\to\infty$ y después $K\to\infty$.

Queda probado el promedio con masa límite $\kappa |I_0|/6$ tras normalizar por $L/n$, uniformemente en $q$ para cada intervalo fijo. Como los pesos son no negativos, por encaje en una malla finita de paso arbitrariamente pequeño se obtiene error absoluto $o(1)$ uniforme incluso en intervalos variables. Esto da (13) y termina (12).

## 5. Elección aleatoria y coloración

Seleccionamos independientemente cada primo de $J$ para $A$ con probabilidad $\alpha=4t=\kappa/6$. Retenemos un par $(p,h)$ si $p$ y los $k(p,h)$ extremos de $J$ han sido seleccionados. Lo ponderamos entonces por

$$a'(p,h)=\alpha^{-k(p,h)}a(p,h).$$

En un vértice de $A$ en cualquiera de sus tres papeles, condicionando a su selección, el grado ponderado esperado es el grado $d_i$ original, pues quedan $k(p,h)$ selecciones independientes para cada arista. En un vértice $h\in H$ es $\alpha d_H(h)$, pues hacen falta $1+k(p,h)$ selecciones.

Esas esperanzas describen los grados salvo un error absoluto total $o(n^2/L)$ en alguna realización. En efecto, cada sumando pesa $O(L^3)$. Para $h$ fijo y $p$ variable, los únicos términos dependientes comparten al menos uno de $p,p-h,p+h$, lo que da a lo sumo nueve posibilidades de otro $p$ por cada término. Para $q$ y el papel $i$ fijos, condicionando a su selección, los otros dos primos son $q+ah,q+ch$ con coeficientes no nulos, y compartir uno de ellos da a lo sumo cuatro posibilidades para otro $h$. Así la varianza en cualquier vértice es $O(n L^6)$, incluyendo la varianza condicionada en un vértice de $A$. Sumando las desviaciones absolutas esperadas en $O(n/L)$ vértices se obtiene $O((n/L)\sqrt n L^3)=o(n^2/L)$. Las sumas sobre $A$ de cada una de las tres funciones acotadas $\ell_i(q/n)$ y de 1 difieren de $\alpha$ veces su suma completa en $o(n/L)$ con probabilidad tendente a uno por la misma estimación de varianza para variables independientes. Por Markov podemos fijar una elección con todas esas propiedades.

En esta elección, $|A|=(t+o(1))n/L$. Por (11) y (12), los grados ponderados para $h$ tienen valor objetivo $\alpha n/4=tn$ y los de las tres copias de $q\in A$ tienen valor objetivo $n\alpha\ell_i(q/n)\le tn$, con discrepancia absoluta total $o(n^2/L)$. La suma de los grados de las tres copias de $A$ cuenta las aristas con sus beneficios $1+k$. La integral de $\ell_0$ en $[1/4,1/2]$ vale $1/16$, y la de cada $\ell_{\pm1}$ es

$$\int_{-1/8}^{1/8}(1/4-|v|)\,dv=3/64.$$

En consecuencia,

$$\sum_{p,h}(1+k(p,h))a'(p,h)
=\left(\alpha^2(1/16+2\cdot3/64)+o(1)\right)n^2/L
=(5t^2/2+o(1))n^2/L. \tag{15}$$

Convertimos los pesos en aristas simples, cada una de ellas elegida independientemente con probabilidad $a'(p,h)/(C' L^3)$ para una constante fija $C'$ suficientemente grande. Escribamos $D=tn/(C'L^3)$. Los grados esperados tienen suma de excesos sobre $D$ de orden $o(Dn/L)$ y la suma esperada de los beneficios es $(5t/2+o(1))Dn/L$. La misma estimación de desviaciones por Cauchy de la sección 6 de parejas da una realización con error total $o(Dn/L)$ en los grados de los vértices de $A$ y $H$. El beneficio queda controlado por los grados de las tres copias de $A$. Eliminando aristas en vértices con grado mayor que $\lceil D\rceil$ se pierden $o(Dn/L)$ aristas, de beneficio a lo sumo tres cada una.

Si falta un extremo porque está fuera de $J$, completamos el tamaño de la arista hasta cuatro con un vértice privado por cada papel ausente. El codegrado es a lo sumo uno porque dos formas distintas entre $p,h,p-h,p+h$ determinan $p,h$ sobre los racionales. Los vértices privados tienen grado uno y se añaden después de controlar el exceso. Para pasar a un hipergrafo regular usamos la construcción de parejas con cuatro copias de índices por bloque en lugar de tres. Precisamente, tomamos $4B$ copias del hipergrafo con $B>\lceil D\rceil$ primo mayor que tres, indexadas por $(j,s)$, $0\le j\le3$, $s\bmod B$. Para cada vértice con déficit $b'$ añadimos aristas entre sus copias $(j,s+jr)$, $0\le j\le3$, para todo $s\bmod B$ y $0\le r<b'$. Se conserva codegrado uno ya que todas las diferencias no nulas entre índices $j$ son invertibles. Por el teorema de Pippenger–Spencer, citado en parejas, hay una coloración de las aristas en $(1+o(1))D$ emparejamientos. En una copia fija retenemos solo sus aristas originales y promediamos el beneficio sobre los colores. De (15) resulta (10).

## 6. Cierre del margen

La lista que aún debemos cubrir tiene tamaño a lo sumo

$$(\kappa+2t-5t/2+o(1))n/L=(\kappa-\kappa/48+o(1))n/L.$$

Incluye todos los lisos originales de distancia mayor que $n/8$, con independencia de que alguna clase añadida ya los haya alcanzado. Podemos, por tanto, aplicar la construcción de parejas con cualquier

$$\kappa-\kappa/48-1/2<m<\frac{\kappa}{2+\kappa}.$$

El margen entre los extremos es $\frac{\kappa}{2+\kappa}-\frac{47\kappa}{48}+\frac12=23/365000>0.000063$ por aritmética racional. En la sección 5 de parejas escogemos el peso de masa $M>\kappa-\kappa/48-1/2$, aproximando $m$ por debajo. Todas sus distancias son al menos $(1/2-m/\kappa)n>n/8$. El emparejamiento usa primos mayores que $n/2$, disjuntos de los ya usados. El coeficiente de primos libres requerido para todas las obligaciones es a lo sumo $\kappa-\kappa/48-M+o(1)<1/2$ con margen fijo. Esto termina la construcción.

La cota anterior mejora el coeficiente dentro de la inversa de Dickman. El orden de la cota inferior sigue siendo $\log_3 n/\log_2 n$. La construcción no da un exponente positivo fijo.
