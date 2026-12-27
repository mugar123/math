# B-317 · Revisión de la exclusión por niveles hasta 630

**Dictamen favorable** a los tres enunciados de [PriceMore](../../../PriceMore.lean) en las fuentes identificadas abajo. El control de autor aislado tiene una limitación reproducible al leer los límites entre tablas. El texto integrado y la prueba en Lean conservan la asociación correcta de todas las filas.

* `no_seven_630` excluye toda cobertura desde el primo 7 para $1\le n\le630$.
* `exact_239_630` y `split_239_630` dan, para $239\le n\le630$ y todo real $c$,
  $$\varepsilon_n=\frac{\log 5}{\log n},\qquad
  \operatorname{Erdos688Prop}(n,c)\iff c<\frac{\log 5}{\log n}.$$
  Estos 392 tamaños incluyen los 32 de 599 a 630 que se incorporan a la prueba formal. El resultado finito escrito de [B-312](../../packets/arbol_grande/alcance.md) llega más lejos. Aquí no se decide $n=631$ ni se cambia la cota asintótica del #688.

Revisión independiente por IA de OpenAI Codex como `lectura_arbol317`, lote 206, 27 de diciembre de 2026 UTC. Autor de [B-317](../../packets/arbol_bits/informe.md), el orquestador como `arbol_bits`, lote 201. Mi primer ensayo fue buscar una fase de un hijo que no pudiera justificarse con su padre o con una hoja de la tabla correcta. Fijé como condición para avalar el resultado reconstruir el paso de nivel para **todo** vector de clases, comparar las dos representaciones de las fases en todos los niveles y comprobar la unión de intervalos y el extremo estricto. Una sola fase pendiente o una exclusión de precio insuficiente usada en el cierre habría detenido esa deducción.

## 1. Por qué la exclusión sobrevive al cambio de nivel

En [PriceWindow](../../../PriceWindow.lean), $\operatorname{Local}(n,A,[],P)$ exige que cada sitio de $[1,n]$ pertenezca a la clase $A(t)$ de algún módulo $t$ de $P$. **La función $A$ se elige antes de recorrer los sitios.** En esta condición local se permite una lista mayor que la disponible en $n$. Una elección en [Feasible](../../../CoverMask.lean) con corte inclusivo $q$ sirve localmente con la misma función si $n\le r$ y $P$ contiene cada primo de $[q,r]$. Es la dirección de `local_of_feasible` que requiere la negación final.

Sean $F$ la lista del prefijo, $S$ su periodo y $z$ el acumulador. En [PriceLift](../../../PriceLift.lean), `Ban n S P F z` prohíbe, para cada $A$ local y todo $j<S$ tal que $A(t)\equiv j\pmod t$ en $F$, que esté encendido el bit $j$ de $z$. No impone nada a los índices $j\ge S$. Tampoco afirma la existencia de una cobertura para ningún cero.

1. **Filas.** `ban_rows` conserva $P=F\mathbin{+\!+}R$. Desplegar `Local` da la hipótesis de `strikes_ok` en [PriceCover](../../../PriceCover.lean). La condición $b\le n$ coloca las dos orientaciones de cada ventana dentro de $[1,n]$. El periodo es múltiplo de cada módulo del prefijo.
2. **Repetición.** Para $S>0$, el paso $k\mapsto k+1$ de `spread` sitúa $z\bmod 2^S$ en los índices inferiores a $S$ y desplaza el resultado anterior $S$ bits. Si se enciende $j<S$, proviene de $z$ en $j$. Para $j\ge S$ se reduce a $j-S$, con el mismo resto módulo $S$. La base cero no enciende nada. Así `spread_ok` solo necesita la implicación del hijo al padre, incluso si no se da $j<kS$. Para $S=0$ la máscara es siempre cero.
3. **Congruencia.** En `ban_parent`, de $A(t)\equiv j\pmod t$ para el prefijo ampliado resulta para cada $t\in F$
   $$A(t)\equiv j\equiv (j\bmod S)\pmod t,$$
   pues $t\mid S$. Se aplica el mismo `Ban` anterior en $j\bmod S<S$ y a la misma prueba local. El lema no necesita que el nuevo módulo $p$ sea coprimo con $S$. En los datos sí lo es, lo que permite comprobar la extensión asignando una a una las $p$ clases del nuevo primo.
4. **Unión y cierre.** `ban_union` usa una disyunción de bits con $n,S,P,F$ idénticos. En `ban_close`, [Prefix.phase](../../../PricePrime.lean) aplica el teorema chino a los **primos distintos** del prefijo y reduce el representante módulo $S$. Basta que todos dividan $S>0$. Para su fase $j<S$, la igualdad $z\bmod 2^S=2^S-1$ garantiza el bit prohibido. Esto contradice la hipótesis local obtenida de la cobertura.

Dos fallos de posibles variantes se ven ya en $n=5$. Con los primos $2,3$ no se cubre, como se comprueba en las seis elecciones. Al admitir también el 5, las clases $1,2,4$ respectivamente cubren los cinco sitios. Su fase para $2,3$ es $5\bmod6$. Cambiar la lista total a mitad de la deducción podría por tanto trasladar una exclusión falsa. Incluso con la lista grande fija, para $F=[2]$, $S=2$ y $z=8$ vale `Ban` por tener apagados los dos bits inferiores. Repetir $8$ sin recortarlo, con desplazamientos $0,2,4$, encendería el bit 5, en contradicción con esa cobertura. El valor correcto de `spread 2 8 3` es cero.

## 2. Qué paga cada hoja

Leí las pruebas de [PricePack](../../../PricePack.lean), [PriceCyclic](../../../PriceCyclic.lean), [PriceOrder](../../../PriceOrder.lean), [PricePrime](../../../PricePrime.lean), [PriceLeaf](../../../PriceLeaf.lean), [PriceWindow](../../../PriceWindow.lean) y [PriceCover](../../../PriceCover.lean). La condición que entra en `ban_rows` se reconstruye así.

En una fila $(m,z,a,C)$ la cifra $i$ de $z$ en base $B=2^{32}$, recortada a los 20 bits bajos, da $w_{i+1}$. Para $m<2048$ la suma $W$ es menor que $G=2^{31}$. Reducir el entero enmascarado módulo $B^t-1$ reúne índices congruentes módulo $t>0$. Cada carga es menor que $G$, así que no hay acarreos y el resultado es estrictamente menor que el módulo. Para $t=1$ se obtiene $W$. Una cota $c_t<G$ leída en el orden de $R$ se comprueba restando cada carga de $G+c_t<B$. No hay préstamos, y conservar el bit de $G$ exige que la carga sea a lo sumo $c_t$. En el prefijo se exige peso nulo en la clase de índice $(a+t-1)\bmod t$.

Cuando $m\le b$ y $a<S$, un bit de `struck` debe proceder de una hoja válida y de una de las dos tiras de longitud $b-m+1$. Para algún $0\le h\le b-m$ la fase será $a+h$ o $m+1-a+h$ módulo $S$. El código agrega $S$ antes de la resta en naturales. Al llevar $x=1,\ldots,m$ a $x+h$ o $m+1-x+h$, cada acierto del prefijo recae sobre peso cero. Los índices enviados a una clase de cualquier otro primo son congruentes entre sí. Por tanto una cobertura exigiría
$$W\le\sum_{t\in R}\sum_{x\text{ acertado por }t}w_x
       \le\sum_{t\in R}c_t<W.$$
Los solapamientos solo aumentan el primer pago. Si falla el test de precio, la hoja no enciende ningún bit. Lean necesita cotas suficientes. Los datos satisfacen además que cada una es el máximo exacto.

## 3. Los seis árboles y su unión con el tramo anterior

En [PriceBranch](../../../PriceBranch.lean) leí las pruebas de las seis exclusiones y procesé programáticamente las 2876 líneas, incluidas las 2660 entradas hexadecimales. Cada prueba comprueba `Complete 7 r` con `complete_of_check`. Un primo pasa todas las divisiones hasta $\min(k,p-2)+1$, así que el filtro no lo pierde. Verifiqué también por criba que las seis listas totales y las 32 sublistas coinciden exactamente con los primos requeridos en orden. En cada nivel $F\mathbin{+\!+}R$ es la misma lista total, $F$ amplía la anterior en el nuevo primo, y $S$ es el producto correspondiente. Las aplicaciones de `ban_parent` y `ban_union` enlazan justamente esos términos. Las comprobaciones grandes usan `decide +kernel`.

El [control independiente](control.py) lee cada tabla por su nombre y compara cada ancla y cada peso con [los datos de B-309](../../packets/ramas_cortas/datos.json.xz). Comparé dos cálculos de las fases. Por un lado reconstruyo las máscaras de las ventanas y la recurrencia de `spread`. Por el otro, para cada fase pendiente $u$ y cada clase nueva $d$ calculo el representante
$$u+S\big((d-u)S^{-1}\bmod p\big).$$
Aquí $S$ es el periodo anterior. Quito traslaciones $a+h$ y sus reflejos en el intervalo completo $b+1-(a+h)$. Este segundo conjunto recorre los desplazamientos de la hoja en orden inverso. Antes y después de cada nivel compruebo que ningún pendiente está marcado y que los dos cardinales suman el nuevo periodo. Se cuentan 36 209 extensiones y 14 bits altos sumados tras las uniones. Solo los bits inferiores se propagan.

| Tamaños | Pendientes tras 13, 17, 19, 23 en los niveles usados | Fases finales | Con una sola hoja |
|---|---|---:|---:|
| 599–600 | 13, 0 | 17 017 | 16 557 |
| 601–606 | 125, 0 | 17 017 | 16 669 |
| 607–612 | 173, 0 | 17 017 | 16 783 |
| 613–616 | 237, 15, 0 | 323 323 | 316 077 |
| 617–618 | 373, 73, 0 | 323 323 | 319 095 |
| 619–630 | 601, 135, 4, 0 | 7 436 429 | 7 059 999 |

El mínimo del margen es 1 en los 16 niveles. En el último bloque, las fases $307,309,311,313$ tras el 19 dan 92 extensiones. Las 25 hojas del 23 excluyen las 92. En el primero, el centro 300 llega con sus 17 clases al segundo nivel. Recalculé el [testigo fraccionario](../../packets/tabla_fija/barrera.json) de 599. Sobre los 430 sitios libres quedan 2 296 780 unidades de demanda frente a 2 300 235 disponibles. Cada unidad libre se puede dirigir a cualquier sitio pendiente. Por promedio, un precio no negativo sobre esos sitios no puede separar esa mezcla al nivel del 13. El árbol fija una clase **entera** del 17 antes de volver a cobrar máximos.

[PriceExact](../../../PriceExact.lean) trata $1\le n<7$ por el sitio 1 y reúne las 28 exclusiones de [PriceBlocks](../../../PriceBlocks.lean) hasta 598. Comprobé los intervalos y las huellas heredadas de [B-311](../../packets/precios_bits/alcance.md). Para esos 680 certificados reutilizo la revisión aritmética anterior. `no_seven_630` invoca esa negación y los seis intervalos sucesivos sin huecos. En cero la cobertura sería vacía. Para la existencia revisé en [CoverData](../../../CoverData.lean) los 72 testigos, sus primos y las posiciones hasta cada extremo derecho. Cada lista usa solo primos hasta su extremo izquierdo. La restricción y `join5` dan toda la unión de 239 a 682.

En [RealBridge](../../../RealBridge.lean) el supremo se toma sobre los reales. Para $n>1$ toda cobertura a exponente $c$ todavía sirve a un exponente estrictamente intermedio entre $c$ y $\log_n(\lfloor n^c\rfloor+1)$. Esta es la razón de `admissible_lt_sup`. En [CoverCut](../../../CoverCut.lean), `exact_five` usa la cobertura desde el 5 para todos los exponentes inferiores al umbral y transforma la exclusión desde el 7 en la exclusión desde 6 porque 6 es compuesto. La equivalencia general que pide exponente no negativo se aplica en $\log_n5$. En la recíproca de `split_239_630`, el testigo desde 5 sirve también para $c\le0$. Directamente, si $n^c\ge5$, cada primo testigo cumpliría $p\ge7$. Se excluye así la igualdad en el extremo. Limitar el supremo a exponentes positivos daría aquí el mismo valor.

## 4. Falsación del control aislado y sensibilidad de los datos

Moví **solo en memoria** la fila 116 de `table600p13` a la cabeza de `table600p17`. Siguen idénticos los 2660 literales en su orden global y todas las listas de primos. El [verificador de autor](../../packets/arbol_bits/verificar.py) extrae la secuencia completa de literales y obtiene sus fronteras del archivo de B-309. Cargué ese programa mediante `runpy.run_path` y suministré el texto alterado a su única lectura de texto con `unittest.mock.patch.object(Path, "read_text", return_value=moved)`. Su `main()` aún devolvió 0 y `CONTROL_OK 6 16 2660 1616275 281125 599..630`.

La fila tiene $a=800$, $m=589$ y peso 493 en su clase módulo 17. En la tabla nueva no pasaría el test del prefijo. Al quitarla de la antigua sobreviven además 800 y 801. Tras las demás hojas quedan exactamente las 34 fases $800+1001k,801+1001k$, con $0\le k<17$. Es un fallo del control aislado sobre la variante. El [generador](../../packets/arbol_bits/generacion/generar.py) compara el texto completo y el cierre en Lean sí emplea las tablas tal como están declaradas. En el original todas las fronteras son correctas. Mi `--self-test` reproduce la alteración sin importar el programa de autor, comprueba los 34 casos y exige el rechazo por tamaño de tabla.

**Cálculo adicional del revisor, separado del dictamen.** Con los mismos bloques, niveles, asignación de hojas y ventanas, 2651 de las 2660 filas son necesarias y bastan. El control guarda una cuenta por fase, repite el vector anterior $p$ veces al ampliar el periodo y suma uno por cada hoja nueva en cada fase que descarta, quitando duplicaciones dentro de la propia hoja. Por inducción, la cuenta final es el número de hojas distintas que excluyen esa elección, incluyendo a los padres. De las 8 134 126 fases finales sumadas por bloque, 7 745 180 tienen una sola hoja y 388 946 tienen dos.

Para una fila en periodo $S$ examino, por cada marca $u$, todas las posiciones finales $u+kS$. Si alguna cuenta vale uno, retirar la fila rompe el cierre. Solo las siguientes nueve carecen de tal testigo, con índices desde uno.

| Tabla | Filas |
|---|---|
| `table606p13` | 1, 2 |
| `table616p13` | 1, 5, 126, 127 |
| `table630p13` | 25 |
| `table630p17` | 2 |
| `table630p19` | 2 |

Poder retirar filas de una en una no garantiza poder quitarlas juntas. Repetí la enumeración CRT sin las nueve simultáneamente y todas las ramas se cerraron. La prueba adversaria incluye dos filas de marcas idénticas cuya supresión conjunta sí falla. La minimalidad calculada es únicamente por eliminación dentro de estas tablas. No excluye otros certificados más cortos ni forma parte de los teoremas.

## 5. Alcance y reproducción

Copia local `r20/lectura_arbol317`, cabeza `0d086f52bb8aec882aa90512636fcdc38eefd397`, base `58110239cb32cab4ad254cb4c083f6b8d12f02c4`, estado 125, prioridad 14 y catálogo 258. No había remoto configurado. Cotejé los 14 SHA-256 de la ficha y los seis del relevo de productor en el [catálogo](../../../docs/research/priority-state.json). Desde la integración `32d52c707f4d97fca254897205f9b505f26e81b0` solo cambiaron en mi copia el catálogo, el recibo y la integración del control de autor. En `main` hasta `70a3e6216c8b665d8028212172b59d458c6e6dce`, versiones 126/14/260, seguían idénticos los módulos y datos matemáticos examinados.

Consulté el procedimiento, el estado, el obstáculo, las fuentes y relevos de la ficha, los informes de B-307, B-309, B-310 y B-311 y la [nota de antecedentes](../../prior_work/parciales-27.md). El crédito por los pesos y árboles corresponde a los antecedentes de David Balsa, Juan Beltran y Nicolas Fernando Martini. Las variantes de 240 y 250 parten de testigos de Beltran según [B-307](../../packets/tabla_fija/informe.md). Los datos del árbol son de B-309. La lectura de B-312 fue parcial, para el relevo. No repetí la búsqueda, consultas externas ni una auditoría de Mathlib.

El proyecto fija Lean 4.36.0. **No ejecuté Lean.** Cotejé las firmas, las 14 consultas de axiomas en `tree_audit.log` y sus entradas en [la compuerta](../../lean/compuerta.sh). `spread_ok`, `ban_parent` y `ban_union` dependen de `propext` y `Quot.sound`. Los otros once teoremas añaden `Classical.choice`. No aparece ningún axioma de evaluación nativa. El registro `tree317.log` está vacío y por sí solo no demuestra éxito. En `tree_build.log` constan los tres módulos construidos y la terminación satisfactoria de 4190 trabajos, con avisos de importaciones en dependencias anteriores. Los tres registros son del orquestador, en el directorio de trabajo de la ronda 20. Quedan a su cargo la reproducción global y la decisión de estado.

El control propio usa Python 3.12.14 y biblioteca estándar. Para las 281 125 cotas suma filas consecutivas de $p$ cifras mediante enteros, con una última fila posiblemente incompleta. Usa 16 bits en 2619 hojas cuando $\lceil m/\min R\rceil \max_x w_x$ es inferior a $2^{15}$. En las otras 41 usa 32 bits con $W<2^{31}$. Así las sumas por columna no alcanzan media base. La prueba de las guardas exige éxito para $t$ y fallo al restar una unidad más en cada columna, lo que detecta incluso una cota demasiado alta. En `--completo` repite todo máximo con los pesos sin empaquetar. Si $p\ge m$ basta el mayor peso, si $2p\ge m>p$ basta contrastarlo con las parejas a distancia $p$, y en los demás casos se suman columnas con relleno cero.

Ejecuté los controles propios desde la raíz con los cuatro juegos de opciones, también con `python3 -O`, bajo un límite de espacio de direcciones de 2 GiB. Las dos ejecuciones ordinarias tardaron 4,365 y 3,736 segundos, las completas 7,335 y 9,987 segundos. Máximo registrado de 148 348 KiB. Las positivas terminaron con 0 y las negativas con 10, solo con salida estándar. También ejecuté el generador de autor sin escritura y su verificador optimizado en ambos sentidos.

~~~sh
python3 research/reviews/lectura_arbol317/control.py
python3 research/reviews/lectura_arbol317/control.py --self-test
python3 research/reviews/lectura_arbol317/control.py --completo
python3 research/reviews/lectura_arbol317/control.py --completo --self-test
python3 -B research/packets/arbol_bits/generacion/generar.py
python3 -B -O research/packets/arbol_bits/verificar.py
python3 -B -O research/packets/arbol_bits/verificar.py --self-test
python3 -B tools/verification/packet_gate.py lint-verifier research/reviews/lectura_arbol317/control.py --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

~~~text
CONTROL_OK 2660 1616275 281125 36209 14 2651 7745180 599..630
VIOLATION: 12 alteraciones detectadas, 34 fases en la tabla alterada
~~~

Los enteros positivos indican hojas, pesos, máximos, extensiones, bits altos, filas indispensables y fases exclusivas. El análisis estático del control no dio errores ni avisos. El control de espacios pasó y el de archivos públicos dio `2859 archivos, 503 módulos, 297 lemas y objetivos, 178 investigaciones y 5 reservas. Control local OK.`

SHA-256 de los módulos nuevos, entradas de datos, programa de revisión y registros.

~~~text
b2fccb98e5bc1ac2c33346326dcec7d6c7ada99ed53626d3c02d7f65b8c3ccb9  PriceLift.lean
5969fdb6b303298a17c48fe3bb6b20d6ee3366fc7bfb33007381824169a59c83  PriceBranch.lean
9d479db4e04278f7135449a9af9f5266551ec965427c26035de96f6b245f7cb4  PriceMore.lean
21396240003973c920442a2b76f1f241fcb71b3bd221b2b58277d8d22a7abe33  research/packets/ramas_cortas/datos.json.xz
f00a83f98c716ed3275d6085a73cdddacaf209655d9f150ef0ac703a0445765a  research/packets/tabla_fija/barrera.json
647c67fd74f8335e87c2c8a8ddd0105d86526ebfbf3e9c6812011a9a0f252c18  research/reviews/lectura_arbol317/control.py
2ec991cece84935685065b674f2c6a11f1de404966754ed317bb4a38e4904885  tree_audit.log
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  tree317.log
59dd5bf0beaf0f6b478d27e317a037318994f266bdffec7d9d387f7ad6676e9e  tree_build.log
~~~

**Siguiente paso.** Conservar en la regresión el ensayo de la frontera entre tablas. Para la extensión de B-312 conviene probar primero que una lista de excepciones $E$ contiene la fase de toda cobertura y que sus extensiones se encuentran entre $u+kS$ con $u\in E$, $0\le k<p$. Contrastar ese lema con las cuatro excepciones del 19 y las 92 extensiones por el 23 antes de abordar los recortes de las ventanas de B-312.
