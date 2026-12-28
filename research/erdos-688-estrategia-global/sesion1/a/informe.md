# A · Restricciones de la onda a las progresiones altas

Sesión 1 de [R3](../../d/relleno.md), 28 de diciembre de 2026. Argumento escrito, base `2be2849`. **Queda abierta R3.** Doy una condición necesaria para que fracase [CR1](../../c/revision_relleno.md) y otra, con frecuencias enteramente libres, para que fracase R3. Se refieren a los valores en las progresiones completas y no usan un recuento de cruces locales.

## 1. Qué debería suceder en las amplitudes intermedias

Uso la primera pareja de D. Sean $`P=(n^{.368},n^{.39}]`$, $`H=(n^{.50},n^{.60}]`$ en primos, de masas recíprocas con límites $`a,b`$. En $`[1,n]`$ uso la media $`E`$ y $`e(t)=\exp(2\pi i t)`$. Para una clase por cada $`q\in H`$, escribo

```math
 x_q(k)=z_q+qk,\quad 1\le z_q\le q,\quad 0\le k\lt K_q,\quad
 K_q=\lfloor(n-z_q)/q\rfloor+1.
```

El grado alto es $`D`$, la unión tiene indicadora $`U`$, $`Z=1-U`$, $`G=D-U`$, $`w=E G=o(1)`$. Pongo $`\Lambda=\{j/p:p\in P,\ 1\le j\lt p\}`$, $`L=1-a`$ y

```math
 f(x)=\sum_{\lambda\in\Lambda}c_\lambda e(\lambda x),\quad
 c_\lambda=\widehat U(\lambda)=E(U(x)e(-\lambda x)),\quad
 A^2=\sum_\lambda |c_\lambda|^2.
```

Por la [estimación para el grado alto](../../a/informe.md) y gran criba, $`\|c\|_2=O(1)`$, $`\|c\|_\infty\le w+O(n^{-.40}\log n)`$, $`E Df=o(1)`$. Un fallo del margen de CR1 exigiría en una subsucesión

```math
 A^2-E Z\Psi(-f-bL)\ge ab^2-o(1),
 \qquad \Psi(y)=y_+^2-(y-1)_+^2.
```

En particular $`-E G f=E U f+o(1)=A^2+o(1)\ge ab^2-o(1)`$. En $`|f|\le M`$ el coste absoluto es a lo sumo $`Mw`$. En $`|f|\ge 2n^{.195}`$ es $`o(1)`$ por [C3](../../c/revision_a.md), pues $`\|c\|_2\le\sqrt{EU}+o(1)\lt1`$. En las progresiones definir

```math
 g_q(k)=\frac{G(x_q(k))}{D(x_q(k))}
        1_{\{M\lt |f(x_q(k))|\lt 2n^{.195}\}}.
```

El cociente tiene denominador positivo y cada sitio aparece $`D(x)`$ veces. Para todo $`M`$ fijo, o $`M\to\infty`$ con $`Mw=o(1)`$, resulta

```math
 -\frac1n\sum_{q\in H}\sum_{k\lt K_q} f(x_q(k))g_q(k)
       \ge ab^2-o(1),\qquad
 \frac1n\sum_{q,k}g_q(k)\le w.
 \tag{A1}
```

## 2. Un test global con frecuencias móviles

En esta sección permito en $`f`$ cualesquiera coeficientes complejos con $`\|c\|_2\le1`$. Para una lista $`\mathcal A`$ de a lo sumo $`n^{.003}`$ pares reales $`(\alpha,\beta)`$, incluso elegidos después de conocer las clases y los coeficientes, vale

```math
 \frac1n\sum_{q\in H}
 \max_{(\alpha,\beta)\in\mathcal A}
 \left|\sum_{k\lt K_q} f(x_q(k))e(k(\alpha q+\beta))\right|
 \ll \|c\|_\infty+n^{-.0003}.
 \tag{A2}
```

El máximo se toma **por separado en cada primo**. El parámetro $`\beta`$ modula la posición en la progresión, mientras que $`\alpha`$ modula el entero físico. Permito también reemplazar $`e(k(\alpha q+\beta))`$ por una combinación de esas ondas cuyos coeficientes tienen suma de módulos a lo sumo uno en cada $`q`$. No se sigue este control para $`\beta\ne0`$ de que $`D`$ tenga pequeña transformada fuera de la componente constante.

**Prueba.** Trabajar en un bloque $`Q\le q\lt 2Q`$ empezando en $`Q=\sqrt n`$, con $`K=n/Q`$, $`N=n^{.39}`$. Se tiene $`n^{.40}\le K\le Q`$. Con factores absolutos, cada frecuencia $`\lambda`$ pesa, después de dividir por $`K`$, a lo sumo

```math
 \min\{1,(K\|q(\lambda+\alpha)+\beta\|)^{-1}\}.
```

El peso de $`q`$ en la suma normalizada es $`1/Q`$. Para mayorar el mínimo usamos la suma sobre $`\delta=2^j/K`$ desde $`j=0`$ hasta el primer $`\delta\ge1/2`$, con indicador de distancia $`\le\delta`$ y factor $`O(1/(K\delta))`$.

A cada $`\lambda,\alpha`$ asociar por Dirichlet una fracción reducida $`a'/t`$ tal que

```math
 \lambda+\alpha=a'/t+\gamma,\qquad
 1\le t\le 4Q,\qquad W=Q|\gamma|\le 1/(4t).
```

En efecto, se toman $`\lfloor4Q\rfloor+1`$ múltiplos consecutivos empezando en cero y la menor distancia circular entre dos de ellos es a lo sumo $`1/(\lfloor4Q\rfloor+1)`$. Si $`t\delta\ge1`$, la restricción a $`q a'/t+\beta`$ de distancia a un entero $`\le\delta+2W`$ deja $`O(t\delta)`$ residuos de $`q\bmod t`$, cada uno con $`O(Q/t)`$ enteros. Al sumar en $`\lambda`$ utilizando $`\sum |c_\lambda|\le N`$, esto cuesta $`O(N/K)`$ por par y escala.

En lo que queda $`t\delta\lt1`$, de modo que $`t\lt K\le q`$. Cada $`q`$ admisible obliga a que

```math
 \|\beta-r/t\|\le3B,\qquad
 r\equiv-qa'\pmod t,\qquad (r,t)=1,\qquad B=\max(\delta,W).
```

La reducción de la fracción importa aquí. Para $`\lambda`$ fija hay $`O(1)`$ candidatos $`r`$ pues $`Bt\le1`$, y cada uno determina $`q\bmod t`$. Si $`B=\delta`$, hay $`O(Q/t)`$ posibles $`q`$. Si $`B=W\gt\delta`$, sobre ese residuo la parte $`q\gamma`$ recorre un intervalo de longitud a lo sumo $`W`$ con paso absoluto $`tW/Q`$.

Hay entonces $`O(1+Q\delta/(tW))`$ términos. La unidad se absorbe porque $`Q\delta\ge1`$. En ambos casos la fracción, con denominador $`Q`$, de enteros admisibles es $`O(\delta/(tB))`$.

**Una posible resonancia principal.** Si $`t\le n^{.008}`$ y $`KB\le n^{.008}`$, para cada $`q,\alpha,\beta`$ hay a lo sumo una $`\lambda`$ entre todas las escalas de este caso. La fracción reducida $`r/t`$ queda fijada módulo uno por la separación $`n^{-.016}`$ y el radio $`3n^{.008}/K`$. Luego $`a'\bmod t`$ está determinado porque $`q`$ es invertible. Finalmente $`\lambda`$ está a distancia $`\le n^{.008}/n`$ de $`a'/t-\alpha`$. La separación de $`\Lambda`$ es al menos $`n^{-.78}`$. Para no perder un logaritmo, sumar los factores geométricos $`1/(K\delta)`$ de esa única frecuencia antes de tomar el máximo por $`q`$. El coste es $`O(\|c\|_\infty)`$ por primo con su peso $`1/Q`$. Al reunir los bloques el coste sigue siendo $`O(\|c\|_\infty)`$ porque $`\sum_{q\in H}1/q=O(1)`$.

**Las demás resonancias.** Para un par de la lista, subdividir en cajas diádicas $`t\asymp T`$, $`B\asymp B_0`$. Hay $`O(1+T^2 B_0)`$ opciones de $`r/t`$ por separación. Para cada una hay $`O(T)`$ numeradores $`a'\bmod t`$, y luego $`O(1+N^2B_0/Q)`$ opciones de $`\lambda`$ por la separación anterior.

Cada $`\lambda`$ pesa $`O(1/(KTB_0))`$ por el recuento en $`q`$. Por Cauchy y por la cota trivial de la norma uno, el coste por caja y escala es

```math
 \ll \frac1{K B_0}\min\left\{
   \sqrt{(T^{-1}+TB_0)(1+N^2B_0/Q)},\, N/T\right\}
 \ll (T K B_0)^{-1/2}+\min\{\sqrt{T/K},N/T\}.
```

En el último paso uso $`1+N^2B_0/Q\ll KB_0`$ por $`KQ=n`$. El primer sumando es $`O(n^{-.004})`$ fuera de la resonancia principal. El segundo está acotado por $`(N/K)^{1/3}\le n^{-1/300}`$, separando en $`T=(N^2K)^{1/3}`$. Pagar $`n^{.003}`$ pares y todos los logaritmos todavía deja $`O(n^{-.0003})`$. Así queda (A2).

**Consecuencia para CR1.** Si $`g_q`$ en (A1) se pudiera aproximar por

```math
 m_q(k)=\sum_{(\alpha,\beta)\in\mathcal A}
                 b_{q,\alpha,\beta} e(k(\alpha q+\beta)),\qquad
 \max_q \sum_{\alpha,\beta}|b_{q,\alpha,\beta}|\le R,
```

con $`R(w+n^{-.0003})=o(1)`$, entonces sería necesario que

```math
 \frac1n\sum_{q,k}|f(x_q(k))|\,|g_q(k)-m_q(k)|
 \ge ab^2-o(1).
 \tag{A3}
```

Se admite elegir simultáneamente todos los parámetros a la vista de la obstrucción. La estimación debe conservar los pesos de las amplitudes. Una aproximación con error $`o(1)`$ en media simple no bastaría, pues $`g_q`$ ya tiene media pequeña.

## 3. Una variante de CR1 con modulación libre

Para distinguir lo que exige la cota cuadrática de lo que necesita R3, fijo $`r_\lambda=b/p`$ para $`\lambda=j/p`$ y defino

```math
 J_r(z)=|z|^2-(|z|-r)_+^2,\qquad
 d_\lambda=\frac{c_\lambda}{\max(1,|c_\lambda|/r_\lambda)},\qquad
 F(x)=\sum_\lambda d_\lambda e(\lambda x).
```

Es la función de Huber cuadrática en el origen y lineal en el exterior, con la normalización indicada. El uso del recorte surgió también en el intercambio con B. Poner $`h=Z\min(1,(-F-bL)_+)`$. Para el [mínimo de D](../../d/relleno.md) vale

```math
 C(U)\le ab+
 \frac{\sum_\lambda J_{r_\lambda}(c_\lambda)-ab^2
             -E Z\Psi(-F-bL)}{2b}+o(1).
 \tag{A4}
```

En efecto $`2r|z|\le r^2+J_r(z)`$, con igualdad para $`|z|\ge r`$. Además

```math
 J_r(z+h')\le J_r(z)+2\Re(\overline{d}\,h')+|h'|^2,\qquad
 d=z/\max(1,|z|/r).
```

La segunda se sigue de $`J_r(z)=\min_v(|z-v|^2+2r|v|)`$ usando en $`z+h'`$ el minimizador $`v=z-d`$ de $`z`$, que se obtiene minimizando sobre el rayo de $`z`$. Sumar para $`h'=\widehat h(\lambda)`$, usar el Gram de CR1 para el término cuadrático y minimizar $`h^2+2h(F+bL)`$ en cada sitio da (A4).

Como $`J_r(c)=2\Re(\bar d c)-|d|^2`$, un fallo de R3 con $`w=o(1)`$ exige

```math
 -E G F \ge \tfrac12\left(ab^2+\sum_\lambda |d_\lambda|^2+
                        E Z\Psi(-F-bL)\right)-o(1).
 \tag{A5}
```

Se usa $`E D F=o(1)`$ como en §1. El mismo recorte de amplitudes de (A1) sirve para $`F`$. Esta vez vale directamente

```math
 \max_{q\in H,\theta\in\mathbb R}
 \frac1{K_q}\left|\sum_{k\lt K_q} F(x_q(k))e(k\theta)\right|
 \ll n^{-.01}\log n .
 \tag{A6}
```

En cada primo $`q`$ las frecuencias $`qj/p`$ recorren por permutación la misma rejilla de cada $`p`$. En $`p\asymp Y`$ quedan separadas por $`\gg Y^{-2}`$. Para la frecuencia más cercana a $`-\theta`$ usar el peso $`O(1/Y)`$. Para las demás sumar la cota geométrica por orden de distancias, que cuesta en total $`O(Y\log n/K_q)`$. Sumar los bloques da (A6). Es la separación de [C17](../../../erdos-688-dos-franjas/retornos/c/espectro.md) tras permutar la rejilla.

Sea ahora $`g_q^F`$ el peso del §1 con $`F`$ en lugar de $`f`$ y sean $`\widetilde g_q^F(j)`$ sus coeficientes discretos en la rejilla de longitud $`K_q`$, normalizados por $`K_q^{-1}`$.

## 4. La obstrucción necesitaría una masa positiva de progresiones difíciles

Esta condición no se satisface con una sola progresión extremal. En un fallo de R3, definir

```math
 J=\left\{q\in H:\ \sum_{j=0}^{K_q-1}
            |\widetilde g_q^F(j)|>\frac{K_q}{n^{.39}\log^2 n}\right\},
 \qquad s_J=\sum_{q\in J}\frac1q .
```

Entonces

```math
 s_J\ge ab^2-o(1).
 \tag{A7}
```

En efecto, en $`q\notin J`$ la inversión de Fourier y la prueba de (A6), con cota $`O(n^{-.368}+n^{.39}\log n/K_q)`$, dejan un coste $`o(1)`$ uniforme por media de progresión. El recorte de amplitudes de §1 se puede retirar a coste total $`o(1)`$ también sobre cualquier subconjunto, porque las estimaciones en ambos extremos son absolutas.

Para una subfamilia arbitraria $`J`$, aun elegida después de conocer los grados, denotar su grado por $`D_J`$, y poner $`Y_J=D_J/D`$ en $`U`$ y cero fuera. La contribución al primer miembro de (A5) procedente de $`J`$ es exactamente

```math
 -E(D_J-Y_J)F = E Y_J F+o(1)
 \le \sqrt{s_J}\left(\sum_\lambda |d_\lambda|^2\right)^{1/2}+o(1).
```

Aquí la separación de $`D_J`$ es uniforme por la suma de módulos del [informe de A](../../a/informe.md), y $`E Y_J^2\le E D_J=s_J+o(1)`$. Comparar con (A5) y completar el cuadrado da (A7).

También vale (A7) para un fallo de CR1 si se define $`J`$ como el conjunto de progresiones donde no se logra representar $`g_q`$ por $`m_q`$ de (A3) para una lista fijada, con el presupuesto de (A3) y error de media ponderado por $`|f|`$ a lo sumo $`1/\log n`$ en cada progresión. En las buenas se aplica (A2) y en $`J`$ se usa $`F=f`$ en el razonamiento anterior. Queda $`A^2\le\sqrt{s_J}A+o(1)`$, y $`A^2\ge ab^2-o(1)`$.

En particular $`ab^2>.0019`$, mientras que los primos por encima de $`n^{.599}`$ tienen masa límite $`\log(.60/.599)\lt .00167`$. Por tanto (A7) para R3 exige, en una masa recíproca mayor que $`.0002`$, un coste de Fourier de $`g_q^F`$ superior a $`(1-o(1))n^{.011}/\log^2 n`$. Esto es compatible con la cota trivial de Cauchy $`\sqrt{K_q}`$. La condición de amplitudes afecta a todo el peso $`g_q^F`$, no a un solo sitio.

## 5. Separación de la máscara adversaria de C frente a todas las genuinas

El [modelo de C, §§1–3](../c/informe.md) conserva la separación espectral del grado y hace fallar R3 después de liberar los pasos altos. En esa construcción $`d`$ cuenta las tres clases $`z_p,z_p+1,z_p+2`$ por cada primo bajo, con $`z_p`$ uniformes e independientes. **La máscara resultante $`U_C`$ queda a distancia macroscópica incluso de las máscaras altas genuinas elegidas después de ver todo el sorteo.** Con probabilidad tendente a uno sobre las fases bajas, uniformemente en todas las clases altas auténticas y en las terminaciones de ese modelo,

```math
 E|U-U_C|\ge 2b(1-e^{-3a})-o(1)
 \quad\text{si } w=o(1).
 \tag{A8}
```

Es importante mantener la procedencia aleatoria de los $`z_p`$. La afirmación no se extiende aquí a todos los perfiles excepcionales.

**Prueba.** Para cada clase alta $`X_{q,z}`$, de longitud $`K\gg n^{.40}`$, formo la distribución empírica de $`d`$ en toda la progresión. La esperanza de la proporción con $`d=j`$ es $`\Pr(B=j)`$, donde $`B`$ es la suma de Bernoulli independientes de parámetros $`3/p`$. Cambiar una fase baja puede modificar a lo sumo $`6(K/p+1)`$ términos, pues el índice recorre la rejilla módulo $`p`$ por permutación en cada tramo de longitud $`p`$. La suma de los cuadrados de las sensibilidades de la proporción está así acotada por

```math
 O\left(\sum_{p\in P}p^{-2}\right)=O(n^{-.368}).
```

Por diferencias acotadas, como en [B-73, §2](../../../../erdos/688/research/packets/extension/informe.md), salvo probabilidad $`\exp(-\Omega(n^{.008}))`$, todas las proporciones para $`q,z`$ y $`j\le\log n`$ difieren de sus esperanzas en $`O(n^{-.18})`$. La unión cuesta solo un factor polinómico. Las colas se controlan por complemento y $`\Pr(B\gt\log n)=o(1)`$. Por tanto, para toda función $`0\le\varphi\le1`$, incluso posterior al sorteo, y para todo grado alto genuino,

```math
 E U\varphi(d)=b\,\mathbb E\varphi(B)+O(w)+o(1).
```

En efecto, la fórmula para $`D`$ se obtiene sumando sobre las progresiones con sus pesos $`K/n`$, y la sustitución cuesta a lo sumo $`w`$. En particular la masa en $`U`$ con $`d>0`$ es $`b(1-e^{-3a})+o(1)`$ si $`w=o(1)`$. En el modelo de C, $`U_C`$ solo ocupa originalmente $`d=0`$ o $`d=m`$, con $`m\to\infty`$. Esta segunda parte tiene densidad $`o(1)`$ por $`Ed=O(1)`$. Se conserva la conclusión si se cambian $`o(n)`$ bits al ajustar la masa. Como ambas uniones tienen densidad $`b+o(1)`$, la diferencia simétrica paga dos veces la discrepancia, y queda (A8).

El mismo razonamiento permite tomar en (A8) un perfil de C después de inspeccionar hasta $`\exp(n^{.36})`$ perfiles sorteados de antemano con la misma ley marginal. En ese caso usar precisión $`n^{-.003}`$ en lugar de $`n^{-.18}`$, con exponente de concentración $`.368-.006=.362`$. No se alcanza una unión sobre todas las fases posibles.

**Alcance.** El argumento de distribución en progresiones se inspira en la concentración de B-73 para la clase libre. Aquí permite una distancia cuantitativa frente al nuevo adversario del relleno, pero no descarta que un adversario distinto presente una señal parecida. Las condiciones (A3) y (A7) no se han probado imposibles para progresiones genuinas. En particular sigue sin demostrarse una mejora de $`1/e`$.

El [control racional](control.py) comprueba los márgenes de exponentes, la identidad cuadrática del recorte de coeficientes y la razón de que se necesite una masa fija en (A7). No verifica las estimaciones asintóticas.
