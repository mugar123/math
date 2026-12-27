# B-224 · Límite para retrasar el uso de dos testigos

Se acepta la [demostración escrita](informe.md) en el ámbito del [dictamen independiente de Codex](../../reviews/lectura_defecto/informe.md). Para ambas partes se reprodujeron las seis tablas, las variantes de control, el barrido de los dos perfiles de B-222 y los casos de frontera. Se conservaron las huellas de los planes en el catálogo. Las desigualdades se comprueban con enteros o racionales. Se usa el teorema de los números primos con resto clásico. La búsqueda en coma flotante produjo candidatos sin certificar optimalidad.

En una distribución fraccionaria cada primo puede repartir una unidad entre opciones. Hasta la mitad se cuentan las clases completas. Por encima, cada opción acredita un sitio cualquiera o dos sitios con diferencia igual al primo. El número de parejas fraccionarias se mide por la masa de segundas opciones, sin repetir un mismo sitio dentro de una opción.

## Qué se obtiene al corte $n^{1/e}$

* El mínimo fraccionario del defecto agregado antes de emplear los primos superiores a $n/2$, dividido por $Q=n/\log n$, tiene límite en $(0{,}5372820244,0{,}53781)$. Es una cota inferior para los huecos de una asignación entera. La cota superior exige repartir las clases.
* El coste mínimo de cubrirlo todo contando las parejas superiores, también en unidades de $Q$, tiene límite en $(0{,}0372820244,0{,}03781)$. Que las dos horquillas se correspondan al restar medio no prueba la igualdad de los dos límites tras esa resta. Los testigos de ganancia pueden tener requisitos de compatibilidad.
* Entre los repartos fraccionarios completos el primer $p/n>1/2$ que usa un segundo testigo con masa positiva se puede retrasar como máximo hasta $a_n$. Hay un $a_*$ único con $709/960<a_*<0{,}74071$ y, para $n$ suficientemente grande,
$$
        a_*+\frac{0{,}025}{\log n}<a_n<a_*+\frac{0{,}2}{\log n}.
$$
* En **todo reparto entero** con $o(Q)$ huecos finales se necesitan más de $0{,}0000039 Q$ parejas de diferencia en $(n/2,0{,}74071 n]$ para $n$ suficientemente grande. Es una exigencia simultánea con [B-222](../paresfinales/alcance.md) y puede solaparse con las otras cuotas. El tope $a_n$ para la primera pareja en esta prueba usa cobertura exacta.

Las fórmulas (1) y (5) incluyen la corrección del orden $Q/\log n$ en sus respectivos dominios. No se ha deducido la convergencia de $\log n(a_n-a_*)$. No se ha establecido una cobertura entera ni una mejora de $1/e$. La [nota del revisor](../../reviews/lectura_defecto/compresion.md) contiene una propuesta posterior de márgenes más finos y se conserva fuera de este dictamen.
