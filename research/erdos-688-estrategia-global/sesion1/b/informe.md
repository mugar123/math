# B · Un peso positivo y el obstáculo de las fases de orden acotado

Codex B, 28 de diciembre de 2026. **Resultado parcial.** Para las máscaras altas auténticas con exceso sublineal construyo un peso explícito a partir del espectro de la máscara. El peso sirve en la relajación de [D](../d/informe.md) y se convierte en un peso de [R1](../../d/relleno.md) al seleccionar una fracción fija de las clases altas. El resultado para la máscara inicial completa se refiere a la relajación.

Si el peso falla, se fuerza una suma grande de términos de Fourier con denominadores formados por un **número acotado de primos bajos**. La suma de los cuadrados de esas contribuciones antes de combinarlas tiende a cero con una potencia fija. Queda abierta la cancelación para las fases determinadas por las clases altas. Esta condición necesaria no demuestra R3 ni mejora todavía $`1/e`$.

## 1. Datos y elección de los factores

Mantengo $`P=(n^{.368},n^{.39}]`$ y $`H=(n^{.50},n^{.60}]`$ en primos, de masas recíprocas límite $`a=\log(.39/.368)`$, $`b=\log(.60/.50)`$. Fijada una clase por primo alto, sean $`D`$ el grado, $`U=1_{\{D>0\}}`$, $`Z=1-U`$ y $`w=E(D-U)\to0`$. La media $`E`$ se toma sobre $`[1,n]`$. Escribo $`e(t)=\exp(2\pi i t)`$, $`\widehat Y(t)=E Y(x)e(-tx)`$ y

```math
 \Lambda=\{j/p:p\in P,\ 1\le j\lt p\},\qquad
 \mathcal B(Y)=\sum_{p,j}\frac{|\widehat Y(j/p)|}{p}.
```

Por Cauchy, $`\mathcal B(Y)\le\sqrt{a+o(1)}\|\widehat Y\|_{\ell^2(\Lambda)}`$. Por la [gran criba](https://arxiv.org/pdf/1311.6176v1#page=8) o la estimación del Gram de [C, §2](../../c/revision_relleno.md), la norma del análisis sobre $`\Lambda`$ es a lo sumo $`1+o(1)`$ desde $`L^2(E)`$. La composición de síntesis y luego análisis difiere de la identidad en norma $`O(n^{-.22}\log n)`$, también añadiendo la frecuencia cero.

La desigualdad aritmética que permite formar el producto es **unilateral**. Poniendo $`u_{p,j}=\widehat U(j/p)`$,

```math
 \sum_{j=1}^{p-1}u_{p,j} e(jz/p)
 =p E(U1_{x\equiv z\bmod p})-EU
 \le w+O(n^{-.01}) \quad\text{para todo }p,z. \tag{B1}
```

En efecto, se mayoran las incidencias de la máscara por las de $`D`$. Cada primo alto $`q`$ aporta a la primera media multiplicada por $`p`$ su término $`1/q`$ con error $`O(p/n)`$ por el resto chino. Como $`EU=\sum_{q\in H}1/q-w+O(\#H/n)`$, la suma de los errores es $`O(n^{.39+.60-1})`$.

Elegir constantes en el orden indicado

```math
 \beta=\frac8{ab},\qquad \frac2{\sqrt K}\le\frac{ab}{16},
 \qquad T\ge\max(4\beta K,32/(ab)).
```

Eliminar todo $`p`$ con $`p\sum_j|u_{p,j}|^2>K`$. En los restantes eliminar los coeficientes con $`p|u_{p,j}|>T`$. Denotar por $`v_{p,j}`$ el vector resultante, completando con ceros. Por gran criba $`\sum_{p,j}|u_{p,j}|^2\le2`$ eventualmente. La suma de $`1/p`$ para los módulos retirados es a lo sumo $`2/K`$. Cauchy en esos módulos y la desigualdad $`|u_{p,j}|/p\le |u_{p,j}|^2/T`$ en la segunda retirada dan

```math
 \sum_{p,j}\frac{|u_{p,j}-v_{p,j}|}{p}
 \le 2/\sqrt K+2/T\le ab/8. \tag{B2}
```

En cada módulo no retirado la segunda operación modifica el polinomio en norma uniforme a lo sumo $`K/T`$. Por tanto los factores reales

```math
 f_p(z)=\sum_{j=1}^{p-1}v_{p,j}e(jz/p),\qquad
 A_p(z)=1-\beta f_p(z)
```

cumplen $`A_p\ge1/2`$ eventualmente por (B1). Para la media uniforme $`E_p`$ en cada grupo se tiene $`E_p f_p=0`$, $`E_p f_p^2\le K/p`$ y $`|f_p|\le T`$. Este argumento no necesita una aproximación gaussiana ni que los perfiles tengan altura decreciente.

## 2. Un cuadrado de orden finito

En el producto $`\mathcal T=\prod_{p\in P}\mathbb Z/p`$ con medida uniforme de masa uno uso la notación $`\mathbb E`$ y las coordenadas $`z_p`$. El producto $`A=\prod_p A_p(z_p)`$ tiene media uno y sus coeficientes en los caracteres de un solo primo son exactamente $`-\beta v_{p,j}`$. Para conservar positividad y limitar el número de primos por carácter procedo así. Poner

```math
 \mu_p=E_p \sqrt{A_p},\quad y_p=\sqrt{A_p}-\mu_p,\quad
 F(t,z)=\prod_p(\mu_p+t y_p(z_p)).
```

Sea $`F_m=\sum_{i=0}^m[t^i]F(t,z)`$, donde el corchete extrae el coeficiente. Uso $`g=F_m^2\ge0`$. Existe un entero fijo $`m\ge1`$, independiente de las fases y de $`n`$, para el que

```math
 \|g-A\|_{L^2(\mathcal T)}\le1/8,\qquad
 \mathbb E g^4\le C_0 \tag{B3}
```

con $`C_0`$ fijo.

Para comprobarlo, $`0\le\mu_p\le1`$ por Jensen. El cambio de variable raíz tiene derivadas acotadas en el intervalo empleado. Se obtiene $`\|y_p\|_\infty\ll1`$, $`E_p|y_p|^2\ll1/p`$, con constantes que pueden depender de $`\beta,K,T`$. Para $`|t|=2`$, desarrollar $`|\mu_p+t y_p|^8`$ y usar $`E_p y_p=0`$ da media a lo sumo $`1+C/p`$ con $`C`$ fijo. Por independencia en el producto, $`\sup_{|t|=2}\|F(t,\cdot)\|_8\le C_1`$ uniformemente, dado que $`\sum_p1/p=O(1)`$. Integrar sobre esa circunferencia acota el coeficiente de orden $`i`$ en norma ocho por $`C_1 2^{-i}`$. Así $`\|F_m-F(1,\cdot)\|_8\le C_1 2^{-m}`$ y $`\|F_m\|_8\le2C_1`$. Con Hölder y $`F(1,\cdot)^2=A`$ se deduce (B3), tomando $`C_0=(2C_1)^8`$ y $`4C_1^2 2^{-m}\le1/8`$. Este tamaño no se propone para cómputo a gran escala.

## 3. Las únicas sumas pendientes

Al evaluar en $`z_p=x\bmod p`$ escribo $`g(x)`$. Para $`r=1,4`$ se tiene la expansión finita

```math
 g(x)^r=\mathbb E g^r+
 \sum_{d}\sum_{\substack{1\le h\lt d\\(h,d)=1}}
                 c^{(r)}_{d,h}e(hx/d),\qquad
 |c^{(r)}_{d,h}|\ll 1/d . \tag{B4}
```

Aquí $`d`$ recorre los productos de $`1\le\omega(d)\le2rm`$ primos distintos de $`P`$. La identificación de caracteres por el resto chino es exacta.

Taylor da $`\sqrt{1-\beta f_p}=1-\beta f_p/2+O(f_p^2)`$. Así en toda frecuencia no nula $`|\widehat y_p(j)|\ll1/p`$ usando el tope $`T/p`$ y la media cuadrática. Las potencias $`y_p^\ell`$ con $`2\le\ell\le8`$ tienen incluso media absoluta $`O(1/p)`$. En $`\prod_{i=1}^{2r}F(t_i,z)`$, con $`|t_i|=1`$, el factor local tiene coeficiente constante de módulo a lo sumo $`1+C/p`$ y los demás de módulo a lo sumo $`C/p`$. Multiplicar y extraer coeficientes de grados $`0,\ldots,m`$ en cada $`t_i`$ cuesta a lo sumo $`(m+1)^{2r}`$. Como $`\omega(d)`$ está acotado, resulta (B4).

Sea $`\Delta_n(s)=E e(sx)`$. Para $`k\ge2`$ formar

```math
 R_{r,k}(\lambda)=
  \sum_{\omega(d)=k}\sum_{h\bmod d}^{*}
           c^{(r)}_{d,h}\Delta_n(h/d-\lambda),
```

donde el asterisco restringe a unidades. El siguiente test es suficiente

```math
 \begin{aligned}
 \sum_{k=2}^{2m}\|R_{1,k}\|_{\ell^2(\Lambda)}&\le1/4,
 \\ \sum_{k=2}^{2m}|R_{1,k}(0)|&\le1/4,
 \\ \sum_{k=2}^{8m}|R_{4,k}(0)|&\le1 .
 \end{aligned}
 \tag{B5}
```

Son condiciones sobre funciones explícitas de la máscara. Las dos últimas solo usan la frecuencia cero. No presuponen una elección de fases bajas.

## 4. Peso y margen si se supera el test

La parte de (B4) formada por la constante y los primos individuales tiene vector de coeficientes de norma acotada, por (B4) y (B3). En el caso de la constante de $`g^4`$ se usa directamente (B3). La estimación del Gram en $`\{0\}\cup\Lambda`$ transporta esos coeficientes al intervalo con error $`o(1)`$ en norma dos. Además la constante de $`g`$ difiere de uno en a lo sumo $`1/8`$ y sus coeficientes de soporte un primo difieren en norma dos de $`-\beta v`$ en a lo sumo $`1/8`$ por (B3) y Parseval en $`\mathcal T`$. Con (B5) se obtiene

```math
 E g\le 11/8+o(1),\qquad
 E g^4\le C_0+1+o(1),\qquad
 \|\widehat g+\beta v\|_{\ell^2(\Lambda)}\le3/8+o(1).
```

Tomar $`M=8\sqrt{C_0+2}`$, $`g_M=\min(g,M)`$. Se tiene $`\|g-g_M\|_{L^2(E)}\le\sqrt{E g^4}/M\le1/8`$. Por gran criba y (B2) resulta

```math
 \mathcal B(\beta U+g_M)
 \le \beta ab/8+\sqrt{a+o(1)}(1/2+o(1))\lt2.
```

Escribir $`J=\beta+M`$ y usar

```math
 Y=\theta U+h,\qquad
 \theta=\frac{\beta}{J},\qquad h=\frac{g_M}{J}.
 \tag{B6}
```

Este peso está entre cero y uno. Aunque $`h`$ puede ser positivo en sitios ocupados, se lo carga completo incluso allí. Se obtiene

```math
 \theta a EU-(1-a)E h-\mathcal B(Y)
 \ge \frac{8-2-2}{J}-o(1).
 \tag{B7}
```

Para leerlo directamente, en cada sitio la contribución al exceso del grado bajo $`d_0`$ y el alto $`D`$ es al menos $`Y d_0-h`$. En un sitio ocupado basta $`Y\le1`$ y en uno libre basta $`h(d_0-1)\le(d_0-1)_+`$. La expansión baja y $`E U=b+o(1)`$ dan $`W/n\ge4/J-o(1)`$, uniformemente en todas las clases bajas. Es un margen fijo, posiblemente muy pequeño.

### Paso a R1 en una subfamilia

Uso la selección de [D, D10](../d/informe.md) con $`0\le h\le1-\theta U`$. Se conservan primos altos enteros con probabilidad $`\theta`$ independiente y se escribe $`U'`$ para su unión. El peso de R1 es

```math
 Y'=U'+(1-U')\frac{h}{1-\theta U}.
```

Para precisar el alcance, repartir los sitios de $`U`$ sin repetición entre las clases que los cubren y usar en lugar de $`U'`$ el indicador de los sitios cuyo dueño sobrevivió. El cambio está soportado en a lo sumo $`wn`$ posiciones, de coste $`o(1)`$ en media y en norma espectral por gran criba. Con ese indicador provisional la esperanza de $`Y'`$ es exactamente $`Y`$, y la del relleno añadido es $`h`$. Para el error cuadrático conjunto en $`\Lambda\cup\{0\}`$, por independencia basta sumar las normas espectrales al cuadrado de pesos $`F_q`$ acotados por uno y soportados en la clase de $`q`$. En los índices de esa clase las frecuencias $`q\Lambda`$ permutan $`\Lambda`$. Por gran criba en longitud $`\le n^{.5}+1`$, con factores de normalización explícitos,

```math
 \sum_{q\in H}\|\widehat F_q\|_{\ell^2(\Lambda\cup\{0\})}^2
 \ll \frac{n^{.5}+n^{.78}}{n^2}\sum_q\sum_x |F_q(x)|^2
 \ll n^{-.22}.
```

Lo mismo cubre el error de la masa del relleno. La masa recíproca seleccionada tiene varianza $`O(\sum_q q^{-2})=o(1)`$. Hay pues una subfamilia de masa $`\theta b+o(1)`$ para la que $`C(U')\le4/J+o(1)`$, frente al umbral $`a\theta b=8/J`$. La subfamilia puede depender de la máscara. Este argumento solo usa la aritmética de cada progresión completa, sin pedir que el conjunto de primos seleccionado sea un intervalo.

## 5. Qué exigiría una obstrucción

Para $`k\ge2`$ y $`\mathcal L=\Lambda`$ o $`\mathcal L=\{0\}`$, sea

```math
 T_{r,k}(\mathcal L)=\sum_{\lambda\in\mathcal L}
 \sum_{\omega(d)=k}\sum_{h\bmod d}^{*}
 |c^{(r)}_{d,h}\Delta_n(h/d-\lambda)|^2 .
```

Sin suponer (B5), siempre se tiene

```math
 T_{r,k}(\Lambda)\ll n^{-.22},\qquad
 T_{r,k}(\{0\})\ll n^{-1}.
 \tag{B8}
```

Para la primera cota, completar las rejillas de $`h/d`$ y $`j/p`$ excluyendo las diferencias nulas, que no estaban al principio porque $`d`$ es compuesto y $`h`$ es unidad. Para $`N=\mathop{\mathrm{mcm}}(d,p)`$ cada diferencia $`l/N`$ aparece $`dp/N`$ veces por el homomorfismo diferencia. La [cuenta de C en CR2](../../c/revision_relleno.md) da

```math
 \sum_{l=1}^{N-1}|\Delta_n(l/N)|^2\ll N/n
```

sumando $`\min(1,(2n\|l/N\|)^{-2})`$. Por tanto el coste es

```math
 \ll \frac1n\sum_{p\in P}p\sum_d \frac1d
 \le\frac{n^{.78}}n\prod_{p\in P}(1+1/p)\ll n^{-.22}.
```

La segunda cota sale con la rejilla única $`h/d`$. Para $`k=2`$ la suma en cero incluso en valor absoluto es $`O(n^{-.22}\log n)`$, pues cada $`d`$ cuesta $`O((\log n)/n)`$ por (B4) y suma geométrica, y hay a lo sumo $`n^{.78}`$ productos.


Para $`k=2`$ en $`\Lambda`$ también se puede eliminar la parte en que $`p\mid d`$. Para cada $`j/p`$ la diferencia recorre una subrejilla de paso $`1/d`$ sin cero. Sumar en $`d`$ cuesta a lo sumo $`O(n^{.39}\log n/n)`$ por frecuencia y $`O(n^{-.22}\log n)`$ en norma dos. Todo término aún peligroso usa, contando la frecuencia de salida si la hay, al menos tres primos bajos distintos.

Si falla el margen de (B7) a lo largo de una sucesión, al pasar a una subsucesión fallará (B5) en una misma línea y orden $`k\le8m`$. Para esa línea hay una constante $`c>0`$ con

```math
 \frac{\sum_{\lambda\in\mathcal L}|R_{r,k}(\lambda)|^2}
 {T_{r,k}(\mathcal L)}
 \ \ge
 \begin{cases}
 c n^{.22}&\mathcal L=\Lambda,
 \\ c n&\mathcal L=\{0\}.
 \end{cases}
 \tag{B9}
```

En efecto, la suma del numerador está separada de cero por el número fijo de órdenes y el denominador es positivo en ese caso. Se aplica (B8). El mismo requisito se fuerza si el exceso total es sublineal. Por ortogonalidad, al trasladar independientemente los perfiles $`f_p`$ en cada grupo y recalcular $`g`$, la **esperanza** del numerador es exactamente el denominador. Esto explica la escala de (B9). No se tiene libertad para hacer esos traslados sin cambiar los datos.

## 6. Por qué hay que conservar el peso inicial

El test (B5) **falla en algunas máscaras auténticas** incluso con $`w=o(1)`$. Conviene usar primero $`Y=U`$ si basta. El ejemplo muestra además el riesgo de estimar el cuarto momento antes de recortar.

Elegir todas las clases altas pasando por 1. Fuera de ese sitio son disjuntas. Por [la suma geométrica de A](../../a/informe.md), $`|\widehat U(j/p)|\ll n^{-.40}\log n`$ uniformemente, sumando el coste $`O(\#H/n)`$ de corregir el centro. Así $`\mathcal B(U)=o(1)`$, no se aplica ninguna de las dos eliminaciones de §1 para $`n`$ grande y $`\sum_p E_p f_p^2=o(1)`$. Sin embargo, para $`N=n-1`$,

```math
 n f_p(1)=p-1-\sum_{q\in H}
   \left(\lfloor N/q\rfloor-p\lfloor N/(pq)\rfloor\right)
 =p-1-\sum_{q\in H}\lfloor p\{N/(pq)\}\rfloor .
```

Escribo $`Q=n^{.60}`$. En $`Q/2\lt q\le Q`$ hay $`\gg Q/\log n`$ primos. Fijado $`p\in P`$, la cantidad de **enteros** $`q`$ de ese intervalo con $`\{N/(pq)\}\lt1/\log^2 n`$ es

```math
 O\left(Q/\log^2 n+N/(pQ)\right)=o(Q/\log n)
```

uniformemente. En efecto hay $`O(N/(pQ))`$ valores posibles de la parte entera, y en cada uno el intervalo tiene longitud $`O(pQ^2/(N\log^2 n))`$ por la derivada. Por tanto $`-f_p(1)\gg pQ/(n\log^3 n)`$ para todo $`p`$.

Por Taylor $`1-\mu_p\ll E_p f_p^2`$, de modo que $`\prod_p\mu_p=1-o(1)`$. Todos los $`y_p(1)`$ son positivos y, en $`n^{.39}/2\lt p\le n^{.39}`$, al menos de orden $`n^{-.01}/\log^3 n`$. Solo con los términos de grado $`m`$ de ese bloque se obtiene

```math
 F_m(1)\gg n^{.38m}/\log^{4m}n,\qquad
 E g^4\ge F_m(1)^8/n\to\infty .
```

El fallo del test aquí no refuta el peso recortado y menos aún R3. La comparación precisa una condición de parada. Para continuar habría que controlar la contribución **después** del recorte en las máscaras que no pasan ya la prueba inicial, o aprovechar la relación entre sus fases de orden acotado y las progresiones altas que las generan. La estimación diagonal (B8), por sí sola, no lo consigue.
