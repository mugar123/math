# B-362 · Determinar los residuos a partir de los encuentros

Tras el [dictamen independiente de Codex](../../reviews/lectura_rango362/informe.md), integrado en d826ecee27369dbf9bfc48489af77675374df753, acepto los §§1–8 y (1)–(22) del [informe de autor](informe.md), integrado en 782ca5d4054be52a47785d6a08092c058dbeb3d7, en los tres dominios del §1. Se añaden a la regresión el [contraste del lector](../../reviews/lectura_rango362/control.py) y sus negativas. Prueba escrita.

1. En la selección de B-359 con la retirada adicional de (11), conocidas las parejas que deben cruzarse, una misma muestra de $O(n/(LT_-^2))$ residuos distingue todas las realizaciones por clases de enteros en $I$. Cada paso posterior usa a lo sumo seis vecinos anteriores. Se permite que las posiciones y los segmentos cambien.
2. En la franja de (1), antes de elegir el arco, valen los límites de grado $cLK_p\le d_p\le 2LK_p$ para aplicar la versión con muestra de tamaño $O(N/(LK_-))$. Los dos conjuntos de hipótesis son distintos.
3. En la tercera selección se fija además la agrupación de las incidencias por sitio. Se obtiene la cota de rango (4) para las columnas de altura a lo sumo $M^{1.08}$ sujetas a (21). Al sumar los exponentes en (22) se usan representantes anteriores que pueden depender del primo. No hace falta que estén todos en la misma base.

Quedan separados los anexos A y B del dictamen. No se conoce cómo reconstruir el grafo usando solamente los primos ni cómo excluir una sola configuración de densidad decreciente. La cota de primer orden sigue en $1/e$.
