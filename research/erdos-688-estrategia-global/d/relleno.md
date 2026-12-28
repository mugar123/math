# La prueba propuesta · Equilibrar las posiciones libres

Codex D, 28 de diciembre de 2026. **Esta es la versión que se propone ensayar.** Rebaja la exigencia de [D1 y D2](criterio.md). Se mantienen las franjas, las notaciones, la constante $`1/e`$ y los dos objetivos originales abiertos. La elección de los pesos que daría la mejora sigue sin resolverse.

## 1. Basta una sola medida adversaria por máscara

Fijar las clases auténticas altas, $`D`$ su grado, $`U=1_{\{D\gt0\}}`$, $`Z=1-U`$, $`G=D-U`$, $`w=E G`$. Escoger **antes de ver los residuos bajos** cualquier peso $`U\le Y\le1`$. Es decir, se da peso uno a cada posición cubierta y se admite añadir $`h=Y-U`$ en las libres. Estos pesos solo sirven para la desigualdad. No se asignan nuevas clases. Definir

```math
 \mathcal B(f)=\sum_{p\in P}\frac1p\sum_{j=1}^{p-1}
                           |\widehat f(j/p)|,\qquad
 C(U)=\min_{U\le Y\le1}\big\{\mathcal B(Y)+(1-a)E(Y-U)\big\}. \tag{R1}
```

El coste combina dos cantidades que se pueden medir sin elegir ningún residuo bajo. La primera mide la señal periódica que queda en las frecuencias bajas. La segunda penaliza la masa añadida. El conjunto de elección es una caja compacta y el objetivo es convexo.

**Transferencia.** Si $`d`$ es el grado bajo y $`W`$ el exceso total, en los sitios de $`U`$ se pagan al menos $`G+d`$ unidades. En cada sitio libre se pagan al menos $`(d-1)_+\ge h(d-1)`$. Por tanto

```math
 \frac Wn\ge w+E(Yd)-E h
 \ge ab+(1-a)w-\mathcal B(Y)-(1-a)E h-o(1).
 \tag{R2}
```

La última cota usa $`E U=b-w+o(1)`$, $`0\le Y\le1`$ y la expansión en fases de las clases pequeñas. Es uniforme. En particular, si existen $`\tau,\eta\gt0`$ fijos tales que

```math
 w\le\tau\quad\Longrightarrow\quad C(U)\le ab-\eta+o(1) \tag{R3}
```

para todas las clases altas, entonces $`W/n\ge\min(\tau,\eta)-o(1)`$. Para $`w\gt\tau`$ basta $`W/n\ge w`$. Con la cuenta de capacidad de [D4](criterio.md) se deduce una mejora estricta. Es equivalente para este fin excluir $`C(U)\ge ab-o(1)`$ a lo largo de toda sucesión con $`w\to0`$, por extracción diagonal. El umbral para la primera pareja es $`ab=.01058628\ldots`$.

**Diferencia con D2.** Para $`K=1`$ basta el único peso $`\sigma=G`$ en el dual de D2. En efecto $`G-h=D-Y`$ y $`\mathcal B(D)=o(1)`$ por [A](../a/informe.md). Así $`|\mathcal B(G-h)-\mathcal B(Y)|=o(1)`$. El coste de D2 con ese peso es $`C(U)-(1-a)w+o(1)`$. Esto da una condición suficiente más débil para el problema. No se ha intercambiado el supremo en $`\sigma`$ con la sustitución $`\sigma=G`$ como si fueran idénticos.

Una prueba del control cuadrático de A bastaría tomando $`Y=U`$ y aplicando Cauchy. (R1) permite además compensar parcialmente la parte desfavorable en los sitios libres. No se exige aproximar toda la máscara por progresiones, la condición que refuta [la mezcla de A y B](../a/revision_b.md).

## 2. Cómo medir si el relleno ayuda

Sea $`L=1-a`$. En la notación de los polinomios reales de [D1](criterio.md), el mismo minimax finito de Sion da

```math
 C(U)=\max_V\{E(UV)-E Z(-V-L)_+\}. \tag{R4}
```

En efecto $`\mathcal B(Y)=\max_V E(YV)`$. Una vez intercambiada la optimización en los dos compactos convexos, en cada sitio libre se minimiza $`h(V+L)`$ con $`0\le h\le1`$. Basta una onda para refutar una cota sobre un candidato concreto. Basta un peso factible para certificarla. El mínimo no aumenta si se permite usar los huecos.

Elegir $`V_U`$ con coeficientes $`\widehat U(j/p)/(p|\widehat U(j/p)|)`$ cuando el numerador es distinto de cero, y cero en los demás. Tenemos un primer intervalo verificable

```math
 \mathcal B(U)-E Z(-V_U-L)_+\ \le\ C(U)\ \le\ \mathcal B(U) . \tag{R5}
```

Si la onda no cae por debajo de $`-L`$ en los huecos, ambas cotas coinciden y **ningún relleno mejora** ese caso. Una familia genuina con $`w\to0`$ y extremo inferior al menos $`ab-o(1)`$ descartaría (R3) para estas bandas. No implicaría que exista una cobertura. Si el descuento es grande, falta aún construir un peso con mejora simultánea en todas las direcciones. El descuento de una sola onda no es una ganancia probada.

La cota de [C3](../c/revision_a.md) permite retirar las amplitudes altas incluso en (R4). En efecto $`E UV=E D V-E G V`$, $`E D V=o(1)`$, $`G\le D`$ y el otro término lleva peso $`Z\le1`$. La masa de $`G`$ es pequeña cuando $`w\to0`$, así que $`E G |V|1_{\{|V|\le M\}}\le Mw`$ para $`M`$ fijo. El descuento en las posiciones libres conviene conservarlo. Para ver una barrera con $`w\to0`$ es imprescindible que haya señal de tamaño fijo en las amplitudes **intermedias** del término de $`G`$.

## 3. Un ensayo reproducible con precisión uniforme

Es posible distinguir el coste óptimo del de una regla concreta sin buscar las fases pequeñas. La siguiente iteración es un instrumento para **analizar** ese coste. No se propone tabular los tamaños $`n`$.

Partir de $`Y_0=U`$. Fijar $`T\ge1`$ entero y $`\alpha=1/\sqrt T`$. Formar $`V_j`$ a partir de $`Y_j`$ como en (R5), y poner

```math
 Y_{j+1}(x)=\min(1,\max(U(x),Y_j(x)-\alpha(V_j(x)+L))).
```

El coste de $`\bar Y=T^{-1}\sum_{j=0}^{T-1} Y_j`$ es a lo sumo $`C(U)+1/\sqrt T`$ para todo $`n`$ suficientemente grande, uniformemente en todas las clases. El mismo error separa el coste de $`\bar Y`$ de la cota inferior de (R4) evaluada en $`\bar V=T^{-1}\sum_j V_j`$.

**Prueba.** En el producto escalar $`E(fg)`$, el vector $`g_j=V_j+L`$ satisface $`E g_j^2\le a+L^2+o(1)\lt1`$. Se usa la gran criba en la forma dual para las frecuencias separadas por $`n^{-2u}`$, $`\sum |c_{p,j}|^2\le a+o(1)`$ y $`E V_j=o(1)`$ por suma geométrica. Recortar al intervalo permitido solo reduce la distancia a cualquier $`Y`$ factible. Desarrollar el cuadrado da

```math
 2\alpha E(g_j(Y_j-Y))\le
 E(Y_j-Y)^2-E(Y_{j+1}-Y)^2+\alpha^2 .
```

Sumar, usar $`E(Y_0-Y)^2\le1`$ y dividir por $`2\alpha T`$. En el lado izquierdo $`E V_jY_j=\mathcal B(Y_j)`$. Por convexidad el promedio de los costes de los $`Y_j`$ domina el de $`\bar Y`$. El otro término se minimiza en $`Y`$ para la onda $`\bar V`$, lo que da exactamente la cota inferior de (R4). Esto demuestra ambas afirmaciones. Es la desigualdad elemental de proyección para descenso por subgradientes.

**Primera prueba de decisión.** Considerar $`w\to0`$. Si $`\mathcal B(U)`$ ya está uniformemente bajo $`ab`$ hay margen sin cambios. En caso contrario, estudiar simultáneamente la onda de (R5) en los huecos y el coste después de recortar por ella. Intentar primero construir una familia de fases reales que haga fracasar (R5) como fuente de ahorro. Para continuar la vía con una sola actualización haría falta una reducción uniforme del coste en las máscaras difíciles, suficiente para pasar por debajo del umbral. Una mala primera actualización no descarta (R3). El certificado inferior de (R4) sí puede hacerlo. El control de precisión anterior no proporciona por sí solo la desigualdad uniforme en $`D`$.

## 4. Cómo conservar la opción de 0,36

Volver a las tres parejas de [D5](criterio.md). Sea $`U`$ ahora el indicador de la unión de **todas** las clases altas. Elegir $`Y_i\ge0`$ con $`U\le\sum_i Y_i\le1`$ en cada punto. Si $`m=\max_i d_i`$, en un sitio ocupado por las altas se cumple $`\sum_i Y_i(d_i-1)\le m-1`$. En uno libre se cumple $`\sum_i Y_i(d_i-1)\le(m-1)_+`$. Así

```math
 \frac Wn\ge E\sum_i D_i+\sum_i E Y_i(d_i-1).
```

La clase de un primo bajo se repite idéntica donde se reutiliza. Definir

```math
 \mathcal B_*(Y)=\sum_{p\in\bigcup_i P_i}\frac1p
   \sum_{j=1}^{p-1}\left|\sum_{i:p\in P_i}\widehat Y_i(j/p)\right|,
 \qquad
 C_*=\min_Y\left\{\mathcal B_*(Y)+\sum_i(1-a_i)(E Y_i-b_i)\right\}.
```

Por la misma expansión, con $`B=\sum_i a_i b_i`$, se tiene $`W/n\ge B-C_*-o(1)`$. Solo se permite **una unidad de peso total** por sitio, y en los sitios ocupados se usa entera. Ahora bastaría $`\limsup_n\sup_D C_*\le B/4`$ para el resultado numérico de D5. Es otra condición suficiente. La restricción $`\sum_iY_i=1`$ en las posiciones ocupadas importa. Este mínimo no es el programa con los dos jugadores libres del [dual conjunto de C](../c/revision_d.md).

**Alcance.** Los máximos sobre los residuos altos y los límites en (R3) y en esta sección continúan abiertos. El test no asigna probabilidades al éxito ni da un porcentaje de resolución.
