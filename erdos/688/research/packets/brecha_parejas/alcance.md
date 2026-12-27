# B-229 · Separación de los óptimos de huecos y de parejas

Acepto los §§1–7 de la [prueba escrita](informe.md) con las precisiones del [dictamen independiente de Codex](../../reviews/lectura_brecha_parejas/informe.md). Se ha reproducido la comprobación de los tres planes mediante el [control del autor](verificar.py) y el [del revisor](../../reviews/lectura_brecha_parejas/control.py). Los dos rechazaron las respectivas mutaciones. El §8 es una implicación separada que requiere (21) para mejorar las constantes.

## La diferencia que se demuestra sin suponer cobertura

Usamos los primos en $(n^{1/e},n/2]$ y cualquier subconjunto, incluso vacío, de los primos mayores que $n/2$ hasta $n$. Se comparan los mismos primos y el mismo $n$ en los dos modelos. $H$ es el mínimo número de sitios sin cubrir eligiendo una sola clase por primo. $H^*$ es el mínimo de $\sum_i(1-d_i)_+$ permitiendo a cada primo repartir la unidad entre clases, con $d_i$ la cobertura recibida en el sitio $i$. Escribimos
$$
        Q=n/\log n,\qquad R=n^{(3-3/e)/2}/\sqrt{\log n}.
$$
Para todo $n$ suficientemente grande se tiene lo siguiente.

* Si $H^*>0$, entonces $H>H^*+0{,}0465R$, uniformemente para todos los subconjuntos superiores.
* Antes de emplear los primos mayores que la mitad, $H>H^*+0{,}238R$. En esta etapa $H^*>0{,}537282Q$.

La primera condición es esencial para el argumento. **Con los primos hasta $n$ se tiene $H^*=0$ en este corte para todo $n$ grande**. Por tanto no se obtiene de esa desigualdad que una cobertura entera completa sea imposible.

## Qué se obtiene si hay pocos huecos finales

Con todos los primos, sea $V$ el número de huecos finales de una elección entera. Se reparte cada sitio nuevo cubierto en la mitad superior entre sus posibles testigos, asignándole exactamente uno. Sea $a_n$ la máxima posición relativa de la primera pareja en las distribuciones fraccionarias completas de [B-224](../defecto_mitad/alcance.md).

* Las parejas enteras de diferencia en $(n/2,a_n n]$, más $V$, superan $0{,}18996R$ en todo reparto.
* Si $V=o(R)$, la primera pareja entera aparece antes de $(a_n-0{,}1899 R/Q)n$. Es una separación frente al óptimo exacto del mismo tamaño. El paso a los valores de los primos usa el corolario 1.3 de [Guth y Maynard](https://arxiv.org/abs/2405.20552v2).
* En §1.1 debe leerse que **existe una misma distribución** para todos los precios una vez fijados el reparto, el plan y los topes. No se afirma que la distribución sea única. Las parejas que conserva pueden desplazarse sin cambiar su diferencia. El ejemplo de $n=19$ de la revisión certifica que, en general, dos costes distintos no tienen por qué poseer un minimizador común.

La mejora demostrada sobre el óptimo fraccionario es de orden menor que $Q$ y no modifica por sí sola el límite de la primera pareja ni la cota $1/e$. La demostración compara los óptimos finitos directamente. No estima la diferencia restando expansiones cuyos errores superan el término obtenido.
