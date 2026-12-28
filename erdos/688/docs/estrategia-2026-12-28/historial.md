# Qué ha cambiado en las 33 rondas

[Propuesta](README.md) · [Bibliografía](bibliografia.md) · [Rondas 1–11](rondas01-11.md) · [Rondas 12–22](rondas12-22.md) · [Rondas 23–33](rondas23-33.md)

**Conclusión del inventario.** La mejor cota general de primer orden del proyecto es $\limsup \varepsilon_n\le 1/e$. La mejor separación demostrada entre los dos modelos de cobertura obliga a distinguirlos en tamaños grandes, pero el tamaño de la separación que garantizamos tiende a cero. La investigación también produjo equivalencias útiles con la parte II y descartó mecanismos de prueba. Contar resultados intermedios como fracciones de una solución habría dado una impresión falsa de avance.

## Qué se revisó

El punto de partida reproducible es [la instantánea del #688](https://github.com/mugar123/math/tree/a70a4e7e489707ad315187ede2df22f498bc0350/erdos/688) de estado 178, prioridades 16 y catálogo 367. Enlaces locales remiten a la edición actual de cada nota. Para repetir las cifras hay que usar esa instantánea.

| Registro | Alcance del inventario |
|---|---|
| [Archivo histórico](../../research/historial/entregas.json) y [catálogo](../../docs/research/priority-state.json) | 186 y 236 fichas. Seis aparecen en ambos. Hay 416 identificadores distintos, de los que 376 son B. La numeración B salta el 51 y el 53. |
| [Registro de intentos](../../research/attempts.tsv) y relevos del catálogo | 183 intentos de la etapa anterior. En el catálogo hay 405 relevos de autores y revisores, con 402 entregas terminadas, dos interrupciones y una suspensión. |
| [Mapa](../../research/maps/688_map.tsv) | 350 entradas. 80 marcadas como Lean, 207 como revisadas, 58 sin comprobar, 4 vías retiradas y un control numérico. Incluye hipótesis y objetivos. Una implicación verificada puede depender de una premisa abierta. |
| [Paquetes](../../research/packets) y [dictámenes](../../research/reviews) | Los índices juntos remiten a los 293 informes de paquete y 215 de revisión llamados `informe.md` en sus carpetas inmediatas. Hay además notas, contrastes y pruebas de enunciados con otros nombres. |
| [Reproducción](inventario.py) | Se localizaron 1.850 rutas distintas de materiales citados. En las 1.612 con huella en las fichas o los relevos se volvió a calcular SHA-256 sin discrepancias. |

Estos conjuntos se solapan. Una ficha puede ser la revisión de otra y un informe puede aparecer en varios índices. La revisión se hizo por rondas y por líneas matemáticas, con lectura completa o focalizada según la dependencia. Se cotejaron los enunciados, los resultados y las objeciones decisivas. No se repitió desde cero la demostración de cada informe ni se volvió a ejecutar cada cálculo de la historia.

Tras fijar la instantánea, se archivaron los intercambios que aún estaban en las [hojas de los pares](../../research/pares/README.md), el [dictamen sobre B-377](../../research/packets/entropia_maximo/alcance.md) y el [informe de autor B-378](../../research/packets/encuentros_forzados/informe.md). B-378 sigue pendiente de revisión independiente. Se volvió a pasar el inventario sobre el cierre de estado 179, prioridades 16 y catálogo 368. Se mantuvieron los 416 identificadores y las cifras de B-255 a B-378. El registro pasó a 407 relevos, 404 completados. El mapa pasó a 351 entradas, 208 revisadas. En esta versión se localizaron 294 informes de paquete y 216 de revisión, con 1.855 rutas citadas en total. Las 1.616 huellas se verificaron sin discrepancias. El estado vigente de las pruebas se consulta en [STATE](../STATE.md). Las dos preguntas de Erdős permanecen abiertas.

## Qué progreso se puede usar

| Dirección | Lo que se conserva | Qué falta |
|---|---|---|
| Problema general | [Baseline](../../Baseline.lean) establece el techo $1/e$. La [ronda 15](../../RONDA_15.md) obtiene por escrito $\limsup(\varepsilon_n-1/e)\log n<0{,}0548988$. | El coeficiente del segundo término es positivo. Esta estimación por sí sola ni siquiera obliga a quedar por debajo de $1/e$ para cada $n$ grande. |
| Elección entera | [B-252](../../RONDA_28.md) verifica en Lean que, frente al óptimo fraccionario, se pierde más de $10^{-20}n^{1-3/e}$ en el exponente. [B-228](../../research/packets/brecha_entera/alcance.md) y [B-241](../../research/packets/curvatura/alcance.md) tienen mejores tasas por escrito. | Todas las garantías de separación actuales tienden a cero. La diferencia real podría ser mayor. |
| Parte II | [Ronda 16](../../RONDA_16.md) reduce la refutación a dejar $O(n/\log n)$ huecos a un corte positivo fijo en tamaños arbitrariamente grandes. [Ronda 17](../../RONDA_17.md) permite centrar una prueba afirmativa en potencias de dos o en una media. | Aún no hay una construcción a corte fijo ni una cota que excluya esas coberturas para todo corte positivo. |
| Construcciones | [Ronda 4](../../RONDA_04.md) estudia una construcción centrada a escala de Dickman. [Rondas 12–14](rondas12-22.md) excluyen regiones de parámetros para clases centradas. | Cambiar una constante fija en $\rho(u)=\kappa/\log n$ conserva el orden de $1/u$. La traslación que codifica clases libres por el resto chino no tiene por qué cumplir las condiciones de altura de los centros. |
| Condiciones suficientes | [Ronda 25](../../RONDA_25.md) compara el mínimo coste de un cruce y la pérdida total. [Rondas 30–33](rondas23-33.md) conectan esta última con uniones de progresiones, divisores fijos y tuplas admisibles. | Una prueba de que una premisa bastaría no la establece. Los últimos recuentos todavía admiten que la unión sea muy pequeña. |
| Casos finitos | Hay certificados exactos y testigos. Por ejemplo, en [B-326](../../research/packets/once_lean/alcance.md) Lean comprueba $\varepsilon_n=\log(11)/\log n$ para $1871\le n\le2502$. | Es un rango finito. No hay un argumento de propagación a tamaños arbitrariamente grandes. |

## Líneas que no conviene financiar con otra ronda del mismo cálculo

* **Parejas y patrones sin su multiplicidad.** En [B-255](../../RONDA_29.md) hay dos elecciones con las mismas 174.345 cuentas por parejas y distinto desperdicio. El [modelo de B-303](../../research/packets/arcos_cuadraticos/alcance.md) logra además ternas únicas con pérdida decreciente. No es una cobertura del intervalo de enteros. Es una objeción al método que solo retiene esos datos.
* **Un solo bloque diádico.** La [interfaz B-252](../../EdgeTrim.lean) tiene un máximo que tiende a cero para el ahorro, aun anulando las ternas. Esa limitación cuantitativa se explica en [ronda 28, §3](../../RONDA_28.md). Para una mejora fija hace falta recuperar masa en una franja de exponentes o enlazar muchos bloques.
* **Un operador con una propiedad imposible.** [B-278](../../research/packets/todos_denominadores/alcance.md) descarta la condición fuerte propuesta en B-270 en todo el rango buscado. Una nueva propuesta con esa condición ya nace obstruida.
* **Cuarta opción frente a la más barata.** La [lectura de B-204](../../research/reviews/entera_cuarta/informe.md) limita la cuarta clase más barata. Cada primo puede elegir la primera. La brecha entre las dos requiere información aritmética que las particiones del modelo no tienen.
* **Un resultado sobre otro problema tomado como premisa gratuita.** La [ronda 33](../../RONDA_33.md) necesita una cota que por ahora tampoco sabemos demostrar para las tuplas. La [bibliografía de criba](cribas.md) distingue entre 2 y 1,16125 en el coeficiente principal y explica por qué las mejoras del denominador no resuelven esa diferencia.
* **Un algoritmo para la última capa.** Aunque se optimizase ese paso por completo, haría falta justificar qué posiciones dejan las clases anteriores. Los resultados para una lista independiente o prescrita no justifican reemplazar por ella los huecos de una criba óptima.

## Qué ocurrió con la coordinación

Entre B-255 y B-378 las 124 preguntas, primeras pruebas y condiciones de refutación son distintas al comparar su texto. Sin embargo, 101 fichas repiten el mismo efecto esperado y 97 la misma regla de parada. Eso no prueba que se duplicara trabajo matemático. Sí permite terminar con una restricción local, conservar pendiente la misma desigualdad final y seguir abriendo fichas de esa familia. La [regla anterior](../../research/maps/688_stop.md) ya pedía detenerse tras dos rondas sin mover una premisa. Falló la aplicación de la regla a la **familia completa**, por encima del nombre de cada ensayo.

La comparación útil debe indicar qué cantidad se acota hoy, qué desigualdad nueva se exige, para qué asignaciones y qué ejemplo dejaría el intento sin capacidad de resolver esa desigualdad. Un descarte concluyente sirve para ahorrar trabajo. Se registra por separado de una mejora en el #688.

## Reproducción del inventario

Desde la raíz de un clon de `mugar123/math` con la revisión citada disponible en su historia, se puede extraer una copia de lectura en un directorio temporal. El programa solo lee los archivos de esa copia, comprueba los índices y muestra los recuentos. Se requiere Python 3.9 o posterior. El segundo comando de extracción busca la revisión que incorporó el informe al repositorio para reproducir también el cierre 179/16/368.

~~~sh
destino=$(mktemp -d)
git archive a70a4e7e489707ad315187ede2df22f498bc0350 erdos/688 | tar -xf - -C "$destino"
programa=erdos/688/docs/estrategia-2026-12-28/inventario.py
python3 "$programa" "$destino/erdos/688"

cierre=$(git log -1 --diff-filter=A --format=%H -- "$programa")
final=$(mktemp -d)
git archive "$cierre" erdos/688 | tar -xf - -C "$final"
python3 "$programa" "$final/erdos/688"
~~~
