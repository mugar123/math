# Operador de cruces en el problema 810

Trabajamos en partes X, Y, Z de tamaño n. La tabla asigna a una celda (i,x) de X × Y un color z de Z o la deja vacía. En una misma fila o columna no se repite ningún color. Sean A la matriz de ocupación de la tabla y M_z la de las celdas con color z. Para cada fila i, sea T_i la matriz Y × Z cuyas unidades están en las posiciones (x,z) con color z en (i,x). Todos los cálculos de esta nota son sobre los reales.

## Dos identidades

Para filas distintas i,j, la matriz P = T_iᵀ T_j representa la aplicación parcial que va del color de la fila i al de la j en cada columna común. Es inyectiva y no tiene puntos fijos. Una entrada no nula en P² equivale a una pareja ordenada (x,y) de columnas comunes distintas en que el color de (j,x) es el de (i,y). En particular, el número de pares de aristas opuestas de igual color en rectángulos completos es

    D = Σ_{i<j} 1ᵀ (T_iᵀ T_j)² 1.

Un rectángulo bicolor contribuye dos. La condición D=0 equivale a (T_iᵀ T_j)²=0 para cada i≠j. También equivale a que la unión de los dos emparejamientos de i,j en Y × Z no admita un recorrido alternante de cuatro pasos sin retroceso iniciado en Z. Se permite que el recorrido regrese al inicio.

Sea L(W) = Σ_z M_z Wᵀ M_z para matrices X × Y, con producto de Frobenius. Es autoadjunto, pues las parejas ordenadas de celdas de igual color se pueden invertir. Si las dos celdas son iguales el operador contribuye un lazo, si son distintas enlaza sus dos cruces. Así

    ⟨A,L(A)⟩ = |E| + 2D.

Un refinamiento por filas se obtiene escribiendo P_j = T_j T_jᵀ. Es diagonal y su soporte son las columnas ocupadas de j. Para i≠j se tiene

    P_j T_i T_jᵀ T_i = T_j (T_jᵀ T_i)².

Por no negatividad y porque T_j es una permutación parcial, esta matriz se anula exactamente cuando (T_jᵀ T_i)² lo hace. Sumando en i, la condición equivale a P_j Σ_i T_i T_jᵀ T_i = T_j para toda j. El interés es que se anulan filas enteras de cada término cuando i≠j.

## Un obstáculo exacto a la positividad

En Z/7 con S={0,1,2,4} usar las celdas con y−x en S, de color y−2x. Dos celdas del mismo color difieren en (t,2t). Si los dos cruces estuvieran presentes, S contendría los cuatro términos r−t,r,r+t,r+2t de una progresión no trivial. Para cada t=1,…,6 los múltiplos sucesivos dan renglones circulares con a lo sumo tres posiciones consecutivas en S. También se puede ver sin enumerar, pues las diferencias de cuatro términos consecutivos en Z/7 tienen multiplicidades, para residuos no nulos, 3,3,2,2,1,1. En S todos tienen multiplicidad 2. La tabla es propia y D=0.

Sea J la matriz de unos. Los valores ⟨A,L(A)⟩, ⟨J,L(J)⟩, ⟨J,L(A)⟩ son 28,112,70. El último cuenta las parejas ordenadas de elementos de S con un cruce en S, multiplicadas por siete por traslación. Fijada la posición inicial, los residuos de extremos u,v en S dan cruce 2v−u. Se cuentan 10 parejas. Así el determinante de la forma en A,J es −1764 y el vector centrado 7A−4J da −756. Ni la positividad en su plano ni la del vector centrado son válidas en general. Este caso finito no resuelve 810.

## Experimentos

Desde la raíz del proyecto, ejecutar `python3 experiments/crosses.py` y `python3 experiments/cyclic.py`. El primer programa genera todas las tablas parciales propias de órdenes 1 a 3, contrasta los tres recuentos en ellas y en 500 muestras con semilla publicada. Los autovalores al final de la salida son solo aproximaciones. El segundo programa genera ejemplos con pendientes a y verifica la identidad y el determinante con enteros. Las salidas están en outputs/crosses.txt y outputs/cyclic.txt.
