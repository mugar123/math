# B-212 · Límite de una consulta de ausencias por muestreo

Acepto los §§1–2 del [texto completo](completo.md), con las correcciones y el complemento puntual del [orquestador](nota.md) y el alcance precisado por la [revisión independiente de Codex](../../reviews/prueba_extremo/informe.md). Se reprodujeron el [verificador](verificar.py), el [contraste](../../reviews/prueba_extremo/control.py) y sus falsaciones. El fragmento inicial queda excluido.

$P_0=(n^{1/4},n^{1/2}]$ y $Q=(n/\log n,n]$ en primos. Todas las clases de ambos conjuntos son independientes y uniformes. Se ven las clases de $Q$ y las de una muestra de $P_0$ independiente de la configuración, de probabilidad marginal a lo sumo $1/100$ por primo. Las marcas pueden estar correlacionadas entre sí. Para $q\in Q$, la puntuación de cada clase es el número de sitios que quedarían libres por los demás primos al excluir $q$. Cualquier regla basada en esas observaciones para elegir una clase por $q$ pierde en esperanza al menos

$$
 \frac15\lfloor n/q\rfloor\ \text{por primo},\qquad
 \frac{n\log\log n}{3\log n}\ \text{en agregado}
$$

frente a los máximos por separado, para $n$ suficientemente grande. Es una obstrucción para estimar uniformemente estas puntuaciones con la información indicada. Los puntos pueden repetirse en las sumas. No se cuenta una unión y no se cambian las otras clases después de cada elección. Tampoco se refuta el estimador centrado de [B-206](../precision_alta/alcance.md).
