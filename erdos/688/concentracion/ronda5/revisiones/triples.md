# Revisión y extensión de triples

Dictamen favorable para [triples](../triples.md), §§1–5. La separación de las frecuencias por fila da la cota uniforme en (2), incluidas las bandas iniciales porque $x>1/3$. En el recorte de grados altos, el término diagonal de $\sum u_p^2$ cuesta a lo sumo $2MD$, y cada pareja distinta de puntos aporta a lo sumo dos. La norma cuadrática está normalizada en $n$, por lo que la raíz del producto de la cota de grado y el tercer momento da exactamente la potencia de $Y_1$. La identidad de Parseval en §4 cancela el factor $n$ del integral al aplicar Cauchy. La hipótesis de coeficientes no nulos es suficiente incluso para coeficientes no coprimos y dependientes de $n$. El paso por positividad para los recortes $Z_i$ conserva un factor controlado por $Y_0$ y otro por $Y_1$, como requiere la estimación. En §5 es importante proyectar las frecuencias de denominador pequeño en norma uno antes del uso de Cauchy. Las proyecciones por promedio en fibras y la inversión de Möbius justifican ese paso con la pérdida $\tau(r)^2$ indicada.

## 1. Subir el promedio de módulos

En (5) puede sustituirse $3-6/e$ por $(9-13/e)/5=0.84351345\ldots$. Para esta parte de la prueba elijamos la semilla con primos $n^u\le p\le n^v$, $1/e<u<v$ suficientemente próximos a $1/e$, y usemos [la mejora de la diagonal](../inversosPares_resena.md). Con sus parámetros $w$ y $\tau>w$ escogido tan cerca de $w$ como se desee queda
$$
 \widetilde Y=Y1_{d\le n^\tau},\qquad
 \|Y-\widetilde Y\|_1\ll n^{-\sigma},\qquad
 \|\widetilde Y\|_2^2\ll n^{2\tau}.
$$
La primera cota es (1) de [inversosPares](../inversosPares.md) con la diagonal mejorada directamente en $E=\{d>n^\tau\}$. La segunda se deduce de $\|Y\|_1=O(1)$. Así se reemplaza $Y_0$ en el razonamiento de §5, conservando el ahorro de potencia para los denominadores pequeños. Para los grandes se requiere $2\tau<1/3$ y $R\le n^{1-2\tau-\epsilon}$, suficientes por continuidad. La sustitución inicial de $f^2$ sigue teniendo coste $o(1)$ uniforme módulo por módulo.

## 2. Transferencia con un único término excepcional

Trabajemos en tres franjas contenidas en $[n^u,n^v]$ de masa separada de cero, con $u,v$ suficientemente cercanos a $c=1/e$. No se requiere cobertura. Escribamos $a=3v-1$, $b=1-2u$, $t=v/2+\epsilon$, donde $\epsilon>0$ es pequeño y fijo. Separamos $Y=Y_1+Y_H$ en grados $\le n^t$ y $>n^t$ respectivamente, como en triples §3. Allí se demuestra $\|Y_H\|_1\ll n^{2v-1}$.

Con $U=1$ en la mejora de la diagonal, cada franja diádica de grados $D<d\le2D$, $4\le D\le n^t$, aporta a $\|Y_1\|_2^2$ a lo sumo
$$
 \ll n^{2v-1}D^2+n^{3v-1}
 +n^{3v-1+(b-v)/4}D+n^{3v-1+b/2}/D.
$$
Para el último término, cuando $D$ es pequeño se usa también la cota trivial de la franja $O(D^2)$ por $\|Y\|_1\ll1$. Como $\min(D^2,n^{a+b/2}/D)\le n^{(2a+b)/3}$, resulta
$$
 \|Y_1\|_2^2\ll n^{\beta+o(1)},\qquad
 \beta=\max\{2v-1+2t,\ a,\ a+(b-v)/4+t,\ (2a+b)/3\}.
$$
En el límite $u=v=c$, $\epsilon=0$ domina $\beta=7c/2-1-(3c-1)/4$. Entonces
$$ 2v-1+\beta\longrightarrow (19c-7)/4<0.$$
De ahí que el argumento de sustitución de §4 de triples funcione con $Y_1$ en las tres variables, sin exigir el recorte más bajo $Y_0$. También se admiten cualesquiera recortes de pérdida $o(n)$ en $Y_1$. Para la primera sustitución si se recortan las tres variables se usa, como allí, la positividad y la sustitución en un factor mayorante $Y_1$ de otra coordenada.

Más precisamente, para $0\le Z_i\le Y_i$ y $\|Y_i-Z_i\|_1=o(1)$, sea $Z_{H,i}=Z_i 1_{d_i>n^t}$. Uniformemente para toda relación lineal no degenerada de triples se tiene
$$
 \boxed{\mathcal T(Z_1,Z_2,Z_3)=\mathcal T(I,I,I)+
 \mathcal T(Z_{H,1},Z_{H,2},Z_{H,3})+o(1).}
$$
En efecto, un factor alto y dos bajos cuestan $O(n^{2v-1+\beta+o(1)})$ por la norma uno del alto y Cauchy en los otros dos al fijar la primera variable. Dos factores altos y uno bajo cuestan $O(n^{4v-2+2t})=o(1)$ por la norma uno de cada alto y el máximo del bajo. El término con los tres altos se conserva exactamente.

## 3. Tamaño de los grados que pueden causar un exceso

Si los tres factores se recortan a grados $\le n^\lambda$ con $t<\lambda<(1-v)/2$, el término con tres altos es $o(1)$ también. En efecto la cota de triples §3 para el número de puntos de grado diádico $D>n^t$ es $O(n^v/D)$, de modo que la masa normalizada de los altos recortados es $O(n^{v+\lambda-1})$. Al usar dos normas uno y un máximo, el coste es $O(n^{2v+4\lambda-2})$. Se permite por tanto un recorte común próximo a $(1-1/e)/2=0.31606\ldots$ en lugar de $3/e-1=0.10363\ldots$. La exclusión de algún grado extremo es necesaria para un enunciado uniforme sin hipótesis de cobertura. Por ejemplo se pueden dedicar tres familias de primos de la parte superior de la franja a tres posiciones fijas en progresión aritmética. Basta que haya $\gg n^v/\log n$ primos en cada familia, y una sola terna aporta $\gg n^{6v-2}/\log^6 n$ a $\mathcal T$.
