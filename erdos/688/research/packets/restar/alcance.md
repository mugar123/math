# Qué garantiza la restricción a un intervalo

La [revisión independiente](../../reviews/proporcion/informe.md) ha confirmado la [demostración escrita](informe.md) del límite inferior de la razón de exponentes. El orden de los pasos de la construcción es relevante.

1. Se elige una progresión que conserva el margen de la desigualdad media. Se descartan todos los primos mayores que la longitud $m$ de la progresión. Cada uno podía alcanzar a lo sumo un punto de ella, lo que justifica el mínimo con uno.
2. Se atribuyen los puntos aún cubiertos a los primos **retenidos**. Se aplica la estimación de reparación a esta atribución disjunta.
3. En el modelo de recuento por primo se admiten los $D+1$ inicios enteros de un intervalo desplazado entre $0$ y $D$. La elección parabólica utiliza los $D$ inicios inferiores y da peso cero al último.

La constante $11/6$ es óptima para el modelo de recuento indicado en el §3. La optimalidad de esa constante para coberturas aritméticas se desconoce. Para razones grandes la mejora $\Delta>0{,}39$ ya incluye la resta de $1/6$ de la serie en el §4. La revisión ha hecho también un cálculo independiente para la cota elemental $rM(r)\ge1$. Las dos expresiones son asintóticas con los límites en el orden señalado en la propuesta.

Aquí se supone que hay una cobertura de la que partir. El resultado no produce por sí solo esa cobertura para un exponente positivo fijo en tamaños arbitrariamente grandes. No decide ninguna de las preguntas del #688.

## Contraste adicional del orquestador

Los dos ensayos numéricos opcionales del §8.5 de la revisión no terminaron con el programa original del revisor. Volví a calcular ambos en [contraste.py](contraste.py) y guardé la [salida](contraste.out). Para la parábola integré los trozos cuadráticos de $B_T$ a la derecha del cruce con $1+h$. Para los bloques sumé las longitudes de los escalones de $1-\lceil kf\rceil/k$. En ambos casos se retienen las franjas $1\le h\le450$ y se resuelve en $s$ por bisección. El error de truncar la integral queda acotado por $(1-s)^{451}/451$. El error de redondeo en coma flotante no se ha certificado.

| $t$ | $1/s$ con parábola | $1/s$ con bloques | $\log t+\log\log t+1-\Delta$ | $\log t+\log\log t+1$ |
|---:|---:|---:|---:|---:|
| 10 | 4,76173 | 5,13751 | 3,74510 | 4,13662 |
| 100 | 7,39036 | 7,82601 | 6,74083 | 7,13235 |
| 1000 | 9,95449 | 10,38354 | 9,44888 | 9,84040 |
| 10000 | 12,46081 | 12,88278 | 12,03915 | 12,43067 |

Para el cálculo más antiguo se suma a la última columna $\gamma\simeq0{,}57722$. Las diferencias con las expansiones siguen siendo apreciables incluso para $t=10^4$. Las desigualdades integrales son más útiles en tamaños concretos. Los ensayos se presentan como contraste de los desarrollos, cuya justificación está en el argumento analítico.
