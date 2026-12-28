# Qué tendría que demostrar la primera sesión

[Decisión pendiente](README.md) · [Objetivos y objeciones](objetivos.md) · [Antecedentes internos](historial.md)

**Diseño, 28 de diciembre de 2026.** La estimación señalada con (A) sigue abierta. No se le asigna estado de teorema ni de avance en la cota. Las fórmulas precisan qué comprobaríamos tras la aprobación y qué resultado permitiría seguir.

## 1. Qué información se conserva

En $I=\{1,\ldots,n\}$ usamos tres familias de primos. Los exponentes son constantes. Para $0<u<v$, la notación $(u,v]$ en la tabla representa los primos $n^u<p\le n^v$.

| Familia | Franja | Función |
|---|---|---|
| $P$ | $(0.368,0.369]$ | Fija las filas. Es la franja baja de [B-325, §8](../../research/packets/consistencia_local/informe.md). |
| $Q_1$ | $(0.490,0.493]$ | Marca los puntos donde coinciden muchas clases. |
| $Q_2$ | $(0.496,0.499]$ | Comprueba si una clase de cada primo logra pasar una y otra vez por puntos marcados. |

Las dos franjas altas salen del intervalo de B-325 dejando un hueco. La separación permite elegir una longitud entre los dos productos. No hay un supuesto de optimalidad de los exponentes.

Fijamos una clase por primo de $P,Q_1$. Si $A$ es una familia ya fijada, sean $s_A=\sum_{v\in A}1/v$, $D_A(x)$ el número de sus clases que pasan por $x$ y $W_A=\sum_{x\in I}(D_A(x)-1)_+$. Ponemos $s_i=s_{Q_i}$ y $D_i=D_{Q_i}$. La franja $Q_2$ se optimiza **después** de conocer la elección anterior. Cada primo $r\in Q_2$ usará un solo residuo $b$ para todos los tramos y todos los $p\in P$.

Dividimos $I$ en tramos completos $J_j=\{jL+1,\ldots,(j+1)L\}$ de longitud $L=\lfloor n^{0.863}\rfloor$, con $j\ge0$. Reservamos para la cuenta de bordes el último fragmento incompleto. Para $p\in P,q\in Q_1,r\in Q_2$ se tiene

$$
pq\le n^{0.862}<L< n^{0.864}<pr\le n^{0.868}
$$

para todo $n$ suficientemente grande. Los cruces de $p,q$ se repiten en cada tramo con paso $pq$. Los de $p,r$ ocurren a lo sumo una vez por tramo, pero el siguiente cruce viene determinado.

## 2. Qué contaríamos

Sea $K\ge 2$ un entero fijo, independiente de $n$. Marcamos $H=\{x:D_1(x)>K\}$. Para $r\in Q_2$ y $b\bmod r$ definimos

$$
 T_{r,b}(J)=\sum_{\substack{x\in J\\x\equiv b\bmod r}}D_P(x),
 \qquad
 N_{r,b}(J)=\sum_{\substack{x\in J\\x\equiv b\bmod r}}D_P(x)1_H(x).
$$

Una visita es una terna $(p,r,x)$ con $x$ en las dos clases. Se cuentan todas, incluso cuando coinciden varias en el mismo entero. Para fijar la convención, un tramo es bueno para $r,b$ si $T_{r,b}(J)>0$ y $N_{r,b}(J)\ge 3T_{r,b}(J)/4$. La fracción $3/4$ es un parámetro de trabajo. Se podría tomar cualquier valor fijo entre cero y uno. La unidad de medida es la visita. Los tramos pueden llevar masas muy distintas.

Escribimos $a_v$ para el residuo de cada primo ya fijado. Definimos $C_{p,r,b}$ como el número de enteros $x$ tales que

* $x\equiv a_p\bmod p$ y $x\equiv b\bmod r$,
* $x$ e $y=x+pr$ pertenecen a tramos completos buenos para ese mismo $r,b$,
* $x,y\in H$.

Son visitas consecutivas de la **pareja**. Los dos tramos pueden estar separados por muchos otros.

**Meta abierta.** Encontrar $K$ fijo y $\theta>0$ fijo tales que, para toda sucesión $n\to\infty$ y toda elección en $P,Q_1$ con $W_{P\cup Q_1}=o(n)$, se cumpla

$$
 \limsup
 \frac{\displaystyle\sum_{r\in Q_2}\ \max_{b\bmod r}
                \sum_{p\in P}C_{p,r,b}}
      {n\,s_P s_2}
 \le 1-\theta . \tag{A}
$$

Pedirlo para todas las elecciones, sin condición sobre el desperdicio previo, sería más fuerte de lo necesario. El máximo no se puede mover dentro de la suma en $p$ ni optimizar por tramo sin pagar esa relajación.

## 3. Por qué importa y qué habría que revisar

La primera tarea de un par sería comprobar de manera independiente la cadena siguiente, incluidos los cuantificadores. Es la justificación del diseño, no la desigualdad difícil.

1. Si $\limsup\varepsilon_n=1/e$, hay longitudes crecientes y coberturas con cortes que tienden a $1/e$. Si el supremo no se alcanza, se eligen exponentes admisibles que lo aproximen. Por [OverlapLimit](../../OverlapLimit.lean), la pérdida total es $o(n)$. Como $0.368>1/e$, se tiene $W_{P\cup Q}=o(n)$ con la banda completa $Q=(0.490,0.499]$, por monotonía al quitar primos.
2. En la notación de [B-289, §8.2, (43)–(44)](../../research/packets/maximo_primos/informe.md), se toma la franja inferior $P$, la superior completa $Q$ y las subfamilias $P,Q_1,Q_2$. Se usa el intervalo entero. En concreto, $\mathcal B=P$, $\mathcal P=Q$ y $(b_0,b_1,u,v)=(0.368,0.369,0.490,0.499)$. Se admite $\alpha=0.999>2v$ y $0<\delta<0.001$. En el conjunto $H_*=\{D_{P\cup Q}\ge2\}$, los tres grados divididos por sus masas tienen distancia mutua $o(1)$ en norma cuadrática normalizada sobre $I$ al restringirlos a $H_*$. Además $|H_*|=o(n)$. En $H_*\setminus H$, el grado $D_1$ está acotado por $K$. Así, las normas de los otros dos grados en esa parte deberían ser $o(1)$ y Cauchy daría $\sum_{x\notin H}D_P(x)D_2(x)=o(n)$. Fuera de $H_*$ el producto es cero. El uso de la banda alta completa evita suponer una versión del resultado con un hueco entre exponentes.
3. Por el resto chino, el total de visitas es $n s_Ps_2+O(\#P\,\#Q_2)$, con $s_Ps_2$ de límite positivo. La última visita de cada pareja cuesta a lo sumo $\#P\,\#Q_2=o(n)$. El fragmento incompleto cuesta a lo sumo $L s_Ps_2+\#P\,\#Q_2=o(n)$. En los tramos con visitas que fallan la proporción $3/4$, el peso de todas las visitas es a lo sumo cuatro veces el de las no marcadas. Una visita eliminada afecta como máximo a dos transiciones.
4. Si todo lo anterior se verifica, el cociente con los residuos de la cobertura tendería a uno. Maximizar en $b$ no baja ese valor y el recuento uniforme del punto 3 lo acota por arriba en el límite. La hipótesis de pérdida pequeña en la banda ampliada se usa solo para esta deducción por contradicción. Un margen fijo en sentido contrario excluiría $\limsup\varepsilon_n=1/e$. La [cota general](../../Baseline.lean) ya excluye valores mayores. Para obtener un decimal explícito habría que cuantificar además las pérdidas en estos pasos.

**Qué parte recuperamos de la ronda 4.** Para la futura formalización, [OverlapAgreement](../../OverlapAgreement.lean) ya prueba en Lean la concordancia de los excesos $(D_A-1)_+/s_A$ entre cualesquiera dos grupos de masa separada de cero bajo la raíz, en una sucesión de coberturas como la del punto 1. En $H_*$, reemplazar el exceso por el grado introduce como máximo una unidad por sitio antes de dividir por la masa. Como $|H_*|=o(n)$, ese paso se puede revisar con coste cuadrático normalizado tendente a cero. [OverlapSync](../../OverlapSync.lean) contiene la cota finita que interesaría para cuantificar las pérdidas. La masa de un único bloque diádico se anula y no se puede invocar para él la conclusión asintótica de concordancia con una cota inferior fija para la masa.

Las referencias formales cubren sus enunciados originales. El argumento con las tres franjas y la afirmación (A) no tienen verificación en Lean. La [revisión de B-325](../../research/packets/consistencia_local/alcance.md) respalda el recorte de su ecuación (24) con sus bandas. No estamos presuponiendo que (24) dé (A).

## 4. La primera estimación que buscaríamos

Partir en tramos y sumar $N_{r,b}(J)$ devuelve exactamente el recuento global salvo el borde. Pedir dos visitas en lugar de una también puede ser una reformulación. Lo que justifica una única prueba de viabilidad es buscar **una estimación con signo que aproveche el orden de las marcas**.

Dentro del tramo $J$ sea $h_{p,J}$ la fracción de los enteros de la clase $a_p$ que pertenecen a $H$. La cuenta elemental disponible para el diseño es

$$
 h_{p,J}\le
 \frac{(L/p)s_1+\#Q_1}{(K+1)(L/p-1)}
 \le \frac{s_1+o(1)}{K+1}.
$$

En efecto, cada sitio marcado consume al menos $K+1$ visitas de $Q_1$. Cada pareja $p,q$ da a lo sumo $L/(pq)+1$ visitas en ese tramo y en la clase de $p$ hay al menos $L/p-1$ sitios. El error relativo al sumar los unos se controla por $p\,\#Q_1/L\le(1+o(1))n^{-0.001}$. Es una cuenta de primer momento. **No** se necesita suponer que las parejas de dos primos altos se equidistribuyan en esos tramos. La estimación local (41) de B-289 no permite esa sustitución de escala para los primos altos.

Para poder comparar los signos en una misma escala proponemos la normalización

$$
 g_{p,J}(x)=\frac{1_H(x)-h_{p,J}}{1-h_{p,J}} .
$$

Es de media cero en la clase de $p$ dentro de $J$ y vale uno en una marca. La cota anterior deja el denominador lejos de cero. Sea $U_{p,r,b}$ la suma de

$$
 g_{p,J}(x)\,g_{p,J'}(x+pr)
$$

en las visitas consecutivas de $p,r,b$ con ambos tramos completos y buenos. En $U$ entran también los sitios **sin** marca. En $C$ solo se cuentan dos marcas. Si un argumento usara $U$, tendría que justificar el efecto de los términos negativos antes de trasladar su estimación a (A). Un déficit fijo en la versión de (A) con $U$ también sería útil directamente por contradicción. Bajo la hipotética saturación del §3 casi todos los productos valdrían uno y los restantes tendrían módulo acotado. Centrar por sí solo no da ningún ahorro.

Para $x=jL+t$, con $1\le t\le L$, el destino $x+pr=j'L+t'$ satisface a la vez

$$
 j'-j=\left\lfloor\frac{t-1+pr}{L}\right\rfloor,\qquad
 t'=1+((t-1+pr)\bmod L),\qquad
 x+pr\equiv x+(pr\bmod q)\pmod q\quad(q\in Q_1).
$$

La posición local de la clase de $q$ en el tramo $j$ es $a_q-jL\bmod q$. Si esa etiqueta acierta en $x$, no acierta en $x+pr$ porque $q$ es distinto de $p,r$. **La dificultad es la sustitución por otras etiquetas.** Queremos agrupar las contribuciones de las marcas en el origen y en el destino conservando la misma tabla de clases de $Q_1$, el acarreo $j'-j$ y el mismo $b$ para todos los $p$. Una cota obtenida para cada pareja tras permitir un $b$ distinto no se puede presentar como uso de esa compatibilidad.

## 5. Qué bastaría para justificar un segundo estudio

**Primer ensayo, más limitado que (A).** Variar solo la familia de $r$. Mantener íntegros $P,Q_1$, las clases que se optimizan, los tramos y la hipótesis $W_{P\cup Q_1}=o(n)$. Fijamos de antemano el bloque de primos $S=(n^{0.4975},2n^{0.4975}]$ dentro de $Q_2$, a mitad de la franja. Preguntamos si existen $K$ fijo y $\theta_0>0$ fijo que permitan demostrar, para toda sucesión bajo esa hipótesis,

$$
 \sum_{r\in S}\max_{b\bmod r}\sum_{p\in P} U_{p,r,b}
 \le (1-\theta_0)n s_Ps_S+o(n/\log n). \tag{B}
$$

El bloque fija una escala y mantiene el máximo por encima de todos los $p$. Es una pregunta más localizada. No sabemos si es más fácil. Se podría distinguir uno de los dos posibles valores de $j'-j$ para cada $p,r$, si se prueba que cubre una fracción fija de las visitas tras la optimización y que el gasto en el resto no consume el ahorro.

* **Unidad correcta.** Por el teorema de los números primos, $s_S\sim\log 2/(0.4975\log n)$, así que hay que controlar los errores frente a $n/\log n$. Un error $O(W_{P\cup Q_1})$ podría ser mucho mayor. La concentración global del §3 no implica que se concentre ese bloque concreto.
* **Qué contaría como éxito local.** Una estimación revisada como (B) con el ahorro neto indicado y una lista de las dependencias de las constantes al mover el bloque. Debe señalarse qué paso preciso falta para hacerlas uniformes o por qué ya lo son. Una coincidencia especial de $0.4975$ sin vía de extensión se archiva y se detiene aquí.
* **Cómo se ampliaría, solo tras otra decisión.** Exigir el mismo $K,\theta_0$ y error uniforme para $S_R=(R,2R]$ dentro de $(n^{0.497},n^{0.498}]$. En ese caso caben del orden de $\log n$ bloques disjuntos, con suma de recíprocos conjunta tendente a $\log(0.498/0.497)>0$ al tomar todos los bloques consecutivos completos desde el extremo inferior. El error total sería $o(n)$. Bastaría también una colección con masa recíproca separada de cero. Para el resto de $Q_2$ se usaría el total de visitas, pues $|g_{p,J}|\le1$ para $n$ grande. Así se buscaría la contradicción global del §4 para $U$. No se presupone que (B) en una sola escala dé (A).
* **Qué se formalizaría.** La transferencia global y una estimación aritmética que haya pasado revisión independiente. El enunciado debería distinguir desde el principio las clases libres del bloque, las de las otras dos franjas y la hipótesis de pérdida. La verificación de una implicación se registraría por separado de la prueba de su premisa.

**Un solo bloque no cambia la cota general.** Separar (B) de la ampliación deja una primera decisión medible antes de poner a los cuatro participantes a trabajar en una afirmación global.

## 6. Cómo reconocer otro cálculo circular

* **Cambiar las columnas.** En las tablas locales, aplicar una permutación de los nombres $b$ distinta para cada $r,J$, la misma para todos los $p$ de ese tramo. Se conservan las posibilidades locales y se rompe la identificación del residuo de $r$ entre tramos. Permite alinear bajo una etiqueta nominal los máximos locales.
* **Cambiar el orden.** Permutar tramos completos con todas sus tablas, etiquetas e índices internos. Se conservan incluso las sumas globales de $T$ y $N$ para cada $r,b$. En general cambian las marcas que enlazaría la regla exacta del salto. Habrá que señalar en qué término se usa esa regla en las marcas de $Q_1$. Detectar que la permutación desordena por sí sola el paso de $p,r$ no basta.
* **Comprobar el alcance de los controles.** Las tablas perturbadas pueden no proceder de enteros. Son controles de qué información emplea la estimación. No son contraejemplos a (A). Una cota concluyente que funcionase incluso en una familia más amplia también sería válida.

Retiraríamos el procedimiento si únicamente devuelve (A) como hipótesis, aplica Markov al total, suma los fallos de los dos extremos para repetir la necesidad de concentración, promedia todos los residuos perdiendo el máximo, o vuelve a la energía de [B-325 (25)](../../research/packets/consistencia_local/informe.md) sin acotarla. También comprobaríamos que un solo centro de grado enorme no domina el cálculo y que se mantiene la distinción entre progresiones enteras y los [modelos de incidencia abstractos](../../research/packets/arcos_cuadraticos/alcance.md).

**Alcance del descarte.** El fracaso de este ensayo descartaría una estrategia concreta de estimación. No refutaría (A) ni probaría que $1/e$ es óptimo. Una reducción más sin una estimación nueva se archivaría como tal, sin abrir otra sesión por su cuenta.
