# Revisión y reproducción del cambio de estrategia

[Decisión](README.md) · [Objetivo principal R3](d/relleno.md) · [Registro de coordinación](https://github.com/mugar123/math/issues/2)

**28 de diciembre de 2026, 20:19 UTC.** Documento de investigación v1. Se partió de `main` en `d5b9ddf` y `research` en `fb01235`. Las reglas de las dos ramas coinciden. El catálogo, los archivos, la PR de infraestructura cerrada y la única incidencia de investigación abierta corresponden al mismo proyecto en curso. El objetivo está sin resolver y se mantiene el manuscrito anterior sin cambios. No se propone publicar un resultado de catálogo.

## Alcance y fuentes

Para cada primo $`n^c\lt p\le n`$ se elige una clase módulo $`p`$. El supremo de los $`c\gt0`$ que permiten cubrir todos los sitios de $`[1,n]`$ es $`\varepsilon_n`$, con valor cero si no hay ninguno. Se pregunta por el orden de magnitud y por la convergencia a cero. Reducir el límite superior por debajo de $`1/e`$ sería una mejora parcial.

- Se conserva el [inventario de fuentes del 28 de diciembre](../../erdos/688/docs/estrategia-2026-12-28/bibliografia.md) y su [contraste antes del ensayo anterior](../../erdos/688/docs/propuesta-dos-franjas/revision.md). Incluyen los originales de [1979, p. 79](https://users.renyi.hu/~p_erdos/1979-23.pdf#page=9) y [1980, p. 106](https://users.renyi.hu/~p_erdos/1980-03.pdf#page=18), la [formulación moderna](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/688.lean) y las limitaciones de acceso de la consulta. No se encontró una resolución en esos materiales. Esta propuesta no reclama una búsqueda exhaustiva ni prioridad.
- La motivación para distinguir los recuentos de las posiciones procede de [Martini, revisión 09069ea](https://github.com/rolottr/erdos-688-covering-records/tree/09069eacd6675b970ae32a93d0a8e21119f21a6b). Se reutiliza el [cotejo de registros](../erdos-688-dos-franjas/retornos/contraste/README.md). El perfil asintótico y la constante de C16 son del trabajo posterior del proyecto.
- Se usa la gran criba en la forma de [Green y Harper, proposición 3.1](https://arxiv.org/pdf/1311.6176v1#page=8) y, para los discos de coeficientes y cajas de pesos, [Sion, teorema 3.4](https://doi.org/10.2140/pjm.1958.8.171). [C](c/revision_relleno.md) da también la estimación suficiente del Gram por sumas geométricas. Todos los intercambios de máximos con mínimos se hacen en dimensión finita y con funciones afines en cada variable.
- La comparación interna abarca el [balance de las rondas anteriores](../../erdos/688/docs/estrategia-2026-12-28/historial.md), [los siete ensayos](../../erdos/688/docs/propuesta-dos-franjas/revision.md), [las dos franjas](../erdos-688-dos-franjas/README.md) y [los retornos](../erdos-688-dos-franjas/retornos/README.md). Las búsquedas específicas sobre restricción, integrabilidad, máscaras, pérdidas y relleno apuntan, entre otros, a [B-188](../../erdos/688/research/packets/restriccion/informe.md), [B-253](../../erdos/688/research/packets/copias_filas/alcance.md), [B-259](../../erdos/688/research/packets/espectro_farey/alcance.md) y [B-278](../../erdos/688/research/packets/todos_denominadores/alcance.md). La propuesta usa la unión producida por progresiones auténticas, un peso adicional acotado y una penalización espectral simultánea. No requiere una cota universal de operador sobre señales arbitrarias.

## Lecturas cruzadas

| Trabajo | Contraste | Decisión |
|---|---|---|
| [A, separación espectral y piloto convexo](a/informe.md) | [C, controles y límite del método](c/revision_a.md) | Aprovechar la separación para el grado y la eliminación de los picos. |
| [B, programa lineal y bandas lejanas](b/informe.md) | [A, relación con los centros y falsación](a/revision_b.md) | Conservar el adversario de centro común y la mezcla. Aplicar primero el método donde los productos de módulos sean menores que $`n`$. |
| [C, amplitudes y papel de las fases](c/revision_a.md) | [B, concentración independiente y mezcla de A](b/revision_c.md) | Una distribución aleatoria favorable no controla el máximo adversario. |
| [D, criterio con truncamiento](d/criterio.md) | [C, descuento común y versión conjunta](c/revision_d.md) | Correcto como condición suficiente. Se puede reducir el conjunto de pesos que se deben considerar. |
| [D, relleno, dual y algoritmo](d/relleno.md) | [C, regla explícita, ejemplo y precisión](c/revision_relleno.md) | Propuesta preferida. D comprobó CR1 y CR2, incluido el caso de que el primo divida el denominador compuesto. |

La verificación de CR2 usa que las fases de productos de dos o más primos forman caracteres distintos en el sorteo. Para cada denominador compuesto $`m`$ y primo de prueba $`p`$, la diferencia de fracciones de denominadores reducidos $`m,p`$ nunca es entera. Al completar las rejillas sin el cero, el módulo es $`r=\mathop{\mathrm{mcm}}(m,p)`$ y la multiplicidad $`mp/r`$. La suma geométrica da $`O(r/n)`$ por rejilla completa. El producto de Euler restante es acotado porque $`\sum_{p\in P}p/(p-1)^2=O(1)`$. Así se justifica el error cuadrático despreciable. El signo del peso en CR1 es el del mínimo de $`h^2+2h(f+bL)`$ en el intervalo permitido. La contribución del grado dos de la máscara artificial da una **cota inferior para la ganancia** de $`be^{-a}a^2/4+o(1)`$. La máscara artificial de CR2 y la tabla abstracta del perfil C16 son dos controles diferentes.

## Controles reproducibles

Desde la raíz del proyecto con [el entorno de 688](../../docs/setup.md) preparado y los módulos de Mathlib importados por [JointClip.lean](d/JointClip.lean) disponibles, ejecutar en serie

```bash
dir=research/erdos-688-estrategia-global/d
lock=$(git rev-parse --git-common-dir)/math-compute.lock
flock "$lock" nice -n 19 ionice -c3 python3 -B "$dir/comprobar.py"
flock "$lock" nice -n 19 ionice -c3 python3 -OB "$dir/comprobar.py"
flock "$lock" nice -n 19 ionice -c3 python3 -B "$dir/verify_joint.py" --project erdos/688
```

- [Aritmética racional](d/comprobar.py). Intervalos para los logaritmos por la serie de la tangente hiperbólica inversa con resto geométrico. La comparación exponencial se comprueba por monotonía tomando logaritmos. Se prueban las dos cifras de transferencia, el presupuesto para clases independientes, los márgenes de la mezcla y la ganancia de CR2. Pasaron los dos modos. Son verificaciones de constantes y no una prueba de uniformidad.
- [Lean](d/verify_joint.py). Se reutiliza el [verificador existente](../erdos-688-dos-franjas/d/verify_lean.py) y [GateAudit](../../erdos/688/tools/verification/lean/GateAudit.lean) con Lean 4.36.0 y Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. La ejecución local empleó una copia preparada con los mismos tres archivos de versión y configuración. El módulo `JointClip.lean`, SHA-256 `17ff37dcca95494b0b91b4ce24a93057e76a5a57fa71e42d9f87aa163e5e23e4`, pasó compilación con avisos como errores, repetición del núcleo y auditoría transitiva de los cuatro teoremas. Solo se usaron `propext`, `Classical.choice` y `Quot.sound`.
- `point` y `joint_clipped_loss` corresponden a D3 y a su suma con cotas para las dos entradas de D4. `filled_point` y `filled_loss` prueban la desigualdad para una o varias franjas con peso total uno donde hay alguna clase alta y a lo sumo uno en el resto. Se toma como $`m`$ el máximo de los grados bajos y como $`N`$ el número total de incidencias del sitio. El enlace de estas variables con los enteros, el análisis de Fourier y los límites se justifican por escrito. R3 y el presupuesto conjunto están abiertos.
- Las revisiones son internas de agentes de IA. La búsqueda de dependencias de Lean consta en la [incidencia](https://github.com/mugar123/math/issues/2). Es un módulo de trabajo independiente. No se cambió el registro de resultados publicados ni se abrió una PR de publicación.
- Los controles locales del repositorio pasaron las 55 pruebas comunes, las 14 de selección, la comprobación de la tabla de resultados y la validación de 74 documentos compartidos. Se verificaron también los enlaces relativos y los encabezados de destino de esta carpeta. No se ha ejecutado CI de publicación.
