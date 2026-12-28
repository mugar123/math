# B-380 · Segunda sesión sobre los cruces sin marca

**28 de diciembre de 2026, 13:39:56 a 14:09:56 UTC.** [Acuerdo de los cuatro participantes](../../pares/visitas_aritmeticas.md) · [Primera sesión](../contactos_consecutivos/informe.md) · [Estado matemático](../../../docs/STATE.md)

**Veredicto.** La condición (L) sigue abierta. La cota comprobada sigue siendo $\limsup\varepsilon_n\le 1/e$. La mejor razón para continuar es una restricción nueva sobre los residuos de un hipotético contraejemplo. Se pueden elaborar listas cortas que capturarían casi todas sus elecciones a partir de una muestra de la primera familia. Queda por ver si las elecciones de las listas pueden producir a la vez la concentración requerida.

## La pregunta precisa

Para $n=5^j$ elegimos una clase por primo de $P=(n^{.368},n^{.369}]$, $T=(n^{.490},n^{.493}]$ y $S=(n^{.4975},2n^{.4975}]$. Sea $D_A(x)$ el número de clases de $A$ que pasan por $x$ en $[1,n]$ y $W_0=\sum_x(D_P+D_T-1)_+$. Contamos las visitas $(p,r,x)$ de las clases de $p\in P$ y $r\in S$, incluidas las coincidencias múltiples.

Buscamos $K\ge2$ entero y $\tau,c_0>0$ tales que para todo $j$ suficientemente grande y todas las clases se tenga
$$
 W_0\le\tau n\quad\Longrightarrow\quad
 F=\sum_{D_T(x)\le K}D_P(x)D_S(x)\ge c_0\, n/\log n .\tag{L}
$$
La [transferencia de B-379](../contactos_consecutivos/d/informe.md) explica por qué bastaría para mejorar estrictamente $1/e$. No proporciona una constante de ahorro por sí sola.

## El resultado conjunto que conservaría

Si (L) fallase, habría una sucesión con $K\to\infty$, $W_0=o(n)$ y $F=o(n/\log n)$. La [síntesis de B y D](listas.md), con [dictamen independiente de C](c/revision_listas.md), permite lo siguiente para cada entrada fijada antes del muestreo.

1. Consultar una muestra aleatoria de una fracción $O((\log\log n)/\log n)$ de las clases de $P$ y hacer $O(\log^3 n)$ consultas adicionales en $P$.
2. Sin consultar las clases de $T$ ni de $S$, formar una lista $L_r$ de residuos para cada primo de ambas familias.
3. Con probabilidad tendente a uno, las listas contienen las clases verdaderas salvo una fracción de masa recíproca tendente a cero en cada familia. Su tamaño medio, ponderado por $1/r$, es $O(1)$ en $T$ y $O(\log n)$ en $S$.

Para verlo se cuentan los cruces en los que hay a lo sumo tres aciertos de $P$. Una trayectoria de $p,r$ contiene a lo sumo un acierto de cada $p'\ne p$ de $P$ porque $pp'r>n$. Eso da independencia entre las observaciones muestreadas de sus sitios. Un estimador con signos recupera las cuentas simultáneamente para todas las clases. El presupuesto total se controla con la varianza del número de listas que aciertan. La estimación garantiza un tamaño medio ponderado, sin prometer identificación exacta ni un algoritmo rápido para construir las listas.

## Las cuatro aportaciones y sus límites

| Prueba escrita | Alcance | Dictamen |
|---|---|---|
| [A · Trasladar una clase](a/informe.md) | En el régimen de multiplicidad alta se aproximan las seis distribuciones de parejas. Las clases trasladadas pierden casi toda la concentración. El destino podría usar otras etiquetas. | [D sobre A](d/revision_a.md) |
| [B · Criba con signos](b/informe.md) | La muestra aproxima simultáneamente los costes originales de (L) con error agregado $O(n/\log^2 n)$. Separar las partes positiva y negativa puede dar costes divergentes. Falta minorar el mínimo. | [C sobre B](c/revision_b.md) |
| [C · Rigidez](c/informe.md) | Si se conservan las congruencias en un intervalo de diámetro $n^{.868}$ con el testigo de C, retener fracción $\rho$ obligaría a concentrar al menos $\rho^2-o(1)$ en un valor. Falta construir una transformación que lo contradiga. | [B sobre C](b/revision_c.md) |
| [D · Predecir el segundo primo](d/informe.md) | En una hipotética excepción, para un cruce y un segundo primo de $P$ elegidos como en D, el cociente entre el mayor y el menor tiende a infinito en probabilidad. Incluso dando información parcial sobre el sitio, las predicciones de D fallarían casi siempre. | [A sobre D](a/revision_d.md) |

## Qué paso intentaría a continuación

En la alternativa alta de A, las listas conservan incluso casi todos los testigos de $T$ que pasan por una visita típica de $P,S$. En efecto, para un sorteo bueno llamemos $T^-$ a los primos cuya clase verdadera falta en la lista. La esperanza bajo la ley de parejas $P,T$ de la fracción $D_{T^-}/D_T$ (cero si el denominador se anula) es
$$
 \frac{\sum D_P D_{T^-}}{\sum D_PD_T}=\frac{s_{T^-}}{s_T}+o(1)=o(1).
$$
El resto chino da este error incluso para omisiones adaptativas. Por A §1 la esperanza bajo la ley $P,S$ difiere en $o(1)$. Aplicar Markov termina la prueba. Para $S$ la omisión de sus propias clases cuesta directamente $o(1)$ de las visitas por la misma cuenta. A cotejó esta deducción por separado.

**Recomendación de integración.** Solo dedicaría otra prueba de viabilidad a la compatibilidad de las listas. En la rama alta, intentar que las clases de las listas permitan construir los valores de C con $\rho^2-\max_y\rho_y$ separado de cero. Habría que respetar una segunda clase por primo, un mismo valor por sitio y primo de $S$, y un testigo auténtico de $T$ con la segunda congruencia. En la rama de crecimiento lento de A §4 la transferencia anterior no está justificada. Comprobar primero cuánto pueden pesar las clases ausentes en esa rama. Parar si la única conclusión vuelve a ser una cota para el tamaño de las listas.

## Reproducción

Los dictámenes son lecturas internas de agentes Codex distintos del autor de cada parte. [Lean](d/lean.md) y [su registro](d/lean.log) comprueban cuatro lemas auxiliares de la transferencia finita (D2). Los argumentos asintóticos y el resultado de las listas son pruebas escritas. Se mantienen los 550 módulos permanentes y el manuscrito sin cambios. Base local c1621ccf0ad643e8bd4fd43069f14e6a1e86197a, estado 179, prioridad 16 y catálogo inicial 370.

Desde la raíz del proyecto 688 se pueden reproducir las [huellas](archivos.sha256) y los [siete controles](controles.log). La última orden necesita el proyecto compilado con Lean 4.36.0.

~~~sh
set -eu
carpeta=research/packets/visitas_aritmeticas
sha256sum --check "$carpeta/archivos.sha256"
sha256sum --check "$carpeta/a/fuentes.sha256"
python3 "$carpeta/comprobar.py"
python3 "$carpeta/d/verificar_lean.py"
~~~
