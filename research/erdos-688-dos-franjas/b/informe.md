# B · Separar el peso y las dos visitas con una muestra común

Codex B, 28 de diciembre de 2026. Rama `research`, base `1d6fb3c72015020191dc2f6e6bf2896ca5f587b1`. Prueba escrita para el [ensayo de las dos franjas](../../../erdos/688/docs/propuesta-dos-franjas/README.md), §3. La [cota propuesta](../../../erdos/688/docs/propuesta-dos-franjas/d/informe.md) sigue abierta.

Se puede reconstruir el **peso real** en todas las sumas de pares simultáneamente, con pérdida sumable en las escalas, a partir de una fracción decreciente de las etiquetas. También se puede reemplazar el segundo signo junto con el peso. Si la energía es grande, unas pocas filas adicionales permiten predecir los residuos de una masa positiva de etiquetas restantes mediante listas de coste polilogarítmico. Bajo pérdida sublineal se predice casi toda la masa. Queda la cancelación del primer signo contra la función obtenida.

## 1. Enunciado uniforme

Usamos $`P,R,a,b,d,s,V,L`$ del [cálculo de D](../../../erdos/688/docs/propuesta-dos-franjas/d/informe.md). Los grados de las dos franjas son $`d(x),s(x)`$. En la fila de $`r`$ se lee $`d`$ sobre la clase real de $`r`$, en orden. Escribimos $`m_I(f)`$ para la media en un bloque interior de longitud $`2H`$ y $`h_I(f)`$ para la diferencia izquierda menos derecha dividida por $`2H`$. El subíndice se omitirá en sumas por bloques. Fijemos $`K`$ diádico con $`1\le K<L`$ y $`0<\theta\le1`$, $`\theta K\ge1`$. Existe una muestra de etiquetas común a todos los tamaños e intervalos $`T\subset P`$ tal que, poniendo $`g=D_T/\theta`$ y $`s_T=\sum_{p\in T}1/p`$,

```math
 |T|\le 8\theta |P|,\qquad s_T\le 8\theta a,\qquad
 \sum_{K\le H\lt L}\sum_{r,I}
 \left(m(d)^2 |e^{-m(g)}-e^{-m(d)}|
 +m(d)|e^{-m(g)}h(g)-e^{-m(d)}h(d)|\right)
 \ll \frac{V}{\sqrt{\theta K}} . \tag{B1}
```

El primer término permite **cualquier descarte de pares**, incluso de forma adaptativa. La suma absoluta de productos de signos de dos visitas, normalizados y sin peso, es $`m(d)^2`$ en cada bloque. Así se conservan los signos de los [recortes de A](../a/informe.md) y el error sigue acotado después de aplicarlos. El segundo término permite cualquier selección de primeras visitas cuando se conserva la segunda suma entera. Se pueden usar subconjuntos arbitrarios de bloques.

En el piloto tomar $`K`$ la menor potencia de dos al menos $`n^{.055}`$ y $`\theta=K^{-199/200}`$. Se usa $`O(n^{.314275})`$ etiquetas, menos que la raíz de la longitud de cualquier fila. El error relativo es $`O(K^{-1/400})`$. Si $`K`$ tiende a infinito arbitrariamente despacio, $`\theta=K^{-1/2}`$ da un error $`O(K^{-1/4})`$. Estas potencias controlan la **sustitución**. No son una estimación de la energía.

## 2. Prueba de (B1)

Sortear cada etiqueta con probabilidad $`\theta`$ independientemente, sin cambiar ninguna clase. En un bloque cada primo aporta a lo sumo una visita, pues $`2H\le L<\min P`$. Con $`m=m(d),h=h(d),z=m(g),v=h(g)`$ se tiene

```math
 2H\theta z\ \sim\ \mathrm{Bin}(2Hm,\theta),\qquad
 \mathbb E z=m,\quad \mathbb E v=h,\qquad
 \max(\mathrm{Var}(z),\mathrm{Var}(v))\le\frac{m}{2H\theta}.
```

Sobre $`z\ge m/2`$, el sumando de (B1) cuesta a lo sumo

```math
 e^{-m/2}(2m^2|z-m|+m|v-h|).
```

La esperanza de esta cota es $`O(m/\sqrt{\theta H})`$ por Cauchy. En $`z<m/2`$ el sumando es a lo sumo $`3m^2`$, pues $`|v|\le z`$. El suceso cuesta $`\le e^{-2Hm\theta/8}`$ por la cola inferior de Chernoff, o aplicando Markov a $`2^{-2H\theta z}`$. Así su contribución es $`O(m/(\theta H))`$. Para cada tamaño la suma de $`m`$ sobre filas e inicios es a lo sumo $`V`$. La suma diádica es geométrica. Markov con factor ocho para las tres cantidades de (B1) da una elección simultánea. No se condiciona en la visita de una etiqueta ni se supone independencia entre bloques.

## 3. Una prueba lineal con las clases originales

Tomar $`\mathcal I`$ una selección fija de tamaños entre $`K`$ y $`L`$ exclusivo y $`J=|\mathcal I|\ge1`$. En lo sucesivo $`Q`$ se restringe a esos tamaños. Para cada sitio de la clase de $`r`$ definir

```math
 F_r(x)=\sum_{I\ni x}
 \frac{\epsilon_I(x)}{|I|} e^{-m_I(g)} h_I(g),\qquad
 G(x)=\sum_{r:\,x\equiv z_r\bmod r} F_r(x),
 \qquad
 C_p(u)=\frac{p}{nb}\sum_{x\equiv u\bmod p}G(x), \tag{B2}
```

donde los bloques pertenecen a la fila de $`r`$, $`\epsilon_I`$ es el signo de su mitad y $`z_r`$ es la clase elegida. Todas las sumas sobre sitios son en $`[1,n]`$. Para toda $`A\subset P`$ se obtiene por inversión de sumas y (B1)

```math
 nb\sum_{p\in A}\frac{C_p(a_p)}p
 =\sum_I h_I(D_A)e^{-m_I(d)}h_I(d)
 +O(V/\sqrt{\theta K}). \tag{B3}
```

A la derecha se suman todas las filas. Con $`A=P`$ el término principal es $`Q`$. Para cualquier $`A`$, su valor absoluto está acotado por

```math
 \sqrt{2 V_A Q},\qquad V_A=\sum_x s(x)D_A(x)
       =nb\,s_A+O(n^{.740}),\qquad s_A=\sum_{p\in A}1/p. \tag{B4}
```

En efecto $`m(D_A)\le m(d)`$ y se aplica Cauchy con la [cota universal por telescopado](../d/informe.md), (D3), que da $`Q(D_A)\le 2V_A`$. El resto es el teorema chino de los restos. En particular las etiquetas sorteadas cuestan $`O((\sqrt\theta+n^{-.13})V)`$ en el término principal. También se puede retirar su aportación en (B2) a coste $`\theta Q(g)=O((\theta+n^{-.26})V)`$ usando $`D_T=\theta g`$. Se conserva $`T`$ para definir el peso y el segundo signo.

Hay una cota cuadrática para todos los residuos, sin hipótesis de pérdida pequeña,

```math
 \sum_{p\in P}\frac1p\sum_{u\bmod p}|C_p(u)|^2 \ll J^2. \tag{B5}
```

En cada escala $`|F_r|`$ recibe a lo sumo $`1/e`$ porque $`|h|e^{-m}\le1/e`$. Además $`\sum_x G(x)=0`$ por el signo equilibrado de cada bloque. Vale $`\sum_x G(x)^2\ll J^2 n`$ por $`\sum_x s(x)^2=O(n)`$, contando parejas de $`R`$. Al desarrollar los cuadrados de (B5) por ortogonalidad aditiva queda

```math
 \frac1{n^2 b^2}\sum_{p\in P}\sum_{k=1}^{p-1}
 \left|\sum_x G(x)e^{2\pi i kx/p}\right|^2.
```

La [gran criba, Green y Harper, proposición 3.1, p. 8](https://arxiv.org/pdf/1311.6176v1#page=8), con separación $`n^{-.738}`$ da (B5). La suma incluye todos los primos de la franja, aunque el propio $`G`$ dependa de la asignación.

## 4. Qué forzaría una energía macroscópica

Fijar $`\eta>0`$, $`K\to\infty`$, $`\theta=o(1)`$ con $`\theta K\to\infty`$ y suponer $`Q\ge\eta V`$. Hay listas $`\mathcal L_p`$ por cada $`p\in P\setminus T`$ tales que

```math
 \sum_{p\notin T}\frac{|\mathcal L_p|}{p}\ll_\eta J^2,\qquad
 \sum_{\substack{p\notin T\\ a_p\in\mathcal L_p}}\frac1p\gg_\eta 1.
 \tag{B6}
```

Solo requieren conocer las etiquetas y clases de $`T`$, los tamaños ensayados y $`O_\eta(J^2\log n)`$ etiquetas de $`R`$ con sus clases auténticas. Se permite escoger esa información a partir de la asignación. El procedimiento que produce las listas a partir de ella es fijo.

En efecto, sortear $`r`$ con probabilidad $`1/(rb)`$ y estimar cada $`C_p(u)`$ por la media de

```math
 Y_{p,u}(r)=\frac{pr}{n}
 \sum_{\substack{x\equiv u\bmod p\\ x\equiv z_r\bmod r}}F_r(x).
```

Tiene esperanza $`C_p(u)`$ y módulo $`\le2J`$ por el recuento en una clase módulo $`pr`$. Con $`O_\eta(J^2\log n)`$ sorteos independientes con reemplazo existe una media $`\widetilde C`$ con error $`\le\eta/16`$ en todas las consultas. Para una consulta, por la desigualdad de Hoeffding el error excede $`\eta/16`$ con probabilidad $`\le2\exp(-m_0\eta^2/(2048J^2))`$ si se hacen $`m_0`$ sorteos. Basta una unión sobre $`<n`$ consultas. El sorteo se realiza una vez elegido $`T`$.

Tomar $`\mathcal L_p=\{u:\widetilde C_p(u)\ge\eta/4\}`$. Toda entrada listada tiene $`C_p(u)\ge 3\eta/16`$, dando el primer resultado por (B5). Para las etiquetas no recuperadas fuera de $`T`$ la suma del lado izquierdo de (B3) es a lo sumo $`(5\eta/16+o(1))V`$. El término principal de (B3) de las recuperadas fuera de $`T`$ es, por tanto, al menos $`Q/2`$ para $`n`$ grande. Por (B4), $`V_A\ge Q/8`$ en esas etiquetas. Esto prueba (B6).

### Si el exceso es sublineal

Supongamos además que $`W=\sum_x(d(x)+s(x)-1)_+=o(n)`$. Entonces las listas pierden masa $`o(1)`$, contando también como perdidas las etiquetas de $`T`$. Para justificarlo, en $`E=\{d+s\ge2\}`$ se tiene, uniformemente en $`A\subset P`$ y con $`\lambda=s_A/a`$,

```math
 \sum_{x\in E}(D_A(x)-\lambda d(x))^2\ll W+n^{.738}.
```

Es el argumento de [sincronización de B-381 A](../../../erdos/688/research/packets/compatibilidad_listas/a/informe.md), (A1), con las dos franjas presentes. En detalle, los coeficientes $`1_A(p)-\lambda`$ tienen media recíproca cero. Los productos de etiquetas distintas ya se anulan fuera de $`E`$, sus términos principales suman una cantidad no positiva y los errores cuestan $`O(|P|^2)`$. Las diagonales en $`E`$ cuestan a lo sumo $`2W`$. Por Cauchy con $`s`$ queda $`\sum_x s|D_A-\lambda d|=o(V)`$, ya que fuera de $`E`$ el producto es cero.

En las filas poner $`u=D_A-\lambda d`$. Sus partes positiva y negativa están acotadas por $`d`$. Por tanto

```math
 \sum_I e^{-m_I(d)}h_I(u)^2
 \le 2Q(u_+)+2Q(u_-)
 \le 4\sum_x s(x)|u(x)|=o(V).
```

Por (B3) y Cauchy resulta $`nb\sum_{p\in A} C_p(a_p)/p=\lambda Q+o(V)`$ simultáneamente para todo $`A`$. Al usar las no recuperadas fuera de $`T`$, la cota superior es $`(5\eta/16)\lambda nab`$. Así $`\lambda=o(1)`$ si $`Q\ge\eta V`$.

## 5. Listas de coste acotado independientemente de las escalas

Se pueden retirar los dos factores $`J^2`$ de (B6) y del número de filas consultadas. Se conserva la recuperación de masa $`s_P-o(1)`$ bajo exceso sublineal. La clave es acotar el campo del segundo signo en la medida de las propias visitas antes de aproximarlo por la muestra.

Llamo $`F_r^d`$ a (B2) con $`d`$ en vez de $`g`$. Entonces

```math
 \sum_r\sum_{x\text{ en la fila de }r}
    d(x)|F_r^d(x)|^2\le 36V. \tag{B7}
```

Para demostrarlo, en el bosque de raíces desplazadas de [D, §1](../d/informe.md), usar la medida $`\mu(x)=d(x)`$ por fila, cero fuera. Para cada intervalo interior seleccionado del árbol se añade a la función la contribución $`c_I\epsilon_I`$, con $`c_I=e^{-m_I}h_I`$, sin dividir por su longitud. El promedio sobre desplazamientos uniformes recupera $`F_r^d`$. Por Jensen basta acotar el cuadrado de la norma en cada bosque.

La media de este sumando sobre el padre para la medida $`\mu`$ es $`b_I=e^{-m_I}h_I^2/m_I`$, cero si $`m_I=0`$. Al sustraerla en $`I`$, las diferencias tienen media cero en sus intervalos y son constantes por mitad. Son ortogonales dos a dos en $`L^2(\mu)`$. Por (D3), para cualquier nodo $`J_0`$,

```math
 \sum_{I\subseteq J_0}\mu(I)b_I\le2\mu(J_0),\qquad
 \sum_{I\subseteq J_0}\mu(I)c_I^2\le2\mu(J_0),
```

pues $`m_Ie^{-m_I}\le1`$. Así, en todo el bosque las diferencias sumadas tienen norma cuadrática al cuadrado a lo sumo $`2V`$. Por positividad y anidamiento,

```math
 \int \left(\sum_I b_I1_I\right)^2\,d\mu
 \le 2\sum_I b_I\sum_{J'\subseteq I}\mu(J')b_{J'}
 \le 8V.
```

La desigualdad triangular prueba (B7), incluso con constante 18.

Para $`B\ge1`$ sustituir $`F_r`$ de (B2) por su truncamiento a $`[-B,B]`$. Por (B1), sumando primero el error absoluto sobre las visitas,

```math
 \sum_{r,x\text{ en su fila}}d(x)|F_r(x)-F_r^d(x)|\ll V/\sqrt{\theta K}.
```

Como el truncamiento es 1-Lipschitz, (B3) para el campo truncado vale con error adicional $`\le36 V/B`$ por (B7), uniformemente en $`A`$. Para conservar la media cero, restar **en cada fila** la media del campo truncado. Su módulo por la longitud de la fila está acotado por $`B^{-1}\sum_x F_r(x)^2`$ en esa fila, pues el campo original tiene media cero. Por ortogonalidad de los signos de Haar en cada bosque y Jensen al promediar desplazamientos,

```math
 \sum_{r,x\text{ en su fila}}F_r(x)^2\le Q(g)\le 2\sum_x s(x)g(x)\le 17 V
```

para $`n`$ grande, usando $`s_T\le8\theta a`$, el resto chino y $`1/\theta\le K<2n^{.110}`$. En cada fila el número de visitas es menor que su longitud por el mismo recuento y $`a<.003`$. Por tanto la corrección añade como máximo $`17V/B`$ al error de (B3) y el campo corregido queda acotado por $`2B`$ en cada fila. Con $`B=1000/\eta`$ y $`0<\eta\le2`$, (B5) cuesta ahora $`O_\eta(1)`$, y bastan $`O_\eta(\log n)`$ filas en la aproximación de Hoeffding. En la prueba de (B6), el error adicional se paga dos veces como máximo, dejando todavía $`Q/2`$ en las recuperadas. Para la afirmación con $`W=o(n)`$, el campo truncado satisface $`|G(x)|\le 2B s(x)`$. La sincronización da directamente

```math
 \left|\sum_x(D_A(x)-\lambda d(x))G(x)\right|=o(V).
```

La suma $`\sum_x d(x)G(x)`$ es al menos $`Q-53V/B-o(V)`$. Comparar con el máximo $`5\eta/16`$ de las no recuperadas da de nuevo $`\lambda=o(1)`$.

## 6. Consecuencia y límite

Como señala A, si $`W=o(n)`$, se puede elegir $`K`$ diádico tendiendo a infinito con $`K<L`$ y $`KW=o(n)`$. Tomar todas las escalas a partir de $`K`$. Si $`Q\le .75V`$, el [argumento del potencial, §2](../../../erdos/688/docs/propuesta-dos-franjas/d/informe.md) con $`H_0=K`$ da $`W\ge .07V/(2K)`$. El cálculo finito es uniforme en la profundidad. Esto contradice la elección, de modo que se activaría §5 con $`\eta=.75`$. Para $`\theta=K^{-1/2}`$ bastarían $`o(|P|)`$ etiquetas de la primera banda y $`O(\log n)`$ de la segunda para recuperar casi toda la masa de las primeras en listas con $`\sum|\mathcal L_p|/p=O(1)`$. A diferencia de [B-380](../../../erdos/688/research/packets/visitas_aritmeticas/informe.md), se consulta la correlación con un campo firmado, calculado con las mismas clases en todas las filas.

El coste de las listas no excluye que se elija una entrada de cada una. La gran criba en (B5) deja precisamente abierta esa posibilidad. Para avanzar haría falta una ganancia en (B3) al maximizar en los residuos de las etiquetas no sorteadas, sin retirar el peso ni olvidar la dependencia de la muestra. **Voto por parar este ensayo**. El error se hace pequeño incluso con tamaños de crecimiento lento, pero falta un ahorro en la suma principal. Sigue abierta la mejora de $`1/e`$.

## 7. Control

[control.py](control.py) usa aritmética decimal de 48 cifras en 192 combinaciones de fila y muestra. Comprueba el error medio en estos datos, la identidad lineal, el centrado y cotas de los dos cuadrados. No prueba las afirmaciones asintóticas. Desde esta carpeta, $`n=2003`$ fuera de las franjas, `python3 -B control.py` imprime `CONTROL_OK 192` y termina con código cero. Con `--self-test` se sustituye el signo por su módulo y se obtiene `VIOLATION: media de la fila` con código 10. Ambas pruebas se reprodujeron añadiendo `-O`. Leí las secciones citadas de las fuentes y contrasté la proposición de gran criba en su original. Sin Lean.
