# C · Coste cuadrático de ajustar los sitios libres

[Blanco de C](../../erdos-688-revision-estrategia/c/informe.md) · [Eliminación de signos](signos.md) · [Redondeo de D](../conjunto/rigidez.md) · [Paridad de B](../coste/informe.md) · [Energía de Fourier de la corrección](../../erdos-688-muestreo/falsacion/fourier.md)

**29 de diciembre de 2026. Argumento de autor.** Se identifica por una suma de cuadrados cuándo es posible aproximar la máscara libre mediante coeficientes reales de coste cuadrático asintóticamente mínimo. La misma suma controla las desviaciones de las clases **no elegidas** de una franja alta y las de frecuencias de denominadores compuestos. El criterio mide una relajación. No se ha separado de cero el error espectral.

## 1. La palabra que hay que proyectar

Sean $`P,H,Z,w`$ como en [§1 de signos](signos.md). Escribimos $`E`$ para la media uniforme en el intervalo y $`a_n=EZ`$. En la franja $`Q=(n^{.369},n^{.495}]\cap\mathbb P`$ ponemos

```math
 d=D_Q,\quad U=1_{d>0},\quad G=d-U,\quad w_Q=EG,\quad
 b=\sum_{q\in Q}q^{-1},\quad r=a_n/b,
 \qquad \phi=Z-rU,\qquad F=Z+rG=\phi+r d.
```

Supondremos $`w\le10^{-4}`$ y $`n`$ suficientemente grande, así $`b>.29`$, $`a_n<.004`$, $`r<.014`$. Para $`V`$ el espacio real de sumas de funciones arbitrarias de períodos $`p\in P`$, definimos

```math
 \Delta=\min_{L\in V}\|F-L\|_2^2,\qquad \epsilon_n=n^{-.009} .
```

La norma se toma en el intervalo con medida de probabilidad. El recuento por parejas da $`E d=b+O(n^{-.505})`$ y $`EG^2=b^2-w_Q+O(n^{-.01})`$, usando $`G^2+G=d(d-1)`$. En particular

```math
 \|F\|_2^2=a_n+a_n^2-r^2 w_Q+O(n^{-.01}),\qquad E F=a_n+r w_Q .
```

**Comparación con borrados.** Para cualquier $`L\in V`$ con $`\|L\|_2\le1`$, cualquier conjunto $`B`$ de borrados de masa $`\delta`$ y $`h=E[1_{B^c}|L-Z|]`$, se tiene

```math
 \|L\|_2^2\ge a_n+a_n^2+\tfrac12\Delta
        -4h-8\delta-4r w_Q-O(\epsilon_n). \tag{C4}
```

Recíprocamente, el minimizador $`L_0`$ de la proyección cumple

```math
 \|L_0\|_2^2=\|F\|_2^2-\Delta,\qquad E|L_0-Z|\le\sqrt\Delta+r w_Q . \tag{C5}
```

En consecuencia, en toda sucesión con $`w=o(1)`$, $`\Delta=o(1)`$ equivale a la existencia de un ajuste **real** con $`h+\delta=o(1)`$ y $`\|L\|_2^2\le a_n+a_n^2+o(1)`$. No exigimos signo ni cota individual de ningún coeficiente. La equivalencia es para un error medio permitido, no para la interpolación exacta de (C1). Una tabla crítica con una clase por primo bajo sí tendría ese coste por el resto chino. Un margen fijo uniforme en $`\Delta`$ bastaría para mejorar $`1/e`$.

## 2. Cálculo sin ajustar ninguna clase baja

Para una frecuencia racional $`\theta`$ módulo uno escribimos $`\widehat f(\theta)=E_x f(x)e^{-2\pi i x\theta}`$. Entonces

```math
 \Delta=a_n+a_n^2-r^2 w_Q-(a_n+r w_Q)^2
          -\sum_{p\in P}\sum_{j=1}^{p-1}|\widehat\phi(j/p)|^2
          +O(\epsilon_n). \tag{C6}
```

Las clases de $`P`$ no han sido elegidas. La suma incluye todos los numeradores. Equivale por Parseval a la suma de las varianzas sobre los residuos de las funciones $`T_p\phi(j)=pE[\phi(x)1_{x\equiv j\bmod p}]`$.

**Prueba de (C4)–(C6).** Usemos la familia $`\mathcal R`$ formada por cero y todas las fracciones reducidas de denominador $`2\le m\le n^{.495}`$. Las exponenciales de esas frecuencias, en el intervalo, tienen matriz de Gram $`I+O(\epsilon_n)`$ en norma de operador. En efecto las frecuencias se separan por $`n^{-.99}`$ en el círculo. Ordenando por distancia, la suma de módulos fuera de la diagonal en cada fila es $`O(n^{-.01}\log n)`$ por la serie geométrica. Basta la cota de Schur o Cauchy ponderada. La prueba es la de [B-287, §2.2](../../../erdos/688/research/packets/consultas_distintas/informe.md) en una sola familia de frecuencias. Se puede trabajar en la complejificación de $`V`$, pues todas las familias usadas son estables por conjugación.

El espacio $`V`$ usa la subfamilia cero y denominadores $`p\in P`$. El desarrollo exacto de $`d-b`$ usa la subfamilia disjunta de denominadores $`q\in Q`$ con suma de cuadrados de coeficientes $`\le b`$. Por el control de Gram, $`|E[L(d-b)]|\ll\epsilon_n\|L\|_2`$. Poniendo $`J=\phi+a_n`$ obtenemos

```math
 E(LF)=E(LJ)+O(\epsilon_n)=a_n+a_n^2+E[(L-Z)J]+O(\epsilon_n),
```

pues $`ZU=0`$. Como $`|J|\le2`$, sobre los borrados se usa $`L-Z=L-F+rG`$ y se obtiene

```math
 |E[(L-Z)J]|\le2(h+\sqrt\delta\|L-F\|_2+r w_Q).
```

Al desarrollar $`\|L-F\|_2^2`$ se aplica $`4\sqrt\delta\|L-F\|_2\le\tfrac12\|L-F\|_2^2+8\delta`$ y se descarta el término favorable $`-r^2 w_Q`$. Esto da (C4). (C5) es Pitágoras y Cauchy.

Para (C6), la norma cuadrática de la proyección de $`F`$ sobre $`V`$ es, salvo $`O(\epsilon_n)`$, la suma de cuadrados de los coeficientes de análisis sobre su subfamilia. En efecto, se intercala la inversa de su matriz de Gram, que es $`I+O(\epsilon_n)`$. En los coeficientes de numerador no nulo $`F`$ se puede reemplazar por $`\phi`$, con error de norma euclídea $`O(\epsilon_n)`$ en la lista completa, pues $`d`$ solo usa frecuencias de la otra subfamilia y la constante. Esto prueba la fórmula.

## 3. Todas las clases que no se eligieron

Sea $`z_q`$ el residuo elegido del primo alto $`q`$. Se tiene simultáneamente

```math
 \begin{aligned}
 &\sum_{q\in Q}\frac1q\sum_{j\ne z_q\bmod q}
        |T_q\phi(j)-E\phi-r/q|^2
\\ &+\sum_{\substack{2\le m\le n^{.495}\\m\notin P\cup Q}}
        \sum_{\substack{1\le j\lt m\\(j,m)=1}} |\widehat\phi(j/m)|^2
 \le \Delta+O(\epsilon_n).
 \end{aligned} \tag{C7}
```

Para verlo, analizamos $`F-L_0`$ en las frecuencias de $`\mathcal R`$ ajenas a $`V`$. La suma de cuadrados está acotada por $`(1+O(\epsilon_n))\Delta`$. El vector de análisis de $`L_0`$ allí tiene norma $`O(\epsilon_n)`$ por la misma cota de Gram. Los coeficientes de $`F`$ son los de $`\phi`$ más los de $`rd`$. En estos últimos se puede emplear la lista exacta de síntesis salvo error de norma euclídea $`O(\epsilon_n)`$. Esta lista vale cero fuera de $`Q`$ y en $`h/q`$, $`1\le h\lt q`$, vale $`r e^{-2\pi i h z_q/q}/q`$. Por Parseval módulo $`q`$ la suma en esos numeradores es

```math
 q^{-1}\sum_{j\bmod q}|T_q\phi(j)+r1_{j=z_q}-E\phi-r/q|^2.
```

Se omite el sumando del propio residuo. Esto da (C7). Con un coste cuadrático $`\le a_n+a_n^2+\xi`$ y errores $`h,\delta`$, (C4) exige en (C7) una cota $`O(\xi+h+\delta+w+\epsilon_n)`$ para $`\xi\ge0`$. En particular el control conserva el orden del piloto si esos cuatro parámetros son $`O(1/\sqrt{\log n})`$.

**Por qué no se descarta la suma de frecuencias altas de entrada.** La [cota (W5)](../../erdos-688-muestreo/falsacion/fourier.md) también vale para $`Z`$ en lugar de la corrección $`g`$ y solo con $`w=o(1)`$. Su prueba usa ahora $`E[Z(d'-b')]=-b' EZ`$ para el grado de cualquier franja $`(n^\gamma,\sqrt n]`$ de masa $`b'`$ por encima de $`P`$, y el resto de la estimación de (W4) no cambia. Sin embargo la masa de altas de $`Z`$ tiene una fuente que se **cancela** al formar $`F`$. De hecho, en $`Q`$ el coeficiente sobre el propio residuo ya está fijado por $`\phi=-r`$ en su clase. Cobrarlo como parte de la discrepancia en (C7) sería incorrecto. Sigue sin demostrarse que las clases no elegidas o los restantes denominadores aporten un margen fijo o el del piloto.

**Alcance de la relajación.** Las cotas de [B, §2](../coste/informe.md) fuerzan proximidad cuadrática al mismo tipo de palabra para ajustes de paridad de coste pequeño. Aquí se permite todo el espacio de coeficientes reales bajo cota del coste cuadrático de la suma, y se incluye la vuelta (C5) para esa relajación. Una distancia pequeña al espacio real no daría por sí sola el ajuste con coeficientes enteros. Esta nota no reivindica una cota nueva para las dos preguntas de Erdős. Prueba escrita, sin Lean nuevo.
