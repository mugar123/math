# B-383 · Quinta sesión sobre pasos con un mismo primo de la banda alta

**28 de diciembre de 2026, 15:37:33 a 16:07:33 UTC.** Base 2b01329c7f35657ca8dfefb637ff585ea6e7baf6, versiones iniciales 179/16/376. La petición del usuario abre el ensayo simultáneo que quedó pendiente en [B-382](../packets/paso_exacto/informe.md).

**Objetivo.** Para $\mathcal D_n(P)$ de [B-381 D, §4](../packets/compatibilidad_listas/d/informe.md) se quiere excluir una sucesión de valores tendentes a cero. En tal sucesión, para todo $C,K$ fijos positivos hay $\gg n^{.893}(\log n)^5$ sitios de grado al menos $K$ con algún $r$ que funciona para al menos la mitad de los primos $p$ incidentes. Se puede escoger el $r$ entre las clases que aciertan en el sitio. El test exige muchos saltos útiles para cada $p$. El mismo módulo $q$ aporta a lo sumo una unidad de peso al conjunto de los saltos de todos esos primos.

| Participante | Enfoque simultáneo | Contraste |
|---|---|---|
| A · Lectura de tuplas | Intersecciones entre los recorridos de varios centros y ciclos de incidencias | D revisa A |
| B · Entropía del máximo | Dispersión y estimaciones en promedio conservando el paso escogido | C revisa B |
| C · Desviación negativa | Uso de distintos primos de las listas en los pasos que salen de un mismo centro | B revisa C |
| D · Escala y Lean | Repetición de los saltos dentro de una misma clase de $r$, grados y masa de visitas | A revisa D |

Los pares intercambian pruebas y objeciones directamente. Se rechaza una cota que requiera fijar $r$ antes de conocer el centro sin compensar el coste de elegirlo. Los controles deben distinguir una coincidencia excepcional de una fracción positiva de visitas. El último cuarto se reserva para revisión y reproducción. Cerramos con una recomendación, sin modificar el manuscrito.

## Cierre

El [informe de la sesión](../packets/simultaneidad_r/informe.md) enlaza los cinco dictámenes. A y D obtuvieron los ciclos de hasta dieciséis sitios, A y C enlazaron la recuperación del origen con los destinos muestreados, y B y D cuantificaron por dos métodos el coste de sustituir el primo incidente. Los controles aritméticos y las revisiones no han demostrado la cota positiva de (D4). Queda identificada la pregunta sobre la reutilización entre centros.
