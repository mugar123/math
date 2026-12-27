# Paso entre parejas

En una posición con t ≥ 8 etiquetas se emparejan las parejas ordenadas de etiquetas, de dos en dos, siempre que sean disjuntas y ambas crecientes o ambas decrecientes. Se continúa hasta que no es posible otro paso. Los puntos fijos no pueden contener tres parejas de etiquetas mutuamente disjuntas, porque dos tendrían el mismo sentido. Aplicando la cota de GridFour a un emparejamiento máximo de las etiquetas en los puntos fijos quedan a lo sumo 4(t−1) incidencias sin emparejar. Si de entrada había más de 7(t−1) incidencias, se han emparejado más de 3/7. Los ejemplos de hasta cuatro etiquetas comprueban solo las propiedades de la involución y su resto. Los que llegan al umbral de densidad usan entre ocho y veinticuatro etiquetas.

La suma de los grados de los pasos acumulados de la red es como mínimo 9n/10⁶, pues una pareja de filas disjuntas en etiquetas no tiene dos contactos. Los vértices son o(n), luego hay ciclos de cambios de parejas. Los dos contactos consecutivos en una misma fila son diferentes por la involución. No se afirma que todas las posiciones de contacto del ciclo sean distintas.

Se ensayaron <!-- const:exhaustive -->4165<!-- /const --> columnas exhaustivas y <!-- const:dense -->240<!-- /const --> densas. La fracción usada es <!-- const:weight -->3/7<!-- /const -->.
