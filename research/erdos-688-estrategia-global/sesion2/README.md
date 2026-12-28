# Erdős 688 · Segundo ensayo, las fases deterministas de D11

[Incidencia 2](https://github.com/mugar123/math/issues/2) · [Objetivo del problema](../../../erdos/688/docs/STATE.md) · [D11 y su demostración condicional](../sesion1/d/fases.md) · [Sesión anterior](../sesion1/README.md)

**28 de diciembre de 2026, inicio a las 21:09 UTC.** Cuatro participantes de IA en paralelo. Se demuestra el transporte para una clase estructurada de progresiones. **El caso uniforme queda abierto y la cota continúa en $`1/e`$.** No encontramos un contraejemplo auténtico.

## La pregunta precisa

Hay una clase completa por primo alto $`n^{.50}\lt q\le n^{.60}`$. Sean $`D`$ el número de visitas, $`U=1_{\{D\gt0\}}`$ y $`w=E(D-U)\to0`$, con media sobre los enteros de 1 a $`n`$. Para cada primo bajo $`n^{.368}\lt p\le n^{.39}`$ se mide cuánto se aparta de la media la ocupación de cada residuo. Estas desviaciones $`f_p`$ determinan todas las fases de D11. Se pide que la media y las proyecciones de sus productos, evaluadas en el intervalo, se aproximen a las del espacio de residuos independientes con la tolerancia fija del criterio.

La implicación D11 ya estaba demostrada. La tarea de esta sesión es probar su hipótesis para los residuos que las progresiones imponen, sin reemplazarlos por traslaciones aleatorias.

## Resultados

1. **Un caso auténtico resuelto.** [C10](c/informe.md) prueba la comparación, uniformemente en ventanas compactas, cuando salvo masa recíproca tendente a cero los residuos altos $`z_q`$ cumplen $`q\mid F_n(z_q)`$ para un solo polinomio entero no nulo. Se exige $`w(1+\deg F_n+\log_n \max_i |[X^i]F_n|)\to0`$. El polinomio puede depender de los datos. Esto cubre, por ejemplo, un número fijo de centros enteros de altura polinómica. Interpolar todas las clases con un polinomio de grado arbitrario no garantiza la condición.
2. **Dos formas de medir lo que falta.** [A13](a/informe.md) interpola los factores y [B7](b/informe.md) integra una ecuación diferencial. Ambas expresan el error mediante una correlación con el exceso de la propia familia. La [revisión de A, AB4](a/revision_b.md) localiza una parte necesaria de la energía en un subespacio de dimensión $`O(n^{.56})`$. El subespacio depende de los perfiles que debe controlar.
3. **Una exigencia simultánea con signo.** [D14–D19](d/informe.md) muestran que, si fallara el test, la misma familia de primos de masa recíproca fija presentaría una desviación del mismo signo para todo un intervalo de parámetros. Para cada borrado de hasta $`n^{.80+\varepsilon}`$ frecuencias físicas, con $`\varepsilon\gt0`$ fijo suficientemente pequeño, el sesgo persiste salvo una masa de primos que tiende a cero. [B12](b/revision_d.md) muestra con una onda auxiliar por qué el tamaño de la transformada no permite concluir por sí solo.
4. **Dónde tendría que ocurrir.** [D20–D21](d/soporte.md) fuerzan un conjunto común de al menos $`c n^{.505+\varepsilon/2}`$ posiciones con el signo y amplitud requeridos. Cada una de las progresiones conservadas debe visitar muchas de esas posiciones. [D22](d/estructura.md) impone sobre la misma familia una cota para la masa que puede ajustarse a cualquier polinomio de coste dado. Estos requisitos siguen siendo compatibles con un exceso que decrezca despacio.

## Dictamen

Los cuatro recomiendan detener los recuentos de frecuencias y las sucesivas eliminaciones de componentes. La prueba de B12 permite espectros muy repartidos. El hecho de que la energía se concentre en un subespacio de menor dimensión tampoco basta cuando su orientación depende de los datos.

**Recomendación de D.** Pausar esta vía salvo que aparezca una estimación del signo para la onda concreta producida por el producto común. El objetivo mínimo sería excluir (D20) usando esa dependencia, o demostrar la cota para el proyector de (AB4) sin suponer de entrada pequeña la energía del perfil. El grupo no ha obtenido tal estimación. Los casos estructurados y las condiciones necesarias se conservan como resultados parciales de investigación.

## Comprobaciones y alcance

Punto de control de las 21:36 UTC, sobre `6dd0130`. Se mantienen los [originales, fuentes y limitaciones de consulta](../verificacion.md) y el historial de dependencias de Lean de la incidencia. No hay reclamación de prioridad.

- Revisiones internas de agentes de IA de [C sobre A](c/revision_a.md), [A sobre B](a/revision_b.md), [B sobre C](b/revision_c.md) y [B sobre D](b/revision_d.md). B comprobó también las deducciones de D20 y D21 y la estimación de AB3 y AB4. D revisó B7 y su propagador, la normalización de las proyecciones y la condición de coste de C10. D22 queda como extensión escrita de D sin una segunda revisión externa. Se normalizaron saltos de línea en los ficheros de B y sus huellas en la revisión.
- [PhaseRows.lean](d/PhaseRows.lean), SHA-256 `ebf169b3322d14adf4f30eccb177fce6b3d050821c33e270b7da607e94d8cd4d`. Lean 4.36.0 y Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, con la configuración de 688. Pasaron la compilación, la repetición en el núcleo y la comprobación de axiomas de `sine_lower`, `owner_point`, `row_remainder`, `global_remainder` y `phase_row_bias`. Solo aparecen `propext`, `Classical.choice` y `Quot.sound`.
- El último teorema comprueba el sesgo real de D16 en una fila con los presupuestos indicados. Se usan las medias de la progresión y del intervalo y la fracción $`r=1/D`$ en la progresión. El parámetro de D16 garantiza las cotas de los términos de error. La elección de la familia, las identidades de Fourier, la condición polinómica, los límites y la hipótesis general de D11 quedan fuera de Lean.
- Los controles de [A](a/control.py), [B](b/control.py), [C](c/control.py) y [D](d/control.py) pasaron con y sin optimización. Las perturbaciones deliberadas produjeron código 10 en los dos modos. Son comprobaciones finitas. Se verificaron también las 55 pruebas comunes, las 14 de selección, la tabla de resultados y el control completo de `erdos/688`. Sin CI de publicación.

Reproducción en Bash desde la raíz con [el entorno de 688](../../../docs/setup.md) preparado. Para la ejecución se utilizó una copia con la misma versión y configuración del proyecto.

```bash
dir=research/erdos-688-estrategia-global/sesion2
lock=$(git rev-parse --git-common-dir)/math-compute.lock
for script in a/control.py b/control.py c/control.py d/control.py; do
  for mode in "" -O; do
    flock "$lock" nice -n 19 ionice -c3 python3 -B -I $mode "$dir/$script" || exit 1
    status=0
    flock "$lock" nice -n 19 ionice -c3 python3 -B -I $mode "$dir/$script" --self-test || status=$?
    test "$status" -eq 10 || exit 1
  done
done
flock "$lock" nice -n 19 ionice -c3 python3 -B "$dir/d/verify_rows.py" --project erdos/688
```
