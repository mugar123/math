# C · Verificación del relleno y una elección explícita

28 de diciembre de 2026. **Dictamen favorable** a la [propuesta del relleno de D](../d/relleno.md), SHA-256 `268a2c6bb7721c1f06639b2887e987428df57a0f25046ec6455529ef2e74496c`. La separación uniforme para máscaras altas auténticas sigue abierta. En los apartados 2 y 3 doy un control de diseño que distingue esta propuesta del ensayo cuadrático de [A](../a/informe.md).

## 1. Comprobaciones independientes

Conservo la notación de D. Para $`U=1_{\{D\gt0\}}`$, $`G=D-U`$, $`Z=1-U`$, $`0\le h\le Z`$ e $`Y=U+h`$, el exceso en un sitio de $`U`$ es al menos $`G+d`$. En un sitio de $`Z`$ se cumple $`(d-1)_+\ge h(d-1)`$ incluso para $`d=0`$. Así $`W/n\ge w+E Yd-E h`$. Como la masa recíproca pequeña tiende a $`a`$, la alta tiende a $`b`$ y $`E U=b-w+o(1)`$, expandir el grado pequeño en fases da R2. El error es uniforme al ser $`0\le Y\le1`$. Para R3, si no hubiera ningún par de constantes $`\tau,\eta\gt0`$, tomando ambas $`1/k`$ se podrían elegir tamaños crecientes con $`w\le1/k`$ y $`C(U)\ge ab-1/k`$. Esto explica el paso a sucesiones.

El [teorema 3.4 de Sion](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-s.pdf) es aplicable a la caja y al producto de discos con simetría conjugada porque son compactos convexos reales y el funcional es continuo y afín por separado. Con $`L=1-a`$ el mínimo de $`h(V+L)`$ en un sitio libre es $`-(-V-L)_+`$. R4 y ambos extremos de R5 son correctos.

El funcional de D2 para $`\sigma=G`$ es $`C(U)-Lw+o(1)`$ porque $`G-h=D-Y`$ y $`\mathcal B(D)=o(1)`$. Esto basta para la transferencia. Mantener el supremo en $`\sigma`$ sería un objetivo más fuerte. El recorte de [C3](revision_a.md) vale para el término con $`G`$, y para el descuento sobre $`Z`$ basta la cota de segundo momento de la onda por gran criba.

## 2. Un solo peso computable a partir de la máscara

Para cualquier indicadora $`U`$, con independencia de su procedencia, sea $`\Lambda=\{j/p:p\in P,\ 1\le j\lt p\}`$. Defino

```math
 A^2=\sum_{t\in\Lambda}|\widehat U(t)|^2,\qquad
 f(x)=\sum_{t\in\Lambda}\widehat U(t)e(tx),\qquad
 \Psi(y)=y_+^2-(y-1)_+^2.
```

La onda $`f`$ es real y solo usa la máscara y las frecuencias. Propongo como prueba preliminar

```math
 h=Z\min\{1,(-f-bL)_+\},\qquad
 C(U)\le ab+\frac{A^2-ab^2-E Z\Psi(-f-bL)}{2b}+o(1).
 \tag{CR1}
```

En efecto, $`\mathcal B(U+h)`$ es a lo sumo la suma de $`b\sum_{p,j}1/p^2`$ y $`b^{-1}\sum_{t\in\Lambda}|\widehat{U+h}(t)|^2`$, dividida por dos. El primer término antes de dividir es $`ab+o(1)`$ y el segundo se estima usando

```math
 \sum_{t\in\Lambda}|\widehat{U+h}(t)|^2
 \le A^2+2E(h f)+E h^2+o(1).
```

Aquí el término mixto es exacto y el cuadrático usa la gran criba para frecuencias separadas por $`n^{-2u}`$, con $`2u\lt1`$. Más explícitamente, si $`T`$ sintetiza las ondas de $`\Lambda`$ con producto escalar $`E`$ en los sitios, la matriz $`T^*T-I`$ tiene suma de módulos en cada fila $`O(n^{2u-1}\log n)=o(1)`$ por suma geométrica y ordenación por distancias. El mínimo en $`0\le h\le Z`$ de $`h^2+2h(f+bL)`$ es precisamente $`-Z\Psi(-f-bL)`$, con la elección indicada.

Por tanto basta acotar $`A^2-E Z\Psi(-f-bL)`$ estrictamente por debajo de $`ab^2`$ en las máscaras genuinas con $`w\to0`$. Este certificado sacrifica parte de la información de $`\mathcal B`$ al mayorarla por una cuadrática. Su fallo no refuta R3. La onda $`f`$ de CR1 **no tiene por qué cumplir** el tope de coeficientes de R4. Su función es construir un peso admisible.

## 3. Contraste en la máscara artificial que satura la prueba de A

Sortear independientemente una clase uniforme $`z_p`$ por primo de $`P`$ y formar $`d=\sum_{p\in P} X_{p,z_p}`$, $`a_n=\sum_{p\in P}1/p`$. Tomar $`U(x)=\zeta_x 1_{\{d(x)=0\}}`$, con $`\zeta_x`$ Bernoulli independientes de media $`be^a\lt1`$, independientes también de las clases. Esta es la máscara artificial de [A](../a/informe.md).

Con probabilidad tendente a uno sobre estos sorteos,

```math
 A^2=ab^2+o(1),\qquad \mathcal B(U)=ab+o(1),\qquad
 C(U)\le ab-\frac{be^{-a}a^2}{4}+o(1).
 \tag{CR2}
```

La última cota usa solamente $`U`$ para escoger el peso. Las clases que intervinieron en el sorteo sirven para verificarlo.

**Prueba de la proyección.** Sea $`b_n=be^a\prod_p(1-1/p)=b+o(1)`$. Por independencia de los $`\zeta_x`$, sustituirlos por su media cuesta en esperanza a lo sumo $`\#\Lambda/n=o(1)`$ en la suma de cuadrados del error espectral. Queda el producto

```math
 b_n\prod_{p\in P}\left(1-\frac1{p-1}
                      \sum_{j=1}^{p-1}e(j(x-z_p)/p)\right).
```

Su término constante tiene proyección de norma $`o(1)`$ por la misma estimación del Gram añadiendo la frecuencia cero. Los términos lineales son las ondas de $`-b(d-a_n)`$ salvo un error de norma dos $`o(1)`$ en los coeficientes, pues $`b_np/(p-1)=b+o(1)`$ uniformemente y $`\sum_{p,j}p^{-2}=O(1)`$.

Los términos restantes corresponden a productos $`m`$ de al menos dos primos distintos de $`P`$. Para cada $`m`$ aparecen las frecuencias $`h/m`$ con $`1\le h\lt m`$ y $`(h,m)=1`$, cada una una vez por el resto chino. Sus coeficientes tienen módulo $`b_n/\varphi(m)`$. Son ortogonales en la esperanza de las fases porque corresponden a caracteres distintos del vector de residuos sorteados. Basta acotar

```math
 \sum_m \frac{b_n^2}{\varphi(m)^2}
 \sum_{p\in P}\sum_{j=1}^{p-1}
 \sum_{\substack{1\le h\lt m\\(h,m)=1}}
 \left|E\,e\big((h/m-j/p)x\big)\right|^2 .
```

Para $`m,p`$ fijos ninguna diferencia es entera. Escribamos $`r=\mathop{\mathrm{mcm}}(m,p)`$. Si se completan ambas rejillas y se excluye el cero de las diferencias, cada $`k/r`$, $`1\le k\lt r`$, aparece $`mp/r`$ veces, ya que el homomorfismo diferencia es sobreyectivo. Por suma geométrica,

```math
 \sum_{k=1}^{r-1}\min\{1,(2n\|k/r\|)^{-2}\}\ll r/n .
```

Para $`r\le n`$ basta sumar los recíprocos de cuadrados. Para $`r\gt n`$ se separan los $`O(r/n)`$ términos de menor distancia y se suma la cola. Así el coste total es

```math
 \ll \frac{\sum_{p\in P}p}{n}\sum_m\frac{m}{\varphi(m)^2}
 \le \frac{n^{2u}}n\prod_{p\in P}\left(1+\frac{p}{(p-1)^2}\right)
 =o(1).
```

Por Markov y $`\|T^*T-I\|=o(1)`$ se obtiene en probabilidad

```math
 \widehat U(j/p)=-b\,e(-jz_p/p)/p+o_{\ell^2(\Lambda)}(1),
 \qquad f=-b(d-a_n)+o_{L^2(E)}(1).
```

Esto prueba las dos primeras estimaciones de CR2, aplicando Cauchy al error para $`\mathcal B`$.

**Ganancia.** La función $`\Psi`$ es 2-Lipschitz. Por tanto

```math
 E Z\Psi(-f-bL)=E Z\Psi(b(d-1))+o(1)
 \ \ge\ b^2 E1_{\{d=2\}}+o(1)
```

porque $`Z=1`$ si $`d=2`$ y $`b\lt1`$. Por el producto de las funciones generadoras de las Bernoulli, la esperanza de esa última proporción es $`e^{-a}a^2/2+o(1)`$. Cambiar una sola clase puede moverla a lo sumo $`2/p+2/n`$. La suma de los cuadrados de esas cotas tiende a cero y, exponiendo las clases de una en una, acota la varianza por ortogonalidad de las diferencias de martingala. Resulta CR2 por CR1. La corrección recupera así un margen fijo en un ejemplo que saturaba el criterio anterior. No se afirma que la máscara del sorteo provenga de progresiones altas.

## 4. Certificado iterado y versión conjunta de D

**Precisión.** Para el coste convexo de R1, en cada iteración la onda de fase de $`Y_j`$ es un maximizador incluso cuando se toma coeficiente cero donde se anula la transformada. La norma al cuadrado de $`V_j+L`$ es a lo sumo $`a+(1-a)^2+o(1)=1-a(1-a)+o(1)\lt1`$. La cota es simultánea por el Gram con frecuencia cero. Para $`\alpha=T^{-1/2}`$, la desigualdad de proyección deja a lo sumo $`(1+T\alpha^2)/(2\alpha T)=1/\sqrt T`$. Se toma como comparador el minimizador para la onda promedio, admisible por convexidad. Así se certifica el intervalo entre el coste de la media de los pesos y el valor dual de la media de las ondas, sin afirmar que el último iterado lo logre.

**Tres bandas.** Si $`U=1`$, en exceso quedan al menos $`\sum_i D_i+m-1`$ unidades, con $`m=\max_i d_i`$. La igualdad $`\sum_iY_i=1`$ permite reemplazar $`m-1`$ por $`\sum_iY_i(d_i-1)`$ incluso cuando $`m=0`$. Si $`U=0`$ basta el cupo a lo sumo uno. En la expansión de Fourier de $`\sum_i E Y_i(d_i-1)`$, el coeficiente de una misma clase baja es idéntico en cada banda. Esto justifica sumar las transformadas correspondientes **antes** de tomar el módulo. El término constante, sumado a $`\sum_i E D_i`$, queda $`B-\sum_i(1-a_i)(E Y_i-b_i)+o(1)`$. El error es uniforme por el número fijo de bandas y el cupo total. El criterio numérico se transfiere como en la [revisión de D5](revision_d.md).

**Dictamen de estrategia.** Empezaría por CR1 en una sola pareja y contrastaría cualquier fallo con R4 o con el certificado uniforme del §3 de D. CR2 muestra por qué vale la pena probar la actualización. Para continuar se necesita una ventaja en las máscaras genuinas con exceso alto sublineal. Un fracaso de CR1 sin certificado dual desfavorable solo descarta esa regla concreta.
