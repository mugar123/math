# B-161 · Qué parte de la suma de las tres franjas queda abierta

Se aceptan como prueba escrita las estimaciones (1)–(11) y el argumento algebraico de los §§1–5 del [informe](informe.md), de huella SHA-256 `e1ad53ddf9806c306e6b7d940b0a5b40ea15d0bc18258c38cf7b43c270383a0d`, bajo las precisiones del [dictamen independiente](../../reviews/marcas_exactas/informe.md). Para el estudio de los grados de §§6–7, véase [B-162](ley.md).

En las franjas de exponentes $(0{,}369,0{,}3693]$, $(0{,}3693,0{,}3696]$ y $(0{,}3696,0{,}370]$ se pondera cada posición por $D_A D_B$. Se conserva una mitad de esa masa con los grados $D_C$ menores, fraccionando el último átomo si hace falta. Para clases arbitrarias, la estimación (16) estudiada en [B-157](../marca_tercera/alcance.md) se reduce a dos contribuciones de (5).

* La suma de $D_A D_B D_C$ en la mitad conservada. Acotarla por $O(n)$ ya bastaría para forzar pérdida lineal con masas positivas.
* Los desplazamientos de representante $0<|t|<n^{0{,}05445}$ no divisibles por diez, con sus pesos de orden $1/t^2$ en las parejas de fase no degenerada.

Los demás términos cuestan $O(n)$ uniformemente, sin recortar. La estimación promediada en los multiplicadores de (6) permite aún que el multiplicador uno sea excepcional. Ambas contribuciones de (5) quedan justificadas con el polinomio común de grado fijo y altura polinómica del §4. La diagonal se controla en ese caso después de excluir el efecto de sus raíces enteras mediante la mitad inferior.

Con la hipótesis de inclusión **condicional** (7) la afirmación probabilística es simultánea tras todas las elecciones. En el ejemplo se pueden ofrecer $\lfloor n^{0{,}15}\rfloor$ clases uniformes independientes entre primos. En (8), $H_r$ solo considera parejas con $\Delta\ne0$. El pico adversario del §5.3 requiere los extremos superiores efectivos de las franjas completas. La condición allí es $\kappa>0{,}2611$ en el ejemplo, dentro del rango de menús de ese ensayo. El refuerzo logarítmico del §7 del dictamen no se incluye en esta decisión.

Este resultado restringe las asignaciones posibles. La deducción incondicional de pérdida lineal requeriría controlar la diagonal para cualquier clase elegida en cada primo de la tercera franja.
