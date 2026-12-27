# Ronda 28 · La potencia exacta en Lean y el obstáculo para romper 1/e

27 de diciembre de 2026 UTC. [Estado matemático](docs/STATE.md) · [Cuaderno](Erdos688.ipynb) · [Enunciado final de Lean](EdgeResult.lean) · [Ronda anterior](RONDA_27.md)

**Estado del problema.** Siguen abiertas las dos preguntas. Se ha cerrado la prueba en Lean de una separación entre el óptimo de cubrir con fracciones y el de elegir una clase entera por primo. La diferencia que se garantiza tiende a cero. La mejor cota general demostrada en este proyecto sigue siendo $\limsup \varepsilon_n\le 1/e$.

## 1. Qué se demuestra

Llamamos $E=\varepsilon_n$ al supremo de los cortes positivos que permiten cubrir los enteros $1,\ldots,n$ con una sola clase por cada primo $n^c<p\le n$. Llamamos $F=\varepsilon_n^*$ al supremo cuando se permite distribuir la unidad de cada primo entre todas sus clases y se pide una carga de al menos uno en cada entero. Para el conjunto vacío se usa cero. Denotamos por $g(c,a)$ el número de enteros que deja sin cubrir la asignación entera $a$ en el corte $c$.

Tomando $\delta=3/e-1=0{,}10363832\ldots$ y $V=10^{-20}n^{-\delta}$, para todo $n$ suficientemente grande se tiene
$$
 \boxed{ F-E>V,\qquad
       g(c,a)>40nV\quad\text{para todo }c\ge F-3V/2
       \text{ y toda asignación }a. }
$$
En **cada corte de $[F-V,F)$** se puede cubrir con fracciones y toda elección entera deja más de $40nV$ huecos. El [teorema sobre los supremos positivos](EdgeResult.lean) desarrolla los cuantificadores de la cobertura y de esos huecos. El [teorema de separación](EdgePower.lean) y [su extensión a otros coeficientes](EdgeCoeff.lean) dan el intervalo más amplio para los huecos. El extremo $F$ ya no admite cobertura fraccionaria.

La [ronda 27](GapResult.lean) daba en Lean cualquier potencia fija $\rho>\delta$. No se podía sustituir $\rho=\delta$ por continuidad porque el tamaño requerido dependía de $\rho$. Ahora se alcanza $\delta$ con un factor constante. No hay un primer tamaño calculado en el teorema formal.

## 2. Cómo se obtiene la separación

| Paso | Qué resuelve | Comprobación |
|---|---|---|
| B-242 | Convierte los cruces de dos franjas en huecos con un certificado de coste. En la variante con ternas, el tope tiene que sobrevivir al desplazamiento de las clases. | [Criterios](MixTransfer.lean) y [lectura independiente](research/statement_checks/lectura28/contraste.md) |
| B-243 | Para cada $C>11/4$ fijo y $n$ suficientemente grande, cada posición de todo certificado estricto del corte pesa menos de $C/n$. Se puede usar $8/n$. | [Precio](JumpPrice.lean) y [revisión](research/packets/precio_salto/alcance.md) |
| B-244 y B-245 | Controlan las sumas sobre primos con extremos reales y la diferencia entre los términos de error al aplicar sumación parcial. | [Suma ponderada](research/packets/suma_prima/alcance.md) y [Abel](research/packets/abel_primos/alcance.md) |
| B-246 y B-247 | Prueban el recuento superior $16H/\log H$ para primos en $(A,A+H]$ cuando $A\ge H$ y $\log H\ge8$. | [Cuadrado de criba](research/packets/criba_cuadrado/alcance.md) y [masa](research/packets/masa_criba/alcance.md) |
| B-248 y B-249 | Con $P=n^F$ dan $g(F,a)>n^2/(2\cdot10^{10}P^3)$ y $n/P^3>n^{-\delta}/4\,000\,000$ para todo $n$ grande. | [Huecos](research/packets/franja_movil/alcance.md) y [escala](research/packets/precio_movil/alcance.md) |
| B-250 y B-251 | Manteniendo las clases al incorporar los nuevos primos, bajar $3V/2$ el corte cuesta a lo sumo $960nV$ en la ventana utilizada. | [Criba](research/packets/franja_cribada/alcance.md) y [transferencia](research/packets/escala_movil/alcance.md) |
| B-252 | La cuenta inicial excede $1000nV$. Después del cambio de corte quedan más de $40nV$ huecos. | [Prueba](research/packets/potencia_limite/informe.md) y [lectura independiente](research/statement_checks/lectura28b/contraste.md) |

El umbral de $n$ precede a la elección de las clases. Las condiciones auxiliares de la demostración se prueban dentro de la cadena. La variante que usa una cota sobre ternas queda disponible como [implicación distinta](EdgeTrim.lean).

## 3. Qué resuelve el método de las copias

En una franja $(P,2P]$ con $P\ge2$ y $n<P^3$ se eligen $s$ primos y una clase por cada uno. Si $x_i$ es el número de las clases que contienen a $i$ y $K=\lceil n/P^2\rceil$, [B-253](research/packets/copias_filas/alcance.md) da por escrito
$$
 \sum_{i=1}^n x_i(x_i-1)\min((x_i-2)_+,2K)\le24s^2\sqrt{sK}.
$$
Se usan $K$ traslaciones de las filas de parejas. Los factores comunes que dependen de la segunda coordenada permiten reducir el grado del polinomio auxiliar. El [dictamen independiente](research/reviews/lectura_copias/informe.md) distingue dichos factores de los que aparecen solo en una relación y comprueba la aplicación a la franja completa.

La sustitución escrita en la interfaz de Lean proporciona una prueba alternativa de la escala $n^{-\delta/2}/\sqrt{\log n}$. [B-228](research/packets/brecha_entera/alcance.md) y [B-241](research/packets/curvatura/alcance.md) ya daban coeficientes mejores. En particular B-241 permite la potencia $0{,}067$ con $\log n\ge1000$.

**Límite del método.** La [interfaz de ternas](EdgeTrim.lean) exige $L\ge n$ y $2\cdot10^{13}VP^3L\le ns^3$. Incluso si el recuento de ternas se anulara, el margen de esa aplicación sería como máximo $(s/P)^3/(2\cdot10^{13})$, que tiende a cero. Para romper $1/e$ se prioriza controlar la concentración de los cruces en franjas de exponentes fijos.

## 4. Cuánto desperdicio se necesita

Si $D(x)$ es el grado total y $W=\sum_x(D(x)-1)_+$, toda cobertura en el corte $c$ exige $W/n\le-\log c-1+o(1)$. Un sitio cubierto cien veces da 4.950 parejas pero desperdicia solo 99 incidencias. Conseguir $W/n$ separado de cero en una franja fija por encima de $1/e$ excluiría una sucesión crítica. Para $0{,}36$ hace falta superar $0{,}02165124753198\ldots$ con margen fijo en el corte correspondiente.

El [contraste de los cálculos de B-238](research/packets/opus_superior/contraste.md) corrige la comparación entre cortes y las constantes del [original de Claude Code](research/packets/opus_superior/informe.md). Para dos franjas a lados opuestos de $\sqrt n$ y todos los productos a lo sumo $n$, el supremo de la masa límite de cruces es
$$
 M(c)=\max_{c\le x\le1/2}\log(x/c)\log(2-2x).
$$

| Inicio $c$ | Máximo de cruces por entero | Exceso necesario para excluir ese corte |
|---|---:|---:|
| $1/e$ | 0,020495712948… | cualquier margen fijo positivo |
| $0{,}36$ | 0,023283860770… | más de 0,02165124753198… con margen fijo |

Por tanto, el rectángulo de $0{,}36$ sí contiene suficiente masa potencial. Falta impedir que se concentre en pocos enteros. Si se usan todos los productos admisibles, el dominio de exponentes es triangular y la masa aumenta. Queda abierta la conversión de esa masa en pérdida.

El [dictamen sobre B-238](research/reviews/lectura_superior/informe.md) confirma el [cálculo corregido](research/packets/opus_superior/alcance.md). A corte $0{,}36$ la masa triangular es $0{,}044419408702\ldots$ por entero. La mitad de esa cifra supera el exceso disponible en más de $0{,}000558456819$. Si $J_x$ cuenta las parejas de ese triángulo que inciden en $x$, toda sucesión que deje $o(n)$ huecos en dicho corte debe tener
$$
 \sum_{x=1}^n\big(J_x-2(D(x)-1)_+\big)_+>0{,}001116913638\,n
$$
para $n$ suficientemente grande. Es una exigencia de concentración. La [región más estrecha de la ronda 6](concentracion/ronda6/r6_tres_altos.md) ya utilizaba ese residual. La restricción a cubrir en el corte crítico exigiría hipótesis adicionales para deducir algo en $0{,}36$.

## 5. Prioridad de la ronda siguiente

El objetivo inmediato es excluir que $W=o(n)$ en una banda por encima de $1/e$ o en una sucesión de casi coberturas críticas. Se investigan la posición de los armónicos, las traslaciones de las clases, los saltos por dos primos, la necesidad de compartir una misma lista de clases entre muchas filas y las progresiones completas de paso $pq$. La pregunta de cada agente y las fuentes de su encargo constan en el [registro de coordinación](docs/research/priority-state.json). Ninguna conclusión de esta ronda utiliza resultados pendientes de revisión.

## 6. Verificación y alcance de esta entrega

El 27 de diciembre de 2026 UTC concluyeron la [recomprobación individual de 482 módulos](research/lean/482-serial.log) y el recorrido completo de `bash verificar.sh`. La [auditoría](AUDITORIA.md) contó 2.310 teoremas públicos. Los únicos axiomas consignados fueron `Classical.choice`, `Quot.sound` y `propext`. La interpretación de los enunciados se revisó aparte del control del núcleo. El [cuaderno](Erdos688.ipynb) contiene 282 celdas, con 140 celdas de código ejecutadas.

Pasaron 161 controles de autor, 79 de revisión, las ocho pruebas de coordinación y las comprobaciones de archivos, referencias y huellas. En el primer recorrido, dos pruebas negativas deliberadas escribían por la salida de error. Se ajustó el [lector de la batería](scripts/test_reviews.py) a esos dos programas, sin relajar el diagnóstico ni el código de salida exigidos, y se repitió la verificación completa. El control de referencias se repitió una vez añadido este resumen.

El estado matemático de esta entrega es el 86. Los ensayos de [B-257](research/packets/giros_comunes/informe.md), [B-258](research/packets/paseo_doble/informe.md) y [B-259](research/packets/espectro_farey/informe.md) se incluyen como trabajo preliminar de la ronda siguiente. En el §5 de B-259, la identidad de normalización que debe usarse es $\mathbb E[1_H D^2]=s^2+w+\mathbb E[1_H]+O(\rho)$, pues $1_H D^2=D(D-1)+(D-1)_++1_H$ para $H=\{D\ge2\}$. Se preserva el límite. El [registro de B-254](research/packets/fable_via/resultado.md) documenta un encargo suspendido y una búsqueda finita que no interviene en la prueba de esta ronda.
