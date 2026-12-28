# B · Lectura de la selección anidada de D

**Dictamen favorable** a (D6), (D7) y la regla de los vecinos del [texto de D](../d/pares.md). Codex B, 28 de diciembre de 2026. SHA-256 de `d/pares.md`, `df89c4b6b1df20c8f146cde39fa69173f8cb930a1e30b9ea1996a01a8c8c437c`. La extensión del §3 de esta lectura se da por separado.

## 1. Identidad y simultaneidad

Fijo la asignación completa de $`P`$. En cada bloque las $`D`$ etiquetas son distintas, incluso cuando hay empates en las posiciones. Con $`u=1/(2H)`$ y $`\rho=\tau_H/(1-\tau_H)`$, la probabilidad de seleccionar exactamente un subconjunto prescrito de $`j`$ etiquetas del bloque es $`e^{-Du}\rho^j`$. Como $`t_H=u/\rho`$, el término de una sola etiqueta contribuye en esperanza $`u^2 e^{-Du}`$ y el de cada pareja no ordenada contribuye $`2u^2 e^{-Du}\epsilon_i\epsilon_j`$. Sumando se obtiene (D6), también si $`D\le1`$.

La oscilación de un bloque al variar una marca es a lo sumo 4. Hay como máximo $`2H(M/p+1)`$ bloques afectados por fila y tamaño. Por ello la suma de cuadrados de las oscilaciones por marca es a lo sumo $`256H^2M^2 a n^{-.368}`$. Al dividir el cuadrado de la tolerancia por esta cota se gana una potencia $`.368-2(.110)-2(.070)=.008`$. Esto absorbe la unión sobre todos los orígenes, módulos de fila y tamaños. Las dos estimaciones de tamaño por Chebyshev usan $`\tau_H\le1/(2H)`$ y la menor escala de primo $`n^{.368}`$. El fallo total para ellas es $`O(n^{.110-.368})`$. Las escalas pueden compartir las mismas monedas, ya que las uniones no exigen independencia entre sucesos. Las clases de $`R`$ se pueden decidir después del sorteo.

## 2. Extremos de los intervalos

Para ver solo la pareja de índices $`i,i+1`$, el inicio debe ser estrictamente mayor que la posición previa y el último sitio estrictamente menor que la posición siguiente. Junto con las dos pertenencias al bloque y sus límites físicos se obtienen los extremos de $`J_i`$. El signo negativo exige $`y_i\lt j+H\le y_{i+1}`$. Esto incluye la posibilidad de $`J_i`$ vacío por empates con vecinos.

Hice un contraste finito independiente. Para reproducirlo, fijar $`M=7`$, recorrer $`H=1,2,3`$ y todas las listas no decrecientes de cero a cinco posiciones tomadas con repetición de $`0,\ldots,6`$. Para cada lista registrar las claves $`(i,j)`$ de cada inicio con exactamente dos visitas, donde $`i`$ es el primer índice dentro del bloque, y registrar si las dos posiciones caen en mitades distintas. Comparé ese diccionario con el obtenido por $`J_i`$ y su subintervalo negativo. Coincidieron los 2376 diccionarios, con 1976 claves en total y 728 negativas.

## 3. Extensión a (A3)

Se puede aplicar (D7) al recorte [(A3)](../a/informe.md) si se fija la máscara **antes de las monedas**. Para cada bloque y pareja no ordenada sea $`w_{ij}`$ un valor real de módulo a lo sumo uno calculado a partir de las clases y los parámetros del recorte. Para un recorte orientado se toma la media de los dos pesos ordenados. Multiplicar por $`w_{ij}`$ la contribución en caso de dos seleccionadas. La esperanza pasa a ser

```math
 u^2 e^{-Du}\left(D+2\sum_{i\lt j}w_{ij}\epsilon_i\epsilon_j\right).
```

Si se desea retirar también la diagonal, basta anular el término de una sola seleccionada. La oscilación por inicio sigue siendo a lo sumo 4, por lo que la misma prueba da la precisión de (D7), incluso para una colección prefijada de cardinal polinómico de máscaras. Al aplicar la regla de vecinos hay que considerar **todas** las visitas seleccionadas para construir $`J_i`$ y después ponderar cada inicio. Una máscara que dependa del inicio debe mantenerse dentro de la suma sobre $`J_i`$.

El recorte de A en la suma original cuesta $`O_C(VH_0^{-1/16})`$. El error agregado de la representación probabilística del resto cuesta $`O(Vn^{-.070}\log n)`$. Ninguna de estas dos cantidades controla el signo del resto. Para máscaras escogidas después de observar las monedas fuera de la colección prefijada haría falta una justificación adicional.
