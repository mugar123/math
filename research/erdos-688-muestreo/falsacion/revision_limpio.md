# Lectura independiente de la muestra sin repeticiones

[Nota de D](../conjunto/limpio.md) · 29 de diciembre de 2026. **Dictamen favorable** sobre (M1) y la implicación de (M3) en la versión `067fd9c33ecb2ef23511c39a44dfe070cb8c0c5ce9fb5cedb2ebbe96f53bf996`. Primero leí los dos primeros apartados con las etiquetas (L1) y (L2) de la versión `a3d21cc55410caabefdac9a9f96144887d6caf997421c068c92b918aa47e8b3e`. La lectura es matemática, sin verificación en Lean.

## Comprobaciones

El paso a un rectángulo de baja densidad de errores usa la identidad de la cobertura $`D_P-1_S=(D_P+D_H-1)_+-(D_H-1)_+`$. La ley de la suma pesa cada sitio a lo sumo $`1/m`$, de modo que el coste medio adicional es $`o(1)`$. La masa de $`S`$ tiende a una constante positiva. Los restos elegidos de las progresiones bajas se conservan tras cualquier borrado permitido, aunque el rectángulo escogido pueda cambiar.

Para un rectángulo de paso primo bajo, una ecuación de diferencia con una variable nueva tiene probabilidad a lo sumo $`1/q+1/N_A`$ en las filas. Al exigir dos pares no ordenados diferentes, cada par tiene un extremo que no aparece en el otro. Dejando esos extremos libres y fijando el resto se obtiene la cota al cuadrado incluso si comparten el tercer extremo. El mismo argumento funciona en las columnas tras condicionar en las filas, pagando el factor $`n^{.003}`$ por variable. Los exponentes de descarte $`.262`$ y $`.262-.006`$ son positivos y el primero excede $`-2000\log(1-10^{-6})<.00201`$. No se resta una probabilidad polinómica de una cantidad exponencialmente pequeña en $`k\log n`$. El descarte de filas se hace antes de la segunda aplicación de Jensen.

Si dos colisiones usan el mismo par de columnas y se orientan igual, restarlas elimina las columnas. Una diferencia no nula de términos derechos tiene a lo sumo dos divisores primos altos, pues su valor absoluto no pasa de $`2n`$ y $`3u>1`$. Cuando la diferencia es nula, las filas retenidas fuerzan que se repita la misma colisión o que el par de columnas coincida en cada fila. Un par de filas coincidente para un primo da análogamente $`k`$ colisiones y se excluye cualquier otro tipo para ese primo. Quedan como máximo $`k`$ pares de celdas que coinciden módulo cada primo. Un residuo repetido $`j`$ veces pierde $`j-1\le\binom j2`$ valores, de modo que el límite de residuos perdidos es correcto.

En (M3), tras fijar los dos extremos del primer par, quedan como máximo dos primos altos salvo una igualdad entera. En un segundo par distinto hay al menos un extremo nuevo. La cota máxima por clase funciona incluso si el otro extremo se ha fijado. El coste $`O(k^4 n^{-\xi})`$ de las filas y el recorte de $`v\lt n^{-\xi/2}`$ son despreciables frente a $`n^{-a'+o(1)}`$ porque $`a'<.41\xi`$. En las columnas la pérdida es $`o(1)`$ uniformemente. Al elevar la esperanza recortada a $`k`$ se obtiene el exponente declarado.

## Lo que distingue la condición de residuos

Para **cualquier** muestra de $`k^2`$ enteros distintos en el intervalo, sea $`r_q`$ el número de residuos distintos módulo $`q`$. Ya sin la condición 3 se cumple

```math
 \sum_{q\,\mathrm{alto}}(k^2-r_q)\le 2\binom{k^2}2,\qquad
 \sum_{q\,\mathrm{alto}}\frac{k^2-r_q}{q}=O(k^4n^{-u})=o(1).
```

Basta cargar cada pérdida a una pareja con diferencia divisible por $`q`$. En particular, el logaritmo de la proporción de asignaciones altas que evitan la muestra se calcula, uniformemente en muestras de enteros distintos, mediante

```math
 \sum_{q\,\mathrm{alto}}\log(1-r_q/q)
 =-k^2\sum_{q\,\mathrm{alto}}1/q+O(k^4 n^{-u}).
```

La expansión usa $`k^2/n^u=o(1)`$ y $`\sum_{q>n^u}q^{-2}=O(n^{-u})`$. Esta es una cuenta de asignaciones, sin consecuencia directa para la peor asignación elegida de antemano. La condición 3 no da ahorro visible en esta cuenta ni en la masa recíproca. Sí separa concentraciones extremas en un primo determinado. Por ejemplo, con filas y columnas en sendas progresiones de paso alto $`q`$, todas las sumas dan el mismo resto, aunque se pueden elegir distintas como enteros tomando los índices $`0,\ldots,k-1`$ y $`0,k,\ldots,(k-1)k`$ si $`qk^2\lt m`$. Es un contraste de geometría, sin afirmar libertad para una tabla crítica.
