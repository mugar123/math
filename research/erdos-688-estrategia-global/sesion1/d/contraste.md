# D y C · Qué queda del test aleatorio sin usar pesos nuevos

**Control interno de D12.** C propuso comparar con una onda de signos fijados antes de trasladar. D da la siguiente prueba por simetrización, incluida la contracción necesaria. Para el régimen de [D12a](traslados.md) ya basta el peso original $`Y=U`$ en el subconjunto $`S`$. Esto limita el valor de mejorar la probabilidad de ese teorema.

## Estimación simultánea

Para cada $`p`$ fijar una onda real centrada $`V_p`$ con coeficientes de módulo a lo sumo $`1/p`$. En adelante evaluar cada onda en un traslado uniforme independiente por primo, decidido tras fijar todas sus formas. Con probabilidad $`1-o(1)`$, simultáneamente para cada progresión alta auténtica $`X`$ y cada subconjunto $`S\subset P`$,

```math
 \left\|\sum_{p\in S} V_p\right\|_{L^2(X)}\le C .
 \tag{D13}
```

La media en $`X`$ es uniforme. Fijada $`X`$, el lado izquierdo está acotado por $`\sup_h\sum_p|\langle V_p,h\rangle_X|`$ en la bola unidad real. La suma de las esperanzas para un $`h`$ fijo es $`O(\sum_p1/p)=O(1)`$ por la covarianza de [CA1](../c/revision_a.md). Poner $`Z_p(h)=|\langle V_p,h\rangle_X|`$ y $`k=\lceil\log n\rceil`$. Con signos independientes $`\epsilon_p`$ equiprobables,

```math
 \left\|\sup_h\sum_p(Z_p(h)-\mathbb E Z_p(h))\right\|_{L^k}
 \le2\left\|\sup_h\sum_p\epsilon_p Z_p(h)\right\|_{L^k}
 \le2\left\|\left\|\sum_p\epsilon_p V_p\right\|_{L^2(X)}\right\|_{L^k}.
```

Para la primera desigualdad sustituir la esperanza por una copia independiente usando Jensen. Cada diferencia tiene la misma ley si intercambiamos las copias independientemente. Introducir así los signos y separar por la desigualdad triangular. Todos los supremos incorporan el vector cero.

Para la segunda desigualdad quitar los valores absolutos uno por uno. Dados los otros signos y las ondas, sean $`a_h`$ la contribución restante y $`x_h=\langle V_p,h\rangle_X`$. Poner $`u_\pm=\sup_h(a_h\pm x_h)`$. Con el valor absoluto los dos supremos son $`\max(u_+,u_-)`$ y un número entre cero y $`\min(u_+,u_-)`$. Su media de potencias de orden $`k`$ no aumenta respecto a la de $`u_\pm`$. Repetir y usar dualidad de la norma euclídea.

Para signos prefijados CA1 da una cota fija salvo probabilidad $`\exp(-\Omega(n^{.184}))`$. En la excepción basta la cota trivial $`n^{.39}`$. Como $`k=O(\log n)`$, el momento normalizado de la derecha es $`O(1)`$. Por Markov a un múltiplo fijo suficientemente grande de esa constante se obtiene probabilidad de fallo menor que $`n^{-4}`$ por progresión. La unión sobre $`O(n^{1.2})`$ progresiones prueba D13.

## Aplicación

Sumar D13 al cuadrado con las masas de las progresiones altas. Por (A6) con coeficientes acotados por $`1/p`$ y Cauchy con $`D-U\le D`$, queda uniformemente $`|E U \sum_{p\in S}V_p|\le O(\sqrt w)+o(1)`$.

En D12 elegir como coeficiente de $`V_p`$ la fase de $`\widehat v_p(j)`$ dividida por $`p`$, o cero si se anula. Los traslados afectan igual a los dos coeficientes. Para complejos $`z,y`$, $`|z|\le\Re(z\,\overline{\mathrm{sgn}(y)})+2|z-y|`$ con la misma convención en cero. Aplicada a cada coeficiente de $`U`$, la discrepancia de D12a da $`\mathcal B_S(U)\le a_* b/4+O(\sqrt w)+o(1)`$.

Para recuperar la probabilidad exponencial de D12 aplicar su prueba de distancia al conjunto bueno de D13. Cambiar traslados de masa recíproca $`r`$ cuesta a lo sumo $`(2+o(1))\sqrt r`$ en la correlación, por gran criba en el intervalo entero, incluso para $`S`$ arbitrario. Tomar $`2\sqrt r\lt a_* b/4`$. Queda $`\mathcal B_S(U)\le a_* b/2+o(1)`$ si $`w=o(1)`$. Basta la unión completa con su peso inicial. La elección de las fases internas tras observar sus propios traslados seguiría invalidando la prueba.
