# Decimoquinta ronda · La cobertura por clases enteras y fraccionarias

26 de diciembre de 2026. **Las dos preguntas de Erdős siguen abiertas.** La mejora para clases arbitrarias afecta al término de orden $1/\log n$. El límite superior general que sabemos justificar continúa siendo $1/e$. En esta ronda también se determina un umbral de cobertura de muestras aleatorias y se separan los óptimos entero y fraccionario para un ejemplo finito.

## 1. Qué hemos acotado para el problema original

Sea $\varepsilon_n$ el supremo de los $c$ que permiten cubrir $[1,n]$ con una clase por cada primo $n^c<p\le n$. Cuando un primo puede repartir una unidad de masa entre sus clases, y cada posición debe recibir al menos una unidad, llamamos $\varepsilon_n^*$ al supremo correspondiente. Escribimos $L=\log n$, $\ell=\log L$, $Q=n/L$, $T=L/\ell$ y $c=1/e+\xi/L$.

Sea $d_i$ la masa recibida en $i$, $W=\sum_i(d_i-1)_+$ y $h=\sum_i(1-d_i)_+$. Con clases enteras, $W$ cuenta aciertos repetidos y $h$ cuenta posiciones libres. El [argumento general de B-106](research/packets/perfil/informe.md), con [precisiones de alcance](research/packets/perfil/alcance.md), da
$$
 e\xi+\frac{0{,}0715\,W-1{,}4321\,h}{Q}\ \le\ J+o(1),
 \qquad J<0{,}14923041.
$$
Basta imponer $h=0$ y usar monotonía para obtener
$$
 \limsup_{n\to\infty} L(\varepsilon_n-1/e)
 \ \le\limsup_{n\to\infty} L(\varepsilon_n^*-1/e)
 \ \le J/e <0{,}0548988 .
$$
El precio de cada posición lo da una función continua lineal por tramos. Para un paso dado se acota la máxima suma posible en una progresión dentro del intervalo. El [barrido racional](research/packets/perfil/verificar.py) integra esas cotas y suma una estimación de la cola. La [búsqueda numérica](concentracion/ronda15/busqueda/mixta.py) que propuso los nudos es independiente de la validez del certificado. La [revisión](research/reviews/perfilnuevo/informe.md) contrastó la integración con otro cálculo.

La [segunda desigualdad de B-108](research/packets/holgura/alcance.md) es útil cuando hay muchos aciertos repetidos. Permite poner $114/994{,}8769625$ delante de $W$ y $1426/994{,}8769625$ delante de $h$, con término independiente $0{,}149446$. Se elige la mejor desigualdad para los valores considerados. El argumento de acoplamiento de ese paquete tiene hipótesis adicionales sobre las marginales de cada clase.

## 2. Qué permite la relajación fraccionaria

La constante continua $C$ de [la quinta ronda](concentracion/ronda5/capacidad_geometrica.md) describe la cobertura que se puede repartir sobre progresiones de paso real. Antes teníamos $0{,}14303<C<0{,}149654$. El [certificado inferior de B-107](research/packets/fraccional/alcance.md) y el superior de B-106 estrechan la banda a
$$
 0{,}148821703710<C<0{,}14923041.
$$
Los extremos distan menos del $0{,}275\%$ del inferior. Del lado inferior también se ha [revisado](research/reviews/plancontinuo/informe.md) la transferencia de la construcción a las clases de residuos. Resulta
$$
 0{,}05474844<\liminf_{n\to\infty}L(\varepsilon_n^*-1/e)
 \le\limsup_{n\to\infty}L(\varepsilon_n^*-1/e)<0{,}0548988.
$$
El extremo izquierdo es una afirmación de existencia de **distribuciones** de clases. Una prueba por pesos de posición que solo compara con los máximos por cada clase es válida para esas distribuciones. Para excluir coberturas en $0{,}36$ hace falta información adicional sobre la decisión de cada primo.

## 3. Cuándo se cubre un conjunto aleatorio

Para $d>0$ fijo escogemos los primos en $(d n/T,n]$. Incluimos cada entero de $[1,n]$ en $H$ de forma independiente con probabilidad $(\log T+c_0)/L$. El [teorema de B-110](research/packets/transicion/informe.md) y su [revisión](research/packets/transicion/alcance.md) dan una constante $b(d)$ tal que, con probabilidad tendente a uno,

* si $c_0<b(d)$ se puede cubrir $H$ con una clase por primo,
* si $c_0>b(d)$ es imposible incluso repartiendo las clases.

También vale para una muestra uniforme de $Q(\log T+c_0+o(1))$ puntos sin reposición. En el valor crítico no se concluye. Las cotas disponibles son
$$
 b(d)=C-\log d\quad(d\ge1),\qquad
 C+1-d\le b(d)\le\min(C-\log d,\gamma+1-d)\quad(0<d\le1),
$$
con $\gamma$ la constante de Euler. El paso nuevo es controlar la longitud máxima útil de una clase y el coste de redondear cuando esa longitud ya crece con $n$. El [caso de proporción fija](research/packets/huecosaltos/alcance.md) utiliza filas de longitud acotada. Los [antecedentes](research/prior_work/muestreo-y-primos-altos.md) explican la diferencia con otros modelos de muestreo.

La [extensión B-111](research/packets/tramoancho/alcance.md) cubre el paso a cortes $P=o(n/T)$ con $P\ge n^a$ para algún $a>0$ fijo. Si $\sigma=\log(L/\log P)=o(1/\sqrt\ell)$, el umbral en la densidad multiplicada por $L$ es $e^\sigma(\log T+b_0)$ hasta cualquier margen fijo, donde $b_0=\lim_{d\downarrow0}b(d)$. En particular para $P=n^{1-\lambda/\ell}$ con $\lambda>0$ fijo el término constante es $b_0+\lambda$. Para potencias fijas menores que uno las dos estimaciones obtenidas no se juntan.

Esta comparación tiene un límite importante. Las decisiones tomadas con los primos menores pueden modificar a la vez el número de huecos y las progresiones contenidas en ellos. No conocemos una ley que identifique esos huecos con una muestra independiente.

## 4. Un contraejemplo de catorce posiciones

En $[1,81]$, tomamos
$$
 H=\{1,2,7,20,23,24,25,26,29,30,63,74,80,81\}.
$$
Hay diez primos entre $81/2$ y $81$. La elección de una clase por primo cubre como máximo trece de estos puntos y se alcanzan trece. Dos medias clases por primo bastan para cubrir los catorce. El grafo de diferencias muestra el impedimento. Para cubrir todos los puntos harían falta cuatro parejas disjuntas con cuatro diferencias primas distintas, y solo hay sitio para tres. Este ejemplo se verifica hasta el final en Lean.

## 5. Qué se comprobó en Lean

| Archivos | Resultado |
| --- | --- |
| [WeightedRows](WeightedRows.lean) y [WeightedBalance](WeightedBalance.lean) | Paso de clases enteras a distribuciones, intercambio de las sumas sobre primos y puntos y balance exacto de faltantes y excesos. |
| [WeightedCover](WeightedCover.lean) y [WeightedLimit](WeightedLimit.lean) | Un mayorante por clase, la no negatividad y una estimación asintótica de la suma de mayorantes implican la exclusión para el predicado original. La estructura Cost explicita esas hipótesis. |
| [UpperConflict](UpperConflict.lean) y [UpperExample](UpperExample.lean) | Criterio de emparejamiento, cota por grupos de colores que comparten extremos e igualdad del óptimo entero en el ejemplo. |
| [WeightedHalves](WeightedHalves.lean) y [UpperGap](UpperGap.lean) | Reparto por mitades, cobertura de los catorce puntos y exclusión de una separación estricta por precios no negativos. |

La [reproducción serial](research/lean/281-serial.log) pasó en los 281 módulos, con comprobación externa de axiomas en 152 declaraciones seleccionadas. La estimación asintótica de B-106 para el perfil concreto y los argumentos de B-107 a B-111 están en las pruebas escritas. El certificado racional por sí solo tampoco prueba el paso al límite.

## 6. Reproducción

El [cuaderno](Erdos688.ipynb) contiene 112 celdas y se ejecutaron sus 55 celdas de código. Las secciones 53 a 55 comprueban los redondeos por $e$, el ejemplo de 81 y las 3125 listas de probabilidades marginales en un caso del redondeo de B-110. En la raíz del proyecto se pueden repetir los controles con las órdenes siguientes.

```bash
bash verificar.sh
python3 research/comprobar.py --kit perfil fraccional holgura huecosaltos transicion tramoancho
python3 research/reviews/comprobar.py
```

El [mapa de dependencias](research/maps/688_map.md) separa las afirmaciones revisadas y las condicionales. Las nuevas investigaciones sobre el redondeo de conjuntos prescritos y la reparación de una cobertura parcial continúan en paralelo.
La [auditoría completa](AUDITORIA.md) terminó con 1438 teoremas públicos en 281 módulos. El proceso volvió a ejecutar 86 paquetes de pruebas finitas y a cotejar los archivos y recibos de 39 revisiones, incluidas investigaciones en curso. El número de controles refleja el tamaño del proyecto. No estima la parte resuelta de las dos preguntas.
