# Una obstrucción en términos de composiciones de los emparejamientos

Borrador interno del 27 de diciembre de 2026. Para el problema 810 uso el modelo bipartito propio con conjuntos de filas y columnas identificados, por biyecciones fijas, con el mismo conjunto $X$ de tamaño $n$. El grafo es simple. La condición a evitar es un rectángulo de cuatro celdas ocupadas con dos colores iguales en una diagonal. El argumento funciona en cuanto hay una sola etiqueta por celda y cada color considerado proporciona el emparejamiento parcial que se indica abajo.

## Resultado

Fíjese $\delta>0$. En cada grafo escoja $m=m(n)$ colores distintos. Para cada uno de ellos escoja una permutación $s_i$ de $X$ que coincida con el color $i$ en, al menos, $\delta n$ filas. Es decir,

$$D_i=\{x\in X:(x,s_i x)\text{ está ocupada y tiene color }i\},\qquad |D_i|\ge\delta n.$$

Por ejemplo, puede extender arbitrariamente a una permutación cada emparejamiento de tamaño suficiente, sin pedir que las extensiones juntas formen un cuadrado latino. Las permutaciones de partida incluso pueden repetirse.

**Proposición.** Si $m\to\infty$ y todos los rectángulos completos son arcoíris, para toda sucesión $\epsilon_n\to0$ de reales no negativos se tiene

$$
\#\{(i,j,k,l)\in[m]^4:
 d(s_i s_j^{-1},s_k s_l^{-1})\le\epsilon_n\}=o(m^3),
\tag{1}
$$

donde $d(g,h)=|\{x:gx\ne hx\}|/n$ es la distancia de Hamming normalizada. Las composiciones actúan de derecha a izquierda. En particular la misma conclusión vale para la energía multiplicativa exacta. La estimación es uniforme en $n$, en las elecciones de permutaciones y en la razón $m/n$.

La restricción de concentración es sustancial incluso cuando sólo un subconjunto creciente de colores tiene estructura. Si un conjunto de $\Omega(m^2)$ productos $s_i s_j^{-1}$ se cubre por $O(m)$ bolas de radio $o(1)$, Cauchy–Schwarz contradice (1).

**Alcance.** Esto no decide 810. El resultado detecta la coincidencia de composiciones como aplicaciones en casi todas las posiciones. Las coincidencias en una fracción positiva pequeña de las posiciones y la ausencia de coincidencias son casos abiertos en esta vía.

## Cuadros auxiliares y el caso exacto

La herramienta externa para los cuadros es el [teorema 5 de Solymosi](https://arxiv.org/abs/1309.0133). Una parte de densidad positiva de $B^2$ en un grupo finito de orden tendiendo a infinito contiene un rectángulo no degenerado con productos iguales en diagonal. Intercambiando los ejes e invirtiendo el primer parámetro se obtiene la versión en que el valor en $(p,q)$ es $q p^{-1}$. Para un intervalo de potencias $B=\{g^0,\ldots,g^{h-1}\}$ distintas, vale el resultado con el mismo valor. Se aplica el teorema a las parejas $(j,-i)$ en $(\mathbb Z/(2h)\mathbb Z)^2$, para las celdas $(g^i,g^j)$. La igualdad de diferencias módulo $2h$ es exacta pues $|j-i|<h$. La densidad en el grupo nuevo es un cuarto de la original.

Supóngase de momento que $S$ es una familia de $M$ permutaciones distintas, con un color distinto asignado a cada una, y que $B$ es uno de los dos conjuntos anteriores en el grupo simétrico. Si $|SBB^{-1}|\le C M$, para cada $t\in S B B^{-1}$ y $x\in X$ forme un cuadro sobre $B^2$. La entrada $(p,q)$ está marcada si $s=t q p^{-1}\in S$ y $px\in D_s$. Representa la celda original $(px,t q x)$, de color $s$. Hay exactamente

$$|B|^2\sum_{s\in S}|D_s|$$

marcas entre todos los cuadros. En efecto, a cada $s,p,q$ corresponden $t=s p q^{-1}$ y $|D_s|$ opciones de $x$. Por promedio, un cuadro tiene densidad al menos $\delta/C$. Si $|B|$ crece, Solymosi da un rectángulo marcado con igual valor $q p^{-1}$ en una diagonal. Las dos filas del rectángulo no colapsan al volver a $X$, porque, en una misma columna parámetro, filas parámetro distintas exigen colores distintos y una celda tiene un solo color. Igual para las columnas. Resulta el rectángulo prohibido.

Para deducir de aquí la versión exacta basta [Tao, teorema 5.4](https://arxiv.org/abs/math/0601431), de (i) a (iv), aplicado a la familia de permutaciones y sus inversas. Cada permutación se repite a lo sumo $1/\delta$ veces. Energía $\Omega(m^3)$ da una subfamilia distinta $S$ de tamaño $\Omega(m)$ dentro de una traslación izquierda de un $K$-grupo aproximado $A$ de tamaño $\Theta(m)$, con $K$ acotado. Por [Breuillard, Green y Tao, teorema 2.10](https://arxiv.org/abs/1110.5008), hay en $A^4$ un grupo finito o intervalo de potencias $B$ de tamaño tendiendo a infinito, como se justifica abajo también para grupos locales. Por tanto $|SBB^{-1}|\le|A^9|=O(m)$. Queda probado el caso exacto.

### Solapamiento bibliográfico

El [argumento previo de Davis y Codex para productos en grupos arbitrarios](https://github.com/1337isnot1337/solved-conjectures/blob/cec7d68be58efa8ac2991f955173f16606833b22/research/erdos-burr-graham-sos-rainbow-four-cycle/ARBITRARY-GROUPS.md), fechado el 26 de noviembre de 2026 en el [hilo 879](https://github.com/1337isnot1337/solved-conjectures/issues/879), usa ya la idea de extraer una progresión con BGT, promediar en una potencia acotada y aplicar Hales–Jewett. El caso exacto anterior se deduce también de su resultado. Tras la extracción de Tao, con $S\subset gA$, tómense filas $p\in A$, columnas $q\in gA^2$ y etiquetas producto $q p^{-1}$. Para cada $x\in X$ se marca la celda si $s=q p^{-1}\in S$ y $px\in D_s$. Algún $x$ aporta densidad positiva por promedio. El teorema previo da el rectángulo y la unicidad de la etiqueta al regresar a $X$ evita colapsos.

El caso de errores de Hamming exige trabajo adicional. Para la reducción métrica de los dos primeros pasos hay antecedentes muy próximos en [Gowers y Long, apéndice A](https://arxiv.org/abs/1904.08732), en particular sus lemas A.4 y A.11. Incluyo las cuentas para explicitar las hipótesis y no presuponer resultados sobre dimensión métrica. La parte de separación, el cociente local y el control del error de las celdas están en los pasos 3 y 4. No atribuyo prioridad al caso exacto.

## Paso robusto 1. De energía a un conjunto de cocientes pequeño en distancia de Hamming

Supóngase por contradicción que el lado izquierdo de (1) es al menos $\kappa m^3$ a lo largo de una subsucesión con $\kappa>0$. Escribo $\epsilon=\epsilon_n+1/n$ para disponer de una escala estrictamente positiva. Las constantes implícitas pueden depender de $\delta,\kappa$ y, en los argumentos con una potencia fija, de su exponente. La distancia $d$ es biinvariante, en particular los errores de productos se suman.

Toda bola de radio $r=\delta/2$, incluso de centro arbitrario $g$, contiene a lo sumo $L=2/\delta$ índices de la familia. En efecto cada índice en la bola ocupa con su propio color al menos $\delta n/2$ celdas del gráfico de $g$, y estos conjuntos son disjuntos. Usaremos la misma cota para subfamilias, aun cuando los índices representen permutaciones repetidas.

Por cada par $(i,j)$ hay a lo sumo $Lm$ pares $(k,l)$ con $d(s_i s_j^{-1},s_k s_l^{-1})\le\epsilon$, fijando $l$ y usando la cota anterior. Por promedio, al menos $\beta m^2$ pares $(i,j)$ tienen al menos $\kappa m/2$ vecinos de este tipo, donde $\beta=\kappa/(2L)$. Háganse aristas estos pares en un grafo bipartito sobre dos copias de $[m]$. Un conjunto maximal de sus productos a distancias mutuas $>2\epsilon$ tiene tamaño a lo sumo $2m/\kappa$, porque las bolas de radio $\epsilon$ no comparten pares $(k,l)$. Por tanto se puede etiquetar cada arista por un elemento de un conjunto $P$ de $O(m)$ permutaciones, con error a lo sumo $2\epsilon$ respecto a su producto $s_i s_j^{-1}$.

Existe en la primera parte un conjunto $U$ de $\Omega(m)$ índices tal que entre cualesquiera dos de ellos hay $\Omega(m^3)$ recorridos de longitud cuatro. Para verlo, llámese mala una pareja ordenada con menos de $\theta m$ vecinos comunes, donde $\theta=\beta^2/128$. Si $W$ es la vecindad de un vértice aleatorio de la segunda parte, $\mathbb E|W|^2\ge\beta^2m^2$ y el número esperado de parejas malas en $W^2$ es a lo sumo $\theta m^2$. Para alguna elección de $W$ se tiene

$$|W|^2-64\,\#\{\text{parejas malas de }W^2\}\ge\beta^2m^2/2.$$

Retirando los elementos de $W$ que tienen más de $|W|/8$ parejas malas en $W$, quedan al menos $7|W|/8$ elementos. Cualesquiera dos de los restantes admiten al menos $3|W|/4$ vértices intermedios en $W$ con ambas parejas buenas. Para cada vértice intermedio se pueden elegir de forma independiente los dos vecinos en la segunda parte, con al menos $\theta m$ opciones para cada uno. Esto da el conjunto $U$.

Una cuádrupla de etiquetas $(p_1,p_2,p_3,p_4)$ de semejante recorrido de $i$ a $j$ satisface

$$d(s_i s_j^{-1},p_1p_2^{-1}p_3p_4^{-1})\le 8\epsilon.$$

Con $i,j$ fijos una cuádrupla de etiquetas deja a lo sumo $L^3$ opciones de vértices interiores, porque al recorrer una arista desde un extremo conocido la etiqueta determina el otro extremo hasta una bola de radio $2\epsilon$. Cada producto $s_i s_j^{-1}$ de $U$ recibe por tanto $\Omega(m^3)$ cuádruplas de etiquetas. Dos productos a distancia $>16\epsilon$ no comparten ninguna. Hay $O(m^4)$ cuádruplas en total, con lo que los cocientes $UU^{-1}$ se cubren por $O(m)$ bolas de radio $16\epsilon$. Aquí y en adelante escribimos un conjunto de índices también para sus permutaciones cuando tomamos productos.

## Paso robusto 2. Diferencias populares y control de todas las potencias fijas

Particione los $|U|^2$ pares según la bola elegida de la cubierta anterior. Por Cauchy–Schwarz hay $\Omega(m^3)$ cuádruplas con $d(u v^{-1},u' (v')^{-1})\le 32\epsilon$. Por biinvariancia esto equivale a $d((u')^{-1}u,(v')^{-1}v)\le32\epsilon$. Como cada primer par admite a lo sumo $Lm$ segundos pares, existe una constante $c>0$ tal que $\Omega(m^2)$ pares $(a,b)\in U^2$ tienen $a^{-1}b$ en el conjunto

$$
R=\{a^{-1}b:a,b\in U,\quad
\#\{(v,w)\in U^2:d(a^{-1}b,v^{-1}w)\le32\epsilon\}\ge c m\}.
$$

Reduciendo $c$ si hace falta, $R=R^{-1}$ y $1\in R$. Algún $u_0\in U$ satisface $u_0^{-1}S\subset R$ con $S\subset U$ de tamaño $\Omega(m)$. Por la cota de bolas de radio $r$ podemos reducir $S$ a una subfamilia de tamaño $\Omega(m)$ separada dos a dos por distancias $>r$. Asignamos a sus permutaciones sus colores originales.

Para cada entero fijo $k\ge1$, el conjunto $R^k$ se cubre por $O_k(m)$ bolas de radio $C_k\epsilon$, con $C_k$ fijo. Es la adaptación del argumento de [Tao, proposición 4.5](https://arxiv.org/abs/math/0601431). Fijemos $a_0,b_{k+1}\in U$. Para cada producto $r_1\cdots r_k$ escojamos independientemente $(b_i,a_i)\in U^2$ con $d(b_i^{-1}a_i,r_i)\le32\epsilon$. Hay al menos $(cm)^k$ elecciones. En la factorización

$$
 (a_0 b_1^{-1})(a_1 b_2^{-1})\cdots(a_k b_{k+1}^{-1})
$$

cada paréntesis se puede sustituir por uno de $O(m)$ centros con error $16\epsilon$. El producto de los centros aproxima $a_0 r_1\cdots r_k b_{k+1}^{-1}$ con error $[32k+16(k+1)]\epsilon$. Para cada lista de centros y los $r_i$ fijos hay a lo sumo $L^{2k}$ elecciones, pues el primer centro determina $b_1$ hasta $16\epsilon$, el primer $r_i$ determina $a_1$ hasta $32\epsilon$, y así sucesivamente. El mismo conteo por listas disjuntas da la cubierta, por ejemplo con $C_k=2[32k+16(k+1)]$.

## Paso robusto 3. Un cociente finito que es un grupo local

Fije $h=1024$. La parte de $R^{4h}$ a distancia $\le r/4$ de la identidad se cubre por un número **acotado independientemente de $m$** de bolas de radio $2C_{4h+1}\epsilon$. En efecto, sea $T$ un subconjunto ahí con distancias mutuas mayores que ese radio. Todos los productos $v t$ con $v\in u_0^{-1}S$ y $t\in T$ están en $R^{4h+1}$. Para $v$ fijo están separados por hipótesis y para $v$ distintos la distancia es $>r/2$. Luego $|S||T|=O(m)$ por el paso 2, así que $|T|=O(1)$. Tómese $T$ maximal.

En consecuencia existe una escala $\tau=\tau_n\to0$, con $\epsilon/\tau\to0$, para la que en $R^{4h}$ no hay distancias a la identidad en el intervalo $[\tau/10,10\tau]$. En detalle, si hay a lo sumo $J$ bolas, ensáyense las $J+1$ escalas $\epsilon^{j/(J+2)}$, $1\le j\le J+1$. Para $n$ grande, los intervalos están a distancia mucho mayor que el diámetro de las bolas y todos están dentro de $[0,r/4]$.

En $R^h$ definamos $x\sim y$ si $d(x,y)\le\tau$. Es una equivalencia pues la hipótesis implica $d(x,y)<\tau/10$ por el hueco aplicado a $x^{-1}y$. En el conjunto finito discreto $\Gamma=R^h/{\sim}$ definamos

$$[x]^{-1}=[x^{-1}],\qquad [x][y]=[z]\quad\text{si }z\in R^h\text{ y }d(xy,z)\le\tau.$$

El producto queda sin definir cuando tal $z$ no existe. El hueco se aplica también a $z^{-1}xy\in R^{3h}$, por lo que un producto definido tiene error $<\tau/10$. Cambiar representantes no altera existencia ni valor y el valor es único, por la desigualdad triangular. Cuando ambas asociaciones de tres clases están definidas, los representantes de sus resultados están a distancia $<2\tau/10$ del mismo producto de tres permutaciones originales. Son por tanto la misma clase. Identidad e inversos cumplen los axiomas directamente. Esto verifica [BGT, definición B.1](https://arxiv.org/abs/1110.5008).

Sea $V$ la imagen de $R$. Todos los productos de a lo sumo $h$ elementos de $V$ existen con cualquier asociación y son la clase del producto de representantes en $R$. Además $|V|\ge |S|=\Omega(m)$ y $|V^j|=O_j(m)$ para $j\le h$ por las cubiertas del paso 2, cuyas bolas tienen diámetro $o(\tau)$. El conjunto $A=V^2$ es un grupo aproximado según las definiciones 1.1 y 1.2 de BGT. En efecto, los productos de hasta 200 elementos de $A$ están definidos. Tomemos una familia maximal de traslaciones izquierdas disjuntas $wV$, $w\in V^4$. Hay $O(1)$ de ellas al estar dentro de $V^5$ y tener tamaño $|V|$ por cancelación de productos cortos. La maximalidad da $V^4\subset\bigcup_w w V^2$. Añadiendo a los $w$ sus inversos obtenemos el conjunto simétrico exigido dentro de $A^3$.

## Paso robusto 4. Extracción en el grupo local y regreso a las celdas

El teorema 2.10 de BGT proporciona en $A^4=V^8$ una nilprogresión por clases laterales de tamaño $\Omega(m)$, rango acotado y en forma $C$-normal con $C$ acotado. Según las definiciones 2.6 y 2.9 se trata de la preimagen de una nilprogresión $Q$ de lados $N_1,\ldots,N_d$ en un cociente local $W/H$, donde $H$ es un subgrupo finito genuino y $WH=HW=W$. El tamaño de la preimagen es $|H||Q|$ y

$$|Q|\le C\prod_{i=1}^{d}(2\lfloor N_i\rfloor+1).$$

En una subsucesión o bien $|H|\to\infty$, en cuyo caso tome $B=H$, o bien crece algún lado $N_i$. En este caso levantemos el generador correspondiente a $g\in W$. Las potencias $g^j$ para $0\le j\le\lfloor N_i/C\rfloor$ están en la preimagen y son distintas por la propiedad de inyectividad local de la definición 2.6(ii). Para precisar el levantamiento, por la construcción del cociente en el lema B.12 un producto definido en $W/H$ admite representantes en $W$ cuyo producto está en $W$. Cambiar estos representantes multiplica el producto por elementos de $H$ a ambos lados, lo que lo mantiene en $W$ por la normalización y $WH=HW=W$. Las operaciones necesarias están definidas porque $W^6$ está dentro del vecindario normalizador. Por inducción los productos de potencias de igual signo de longitud total a lo sumo $N_i$ se levantan con todas las asociaciones. Para $j\ge i'$ la identidad $g^j(g^{i'})^{-1}=g^{j-i'}$ se sigue por cancelación en el vecindario, e igual para diferencias negativas. Se obtiene así $B\subset V^8$ del tipo requerido en ambos casos.

Para cada $s\in S$ escriba $v_s=[u_0^{-1}s]\in V$. Estas clases son distintas. Para cada $p\in B$ elija un representante $\widetilde p\in R^8$ y para cada $t\in V^{17}$ un representante $\widetilde t\in R^{17}$, coherentes si hay solapamiento. Forme un cuadro sobre $B^2$ para cada $t\in V^{17}$ y $x\in X$. Marque $(p,q)$ si existe $s\in S$ tal que

$$
 t=v_s p q^{-1},\qquad
 \widetilde p x\in D_s,\qquad
 s\widetilde p x=u_0\widetilde t\widetilde q x.
$$

Fijados $p,q,s$ la primera ecuación determina $t$ y garantiza que $\widetilde t$ está a distancia $<\tau/10$ de $u_0^{-1}s\widetilde p\widetilde q^{-1}$. Por tanto la tercera ecuación excluye a lo sumo $\tau n/10$ opciones de $x$. La segunda permite al menos $\delta n$. No hay doble conteo porque, dados $p,q,t$, se recupera $v_s=t q p^{-1}$ por cancelación de productos cortos, y $s\mapsto v_s$ es inyectiva. Resultan al menos

$$ |B|^2|S|(\delta-\tau/10)n $$

marcas repartidas entre $|V^{17}|n=O(mn)$ cuadros. Algún cuadro tiene densidad acotada inferiormente por una constante positiva.

Aplique Solymosi en ese cuadro. Las dos celdas diagonales de igual $q p^{-1}$ dan el mismo $v_s$ y el mismo color. En una columna fija, dos parámetros $p$ distintos dan colores distintos por cancelación, y análogamente para dos columnas de una fila. El paso a las filas $\widetilde p x$ y columnas $u_0\widetilde t\widetilde q x$ no colapsa el rectángulo, por unicidad del color de una celda original. Obtenemos una contradicción y queda probado (1).

## Fuentes y comprobación

- [J. Solymosi, The (7,4)-conjecture in finite groups, teorema 5](https://arxiv.org/abs/1309.0133).
- [T. Tao, Product set estimates for non-commutative groups, proposición 4.5 y teorema 5.4](https://arxiv.org/abs/math/0601431).
- [E. Breuillard, B. Green y T. Tao, The structure of approximate groups, definiciones 1.1, 1.2, 2.6, 2.9 y B.1, teorema 2.10 y lema B.12](https://arxiv.org/abs/1110.5008).

El uso de grupos locales es deliberado. No se aplica directamente a los grupos simétricos crecientes un teorema métrico con hipótesis de dimensión uniforme. Las copias locales de Tao y BGT se obtuvieron con los comandos siguientes, ejecutados desde el directorio de esta nota.

```bash
curl -fLsS https://arxiv.org/pdf/math/0601431 -o sources/0601431.pdf
curl -fLsS https://arxiv.org/pdf/1110.5008 -o sources/1110.5008.pdf
pdftotext -layout sources/0601431.pdf sources/0601431.txt
pdftotext -layout sources/1110.5008.pdf sources/1110.5008.txt
```

La demostración es combinatoria y no depende de experimentos. No se ha comprobado exhaustivamente la prioridad bibliográfica.
