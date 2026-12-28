# C · Restricciones deterministas antes del transporte

Sesión 2, 28 de diciembre de 2026. **Resultado parcial para [D11](../../sesion1/d/fases.md).** Controlo el grado alto en toda la circunferencia. Aplicado al exceso, esto permite retirar de cada logaritmo tanto armónicos aislados elegidos a posteriori como progresiones de frecuencias de longitud variable. También doy un criterio aritmético suficiente para D11 por divisibilidad polinómica, estable bajo errores. Todas las clases de este informe son auténticas. No se sortean traslaciones.

Sean $`P=(n^{.368},n^{.39}]`$ y $`H=(n^{.50},n^{.60}]`$ en primos, con masas recíprocas límite $`a,b`$. Cada $`q\in H`$ tiene una clase $`z_q`$. Denotar por $`D`$ el grado de esas clases en $`[1,n]`$, $`U=1_{\{D>0\}}`$, $`G=D-U`$ y suponer $`w=E G=o(1)`$ para la media del intervalo. Poner $`e(t)=\exp(2\pi it)`$, $`\widehat V(t)=E V(x)e(-tx)`$ y $`\Lambda=\{j/p:p\in P,\ 1\le j\lt p\}`$. Sobre $`\mathbb Z/p`$ usaré $`E_p`$ y transformadas normalizadas con la media del grupo. En particular,

```math
 f_p(z)=pE(U1_{x\equiv z\bmod p})-EU,\qquad
 \widehat f_p(j)=\widehat U(j/p)\quad (j\ne0).
```

Por [B1](../../sesion1/b/informe.md) y el Gram de [CR1](../../c/revision_relleno.md), con una constante absoluta $`C_0`$,

```math
 -1\le f_p\le u:=w+C_0n^{-.01},\qquad
 s_p=E_p f_p^2,\qquad \sum_p s_p\le 2 .
```

## 1. Frecuencias no necesariamente racionales

La retirada de armónicos en $`\Lambda`$ también la obtiene A en esta sesión por otra vía. Uso aquí una variante formulada para cualquier frecuencia real. Con $`\|\cdot\|`$ distancia al entero, para $`\theta\notin\mathbb Z`$ vale

```math
 |\widehat D(\theta)|
 \ll n^{-.40}\log n+\frac1{n\|\theta\|}.
 \tag{C1}
```

La prueba vale para toda subfamilia. En un bloque $`Q\le q\lt2Q`$, $`Q\ge\sqrt n`$, sea $`K=n/Q\le Q`$. La suma geométrica da la cota

```math
 \frac Cn\sum_{q}\min(K,\|q\theta\|^{-1}).
```

Como en [A2](../../sesion1/a/informe.md), por aproximación de Dirichlet escribir $`\theta=h/t+\gamma`$, $`(h,t)=1`$, $`1\le t\le4Q`$, $`|\gamma|\le1/(4Qt)`$. Si $`t\ge2`$, para $`qh\not\equiv0\bmod t`$ y $`j=t\|qh/t\|\ge1`$ se tiene $`\|q\theta\|\ge j/(2t)`$. Cada $`j`$ recibe a lo sumo $`O(Q/t)`$ enteros del bloque, así que suman $`O(Q\log n)`$ antes del factor $`C/n`$. Si $`t\mid q`$, necesariamente $`q=t`$ por primalidad y el coste es a lo sumo $`K\le Q`$. Para $`t=1`$ vale $`\|q\theta\|=q\|\theta\|`$. Sumar en los bloques diádicos y usar $`\sum_{q\in H}1/q=O(1)`$ en el último caso prueba (C1).

Hay un refuerzo aportado por B. Si $`b'_n=\sum_{q\in H}1/q`$, se tiene de hecho

```math
 \sup_{\theta\in\mathbb R}
 \left|\widehat {D-b'_n}(\theta)\right|\ll n^{-.40}\log n .
 \tag{C1b}
```

Cuando $`\|\theta\|\ge 1/(2n^{.60})`$, basta (C1) y suma geométrica para el término constante. En otro caso, comparar una clase con el promedio de todas las clases módulo $`q`$. Tomando representantes entre uno y $`q`$, las longitudes difieren en a lo sumo uno. Tras igualarlas al mínimo, el diámetro de las fases iniciales es $`O(q\|\theta\|)`$ y la suma restante sin normalizar vale en módulo a lo sumo $`O(1/(q\|\theta\|))`$, por $`q\|\theta\|\le1/2`$. El coste es $`O(1)`$ por primo, incluido $`\theta=0`$ donde solo intervienen las longitudes. Sumar y dividir por $`n`$ da (C1b).

Sea $`\Gamma`$ una familia de $`M`$ frecuencias con separación circular $`\delta`$ y $`V=\sum_{\Gamma} c_\lambda e(\lambda x)`$. Al expandir el cuadrado, la parte singular de (C1) fuera de la diagonal suma en cada fila $`O(\log(2M)/(n\delta))`$. Por $`2|c_\lambda c_\mu|\le |c_\lambda|^2+|c_\mu|^2`$,

```math
 E D|V|^2\ll
 \left(1+M n^{-.40}\log n+\frac{\log(2M)}{n\delta}\right)
 \sum_\Gamma |c_\lambda|^2 .
 \tag{C2}
```

La misma cota, multiplicada por $`w`$, sirve para $`|E GV|^2`$ por Cauchy. En particular para $`\Gamma\subseteq\Lambda`$, $`\delta=n^{-.78}`$ y $`M\le n^{.40}/\log n`$, por dualidad y (C1) en cada frecuencia,

```math
 \sum_{\Gamma}|\widehat U(\lambda)|^2
 \ll w+n^{-.40}\log n .
 \tag{C3}
```

En el término de $`D`$ usé $`\|\lambda\|\ge n^{-.39}`$. El límite de tamaño se puede reemplazar por un múltiplo fijo, cambiando la constante. Las elecciones de frecuencias pueden hacerse al final.

Como contraste, (C1) es compatible con un pico de tamaño comparable con $`1/q`$ procedente de una sola clase alta. El término singular no es prescindible en toda la circunferencia, porque si $`\|\theta\|=o(1/n)`$ entonces $`\widehat D(\theta)=b+o(1)`$.

## 2. El logaritmo y los productos de D11

Sea $`\beta=8/(ab)`$ y $`A_p=1-\beta f_p`$. Trataré a la vez

```math
 L_p=\log A_p,\qquad L_p=A_p^{it}-1\quad (|t|\le T,\ T\text{ fijo}).
```

En ambos casos $`L_p=\gamma f_p+r_p`$, con $`|\gamma|\ll_{\beta,T}1`$ y $`|r_p|\ll_{\beta,T} f_p^2`$, por Taylor en $`A_p\ge1/2`$. Las constantes siguientes pueden depender de $`\beta,T`$. Para conjuntos elegidos libremente $`\Gamma_p\subseteq(\mathbb Z/p)\setminus\{0\}`$ poner

```math
 \mathcal L(\Gamma)=\sum_p\sum_{j\in\Gamma_p}|\widehat L_p(j)|^2.
```

### 2.1. Armónicos sin estructura

Para cualesquiera $`|\Gamma_p|\le n^{.009}`$, incluso los de mayor módulo en cada grupo, se tiene

```math
 \mathcal L(\Gamma)\ll w+n^{-.0005}.
 \tag{C4}
```

La parte lineal se paga con (C3), pues $`\sum_p|\Gamma_p|\le n^{.399}`$. Hay a lo sumo $`2n^{.0095}`$ primos con $`s_p\ge n^{-.0095}`$. Para ellos **todas** las frecuencias no nulas juntas son a lo sumo $`2n^{.3995}`$. Aplicar (C3) da una cota $`O(w+n^{-.40}\log n)`$ para la suma de $`s_p`$ en esos primos, suficiente también para sus $`E_p|r_p|^2`$. Para los demás usar $`|\widehat r_p(j)|\ll s_p`$, con coste a lo sumo $`O(n^{.009}\sum_{p:s_p\lt n^{-.0095}} s_p^2)=O(n^{-.0005})`$.

### 2.2. Conjuntos de suma reducida

Para cada $`\Gamma_p`$ no vacío, supóngase que existe $`S_p\subseteq\mathbb Z/p`$ y un desplazamiento $`c_p`$ tales que, con $`\kappa>0`$ fijo,

```math
 |S_p\cap(S_p+j-c_p)|\ge\kappa |S_p|>0
 \quad(j\in\Gamma_p),\qquad
 \sum_p |S_p-S_p|\le n^{.40}/\log n .
 \tag{C5}
```

La suma para este test incluye solo los primos con $`\Gamma_p`$ no vacío. Entonces

```math
 \mathcal L(\Gamma)\ll_\kappa u+\sqrt{w+n^{-.40}\log n}=o(1).
 \tag{C6}
```

Para una progresión de frecuencias en cada grupo se puede tomar $`S_p`$ la progresión con el mismo paso y longitud duplicada, truncada a $`p`$, y $`c_p`$ el primer término. Sirve $`\kappa=1/2`$ y $`|S_p-S_p|\le4|\Gamma_p|`$. También se puede tomar $`S_p=\Gamma_p\cup(\Gamma_p+\Gamma_p)`$ y $`c_p=0`$ si $`|S_p|\ll|\Gamma_p|`$ y la suma de las diferencias está dentro del presupuesto. Para (C5) no se requiere que el desplazamiento sea el mismo en primos distintos.

**Prueba.** La parte lineal se retira por (C3), porque $`\Gamma_p\subseteq c_p+S_p-S_p`$. Para los demás términos emplear el núcleo positivo

```math
 K_p(z)=\frac{1}{|S_p|}\left|\sum_{j\in S_p}e(jz/p)\right|^2,\qquad
 \widehat K_p(j)=\frac{|S_p\cap(S_p+j)|}{|S_p|}.
```

Con convolución de media, multiplicar $`r_p`$ por $`e(-c_p z/p)`$, usar Parseval y luego tomar módulos dentro de la convolución. Como $`K_p\ge0`$ y $`\widehat K_p\ge0`$,

```math
 \kappa\sum_{j\in\Gamma_p}|\widehat r_p(j)|^2
 \le E_p\big[|r_p|(K_p*|r_p|)\big].
```

Para $`-1\le y\le u\le1`$ se cumple $`y^2\le2u-y`$. Así $`|r_p|\ll 2u-f_p`$. Utilizar esta cota solo dentro de la convolución. Como $`E_p K_p=1`$, al sumar resulta una cota por una constante multiplicada por

```math
 2u\sum_p E_p|r_p|+
 \left(\sum_p E_p|r_p|^2\right)^{1/2}
 \left(\sum_p\sum_{j\in(S_p-S_p)\setminus\{0\}}
              |\widehat f_p(j)|^2\right)^{1/2}.
```

Los dos primeros sumatorios están acotados por Taylor y la suma de $`s_p`$. El último lo controla (C3). No se ha sumado $`u^2`$ sobre los primos, lo que habría requerido una tasa para el exceso. Queda probado (C6).

### 2.3. Cómo se retiran los coeficientes sin perder el producto

Para los logaritmos, simetrizar por conjugación los conjuntos de (C4) o (C5), pagando dos veces la cota. Se pueden usar a la vez un número fijo de selecciones. Retirar los coeficientes indicados, conservando el término constante de cada logaritmo. La diferencia de las sumas $`R`$ tiene norma dos $`o(1)`$ en el producto independiente por ortogonalidad y también en el intervalo por el Gram. El nuevo logaritmo total $`R'`$ es real.

Por la desigualdad $`|e^{ity}-e^{ity'}|\le |t||y-y'|`$ y las dos cotas de análisis de D11,

```math
 \sup_{|t|\le T}\left|\rho(t)-
 N\big((\mathcal I-\mathcal P)e^{itR'}\big)\right|=o(1).
 \tag{C7}
```

Esto prueba la estabilidad de la comparación de D11. No se afirma que $`R'`$ proceda de una segunda máscara. Para los coeficientes de $`A_p^{it}`$ las cotas (C4) y (C6) se pueden usar directamente en cualquier emparejamiento con vectores de norma dos acotada. Borrar esos coeficientes en los factores antes de multiplicar no está justificado por ese solo dato.

La conclusión incluye una condición suficiente. Si, salvo una energía $`o(1)`$, todo el espectro **no constante** de los logaritmos está dentro de tales selecciones, entonces $`\rho(t)=o(1)`$ uniformemente para $`|t|\le T`$. Basta aplicar (C7) y retirar también el resto mediante su norma dos. La fase constante tiene error $`o(1)`$ por suma geométrica. Recíprocamente, un fallo con $`\rho(t)\ge\eta>0`$ exige energía al menos $`c_T\eta^2`$ fuera de cualquier número fijo de selecciones, por el mismo argumento cuantitativo.

## 3. Restricciones aritméticas en los dos lados de las fases

Aquí uso el mecanismo de divisibilidad para centros racionales de [pendiente alta](../../../../erdos/688/research/packets/pendiente_alta/informe.md) y para polinomios de [marcas exactas, §4](../../../../erdos/688/research/packets/marcas_exactas/informe.md). Doy los costes de transporte de D11, permitiendo excepciones y parámetros que varían con $`n`$.

Sea $`F\in\mathbb Z[X]`$ no nulo, de grado $`d`$, y poner

```math
 B=1+d+\log_n\big(\max_i |[X^i]F|\big).
```

En cada $`x\in[1,n]`$ que no sea raíz entera, $`\log_n|F(x)|\le 2B`$ y por tanto $`O(B)`$ primos de $`P\cup H`$ dividen $`F(x)`$. El polinomio se puede elegir después de conocer las clases.

### 3.1. El coste de las raíces enteras

Para $`J\subseteq H`$ denotar por $`D_J,U_J,G_J`$ las versiones restringidas a esas clases. Si $`V`$ es cualquier función real con $`0\le V\le G`$, entonces

```math
 \sum_{\lambda\in\Lambda}|\widehat V(\lambda)|^2
 \ll n^{.39}w^2+n^{-.02}.
 \tag{C8}
```

En el desarrollo del cuadrado el núcleo a distancia $`h`$ es $`\sum_p(p1_{p\mid h}-1)`$. Fuera de cero tiene módulo $`O(n^{.39})`$, porque para $`0\lt |h|\le n`$ solo dos de estos primos pueden dividirlo. En cero cuesta a lo sumo $`n^{.78}`$. Dos progresiones altas distintas tienen a lo sumo una posición común por $`q q'>n`$. De ahí $`ED^2\le ED+(\# H)^2/n\ll n^{.20}`$, así que el coste en cero es $`O(n^{.78}ED^2/n)`$. Esto prueba (C8).

En particular, cuando $`w\le n^{-.20}`$ la energía del exceso en las bajas es $`o(1)`$ sin más condiciones. La del grado $`D`$ es $`O(n^{-.02}\log^2 n)`$ por (C1). Por tanto en ese caso ya se tiene $`\sum s_p=o(1)`$ y D11 por su §4.

Suponer pues $`w>n^{-.20}`$ y $`B w=o(1)`$. En particular $`d\le n^{.20}`$ eventualmente. Para el conjunto $`R_0`$ de raíces enteras en el intervalo,

```math
 \sum_{x\in R_0} D(x)\le\#H+\binom{d}{2}\ll n^{.60}.
 \tag{C9}
```

En efecto, si una etiqueta alcanza $`k`$ raíces aporta a lo sumo $`1+\binom k2`$, y una pareja de sitios distintos comparte a lo sumo una etiqueta alta. Así el coste de todas las raíces en norma dos de las transformadas sobre $`\Lambda`$ es $`O(n^{.39+.60-1})`$ para cualquier función dominada en módulo por $`D`$ allí.

### 3.2. Un criterio en las clases altas

Sea $`J=\{q\in H:q\mid F(z_q)\}`$, $`\xi=\sum_{q\notin J,\ q\in H}1/q`$. Si $`B w=o(1)`$, entonces

```math
 \sum_p s_p\ll \xi+B w+o(1).
 \tag{C10}
```

En particular, si $`\xi=o(1)`$ se prueba la hipótesis de D11 para todas las frecuencias fijas, uniformemente en compactos. Se permiten grados crecientes y coeficientes de altura mayor que cualquier potencia fija de $`n`$ siempre que $`B w=o(1)`$.

En efecto, si no se aplicó ya (C8), fuera de $`R_0`$ se tiene $`D_J\ll B`$, luego $`E G_J^2 1_{R_0^c}\ll B w`$. La transformada del exceso de $`J`$ se controla por el Gram allí y (C9) en el resto. La de $`D_J`$ es despreciable por (C1). Finalmente $`E|U-U_J|^2\le\xi+O(n^{-.40})`$, por suma de longitudes. Aplicar el Gram otra vez da (C10).

### 3.3. Un criterio en los residuos bajos, sin hipótesis algebraica en las altas

Sea $`R_p=\{z\bmod p:p\mid F(z)\}`$. Para toda elección de las clases altas y $`B w=o(1)`$,

```math
 \sum_{p\in P}E_p 1_{R_p}|f_p|^2\ll B w+o(1).
 \tag{C11}
```

No es necesario exigir que el coeficiente principal sea invertible. Para demostrarlo, definir

```math
 g_p(z)=pE(G1_{x\equiv z\bmod p}),\qquad
 e_p(z)=pE(D1_{x\equiv z\bmod p})-ED .
```

Entonces $`f_p=w-g_p+e_p`$, $`0\le g_p\le b+o(1)`$ por el resto chino y $`\sum_p E_p|e_p|^2=O(n^{-.02}\log^2n)`$ por (C1). Esta última cota evita perder por el número de raíces al acumular los errores puntuales. Además $`\sum_p |R_p|/p=O(B)`$ porque los primos que no anulan todos los coeficientes admiten a lo sumo $`d`$ raíces, y los que los anulan todos dividen cualquier coeficiente no nulo.

Cuando no basta ya (C8), usar $`g_p^2\ll g_p`$ y la identidad

```math
 \sum_p E_p 1_{R_p} g_p
 = E\left(G(x)\sum_p 1_{p\mid F(x)}\right)
 \ll B w+n^{-.01}.
```

Fuera de las raíces enteras se aplicó la divisibilidad inicial y dentro se usó (C9) con $`\#P\le n^{.39}`$. El término constante de $`f_p`$ en la descomposición cuesta $`O(Bw^2)`$ tras elevar al cuadrado. Esto prueba (C11).

Se puede suprimir en D11 la contribución variable de los logaritmos en $`R_p`$, reemplazando el logaritmo local por

```math
 L_p^{\rm nuevo}=L_p1_{R_p^c}+E_p(L_p1_{R_p}).
```

La suma de medias se conserva exactamente. La energía de la diferencia centrada es $`o(1)`$ por (C11) y $`|L_p|\ll |f_p|`$. Las dos comparaciones de (C7) siguen valiendo. Se puede combinar esta operación con las retiradas de §2, porque los proyectores ortogonales no amplifican la distancia en la suma de las normas cuadráticas locales. En particular, si descartadas las raíces el resto centrado queda concentrado salvo $`o(1)`$ en los conjuntos de (C4)–(C6), se cumple la hipótesis de D11.

Un ejemplo que evita confundir las dos restricciones es $`F(X)=X-y`$, para $`|y|\le n^A`$ con $`A`$ fijo. Aunque $`\sum_p1_{p\mid x-y}`$ esté acotada por una constante fuera de un punto y su ley pueda quedar lejos del modelo independiente, (C11) impide que esas posiciones acumulen energía fija en los perfiles que genera el exceso alto. La misma conclusión vale para un catálogo adaptativo de $`m`$ polinomios de grado y altura logarítmica acotados, con $`m w=o(1)`$, tomando su producto. Para ello la norma uno de los coeficientes del producto se acota por el producto de las normas uno de los factores.

## 4. Localización necesaria con signo

Si $`\rho(t)\ge\eta>0`$ para $`|t|\le T`$, el §4 de D11 obliga a que $`\sum_p s_p\ge c_{\eta,T}>0`$. Definir la señal concreta $`S(x)=-\sum_p f_p(x\bmod p)`$. Por el Gram tiene norma dos acotada y

```math
 E G S=\sum_p s_p+o(1)
```

porque $`E U S=-\sum_p s_p`$ y $`E D S=o(1)`$ por (C1). Esto usa solo la necesidad de energía para una discrepancia. Las identidades de la sesión que parten directamente del producto pueden producir testigos distintos.

Sea $`F`$ cualquier polinomio como antes con $`B w=o(1)`$. Sea $`D_*`$ el grado de las clases **no** incluidas por $`F`$, o sea de aquellos $`q`$ para los que $`q\nmid F(z_q)`$. Para $`R\ge1`$ arbitrario con $`Rw=o(1)`$, se conserva simultáneamente

```math
 E\left[G S\,
 1_{\{F(x)\ne0,\ D_*(x)>R,\ D(x)\le n^{.395}\}}\right]
 =\sum_p s_p+o(1).
 \tag{C12}
```

Se puede imponer también $`|S|>R`$. Para verlo, cualquier ponderación real $`V`$ con $`|V|\le G`$ cumple la prueba de (C8), con $`E|V|`$ en lugar de $`w`$. Si además $`D>n^{.395}`$ en el soporte,

```math
 E|V|\le n^{-.395} ED^2\ll n^{-.195}/\log^2 n ,
```

usando ahora $`\#H\ll n^{.60}/\log n`$.

Así la retirada superior cuesta $`o(1)`$ incluso contra $`|S|`$ al incorporar su signo en $`V`$ y aplicar Cauchy en los coeficientes. Las raíces enteras cuestan $`o(1)`$ por (C9). En los demás sitios con $`D_*\le R`$ se tiene $`G\le D\ll B+R`$. Cauchy allí cuesta $`O(\sqrt{(B+R)w})=o(1)`$. El último corte solo cuesta $`Rw`$. Se obtiene (C12).

Tomar $`V`$ igual a $`G`$ restringido a los sitios del filtro. Por (C12) y (C8) se exige $`E|V|\gg_{\eta,T} n^{-.195}`$. Como $`E V^2\ll n^{.20}/\log^2 n`$, por Cauchy hay al menos $`\gg_{\eta,T} n^{.41}\log^2 n`$ sitios en ese filtro. El polinomio y los cortes se pueden elegir después de conocer la discrepancia. No se toma la intersección de los filtros de todos los polinomios.

## 5. Alcance

(C10) da una familia de progresiones genuinas para las que se demuestra el transporte. (C4), (C6), (C7) y (C11) permiten eliminar componentes de los logaritmos incluso fuera de esa familia. La correlación (C12) es necesaria y no se ha excluido. En particular, el mero hecho de poder interpolar todas las clases por un polinomio entero no permite aplicar (C10). El producto del coste $`B`$ por $`w`$ debe tender a cero. No hay prueba aquí de que las clases de exceso sublineal cumplan esa condición ni de que el espectro restante de los logaritmos transporte. No obtengo un contraejemplo auténtico ni una mejora de $`1/e`$.

El [control](control.py) reproduce con aritmética exacta el filtro de progresiones de frecuencias, el núcleo de (C8) con pesos de signo variable, la cuenta de dos raíces de (C9), la identidad de proyección de (C11) con un primo de contenido y el exponente de corte de (C12). Con `python3 -B -I control.py` y también añadiendo `-O` da `CONTROL_OK 50352 7140 62 6`, código 0. Con `--self-test` omite el desplazamiento del núcleo y da `VIOLATION: núcleo desplazado C5`, código 10, en ambos modos. No comprueba las estimaciones asintóticas.
