# Ronda 18 · Fuentes para los pasos analíticos

**26 de diciembre de 2026.** El problema [688](https://www.erdosproblems.com/688) exige una función de residuos compartida por todos los puntos y todos los primos en la banda permitida. La siguiente lista permite distinguir los resultados externos de las extensiones que se están estudiando.

## Sumas de divisores

Joni Teräväinen, [*Quantitative Gowers uniformity in short intervals*](https://arxiv.org/abs/2610.03707v2). En la [prueba de B-140](../packets/franjadiv/informe.md) se indican los pasos empleados de las secciones 3 y 7. El [alcance tras la revisión](../packets/franjadiv/alcance.md) detalla en qué punto se necesita una conclusión intermedia de la demostración del lema 3.13 y un teorema de Leng. La acotación de la suma de divisores es importante al aplicar la inversión. La nueva [propuesta para clases desplazadas](../packets/medidafilas/informe.md) evita aplicar la inversión al peso sin acotar. Exige una revisión distinta.

## Alternativa cualitativa para B-139

El [informe B-145](../packets/concatenar/informe.md) identifica la función multiplicativa, el intervalo, el promedio sobre primos y las progresiones con multiplicador variable. Emplea estas versiones de los resultados.

| Fuente | Paso que se propone justificar |
|---|---|
| Frantzikinakis y Host, [teorema 1.1](https://arxiv.org/abs/1403.0945v2) | Descomposición de una función multiplicativa acotada para controlar la parte uniforme. |
| Tao y Ziegler, [teorema 1.23](https://arxiv.org/abs/1603.07815v4) | Comparar normas locales y globales mediante una desigualdad de tipo Bessel. |
| Tao y Teräväinen, [teorema 1.4](https://arxiv.org/abs/2107.02158v4) | Tratar el peso de los primos junto con el argumento de progresiones. |

Aun aceptando estas entradas, el ensamblaje con los cuantificadores de la franja sigue sujeto a revisión.

## Trabajos relacionados y diferencias de hipótesis

* [Freiberg, arXiv:2609.28253v1](https://arxiv.org/abs/2609.28253v1) estudia una criba con una clase por primo hasta un límite superior. En el #688 se excluyen todos los primos pequeños hasta $n^c$. Hace falta una transferencia que respete ese corte.
* [Hou, Liu y Zhao, arXiv:2609.07487v2](https://arxiv.org/abs/2609.07487v2) tratan traslaciones disjuntas de progresiones con diferencias prescritas. En el #688 se busca cubrir el intervalo. Las clases pueden cruzarse, y las intersecciones aritméticas de dos primos están impuestas por el teorema chino del resto.

Estas comparaciones delimitan las hipótesis. No acreditan prioridad de los argumentos del proyecto ni la inexistencia de otra solución.
