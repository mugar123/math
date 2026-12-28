# B · Cuánta información común exige la máscara libre

**Propuesta de estrategia, 28 de diciembre de 2026.** La parte aritmética que falta está en el §3. La reducción y las comprobaciones de escala son argumentos escritos para contrastar la propuesta. No se ha iniciado el ensayo ni se afirma una mejora de $`1/e`$.

## 1. Un corte que baja el coste a 0.737

Se puede elegir $`u=.369`$ y llamar altos a **todos** los primos $`n^u\lt q\le n`$. Esta convención incluye parte de los primos por debajo de la raíz. Sea $`D_H(s)`$ el número de sus clases elegidas que contienen a $`s\in[1,n]`$. Supondremos $`W_H=\sum_s(D_H(s)-1)_+=o(n)`$. En la matriz de Hankel que también estudia [C](../c/informe.md) definimos

```math
m=\lfloor(n+1)/2\rfloor,\quad 0\le x,y\lt m,\quad
M(x,y)=1_{\{D_H(x+y+1)=0\}},\quad
\mu=\mathrm{Unif}\{M=1\}.
```

La masa de una clase módulo $`q`$ entre los pares es $`1/q+O(1/m)`$ contando por filas, incluso para $`q\gt m`$. Cada diagonal pesa a lo sumo $`1/m`$. Por Mertens y $`\pi(n)=O(n/\log n)`$, la densidad de unos es $`a+o(1)`$ con $`a=1+\log u=.003041365\ldots`$. Se usa la ley triangular real de la suma, sin hacerla uniforme.

Si la cota superior de #688 fuese alcanzable en límite, habría cubrimientos con corte inferior $`c_n\to1/e`$ y una clase por primo. La suma total de incidencias es $`n+o(n)`$, de modo que se cumple la hipótesis sobre $`W_H`$. Para $`(X,Y)\sim\mu`$ adjudíquese la suma a un primo bajo $`n^{c_n}\lt p\le n^u`$ que la cubre, con desempate fijo. La etiqueta común es $`L=(p,X\bmod p)`$. Si $`z_p`$ es el resto elegido, la pieza adjudicada $`B_{p,i}`$ está dentro del rectángulo

```math
R_{p,i}=\{x:x\equiv i\bmod p\}\times
\{y:y\equiv z_p-1-i\bmod p\}.
```

La suma de las áreas de estos rectángulos es $`(a+o(1))m^2`$, igual a la masa libre salvo $`o(m^2)`$. Se toma nulo el sumando de una pieza vacía. En cada pieza no vacía, la información mutua condicional es a lo sumo la divergencia respecto del producto uniforme en el rectángulo continente. La desigualdad $`t\log(1/t)\le1-t`$ da

```math
I(X;Y\mid L)\le
\frac{\sum_{p,i}|B_{p,i}|\log(|R_{p,i}|/|B_{p,i}|)}{\#\{M=1\}}
\le\frac{\sum_{p,i}(|R_{p,i}|-|B_{p,i}|)}{\#\{M=1\}}=o(1).
```

Sea $`s_n=\sum_{p\ \mathrm{bajo}}1/p`$. Usar la distribución de referencia $`1/(s_n p^2)`$ sobre las etiquetas da por entropía cruzada, con logaritmos naturales,

```math
I(X,Y;L)=H(L)
\le \log s_n + \frac{2}{a+o(1)}\sum_{p\ \mathrm{bajo}}\frac{\log p}{p}
+o(\log n)
=\left(\frac{2(u-1/e)}{1+\log u}+o(1)\right)\log n.
```

Aquí se mayoró la masa adjudicada a cada primo por la de su clase entera. El coeficiente es $`.736878873\ldots`$ frente a $`.861133\ldots`$ para el corte en la raíz. Así se baja de $`.74`$ sobre **toda** la ley, sin condicionar a posteriori en una subfamilia baja.

## 2. Objetivo suficiente y certificado global

Para variables finitas ponemos $`C_\gamma(\mu)=\inf I(X,Y;L)`$ con ley conjunta $`\mu`$ fija y $`I(X;Y\mid L)\le\gamma`$, permitiendo auxiliares finitos arbitrarios. Bastaría demostrar para cada sucesión genuina con $`W_H=o(n)`$

```math
C_{10^{-5}}(\mu)\ \ge\ (.74-o(1))\log n. \tag{B1}
```

La escala de error permitido es constante. Un resultado solo para independencia condicional exacta dejaría abierta la aplicación.

Para evitar una búsqueda sobre todas las etiquetas propongo un precio $`g(s)\ge0`$ por diagonal libre. Con $`1+\lambda=100\log n`$, $`r=(1+\lambda)/\lambda`$, $`r'=1+\lambda`$, basta

```math
\mathbf E_\mu g(X+Y+1)\le 10^{-4},\qquad
\log\|M(x,y)e^{-g(x+y+1)}\|_{\ell^r\to\ell^{r'}}
\le .0124+o(1). \tag{B2}
```

Las normas usan sumas, sin normalización. Para una ley $`\nu`$ en los unos, aplicar Jensen con las funciones $`\nu_X^{1/r},\nu_Y^{1/r}`$ en el emparejamiento positivo da

```math
H_\nu(X,Y)-\lambda I_\nu(X;Y)
\le(1+\lambda)\left(\log\|M e^{-g}\|_{r\to r'}+\mathbf E_\nu g\right).
```

En efecto, el logaritmo bajo Jensen es el de $`e^{-g}\nu_X^{1/r}\nu_Y^{1/r}/\nu`$ sobre el soporte de $`\nu`$. Promediar en las leyes condicionales da $`H(X,Y\mid L)\le(1.251+o(1))\log n`$ para la tolerancia de (B1). Como $`H_\mu(X,Y)=2\log n+O(1)`$, queda margen. Es una norma de promedios positivos. No se pide cancelación de fases.


## 3. Primer ensayo falsable

Sea $`R=A\times B`$ y $`E_R`$ la media uniforme en el rectángulo. Se puede reducir (B2) al siguiente problema de asignación. Buscar un precio $`0\le g\le1`$ de coste $`\mathbf E_\mu g\le10^{-4}`$ tal que, simultáneamente,

```math
|A||B|\ge n^{1.24},\quad E_R M\gt .992
\quad\Longrightarrow\quad E_R (Mg)\ge .013. \tag{B3}
```

Por $`1-e^{-g}\ge(1-e^{-1})g`$ esto da $`E_R(Me^{-g})\le .992`$ en todos los rectángulos grandes. Para el resto se usa la cota trivial. En indicadores el cociente de la forma bilineal por las dos normas $`\ell^r`$ es a lo sumo

```math
\max\{e^{.0124},.992\,e^{.02}\}=e^{.0124}.
```

Se pasa a funciones positivas perdiendo $`1+o(1)`$. En la descomposición por niveles de una función reordenada $`f_1\ge\cdots\ge f_m\ge f_{m+1}=0`$ el coste es

```math
\sum_{k\le m}(f_k-f_{k+1})k^{1/r}
\le \|f\|_r\left(1+\sum_{j=1}^{m-1}1/j\right)^{1/r'}.
```

Basta sumar por partes, acotar los incrementos de la potencia desde el segundo por $`(k-1)^{-1/r'}`$ y aplicar Hölder. Se paga este factor dos veces.


**Piloto anterior a (B3).** Tomar $`d=\lfloor n^{.630}\rfloor`$, $`\varepsilon_n=1/\log\log n`$ y solo los rectángulos con $`|A|=|B|=d`$, $`E_R M\ge1-\varepsilon_n`$. Para cada distribución sobre estos rectángulos, sea $`\pi`$ la ley de $`x+y+1`$ al escoger primero el rectángulo y luego el par uniforme. Sea $`\mu_S`$ la ley de esa suma bajo $`\mu`$. Preguntar si en **toda mezcla** el primer $`10^{-4}`$ de masa $`\mu_S`$ de las diagonales libres ordenadas por $`\pi(s)/\mu_S(s)`$ captura al menos $`.013`$ de masa $`\pi`$. Se fracciona la última diagonal. Si no existen tales rectángulos, se cumple de modo vacuo.

Basta una mezcla cuyo mejor recorte capte menos del umbral para refutar el piloto. El ordenamiento resuelve exactamente el máximo lineal en $`g`$ para la mezcla. Por minimax finito, si el test es afirmativo existe **un solo** precio válido para todos esos rectángulos.

El paso desde este piloto hasta una tolerancia fija es sustantivo. No hay tasa supuesta para $`W_H/n`$ ni para el error de adjudicación. Si el mismo test se lograse con cualquier tolerancia positiva fija, bastaría **directamente** para #688 incluso sin todos los tamaños de (B3). En efecto, por el §1 la mezcla de los $`R_{p,i}`$ ponderada por sus áreas está a distancia de variación total $`o(1)`$ de $`\mu`$. Sus lados miden al menos $`m/n^u-1\gt d`$. Sustituir cada lado por un subconjunto uniforme de tamaño $`d`$ conserva exactamente la mezcla. Por Markov se pierden $`o(1)`$ de los rectángulos al exigir la tolerancia fija. La ley restante de sumas sigue a distancia $`o(1)`$ de $`\mu_S`$, contradiciendo el recorte.


## 4. Qué obstrucción tiene que superar

* **Una sola progresión.** Sin precios, la prohibición de rectángulos casi libres afectaría incluso a dos progresiones de longitud $`d`$ y paso común $`p\asymp n^{.369}`$ primo bajo. Su suma recorre una progresión con pesos triangulares. En el índice de esta, cada $`q\gt n^u`$ impone una clase, por invertibilidad de $`p`$. Las escalas para los primeros módulos son $`q=d^{.369/.630+o(1)}`$, exponente superior a $`1/(e-1)`$. Aparece el problema de la unión de Green 43 en su versión de clases, aquí bajo la condición adicional sobre $`W_H`$. Probar la positividad uniforme de una subfranja en ese índice ya sería una vía suficiente por [B-356](../../../erdos/688/research/packets/umbral_general_lean/informe.md). Una única progresión excepcional ocupa a lo sumo $`2d`$ diagonales y cuesta $`O(d/n)`$ de precio, pues cada una pesa $`O(1/n)`$ bajo $`\mu_S`$. El piloto admite incluso $`o(n/d)`$ progresiones excepcionales de ese tamaño.
* **La gran criba cuenta con multiplicidad.** Para $`H_0=(n^{.50},n^{.51}]`$ y los tamaños de (B3), $`E_R D_{H_0}=\log(.51/.50)+o(1)`$ uniformemente. En cada bloque diádico $`q\asymp Q`$, expandir las congruencias y usar Cauchy y la gran criba aditiva con separación $`\gg Q^{-2}`$ da error $`O((n/Q+Q)/\sqrt{|A||B|})`$. La suma de los errores tiende a cero. Si $`D_{H_0}\le2`$, el complemento de $`M`$ tiene densidad al menos $`.0099-o(1)`$ y (B3) vale con precio nulo. Con solo $`W_H=o(n)`$, todo el peso detectado podría proceder de una fracción mínima de pares excluidos. El precio se cobra **sobre los libres**, de modo que no basta señalar las diagonales de gran multiplicidad.
* **Margen de la idea.** Un solo rectángulo libre llevaría a contradicción con la gran criba anterior. De hecho se puede llevar el umbral de área hasta $`n^{1+\delta}`$ para todo $`\delta\gt0`$ eligiendo $`.50\lt v\lt(1+\delta)/2`$ como extremo derecho de $`H_0`$. Por tanto la información común exacta, con $`\gamma=0`$, sí es al menos $`(1-o(1))\log n`$ al aplicar el límite de área a cada componente independiente. La continuidad para un alfabeto finito fijo no da el paso uniforme a (B1). Esa es la dificultad que debe medir el piloto.

Con [D](../d/informe.md) interesa usar la distribución de columnas creada por la penalización sucesiva de filas. Si se exigiese la contracción para pesos de columna arbitrarios volvería el obstáculo de los rectángulos. La posibilidad de promediar solo los pesos creados por el proceso es una ventaja comprobable del ensayo dinámico.


## 5. Originales, alcance y contraste con el archivo

1. [Sula y Gastpar, *On Wyner's Common Information in the Gaussian Case*, definiciones 1 y 2, (1) y (3), lema 2](https://arxiv.org/abs/1912.07083v2). Uso el análogo **finito** de (3), que allí se formula para variables continuas. Su cálculo gaussiano no se aplica a una máscara binaria. La tensorización del lema 2 requiere parejas independientes, ausentes en una tabla de sumas compartidas. [Prabhakaran y Prabhakaran, (2)](https://arxiv.org/abs/1206.1282) expresa el coste exacto con información condicional en ambos sentidos. [Kumar, Li y El Gamal, p. 1](https://arxiv.org/abs/1402.0062v1) distinguen el coste $`H(L)`$ de $`I(X,Y;L)`$. En §1 coinciden porque el desempate es determinista.
2. [Carlen y Cordero-Erausquin, teorema 2.1, (2.2)–(2.3)](https://arxiv.org/abs/0710.0870v2) da la dualidad entre desigualdades multiplicativas y de entropía. El §2 solo necesita la dirección elemental que aquí se comprueba directamente mediante Jensen. No se conoce aquí la constante requerida.
3. [Tao, lema 3.2 y argumento de §3](https://arxiv.org/abs/1509.05422) obtiene una escala $`H`$ con información mutua a lo sumo $`H/(\log H\log\log\log H)`$. Para usar los residuos como variables casi uniformes conjuntas se necesita el control sobre el módulo producto. A escala $`H=n^{.368}`$ la entropía de un entero de $`[1,n]`$ es a lo sumo $`\log n`$ y la de residuos independientes en una franja diádica sería del orden de $`H`$. La desigualdad informativa aislada sería vacua.
4. [Filaseta, Ford, Konyagin, Pomerance y Yu, (1.2) y lema 2.1](https://arxiv.org/abs/math/0507374v3) acotan densidades sobre los enteros. Para primos distintos el producto chino da el valor exacto al recorrer un período, sin controlar el peor intervalo corto. [Green, problema 43 y comentario, pp. 22–23](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=22) separa una unión de tamaño $`N^{1-o(1)}`$ en un bloque del objetivo de densidad positiva en una franja. Véase también la [comparación de cotas por pasos distintos](../../../erdos/688/docs/estrategia-2026-12-28/progresiones.md), en particular la hipótesis sobre el tamaño de la unión en el lema 2.1 de Chen y Korsky.


**Qué se reutiliza y qué se deja atrás.** [B-85](../../../erdos/688/research/packets/orden/informe.md), [B-89](../../../erdos/688/research/packets/secuencia/informe.md) y [B-346](../../../erdos/688/research/packets/etiquetas_previas/informe.md) miden la predicción de clases. [B-292 §1](../../../erdos/688/research/packets/entropia_p/informe.md) mostró que una prueba de entropía binaria por residuo podía equivaler al problema original. [B-377](../../../erdos/688/research/packets/entropia_maximo/informe.md) recupera clases a partir de controles agregados. El [prefijo](../../erdos-688-dos-franjas/retornos/b/prefijos.md) y su versión por intervalos suponen una máscara dada para decodificar. Aquí la máscara se deja variar y se pregunta por el coste de generar sus **pares**, sin pedir recuperar ninguna clase.

[B-188 §§2–4](../../../erdos/688/research/packets/restriccion/informe.md) exige compatibilidad de fases lineales en filas. [B-211 §§5–7](../../../erdos/688/research/packets/ecos_traslados/informe.md) trabaja con traslaciones del exceso y [B-261 §§3–6](../../../erdos/688/research/packets/proceso_colores/informe.md) con palabras de colores sobre progresiones. La adjudicación del §1 comparte su hipótesis extrema, pero en §3 se pierden tanto las traslaciones por primo como la identidad de los colores. Es una relajación comprobable y puede ser demasiado amplia. Tampoco se utiliza el [transporte de fases D11](../../erdos-688-estrategia-global/sesion2/README.md).

**Dictamen inicial.** Probaría el criterio dinámico si se conserva el promedio sobre las distribuciones generadas. Usaría el recorte de §3 para refutar una reducción a productos arbitrarios. No abriría ambas campañas de manera independiente. El punto de parada es recuperar solo la masa con multiplicidad o un precio distinto en cada producto sin presupuesto para combinarlos.
