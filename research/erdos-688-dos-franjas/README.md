# Erdős 688 · Concentración en las dos mitades de una progresión

[Seguimiento 2](https://github.com/mugar123/math/issues/2) · [Proyecto y enunciado](../../erdos/688/docs/STATE.md) · [Propuesta aprobada](../../erdos/688/docs/propuesta-dos-franjas/README.md) · [Siete sesiones y fuentes](../../erdos/688/docs/propuesta-dos-franjas/revision.md)

Sesión del 28 de diciembre de 2026, 17:44:19 a 18:14:19 UTC. La investigación continúa en `research` con cuatro participantes de Codex y revisión cruzada. La cota general verificada sigue en $`1/e`$.

## Objetivo que se pone a prueba

Dado un entero grande $`n`$, fijar una clase por primo de cada una de las franjas

```math
 P=(n^{.368},n^{.369}],\qquad R=(n^{.370},n^{.371}].
```

En cada fila de la clase de $`r\in R`$, leída por orden en $`[1,n]`$, registrar cuántos primos de $`P`$ aciertan en cada entero. Llamamos $`V`$ al total de visitas con multiplicidad. En cada intervalo de longitud $`2H`$ de cada fila, $`D`$ es el total de visitas y $`\Delta`$ la diferencia entre las dos mitades. Se suman **todos** los inicios interiores. Sea $`L`$ la menor potencia de dos al menos $`n^{.110}`$. Se busca una potencia de dos fija $`H_0`$ tal que, para todas las elecciones y todo $`n`$ suficientemente grande,

```math
 Q=\sum_{r\in R}\ \sum_{\substack{H_0\le H\lt L\\H\text{ diádico}}}\ \sum_{\text{inicios}} e^{-D/(2H)}\frac{\Delta^2}{4H^2}\le\frac34 V.
```

La [deducción condicional](../../erdos/688/docs/propuesta-dos-franjas/d/informe.md) daría una mejora estricta en el exponente. La meta de 0,36 y las dos preguntas de Erdős requerirían otros pasos.

## Trabajo simultáneo

| Participante | Trabajo | Revisión |
| --- | --- | --- |
| A | Congruencias de las parejas de primos dentro de una fila | B |
| B | Efecto del peso sobre el signo y comparación con las clases de la misma franja | A |
| C | Intento de refutación en filas con concentraciones locales | D |
| D | Suma de los errores, clases excepcionales y comprobación en Lean | C |

El ensayo empieza en $`n^{.055}\le H\le n^{.060}`$. Para continuar se exige un ahorro sumable uniforme y un mecanismo comprobado para $`H\to\infty`$ con $`\log H=o(\log n)`$. Una cota media o de orden $`V`$ deja abierta la dificultad. [Controles de la propuesta](../../erdos/688/docs/propuesta-dos-franjas/contraste.md).

## Base y registro

Se compararon `main` en `d5b9ddf` y `research` en `f844893`. La segunda era antecesora de la primera y carecía únicamente de la propuesta y su enlace. Se avanzó la rama de trabajo a la base común sin cambiar las políticas. Las instrucciones de raíz y las de Claude son las de la [PR de infraestructura](https://github.com/mugar123/math/pull/1). Los procedimientos específicos de [688](../../erdos/688/AGENTS.md) se conservan dentro del proyecto histórico. El catálogo del 688 estaba en las versiones 179/16/382 sin reservas. Esta pregunta se registra una sola vez en la rama de investigación mediante la incidencia 2.
