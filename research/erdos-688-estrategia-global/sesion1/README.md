# Erdős 688 · Primer ensayo con pesos y posiciones

[Incidencia 2](https://github.com/mugar123/math/issues/2) · [Objetivo](../../../erdos/688/docs/STATE.md) · [Plan aprobado](../README.md) · [Coste R1 y objetivo R3](../d/relleno.md)

**28 de diciembre de 2026, sesión iniciada a las 20:35 UTC.** Cuatro participantes de IA, una sola pareja de franjas. La mejor cota general del proyecto sigue en $`1/e`$. Ninguna de las dos preguntas de Erdős ha quedado resuelta.

## Qué ha cambiado

El ensayo inicial mantenía peso uno en cada posición cubierta por las clases grandes y permitía añadir peso en los huecos. El cambio útil consiste en **poder conservar solo parte del peso inicial**. Hay una forma de realizarlo seleccionando primos enteros, con todas las posiciones de cada progresión. Para obtener una mejora de la cota basta una ganancia fija sobre la subfamilia elegida. No se ha demostrado que siempre exista.

| Pregunta | Respuesta y límite |
|---|---|
| ¿Basta la separación de frecuencias del grado contando todas las visitas? | [C1–C9](c/informe.md) construyen conjuntos artificiales que superan varios controles simultáneos y aun así rebasan el umbral del coste original en más de $`.0005`$. Carecen del paso de cada progresión. |
| ¿Podría ser la misma máscara que la de una familia real? | [A8](a/informe.md) prueba que, para las fases típicas de ese modelo, haría falta cambiar al menos $`.05829327-o(1)`$ de las posiciones. Es una distancia entre máscaras. |
| ¿El cambio de peso hace algo medible? | [D6–D10](d/informe.md) permiten seleccionar subfamilias auténticas. En el modelo artificial se calcula además el óptimo nuevo por dos certificados coincidentes. Su ganancia es $`.0000115252024\ldots+o(1)`$. Esta cifra solo vale para ese modelo. |
| ¿Qué queda por demostrar? | [B](b/informe.md) construye un producto positivo y exhibe un caso auténtico que invalida el control sin recorte. [D11](d/fases.md) evita ese fallo usando fases de módulo uno. Falta comparar sus medias y sus frecuencias pequeñas en el intervalo real con las del espacio de residuos independientes. |

## Decisión de los cuatro

Mantener solo un ensayo determinista de [D11](d/fases.md) en máscaras auténticas que no pasen ya el test de peso inicial. La restricción [D7](d/informe.md) aporta una condición necesaria en el régimen crítico. Para cada primo alto la **misma** clase debe generar toda su contribución. Las estimaciones [A5–A7](a/informe.md) obligan a una complejidad mínima en una masa fija de esas progresiones.

- A y B proponen atacar la diferencia entre las fases observadas y las independientes. C exige aprovechar el paso aritmético o el certificado flexible. D coincide en probar el transporte solo con esas restricciones.
- [D12](d/traslados.md) da una ganancia para perfiles trasladados al azar incluso si se elige a posteriori qué parte del espectro comparar. El [control D13](d/contraste.md) muestra que en ese régimen ya bastaba el peso inicial sobre los primos seleccionados. Mejorar la probabilidad por sí sola no acercaría el caso adversario.
- El próximo objetivo verificable sería acotar la contribución cruzada de los caracteres compuestos en D11 para el perfil que produce la propia unión. Se conoce la [suma de los cuadrados individuales](a/revision_b.md). Falta controlar su suma con las fases reales. Cerrar el intento si solo se avanza al introducir traslaciones independientes o al suponer pequeña la misma proyección que se trata de controlar.

## Verificación y alcance

Punto de control de las 21:03 UTC, sobre `2be2849`. Se mantienen el [inventario de fuentes y sus limitaciones](../verificacion.md) y la consulta de dependencias de Lean registrada en la incidencia. No se afirma prioridad.

- Revisiones internas de agentes de IA de [C sobre A](c/revision_a.md), [A sobre B](a/revision_b.md), [B sobre C](b/revision_c.md) y [B sobre D](b/revision_d.md). D contrastó las pruebas de B y C. B leyó también el contraste D13. Las extensiones de las revisiones son notas de trabajo. Se normalizaron saltos de línea y dos expresiones de presentación en B.
- [FreeFill.lean](d/FreeFill.lean), SHA-256 `cd30ef1a2124e2d715ff221d8060f7270e6b4a99ae01aba24a61c7c1c8c149b4`. Con Lean 4.36.0 y Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, compilación, repetición en el núcleo y auditoría transitiva correctas para `point`, `filled_loss`, `dual_point` y `dual_fill`. Solo aparecen `propext`, `Classical.choice` y `Quot.sound`. Se comprueba la contabilidad finita y la comparación débil de los certificados. La selección probabilística, el minimax, Fourier y los límites se argumentan por escrito.
- Los cuatro controles finitos pasaron en modo normal y optimizado. Cada perturbación deliberada produjo código 10 en los dos modos. Pasaron 55 pruebas comunes, las 14 de selección, la comprobación de la tabla y el control completo de `erdos/688`. Sin CI de publicación.

Desde la raíz con [el entorno de 688](../../../docs/setup.md) preparado, reproducir en serie con Bash.

```bash
dir=research/erdos-688-estrategia-global/sesion1
lock=$(git rev-parse --git-common-dir)/math-compute.lock
for script in a/control.py b/control.py c/control.py d/comprobar.py; do
  for mode in "" -O; do
    flock "$lock" nice -n 19 ionice -c3 python3 -B -I $mode "$dir/$script" || exit 1
    status=0
    flock "$lock" nice -n 19 ionice -c3 python3 -B -I $mode "$dir/$script" --self-test || status=$?
    test "$status" -eq 10 || exit 1
  done
done
flock "$lock" nice -n 19 ionice -c3 python3 -B "$dir/d/verify_fill.py" --project erdos/688
```
