# Cruces de retornos de cuatro franjas en una misma elevación

A · Erdős 688 · [Primer resultado geométrico](informe.md) · [Objetivo](../README.md)

**Resultado.** Pruebo una estimación media con ahorro de potencia para cruzar dos colecciones de progresiones completas. Hay una sola pendiente aleatoria $`\alpha`$. Después de conocerla se puede elegir un intervalo de retornos distinto en cada progresión de uno de los lados. La estimación funciona en ambos sentidos. También se puede restringir cada una de las dos familias de primos de ese lado en función de $`\alpha`$.

Si la pérdida fuera sublineal, esto forzaría en una misma configuración global un número creciente de cruces por segmento, con los dos extremos bien distribuidos y una proporción fija sometida además a las restricciones de determinantes. Se conserva cada resto primario al cambiar la fila. El ahorro de potencia corresponde a la diferencia entre seleccionar uno y dos lados. **No** da un ahorro respecto de la media de los cruces completos, ni excluye por sí mismo la pérdida sublineal.

## 1. Estimación sin hipótesis de pérdida

Sea $`\lambda=1.0002`$. Formo cuatro familias $`P,R,B,S`$ de primos en $`(n^a,n^{a\lambda}]`$ para $`a=.436,.4362,.368,.3682`$, respectivamente. Las familias son disjuntas y tienen la misma masa recíproca límite $`b=\log\lambda`$. Escribo

```math
 \mathcal T=\{pr:p\in P,\ r\in R\},\qquad
 \mathcal U=\{qs:q\in B,\ s\in S\}.
```

Así $`n^{.8722}\lt T\le n^{.8724}`$ y $`n^{.7362}\lt U\le n^{.7364}`$ para $`T\in\mathcal T,\ U\in\mathcal U`$. Todos los productos son distintos y $`TU\gt n`$. Sea $`\alpha`$ uniforme módulo uno. Para cada producto $`V`$ escribo

```math
 \beta=n^{-.127},\qquad N=n\beta^2,\qquad
 I_V=1_{\|\alpha V\|_{\mathbb R/\mathbb Z}\le \beta/2}.
```

Antes de elegir $`\alpha`$ fijo pesos complejos $`|g_{TU}|\le1`$ con $`\sum_{T,U}|g_{TU}|\le Cn`$ para $`C`$ fijo y una posición entera $`x_{TU}\in[1,n]`$ por cada pareja de peso no nulo.

**Cruces.** En media sobre $`\alpha`$ se tiene

```math
 \mathbb E\sum_T I_T
 \sup_{J\subseteq [1,n]\ {\rm intervalo}}
 \left|\sum_{U:\ x_{TU}\in J}(I_U-\beta)g_{TU}\right|
 \ll_C N n^{-.0002}. \tag{G1}
```

Se cumple también con $`T,U`$ intercambiados. No se restringe la longitud de los intervalos. La estimación es aditiva sobre el conjunto de las filas.

**Recortes de las familias.** Para pesos $`|w_T|\le n/T+1`$ fijados por adelantado,

```math
 \mathbb E\sup_{P'\subseteq P,\ R'\subseteq R}
 \left|\sum_{p\in P',r\in R'}(I_{pr}-\beta)w_{pr}\right|
 \ll \beta n\, n^{-.001}. \tag{G2}
```

Se cumple igualmente para $`B,S`$. En (G1) se puede restringir la suma exterior después de ver $`\alpha`$ por la presencia de los módulos. La combinación con (G2) para calcular el término principal de una familia recortada requiere pesos fijos en ese término. No se promete uniformidad simultánea frente a pesos arbitrarios adaptados.

## 2. Prueba de (G1)

Escribo $`I`$ para el indicador del arco de longitud $`\beta`$ y $`F=\lfloor n^{.129}\rfloor`$. Sea $`f`$ su convolución con el núcleo de Fejér $`F^{-1}|\sum_{0\le j\lt F}e^{2\pi i j x}|^2`$. Tiene grado menor que $`F`$, valores entre cero y uno, media $`\beta`$ y coeficientes de Fourier de módulo a lo sumo $`\beta`$. Además

```math
 \int_0^1 |I-f|\ll \log(F)/F.
```

En efecto, trasladar el arco por $`y`$ cambia una longitud $`\le2\|y\|`$ y el núcleo es $`O(\min(F,1/(F\|y\|^2)))`$. Denoto $`f_V=f(\alpha V)`$, $`A_V=f_V-\beta`$.

Sustituir ambos indicadores por $`f`$ en (G1) cuesta $`O_C(n\beta\log(F)/F)`$. Para comprobarlo por pareja, condicionar primero en $`\alpha T`$ módulo uno. Como $`T,U`$ son coprimos, la media condicional de $`I_U`$ es $`\beta+O(1/T)`$ por una rejilla de $`T`$ puntos. Esto paga el error $`|I_T-f_T||I_U-\beta|`$. Para el error $`f_T|I_U-f_U|`$ la media condicional de $`f_T`$ dado $`\alpha U`$ es exactamente $`\beta`$, porque $`F\lt U`$. El argumento es simétrico. El coste total es $`N n^{-.002+o(1)}`$.

Para un intervalo fijo en una fila $`T`$, al expandir el cuadrado de la suma con $`A_U`$ y multiplicar por $`f_T`$ se anulan todos los términos de dos etiquetas distintas. En efecto, una frecuencia constante exigiría

```math
 a T+c U+c'U'=0,\qquad |a|,|c|,|c'|\le F,\qquad cc'\ne0.
```

Como $`2F n^{.7364}\lt n^{.8722}`$ eventualmente, $`a=0`$. Si $`U\ne U'`$ al menos un factor primo de $`U`$ no divide $`U'`$ y es mayor que $`F`$. Tampoco es posible esa igualdad. La diagonal se acota por $`\mathbb E f_T A_U^2\le\beta^2`$, al no haber resonancia no trivial entre dos productos desde lados distintos ni siquiera con frecuencias hasta $`2F`$.

En la fila $`U`$ la diagonal se acota igual. Para los términos distintos fijo $`U,T`$ y cuento las soluciones

```math
 a U+c T+c'T'=0,\qquad |a|,|c|,|c'|\le F,\qquad cc'\ne0.
```

Para cada $`a,c`$, el entero $`aU+cT`$ es no nulo y $`c'`$ ha de dividirlo. Por la cota de divisores hay $`F^2 n^{o(1)}`$ soluciones como máximo contando también $`T'`$. Cada una cuesta a lo sumo $`\beta^3`$ por los coeficientes de Fourier.

Para admitir intervalos variables, completo el dominio de las posiciones con ceros hasta una potencia de dos. Cada intervalo es unión de a lo sumo dos intervalos diádicos por nivel. Por Cauchy, el cuadrado del máximo cuesta a lo sumo $`O(\log n)`$ por la suma de cuadrados sobre todos los intervalos diádicos. Por nivel, cada peso se cuenta una vez en la diagonal y cada resonancia a lo sumo una vez. Se usan $`|g_{TU}|^2\le |g_{TU}|`$ y $`|g_{TU}g_{T'U}|\le |g_{TU}|`$. En consecuencia el segundo momento, sumado por las filas exteriores con peso $`f_V`$, cuesta

```math
 \ll_C n\log^2 n
 \begin{cases}
  \beta^2 & (V=T),
 \\  \beta^2+\beta^3 F^2 n^{o(1)} & (V=U).
 \end{cases}
```

Al pasar al primer momento por Cauchy se multiplica esta cota por $`\beta\#\mathcal T`$ o $`\beta\#\mathcal U`$ antes de sacar la raíz. Tras dividir por $`N`$ los exponentes son, salvo $`o(1)`$,

```math
 \frac{.8724-1+.127}{2}=-.0003,\qquad
 \frac{.7364-1+2\cdot.129}{2}=-.0028.
```

Al añadir el coste de la aproximación resulta (G1).

## 3. Prueba de (G2)

La sustitución por $`f`$ cuesta $`O(n\log(F)/F)`$ por la suma de módulos de los pesos, de orden $`O(n)`$ por Mertens. Pongo $`Z=n^{.4363}`$ para el lado $`P,R`$ y $`Z=n^{.3683}`$ para $`B,S`$. Todas las etiquetas primas del lado son a lo sumo $`Z`$ y $`|w_V|\le 2n^{.0004} n/Z^2=:J_0`$.

Considero la matriz $`D=(w_{pr} A_{pr})_{p,r}`$, cambiando letras para el otro lado. El máximo rectangular está acotado por $`Z\|D\|_{\rm op}`$. En la traza de $`(DD^*)^2`$, las entradas con cuatro primos distintos necesitan una relación

```math
   r(a p+c p')+r'(e p+g p')=0
```

con los cuatro coeficientes no nulos, de módulo a lo sumo $`F`$. Fijados los coeficientes y $`p\ne p'`$, los dos paréntesis son no nulos, por tamaño y primalidad. Hay a lo sumo un par de primos distintos $`r,r'`$ ya que su razón está fijada.

Si se repite exactamente uno de los dos índices, por ejemplo $`p=p'`$ pero $`r\ne r'`$, la media de $`A_{pr}^2 A_{pr'}^2`$ es a lo sumo $`\beta^2`$. Tras cancelar $`p`$ no hay relación no trivial de coeficientes hasta $`2F`$ entre dos primos mayores que ese límite. Si se repiten ambos índices basta la cota $`\mathbb E A_{pr}^4\le\beta`$. En conjunto

```math
 \mathbb E\mathop{\mathrm{tr}} (DD^*)^2
 \ll J_0^4\left(\beta^4 F^4 Z^2+\beta^2 Z^3+\beta Z^2\right).
```

Al tomar la raíz cuarta, multiplicar por $`Z`$ y dividir por $`\beta n`$, el coste es

```math
 \ll n^{.0004}
 \left(F Z^{-1/2}+\beta^{-1/2} Z^{-1/4}
            +\beta^{-3/4} Z^{-1/2}\right)
 \ll n^{-.02}.
```

Se añade el error de sustitución, que da (G2).

## 4. Aplicación a cruces auténticos

Fijo una clase $`a_v`$ por cada primo $`v`$ de las cuatro familias. Para un producto $`V`$ llamo $`\mathcal X_V`$ a los enteros del intervalo $`[1,n]`$ que satisfacen ambas clases. Forman una progresión de paso $`V`$ con $`K_V=n/V+O(1)`$ términos. En particular, el paso en $`\mathcal X_{pr}`$ es exactamente $`pr`$, y el resto módulo $`p`$ se conserva para **todos** los $`r`$. Cada cruce $`\mathcal X_T\cap\mathcal X_U`$ contiene a lo sumo un sitio.

Supongo ahora $`W=o(n)`$ para la suma de excesos de las cuatro familias. Se trata de franjas modificadas, todas de exponente mayor que $`1/e`$. Excluir esta hipótesis bastaría para una mejora estricta en ese límite por el [criterio de capacidad](../../../../erdos/688/docs/propuesta-dos-franjas/README.md). La hipótesis se deduciría de una cobertura crítica mediante todos los primos disponibles. No se presupone que una asignación dada solamente en las dos franjas del ensayo anterior se pueda extender a estas cuatro.

Escribo $`d_P,d_R,d_B,d_S`$ para los grados en las cuatro familias y $`m(x)`$ para su mínimo. Como en el [§2 de A](informe.md), normalizando primero por las respectivas masas recíprocas y usando que tienen el mismo límite, en los sitios con al menos dos incidencias los cuatro grados difieren en norma dos en $`o(\sqrt n)`$. Sus normas dos globales son $`O(\sqrt n)`$. Por tanto

```math
 \sum_x (d_P d_R-m^2)+\sum_x(d_B d_S-m^2)=o(n),\qquad
 \sum_x m^2=(b^2+o(1))n.
```

Para la última igualdad se usa el resto chino en $`P,R`$. Sea $`D=\lfloor\min(\log n,(n/(W+1))^{1/4})\rfloor`$. Tiende a infinito. Los sitios con $`0\lt m\lt D`$ aportan a $`\sum m^2`$ a lo sumo $`D^2 W=o(n)`$.

En cada sitio con $`m\ge D`$ tomo $`m`$ etiquetas de cada familia y las enumero localmente de $`0`$ a $`m-1`$. Para $`0\le i,j\lt m`$ y $`0\le h\lt D`$ marco la arista

```math
    T=p_i r_j,\qquad U=q_i s_{j+h\bmod m},
    \qquad x_{TU}=x. \tag{G3}
```

Esto se hace antes de ver $`\alpha`$. Los pares no se repiten. Para cada $`h`$, cada extremo interviene en a lo sumo una arista por sitio. Sea $`g_{TU}=1/D`$ en las aristas, y cero en las demás. Por ambos lados,

```math
  \sum_T\Big(K_T-\sum_U g_{TU}\Big)
  +\sum_U\Big(K_U-\sum_T g_{TU}\Big)=o(n), \tag{G4}
```

con todos los sumandos no negativos. En particular se cumplen las hipótesis de (G1).

Conservo las aristas con sus dos etiquetas de producto seleccionadas. Para cualquier etiqueta $`V`$ denoto por $`E_V(J)`$ el número de aristas conservadas incidentes en ella en sitios de $`J`$. Por (G1) y (G4), en cada lado

```math
 \mathbb E\sum_{V:I_V=1}\sup_J
  \left|E_V(J)-D\beta\,|\mathcal X_V\cap J|\right|=o(DN). \tag{G5}
```

En efecto, la discrepancia de (G4) en cualquier intervalo se acota por la de la progresión completa, y al sumar en las etiquetas seleccionadas se gana un factor $`\beta`$ en esperanza. El otro factor $`\beta`$ ya está presente al reemplazar la selección del lado opuesto por su media.

Para $`P'\subseteq P`$ escribo $`a(P')=\sum_{p\in P'}1/p`$, y análogamente para las demás familias. Por (G2) con $`w_T=K_T`$, (G5) implica que el recuento en $`P'\times R'`$ verifica

```math
 \mathbb E\sup_{P',R'}
 \left|\sum_{p\in P',\,r\in R'} E_{pr}([1,n])
              -DN\,a(P')a(R')\right|=o(DN), \tag{G6}
```

y lo mismo en $`B'\times S'`$. Los errores de redondeo en la suma de $`K_T`$ cuestan $`O(\#\mathcal T)=o(n)`$. Se controlan los dos márgenes de las aristas en la misma realización. La fórmula no da uniformidad de un recorte simultáneo de los cuatro primos en cada arista.

## 5. Distribución dentro de cada trayectoria

En (G5) se puede reforzar el control de los intervalos. Divido cada progresión desde su comienzo en bloques de una cantidad fija de términos, dejando el último posiblemente incompleto. El número de términos por bloque completo es

```math
  H_T=\lfloor1/\beta\rfloor,\qquad
  H_U=\lfloor n^{.261}\rfloor .
```

Escribo $`\mathcal B_V`$ para esa partición y $`E_V(J)`$ también para el recuento en un conjunto de posiciones de la progresión. Entonces

```math
 \mathbb E\sum_{V:I_V=1}\sum_{J_0\in\mathcal B_V}
       \sup_{J\subseteq J_0\ {\rm consecutivo}}
       \left| E_V(J)-D\beta |J|\right|=o(DN). \tag{G7}
```

En particular, en el lado alto el control llega a las trayectorias de $`n^{.127}`$ términos dentro de cada progresión completa, aunque $`D`$ crezca arbitrariamente despacio.

**Prueba.** Subdivido cada bloque en $`J_*=\lfloor D^{1/4}\rfloor`$ partes consecutivas con longitudes que difieren a lo sumo en uno, admitiendo partes vacías. Aplico la prueba de (G1) a la suma de módulos sobre todas las partes fijas. El coste de aproximar los indicadores no cambia porque cada pareja se cuenta una sola vez. Tampoco hace falta el factor logarítmico de los máximos diádicos. En el lado alto, la diagonal cuesta $`O(\beta^2 n/D)`$ por $`|g_{TU}|^2=g_{TU}/D`$. Hay $`O(J_*\beta n)`$ partes, pues $`\#\mathcal T\ll\beta n`$ y $`\sum_T K_T=O(n)`$. En el lado bajo hay $`O(J_* n^{.739})`$ partes y basta el segundo momento sin la mejora de la diagonal. Por tanto, para los pesos normalizados $`g`$, las dos cotas de Cauchy, respectivamente, son

```math
  O\left(N\sqrt{J_*/D}\right),\qquad
  O\left(N\sqrt{J_*}\,n^{-.0015+o(1)}\right).
```

El segundo exponente sale de $`(.739-1+2\cdot .129)/2`$. Ambos costes son $`o(N)`$. La corrección de (G4) se suma una sola vez. Al desnormalizar, la suma esperada de los errores absolutos en todas las partes es $`o(DN)`$.

Un intervalo en un bloque usa partes completas y a lo sumo dos fragmentos extremos. Por positividad, su error está acotado por la suma de errores absolutos de todas las partes del bloque más $`2D\beta (|J_0|/J_*+1)`$. La esperanza de estos últimos costes suma $`O(DN/J_*)+o(DN)`$, usando el número de bloques antes de subdividir. Esto prueba (G7).

## 6. Cruces separados, alturas y congruencias

### 6.1. Eliminar cruces demasiado próximos

Elimino las dos aristas de cada conflicto descrito a continuación. La pérdida esperada es $`o(DN)`$, por lo que todas las estimaciones (G5)–(G7) se mantienen. En (G7) cada arista eliminada afecta como máximo a un bloque por lado.

* Si una etiqueta alta $`T`$ tiene dos aristas en sitios separados por a lo sumo $`\lfloor n^{.1}\rfloor`$ pasos de $`T`$, incluyo ese par entre los conflictos, incluso si es un mismo sitio. Los dos extremos bajos $`U,U'`$ son distintos por la unicidad del encuentro. La probabilidad de seleccionar simultáneamente $`T,U,U'`$ es $`O(\beta^3)`$.
* Para una etiqueta baja $`U`$ elimino las coincidencias en un mismo sitio. Por (G3) los dos extremos altos son entonces $`p_i r_j,p_i r_{j'}`$ con $`j\ne j'`$. También aquí la probabilidad triple es $`O(\beta^3)`$.

Para justificar la probabilidad, mayorar $`I`$ por dos veces la convolución del indicador del arco **de longitud doble** con el núcleo de Fejér del §2. En cada punto del arco menor se captura al menos $`1-O(1/(\beta F))`$ del núcleo. El mayorante tiene media $`4\beta`$. En el primer caso solo aporta la frecuencia constante, por la separación usada en (G1), válida también si falta una frecuencia. En el segundo, en una relación corta se reduce módulo $`p_i`$ para anular el coeficiente de $`U`$, ya que $`F\lt p_i`$. Los dos primos $`r_j,r_{j'}`$ distintos mayores que $`F`$ obligan a anular el resto. Hay $`O(nD^2 n^{.1})`$ conflictos potenciales entre ambos casos por el número de aristas y de opciones por sitio. Se pierde en esperanza $`O(DN\cdot D n^{.1}\beta)=o(DN)`$.

### 6.2. Elevación simultánea

Para todo producto seleccionado escribo $`h_V`$ para el entero más próximo a $`\alpha V`$. El punto elevado es $`(x,\lfloor\alpha x\rfloor)`$. Cada progresión se divide en segmentos de paso $`(V,h_V)`$. La cantidad de segmentos por progresión es $`O(1+\beta K_V)`$, como en [el §4 del primer resultado](informe.md). Dado que $`\min_V\beta K_V\gg n^{.0006}`$, por (G2) con $`w_V=K_V`$ hay en total $`O(N)`$ segmentos salvo probabilidad $`o(1)`$.

Los bloques de $`H_T`$ términos del lado alto se dividen en a lo sumo dos segmentos, pues el error de paso tiene módulo $`\le\beta/2`$. Por tanto (G7) controla también la suma de las discrepancias absolutas sobre **todos los segmentos altos** con respecto a la media $`D\beta`$ por posición. Si un segmento atraviesa varios bloques se suman los errores de sus pedazos. El mismo razonamiento no alcanza la escala de un segmento bajo, porque $`H_U`$ es mayor.

En un segmento con término $`w_V=x h_V-V\lfloor\alpha x\rfloor`$ se tiene, para cada factor primo $`v\mid V`$,

```math
    w_V\equiv h_V a_v\bmod v . \tag{G8}
```

Aquí $`w_V`$ se refiere al segmento en cuestión, independientemente de los pesos de (G2). La clase $`a_v`$ es la misma incluso al cambiar el otro factor del producto. Es la restricción global entre todas las filas.

### 6.3. Una subfamilia con factores primos grandes

Hay una realización que, además de todas las conclusiones de (G5)–(G7) con errores $`o(DN)`$ y la cota de segmentos, admite $`\gg DN`$ aristas que satisfacen

```math
 \begin{split}
  & d=U h_T-T h_U=\ell a,\qquad
      n^{.741}\lt\ell\text{ primo},\quad
      1\le a\le n^{.004},\quad d\ll n^{.7454},
 \\  & U w_T-T w_U=d x_{TU},\qquad
      \ell\nmid A T+C U
       \quad(0\lt\max(|A|,|C|)\le n^{.36},\ A,C\in\mathbb Z).
 \end{split} \tag{G9}
```

El primo $`\ell`$ supera incluso $`U`$. Estos primos son distintos en las aristas con una misma etiqueta alta $`T`$. Los errores de distribución se afirman para todas las aristas supervivientes de §6.1. Para las que satisfacen además (G9) se afirma la cantidad indicada.

**Prueba.** Por pareja, sea $`D_T=\lfloor\beta T/8\rfloor`$. Para $`D_T/2\le d\le D_T`$ exijo un primo divisor en

```math
    [D_T n^{-.004},D_T n^{-.002}].
```

Como $`n^{.7452}\ll D_T\ll n^{.7454}`$, quedan $`\gg D_T`$ opciones por la cuenta de Mertens del [§3 del primer resultado](informe.md). Cada combinación del segundo renglón de (G9) es no nula y tiene $`O(1)`$ de esos factores. Las exclusiones cuestan $`O(n^{.724})=o(D_T)`$. Cada $`d`$ permitido es primo a $`T U`$ por el tamaño de los factores primos de ambos productos.

Fijo $`1\le h_T\lt T`$ por $`U h_T\equiv d\bmod T`$. El entero $`h_U=(U h_T-d)/T`$ es menor que $`U`$. Aunque ahora puede ocurrir $`d\gt U`$, el numerador es mayor que $`-T`$ y no es cero por coprimalidad, por lo que $`h_U\ge1`$. En el intervalo $`|\alpha-h_T/T|\le\beta/(8T)`$ se activan los dos productos con estas alturas. Los intervalos son disjuntos para distintos $`d`$. La medida obtenida es $`\gg\beta^2`$.

Si se repitiera el primo en dos aristas de $`T`$, se tendría $`U a'\equiv U'a\bmod T`$ ya que $`h_T`$ es una unidad módulo $`T`$. Ambos términos son $`O(n^{.7404})=o(T)`$ y los cofactores son menores que todos los primos de los productos. Así se impondría $`U=U'`$. La relación entre términos en (G9) se obtiene por sustitución.

Queda justificar la simultaneidad. Antes de activar hay $`(b^2+o(1))Dn`$ aristas candidatas de (G3), así que las que se activan cumpliendo (G9) tienen esperanza $`\gg DN`$. El descarte de §6.1 quita $`o(DN)`$ en esperanza. Por (G6), el total de aristas supervivientes dividido por $`DN`$ converge en media absoluta a $`b^2`$. Por ello su contribución en cualquier suceso de probabilidad $`o(1)`$ es $`o(DN)`$. Por Markov se puede exigir que los errores de (G5)–(G7) sean simultáneamente $`o(DN)`$ y mantener la cota de segmentos, con excepción de un suceso así. Fuera de él alguna elección de $`\alpha`$ da la cantidad solicitada en (G9).

## 7. Límite del argumento

(G1) y (G2) son estimaciones incondicionales, con exponente explícito. En (G3)–(G9) la hipótesis $`W=o(n)`$ se usó al emparejar. La escala de (G7) distingue una progresión genuina de un modelo que solo asegura retornos durante $`n^{o(1)}`$ pasos. El balance no impone que cada fracción de las aristas cumpla (G7), en particular la seleccionada por divisibilidad. Tampoco se ha probado que los restos comunes de (G8) obliguen a un déficit en los cruces enteros. Esta última incompatibilidad sería necesaria para obtener una ganancia en $`1/e`$ por esta vía.

[El control de esta parte](control_global.py) verifica márgenes racionales, resonancias permitidas y excluidas, la asignación local de 605 aristas y el caso en que el determinante supera al producto bajo. La opción `--self-test` cambia una etiqueta para introducir una resonancia prohibida y provoca código 10. En las dos modalidades, comprobadas también con `-O`, son ejemplos finitos, sin comprobación formal de la estimación asintótica.
