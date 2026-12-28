# Cuando se ven muchos retornos de una misma clase

[Cuestión de las dos franjas](../README.md) · [Seguimiento en GitHub](https://github.com/mugar123/math/issues/2) · [Fuentes y balance previo](../../../erdos/688/docs/propuesta-dos-franjas/revision.md)

**Investigación del 28 de diciembre de 2026.** El techo general del [problema 688](../../../erdos/688/docs/STATE.md) sigue en $`1/e`$. La reserva corresponde a una continuación de la misma pregunta. Se compararon `main` en `d5b9ddf` y `research` en `d62b56c`, las instrucciones de las dos ramas, ambos catálogos y las incidencias y PR abiertas y cerradas. No había otra reserva para este objetivo. Se mantiene la [revisión de fuentes y controles](../verificacion.md) del ensayo anterior, sin atribuir prioridad a un examen parcial.

## Qué haría falta

Se elige una clase por primo de cada franja, siempre la misma en todo el intervalo $`[1,n]`$. Usamos [la notación y las escalas del ensayo](../README.md#objetivo-que-se-puso-a-prueba). Las afirmaciones siguientes tienen alcances distintos.

1. El objetivo inicial pide $`Q\le0.75V`$ para **toda** elección de las clases y una potencia de dos fija $`H_0`$.
2. El [potencial del ensayo](../b/potencial.md) demuestra $`Q+0.83H_0W\ge(1.42320-o(1))V`$. Aquí $`W=\sum_x (d(x)+s(x)-1)_+`$ para las dos franjas y $`V\asymp n`$. Bastaría una cota superior $`Q\le(1.423+o(1))V`$ para las elecciones con $`W=o(n)`$.
3. También bastaría refutar directamente $`W=o(n)`$ para clases auténticas. Eso demostraría una mejora estricta en el exponente. La desigualdad universal del primer punto y las dos preguntas de Erdős tendrían que estudiarse por separado.

## Criterio aritmético

En una fila del primo $`r`$, el primo $`p`$ no determina solo la separación entre dos visitas sucesivas. Fija el conjunto entero

```math
 \{x\in[1,n]: x\equiv a_p\bmod p,\ x\equiv z_r\bmod r\}
 =\{z_{pr}+kpr:0\le k,\ z_{pr}+kpr\le n\},
```

donde $`z_{pr}`$ es el menor representante positivo. El tamaño es $`n/(pr)+O(1)\gg n^{.260}`$. Además el residuo $`a_p`$ de esa progresión se conserva cuando cambia $`r`$. La identidad de las [dos visitas](../d/pares.md) ya valía con mucha menos información.

| Participante | Trabajo simultáneo |
| --- | --- |
| A | Congruencias entre distintos retornos y proyecciones de los pasos |
| B | Qué se puede deducir de la compatibilidad de las clases con las listas |
| C | Intentar refutar la cota y aislar las propiedades aritméticas imprescindibles |
| D | Estudiar la distribución de los retornos completos, el paso a una pérdida positiva y la verificación |

El criterio de avance es una estimación con ahorro para las clases auténticas o un ejemplo que delimite con precisión qué parte de los retornos no puede bastar. Una condición necesaria adicional se registra como tal. La revisión de los agentes es interna.

## Primeros resultados revisados por el equipo

| Trabajo | Resultado | Revisión interna |
| --- | --- | --- |
| [A · Dirección de los pasos](a/informe.md) | Con poco exceso tendrían que coexistir muchos segmentos con restricciones sobre las direcciones. Sigue abierta la exclusión de esa configuración. | [B](b/revision_a.md) |
| [B · Listas](b/informe.md) | Una muestra sin nombres de primos permite recuperar listas de clases aunque se altere una fracción fija menor que uno. Las listas pueden contener la elección verdadera. | [A](a/revision_b.md) |
| [C · Retornos locales](c/informe.md) y [emparejamiento](c/emparejamiento.md) | En una relajación, con los recuentos exactos de las parejas y con $`o(\log n)`$ pasos sucesivos en casi todas las visitas, $`Q>1.438V`$ y $`W=o(n)`$. Faltan el paso físico de la fila y la clase de cada primo en toda la fila. | [D](d/revision_c.md) |
| [D · Retornos con centro](d/centros.md) | Para clases genuinas se prueba $`Q\le0.75V`$ si al menos el 99 % de la masa de recíprocos de $`P`$ procede de un mismo racional de altura acotada como en (D8). Se dejan libres todas las clases de $`R`$. | [C](c/revision_centros.md) |

Para reproducir los controles finitos, ejecutar desde esta carpeta `python3 a/control.py` y lo mismo para `b`, `c` y `d`. Se comprobaron en modo normal y con `-O`. En todos los casos `--self-test` provoca intencionadamente un error con salida 10. En [el control de D](d/control.py) se omite una congruencia y la igualdad falla. Los controles comprueban casos y constantes, no implican los resultados asintóticos.

El [cotejo de la v0.2.0 de Martini](contraste/README.md) establece la relación con los ensayos finitos. El primer tamaño con corte 17 queda entre 3943 y 9811. Los diez ejemplos de corte 13 a 37 siguen una misma regla de centro hasta $`n/8`$. Esa regla deja una cantidad lineal de huecos para todo exponente fijo positivo cuando crece el tamaño.
