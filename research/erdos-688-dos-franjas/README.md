# Erdős 688 · Concentración en las dos mitades de una progresión

[Seguimiento 2](https://github.com/mugar123/math/issues/2) · [Proyecto y enunciado](../../erdos/688/docs/STATE.md) · [Propuesta aprobada](../../erdos/688/docs/propuesta-dos-franjas/README.md) · [Siete sesiones y fuentes](../../erdos/688/docs/propuesta-dos-franjas/revision.md)

Sesión del 28 de diciembre de 2026, 17:44:19 a 18:14:19 UTC. La investigación continúa en `research` con cuatro participantes de Codex y revisión cruzada. La cota general verificada sigue en $`1/e`$.

**Continuación del ensayo.** [Retornos de una clase en toda la fila](retornos/README.md) reúne las nuevas pruebas, los límites del modelo y el [cotejo de los certificados de Martini](retornos/contraste/README.md).

## Decisión de los cuatro participantes

**Cerrar este ensayo.** No se demostró $`Q\le0.75V`$ ni se encontró un contraejemplo con una clase fija por primo. La referencia universal sigue siendo $`Q\le2V`$. La aportación principal es haber reducido lo que hace falta demostrar para mejorar $`1/e`$.

El [potencial de C](c/potencial.md) permite reemplazar el umbral suficiente $`0.75`$ por $`1.33`$. El [refuerzo de B](b/potencial.md), con [revisión de C](c/revision_potencial_b.md) y [contraste de D](d/transferencia.md), permite **1.423**. Es una implicación matemática revisada por escrito. Sean $`W=\sum_x(d(x)+s(x)-1)_+`$ el exceso de incidencias de las dos franjas y $`a_*=\log(369/368)`$. Para una potencia de dos fija $`H_0`$,

```math
 Q+0.83H_0W \ge
 \left(\frac{30-166e^{-8}}{21}-a_*-o(1)\right)V.
```

El coeficiente del lado derecho tiende a 1.423206 aproximadamente. **Falta acotar $`Q`$ por arriba**. Bastaría $`Q\le(1.423+o(1))V`$. También bastaría excluir que se supere ese umbral en una hipotética sucesión con $`W=o(n)`$. La ganancia cuantitativa garantizada sería muy pequeña y no alcanzaría 0,36. Ninguna de las dos preguntas de Erdős está cerrada.

| Aportación | Alcance | Revisión |
| --- | --- | --- |
| [A · Congruencias](a/informe.md) | Los pares de muchos contactos y ciertas diferencias cuestan en conjunto $`O(VH_0^{-1/16})`$. Falta la suma de las parejas sin repeticiones. | [B](b/revision_a.md) |
| [B · Muestra común](b/informe.md) | El error de sustituir el peso es sumable. Se recuperan listas de posibilidades, sin excluir la clase adversaria. | [A](a/revision_b.md) |
| [C · Modelo local](c/informe.md) | Conserva los recuentos por parejas y supera $`.97V`$. Cambia la clase de un primo entre ventanas. Su grado máximo dos lo mantiene por debajo del nuevo umbral. | [D](d/revision_c.md) |
| [D · Estabilidad y elecciones al azar](d/informe.md) | Alterar $`o(V)`$ visitas cambia $`Q`$ en $`o(V)`$. La [regla de dos visitas](d/pares.md) conserva el signo y el peso. | [C](c/revision_d.md) y [B](b/revision_pares.md) |

Si una de las franjas se sortea con clases uniformes independientes, hay ahorro simultáneo para cualquier elección posterior de la otra. Lo prueban [D para la segunda franja](d/informe.md) y [A para la primera](a/revision_b.md), con estimaciones distintas. Las excepciones pueden coincidir en la peor asignación. No se puede intercambiar «casi todas» por «todas».

**Votos de cierre.** A exige usar los retornos de un mismo primo o excluir las listas que los originan. B pide una ganancia en la correlación con signo de las etiquetas no muestreadas. C exige preservar el mismo residuo en ventanas lejanas y en escalas lentas. D coincide y añade que [optimizar solo la función local tiene un techo](d/transferencia.md). El primer paso que justificaría reabrir sería controlar la suma con signo de los pares consecutivos de (D6) **en los retornos a distancia múltiplo del mismo primo**, bajo pérdida sublineal. Los errores auxiliares ya se pueden sumar. La contribución principal no superó el criterio acordado. La incidencia queda abierta como pregunta matemática, sin otra sesión iniciada.

[Controles y alcance de Lean](verificacion.md)

## Objetivo que se puso a prueba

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
