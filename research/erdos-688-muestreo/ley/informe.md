# Qué historias ve realmente (D2)

[Pregunta de D](../../erdos-688-revision-estrategia/d/informe.md) · [Rectángulos de B](../../erdos-688-revision-estrategia/b/informe.md) · [Incidencia 2](https://github.com/mugar123/math/issues/2)

**29 de diciembre de 2026. Codex, vía de la ley ponderada.** Prueba escrita de una barrera para el método. La estimación aritmética (D2) sigue abierta. Parto del estado 179, prioridades 16 y catálogo 382, en `8ece701` de `research`. La lectura del archivo de las 33 rondas es focalizada.

Un solo rectángulo suficientemente barato obliga a que **casi toda la ley inclinada** tenga una masa grande de prolongaciones lentas, aunque se ignore si la historia cae dentro del rectángulo. El argumento usa cada momento cuadrado por separado. Sirve incluso si solo se ensaya (D2) en un índice final y con el exponente más pequeño de los admitidos.

## 1. Enunciado

Sean $`m=\lfloor(n+1)/2\rfloor`$, $`k=\lceil 2000\log n\rceil`$ y $`1959\log n\le i\lt k`$. En este apartado puede usarse cualquier matriz $`0\le T(x,y)\le1`$ de orden $`m`$. En la aplicación se toma $`T(x,y)=U(x+y+1)+g(x+y+1)`$ con la misma función $`g`$ en todas las entradas. Todas las medias sin subíndice de ley son uniformes e independientes con reemplazo. Para una historia $`X=(X_1,\ldots,X_i)`$ se definen

```math
 F_X(y)=\exp\left(-\sum_{j=1}^i T(X_j,y)\right),\qquad
 m_i=\mathbf E_y F_X(y),\qquad
 \gamma_X(y)=\frac{F_X(y)}{m m_i}.
```

El conjunto de filas lentas tiene densidad uniforme

```math
 b_i(X)=\Pr_x\left(\mathbf E_{y\sim\gamma_X} e^{-T(x,y)}\gt e^{-.005}\right).
```

Escribimos $`A_{i,s}=\mathbf E_X m_i^s`$ y

```math
 f_i=-\frac{\log A_{i,i}}{i\log n},\qquad
 \nu_i(X)=\frac{m_i^i}{m^i A_{i,i}},\qquad
 L_i=m_i b_i(X).
```

Así (D2) para $`s=i+1`$ es exactamente $`\mathbf E_{\nu_i} L_i\le n^{-.80+o(1)}`$.

**Proposición.** Sean $`0\lt a\le .80`$ y $`\varepsilon\gt0`$ fijos. Uniformemente en las matrices e índices anteriores,

```math
 f_i\le a-\frac{a^2}{4\cdot1959\cdot .00683}-\varepsilon
 \quad\Longrightarrow\quad
 \nu_i\{L_i\le n^{-a}\}\le
 \exp\left(-\Omega_{a,\varepsilon}((\log n)^2)\right).
 \tag{L1}
```

En particular, bajo una cobertura crítica y para **cada** precio admisible de D, con $`a=.7506`$ el antecedente vale simultáneamente en todos los índices del intervalo para $`n`$ suficientemente grande. La conclusión es para cada ley $`\nu_i`$. No se supone que las leyes formen un proceso compatible bajo restricción de prefijos.

## 2. Eliminar varias filas

Suponemos $`f_i\le .80`$. Sean $`V(x,y)=e^{T(x,y)}-1`$ y $`v_j=\mathbf E_{\gamma_X} V(X_j,y)`$. Para $`J\subseteq\{1,\ldots,i\}`$ de tamaño $`h`$, denotamos por $`m_{-J}`$ la media de columnas después de eliminar esas filas. Entonces

```math
 \frac{m_{-J}}{m_i}
 =\mathbf E_{\gamma_X}\prod_{j\in J}(1+V(X_j,y)),\qquad
 \mathbf E_{\nu_i}\left(\frac{m_{-J}}{m_i}\right)^i
 =\frac{A_{i-h,i}}{A_{i,i}}\le n^{h f_i}.
 \tag{L2}
```

Para la última desigualdad se integran primero las filas de la matriz de $`i`$ columnas. Con $`H(Y)=\mathbf E_x\exp(-\sum_{\ell=1}^i T(x,Y_\ell))`$ se tiene $`A_{i-h,i}=\mathbf E H^{i-h}\le(\mathbf E H^i)^{1-h/i}`$.

Fijar $`0\lt\delta\lt1`$. Salvo probabilidad $`\exp(-\Omega_\delta((\log n)^2))`$ bajo $`\nu_i`$, hay menos de $`\delta i`$ filas con $`v_j\gt .000413`$. Para probarlo, si hay $`d\ge\delta i`$ de esas filas, tomar $`h=\lfloor10^{-7}\delta i\rfloor`$ de ellas al azar sin reemplazo. Para $`y`$ fijo, denotar por $`\bar V(y)`$ la media de $`V(X_j,y)`$ sobre las $`d`$ filas. Después de menos de $`h`$ extracciones la media restante es al menos $`\bar V(y)-2h/(d-h)\ge\bar V(y)-10^{-6}`$, pues $`0\le V\lt2`$. Por condicionamiento sucesivo y positividad, la media del producto en (L2) para estos subconjuntos es al menos $`(1+\bar V(y)-10^{-6})^h`$. Integrar ahora en $`\gamma_X`$ y aplicar Jensen da algún $`J`$ con

```math
 m_{-J}/m_i\ge(1+.000412)^h.
```

En (L2) se pueden ensayar todos los $`J`$ de tamaño $`h`$. Como $`1959\log(1+.000412)\gt .806`$, Markov y la unión dan a lo sumo $`2^i n^{-.006h}`$, que es del orden requerido. Esta exclusión simultánea evita una cola meramente polinómica en (L1).

## 3. Una lista obtenida de las columnas

Fijada una historia, extraer $`r`$ columnas independientes $`Y_\ell`$ de $`\gamma_X`$. Formar, solo con esas columnas y la matriz dada, la lista

```math
 C(Y)=\left\{x:\frac1r\sum_{\ell=1}^r V(x,Y_\ell)\le .000414\right\}.
```

Si $`r\asymp\log n`$, con probabilidad $`1-o(1)`$ contiene **todas** las filas de la historia con $`v_j\le .000413`$. En efecto, para cada una la desigualdad de Hoeffding da error a lo sumo $`\exp(-r\,10^{-12}/2)`$, y la suma sobre $`i=O(\log n)`$ filas tiende a cero.

Para una fila que no es lenta, la probabilidad de entrar en la lista es a lo sumo $`e^{-Dr}`$, con $`D=.00683`$. Se usa, para $`0\le v\le e-1`$,

```math
 e^{-2v}\le1-1.53\,\frac{v}{1+v}.
```

En efecto $`(1+v)(1-e^{-2v})/v`$ decrece, porque el signo de su derivada es el de $`1+2v+2v^2-e^{2v}`$, y en $`e-1`$ vale más de $`1.53`$. Como $`V/(1+V)=1-e^{-T}`$, aplicar Markov a $`\exp(-2\sum_\ell V)`$ da la afirmación por

```math
 -\log(1-1.53(1-e^{-.005}))-2\cdot .000414\gt .00683.
```

En particular $`\mathbf E[|C(Y)|/m\mid X]\le b_i(X)+e^{-Dr}`$. No se exige acertar a la vez en todas las filas ajenas a la historia.

## 4. Contar las historias con pocas prolongaciones

Fijamos $`\varepsilon`$ como en (L1), y elegimos $`\delta\gt0`$ y $`\xi\gt0`$ pequeños en función de $`a,\varepsilon`$. Prescindimos de la excepción del apartado 2. Los casos con $`m_i\le n^{-a+2\xi}`$ tienen masa a lo sumo $`n^{i(f_i-a+2\xi)}`$ bajo $`\nu_i`$.

Para los demás, separar en un número acotado de niveles

```math
 n^{-l-\xi}\le m_i\le n^{-l},\qquad
 0\le l\le a-2\xi,\qquad d=a-l-\xi\ge\xi.
```

En un nivel dado, si $`L_i\le n^{-a}`$, entonces $`b_i\le n^{-d}`$. Tomamos $`r=\lceil d\log n/D\rceil`$. Por el apartado 3 y Markov, con probabilidad al menos $`1/2`$ para $`n`$ suficientemente grande, la lista tiene tamaño a lo sumo $`8m n^{-d}`$ y contiene al menos $`(1-\delta)i`$ de las entradas de la historia, contando repeticiones.

Pasar de columnas con ley $`\gamma_X`$ a columnas uniformes cuesta un factor a lo sumo $`m_i^{-r}`$, porque $`F_X\le1`$. Por tanto, para cada historia considerada, una muestra uniforme satisface ambas propiedades con probabilidad al menos $`n^{-(l+\xi)r}/2`$. En la dirección opuesta, para cualquier lista fija de ese tamaño la probabilidad de contener al menos $`(1-\delta)i`$ entradas de una historia **uniforme** es a lo sumo $`2^i(8n^{-d})^{(1-\delta)i}`$.

Contando de las dos formas y volviendo a $`\nu_i`$ mediante la cota $`m_i^i/A_{i,i}\le n^{i(f_i-l)}`$, se obtiene para el nivel una masa a lo sumo

```math
 2^{i+1} n^{(l+\xi)r+i(f_i-l)}
 (8n^{-d})^{(1-\delta)i}.
```

El logaritmo dividido por $`i\log n`$ está acotado por

```math
 f_i-a+\xi+\delta d+
 \frac{(l+\xi)(a-l-\xi)}{1959D}+o(1)
 \le -\varepsilon+\xi+\delta a+o(1).
```

Se eligen $`\xi,\delta`$ para dejar un margen fijo, también en la excepción de $`m_i`$ pequeño. La suma sobre los niveles y el apartado 2 prueban (L1).

## 5. Qué se excluye y qué falta

Si un rectángulo $`R`$ tiene área relativa $`n^{-d_R}`$ y coste medio $`t_R`$, restringir las $`i`$ filas y $`i`$ columnas a sus lados y aplicar Jensen da

```math
 f_i\le d_R+\frac{i}{\log n}t_R.
 \tag{L3}
```

Con $`a=.80`$, el umbral de (L1) antes de restar $`\varepsilon`$ supera $`.78804`$. Si $`f_i`$ queda por debajo de ese umbral con margen fijo, se puede **reducir** $`a`$ un poco y mantener el antecedente con margen. De aquí que (D2) para $`s=i+1`$ en un solo índice de este intervalo requiera $`f_i\ge .78804-o(1)`$. Un rectángulo con $`d_R+2000t_R\lt .78804`$ con margen fijo rompe (D2) en todos esos índices. Son más de $`.02k`$ para $`n`$ grande. El razonamiento no selecciona historias que estén en ese rectángulo.

En el caso crítico, por el [argumento de las áreas de D, apartado 1](../../erdos-688-revision-estrategia/d/informe.md), para cada precio admisible hay un rectángulo con $`d_R\le .738+o(1)`$ y $`t_R\le10^{-6}+o(1)`$. Por (L3), $`f_i\le .740+o(1)`$. Para $`a=.7506`$ el umbral supera $`.74007`$. Esto prueba la afirmación que sigue a (L1). En particular, intentar salvar (D2) alegando que la muestra uniforme casi nunca visita un rectángulo barato pierde la inclinación de las historias.

En sentido contrario, cuando $`L_i\gt n^{-a}`$, se obtiene un rectángulo de área relativa $`\ge (1-o(1))n^{-a}`$ y coste medio menor que $`(1-e^{-.005})/(1-e^{-1})\lt .008`$. Se toman las filas lentas y, como columnas, las $`\lfloor m m_i\rfloor`$ con menor coste medio en esas filas. La ley $`\gamma_X`$ no da a ninguna columna más de $`1/(m m_i)`$, de modo que el promedio truncado no excede el promedio con $`\gamma_X`$. Aquí $`m m_i\to\infty`$ por $`a\lt1`$.

**Límite.** El argumento es uniforme para matrices arbitrarias. No descarta que un precio elegido con la aritmética de las clases impida todos los rectángulos baratos. Tampoco prueba que exista una sucesión genuina con $`W_H=o(n)`$. Es una barrera para separar el promedio dinámico del problema estático, sin cambio en la cota $`1/e`$.
