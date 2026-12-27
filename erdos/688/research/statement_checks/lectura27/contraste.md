# B-233 · Qué certifica el modelo fraccionario

Acepto los 45 teoremas del [informe](../../packets/dual_lean/informe.md) con las precisiones de esta página. El control de los [tipos](tipos.txt) y [premisas](premisas.txt) se repite mediante el [extractor](extraer.py). En la [lectura ciega](lectura.md), Claude Code recibió las declaraciones y las definiciones. En la [segunda lectura](revision.md) recibió además las pruebas, el argumento del autor y las fuentes auxiliares identificadas. Los [dos](lectura.json) [registros](revision.json) incluyen Opus 5.6 y otros modelos. Se comprobaron por separado [los insumos de la primera fase](lectura.sha256) y [de la segunda](revision.sha256).

## 1. Alternativa y salto

[DualStrict](../../../DualStrict.lean) excluye exactamente los niveles para los que existe una distribución de probabilidad en las posiciones con suma de precios máximos estrictamente inferior al nivel. El precio de una clase es la suma de los pesos de sus posiciones. Las familias de módulos y de posiciones son finitas. Los módulos son positivos. El caso sin posiciones es factible para todo nivel y no admite tal distribución.

El certificado de [DualCut](../../../DualCut.lean) para $n>1$ implica que en el supremo fraccionario falla la cobertura fraccionaria. También excluye la cobertura entera, al combinarlo con [of_integer](../../../FractionalBand.lean). La segunda lectura corrige con ello la interpretación incompleta del §7 de la primera. Estos dos lemas por sí solos no dan una separación estricta de los supremos.

Cuando el supremo fraccionario es positivo, el primo que desaparece tiene una clase cuyo peso compensa el defecto de la suma de máximos para **la distribución elegida**. Esta afirmación no identifica el defecto del mejor peso posible. La existencia de una distribución separadora, la realización de los máximos de cada fila y la conservación del mismo peso en el salto son suficientes en el uso posterior.

## 2. Cálculo de frontera

Queda explícita la correspondencia numérica que pide el segundo dictamen. Para $n=23$ los máximos enteros de posiciones cubiertas con primos $p>1$, $p>2$ y $p>3$ hasta 23 son, respectivamente, 23, 21 y 17. El [control independiente de B-228](../../reviews/lectura_exponentes/control.py) enumera las elecciones de las clases pequeñas. Para las cuatro mayores, cada clase aporta a lo sumo dos puntos. Las ganancias dobles son parejas disjuntas de posiciones libres, a lo sumo una por diferencia prima, y las demás clases se usan de una en una hasta agotar los huecos.

Desde el 3 incluido se cubre fraccionariamente. En el primo 3 se reparte $(6,7,7)/20$, en los primos estrictamente entre 3 y 23 se usa masa uniforme y en el 23 se asigna $36/460$ al residuo de cada múltiplo de 3 de $[1,23]$ y $13/460$ al de cada otra posición del mismo intervalo. La carga común es $74394429/74364290>1$. Al excluir el 3 ni siquiera la suma de capacidades llega a 23. Por el extremo estricto se obtiene
$$
 \varepsilon_{23}=\frac{\log2}{\log23}
 \quad<\quad \varepsilon^*_{23}=\frac{\log3}{\log23}.
$$
Se reprodujeron ambos programas, incluido el [del autor de B-228](../../packets/brecha_entera/verificar.py), en Python normal y con optimización. Las mutaciones del techo y del extremo fracasaron como se esperaba. Este ejemplo numérico no se atribuye a los teoremas Lean de B-233.

## 3. Precisión de los límites

La limitación del modelo fraccionario indicada por el segundo lector coincide con la conclusión de [B-213](../../packets/capacidad_fina/alcance.md). Por [GapRange](../../../GapRange.lean) su exponente tiende a $1/e$. Esa convergencia sola da $p_*=n^{1/e+o(1)}$, sin determinar un cociente asintótico uno. De hecho el desarrollo escrito de B-213 daría $p_*/n^{1/e}\to\exp(C/e)>1$. La precisión de segundo orden no se ha usado en Lean.

El paso que incorpora información adicional de las clases enteras está en [B-236](../../packets/brecha_lean/informe.md). Para $n$ grande, los pesos siguen siendo admisibles tras trasladar la elección con un mismo desplazamiento para todos los primos. Las cuentas de pares y ternas sí distinguen los dos supremos.
