# B-379 · Qué bastaría para mejorar 1/e con un solo bloque

**Primera sesión del 28 de diciembre de 2026, 13:09:06 a 13:39:06 UTC.** [Acuerdo de trabajo](../../pares/contactos_consecutivos.md) · [Diseño original](../../../docs/estrategia-2026-12-28/ensayo.md) · [Estado matemático](../../../docs/STATE.md)

**Decisión de los cuatro participantes.** Archivar el ensayo de dos visitas consecutivas. Conservar la reducción a una sola visita como criterio para evaluar ideas nuevas. Sigue vigente $\limsup\varepsilon_n\le 1/e$. No se demostró un ahorro positivo en el bloque ni se encontró un contraejemplo con clases enteras. Siguen abiertas las dos preguntas de Erdős.

## Qué ha cambiado

Al empezar creíamos que habría que demostrar un ahorro en un bloque de primos y luego hacer uniforme la estimación en muchos bloques. **La segunda exigencia se puede eliminar.** Basta el mismo bloque relativo a todas las longitudes suficientemente grandes que sean potencias de cinco. La [demostración escrita](d/informe.md) tiene [revisión independiente](a/revision_d.md). Es una implicación. Su premisa aritmética sigue abierta.

El argumento usa intervalos cortos dentro del intervalo original. A cada longitud le corresponde un conjunto distinto de primos de la tercera familia. Dos intervalos de distinto tamaño pueden compartir posiciones, pero nunca cobran el mismo cruce de dos primos en la misma posición. El número de tamaños compensa el factor logarítmico que se pierde al trabajar con un solo bloque.

## La estimación que bastaría

Para $n=5^j$ elegimos una clase por primo de cada una de las familias

$$
P=(n^{.368},n^{.369}],\qquad T=(n^{.490},n^{.493}],\qquad S=(n^{.4975},2n^{.4975}].
$$

En $[1,n]$ escribimos $D_A(x)$ para el número de clases de $A$ que pasan por $x$, y $W_A=\sum_x(D_A(x)-1)_+$ para el número de aciertos posteriores al primero en cada punto. Llamamos marcado a un entero por el que pasan más de $K$ clases de $T$.

> **(L), abierta.** Para algún entero $K\ge2$ y constantes $\tau,c_0>0$, para todo $j$ suficientemente grande y **toda** elección de las clases, ¿se cumple la implicación siguiente?

$$
W_{P\cup T}\le\tau n
\quad\Longrightarrow\quad
\sum_{\substack{1\le x\le n\\ D_T(x)\le K}}D_P(x)D_S(x)
\ \ge\ c_0\,\frac n{\log n}\ ?
$$

En palabras, si las dos primeras familias ya desperdician poco, ¿tiene que caer una fracción positiva de los cruces de la primera y la tercera fuera de los puntos marcados? Se cuentan las parejas de primos con su posición. El residuo de cada primo vale para todo el intervalo, incluso si se elige conociendo todos los demás. Comprobar ejemplos finitos de $j$ no establecería (L).

La [comparación de A, (1)–(3)](a/informe.md) muestra que, en las mismas longitudes, la existencia de un margen positivo en (B) del ensayo equivale a la de constantes en (L). El paso entre una hipótesis secuencial y un umbral fijo de pérdida admite reducir el margen. La comparación conserva el máximo **fuera** de la suma sobre las filas. Los dobles contactos, el centrado y la selección de tramos se pueden quitar del objetivo sin perder esta equivalencia.

## Por qué bastaría

1. **Cambio de longitud.** Dentro de $[1,N]$ tomamos todas las longitudes $n=5^j$ entre $N^{.9998}$ y $N^{.9999}$. Para cada tamaño partimos el intervalo en ventanas completas y una cola. Trasladamos a la vez todas las clases de cada ventana. Si $W$ es la pérdida de las tres familias ampliadas de [D, §2](d/informe.md), la longitud descartada por exceso de pérdida local es a lo sumo $W/\tau$ a cada tamaño.
2. **Suma sin duplicaciones.** Los bloques de la tercera familia son disjuntos porque $5^{.4975}>2$. El primo de esa familia identifica la longitud y la posición identifica la ventana. Al pasar al intervalo grande se amplía $P$ y se usa una familia de marcas común contenida en todos los $T$. Un cruce sin marca conserva esa propiedad. Si $W=o(N)$, (L) aportaría del orden de $N/\log N$ cruces sin marca por tamaño. Hay del orden de $\log N$ tamaños.
3. **Contradicción.** Se usa una sola vez la cota finita de [D, (D4)](d/informe.md) para todas las ventanas. Si $W=o(N)$, solo puede haber $o(N)$ cruces sin marca. La cuenta cuantitativa da $W\ge(\eta-o(1))N$ y por capacidad $\limsup\varepsilon_N\le\exp(-1-\eta)<1/e$, con $\eta>0$ **si se cumple (L)**. Los cortes de las familias ampliadas difieren de los de (A) del diseño. El argumento va directamente a la cota final sin afirmar (A).

## Cuánto podría dar

[El control cuantitativo de A](a/techo.md) pone un límite a este procedimiento. Por cada entero de grado $d$ se desperdician $(d-1)_+\le\binom d2$ visitas. Contando las parejas de las tres familias ampliadas, para cualquier elección se tiene

$$
\limsup W/N\le 0.0001162462,\qquad -\log(0.36)-1>0.02165124 .
$$

Así, descontar únicamente esta pérdida de la capacidad total se queda a más de un factor 186 de la corrección necesaria para $0.36$. Incluso el mejor extremo que permitiría esa sustracción es superior a $0.36783$. Es una limitación del método. No da una cota inferior para $\varepsilon_n$ ni presupone que se pueda demostrar cualquier ahorro positivo. El [cálculo racional](a/techo.md) incluye el caso en que el antecedente de (L) termine siendo vacío.

## Cuatro trabajos y cuatro lecturas cruzadas

| Trabajo | Resultado aceptado con su alcance | Revisión |
|---|---|---|
| [A · Enlace](a/informe.md) | Comparación de déficits, bordes y pérdidas. A longitud fija bastaría una familia de exponentes de medida positiva, incluso con constantes distintas. | [D sobre A](d/revision_a.md) |
| [B · Estimación](b/informe.md) | Se controla la posición de los saltos en partes de tamaño aproximado $n^{.843}$ para los pesos del lema. Antes de seleccionar tramos buenos, cada acarreo tiene asintóticamente la mitad de la masa. Centrar las marcas cambia la suma en $o(n/\log n)$ bajo la premisa de pérdida pequeña. | [C sobre B](c/lectura_b/informe.md) |
| [C · Refutación](c/informe.md) | Mezclar tramos de $T$ da una pérdida típica. Una alteración artificial de las marcas puede saturar el recuento, pero infringe las cuentas de parejas de $T$ con $S$. Los traslados genuinos con pérdida pequeña son escasos. | [B sobre C](b/lectura_c/informe.md) |
| [D · Escala y Lean](d/informe.md) | Transferencia condicional de un solo bloque en potencias de cinco. Puede combinarse con el recuento de A sin usar independencia de ventanas. | [A sobre D](a/revision_d.md) |

**Por qué paramos.** Las medias de B pierden la información sobre el entero concreto al que llega cada salto. Al recuperar esos enteros mediante Fourier y tomar módulos tras fijar los pesos y los tramos admitidos, los términos que involucran tres primos ya cuestan al menos una constante por $n^{1.479}/\log^3 n$ si la familia admitida tiene masa comparable a $n/\log n$. Eso excede la escala disponible. Este obstáculo de [B, (6)](b/informe.md) deja abierta la posibilidad de cancelación con signos. Los controles de C impiden trasladar automáticamente un resultado para el orden mezclado a las clases auténticas.

**Qué justificaría volver.** Una propuesta distinta tendría que acotar las coincidencias en las posiciones enteras con todas las congruencias simultáneas. En particular debe respetar los cruces de $T$ con $S$ y explicar cómo controla la concentración en puntos donde hay varias clases de $P$. [A, (13)](a/informe.md) ya restringe la parte con una sola clase de $P$. Cambiar los cortes o repetir el centrado sin esa estimación no justifica otra sesión.

## Evidencia y límites de la verificación

Las cuatro revisiones son internas, por agentes Codex distintos de los autores de cada parte. La [nota de Lean](d/lean.md) y su [registro](d/lean.log) comprueban diez enunciados auxiliares. Incluyen la cota finita (D4), relaciones para los saltos y la suma sin duplicar visitas bajo las hipótesis de las firmas. La traslación de clases y el argumento asintótico tienen prueba escrita revisada. Lean no certifica (L), (B) ni una mejora de la cota. Se conserva el ensayo separado de los 550 módulos permanentes.

Desde la raíz del proyecto 688 se pueden comprobar las [huellas](archivos.sha256), los [siete controles con sus alteraciones deliberadas](controles.log) y el módulo temporal de Lean. La última orden requiere el proyecto compilado y Lean 4.36.0.

~~~sh
set -eu
carpeta=research/packets/contactos_consecutivos
sha256sum --check "$carpeta/archivos.sha256"
sha256sum --check "$carpeta/a/fuentes.sha256"
sha256sum --check "$carpeta/c/fuentes.sha256"
python3 "$carpeta/comprobar.py"
python3 "$carpeta/d/verificar_lean.py"
~~~

Base de trabajo local 3942057e286418fa33e8a103fe26bdd4561d9850, versiones 179/16/368. El cierre de B-379 corresponde a la prueba de viabilidad. El estado matemático y el manuscrito quedan sin cambios.
