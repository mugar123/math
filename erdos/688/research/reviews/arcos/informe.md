# Revisión ciega del lema de ciclos con etiquetas disjuntas y colores distintos

Revisor `lectura_arcos`, familia GPT-6. Paquete fijado por SHA-256 de `SHA256SUMS` igual a `282e2473b18d7f6c787cd668b8d1e5ea3ecafce6bcc4182acfa204110ce3a440`.

**Primer dictamen, guardado el 2026-12-25 23:59:14 UTC.** Tras leer el enunciado y la ficha, sin consultar aún el programa ni el material auxiliar, considero viable la demostración del Teorema A y del Corolario B. El Corolario C no justifica la fracción de paseos buenos al menos 1/2 y cuantifica sobre exponentes de borrado no positivos. Para la primera cuestión propongo aprovechar que los dos lados de B son disjuntos y sumar sus volúmenes de grado antes de estimar el producto de tamaños. Para la segunda, restringir a 0 < η′ < η. El Lema 2 debe exigir al menos una arista. Quedan por contrastar el puente con el catálogo, las cifras y el código.

## Alcance e integridad

La revisión se refiere exclusivamente al manifiesto indicado. Los 14 archivos coinciden byte a byte con sus SHA-256 en `sha256sum --check SHA256SUMS`. Las huellas relevantes son las siguientes.

| Archivo | SHA-256 |
|---|---|
| `paquete/informe.md` | `c15cf6a3c9827c4edf8f178765de49df3697117e6ab005d44c275fac4f3b5b2f` |
| `paquete/verificar.py` | `d59cbe61fad92fb3685ecf889322b57e0c9793a25808a07a2b9ac68f6270f87a` |
| `paquete/gate0_receipt.json` | `57f8af17d4a98c5723641b6a5d9846eb9e2e1926327d81386d34dc4bed659420` |
| `enunciado.txt` | `a01b12e14f5c57271b3a7d8f67d0237aaafde32aab37551e2a5c87cbe1bb0fb3` |

Leí la guía `blind-review`, el catálogo y la ficha. Después de guardar el primer dictamen, leí el código, el recibo, las cinco transcripciones `Grid*.lean.txt`, el registro `195-serial.log`, el mapa `688_map.tsv`, su estado `688_estado.txt` y los antecedentes `688.md`. De `revision-2350.md` solo verifiqué el resumen criptográfico, por la condición de revisión ciega. No se asigna a estas copias un commit deducido de su contenido.

El catálogo pide estimar el supremo de los exponentes de cobertura y decidir si tiende a cero. El resultado auditado es un lema auxiliar sobre grafos finitos. Ninguna de sus conclusiones da por sí sola el exponente ni decide la segunda pregunta.

## Comprobación de la demostración original

### Hipótesis y alcance

Son necesarias las convenciones $N\ge1$ para el logaritmo y la media, grafo simple no dirigido, colores en aristas no orientadas, y paseos con origen y sentido. Las posiciones se numeran de $0$ a $2k-1$. La repetición final del origen no es otra posición. Solo se suman los símbolos y colores realmente utilizados, en número finito.

La condición (H′) permite que dos vértices adyacentes compartan símbolos si no tienen vecino común. No autoriza dos vecinos del mismo vértice con el mismo símbolo. El caso de etiqueta vacía hace necesaria la categoría separada de igualdad de vértices. La hipótesis de A es imposible si $J=1,2$ y la de B si $\eta\ge1$, porque $\bar d\le N-1$. Para cada $J\ge3$, o bien $0<\eta<1$, existen ejemplos para $N$ grande, como el grafo completo con todos los símbolos y colores distintos.

### Lema 1, líneas 30 a 49

1. **Conteos.** Las potencias de la matriz de adyacencia cuentan paseos en ambos sentidos. La traza suma sobre los posibles orígenes, incluso si hay periodicidad en el paseo. Cada posición conflictiva de vértices corta el paseo en tramos de longitudes $g,2k-g$. Al imponer dos aristas del mismo color quedan $g-1,2k-g-1$ pasos libres. Para $g=1$ uno de esos factores es la identidad, que incluye el retroceso. En las trazas de etiquetas se paga una vez por símbolo compartido, por eso hay una desigualdad. Las otras dos trazas son igualdades. Una rotación preserva la separación orientada. Intercambiar los dos índices del par no ordenado y luego rotar transforma $g$ en $2k-g$. El uso de $\binom{2k}{2}$ en la unión de sucesos es correcto.
2. **Normas.** Para $\|h\|=1$, (H′) da exactamente
   $$
   \sum_\sigma\|AP_\sigma h\|^2
   =\sum_z |L(z)|\deg(z)|h_z|^2\le2\Delta.
   $$
   El otro sumatorio de cuadrados es a lo sumo 2. Cauchy–Schwarz sobre los símbolos, con valor absoluto en la forma bilineal, da $2\sqrt\Delta\,\Lambda^{g-1}$. Para $E_v$ las constantes de los dos sumatorios son $1,\Delta$. Para los colores, cada $A_\gamma$ es una permutación parcial simétrica sobre los vértices incidentes y cero en los demás. Ambos sumatorios se acotan por $\Delta$, así que resulta $\Delta\Lambda^{g-1}$. El argumento vale también para $g=1$. En la línea 41 el «primer factor» debería decir «cuadrado del primer factor de Cauchy–Schwarz».
3. **Espectro.** La base ortonormal de vectores propios existe porque $A$ es real simétrica. En las trazas se acota cada sumando en valor absoluto, sin suponer espectro no negativo. Para $b\ge2m$ se extrae $\Lambda^{b-2m}$ de la suma $S(b)$ y queda $T_m$. Con $k=2m+1$ y $g\le k$ se cumplen $2k-g\ge2m+1$ y $2k-g-1\ge2m$, incluida la igualdad de colores en la posición opuesta. Sumando los exponentes se obtienen exactamente $2k-2m-1$ y $2k-2m-2$. También $\Lambda^2\ge\Delta$ por evaluar $\|Ae_v\|^2$ en un vértice de grado máximo. El factor total es a lo sumo $k(2k-1)(3\varepsilon+\varepsilon^2)\le4k(2k-1)\varepsilon$.
4. **Escala.** Con $0\le t<J$, $m_0=1$, $m_{t+1}=2m_t+1$ y $r_j=\sum_i(|\lambda_i|/\Lambda)^{2j}$, hay $J$ cocientes positivos cuyo producto es $r_1/r_{m_J}\le n$. Alguno vale a lo sumo $n^{1/J}$. El nuevo índice $k=m_{t+1}$ está en la lista de A. Como $4k(2k-1)<8(2^{J+1})^2=2^{2J+5}$, el Lema 1 deja una proporción estrictamente positiva de paseos buenos. Cada ciclo simple no orientado de longitud $2k$ da $2k$ orígenes y dos orientaciones. La división por $4k$ se hace solo sobre paseos buenos. Para deducir $T_k/(8k)$ ciclos hace falta el paso adicional de la siguiente sección.

### Lema 2, Teorema A y Corolario B, líneas 14 a 20 y 53 a 58

Para $e>0$ la eliminación iterada descarta menos de $N\bar d/4=e/2$ aristas. La cota es estricta también cuando no se elimina nada. Los grados restantes son positivos. Hay a lo sumo $L_2$ clases y $L_2^2$ pares no ordenados, contando los diagonales. El corte en la clase diagonal conserva al menos la mitad por promedio sobre biparticiones aleatorias. Queda $e_B\ge e_1/(2L_2^2)\ge e/(4L_2^2)>0$.

El vector indicado tiene norma al cuadrado 2 y su forma cuadrática vale $2e_B/\sqrt{|X||Y|}$. Su cociente de Rayleigh da la cota escrita. Con las dos estimaciones separadas de tamaños se llega a $\Lambda_B^2/\Delta_B>2^{\min(i,j)}/(32L_2^4)>\bar d/(256L_2^4)$. La segunda desigualdad usa $\bar d/4\le\deg_{G_1}v<2^{\min(i,j)+1}$ en la clase menor. Al dividir el umbral de A por $256L_2^4$ aparece $2^{4J+10}N^{2/J}\ge2^{4J+10}n^{2/J}$. La estricta desigualdad de la reducción cubre la igualdad permitida en A.

Como $J=\lceil4/\eta\rceil$ implica $2/J\le\eta/2$, el exceso $N^{\eta/2}$ domina eventualmente el factor constante por $L_2^4$. El máximo $2^{J+2}-2$ en A justifica el redondeo hacia arriba de B. No encuentro una objeción al núcleo A o B.

## Objeciones y reparaciones comprobadas

1. **[Error de dominio, Lema 2]** Un grafo sin aristas invalida la expresión $\Lambda_B^2/\Delta_B$ y la clasificación por grados positivos. Basta exigir $e(G)>0$. En A ya está garantizado.
2. **[Contraejemplo, Corolario C, línea 24]** «Para todo $\eta'<\eta$» incluye $0$, donde $4/\eta'$ no existe, y valores negativos. En $K_N$ con símbolos y colores únicos, $\eta=1/2$ y $\eta'=-1$, se permite borrar $e(G)-1$ aristas, pues $e(G)-1\le e(G)-1/2$. La arista restante no contiene ciclo. Para $0<\eta'<\eta$ basta conservar al menos $\lceil N^{1+\eta'}/2\rceil$ aristas y aplicar B con $\eta'$. La fracción exacta antes del redondeo es $N^{\eta'}/\bar d\le N^{\eta'-\eta}$. Esta última es suficiente, pero puede ser mayor que la fracción necesaria. Para el borrado explícito de la línea 23, manteniendo los $N$ vértices, la fórmula de la media es exacta. Solo las condiciones locales y la coloración son hereditarias. La hipótesis de densidad debe comprobarse de nuevo.
3. **[Laguna reparable, Corolario C, cantidad de ciclos]** La cadena escrita solo concluye que la razón de malos es menor que 1. Para repararla en el mismo $B$, aprovechar que $X$ e $Y$ son disjuntos, aun si $i=j$. Entonces
   $$
   2^i|X|+2^j|Y|\le2e_1,\qquad
   \sqrt{|X||Y|}\le e_1\,2^{-(i+j)/2}.
   $$
   Por tanto
   $$
   \Lambda_B\ge\frac{2^{(i+j)/2}}{2L_2^2},\qquad
   \frac{\Lambda_B^2}{\Delta_B}>
   \frac{2^{\min(i,j)}}{8L_2^4}>
   \frac{\bar d}{64L_2^4}.
   $$
   En A se obtiene ahora $\Lambda_B/\sqrt{\Delta_B}>2^{2J+6} n^{1/J}$. La línea 48 da razón menor que $1/2$, suficiente para $T_k/(8k)\ge\Lambda_B^{2k}/(8k)$ ciclos en $B$. Esta reparación no cambia el umbral ni la construcción del grafo.
4. **[Redacción, líneas 26 y 75 a 78]** La conclusión precisa de A restringe las longitudes. La equivalencia con tener algún ciclo corto cuando todos los datos son distintos se refiere a B sin imponer paridad. Tampoco se obtiene del umbral escrito un resultado en régimen polilogarítmico. En efecto $4J+2\log_2(N)/J\ge4\sqrt{2\log_2N}$ y este exponente domina cualquier múltiplo fijo de $\log_2\log_2N$. La extensión a etiquetas de tamaño $t\ge 3$ sí funciona. El coeficiente $4$ pasa a ser $t+2$ y multiplicar la hipótesis de grado por $t^2$ lo compensa porque $t+2\le4t$.
5. **[Redacción, línea 34]** La rotación por sí sola no cambia una separación orientada. La simetría de cada conflicto bajo intercambio de índices completa este paso. La corrección del factor de la línea 41 ya se precisó arriba.

La referencia de cintura grande no es necesaria para A, B ni C. Su consecuencia se comprueba directamente. Para $g\ge3$ fijo, tomar aristas independientes de probabilidad $\tfrac12N^{-1+1/(g-1)}$. La esperanza de aristas es $\tfrac14(1-1/N)N^{g/(g-1)}$. La esperanza de ciclos de longitudes $3$ a $g$ es a lo sumo $N^{g/(g-1)}\sum_{r=3}^\infty2^{-r}/(2r)\le N^{g/(g-1)}/24$. Hay una realización en que borrar una arista por ciclo corto deja orden $N^{g/(g-1)}$ aristas y cintura mayor que $g$. Con $g=\lfloor1/(2\eta)\rfloor+1$ para $\eta$ pequeño, el grado medio restante acaba superando $N^\eta$. Así se exige longitud de orden al menos $1/\eta$ aun con etiquetas y colores todos distintos.

## Derivación adicional del revisor, fuera del texto congelado

Se puede elegir la longitud desde el principio. Para cualquier entero $k\ge2$ bastan (H′), coloración propia y
$$
\bar d\ge 2^{14}k^4L_2^4N^{1/k}
$$
para obtener al menos $\Lambda_B^{2k}/(8k)$ ciclos buenos de longitud exactamente $2k$ en el mismo $B$. Esto es una derivación de esta revisión y requiere una revisión propia si se quiere usar como nueva ficha.

Para verlo, trabajar primero en $H$ con aristas, diagonalizar $A$ en una base ortonormal real $\varphi_i$ y escribir $a_i=|\lambda_i|$. Definir para cualquier familia de matrices reales simétricas $Q_s$
$$
K_{ij}=\sum_s \langle\varphi_i,Q_s\varphi_j\rangle^2.
$$
Esta matriz es simétrica, de entradas no negativas. Al abrir la traza, $\sum_s\operatorname{tr}(Q_sA^u Q_s A^v)$ se acota superiormente por $\sum_{ij}K_{ij}a_i^u a_j^v$. La convención $a^0=1$ corresponde a $A^0=I$. Si $u+v=d$ y $r\le u,v\le d-r$, la última suma se acota por
$$
\sum_{ij}K_{ij}a_i^{d-r}a_j^r.
$$
En efecto, cada producto es una media geométrica ponderada de $a_i^{d-r}a_j^r$ y $a_i^r a_j^{d-r}$, con peso $(u-r)/(d-2r)$ para el primero. La media aritmética lo domina y las dos sumas extremas son iguales por simetría. En los extremos se usa la identidad directamente. Cuando $d=2r$ la igualdad es inmediata.

* Para $Q_s=P_\sigma$, Parseval y (H′) dan $\sum_jK_{ij}\le2$ y $\sum_j a_j^2K_{ij}=\sum_\sigma\|AP_\sigma\varphi_i\|^2\le2\Delta$. Por Cauchy–Schwarz, $\sum_j a_jK_{ij}\le2\sqrt\Delta$. Tomar $d=2k,r=1$ da $D_g^{lab}\le2\sqrt\Delta\, S(2k-1)$. Esta cota vale también para el conteo con multiplicidad por símbolo.
* Para $Q_s=E_v$ las correspondientes sumas son $1$ y a lo sumo $\Delta$, así que $D_g^{eq}\le\sqrt\Delta\, S(2k-1)$.
* Para $Q_s=A_\gamma$, $\sum_j K_{ij}=\sum_\gamma\|A_\gamma\varphi_i\|^2\le\Delta$. Con $u=g-1,v=2k-g-1,d=2k-2,r=0$ se obtiene $D_g^{col}\le\Delta T_{k-1}$.

Las tres cotas valen para **todos** los $1\le g<2k$. Como $S(2k-1)\le\sqrt{T_{k-1}T_k}$, la fracción de malos es a lo sumo $k(2k-1)(3x+x^2)$ para $x=\sqrt{\Delta T_{k-1}/T_k}$. Hölder da $T_{k-1}\le n^{1/k}T_k^{(k-1)/k}$, y $T_k\ge\Lambda^{2k}$ implica $x^2\le\Delta n^{1/k}/\Lambda^2$. Basta $\Lambda^2/\Delta\ge256k^4n^{1/k}$, pues entonces $x\le1/(16k^2)$ y $k(2k-1)(3x+x^2)<8k^2x\le1/2$. Aplicar ahora la reducción con constante 64 demuestra el umbral anunciado, ya que $64\cdot256=2^{14}$.

Tomando $k=\max(2,\lceil2/\eta\rceil)$ se tiene $1/k\le\eta/2$ y la longitud es $2k=O(1/\eta)$ al tender $\eta$ a cero. Si se desea mantener la lista de A, basta fijar $k=2^{J+1}-1$. En efecto $2^{14}k^4<2^{4J+18}$ y $1/k\le 2/J$. Así se obtiene otra comprobación de la conclusión de A y del conteo de C, independiente del producto de cocientes de la ficha.

## Auditoría del programa y controles

Ejecuté desde `revision_arcos/` con `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`. En las siguientes órdenes, `T` designa `/workspace/mining-science-erdos-swarm/tools/packet_gate.py` y `F` la ruta absoluta de `../arcos/paquete`.

| Operación | Resultado |
|---|---|
| `python3 "$T" run --script "$F/verificar.py" --out "$PWD/receipt.json" --timeout 10 --mem 2G` | PASS, código 0, 0,418 s |
| `python3 "$T" check --packet-dir "$F"` | PASS, código 0, sin advertencias, sin `constants.json` suministrado |
| `python3 -O "$F/verificar.py"` | Código 0, salida idéntica |
| `python3 "$F/verificar.py" --self-test` | Código 10, los dos controles de hipótesis falsos y cuatro líneas `VIOLATION:` |
| `python3 -B contraste.py` | Código 0, `CONTRASTE_OK` |

El recibo local difiere del suministrado únicamente en el tiempo. Los 619 bytes de salida sin truncamiento tienen SHA-256 `9a8a26209a464056e6ad20ac79ca5d88347aa15e711892f00752142cf6c70ff8` en ambas ejecuciones y con `-O`. En el control negativo la salida tiene SHA-256 `59c43cc73f1f13e734a35bfdd72224ce3bb06261cc2cb0c80f935bac8f253935`. Las violaciones de colores son $256>16$, $4096>256$ y $65536>4096$, para $g=1,2,3$ respectivamente. Con un solo color la matriz correspondiente es $A^{g+1}$ de radio $16^{g+1}$. Para símbolos con $g=2$, el bloque izquierdo es $16(\mathbf1\mathbf1^\top+I)$, de norma $272>128$. Las dos infracciones se explican independientemente.

**[Redacción y alcance de la verificación, líneas 62 a 71 de la ficha y 94 a 160, 185 a 199, 261 y 285 a 295 del programa.]** El código mezcla `int64` para conteos y coma flotante para espectro, normas, cotas y umbrales. Los tamaños fijados no presentan peligro apreciable de desbordamiento en los conteos de estos paseos, pero la comprobación espectral tolera errores de $10^{-7}$. No usa `assert`. El generador impone (H) y dos símbolos por vértice. La traza de símbolos cuenta multiplicidades. `brute_k3` contrasta el número total con la traza y los malos con la cota final, sin reconstruir el paso intermedio por la suma de eventos. Al volver a comprobar el ciclo se examinan solo las adyacencias, aunque antes sí se exigió que fuera bueno. La búsqueda local del corte es suficiente porque todo vértice acaba con al menos tantos vecinos al otro lado como en el propio, lo que garantiza la mitad de aristas. El comentario sobre la eficacia de la cota en $C_6$ es falso. Hay 132 paseos, 12 buenos, y el límite de malos vale $5760\sqrt2>132$. La cifra impresa de 588 es un contador parcial. Nada de ello sustenta un paso indispensable de la prueba escrita.

Los datos $337$ y $978$ para $\log_2N$ son suficientes. El bucle decimal y el redondeo del programa no demuestran la suficiencia para todos los valores superiores. Para $\eta=1/q$, $q=2,4$, $J=4q$, en cada tramo $u\le\log_2N<u+1$ basta verificar en el entero $u$ que
$$
2^u\ge 2^{2q(4J+18)}(u+1)^{8q}.
$$
El cociente entre izquierda y derecha crece al pasar de $u$ a $u+1$ una vez que $2(u+1)^{8q}>(u+2)^{8q}$, ya que $(u+2)/(u+1)$ decrece. Por cálculo entero los primeros exponentes suficientes son 335 y 974 respectivamente. En ambos se cumple también el criterio de crecimiento.

### Contraste independiente con enteros de precisión arbitraria

El archivo `contraste.py` no importa código de la ficha ni usa NumPy. `contraste.log` contiene la salida. Estos ensayos sirven para detectar errores locales y no comprueban el régimen asintótico.

* Para los 33.861 grafos simples etiquetados con al menos una arista y de dos a seis vértices, probé la poda y todos los pares de clases que alcanzan el umbral del argumento. Para clases iguales recorrí todos los cortes que conservan al menos la mitad, hasta simetría. Resultaron 208.144 cortes diagonales y 41.476 casos cruzados. Se comprobó por productos enteros que $e_B^2/(\Delta_B|X||Y|)>\bar d/(64L_2^4)$.
* Para todos los grafos no vacíos de dos a cinco vértices usé una asignación determinista de etiquetas que solo impide vecinos comunes y colores $i+j\bmod n$. Añadí ciclos y grafos bipartitos completos con datos distintos, repetidos o vacíos. Hubo 2.215 casos con longitudes 4, 6, 8, 10 o 14. En 1.475 casos se cumplía (H′) sin (H), y en 2.190 había etiquetas vacías. La enumeración directa de 662.178 paseos contrastó conteos booleanos y ponderados, colores, igualdades, simetría, unión y multiplicidad de cada ciclo hasta inversión y rotación. Para $C_{14}$ con datos distintos hubo 48.076 paseos, 28 buenos.
* Para 16.743 contrastes de normas obtuve una cota racional inferior $R\le\Lambda^2$ por cocientes $\|Az\|^2/\|z\|^2$ y por $\Delta$. Verifiqué que $cR^{g-1}I-M^2$ es semidefinida positiva por eliminación simétrica con escalados enteros positivos, con $c=\Delta,4\Delta,\Delta^2$ respectivamente para igualdad, símbolos y colores. Esta sustitución endurece las condiciones. También se verificaron las 26.841 desigualdades adicionales para las 8.947 separaciones, en la forma $(D^{lab})^2\le4\Delta T_k T_{k-1}$, $(D^{eq})^2\le\Delta T_k T_{k-1}$ y $D^{col}\le\Delta T_{k-1}$. No encontré un contraejemplo a las cotas.

## Correspondencia con las transcripciones de Lean

**[Precisión del alcance, líneas 82 a 84.]** La condición local se puede reconstruir sobre papel a partir de ¤Rich¤, ¤Cyclic¤ y las interfaces usadas en los cinco archivos, bajo las hipótesis de red correspondientes y $n>1$.

* En ¤GridGraph¤ la adyacencia equivale a existir un contacto. ¤Contact.symm¤ usa la coherencia para invertir el contacto sin cambiar su posición. La unicidad de la posición para la pareja de extremos se obtiene de ¤Cyclic¤ o de ¤Contact.unique¤ con las hipótesis de red. Solo después de esta unicidad la posición es un color bien definido de la arista no orientada. ¤Contact.diff¤ separa los colores incidentes a extremos distintos.
* Sean $d,r$ dos vecinos distintos de $e$ y $x,y$ sus contactos con él. Entonces $x\ne y$, $x\in I(e)\cap I(d)$ e $y\in I(e)\cap I(r)$ por la interfaz ¤mem_col¤ usada en ¤GridContact¤. La fila $d$ tiene otra posición distinta de $x$ por la cuadrícula de nueve puntos de ¤Shape¤ en ¤Rich¤. Al aplicar ¤common¤ a estas dos posiciones se deduce que ambas etiquetas de $d$ pertenecen a los aciertos de $x$. Análogamente las de $r$ pertenecen a los de $y$. Por ¤common¤ en $e$, cualquier símbolo compartido estaría entre las etiquetas de $e$. Esto contradice la disjunción de etiquetas de extremos compatible exigida por ¤Compatible¤. Se deduce (H′) y, con la propia compatibilidad de cada arista, (H).
* La desigualdad $4\cdot10^6|V|\le n$ aparece como hipótesis ¤hp¤ de ¤cyclic_of_network¤, suministrada por ¤few_pairs¤ en ¤robust_network¤. No es un campo de ¤Cyclic¤. Combinada con $9n\le2\cdot10^6e$ sí da $\bar d\ge36$. Para ver el límite de esas cifras, tómese un grafo de $N$ vértices unión de copias de $K_{37}$, con $37\mid N$ y $n=4\cdot10^6N$. Tiene $18N$ aristas y tras borrar hasta $16N=n/250000$ aún quedan al menos $2N$, suficientes para un ciclo. Con símbolos y colores todos distintos cumple incluso (H). Su grado medio 36 no alcanza $N^\eta$ para ningún $\eta>0$ fijo y $N$ suficientemente grande. Es un ejemplo sobre los datos de grafos exclusivamente, sin pretender realizar una red aritmética.
* Si las dos posiciones de cada fila del ciclo corresponden a una misma clase módulo sus dos primos distintos $p_i,q_i$, se tiene $x_i-x_{i-1}=b_i p_i q_i$ con $b_i\in\mathbb Z\setminus\{0\}$. Al sumar resulta $\sum_i b_i p_i q_i=0$. La longitud acotada controla el número de términos, no los tamaños de los coeficientes. El argumento no excluye la identidad ni aporta la densidad que exige A.

## Dictamen final y límites

**Dictamen sobre el paquete íntegro — ¤objections above¤.** No encuentro objeción al Teorema A ni al Corolario B. El dominio literal de la segunda parte de C admite un contraejemplo. La cantidad de ciclos de C y el Lema 2 admiten las reparaciones verificadas arriba. La primera parte de C es válida para borrado de aristas sin cambiar el conjunto de vértices.

No ejecuté Lean, ni revisé las dependencias importadas ausentes, ni consulté fuentes externas o revisiones ajenas. El registro entregado indica comprobación de módulos y ausencia de verificación del puente con el catálogo. Las definiciones completas de ¤Compatible¤, ¤mem_col¤, ¤hits¤ y ¤Network¤ no están todas en las transcripciones. Para la reconstrucción en papel usé las consecuencias que allí se invocan. No he verificado la atribución bibliográfica a Erdős o Janzer, ni prioridad ni novedad. La prueba principal y las dos derivaciones independientes de esta revisión prescinden de esos resultados externos. La revisión de un solo agente no acredita convergencia entre familias ni revisión humana. Una nueva versión requiere su propio control sobre la nueva huella.

Intervalo de revisión, del 2026-12-25 23:58:46 UTC al 2026-12-26 00:05:54 UTC.
