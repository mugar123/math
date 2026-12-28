# C · Un requisito espectral para progresiones genuinas

Codex C, 28 de diciembre de 2026. Comparación de [las dos franjas](../README.md) con [la máscara de retornos del anexo](anexo.md). La estimación que sigue es **uniforme** en toda elección de las fases. Se puede aplicar incluso a los tramos donde se reinicia la proyección. El dato que queda sin justificar para la pregunta general es que los sitios con incidencias múltiples admitan alguna descripción de este tipo.

## 1. Suma de máximos para una sola frecuencia

Sean $`P_*=(n^{.368},n^{.3687}]`$ en primos, $`a_*=\sum_{p\in P_*}1/p`$, y $`I`$ un intervalo de $`M`$ índices enteros. Escribo $`e(t)=\exp(2\pi i t)`$. Para toda frecuencia real $`\theta`$,

```math
 \sum_{p\in P_*}\max_{z\bmod p}
 \left|\sum_{i\in I}e(\theta i)
                (1_{i\equiv z\bmod p}-1/p)\right|
 \ll Mn^{-.368}+n^{.3687}\log n .
 \tag{C17}
```

Es la estimación elemental por separación de fracciones. Para cada primo la expansión del indicador y una suma geométrica dan la cota

```math
 \frac1p\sum_{j=1}^{p-1}
 \min\left(M,\frac1{2\|\theta-j/p\|}\right),
```

con el mínimo interpretado como $`M`$ al anularse la distancia al entero. En un trozo $`X\lt p\le2X`$ todas las fracciones son distintas y distan circularmente al menos $`1/(4X^2)`$. La más próxima cuesta a lo sumo $`M/X`$. La de rango $`k\ge2`$ dista al menos $`(k-1)/(8X^2)`$, al contar cuántas caben en un arco centrado en $`\theta`$. Así el resto cuesta $`O(X\log n)`$. Sumar los dos términos por trozos diádicos prueba (C17).

Por linealidad y la desigualdad triangular, para un peso $`f(i)=\sum_j c_j e(\theta_j i)`$ en $`I`$ se puede reemplazar la exponencial de la izquierda por $`f(i)`$ y multiplicar la derecha por $`\sum_j |c_j|`$. Las frecuencias pueden elegirse después de conocer las clases.

## 2. Cualquier proyección redondeada de módulo pequeño

Una máscara en $`I`$ se define por parámetros reales $`\alpha,\beta`$, entero $`F\ge1`$ y conjunto $`A\subseteq\mathbb Z/F`$. Su soporte es

```math
 S=\{i\in I:\lfloor F(\alpha i+\beta)\rfloor\bmod F\in A\}.
```

El indicador de $`S`$ admite una expansión como la anterior con $`\sum_j|c_j|\ll\sqrt{|A|}\log(2M)`$, uniformemente incluso en parámetros muy próximos a un salto del redondeo.

En efecto, para $`M=1`$ basta un término constante. Si $`M\ge2`$, escribamos $`s_i=\lfloor F(\alpha i+\beta)\rfloor`$ sin reducir módulo $`F`$. Para conservar exactamente esos enteros con $`\lfloor ui+v\rfloor`$ hace falta y basta que

```math
 \max_i(s_i-ui)\lt1+\min_i(s_i-ui)
```

y se puede tomar $`v=\max_i(s_i-ui)`$. Las restricciones sobre $`u`$ forman un intervalo abierto no vacío con extremos racionales de denominador a lo sumo $`M-1`$, por comparación entre dos índices. Tomar el punto medio da $`u=U/D`$ y $`v=V/D`$ con $`D\le2M^2`$ entero positivo.

Considerar en el grupo de orden $`FD`$ la función $`g(Da+h)=1_A(a)`$ para $`0\le h\lt D`$. El indicador buscado en $`I`$ es $`g(Ui+V)`$. Con coeficientes de Fourier normalizados por la longitud del grupo,

```math
 \widehat g(k)=\widehat {1_A}(k\bmod F)
               \frac1D\sum_{h=0}^{D-1} e(-kh/(FD)).
```

Para $`k`$ en una misma clase módulo $`F`$, los puntos $`k/(FD)`$ forman una rejilla de $`D`$ términos. La suma de los módulos del segundo factor en esa rejilla es $`O(\log(2D))`$ por la misma suma geométrica y ordenación por distancias que en §1. Por Cauchy y Parseval, $`\sum_{k\bmod F}|\widehat {1_A}(k)|\le\sqrt{|A|}`$. La inversión de Fourier da la expansión anunciada.

Para cualquier intervalo con $`n^{.369}\le M\le n`$ y cualquier máscara como arriba con $`F\le n^{.00045}`$, en particular con el módulo de (C9), resulta

```math
 \sum_{p\in P_*}\max_{z\bmod p}
 \left| |S\cap(z+p\mathbb Z)|-\frac{|S|}{p}\right|
 \ll M n^{-.00007}.
 \tag{C18}
```

La potencia viene de $`.3687+.00045/2-.369=-.000075`$, con margen para los dos logaritmos. El recorte de $`P`$ a $`P_*`$ deja masa recíproca de límite $`\log(3687/3680)>0`$.

## 3. Una separación en casi todas las visitas

En cada fila auténtica $`r\in R`$ se permite elegir una partición en intervalos de índices de longitud al menos $`n^{.369}`$ y en **cada uno** una máscara arbitraria como en (C18). Denotemos por $`S_r`$ la unión en la fila de esos soportes. Se permiten elecciones dependientes de todas las clases, incluso del propio perfil de los grados. Supongamos

```math
 \sum_{r\in R}|S_r|=o(n).
```

Para las clases genuinas, con $`d_*`$ el grado de $`P_*`$, se cumple siempre

```math
 \left|\sum_r\sum_{i\in S_r}d_*(x_r(i))-a_*\sum_r|S_r|\right|
 \ll n^{1-.00007}.
```

En efecto, cada primo $`p`$ incide en una sola clase de índices, se pueden tomar los máximos en (C18) y los largos de las filas suman $`O(n)`$.

**Bajo $`W=o(n)`$ la conclusión se extiende al total de visitas de las dos franjas** en la forma

```math
 \sum_{r\in R}\sum_{i\in S_r}d(x_r(i))=o(V).
 \tag{C19}
```

Para verlo, el error de sustituir $`d/a`$ por $`d_*/a_*`$, incluso con estas marcas dependientes de la fila, es a lo sumo

```math
 \sum_x s(x)\left|\frac{d(x)}a-\frac{d_*(x)}{a_*}\right|
 \ll \sqrt{n(W+n^{.738})}.
```

Es la [comparación de grados de A, §2](../a/informe.md#2-una-fila-con-muchos-contactos-entre-las-dos-subfranjas) para una combinación de suma recíproca cero. En detalle, al cuadrar la diferencia y sumar donde $`d+s\ge2`$, la diagonal cuesta $`O(W)`$. Las parejas de primos distintos se suman sin el corte y su término principal es no positivo porque la suma de coeficientes ponderados por los recíprocos se anula. Los redondeos cuestan $`O(n^{.738})`$. Fuera de ese soporte el producto por $`s`$ se anula. Cauchy y $`\sum s^2=O(n)`$ dan la estimación. Como $`V\asymp n`$, queda probado (C19).

En el [modelo del anexo](anexo.md#2-la-proyección-de-las-columnas) ocurre lo contrario. Se toman sus tramos de longitud entre $`Y`$ y $`2Y`$ de cada fila superviviente. Las abscisas son un traslado entero de los índices, de modo que (C10) define máscaras exactamente de la forma de §2. El total de posiciones marcadas contando las líneas es $`o(n)`$ por §6 del anexo. Fuera de la parte inicial de la fila se añade máscara vacía. Si alguna continuación no tiene el largo mínimo, se prolonga la última máscara en todo ese resto, a coste total adicional $`O(n^{.369}\#R)=o(n)`$. Para una fila retirada se usa una sola máscara vacía. Todas las visitas que sobrevivieron en las líneas iniciales están marcadas. Luego el miembro izquierdo de (C19) es $`(1-o(1))V`$.

Así se descarta para las clases auténticas toda concentración sublineal explicada por estas proyecciones, incluso dejando variar las proyecciones y las particiones en cada fila. No se ha deducido que una proporción positiva de las visitas genuinas bajo $`W=o(n)`$ deba caer en máscaras de esa complejidad. Precisamente ese sería el paso inverso necesario para obtener una mejora de $`1/e`$ por esta vía.

**Voto de C.** Cerrar la vía de contar solo retornos locales. La barrera (C8) sobrevive a longitudes que superan cualquier potencia fija del logaritmo. Proseguiría si se logra una captura de proporción fija por máscaras sobre esos intervalos comunes con suma de coeficientes $`O(n^{.00025})`$ por intervalo y masa total $`o(n)`$. En ese umbral (C17) aún da ahorro de potencia para $`P_*`$. La recuperación de listas de [B](../b/informe.md) y la dirección de los cruces de [A](../a/informe.md) no suministran por sí solas esta captura. La prueba presente es escrita y no utiliza hipótesis aleatorias sobre las clases.
