# B-311 · Revisión del corte estricto y de los certificados de exclusión

**Dictamen favorable** a los tres enunciados del [informe de autor](../../packets/precios_bits/informe.md). Para $1\le n\le598$ no se puede cubrir desde el primo 7. Al combinar la exclusión con B-310 se obtienen, para cada entero $239\le n\le598$ y todo real $c$,

$$
\operatorname{Erdos688Prop}(n,c)\iff c<\frac{\log 5}{\log n},
\qquad \varepsilon_n=\frac{\log 5}{\log n}.
$$

El supremo queda **fuera** del conjunto de exponentes admisibles. Son los 360 valores de $L(n)=5$ de [B-307](../../packets/tabla_fija/alcance.md), ahora con la exclusión comprobada en el núcleo según los registros de autor. La conclusión es finita. No modifica la cota general $1/e$ ni resuelve las partes I y II.

Revisión independiente por IA de OpenAI Codex, agente `lectura_precios311`, lote 204, 27 de diciembre de 2026 UTC. Autor de B-311, el orquestador de Codex como `precios_bits`, lote 191. Leí el informe, la cadena de pruebas de los nueve módulos, la aplicación de B-310, los programas y los registros identificados al final. Para las 680 entradas literales usé además el [control independiente](control.py). Mi primer ensayo fue buscar una carga mal codificada o una fase sin ventana. Una sola omisión, un margen nulo o un cambio del extremo estricto habría impedido avalar la deducción. El criterio de parada era reconstruir todas las implicaciones y agotar la tabla y los controles de frontera. No ejecuté Lean.

## 1. Qué se cuantifica

En [CoverMask](../../../CoverMask.lean) escribo $C(q,n)$ para `Feasible q n`. Dado $n$, se elige una función $A:\mathbb N\to\mathbb N$ antes de considerar los sitios $1\le x\le n$. En cada sitio puede variar el primo testigo $q\le p\le n$, pero su clase es siempre $A(p)\bmod p$. La función puede variar con $n$. El [enunciado real](../../../RealBridge.lean) reemplaza $q\le p$ por $n^c<p$. Su supremo se toma sobre todos los reales.

* [`no_seven`](../../../PriceExact.lean#L11) tiene las dos premisas $1\le n\le598$ y concluye $\neg C(7,n)$. Para $1\le n<7$ basta ensayar el sitio 1. En $n=0$ la condición de cobertura sería vacía. Los 28 casos positivos desde 7 enlazan sin saltos. El solapamiento 293–310 se usa una sola vez en la división por casos.
* [`exact_239_598`](../../../PriceExact.lean#L74) aplica [`exact_five`](../../../CoverCut.lean) a esa negación y a [`cover_239_682`](../../../CoverData.lean). Comprobé los extremos de los 72 bloques de este último y las huellas ya revisadas en [B-310](../lectura_mascara310/informe.md). Reutilizo su revisión de los residuos. En esa dirección se comprueba $p\le b$ para el extremo inferior $b$ y se cubren los sitios hasta el superior. La lista ordenada de primos define una sola función al completar con ceros. Para la **exclusión** sí se permite pagar primos hasta el extremo superior aunque excedan $n$.
* [`split_239_598`](../../../PriceExact.lean#L78) admite cada $c\in\mathbb R$, incluidos cero y los negativos. Para $n>1$ y $c<\log_n 5$, el testigo de $C(5,n)$ sirve porque $n^c<5$. Si $c\ge\log_n5$, todo testigo primo superaría 5, luego sería al menos 7, pues 6 es compuesto. La misma función daría $C(7,n)$. El argumento incluye la igualdad $n^c=5$. Restringir los exponentes a los positivos conserva el supremo, pues $\log_n5>0$.

Cotejé también la vía por el supremo que usa el código. Para $n>1$ toda cobertura a un exponente $c$ sigue sirviendo a algún $d$ entre $c$ y $\log_n(\lfloor n^c\rfloor+1)$, pues todo primo testigo es al menos ese entero. Los exponentes están acotados superiormente por 1. De ahí `admissible_lt_sup`. La recíproca general `admissible_iff_lt_sup` requiere $c\ge0$ y en `successor_iff` se usa en $\log_n5$. En ese punto el corte es 6. Para deducir la cota inferior, `lower` usa exponentes intermedios. El sentido inverso de `split_239_598` usa directamente el testigo, por lo que no impone signo a $c$.

## 2. Reconstrucción de la desigualdad

En una hoja $(m,z,a,C)$ el sitio $x=i+1$ recibe el peso $u_i$ de la cifra $i$ de $Z=\operatorname{masked}(m,z)$. Escribo $B=2^{32}$, $G=2^{31}$, $U_p=1+B+\cdots+B^{p-1}$.

**[PricePack](../../../PricePack.lean) y [PriceCyclic](../../../PriceCyclic.lean).** La identidad de la suma geométrica da la máscara $(2^{20}-1)U_m$. Su conjunción binaria con $z$ deja solo los 20 bits bajos de las $m$ cifras, porque $B$ es potencia de dos. La división por $B^i$ y el resto módulo $B$ recuperan cada cifra. El resultado es menor que $B^m$, luego $Z=\sum_{i<m} B^i u_i$. Para $m<2048$ se tiene $W=\sum u_i\le2047\cdot2^{20}<G$.

Para $p>0$, defino $v_j=\sum_{i<m,\ i\equiv j\bmod p}u_i$, con $0\le j<p$. Al reducir módulo $B^p-1$, la potencia $B^i$ se sustituye por $B^{i\bmod p}$. Además

$$
0\le\sum_{j<p}B^j v_j\le (G-1)U_p < (B-1)U_p=B^p-1.
$$

Así se obtiene el resto exacto sin acarreos ni posibilidad de confundir el módulo con cero. Para $p=1$ se recupera $W$. En [PriceOrder](../../../PriceOrder.lean), si $t<G$ entonces $v_j<G\le G+t<B$. Cada cifra de $(G+t)U_p-(Z\bmod(B^p-1))$ vale $G+t-v_j$. La resta no toma prestado. Su bit de valor $G$ está activo exactamente si $v_j\le t$. La prueba formal solo necesita la implicación desde el test. La clase que se debe anular para el prefijo es $j=(a+p-1)\bmod p$, incluso si $a=0$. En la primera hoja, $p=7$ y $a=0$ anulan el sitio 7, de índice 6.

**[PriceLeaf](../../../PriceLeaf.lean).** La primera cifra de $C$ corresponde al primer primo restante. `fit` y `spend` avanzan en el mismo orden por división entera. Para una aplicación $f$ que cumple `Separates`, todos los índices enviados a una clase de $p$ son congruentes entre sí módulo $p$. Basta elegir uno como referencia, y si no hay ninguno la carga es cero. Así el pago de una clase es a lo sumo su cota $t_p$. En una cobertura, todo peso positivo de la ventana debe cobrarse al menos una vez fuera del prefijo, ya que el prefijo solo incide en pesos cero. Por no negatividad, sumar incluso con repeticiones da

$$
W\le\sum_{i<m}\sum_{p\in\mathrm{rest}} u_i\,\mathbf1_{A(p)\equiv f(i)\bmod p}
\le\sum_{p\in\mathrm{rest}}t_p<W.
$$

La última desigualdad es la comprobación estricta de `prices`. No se necesita minimalidad de las cotas ni que las cifras descartadas de los códigos sean cero. En los datos concretos comprobé además ambas propiedades.

## 3. De la hoja a todas las elecciones

[PricePrime](../../../PricePrime.lean) exige en `Complete` la inclusión de cada primo de $[q,r]$. Ningún primo falla la división por $2,\ldots,\min(k,p-2)+1$. El prefijo exige además primalidad y divisibilidad por un periodo común $S>0$. El teorema chino de los restos sobre el conjunto de primos distintos da un representante común para las clases de $A$. Reducirlo módulo $S$ conserva todas esas congruencias y da $j<S$. Las listas de la tabla son exactamente las de primos consecutivos, con $S$ igual al producto del prefijo.

En [PriceWindow](../../../PriceWindow.lean), para $0\le h\le b-m$ se usa una sola ventana $[h+1,h+m]\subseteq[1,n]$ con una sola orientación. Las imágenes de $i$ son $i+1+h$ o $m-i+h$. Las dos satisfacen `Separates` al cancelar la traslación y, en la segunda, invertir el signo. Cuando $j\equiv a+h$ o $j\equiv m+1+S-a+h\pmod S$, respectivamente, todo acierto del prefijo implica $i+1\equiv a\pmod p$. La hipótesis $a<S$ evita la resta truncada.

Si `strip` marca $j$, el bit procede del índice $j$ o $S+j$ en una tira de $b-m+1$ unos. En ambos casos hay un desplazamiento autorizado. [PriceCover](../../../PriceCover.lean) da máscara cero a una hoja inválida. Una disyunción con los $S$ bits inferiores encendidos garantiza para cada $A$ una hoja, orientación y desplazamiento válidos. La ventana puede depender de la fase. El pago de las clases restantes está acotado para **toda** elección de esas clases. Así se excluye $C(7,n)$ en cada bloque de [PriceBlocks](../../../PriceBlocks.lean).

## 4. Reproducción aritmética y falsaciones

Leí en el texto Lean los dos extremos, las dos listas, el periodo, la profundidad de división, cada literal y su asociación con el teorema de bloque. Comprobé las llamadas en `no_seven`. Desempaqueté los enteros en grupos de cuatro bytes, con los menos significativos primero, y comparé pesos y anclas con [exclusiones.json](../../packets/tabla_fija/exclusiones.json). Para cada primo restante sumé columnas de una matriz de anchura $p$, incluidos los ceros de relleno. Contrasté cada columna con su cifra en la suma de paquetes de $4p$ bytes, que es congruente con $Z$ y menor que el módulo. En `--completo` repetí además cada resto por división directa de enteros largos. Para las fases enumeré los productos cartesianos y llevé un representante positivo de cada clase a su posición en la ventana. Contrasté los ceros y los bits por separado para cada hoja y orientación.

| Comprobación | Resultado |
|---|---:|
| Bloques, hojas y pesos | 28, 680 y 372 661 |
| Cargas en los primos restantes y máximos | 17 574 755 y 65 561 |
| Mayor peso, mayor suma y mayor máximo de clase restante | 2048, 571 851 y 44 277 |
| Margen mínimo y máximo, hojas de margen uno | 1, 63 y 29 |
| Tuplas por bloque sumadas, solo directas, solo reflejadas y de ambas clases | 9632, 4749, 4749 y 134 |

* En 11–30 hay una hoja de longitud 8 con seis máximos de valor 1 y peso total 7. Anular el primer peso deja los seis máximos intactos y cambia el margen a cero. La prueba adversaria lo rechaza. En esta misma hoja con $a=6$, omitir el $+1$ de la reflexión marcaría en $h=0$ la fase 2 en lugar de 3. La fase 2 toca el sitio original 7, de peso 1. La unión de las dos tiras erróneamente asociadas aún podría llenar los siete bits. Esto explica por qué comprobé cada orientación.
* En 264 hojas $a>m+1$. Si se quitara $S$ **antes** de restar en naturales se perderían 1912 fases sumadas entre bloques. En 593–598, $m=590$, $S=1001$, $a=793$ y $h=2$ dan por reflexión $j=801$. La variante truncada da 2. La última traslación directa de cualquier hoja de ese bloque llega a lo sumo a 800.
* En una copia temporal cambié solo 29 por 28 en `rest30`. El [verificador de autor](../../packets/precios_bits/verificar.py) siguió dando su salida positiva porque toma los primos de la reconstrucción y coteja los literales. El [generador](../../packets/precios_bits/generacion/generar.py) rechazó el texto con `ValueError: PriceBlocks` y mi control rechazó la lista. Esta limitación del verificador aislado queda cubierta por la comparación de texto y por `complete_of_check` en la prueba. En las fuentes entregadas coincidieron todas las listas.

## 5. Fuentes, comprobaciones y relevo

Base de reserva `45dc4a44a93015c5421b7c63e16533f14ed92ca7`, copia `d11385560730a778877be3c02951ba267724cd6e`, versiones 121/14/256. Sin remoto configurado. Cotejé los ocho SHA-256 de la ficha y los doce del relevo de autor en el [catálogo](../../../docs/research/priority-state.json). Desde la integración `22c38a508378dbb23d658967e0c7fbaa88c46dcf` solo se añadió el recibo al paquete. En `main` hasta `3f03bf35d012302b2f9ec7d31001155f2bd61226`, versiones 123/14/256, seguían idénticas las fuentes examinadas.

El crédito por la estrategia de precios y prefijos corresponde a los antecedentes de Balsa, Beltran y Martini documentados en [B-307](../../packets/tabla_fija/informe.md). Las listas de 240 y 250 son variantes de las de Juan Beltran. Usé la [nota de antecedentes](../../prior_work/parciales-27.md) y los dictámenes locales. No repetí consultas remotas, búsquedas ni la auditoría previa de las listas de B-310. Los antecedentes externos no son premisas de los tres teoremas.

Los registros del orquestador indican compilaciones satisfactorias de los nueve módulos en el proyecto y en la copia autónoma. El proyecto fija Lean 4.36.0. El registro de axiomas reproduce las 26 consultas de `PriceCheck.lean`, presentes también en [la compuerta](../../lean/compuerta.sh), y los tipos finales coinciden. En los tres resultados solo figuran `propext`, `Classical.choice` y `Quot.sound`. Hay 75 teoremas en los nueve archivos. Las comprobaciones de datos usan `decide +kernel`. La reproducción de Lean sobre la integración final y la decisión de promoción quedan a cargo del orquestador.

Con Python 3.12.14, biblioteca estándar, una CPU y límite de memoria de 2 GiB para el control propio, repetí cada programa de la lista siguiente también con `python3 -O`. Los controles propios ordinarios consumieron 3,28 s de CPU o menos, los completos 9,19 s o menos y el máximo de memoria registrado fue inferior a 42 MiB. Los positivos salieron con 0 y los negativos con 10. El análisis estático, el control de espacios de Git, también por archivo con `--no-index`, y el de archivos públicos pasaron.

~~~sh
python3 research/packets/precios_bits/generacion/generar.py
python3 research/packets/precios_bits/verificar.py
python3 research/packets/precios_bits/verificar.py --self-test
python3 research/reviews/lectura_precios311/control.py
python3 research/reviews/lectura_precios311/control.py --completo
python3 research/reviews/lectura_precios311/control.py --self-test
~~~

~~~text
CONTROL_OK 680 hojas 17574755 cargas 9632 tuplas 29 márgenes de uno 239..598 ordinario
CONTROL_OK 680 hojas 17574755 cargas 9632 tuplas 29 márgenes de uno 239..598 completo
VIOLATION: 18 alteraciones rechazadas por su causa
~~~

~~~sh
python3 tools/verification/packet_gate.py lint-verifier research/reviews/lectura_precios311/control.py --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

Huellas SHA-256 de los módulos, el control propio y los registros de autor consultados.

~~~text
12621de5224aa3a5031b99e66f93f72890eae873d21a8cc9aa43bfaccae14736  PricePack.lean
e6fae9f28aa7a32f453807cf0fbb7415c016101a040de5b4d2d1a6b5ba252f89  PriceCyclic.lean
a228a6d36a674ca7279945863b484e6783e1352f5a2db1eeebec764bd3ff1b88  PriceOrder.lean
8be045b7798edb09353330c7186c78c86138c8d6a7d78667b106adf52bff7301  PricePrime.lean
5aebc343cbbd6acf163ce23133196266ed710c57a0ce92c8d98856e01ec7ba94  PriceLeaf.lean
962e75d8e39a9492cdba138f76a29b85e08601b65f58c5f4324938ebb96f833e  PriceWindow.lean
2cfe94fda578ec28aecd2d33c0dacc5fb675beab1ab0624277fe1907994cb1b9  PriceCover.lean
e39dc31c41fc035ba8371682e131ba7864528342816e2785a5e296bd739607ec  PriceBlocks.lean
6da254cf5bd88c4c613b414b43deded4243118c08878c683ce3e007907097171  PriceExact.lean
abfb8666c36a774344b850f1e864fff4c5a2de8413df9dd1bc74d64af80c970c  CoverMask.lean
656bb7e407bf905ab78a126ba63d4674bc6191f172402f6d0d4294f105dd3f33  CoverCut.lean
1e6cd096f40174947fd15dea0abb83d347d0673eb103f09f4effcfcd4129966f  CoverData.lean
61cd6b4934c42a2d6a4464ef6186a432e8ce52fd1655e48dc180771f2c486bcc  RealBridge.lean
6d1ba765a7b96ea68d31e04da5c87350f00baf33f7d3984e509be4099b7e93b8  control.py
72dbc2a250432eecfa6404452f0ecb1821e61c54b6283b03daa53b855757ee86  PriceCheck.lean
db7385260a0ee32a929fd39c92d072eca91552447710d6ae3133f3aad8fa92b7  price_build.log
b36b59cfb35b0ef5d9bec147b0f415f63f058e7b62965a42af04b4989d567239  price_audit.log
9bc246a27a6a32301cc21ace6d4fbf5e0b3578d511521700c292821f97d978c7  stand.log
~~~

**Primer paso siguiente.** En B-317 conviene probar que al pasar de periodo 1001 a $1001\cdot17$ un bit de exclusión del padre descarta cada hijo que se reduce a esa fase. Para una fase superviviente hay que comprobar por separado las 17 clases. El centro 300 en 599, con la [continuación fraccionaria de B-307](../../packets/tabla_fija/informe.md#5-qué-ocurre-en-599-al-fijar-tres-primos), distingue esta prueba de repetir una hoja de tres primos. La presente revisión termina en 598.
