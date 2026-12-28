# B-349 · Qué se puede deducir de una muestra muy concentrada

**Corrección.** Se adopta el [informe del autor](informe.md) de la versión c7beb93d0de9cb3f6eb88a1b6b4f06f356c94c5e con las correcciones de [§2 de la revisión independiente](../../reviews/lectura_forzadas349/informe.md). Se excluye (18) para perfiles y estados arbitrarios. Se conserva la fuente para poder reproducir el fallo, en lugar de modificar la edición examinada.

En el caso $d=2,\ b'=1,\ c=0$, el integrando de $J_D$ es $-1/2$ y la cota puntual de §6.1 exigía al menos $-1/4$. Se da ya en $n=169$, con $x=77$ y los primos $7,11,13$. El [control del revisor](../../reviews/lectura_forzadas349/control.py) reproduce este caso. Se han repetido este control y el [del productor](verificar.py) con y sin optimización y con ambos casos negativos.

## Alcance que se conserva

* Para §4 basta la cota universal más débil (R1). Para (17) se aplica el argumento de (R2) con todas las clases cero. En este perfil nunca hay tres primos activos. Así $V_{\mathbf0}\ge(S_2-3U)/4$ y el pago del estado inicial es a lo sumo $s^2 B(\omega)/2$. Si $B(\omega)\le1/4$ se supera la tolerancia $s^2/32$ para todo $n$ suficientemente grande. Es suficiente un perfil previo fijo y se puede prescindir del factor cuatro. La prueba por perfiles uniformes de (R3) explica además por qué se mantiene la conclusión de proporción de §6.1.
* En las condiciones de la variante de §§3–5, con $v<1/2$ y $K^2\le N/L^2$, se fuerza en cada relleno coherente una pérdida de salida $s_0-1+e^{-s_0}+o(1)>0$. La regla usa las dos listas completas, admite $o(mT)$ cambios en la comparación de §4.3 y conserva el factor $39/25$. Para deducir algo de los mínimos libres habría que cumplir a la vez el presupuesto de probabilidad.
* Se mantienen (19b), las condiciones de agrupación de §7 y la separación de §8 para las rondas originales A y B de [B-346](../etiquetas_previas/alcance.md). Intervienen los estados realmente alcanzados. No se equiparan los recorridos de las dos reglas.

La corrección se ha cotejado con las fórmulas del informe. El anexo abstracto del lector se conserva por separado. El fallo local no es una refutación de (18) como desigualdad de medias para progresiones. Sigue pendiente (12) en el régimen de muestras utilizable. No se obtiene una mejora del exponente.
