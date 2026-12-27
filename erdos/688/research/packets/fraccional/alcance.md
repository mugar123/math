# B-107 · Límite inferior de la cobertura fraccionaria

La [construcción](informe.md) ha pasado [lectura independiente entre familias](../../reviews/plancontinuo/informe.md). El revisor reprodujo el recibo, contrastó el cálculo de las densidades por otro procedimiento y ensayó [cambios directos de la tabla](../../reviews/plancontinuo/mutaciones.out). Los ensayos de posiciones de borde del programa original son ilustrativos. La uniformidad se demuestra en la prueba escrita. Se usan el teorema de los números primos con su resto habitual y la suma parcial. La duración que consta en Orca para la lectura es 296 segundos.

* La cifra $0{,}14303$ es la cota inferior de [la ronda 5](../../../concentracion/ronda5/capacidad_geometrica.md). La cifra $0{,}149$ fue el [objetivo de búsqueda](../../briefs/B-107.md). Este último número no se usa como premisa ni se ha probado que se alcance.
* La conclusión para un peso de posición arbitrario es asintótica. Si $e\xi_n$ queda por debajo de $0{,}148821703710$ con margen fijo, **para todo $n$ suficientemente grande** existe un reparto fraccionario que cubre todas las posiciones al corte $1/e+\xi_n/\log n$. Para $\xi_n$ muy negativo basta tomar el convenio de monotonía y usar un corte fijo en la escala $\xi$. Ningún certificado lineal consistente en pagar una vez por cada posición y comparar con las sumas máximas por clase puede excluir la cobertura en ese régimen.
* El valor del margen es un resultado sobre distribuciones de clases. Una realización simultánea con una única clase por primo es otra exigencia. El [ejemplo de 81 posiciones](../../../UpperGap.lean) proporciona una separación concreta en la mitad superior.

El paquete incluye la tabla comprimida y no necesita recompilar el optimizador para comprobarla. Los [resultados del contraste](../../reviews/plancontinuo/recomprobar.out) informan de una densidad mínima por encima del certificado y ninguna violación de la propiedad de prefijo.

