# B-319 · El corte 7 en 734 y en otros 169 tamaños

**Dictamen favorable** a los enunciados del [informe de autor](../../packets/siete_lean/informe.md). Para todo entero $n\in D=\{733,734\}\cup[739,906]$ y todo real $c$, [SevenExact](../../../SevenExact.lean) establece

$$
\mathrm{Erdos688Prop}(n,c)\iff c<\frac{\log 7}{\log n},
\qquad \varepsilon_n=\frac{\log 7}{\log n}.
$$

En particular $L(734)=7$ y el supremo queda excluido. En 735–738 estos módulos dan las cotas $5\le L(n)\le7$. Para la igualdad con 5 sigue haciendo falta la exclusión de B-315. El resultado es finito y conserva abiertas las dos preguntas asintóticas del #688.

Revisión independiente de OpenAI Codex por `lectura_siete319`, lote 207, 27 de diciembre de 2026 UTC. Autor de B-319, el orquestador como `siete_lean`, lote 202. Partí de la posibilidad de que se usara un primo nuevo al restringir una lista o se perdiera una clase al decodificar los precios. Fijé como criterio de fallo un sitio sin cubrir, un primo improcedente u omitido en la dirección relevante, una carga superior a su tope, una fase sin excluir o un tipo con dominio o extremo distinto. Cerré la revisión al contrastar todas las filas, reconstruir las implicaciones y probar esas fronteras.

## 1. De los tipos al problema original

Escribo $C(q,n)$ para [`Feasible q n`](../../../CoverMask.lean#L16). Se elige **una función** $A:\mathbb N\to\mathbb N$ antes de cuantificar los sitios. Cada $1\le x\le n$ requiere algún primo $q\le p\le n$ con $A(p)\equiv x\bmod p$. La elección puede cambiar con $n$. El predicado de [RealBridge](../../../RealBridge.lean#L25) sustituye la condición inferior por $n^c<p$. Su `epsilonFunction` toma el supremo real sobre todos los exponentes.

* [`cover_lower`](../../../SevenExact.lean#L9) conserva $A$ al pasar de $q$ a cualquier $t\le q$. [`seven` y `no_eight`](../../../SevenExact.lean#L31) dan $C(7,n)$ y $\neg C(8,n)$ en $D$. Una supuesta cobertura desde 8 sería una desde 11, pues 8, 9 y 10 son compuestos. [`no_eleven`](../../../SevenPrices.lean#L80) cubre el intervalo entero 733–906.
* Sean $n>1$ y $q>0$ naturales. Si $C(q,n)$ y $\neg C(q+1,n)$, el mismo $A$ sirve para todo $c<\log_n q$ porque $n^c<q$. Para $c\ge\log_n q$ cada primo permitido cumple $p>n^c\ge q$, luego $p\ge q+1$, contradicción. El argumento incluye la igualdad. Para $q=7$ el límite superior del intervalo es positivo, de modo que restringir a $c>0$ conserva el supremo.
* Comprobé también la vía formal de [CoverCut](../../../CoverCut.lean). La base $n>1$ hace positivo $\log n$. Todo exponente admisible es menor que 1 y se puede aumentar un poco manteniendo la elección, pues $n^c<\lfloor n^c\rfloor+1\le p$ para cada primo testigo. Así se obtiene `admissible_lt_sup`. La recíproca general exige exponente no negativo y se usa en $\log_n q\ge0$ para `successor_iff`. `lower` da la cota inferior por exponentes intermedios y `exact_at` reúne las dos cotas. En `split_at` la vuelta usa el testigo directamente, también para $c<0$.
* [`exact_seven` y `split_seven`](../../../SevenExact.lean#L47) solo exigen el dominio indicado. `exact_734` y `split_734` lo instancian sin premisa adicional. No se presupone que los tamaños admisibles para un corte sean consecutivos.

## 2. Qué lista se usa en cada extremo

[SevenCovers](../../../SevenCovers.lean) aplica [`check_ok`](../../../CoverMask.lean#L108) en cada bloque $[b,r]$. Con $u=\min(k,p-2)$ se descartan divisores de 2 a $u+1$ y se exige $2\le p<(u+2)^2$. Un compuesto tendría un divisor en ese rango. La lista estrictamente creciente en $p$ con $q\le p\le b$ y $0\le a_p<p$ determina la función, completada con ceros. Cada bit positivo encendido corresponde a $a_p+jp$ para algún par. El 1 inicial solo aporta el bit cero. Reducir módulo $2^{r+1}$ descarta bits superiores y se exigen todos los índices de 1 a $r$. Para $b\le n\le r$ basta restringir los sitios, pues $p\le b\le n$. `join` une bloques contiguos terminados en $b$ e iniciados en $b+1$.

El [control independiente](control.py) forma los bloques con una criba y lee las parejas y su asociación a `check_ok`. Coteja cada residuo con los JSON. Por bloque construye $t\equiv-a_p\bmod p$ para cada primo, sumando múltiplos del producto previo al añadir cada congruencia. Con $M=\prod p$, comprobar $\gcd(t+x,M)>1$ equivale a cubrir $x$. Hice esta prueba para los **25 486 sitios de los extremos derechos**. La restricción justifica el resto de la última columna.

| Corte y tamaños | Fuente | Listas | Clases | Pares $(n,x)$ cubiertos |
|---|---|---:|---:|---:|
| 5 en 683–738 | [B-315](../../packets/intermedio_siete/cinco.json) | 7 | 875 | 39 788 |
| 7 en 733–734 | [B-315](../../packets/intermedio_siete/734.json) | 1 | 127 | 1 467 |
| 7 en 739–906 | [B-306](../../packets/testigos_siete/testigos.json) | 24 | 3348 | 138 180 |

Se usan los 24 extremos derechos de B-306 entre 739 y 906. Quedan fuera 13 registros de sus 37, incluido el anterior de 733. Para `cover_239_738` comprobé la unión en 682–683 con [`cover_239_682`](../../../CoverData.lean#L1367), de la [versión revisada de B-310](../lectura_mascara310/informe.md). Conservo su dictamen de las 72 listas previas. En total son 500 cotas inferiores desde 5.

* **734.** El testigo de [CoverRecords](../../../CoverRecords.lean) en 733 deja 734 libre. El de `w7_734` cubre 734 solo con el 7, de clase 6. Sirve también en 733.
* **735.** Esa última lista deja libre 735. Fallar con ella no excluye todas las demás. `w5_738` cubre 735 con el 19, pero en el sitio 31 depende del 5. La prueba aparte de [B-315, §4](../../packets/intermedio_siete/informe.md) usa que **todo** testigo de 734 exige $a_7\in\{1,6\}$. Al mover la ventana un sitio, $a_7-1\bmod 7$ caería en $\{0,5\}$. La necesidad depende del árbol ya revisado en [B-315](../lectura_final315/informe.md), ausente de B-319.
* **739.** Se usa `w7_742`, distinta del testigo directo de 739. El sitio 739 queda cubierto por 41, pero el 450 solo por 739. Usar esa lista en 738 admitiría un primo demasiado grande y eliminarlo deja un hueco. Esto detecta una restricción indebida incluso si se inspeccionara solo el sitio final.

## 3. Exclusión uniforme y cálculo independiente

En [SevenPrices](../../../SevenPrices.lean) se conceden **todos** los primos de $[11,r]$ para cubrir los primeros $b$ sitios. Esta relajación vale en la dirección de imposibilidad. Fijada la clase $a=A(11)\bmod11$, se toma $h=\lfloor b/3\rfloor$ y

$$
u_x=\min(x,b+1-x,h)\,\mathbf1_{x\not\equiv a\bmod11},\quad
T=\sum_{x=1}^b u_x,\quad
t_p=\max_{s\bmod p}\sum_{\substack{1\le x\le b\\ x\equiv s\bmod p}}u_x.
$$

Una cobertura exigiría $T\le\sum_{11<p\le r,\ p\ {\rm primo}}t_p$. El 11 solo cubre ceros. Cada primo restante aporta a lo sumo $t_p$ porque se fija una sola clase. Contar coincidencias varias veces solo aumenta la cota. La tabla contradice la desigualdad para todas las clases iniciales.

| $b$ | $r$ | Primos restantes | $h$ | Mínimo y máximo de $T-\sum t_p$ |
|---:|---:|---:|---:|---:|
| 733 | 838 | 140 | 244 | 60 y 63 |
| 839 | 886 | 148 | 279 | 246 y 247 |
| 887 | 906 | 149 | 295 | 987 y 992 |

Para contrastar los enteros sin acumular pesos por residuos, fijé una clase $s\bmod d$ y escribí $y=b-((b-s)\bmod d)$. Con $k=\max(0,\lceil(y-v)/d\rceil)$ se tiene

$$
F(v)=\sum_{\substack{1\le x\le b\\ x\equiv s\bmod d}}(x-v)_+
=k(y-v)-d\,k(k-1)/2\qquad (v\ge0).
$$

Son los términos positivos contados hacia atrás desde $y$. El peso triangular antes de retirar el 11 suma $F(0)-F(h)-F(b+1-h)$. De la carga de $s\bmod p$ se resta el valor de esa fórmula en la clase $s+p((a-s)p^{-1}\bmod11)$ módulo $11p$. Comparé las **1 975 831 cargas** con las cifras del resto cíclico y los **4807 máximos** con sus topes. Para $b=733$, $a=3$, obtuve $108690-108630=60$.

El paso a `exclude` usa la formalización de [B-311](../../packets/precios_bits/alcance.md).

1. [PricePack](../../../PricePack.lean) recorta cada cifra de base $B=2^{32}$ a 20 bits. Hay menos de 2048 sitios y por tanto $T<G=2^{31}$. Con $Z=\sum_{x=1}^b B^{x-1}u_x$, [PriceCyclic](../../../PriceCyclic.lean) da en la cifra $j$ de $Z\bmod(B^p-1)$ la carga de la clase $j+1$ módulo $p$. Basta reducir exponentes módulo $p$ y observar que cada suma es menor que $G$, por lo que el entero obtenido es estrictamente menor que el módulo. Para $p=1$ sale $T$.
2. En [PriceOrder](../../../PriceOrder.lean) cada cifra $G+t_p$ admite restar su carga sin préstamo ni desbordamiento. El bit de $G$ queda activo exactamente si la carga es a lo sumo $t_p$. Contrasté también el fallo con $t_p-1$ y el cero en el índice $(a-1)\bmod11$, incluido $a=0$. En [PriceLeaf](../../../PriceLeaf.lean), `fit` y `spend` consumen los topes en el mismo orden. Las preimágenes de los aciertos de un primo están en una sola clase por `Separates`. La suma de pagos sobre los sitios positivos sería al menos $T$.
3. [PricePrime](../../../PricePrime.lean) comprueba la inclusión de todos los primos requeridos. Ninguno se pierde al ensayar divisores menores que él. En [PriceWindow](../../../PriceWindow.lean) y [PriceCover](../../../PriceCover.lean) el prefijo es $[11]$, $S=11$ y la longitud de cada fila es $b$. El único traslado es cero. La orientación directa marca $a$ y la reflejada $b+1-a\bmod11$. Ambas preservan las congruencias al invertir el cambio de variable. Las once anclas directas ya bastan para toda función $A$. Se contrastaron los 27 049 pesos y las tres aplicaciones a las tablas correspondientes.

## 4. Controles, procedencia y relevo

El [verificador de autor](../../packets/siete_lean/verificar.py) comprueba los literales. En memoria cambié solo `ps := w7_734` por `ps := w7_742` y, por separado, `vs := rows838` por `vs := rows886`. Sus funciones `covers` y `exclusion` aún devolvieron `(32, 4350)` y `(33, 4807, 60)`. El [generador](../../packets/siete_lean/generacion/generar.py) sí compara íntegramente ambos archivos. Ninguno de esos dos programas lee SevenExact. Mi control rechaza ambas alteraciones por la aplicación y comprueba también el dominio, las firmas finales y las huellas. Las fuentes reales coinciden. El análisis textual no sustituye al núcleo.

Leí las instrucciones, el estado v126, el obstáculo, la ficha y los relevos. Consulté diario e intentos por las referencias relevantes. Examiné los tres módulos, las pruebas de las premisas anteriores y los programas citados en la ficha. Para los grandes literales usé el control. Tomé [PriceExact](../../../PriceExact.lean) y CoverRecords como antecedentes, sin repetir sus dictámenes. La [nota del 27](../../prior_work/parciales-27.md) recoge los trabajos de David Balsa y Juan Beltran sobre precios y tramos, y el antecedente de Iban Ameztoy en 887. Las listas de 240 y 250 heredadas de B-310 son variantes de las de Beltran. Los datos nuevos de la formalización proceden de `testigos_siete` e `intermedio_siete`. No consulté sitios externos ni datos privados ni repetí búsquedas.

La [compuerta](../../lean/compuerta.sh) incorpora las 17 declaraciones públicas y [Lake](../../../lakefile.toml) los tres módulos sin retirar entradas anteriores. Los registros del orquestador, en el entorno de Lean 4.36.0 del proyecto, indican compilación satisfactoria de los tres módulos, con avisos de importación en dependencias anteriores. Cotejé los 17 nombres y los axiomas en `seven_audit.log`. Solo figura `propext` en `cover_lower` y se añaden `Classical.choice` y `Quot.sound` en los otros 16. Allí se imprimen también el dominio y los tipos de `exact_seven`, `exact_734` y `split_seven`. Para `split_734` leí el tipo en el archivo. `sevenEx319a.log` está vacío y por sí solo no acredita una ejecución. No ejecuté Lean. La reproducción completa y la promoción corresponden al orquestador.

Base `3a002b77e125ed545521b86c19428706961c5a16`, copia `64fa35ccc05013a448c1d4bd1d7d1dfca8b75470`, versiones 126/14/259, sin remoto. Desde la integración `4ed58de64010a89849c4d1b72536992d14d0b599` no cambiaron los módulos ni los programas. En `main` hasta `e5b43e084f735bb1a02a27d7fbaf353701c95d91`, 126/14/260, solo variaron el catálogo y la revisión de B-317 frente a mi copia. Cotejé los 15 SHA-256 de la ficha y los seis del relevo de autor en el [catálogo](../../../docs/research/priority-state.json). Huellas SHA-256 de los módulos, el control y los registros consultados en `scratch/round20`.

~~~text
08fcb2377d296e126fa30f0aba74d0202383793b25f8c951696345ee2fe1fa20  SevenCovers.lean
79396f312fe6a07a0171a0c479f47d39dfb1972af43e64bf9466eff100cc8273  SevenPrices.lean
ad49cb9df026e0773ec9c48508d292e4ccc5773909a751735132a74f6e49a3b3  SevenExact.lean
f7d75c55cd32b47c8ea8a8ec25e3f6f6452cfe878bee603a81e7a709d3559dbc  research/reviews/lectura_siete319/control.py
a90eab88f2d5aa5dace698f2c3eb9afd6872661242fb1d9b737c5e66f519a395  seven_audit.log
890b96e7d5c684ae6f6b25b235e392041ebcf001e97f152e45775c49c13db8ad  seven_build.log
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  sevenEx319a.log
~~~

Con Python 3.12.14 y Git 2.56.1 ejecuté los cinco primeros comandos tanto en modo normal como con `python3 -O`. Los controles positivos dieron 0 y los adversarios 10. En las cuatro ejecuciones propias, límite de 2 GiB y 7 s por proceso, medí menos de 3,24 s y de 21 MiB de memoria residente máxima. El análisis estático, el control de espacios y el de archivos públicos pasaron.

~~~sh
python3 research/packets/siete_lean/generacion/generar.py
python3 research/packets/siete_lean/verificar.py
python3 research/packets/siete_lean/verificar.py --self-test
python3 research/reviews/lectura_siete319/control.py
python3 research/reviews/lectura_siete319/control.py --self-test
python3 tools/verification/packet_gate.py lint-verifier research/reviews/lectura_siete319/control.py --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

~~~text
CONTROL_OK 32 listas, 4350 clases, 170 valores, 1975831 cargas, 4807 máximos, [(60, 63), (246, 247), (987, 992)]
VIOLATION: 23 alteraciones rechazadas por su causa
~~~

**Primer paso siguiente.** Al enlazar con [B-316](../../packets/puente_siete/alcance.md), usar un testigo nuevo desde 907. La lista de 906 deja libres 907 y 908, que una sola clase del nuevo primo no reúne. Para comprobar la transición de precios, cada primo mayor que $b$ cuesta exactamente $h$ en estas filas, pues cada clase tiene a lo sumo un sitio y la meseta conserva alguno tras retirar el 11. En las dos primeras ventanas añadir 839 o 887 agota el margen. En la tercera, pagar 907, 911 y 919 aún deja $987-3\cdot295=102$ como margen mínimo hasta 928. Al añadir 929 se pierde. Esta prueba de sensibilidad es un ensayo para la formalización posterior. `no_eleven` termina en 906.
