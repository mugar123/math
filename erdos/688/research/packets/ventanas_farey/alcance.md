# B-274 · La selección previa puede depender del numerador

El [dictamen independiente de Codex](../../reviews/lectura_ventanas/informe.md) es favorable a (1)–(21) del [informe de autor](informe.md) como prueba escrita. La corrección del ensayo de varianzas del §9 se precisa más abajo.

## Qué queda descartado

Fijados $1/e<u<d<1/2$ y $2d<\alpha<1$, se permite elegir una amplitud compleja de módulo a lo sumo uno en **cada fracción no nula de denominador primo**, antes de observar la señal. Si la media ponderada de sus cuadrados de módulo tiene límite inferior positivo, las sumas de picos triangulares de (1) tienen normas divergentes en cada $\ell^r$, $2<r<\infty$. Tampoco hay integrabilidad uniforme de los cuadrados de la salida sobre todas las entradas acotadas por uno. Se conserva el orden de los cuantificadores. Para fases complejas los umbrales explícitos de (3) se promueven para la composición $T^*T$.

En el criterio más general de [B-270](../multiplicador_primos/alcance.md), un símbolo con norma uniformemente acotada que dé el contraste medio de (19) en una proporción fija de los primos del bloque deberá dar también un contraste de signo compatible en más de $P/(\log P)^C$ denominadores compuestos del mismo bloque. Basta un numerador coprimo por denominador en esta conclusión. Se incluye el análogo de energía del §8. La construcción de un símbolo que satisfaga el criterio sigue abierta, al igual que una mejora de $1/e$.

## Qué comprueban los 143 casos

En el §9 se debe leer el factor dos como el del paso de muestrear sobre **cuadrados** a muestrear sobre **todas las unidades**. En 143 de los 438 casos se infringe la comparación de esas medias si se omite el factor dos. Para $p=5$ y el menú $\{1,2\}$ con su indicadora, las medias son $1/4$ y $1/8$.

Esto no prueba que haga falta el mismo factor frente a $P^{-2\gamma}$ en la cota final absoluta de §3.2. En la notación de (R1) del dictamen, la suma no principal es la varianza de una función con valores en $[0,1]$ y por ello es a lo sumo $1/4$. Bajo (7) esa parte admite $P^{-2\gamma}/2$. La cota usada por el autor es suficiente en la prueba.

## Evidencia

Se han reproducido el [control inicial](verificar.py) y el [control independiente](../../reviews/lectura_ventanas/control.py) con y sin optimización, incluidos ambos ensayos negativos. En el segundo, el mutante conserva como reducido el denominador $19735$ aunque $1030/19735=206/3947$. Los anexos A y B del dictamen contienen propuestas adicionales y requieren lectura independiente. No se promueven aquí ni se añade formalización en Lean.
