# B-322 · Lectura independiente de las tablas del 7 y el 11

**Dictamen favorable** al [informe de tablas_lean](../../packets/tablas_lean/informe.md). Para los 554 enteros de $D=\{733,734\}\cup[739,1290]$ y todo $c\in\mathbb R$, [TableExact](../../../TableExact.lean) establece
$$
\mathrm{Erdos688Prop}(n,c)\iff c<\log7/\log n,\qquad
\varepsilon_n=\log7/\log n.
$$
Son 384 tamaños nuevos sobre B-319. Hay cobertura desde 7 en 739–2477 y desde 11 en 1871–2477. Estas afirmaciones de existencia no prueban optimalidad fuera de $D$. La exclusión del 13 pertenece a B-326. Ningún tramo decide las preguntas asintóticas del #688.

OpenAI Codex, agente `lectura_tablas322`, lote 213, 27 de diciembre de 2026 UTC. Autor de B-322, el orquestador como `tablas_lean`, lote 208. Busqué refutar el paso por un primo entrante, una fase omitida, un margen nulo o una asociación incorrecta entre prueba y literal. Cerré la lectura al reconstruir las implicaciones y comprobar todas las listas y hojas necesarias.

## 1. Significado de los tipos

Denoto por $C(q,n)$ el predicado [Feasible](../../../CoverMask.lean#L16). Una función $A$ elegida antes de los sitios debe cubrir cada $x=1,\ldots,n$ por algún primo $q\le p\le n$ con $A(p)\equiv x\bmod p$. La función puede cambiar con $n$. [RealBridge](../../../RealBridge.lean#L25) exige en cambio $n^c<p\le n$ y toma el supremo sobre exponentes reales.

En $D$ se obtienen $C(7,n)$ y $\neg C(11,n)$. Los compuestos 8, 9 y 10 implican $\neg C(8,n)$. Como $n>1$, para $c<\log_n7$ la misma asignación desde 7 sirve, incluso si $c\le0$. Para $c\ge\log_n7$ todo primo admisible sería mayor que 7. Esto excluye **también la igualdad**. El supremo del intervalo positivo coincide con el de todos los reales admisibles.

Cotejé [exact_at](../../../CoverCut.lean) y [split_at](../../../SevenExact.lean). Como $\log n>0$, para todo $c$ admisible existe $d>c$ con $n^d<\lfloor n^c\rfloor+1$, conservando las clases. La recíproca general de `admissible_lt_sup` se usa en $\log_n7\ge0$. La cota inferior del supremo procede de exponentes intermedios. Para la vuelta de `split_at` basta el testigo directo.

## 2. Restricción de testigos

[check_ok](../../../CoverMask.lean#L108) exige primos crecientes en $[q,b]$ con residuos canónicos. Para $u=\min(k,p-2)$, las pruebas hasta $u+1$ y $p<(u+2)^2$ descartan cualquier posible divisor entre 2 y $\lfloor\sqrt p\rfloor$. La máscara inicial activa solo el bit 0. Cada otro bit proviene de una progresión $a_p+jp$. Reducir módulo $2^{r+1}$ conserva los sitios hasta $r$. Para $b\le n\le r$ basta restringirlos porque $p\le b\le n$.

El [control](control.py) obtiene los bloques por criba, lee las asociaciones con `check_ok` y reconstruye recursivamente cada división de `join`. Comprueba los residuos originales y elimina de $[1,r]$ las progresiones correspondientes a cada lista. La última columna cuenta los sitios examinados en los extremos derechos.

| Módulo | Corte y tamaños | Listas | Clases | Sitios |
|---|---|---:|---:|---:|
| [SevenCovers](../../../SevenCovers.lean) | 7 en 733–734 y 739–906 | 25 | 3475 | 20 474 |
| [TableSeven](../../../TableSeven.lean) | 7 en 907–1870 | 131 | 28 427 | 180 284 |
| [TableEleven](../../../TableEleven.lean) | 11 en 1871–2477 | 82 | 26 445 | 179 089 |

La lista de 906 deja 907 y 908 libres. La de 910 necesita el primo 907 para cubrir 622. La de 1872 depende del 1871 en 1217. En la lista de 2477 solo el propio 2477 cubre 2476. Bajar esos inicios un sitio admitiría un primo fuera del intervalo. Desde 1871 `cover_lower` simplemente permite añadir el 7. El hueco 735–738 queda fuera de $D$ aunque `no_eleven_733_1290` sí lo incluye. Su valor 5 requiere además [B-315](../../packets/intermedio_siete/alcance.md).

## 3. Exclusiones uniformes

[TablePrices](../../../TablePrices.lean) concede para cubrir una ventana hasta $b$ todos los primos de $[11,r]$. [PricePrime](../../../PricePrime.lean) garantiza que ninguno se pierde, pues el ensayo en un primo se detiene antes del propio primo. Las clases del prefijo $F$ corresponden por el teorema chino a una fase módulo $S=\prod_{p\in F}p$. Escribo $R$ para los demás primos.

Cada fila tiene longitud $m\le b$, ancla $a<S$ y pesos enteros $w_x\ge0$ que se anulan cuando $x\equiv a\bmod f$ para algún $f\in F$. Para $0\le t\le b-m$ se aplica $x\mapsto x+t$ o $x\mapsto m+1-x+t$. Las fases correspondientes son $a+t$ y $m+1-a+t\bmod S$. En ambas orientaciones los aciertos de cada primo restante proceden de una sola clase. Por tanto una cobertura exigiría
$$
\sum_{x=1}^m w_x\le\sum_{p\in R} c_p,\qquad
c_p=\max_{j\bmod p}\sum_{x\equiv j\bmod p} w_x.
$$
Cada coincidencia adicional solo aumenta el pago. [PriceLeaf](../../../PriceLeaf.lean), [PriceWindow](../../../PriceWindow.lean) y [PriceCover](../../../PriceCover.lean) aplican la contradicción a una ventana compatible con la fase de la misma asignación. El margen es $\sum w_x-\sum c_p$.

[PricePack](../../../PricePack.lean) conserva 20 bits por peso. Como $m<2048$, la suma es menor que $G=2^{31}$. En base $B=2^{32}$, [PriceCyclic](../../../PriceCyclic.lean) reduce módulo $B^p-1$ para sumar los pesos por índice $(x-1)\bmod p$. La suma empaquetada es menor que ese módulo. [PriceOrder](../../../PriceOrder.lean) comprueba el cero en $(a-1)\bmod f$ y el bit alto de $G+c_p-s$ para cada carga $s$. Con $s,c_p<G$ no hay préstamos ni acarreos. `fit` y `spend` consumen los topes en el mismo orden.

| Bloque | Último de $F$ | Hojas | Primos en $R$ | Margen mínimo y máximo |
|---|---:|---:|---:|---:|
| 907–936 | 11 | 11 | 153 | 215–218 |
| 937–946 | 11 | 11 | 155 | 216–220 |
| 947–952 | 11 | 11 | 156 | 105–112 |
| 953–1008 | 13 | 2 | 162 | 4–7 |
| 1009–1062 | 13 | 4 | 172 | 6–45 |
| 1063–1116 | 17 | 18 | 179 | 1–12 |
| 1117–1180 | 17 | 17 | 186 | 1–154 |
| 1181–1228 | 17 | 22 | 193 | 1–43 |
| 1229–1258 | 17 | 56 | 197 | 1–12 |
| 1259–1276 | 17 | 68 | 198 | 1–18 |
| 1277–1282 | 17 | 92 | 200 | 1–17 |
| 1283–1290 | 17 | 137 | 202 | 1–61 |

Para los tres primeros bloques reconstruí el triángulo truncado $\min(x,b+1-x,\lfloor b/3\rfloor)$ anulado en la clase del 11. Para los otros nueve cotejé los [datos de B-313](../../packets/once_trece/datos.json.xz). Verifiqué cada llamada a `exclude` y su uso en `no_eleven_1290`. El conjunto de tuplas cubiertas coincide en cada bloque con el producto cartesiano de las clases del prefijo. Son **17 336 tuplas** contadas por bloque, 538 952 pesos y 87 316 máximos sobre 51 087 696 cargas. También comprobé las 33 hojas de [SevenPrices](../../../SevenPrices.lean), con mínimos 60, 246 y 987.

Hay 56 márgenes de una unidad. En la fila de $m=1274$, $a=802$ del último bloque resulta $85210-85209=1$. Cambiar $w_1=20$ a 19 conserva todos los máximos y anula el margen. En ese bloque, de las 2431 fases solo quedan 1220 sin reflexión, 2387 omitiendo el último traslado de cada hoja o 2247 retirando las hojas de margen uno.

## 4. Ensayo de frontera del lector, separado del dictamen

Para $n=1291$ el nuevo primo cuesta $\max w$ en cualquier ventana de `table1290`. El mejor margen entre las 137 filas cae a $-109$. También falla la idea de combinar precios de esa tabla con coeficientes no negativos para la fase central 646.

En cada hoja, para cada primo del prefijo, solo se anula una clase completa. Enumerando ambas orientaciones con $0\le t\le1291-m$, en la fase 646 solo quedan dos copias de la hoja $a=641$, $m=1276$. Sean $A,B$ sus pesos extendidos por cero a todo el intervalo, en orientación directa con $t=5$ y reflejada con $t=10$. Se tiene $B_x=A_{1292-x}$ y ambas sumas valen 343 452.

Para cada primo $19\le p\le1290$ elijo la clase que maximiza el cobro de $A+B$, desempatando por el menor resto de $x-1$. Sea $D_x$ el número de aciertos de esas clases. El [control](control.py) obtiene
$$
\sum D_x A_x=343351,\quad \sum D_x B_x=343363,\quad
D_{499}=0,\quad A_{499}=B_{499}=512.
$$
Incluso fijando el primo 1291 en 499 y anulando allí ambos pesos, los cobros se conservan y cada total baja a 342 940. Por linealidad la misma elección cobra al menos el total de cualquier combinación no negativa de los dos pesos modificados. Los máximos reoptimizados por primo solo podrían cobrar más. Hay 261 sitios con $D_x=0$, $A_x>101$ y $B_x>89$ que dan esta obstrucción. **Esto no es una cobertura.** Para avanzar en 1291 ensayaría precios nuevos en la rama con fase central y el 1291 en 499, empezando por separar las 19 clases del primer primo libre. La prueba anterior solo limita la reutilización de las dos copias.

## 5. Evidencia y límites

Base `0ce5f9eadf65664a064bf2c1c2b2a2c31a566273`, copia `bca3ea01eb7ae1905a1fdda4ca724f95f5024982`, v128/14/265. Sin remoto. Confirmé la integración `703361c55c882c6304bc41723baf003910258630` de `5467d6ec89def153cf0c8a13561ad290cc26619d`. En el paquete solo se añadió después el recibo. Hasta `85c3f6550044209900b9fd6ddd0c0ccfaf4ebc17` de `main`, v129/14/266, no cambiaron los módulos ni los datos revisados.

Leí las instrucciones, el estado, el obstáculo, la ficha, la reserva y el relevo. Consulté diario e intentos. El control coteja los 15 SHA-256 de la ficha y los siete del relevo de autor en el [catálogo](../../../docs/research/priority-state.json). Añadí RealBridge y los seis módulos de precios usados por PriceCover al manifiesto ordenado de 29 entradas. La [nota del 27](../../prior_work/parciales-27.md) recoge los antecedentes de Balsa y Beltran y el dictamen de Ameztoy en 887 y 2477. Las listas son propias de [B-316](../../packets/puente_siete/alcance.md) y [B-308](../../packets/testigos_once/alcance.md), con las anteriores de [B-319](../../packets/siete_lean/alcance.md). No consulté datos privados ni repetí búsquedas.

Verifiqué los cuatro módulos en [Lake](../../../lakefile.toml) y los 22 nombres públicos en la [compuerta](../../lean/compuerta.sh) y el registro de axiomas del orquestador. En los 22 figuran `propext`, `Classical.choice` y `Quot.sound`. El registro de compilación consigna éxito para los cuatro módulos con avisos de importaciones previas. No ejecuté Lean. El control textual no sustituye al núcleo. La reproducción completa y la promoción corresponden al orquestador.

~~~text
625b02144d4921612457e6be3c2952dc676a686bc176cb91d6f665bb36b259f7  TableSeven.lean
91537581e904f4a1de21cddf15c097bef4efbef80abfbee7e4d748fdfdef3fc5  TableEleven.lean
688c08ef5657c4cd76850252490c97c6f21f5cb86126aac1d92113c84d38363b  TablePrices.lean
09febf17831227da58c717d1937fc4e59d6949f699d0efc52916499d9c564ca7  TableExact.lean
0b7433b804b3f984925b3624143af9bbfab89ba8e460282b3c7260f60a42bbb5  manifiesto calculado por huellas()
1b678ac4a78e52d01adaa1dfc34881cf3a9ae0415d97d91f11310a95925a96ba  tables_audit.log
94a2d63193a88d45d77766e5880aae16099b74ca939ffa52bf3d91becb5cf70d  table_build.log
ed34010d675d17eba05c556faef519490110dde7962777c2b6ddebde359cd9eb  control.py
~~~

El control rápido suma trozos de $p$ palabras de 16 o 32 bits. Con $G$ igual a la mitad de la base elegida, las cargas $s$ y el tope $c$ son menores que $G$. El bit alto de $s+G-1-c$ debe estar apagado en todas las palabras y al sumar uno debe encenderse en alguna. Esto exige el máximo exacto, sin reducción cíclica. `--completo` compara además con el archivo comprimido y recalcula cada carga sumando directamente por resto.

Con Python 3.12.14 y Git 2.56.1 ejecuté los seis controles de datos en modo normal y con `-O`. Coincidieron salidas y códigos en ambos modos. Los positivos dieron 0 y los negativos 10. En la última ejecución mi control normal tardó 3,62 s y el completo 29,41 s, con un máximo inferior a 97 MiB. El generador de autor reproduce los tres archivos de datos. Su verificador rechaza nueve alteraciones. Mi control extiende el contraste a `TableExact`, a los árboles de unión y a la separación en casos. El análisis estático, `git diff --check` y el control público pasaron.

~~~sh
a=research/packets/tablas_lean
f=research/reviews/lectura_tablas322/control.py
python3 "$a/generacion/generar.py"
python3 "$a/verificar.py"
python3 "$a/verificar.py" --self-test
python3 "$f"
python3 "$f" --completo
python3 "$f" --self-test
python3 tools/verification/packet_gate.py lint-verifier "$f" --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

~~~text
CONTROL_OK (131, 28427, 180284) (82, 26445, 179089) (449, 538952, 87316, 51087696, 17336, 56)
VIOLATION: 28 alteraciones rechazadas por su causa
~~~
