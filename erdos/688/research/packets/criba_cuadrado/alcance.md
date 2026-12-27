# B-246 · El cuadrado de la criba

Acepto los 17 resultados de las [fuentes de la criba](../../../ShortSieve.lean) en los términos del [informe](informe.md) y su [revisión independiente de Codex](../../reviews/lectura_criba/informe.md). Para enteros $1\le D\le A$ y $H\ge0$, si $B=\sum_{1\le d\le D}\mu(d)^2/d$, se prueba en Lean
$$
 \#\{p\text{ primo}:A<p\le A+H\}\ B^2\le HB+D^4.
$$
La restricción $D\le A$ asegura que todos los primos contados superan $D$. La [prueba del lector](../../reviews/lectura_criba/control.py) reprodujo la inversión, las masas y los recuentos en Python normal y con optimización. La mutación falla para $D=d=4,r=1$ con salida 10. Los casos con $A<D$ del §6 del lector constituyen un ensayo adicional sin promoción.
