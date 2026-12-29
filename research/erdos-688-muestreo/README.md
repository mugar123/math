# Erdős 688 · Qué debe sobrevivir a una muestra de sumas

[Problema](../../erdos/688/docs/STATE.md) · [Diseño D1 y D2](../erdos-688-revision-estrategia/d/informe.md) · [Bibliografía y alcance](conjunto/fuentes.md) · [Incidencia 2](https://github.com/mugar123/math/issues/2)

**28–29 de diciembre de 2026. Sesión autónoma con cuatro participantes de IA.** No se ha reducido la cota $`\limsup\varepsilon_n\le 1/e`$. Dejamos el criterio D2 y pasamos a probar si las clases de distintas franjas son compatibles sobre el mismo intervalo. D11 sigue en pausa.

## Qué se ha aprendido

Dada una clase por primo $`n^c\lt p\le n`$, llamamos crítica a una sucesión de **coberturas** con $`c\to 1/e`$. Tendría $`o(n)`$ incidencias por encima de la primera en cada posición, sumadas en todo el intervalo. Una mejora estricta en el límite superior equivale a descartar esas sucesiones. No se presupone que existan.

Se consideran altos los primos mayores que $`n^{.369}`$ y bajos los disponibles hasta ese umbral. Una suma $`x+y+1`$ de dos índices entre $`0`$ y $`\lfloor(n+1)/2\rfloor-1`$ está libre si no la visita ningún alto. Las entradas que da una clase baja se descomponen en rectángulos con lados de paso igual a su primo. Se toman filas y columnas con reemplazo. Cada posición entera tiene el mismo precio en todas las celdas que la representan.

1. **El criterio dinámico exige más de lo previsto.** El promedio de (D2) pondera cada historia por el número de prolongaciones que conserva. [A, L1–L3](ley/informe.md) prueba que un solo rectángulo barato obliga a que casi todas las historias así ponderadas tengan muchas prolongaciones. [B, (9)](precio/informe.md) y [(10)–(15)](precio/ley.md) igualan los umbrales de información común, muestras con precio y muestras libres con pesos al ajustar las constantes. Ya (D2) con $`s=i+1`$ **en un solo índice final** implica una separación cuantitativa en información común por [la comparación conjunta](ley/revision_precio.md). La estimación necesaria para tablas auténticas sigue abierta.
2. **El caso crítico exigiría muchas muestras de una forma muy precisa.** En una cuadrícula de lado $`k=\lceil2000\log n\rceil`$ pedimos sumas libres y distintas como enteros y al menos $`k^2-k`$ residuos por cada primo alto. [D, M1–M3](conjunto/limpio.md) da una cota inferior de probabilidad tras cualquier borrado de hasta una millonésima de la masa libre. [B, P1–P5](precio/marginal.md) la refuerza a $`n^{-.73890k}`$ y además difunde la ley de todas las celdas con una misma distribución de muestras. El número $`.73890`$ mide coste de muestreo. [El ejemplo de B](precio/condicion.md) muestra que el control aritmético por primo puede perderse por completo tras un borrado aun conservando otros controles. Parte de su grado es artificial.
3. **Se pueden imponer marcas aritméticas en caminos y casi todas las etiquetas en ciclos.** En casi todas las cajas bajas, dejamos algunas celdas disponibles para visitas altas y exigimos libertad en las demás. Bajo la inclinación por los grados de las marcas, casi todas ellas tendrían multiplicidad creciente. [A, L4–L9](ley/diagonal.md) logra etiquetas cercanas a la ley producto de pesos proporcionales a $`1/q`$ en una diagonal. [B, apartado 4](precio/revision_ley.md) conserva conjuntamente un extremo por marca. [A, L10–L12](ley/ciclos.md) trata caminos y ciclos con $`n^{.370}\lt q\le n^{.375}`$. En cada ciclo se omite una etiqueta en la comparación. No se ha excluido que estas configuraciones existan.
4. **Un relleno por pocas clases no puede dar el ahorro buscado.** Sea $`D`$ el grado de las bajas, $`G`$ una suma ponderada no negativa de clases auxiliares y $`E`$ la media uniforme. Sin hipótesis de cobertura, [C, R1–R6](falsacion/pesos.md) y [extensión](falsacion/varios.md) prueban

```math
 E(1-D-G)_+\ge .8(1-EG)-o(1).
```

Se permite una clase por potencia prima hasta $`n^{.54}`$, o dos hasta $`n^{.38}`$. Esto descarta [la condición suficiente F1](falsacion/informe.md) allí donde se justificó su uso con esos soportes. [C, W1–W5](falsacion/fourier.md) deja una opción con pesos de Fourier y una condición de energía tras borrar frecuencias.

## Decisión y controles

La comparación de criterios aconseja buscar la contradicción en la clase completa por primo. El resultado de ciclos controla la lista al observar solo unas coordenadas. El problema exigiría relacionarla con las **dos** coordenadas de las visitas, además de mantener los mismos residuos en todas las cajas. El [siguiente ensayo C](../erdos-688-revision-estrategia/c/informe.md) recupera los errores compartidos al mismo tiempo en varios módulos.

- Pruebas escritas, sin Lean nuevo en este paquete. Revisiones internas de [C sobre D](falsacion/revision_limpio.md), [A sobre B](ley/revision_precio.md), [B sobre A](precio/revision_ley.md) y [D sobre las tres vías](conjunto/revision.md). Los prefijos de versión se refieren a SHA-256 del archivo. No hay revisión externa ni cota nueva del problema.
- [Control de constantes](conjunto/control.py). Cálculo exacto con racionales en Python, sin dependencias externas. El modo negativo cambia la holgura del ejemplo de borrado y debe detectar el fallo del recuento de bosques con estado 10. Ambas modalidades se ejecutaron también con optimización. Para repetir desde la raíz con Bash se puede usar

```bash
lock=$(git rev-parse --git-common-dir)/math-compute.lock
script=research/erdos-688-muestreo/conjunto/control.py
for mode in "" -O; do
  flock "$lock" nice -n 19 ionice -c3 python3 -B -I $mode "$script" || exit 1
  status=0
  flock "$lock" nice -n 19 ionice -c3 python3 -B -I $mode "$script" --self-test || status=$?
  test "$status" -eq 10 || exit 1
done
```
