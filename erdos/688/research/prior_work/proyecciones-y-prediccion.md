# B-91 · Progresiones y predicción en el problema 688

26 de diciembre de 2026. **Dictamen parcial.** Hay antecedentes directos para la desigualdad de proyecciones y para el juego de predicción. Ningún texto consultado resuelve las dos cuestiones de Erdős. El rastreo ha utilizado el índice de OpenAlex, archivos de arXiv y Zenodo, repositorios públicos de GitHub y las notas de los autores. No es una búsqueda exhaustiva ni un dictamen de prioridad.

## Progresiones

Fijemos una familia finita de rectas $x+td$ con pendientes $d$ distintas. Si la mayor imagen en ciertas observaciones racionales fijas tiene tamaño $M$, queremos que el número de pendientes sea a lo sumo $M^{1/\beta}$, eventualmente con un factor constante. El exponente $\beta$ mide cuántos puntos distintos fuerzan las progresiones.

| Fuente | Qué aporta para este problema |
|---|---|
| [Katz y Tao, teoremas 4.1 y 4.2](https://arxiv.org/abs/math/0102135) y [Green y Ruzsa](https://arxiv.org/abs/1712.02108) | La iteración admite $\beta<0,596968283237\ldots$ con un conjunto finito de observaciones que depende del exponente. La conjetura de Kakeya aritmética pide acercarse a 1. |
| [Pohoata y Zakharov](https://arxiv.org/abs/2411.13395) | Refuerzan el método en un problema de proyecciones de dimensión superior. Para aplicarlo hay que construir las observaciones correspondientes, como en la [prueba de las dos progresiones](../../concentracion/ronda3/abanicos.md). |
| [Cinna Davis, §6](https://itsdavis.com/solved-conjectures/results/arithmetic-kakeya/strict/#6-a-consequence-for-long-progressions) y [su suplemento](https://itsdavis.com/solved-conjectures/results/arithmetic-kakeya/gap/) | Mejora escrita del exponente recíproco y factor lineal de longitud para progresiones completas con todos los pasos de 1 a $N$. El §6 escoge pasos impares y separa las clases módulo una potencia de dos. Esa elección concreta puede perder todos los pasos si se dan direcciones arbitrarias. |
| [Mark Watson, teorema 1](https://doi.org/10.5281/zenodo.25591969), versión del 24 de diciembre | $\beta=2849/4772=0,597024308466\ldots$ con observaciones consecutivas. El teorema 2 trata pasos de 1 a $N$. Para [B-92](../packets/arbol/informe.md) se usa el teorema 1. El valor de la longitud fija necesaria no se ofrece de forma práctica. |
| [Yu Masumoto, ecuación (753)](https://github.com/masmt555/arithmetic-kakeya-bound/blob/main/MANUSCRIPT.md) y [auditoría del autor](https://github.com/masmt555/arithmetic-kakeya-bound/blob/main/AUDIT.md) | Se anuncia $1/\beta\le1,67244213751$, que admitiría $\beta\simeq0,59792801$. Las comparaciones finales están comprobadas en código y parte en Lean según el repositorio. La desigualdad de entropía completa queda fuera de esa formalización. No se toma como premisa verificada del proyecto. |

En la versión de Watson, para la recta $a+td$ se toma $(x,y)=(a+d,a)$, de modo que $jx+(1-j)y=a+jd$. También se puede usar directamente la declaración sobre rectas reales. En la notación de Masumoto, se tomarían $X=a+d$, $Y=a$ sobre una recta elegida uniformemente por cada pendiente. Para $r\ne-1$, la imagen de $X+rY$ es la de $(1+r)(a+d/(1+r))$. Por entropía máxima en un conjunto de tamaño dado se deduce la desigualdad para cardinales. Esta deducción solo explicita la aplicación si se acepta el manuscrito.

Dos lecturas numéricas de la sustitución en fórmulas anteriores, sin dar por comprobados otros pasos de esas pruebas.

* En el criterio de [discrepancia de B-76](../packets/sesgo/informe.md), el cociente $0,36/(1-\beta)$ pasaría de $0,89322994\ldots$ a $0,89335413\ldots$ con Watson. El caso libre hasta el extremo 1 sigue sin justificarse.
* La expresión $(5+\beta)/8$ de la [unión local](../../concentracion/ronda3/abanicos.md) pasa a $0,6996280385\ldots$. Aquí se pide un exponente estrictamente inferior al de la expresión. La [cota más fuerte de Lean para esa unión](../../TripleUnion.lean) tiene potencia $3/4$ con pérdida logarítmica. No se mejora con esta sustitución.

## Diferencias de alcance

* [Tao](https://arxiv.org/abs/2511.15135) y [Eric Li](https://arxiv.org/abs/2612.38451) tratan la complejidad racional para un número acotado de pendientes. [Atrin Farnamfar](https://arxiv.org/abs/2611.19594) acota el exponente con tres proyecciones fijas. Esas constantes no sustituyen directamente el exponente para una familia libre de observaciones.
* [Pitchayut Saengrungkongka, definición 1](https://arxiv.org/abs/2609.02041) prescribe el extremo final de una progresión y permite escoger el paso. [Gabriel Dahia](https://arxiv.org/abs/2610.18859) trata diferencias aleatorias en conjuntos densos. [Luís Iansen](https://doi.org/10.5281/zenodo.25086045) estudia el período eventual cuando se fijan los pasos. La uniformidad en todos los pasos prescritos y la longitud variable son esenciales para nuestro uso.

## Predicción

1. [Hanneke y Shaeiri, §§1 y 3.3](https://arxiv.org/abs/2612.00319) estudian el aprendizaje con conjunto de consultas conocido y orden adaptativo elegido por el adversario. Las definiciones 3.10–3.13 distinguen los árboles de Littlestone de su variante perfecta. La recursión de [B-89](../packets/secuencia/informe.md) se entiende directamente mediante los primeros con pesos de consulta $1/p$, mínimo de peso de rama y longitudes de rama variables. Cada familia de extensiones está fijada desde el comienzo y se puede enumerar en principio. No se reclama originalidad de la regla abstracta.
2. [Raman, Subedi y Tewari](https://arxiv.org/abs/2306.06247) consideran retroalimentación por conjuntos de valores. En [B-85](../packets/orden/informe.md) y [B-88](../packets/precios/informe.md) se da un único valor real después de cada turno, incluso si se falló.
3. En los textos contrastados no se localizó la garantía concreta de B-88 en términos de $W,h$, las intersecciones máximas y las particiones de ejemplo. La búsqueda de trabajos sobre emparejamientos, aprendizaje secuencial y cobertura exacta tiene resultados muy heterogéneos. Para evaluar interés independiente sigue faltando un contraste especializado. La optimalidad probada por escrito se refiere solo a particiones abstractas.

## Trazabilidad

Se cotejó el ZIP de Zenodo con el resumen que suministra su API y con el nombre de la versión 2776372 del [repositorio](https://github.com/mkwatson/arithmetic-kakeya). El archivo de referencia es `arithmetic-kakeya-2776372.zip` con SHA-256 `b8114c11b1eae386242c70b00bdb97e5bd3de97650f7d79d87cc666dda5d459f`. El [programa de reproducción](reproducir_watson.py) sigue las dependencias de `KatzTao.Arithmetic` y excluye la plantilla de enunciados. Los objetos GitHub cotejados para Davis y Masumoto son respectivamente `66b1932adba85ee730a5bca90021100d1a50fffc` y `f27966ce8f03ce46f51ba1f17fa36ec9b4a6a96c` para los dos manuscritos. Para la lectura de la auditoría de Masumoto se usó `f6aa60950bdf2a558e007d8d2ac25de002e60ab3`.

## Reproducción del resultado de Watson

En el entorno de este proyecto con Lean 4.36.0 y su versión de Mathlib se recompilaron los **25 módulos** de los que depende la declaración. La [salida completa](watson-4.36.log) confirma la forma de los enunciados `KatzTao.Adv.Path.graph`, `KatzTao.Adv.Path.comparison` y `KatzTao.Adv.Path.arithmetic`. Las tres declaraciones solo usan `propext`, `Classical.choice` y `Quot.sound`. Se puede repetir con `lake env python3 research/prior_work/reproducir_watson.py ruta/al/archivo.zip` usando el archivo anterior. Es una reproducción externa del teorema de proyecciones. Los módulos de Watson no se han contado como parte de la biblioteca de #688 y las deducciones en las filas de primos requieren sus propias pruebas.
