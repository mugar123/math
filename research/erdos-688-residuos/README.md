# Erdős 688 · Repartir el peso en las clases pequeñas no elimina la brecha

[Incidencia 2](https://github.com/mugar123/math/issues/2) · [Estado y objetivos originales](../../erdos/688/docs/STATE.md) · [Fuentes y búsqueda acotada](../erdos-688-muestreo/conjunto/fuentes.md) · [Punto de partida](../erdos-688-revision-estrategia/c/informe.md)

**29 de diciembre de 2026, 00:55 UTC.** Investigación en la rama `research`. Para cubrir $`[1,n]`$ se dispone de una clase por primo $`n^c\lt p\le n`$. Llamamos $`E`$ al supremo de los cortes factibles en el problema original y $`F`$ al de la relajación que permite repartir una unidad por primo entre todas sus clases y exige carga total al menos uno en cada sitio. Para $`v`$ fijo llamamos $`E_v`$ al supremo si el reparto solo se permite hasta $`n^v`$. Se tiene $`E\le E_v\le F`$.

## Qué añade esta sesión

En las [estimaciones previas de la brecha entera](../../erdos/688/research/packets/brecha_entera/informe.md) se probó una separación entre $`F`$ y $`E`$. Obtenemos la **misma constante inferior asintótica** permitiendo un reparto completamente libre en todos los primos hasta $`n^{1/\sqrt e}`$. Sean

```math
 \alpha=1/e,\qquad
 \sigma=\frac{n^{-(3\alpha-1)/2}}{\sqrt{\log n}} .
```

| Resultado escrito | Alcance | Revisión |
|---|---|---|
| [Transferencia asintótica de D](conjunto/mixto.md) | $`\liminf (F-E_{1/\sqrt e})/\sigma\gt .09520`$. También hay una estimación del déficit por debajo de $`F`$ y una variante de masa limitada. | [B](coste/revision.md) |
| [Versión efectiva de B](coste/mixto.md) | $`F-E_{1/2}\gt.000022\sigma`$ para todo $`\log n\ge1000`$. Si $`c\ge F-.000016\sigma`$ el déficit supera $`.000016n\sigma`$. | [A](recurrencia/revision_mixto.md) |
| [Distancias a los enteros, B](coste/reticula.md) | Se puede admitir masa recíproca mayor que medio con restricciones sobre los pesos. Los repartos por mitades son el obstáculo de esta prueba. | [A](recurrencia/revision_reticula.md) |
| [Redondeo de D](conjunto/rigidez.md) | Cota del peso de los coeficientes pequeños por la distancia a cualquier máscara binaria. En la aplicación a los sitios libres de una familia alta se admiten borrados y pesos sin cota individual. | [A](recurrencia/revision_rigidez.md) y seis declaraciones finitas en Lean |

**Qué falta para el problema.** Por [B-213](../../erdos/688/research/packets/capacidad_fina/alcance.md), $`F-\alpha\sim \alpha C/\log n`$ con $`C\gt .14882`$. Esto domina $`\sigma`$. Aun en el modelo entero, la brecha probada es demasiado pequeña para deducir $`E\lt1/e`$ para todo tamaño grande. Para mejorar el límite superior hace falta un margen fijo a lo largo de toda la sucesión. No se reclama una solución de ninguna de las dos preguntas de Erdős ni prioridad bibliográfica.

La prueba usa dos promedios de los precios del corte fraccionario. El largo sirve para localizar coeficientes próximos a uno. El corto mide la pérdida de cobertura sin pagar como error el coste de redondear toda la tabla. El paso (M6) recupera la contribución de los primos hasta la raíz sobre los sitios donde coinciden muchas clases. La cota de determinantes de B-228 se aplica a una franja **entera y completa**.

## Qué ocurre con las congruencias y los primos grandes

* **A** demuestra que una [reserva de clases auténticas](recurrencia/informe.md) permite anular simultáneamente hasta $`\lceil n^{.738}\rceil`$ preguntas lineales de módulo pequeño, aun con elección adaptativa en el sentido indicado allí. Las preguntas pueden depender del núcleo previo. La reserva se completa después de las respuestas. [Revisión de B](coste/revision.md).
* **B** reduce el [mejor ajuste de paridad con presupuesto pequeño](coste/informe.md) a una suma de máximos calculables por separado a partir de la máscara alta. **C** elimina [signos bajo restricción de soporte](espectro/signos.md) e identifica el [coste de la proyección real](espectro/proyeccion.md). [Revisión de D](conjunto/revision.md). No se ha separado de cero el error que queda.
* **A** obtiene una [elección de la cola que protege los sitios deseados](recurrencia/cola.md), [revisada por C](espectro/revision_a.md). **C** [refuerza la conservación de las clases antiguas](espectro/conservar.md), [revisión de B](coste/revision_c.md). Partiendo de una cobertura crítica se pueden evitar los contactos de los primos mayores que $`n/2`$ con las clases bajas en los sitios libres del núcleo. El descenso del corte puede ser $`n^{-.15}/\log n`$. El resultado parte de una cobertura completa hipotética.

## Comprobaciones y alcance de Lean

[SoftRows.lean](conjunto/SoftRows.lean) importa [WeightedRows](../../erdos/688/WeightedRows.lean). La verificación comprende `point_defect`, `outside_charge`, `small_point`, `sparse_charge_bound`, `mixture_rounding` y `forced_waste`. El teorema de suma finita recibe las estimaciones de una y dos clases como hipótesis. No se han formalizado aquí su deducción por restos chinos, las estimaciones de primos, la transferencia asintótica ni la demostración completa de la brecha.

La planificación y la búsqueda de dependencias constan en la [incidencia](https://github.com/mugar123/math/issues/2). Con el proyecto de 688 preparado, ejecutar desde la raíz y bajo el turno de cálculo del repositorio

```bash
(cd erdos/688 && lake build WeightedRows)
python3 -B -I research/erdos-688-residuos/conjunto/verificar.py --project erdos/688
```

En esta sesión se usó `--project /workspace/Erdos688` con las mismas fuentes necesarias y manifiesto, Lean 4.36.0 y Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Se comprobó la compilación con avisos como errores, la reproducción con `leanchecker` y los axiomas, incluidos los resultados dependientes. Aparecieron solamente `propext`, `Classical.choice` y `Quot.sound`. SHA-256 de SoftRows `1afeddd9848e603e92e79b34759f5c2cde9c764113f49900c54530b6a28e7904` y de WeightedRows `ee3b12b6f740c1b9383475ec24e80abe638caee5c76c8af3b5bf8aa2771a5c80`.

Tras las lecturas de las dos notas mixtas se corrigió una referencia tipográfica en el apartado 2 de D y se desplazaron separadores de filas en las fórmulas de B. Las huellas de revisión empiezan por `470c6790` y `93847764` respectivamente. Las de los textos maquetados empiezan por `346775ee` y `296a53d4`.

**Próxima decisión.** Exigir una mejora en el orden de magnitud para la tabla entera. Se estudiarán la cota determinantal de las marcas, las filas de módulo alto como problema de Kakeya aritmética y la contribución de los primos superiores a la raíz. El frente de la granularidad comprueba qué uso real se hace de la restricción de una clase. D11 permanece en pausa.
