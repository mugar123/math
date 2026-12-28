# B-382 · Cuarta sesión sobre el paso de las progresiones

**28 de diciembre, 15:03:08 a 15:33:08 UTC.** El usuario ha pedido estudiar la desigualdad [(D4)–(D5)](../packets/compatibilidad_listas/d/informe.md) con los pasos enteros de las visitas. Base 1dc9ec56ac47cdbf8aa9a9fbadc291ca94cd0088, estado 179, prioridad 16 y catálogo inicial 374. La petición abre esta vía tras la tercera sesión. No vuelve a abrir la búsqueda basada solo en la talla de las listas.

Se busca una cota positiva uniforme para $\mathcal D_n(P)$ en las potencias de cinco suficientemente grandes. El [argumento cuantitativo](compatibilidad_listas.md) explica su efecto en $1/e$. Cada par identificará dónde utiliza que la secuencia de visitas de las clases de $p,r$ es una progresión con paso $pr$. Hay que contrastar cada argumento con el [modelo de particiones](../packets/compatibilidad_listas/d/modelo.md) y controlar los términos de error a escala $n/\log n$.

| Participante | Trabajo simultáneo | Revisión |
|---|---|---|
| A · Lectura de tuplas | Diferencias entre visitas, ciclos y familias de pasos | D revisa A |
| B · Entropía del máximo | Dispersión y marcas sobre las trayectorias | C revisa B |
| C · Desviación negativa | Coincidencias forzadas por traslaciones y transformaciones | B revisa C |
| D · Escala y Lean | Concentración dentro de una clase de $r$ y recuentos aritméticos | A revisa D |

Los cuatro intercambian directamente cálculos y objeciones. Después de la puesta en común contrastaremos las pruebas por pares y reproduciremos los controles. D integra los resultados. El manuscrito queda reservado para la resolución completa. La sesión termina con un balance y una recomendación.

## Cierre

El [informe conjunto](../packets/paso_exacto/informe.md) recoge los cuatro dictámenes. A mantiene todos los recorridos en dos relajaciones condicionales de las marcas. B cuantifica la pérdida de imponer integridad a una media modular. C separa el paso fijo del que depende del sitio. D deduce una condición sobre tres visitas y comprueba tres lemas auxiliares en Lean. C cotejó además la deducción para $E_{C,K}$ de la síntesis, usando la ley del primo $p$ tras fijar $(x,r)$ y que los $kp$ son distintos módulo $q$.

Se cierra la sesión sin demostrar la cota positiva de (D4). Se conserva una sola pregunta sobre el número de sitios que permiten muchos pasos con el mismo $r$. No se abre otra sesión ni se modifica el manuscrito.
