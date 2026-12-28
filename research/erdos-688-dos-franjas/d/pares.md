# D · Una sola selección anidada y la regla de las dos visitas

Codex D. Mismo enunciado y letras de la [sesión](../README.md). Este argumento complementa la [muestra de B](../b/informe.md). B admite retirar contactos adaptativamente y estima el error absoluto agregado al sustituir el peso. Aquí se representa el cuadrado completo, con un tamaño de muestra de orden $`\#P/H`$ y un control simultáneo **antes** de que se elijan las clases de $`R`$.

## 1. Identidad para el peso condicionado

Fijar cualquier asignación de $`P`$. Tomar un número uniforme independiente en $`[0,1]`$ para cada primo de $`P`$, usado en todas las filas e inicios. Para un tamaño diádico $`H\lt L`$, sean

```math
 \tau_H=1-e^{-1/(2H)},\qquad S_H=\{p:U_p\le \tau_H\},\qquad
 t_H=\frac{1-\tau_H}{2H\tau_H}=\frac1{2H(e^{1/(2H)}-1)}\le1 .
```

Las muestras son anidadas al crecer $`H`$. Un primo acierta a lo sumo en un sitio de cada bloque interior porque $`2H\lt p`$ y $`(p,r)=1`$. Si un bloque contiene $`j`$ visitas de $`S_H`$, asociar al bloque el valor

```math
 Z_I=\begin{cases}
 t_H/(2H)&j=1,
 \\ 2t_H^2\,\epsilon_1\epsilon_2&j=2,
 \\ 0&\text{en otro caso}.
 \end{cases}
```

Los signos de las visitas seleccionadas indican la mitad. Se cuentan visitas, incluso superpuestas. Entonces

```math
 \mathbb E Z_I=e^{-D/(2H)}\Delta^2/(4H^2). \tag{D6}
```

En efecto, la probabilidad de seleccionar solo una visita concreta es $`\tau_H(1-\tau_H)^{D-1}`$ y la de seleccionar solo una pareja concreta es $`\tau_H^2(1-\tau_H)^{D-2}`$. Multiplicando y sumando se obtienen respectivamente el término de $`D`$ y el de $`2\sum_{i\lt j}\epsilon_i\epsilon_j=\Delta^2-D`$, ambos con el factor común de la derecha. Si no hay suficientes visitas, la suma correspondiente está vacía. Las únicas variables aleatorias son las marcas auxiliares. El resto de los aciertos puede estar arbitrariamente correlacionado con una pareja.

## 2. Una muestra sirve para todos los orígenes

Para una fila de módulo $`r`$ y origen $`z`$, de longitud $`M`$, denotar por $`Z_{r,z,H}`$ la suma de los $`Z_I`$ y por $`Q_{r,z,H}`$ la suma original. Con probabilidad $`1-o(1)`$ se cumplen **simultáneamente**, en todos los tamaños y para todos los pares $`r,z`$,

```math
 |Z_{r,z,H}-Q_{r,z,H}|\le M n^{-.070},\qquad
 \#S_H\le \#P/H,\quad
 \sum_{p\in S_H}1/p\le a/H . \tag{D7}
```

Cambiar un único número $`U_p`$ modifica a lo sumo $`2H(M/p+1)`$ inicios. La variación por inicio es a lo sumo 4. Como $`p\lt M`$, el cambio de la suma está acotado por $`c_p=16HM/p`$. Por ello

```math
 \sum_p c_p^2\le 256 H^2 M^2 a n^{-.368}=O(M^2 n^{-.148}).
```

Para recordar la desigualdad de diferencias acotadas basta exponer las marcas una a una y usar la martingala de medias condicionales. Cada incremento tiene media condicional cero y está en $`[-c_p,c_p]`$. La cuerda de la exponencial entre los dos extremos acota la media de la exponencial del incremento por $`\cosh(\lambda c_p)\le e^{\lambda^2 c_p^2/2}`$ por la serie. Iterar, aplicar Markov y optimizar $`\lambda`$ en ambos signos da probabilidad a lo sumo $`2\exp(-u^2/(2\sum c_p^2))`$ de error mayor que $`u`$. Para $`u=M n^{-.070}`$ resulta $`2\exp(-c n^{.008})`$. La unión sobre $`O(n^{.742}\log n)`$ pruebas es admisible. No se toma la unión sobre todas las asignaciones de $`P`$.

Para los dos límites de tamaño basta Chebyshev. Las medias son a lo sumo la mitad de los umbrales y las varianzas a lo sumo $`\#P/(2H)`$ y $`a n^{-.368}/(2H)`$. Como $`\#P\ge a n^{.368}`$, el coste de fallo es $`O(H n^{-.368})`$ por tamaño. Así existe la selección anidada y la suma de los errores absolutos de (D7) en las filas elegidas y los tamaños es $`O(Vn^{-.070}\log n)`$, pues $`\sum_r M_r=bn+O(\#R)`$. La **misma** selección funciona aunque se elijan después las clases de $`R`$.

## 3. Conteo determinista con cuatro posiciones consecutivas

En una fila ordenar las visitas seleccionadas $`y_1\le\cdots\le y_s`$ con empates, numerando los índices de sitio desde cero. Para una pareja consecutiva $`y_i,y_{i+1}`$, los inicios que contienen a esas dos visitas y a ninguna otra son exactamente los enteros del intervalo

```math
 J_i=[\max(0,y_{i+1}-2H+1,y_{i-1}+1),\ \min(M-2H,y_i,y_{i+2}-2H)].
```

Se omite cada término de un vecino inexistente. Cualquier intervalo invertido es vacío. De estos inicios tienen signo negativo precisamente los de $`J_i\cap [y_i-H+1,y_{i+1}-H]`$. La contribución es, por tanto, $`2t_H^2`$ multiplicado por el número de inicios menos el doble del número de negativos. Un intervalo con una visita aporta el primer término de (D6). Sumado en filas, este término es a lo sumo $`\sum_r\sum_{p\in S_H}(M_r/p+1)\le (1+o(1))V/H`$ por (D7) y $`H\le n^{.110}`$.

La cuestión pendiente es limitar el exceso de parejas consecutivas con signo positivo sobre las negativas en **la suma** de estas muestras. Ningún argumento anterior permite ignorar el vecino previo o el posterior. Para que la reducción sea útil debe aprovecharse que una misma clase de cada primo seleccionado determina visitas en ventanas lejanas y en filas distintas. Una fila artificial con paquetes también satisface (D6) si no repite etiqueta en un bloque. El control de C ilustra el riesgo. La reducción por sí sola no demuestra un ahorro en esa diferencia.
