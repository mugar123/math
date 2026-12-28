# C · Un test adversario para el relleno con fases libres

Codex C, 28 de diciembre de 2026. Sesión de [R3](../../d/relleno.md), rama de investigación. **No se refuta R3 para progresiones.** Construyo grados enteros en los sitios de $`[1,n]`$ y una asignación de etiquetas altas que preserva tamaños y separación espectral global, pero pierde el paso de cada progresión. La máscara supera el umbral de R4 con un margen fijo frente a **todo** relleno. En cambio, al exigir que las frecuencias de un mismo primo bajo correspondan a una distribución de probabilidad sobre sus residuos, esta misma máscara pasa el ensayo con margen fijo en sentido contrario.

## 1. Qué información se conserva

Se usan los primos $`P=(n^{.368},n^{.39}]`$, $`H=(n^{.50},n^{.60}]`$, las masas $`a=\log(.39/.368)`$, $`b=\log(.60/.50)`$, el promedio $`E`$ en los $`n`$ enteros, $`e(t)=\exp(2\pi i t)`$, $`\widehat f(t)=E f(x)e(-tx)`$ y $`\Lambda=\{j/p:p\in P,\ 1\le j\lt p\}`$. Escribo $`X_{p,z}`$ para la clase auténtica de $`z`$ módulo $`p`$. Sea $`L_q=\lfloor n/q\rfloor`$, $`b_n=n^{-1}\sum_{q\in H}L_q=b+o(1)`$.

**Resultado.** Para todo $`n`$ suficientemente grande existen conjuntos $`S_q\subset[1,n]`$ de tamaños exactamente $`L_q`$. Sean $`D_J=\sum_{q\in J}1_{S_q}`$, $`D=D_H`$, $`U=1_{\{D\gt0\}}`$ y $`Z=1-U`$. Se cumplen

```math
 ED=b_n,\qquad w=E(D-U)=o(1),\qquad \|D\|_\infty=n^{o(1)},
 \qquad
 \sup_{\theta\in\mathbb R}
 |\widehat{D-b_n}(\theta)|\le n^{-.49}.
 \tag{C1}
```

```math
 \sup_{J\subset H}\|\widehat {D_J}\|_{\ell^2(\Lambda)}\le n^{-.09},
 \qquad
 |S_q\cap(z+p\mathbb Z)|=\frac{L_q}p(1+O(n^{-.004}))
 \quad(p\in P,\ q\in H,\ z\bmod p).
 \tag{C2}
```

En particular las estimaciones en $`\Lambda`$ mejoran las cotas de $`O(n^{-.40}\log n)`$ por frecuencia y $`O(n^{-.01}\log n)`$ en norma dos de [A](../../a/informe.md) para el grado alto. Estas mejoras son numéricas. La segunda estimación de (C2) sí es más débil que el resto chino exacto. Los conjuntos $`S_q`$ carecen incluso del pico de Fourier en $`1/q`$ de una progresión.

Con $`C(U)`$ de [R1](../../d/relleno.md) sea $`C_{\rm prob}(U)`$ la variante en la que solo se cambia el primer sumando $`\mathcal B(Y)`$ por

```math
 \sum_{p\in P}\left(EY/p-\min_{z\bmod p}E(YX_{p,z})\right).
```

Esta variante procede de la propuesta de D. Para $`P_j=e^{-3a}(3a)^j/j!`$, las mismas máscaras verifican

```math
 C(U)\ge ab+.0005,\qquad
 C_{\rm prob}(U)\le ab-\frac a4 \min(b,P_3)+o(1).
 \tag{C3}
```

## 2. Un nivel raro que equilibra los coeficientes lineales

Sortear residuos $`z_p`$ uniformes e independientes en los primos bajos. Poner $`a_n=\sum_{p\in P}p^{-1}`$ y

```math
 X_p=\sum_{j=0}^2 X_{p,z_p+j},\qquad
 d=\sum_{p\in P} X_p,\qquad
 d'=\sum_{p\in P} X_{p,z_p+3}.
```

Para cada entero fijo del intervalo, $`d`$ tiene la ley de $`B=\sum_p B_p`$ con $`B_p`$ Bernoulli independientes de parámetros $`r_p=3/p`$. La probabilidad $`\pi_j=\Pr(B=j)`$ tiende a $`P_j`$ para $`j`$ fijo, por la convergencia de las funciones generadoras en el círculo unidad. Sean $`\lambda=3a_n`$ y $`m=\lfloor\log\log n\rfloor`$. La función

```math
 F(t)=
 \frac{b_n(1-\lambda/m)}{\pi_0}\,1_{\{t=0\}}
 +\frac{b_n\lambda}{m\pi_m}\,1_{\{t=m\}}
```

cumple $`\mathbb E F(B)=b_n`$ y $`\mathbb E(B-\lambda)F(B)=0`$. Su primer valor no nulo tiende a $`be^{3a}\lt1`$. El segundo tiende a infinito pues $`m\pi_m\le\mathbb E B^2/m=o(1)`$, y es $`n^{o(1)}`$. En efecto, en el desarrollo de $`\pi_m/\pi_0`$ se pueden usar los productos de $`m`$ parámetros $`r_p`$ distintos divididos, al contarlos ordenados, por $`m!`$. Su suma antes de dividir es al menos $`\prod_{j=0}^{m-1}(\lambda-j\max_p r_p)`$.

Por ahora es un grado fraccionario. El siguiente lema explica por qué pedir las dos igualdades de momentos reduce drásticamente la señal global. La aritmética de los primos bajos se preserva durante toda la construcción.

## 3. Estimación global uniforme de los términos de orden al menos dos

Para una función real determinista $`f`$ de los enteros $`0,\ldots,\#P`$, con $`\max|f|=n^{o(1)}`$ como cota superior, definir

```math
 c_f=\frac{\mathbb E (B-\lambda)f(B)}{\sum_p r_p(1-r_p)}.
```

**Lema.** Con probabilidad tendente a uno,

```math
 \sup_{\theta\in\mathbb R}
 \left|\widehat{f(d)-\mathbb E f(B)-c_f(d-\lambda)}(\theta)\right|
 \le n^{-.495}.
 \tag{C4}
```

Se puede imponer el lema para un número fijo de funciones, también para los indicadores $`f(t)=1_{\{t=j\}}`$ de todos los $`0\le j\le m`$ por los márgenes de probabilidad de la prueba.

### 3.1. Descomposición por variables

Escribo $`Y_p=X_p-r_p`$. El desarrollo exacto en las variables binarias es

```math
 f(d)=\sum_{I\subset P}\gamma_I\prod_{p\in I}Y_p,\qquad
 \gamma_I=\mathbb E\,\Delta^{|I|} f\left(\sum_{p\notin I} B_p\right),
 \quad \Delta f(t)=f(t+1)-f(t).
```

Sale iterando la identidad afín de una función de una Bernoulli tras restarle su media. Se tiene $`|\gamma_I|\le2^{|I|}\max|f|`$. El término vacío es la media. El coeficiente $`c_f`$ es la media de los $`\gamma_{\{p\}}`$ con pesos proporcionales a $`r_p(1-r_p)`$, por independencia.

Dos coeficientes lineales difieren en $`O((r_p+r_q)\max|f|)`$ al retirar los dos índices antes de aplicar la primera diferencia. Además, por [C17](../../../erdos-688-dos-franjas/retornos/c/espectro.md) con intervalo completo y extremo superior $`.39`$,

```math
 \sup_\theta\sum_p |\widehat Y_p(\theta)|
 \ll n^{-.368}+n^{-.61}\log n .
```

Basta sumar C17 para las tres clases. Así el coste de sustituir cada coeficiente lineal por $`c_f`$ es $`n^{-.736+o(1)}`$.

Para $`R=\lceil 3\log n/\log\log n\rceil`$, los órdenes superiores a $`R`$ tienen suma esperada de normas uno normalizadas a lo sumo

```math
 \max|f|\sum_{j>R}\frac{(4\lambda)^j}{j!}=n^{-3+o(1)}
```

como cota superior, usando $`\mathbb E|Y_p(x)|\le2r_p`$. Por Markov estos órdenes juntos cuestan a lo sumo $`n^{-1}`$ simultáneamente en todas las frecuencias salvo probabilidad $`n^{-2+o(1)}`$.

### 3.2. Una estimación elemental de momentos

Para no perder potencias al crecer el orden, doy los detalles. Fijo un entero $`k\ge2`$. Si $`Z_i`$ son vectores independientes centrados en un espacio de Hilbert de dimensión finita,

```math
 \left\|\sum_i Z_i\right\|_{L^{2k}}
 \le C_k\left[
 \left(\sum_i\mathbb E\|Z_i\|^2\right)^{1/2}
 +\left(\sum_i\mathbb E\|Z_i\|^{2k}\right)^{1/(2k)}
 \right].
```

Se normaliza para que ambos términos de la derecha antes de $`C_k`$ sean a lo sumo uno. En la expansión del momento por productos de escalares, los índices que aparecen una vez se anulan por centrado. Si un índice aparece $`j\ge2`$ veces, se paga $`\mathbb E\|Z_i\|^j`$ y la suma en $`i`$ cuesta a lo sumo dos por la normalización. El número de particiones de $`2k`$ posiciones es una constante.

Supóngase ahora que los índices forman un producto de $`r`$ listas independientes entre sí y con variables independientes en cada lista. Para una elección de un índice de cada lista, sea $`H_I`$ una función del vector de esas variables, centrada en cada coordenada con las demás fijas. Para $`S\subseteq[1,r]`$ denoto por $`I_S`$ los índices en esas listas y por $`\mathbb E_S`$ la media sobre las variables correspondientes. Se deduce

```math
 \left\|\sum_I H_I\right\|_{L^{2k}}
 \le C_k^r \sum_{S\subseteq[1,r]}
 \left(\sum_{I_S}\mathbb E_S
    \left(\sum_{I_{S^c}}\mathbb E_{S^c}|H_I|^2\right)^k
 \right)^{1/(2k)} .
 \tag{C5}
```

En efecto, condicionar primero en todas las listas salvo la primera. En el término cuadrático se itera la misma desigualdad en las listas restantes tomando como espacio de Hilbert la suma directa en el primer índice de los espacios de norma dos de su variable. En el otro término se itera a primer índice y variable fijos, y se suma en norma $`2k`$ aplicando Minkowski. Estas son respectivamente las elecciones de dejar el índice fuera o dentro de $`S`$. El centrado individual se preserva en cada iteración.

### 3.3. Aplicación en una frecuencia

Fijar $`2\le r\le R`$ y $`\theta`$. Colorear independientemente los primos con $`r`$ colores uniformes y retener solo las elecciones con un primo de cada color. Cada conjunto de tamaño $`r`$ se retiene con probabilidad $`r!/r^r\ge e^{-r}`$. Por Jensen para la media de las coloraciones basta una cota uniforme en cada coloración para

```math
 H_I=\gamma_I E\left(e(-\theta x)\prod_{p\in I}Y_p(x)\right)
```

en (C5), pagando $`e^r`$ al recuperar la suma sin colores. Escribo $`A_S=\sum_{I_{S^c}}\mathbb E_{S^c}|H_I|^2`$. Pruebo para todo $`S`$, uniformemente en los índices y variables restantes,

```math
 A_S\le n^{-1+o(1)} .
 \tag{C6}
```

Las constantes de tipo $`C^r(\max|f|)^2`$ se absorben en $`n^{o(1)}`$.

* **Ninguna variable fijada.** Si $`M_I=\prod_{p\in I}p`$, los coeficientes del producto de $`Y_p`$ están en las frecuencias reducidas de denominador $`M_I`$, con módulo a lo sumo $`3^r/M_I`$. Esto se ve desarrollando cada factor sin su frecuencia cero. Los caracteres de las fases correspondientes son distintos. Por ortogonalidad se suman los cuadrados de $`E e((h/M_I-\theta)x)`$ con peso a lo sumo $`n^{o(1)}/M_I^2`$. En un trozo $`M\le M_I\lt2M`$ todas estas fracciones, también al variar $`I`$, tienen separación circular al menos $`1/(4M^2)`$.
  Ordenadas por distancias a $`\theta`$, sus cuadrados de sumas geométricas normalizadas suman $`O(1+M^2/n)`$ porque se trunca en uno y el resto decae con el cuadrado del rango. Cada trozo cuesta $`n^{o(1)}(M^{-2}+1/n)`$, con $`M\ge n^{.736}/2`$ y $`O(r\log n)`$ trozos.

* **Una variable fijada.** Sea $`p`$ su primo y $`M`$ el producto de los demás. La ortogonalidad solo en las variables restantes y completar la rejilla da como cota por elección

```math
 \frac{n^{o(1)}}{M^2}
 \sum_{h\bmod M}\left|E\,Y_p(x)e((h/M-\theta)x)\right|^2
 \ll n^{o(1)}\left(\frac1{n p M}+\frac1{p^2 M^2}\right).
```

En el desarrollo del cuadrado solo se conservan $`x'\equiv x\bmod M`$ con factor $`M`$. Se usa $`\sum_x |Y_p(x)|\ll n/p`$ y la suma de $`|Y_p(x')|`$ en cualquier progresión de paso $`M`$ es $`O(1+n/(pM))`$ por coprimalidad. En las listas restantes $`\sum 1/M\le a_n^{r-1}`$ y $`\sum 1/M^2\le n^{-.368}a_n^{r-1}`$. El segundo término cuesta a lo sumo $`n^{-1.104+o(1)}`$.

* **Dos o más variables fijadas.** El promedio del valor absoluto del producto de las variables fijadas es $`O(n^{-.736})`$. Basta usar dos factores, pues cada uno tiene módulo a lo sumo uno. Para dos se usa $`|Y_p|\le X_p+3/p`$ y el promedio de un período completo de tamaño $`pp'\lt n`$ es $`O(1/(pp'))`$.
  Al desarrollar el cuadrado cada primo libre $`q`$ aporta a lo sumo $`3/q`$ por Cauchy en su variable aleatoria. La suma sobre las listas libres cuesta $`n^{o(1)}`$, dejando $`A_S\le n^{-1.472+o(1)}`$.

Así se obtiene (C6). En (C5), acotar $`k-1`$ potencias de $`A_S`$ por el supremo y usar $`\sum_{I_S}\mathbb E_S A_S=A_\varnothing`$ para la última da $`n^{-1/2+o(1)}`$ en norma $`2k`$. Todos los factores $`(2e C_k)^r`$ y la suma en $`r\le R`$ cuestan $`n^{o(1)}`$. Con $`k=1000`$, Markov a altura $`n^{-.496}`$ cuesta $`n^{-8+o(1)}`$ por frecuencia. Una malla de paso $`n^{-3}`$ basta para el polinomio completo de (C4), pues su derivada es $`O(n^{1.39+o(1)})`$ incluso con la cota trivial de $`d`$. Esto termina la prueba del lema.

## 4. Grados enteros y leyes de nivel

Aplicar (C4) a $`F`$, para la cual $`c_F=0`$. Redondear $`F(d(x))`$ por exceso o defecto al entero adyacente con probabilidades que conserven la media, independientemente por sitio. La diferencia respecto a $`F(d)`$ tiene transformada uniformemente $`O(n^{-1/2}\log n)`$ con alta probabilidad. En efecto se aplica la desigualdad exponencial para sumas independientes acotadas a las partes real e imaginaria en la misma malla y se interpola. En esta prueba basta la cota elemental $`\mathbb E e^{tX}\le e^{t^2 c^2/2}`$ para $`\mathbb E X=0`$, $`|X|\le c`$, por convexidad y $`\cosh u\le e^{u^2/2}`$.

Por la frecuencia cero sobran o faltan a lo sumo $`2n^{.505}`$ unidades para la masa exacta $`nb_n`$. Se añaden o retiran en sitios distintos de $`d=0`$ alternando cero y uno según haga falta. Hay suficientes por el límite $`0\lt be^{3a}\lt1`$ y la ley de nivel cero que se justifica enseguida. Llamar $`D`$ al grado final. Las modificaciones cuestan $`O(n^{-.495})`$ en cualquier frecuencia. Se obtiene la cota de (C1).

Para $`j`$ fijo escribir $`P_{-1}=0`$. Por (C4) aplicado al indicador del nivel $`j`$, su transformada en $`\Lambda`$ satisface

```math
 \widehat {1_{\{d=j\}}}
 =(P_{j-1}-P_j)\widehat{d-\lambda}+o_{\ell^2(\Lambda)}(1),
 \qquad E1_{\{d=j\}}=P_j+o(1).
 \tag{C7}
```

En efecto el coeficiente $`c_f=(j-\lambda)\pi_j/\sum_p r_p(1-r_p)`$ converge a $`P_{j-1}-P_j`$. La frecuencia cero de $`d-\lambda`$ es $`O(\#P/n)`$ y el constante tiene transformada de norma $`o(1)`$ en $`\Lambda`$. El error puntual en (C4) se multiplica a lo sumo por $`n^{.39}`$. El Gram de [CR1](../../c/revision_relleno.md) tiene error de norma $`o(1)`$, por lo que $`\widehat{d-\lambda}`$ coincide en esa norma con sus coeficientes de síntesis salvo $`o(1)`$, y está acotada. En particular, uniformemente en todas las ondas $`V`$ de [R4](../../d/relleno.md),

```math
 E(1_{\{d=j\}} V)=(P_{j-1}-P_j)E(dV)+o(1).
```

Sea $`u(t)=F(0)1_{\{t=0\}}+1_{\{t=m\}}`$. La máscara $`U`$ procede de redondear $`u(d)`$ y hacer el mismo ajuste de masa. Se tiene $`c_u\to-b`$ porque $`m\pi_m=o(1)`$ y $`\mathbb E u(B)=b+o(1)`$. El mismo argumento con (C4) da

```math
 EU=b+o(1),\qquad \widehat U=-b\widehat{d-\lambda}+o_{\ell^2(\Lambda)}(1).
 \tag{C8}
```

Por tanto $`w=o(1)`$ y $`E(UV)=-b E(dV)+o(1)`$ para toda onda admisible. Para la onda sintetizada $`f_U=\sum_{t\in\Lambda}\widehat U(t)e(tx)`$ se tiene la precisión

```math
 \|f_U-c_u(d-\lambda)\|_{L^2(E)}\ll n^{-.10}.
```

Se ha conservado $`c_u`$ exacto, el Gram aporta $`O(n^{-.22}\log n)`$ y el coste espectral de redondeo y (C4) es $`O(n^{.39-.495})`$.

## 5. El certificado negativo y el cambio al dual coherente

Para R4 elijo

```math
 V(x)=\frac{2a_n-d(x)+d'(x)}{\sqrt8}.
```

Es real y cada coeficiente no constante tiene módulo a lo sumo $`1/p`$. En efecto $`|1+z+z^2-z^3|^2+|1+z-z^2+z^3|^2=8`$ si $`|z|=1`$, por suma y diferencia de $`1+z`$ y $`z^2(1-z)`$. Se trata de un polinomio de Rudin–Shapiro de cuatro términos.

Por el Gram, $`E d^2=\lambda^2+\lambda+o(1)`$ y $`E(dd')=\lambda a_n+o(1)`$. En la segunda identidad las clases de cada mismo primo son disjuntas y su coste al centrar es $`O(\sum_p1/p^2)`$. De (C8) resulta $`E(UV)=3ab/\sqrt8+o(1)`$. Para $`L=1-a`$,

```math
 E Z(-V-L)_+
 \le E\left(\frac{d-2a_n}{\sqrt8}-L\right)_+
 \le .020(3a)^3+o(1).
```

En efecto, por (C7) la esperanza final se puede evaluar en una Poisson de media $`3a`$. Para truncar a niveles fijos basta $`E d^2=O(1)`$. En un entero $`t\ge0`$ se cumple $`((t-2a)/\sqrt8-L)_+\le.020\,t(t-1)(t-2)`$. Se comprueba hasta cinco con $`.0580\lt a\lt .0581`$ y para $`t\ge6`$ basta $`1/\sqrt8\lt .020(t-1)(t-2)`$. El tercer momento factorial de la Poisson vale $`(3a)^3`$. Con $`.1823\lt b\lt .1824`$ queda

```math
 (3/\sqrt8-1)ab-.020(3a)^3\gt .0005 .
```

Esto prueba la primera parte de (C3). No se está evaluando una regla particular de actualización. El dual R4 acota por debajo el óptimo de la caja completa.

Para la segunda parte de (C3), por el mismo minimax que en [R4](../../d/relleno.md) se restringen las ondas a la envolvente convexa

```math
 V=a_n-\widetilde d,\qquad
 \widetilde d=\sum_{p\in P}\sum_{z\bmod p} t_{p,z} X_{p,z},\qquad
 t_{p,z}\ge0,\quad\sum_z t_{p,z}=1 .
```

Cada coeficiente satisface el tope de R4. Sea $`\alpha=\sum_p p^{-1}\sum_{j=0}^2 t_{p,z_p+j}\in[0,a_n]`$. El Gram o el promedio en los períodos completos da

```math
 E(d V)=-\alpha+o(1).
```

Por (C8) se obtiene $`E(UV)=b\alpha+o(1)`$. El nivel $`d=4`$ está entero en $`Z`$ para $`n`$ grande. El descuento sobre ese nivel, por (C7), es al menos

```math
 E1_{\{d=4\}}(-V-L)
 = (P_3-P_4)\alpha-(1-a)P_4+o(1).
```

Poner $`t=a-\alpha\ge-o(1)`$ y usar $`P_4=3aP_3/4`$. La pérdida respecto a $`ab`$ es al menos

```math
 b t+\max(0,(a/4-t)P_3)+o(1)
 \ \ge\ (a/4)\min(b,P_3)+o(1).
```

Los errores son uniformes en los pesos. Esto justifica completamente (C3).

## 6. Mismas etiquetas en todo el intervalo, con control de modulaciones

Voy a probar (C2) junto a otro requisito sugerido por A. Escribir $`x_{q,0}\lt\cdots\lt x_{q,L_q-1}`$ para los sitios de $`S_q`$. Para toda onda compleja

```math
 V(x)=\sum_{t\in\Lambda}c_t e(tx),\qquad \sum_t|c_t|^2\le1,
```

las mismas etiquetas admiten, **incluso después de conocer la onda**,

```math
 \frac1n\sum_{q\in H}\sup_{\theta\in\mathbb R}
 \left|\sum_{k=0}^{L_q-1}V(x_{q,k})\,e(k\theta)\right|
 \le n^{-.006}.
 \tag{C9}
```

En particular se incluye la onda sintetizada de $`U`$ en §4, porque su norma de coeficientes es a lo sumo $`(1+o(1))\sqrt{EU}\lt1`$. Las frecuencias en (C9) pueden escogerse de manera independiente para cada etiqueta. Es importante que $`k`$ venga del orden de los sitios en el intervalo común.

### 6.1. Asignación y estimaciones básicas

Disponer $`N=nb_n`$ plazas en orden creciente de su sitio físico, con $`D(x)`$ plazas consecutivas en $`x`$. Sea $`y_t`$ el sitio de la plaza $`1\le t\le N`$. Distribuir uniformemente las etiquetas con cupos $`L_q`$ en las plazas. Por ahora se permiten repeticiones de sitio para la misma etiqueta. Escribo $`Q_t`$ para la etiqueta de la plaza y $`R_q(t)=\sum_{j\lt t}1_{\{Q_j=q\}}`$ para su rango previo. Sea $`\rho_q=L_q/N`$.

Se puede trabajar con etiquetas independientes de probabilidades $`\rho_q`$ y condicionar después en los cupos. La probabilidad de esos cupos es al menos $`(N+1)^{-\#H}`$, pues su vector es un modo de la multinomial. En efecto, mover una unidad de un índice por encima de su cuota a otro por debajo aumenta la probabilidad, por la razón entre los factoriales. Si el suceso solo involucra una o dos etiquetas basta condicionar en sus cantidades, agrupando las demás. Por simetría esto da la misma ley de sus posiciones. El coste en probabilidad es entonces un factor a lo sumo $`(N+1)^3`$.

Usaré también esta estimación elemental. Para diferencias de martingala reales $`W_j`$ de módulo a lo sumo $`C`$ con suma de varianzas condicionales a lo sumo $`B`$,

```math
 \Pr\left\{\left|\sum_j W_j\right|\ge t\right\}
 \le 2\exp\left(-c\min(t^2/B,t/C)\right).
```

Para $`0\le h\le1/C`$ se usa $`e^z\le1+z+z^2`$ en $`|z|\le1`$. Condicionando en el pasado, la exponencial de $`hW_j`$ tiene media a lo sumo la exponencial de $`h^2`$ veces la varianza condicional. Multiplicar y descontar esas últimas exponenciales sucesivamente da la cota por Markov con $`h=\min(t/(2B),1/C)`$, y simetrizar. En estimaciones complejas se tratan parte real e imaginaria. Las cotas con $`\log n`$ en lugar de $`\sqrt{\log n}`$ abajo tienen probabilidad de fallo menor que cualquier potencia inversa, suficiente para las uniones polinómicas y el condicionamiento de hasta dos etiquetas.

Por (C1), la proporción de las plazas en una clase baja es $`1/p+O(n^{-.49})`$, por expansión en los caracteres de $`p`$. Para cada etiqueta la suma de las Bernoulli en tales plazas tiene media $`(L_q/p)(1+O(n^{-.10}))`$ y desviación a lo sumo $`O(\sqrt{L_q/p}\log n)`$ simultáneamente, con alta probabilidad. En particular vale la cota de (C2) pues $`L_q/p\gg n^{.010}`$. El mismo argumento aplicado a $`e(y_t/q)`$ muestra, con alta probabilidad simultánea,

```math
 L_q^{-1}\left|\sum_{t:Q_t=q}e(y_t/q)\right|=o(1).
```

Aquí el promedio en todas las plazas es $`O(q/n+n^{-.49})`$. Un sitio modificado cuesta a lo sumo dos en la suma, de modo que subsistirá la contradicción con la identidad de fase de una clase auténtica.

### 6.2. Parte centrada de todas las modulaciones

Tomar para cada $`q`$ un intervalo de plazas $`I_q`$ cualquiera, admitiendo el vacío, un ángulo $`|\theta_q|\le1/2`$ y un complejo $`|\xi_q|=1`$. Poner

```math
 A_q(t)=1_{\{t\in I_q\}}\xi_q e(\theta_q R_q(t)),
 \qquad B_t=\sum_q\rho_q A_q(t).
```

Con alta probabilidad, simultáneamente en todos los parámetros y todas las ondas de §6,

```math
 n^{-1}\left|\sum_t V(y_t)(A_{Q_t}(t)-B_t)\right|
 \ll n^{-.098}.
 \tag{C10}
```

En el sorteo independiente los $`A_q(t)`$ son predecibles para parámetros fijos. El sumando centrado tiene módulo a lo sumo $`2|V(y_t)|`$ con $`\sum_t|V(y_t)|^2\le n^{1+o(1)}`$ por $`\max D=n^{o(1)}`$ y el Gram. La cota exponencial por convexidad usada en §4, ahora condicional, da probabilidad de fallo $`\exp(-n^{.804-o(1)})`$. Para los coeficientes unitarios basta una red de radio $`1/2`$ de tamaño $`5^{2\#\Lambda}`$ por comparación de volúmenes. La linealidad recupera el supremo con factor dos y $`\#\Lambda\le n^{.78}`$. Para los ángulos y las fases de $`\xi_q`$ basta paso $`n^{-4}`$ por $`R_q(t)\le N`$ y $`|V|\le n^{.39}`$. Las elecciones de las mallas e intervalos y el precio de condicionar en todos los cupos cuestan $`\exp(O(n^{.60}\log n))`$. Esto prueba (C10).

Para la primera cota de (C2) antes de resolver las repeticiones basta usar $`I_q`$ completo o vacío según la subfamilia, $`\xi_q=1`$ y $`\theta_q=0`$. Así $`B_t`$ es constante y la contribución de su término a la misma media es $`O(n^{-.10})`$ por (C1), $`\#\Lambda\le n^{.78}`$ y suma geométrica para el constante. Optimizar en las ondas da la norma buscada por dualidad.

### 6.3. Media predecible para oscilaciones rápidas

Trabajar en la malla de ángulos anterior. Sean rápidas las etiquetas con $`|\theta_q|\sqrt{L_q}\gt n^{.02}`$. Para dos etiquetas rápidas distintas $`q,q'`$ fijo

```math
 Z_t=e(\theta_q R_q(t)-\theta_{q'} R_{q'}(t)),
 \quad \gamma=1+\rho_q(e(\theta_q)-1)+\rho_{q'}(e(-\theta_{q'})-1),
 \quad A=\rho_q\theta_q^2+\rho_{q'}\theta_{q'}^2.
```

En el sorteo independiente, $`Z_{t+1}-\gamma Z_t`$ es diferencia de martingala de módulo a lo sumo dos y varianza condicional $`O(A)`$, por comparación con $`Z_{t+1}-Z_t`$. Además $`|1-\gamma|\gg A`$ por la parte real y $`NA\ge n^{.04}`$. Sumando en cualquier intervalo $`I`$ y pagando los dos extremos,

```math
 \frac1N\left|\sum_{t\in I}Z_t\right|
 \ll\frac{2+\sqrt{NA}\log n}{NA}\ll n^{-.02}\log n .
```

La estimación de §6.1 con el condicionamiento de dos etiquetas da simultaneidad en las elecciones de la malla, los intervalos y las etiquetas. Al cuadrar $`B_t`$ restringido a las rápidas, el término diagonal en la media sobre $`t`$ es a lo sumo $`\sum_q\rho_q^2\ll n^{-.50}`$. Para los demás términos usar $`I=I_q\cap I_{q'}`$. Por Cauchy con $`\sum_t|V(y_t)|^2\le n^{1+o(1)}`$, la contribución de las rápidas a $`n^{-1}\sum_t V(y_t)B_t`$ es $`O(n^{-.01+o(1)})`$.

### 6.4. Media predecible para oscilaciones lentas

Partir las plazas en $`\lceil n^{.06}\rceil`$ intervalos de tamaños casi iguales. En cada uno, de inicio $`t_0`$, con alta probabilidad simultánea para todos los $`q,t`$,

```math
 R_q(t)-R_q(t_0)=\rho_q(t-t_0)+O(\sqrt{L_q n^{-.06}}\log n).
```

Es la cota de §6.1 para cada etiqueta y cada prefijo en su intervalo. En las lentas el error multiplicado por $`|\theta_q|`$ cuesta $`O(n^{-.01}\log n)`$. Permite reemplazar la onda de rango en cada trozo por una fase constante de módulo uno por $`e(\theta_q\rho_q t)`$. El coste agregado en la media contra $`V`$ es $`n^{-.01+o(1)}`$ por Cauchy.

De (C1) se deduce $`t=b_n y_t+O(n^{.51}\log n)`$. En efecto, restringir $`D-b_n`$ a cualquier intervalo de posiciones multiplica la cota uniforme de su transformada por $`O(\log n)`$ a lo sumo, desarrollando el indicador del intervalo en la malla de $`n`$ puntos y sumando los módulos de sus coeficientes por serie geométrica. Basta aplicarlo a prefijos y considerar que $`y_t`$ se repite a lo sumo $`n^{o(1)}`$ veces. Como $`|\theta_q|\le n^{-.18+o(1)}`$ y $`\rho_q\ll n^{-.50}`$, se puede reemplazar la última onda por $`e(\theta_q\rho_q b_n y_t)`$ a coste $`n^{-.17+o(1)}`$ en la media.

Para cada etiqueta y trozo, intersectarlo con $`I_q`$. Descartando a lo sumo dos sitios físicos incompletos a coste $`O(n^{-.61+o(1)})`$ en la media, queda una suma en sitios contiguos con peso $`D`$. Cada frecuencia de $`V`$ trasladada en $`\theta_q\rho_q b_n`$ dista al menos $`n^{-.39}/2`$ de los enteros. Por tanto su media en ese intervalo con peso $`D`$, dividiendo por $`n`$, cuesta $`O(n^{-.49}\log n+n^{-.61})`$ por (C1) completado como arriba y la suma geométrica del constante. El coste tras sumar los módulos de los coeficientes es $`O(n^{-.10}\log n)`$. Pagar los $`O(n^{.06})`$ trozos y promediar en las etiquetas lentas con pesos $`\rho_q`$ conserva el margen.

En conjunto con (C10) queda con alta probabilidad

```math
 \frac1n\sum_q\sup_{I_q,\theta_q}
 \left|\sum_{\substack{t\in I_q\\ Q_t=q}} V(y_t)e(\theta_q R_q(t))\right|
 \le n^{-.01+o(1)} .
 \tag{C11}
```

La suma de los módulos corresponde a optimizar en $`\xi_q`$ y se quita la malla como en §6.2. La estimación es simultánea en todo el espacio de ondas de §6.

### 6.5. Reparación de las repeticiones

Cada etiqueta tiene a lo sumo $`n^{.001}`$ plazas sobrantes por repetición de sitio con alta probabilidad. En efecto, al exponer las plazas de una etiqueta, la probabilidad condicional de repetir algún sitio de la misma es a lo sumo $`L_q\max D/(N-L_q)\le n^{-.50+o(1)}`$. La unión sobre $`k=\lfloor n^{.001}\rfloor`$ pasos señalados cuesta a lo sumo $`\binom{L_q}k(n^{-.50+o(1)})^k`$, despreciable aun sumando en todas.

Mientras una etiqueta $`q`$ tenga una plaza sobrante en $`x`$, intercambiarla con otra etiqueta que no acierte en $`x`$, tomando de ella una plaza fuera de los sitios ocupados por $`q`$. No usar como auxiliar una etiqueta que ya lo haya sido $`\lceil n^{.002}\rceil`$ veces. Hay opciones suficientes. Las auxiliares agotadas son a lo sumo $`n^{-.001}\#H`$ porque cada operación disminuye las repeticiones. En $`x`$ hay a lo sumo $`n^{o(1)}`$ etiquetas y las que tienen todas sus plazas en sitios de $`q`$ son a lo sumo $`L_q\max D/\min_{q'} L_{q'}\le n^{.10+o(1)}`$. La oferta es $`\#H=n^{.60+o(1)}`$.

Así cada etiqueta pierde y gana a lo sumo $`O(n^{.002})`$ plazas, sin cambiar $`D`$. La estimación por clase baja en (C2) subsiste. Para la primera estimación de (C2), en cualquier subfamilia la alteración total del grado es $`O(n^{.602})`$ en norma uno **sin** normalizar y su máximo es $`n^{o(1)}`$. La norma dos normalizada de la alteración es a lo sumo $`n^{-.199+o(1)}`$, suficiente por el Gram.

Para (C9), las plazas no modificadas de cada etiqueta forman $`O(n^{.002})`$ tramos en los que los dos rangos, antes y después, difieren en una constante. Cortar en las entradas y salidas y usar (C11) ese número de veces cuesta $`n^{-.008+o(1)}`$. La contribución total de las nuevas plazas es $`O(n^{.602+.39-1})`$ por la cota trivial de la onda. Se deduce (C9) y termina la construcción.

## 7. Alcance y comprobaciones

El [control exacto](control.py) usa aritmética racional para el margen de (C3), los dos polinomios de cuatro términos, la expansión de §3.1 en cinco variables y la deriva y varianza de dos rangos en un ejemplo de tres etiquetas. Los dos primeros comandos dan `CONTROL_OK 534183 32 1093 60`, código cero. Los dos últimos cambian el denominador del peso del nivel raro y dan `VIOLATION: masa del nivel raro`, código 10.

```bash
python3 -B -I control.py
python3 -B -I -O control.py
python3 -B -I control.py --self-test
python3 -B -I -O control.py --self-test
```

Son controles finitos de una prueba escrita. En particular las cotas simultáneas para las variables aleatorias se justifican en el texto.

Los resultados muestran por qué optimizar cada fase de los armónicos bajos por separado puede ser demasiado exigente. El mismo soporte deja margen positivo al conservar el vínculo de los armónicos de un primo, aun permitiendo mezclas de sus residuos. La construcción descarta que baste con la separación del grado agregado, las proyecciones de todos los subgrados y el control (C9). Se sigue usando en (C9) el sitio físico de la plaza. Exigir además $`x_{q,k}=z_q+qk`$ introduce una condición aritmética que aquí falla por el §6.1. No se ha refutado la afirmación para esas progresiones ni se mejora $`1/e`$.
