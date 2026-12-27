# Lectura independiente de B-315 · las coberturas en 734

**Dictamen favorable** al [informe de B-315](../../packets/intermedio_siete/informe.md), §§1–4, y a los certificados de la versión integrada en `ae0801256a5cb9ea8e619a7498871a19f9a32a61`. Sea $\mathcal P$ la lista de los 127 primos de 7 a 733. Hay exactamente $2\cdot24!$ vectores de una clase por primo de $\mathcal P$ que cubren todos los enteros de $[1,734]$. En los primeros cien primos **de esa lista** hay un solo prefijo salvo reflexión. Para $M_* = 733\#/5\#$ se cumple $j(M_*)=735$ y hay $2\cdot24!$ comienzos por periodo de bloques **de longitud máxima**. Se sigue $L(734)=7$ y $L(n)=5$ en 735–738.

Autoría de la prueba de B-315 y de sus dos verificadores a cargo del orquestador de Codex, `intermedio_siete`. Revisión independiente por el agente Codex `lectura_final315`, lote 203, 27 de diciembre de 2026 UTC. Mi [control](control.py) lee los tres archivos de datos sin importar código ajeno. Las conclusiones son finitas, con apoyo en cálculo entero. No ejecuté Lean.

**Pregunta fijada al comenzar.** ¿Sobreviven todos los prefijos realizables y son exactas tanto la cuenta de terminaciones como la de comienzos? El primer ensayo fue recorrer los dos verificadores y rehacer el árbol por índices de base mixta. Un solo prefijo realizable borrado, una clase doble omitida o un recorte con igualdad aceptado invalidaría la justificación. La regla de parada era comprobar la implicación universal, la cuenta y sus aplicaciones o aislar un fallo.

## 1. Por qué el árbol conserva cualquier cobertura

Sea $P$ el prefijo de primos desde 7 ya tratados, $S$ su producto, $p$ el siguiente primo y $Q$ los de la lista estrictamente mayores que $p$. El conjunto inicial es el producto completo de las clases para $7,11,13,17$. La fase común $u$ módulo $S$ del autor existe y es única por el teorema chino. Se permiten todas las fases, incluso sin representante en el intervalo. Al pasar al primo $p$, los $u+jS$, $0\le j<p$, recorren una vez cada continuación, pues $S$ es invertible módulo $p$.

Tomo una fila con ancla $a$ y precio $w_x\ge0$. En la representación dispersa, para $p<47$ se guarda un peso exactamente cuando $\gcd(x-a,Sp)=1$. Para $p\ge47$ se usa $\gcd(x-a,S)=1$. Completo con ceros y exijo para cada $q\in Q$ el máximo exacto $C_q$ sobre **todas** sus clases. Pongo $C=\sum_{q\in Q}C_q$ y $d_r=\sum_{x\equiv r\bmod p}w_x$. Verifiqué $C<\sum w_x$ en cada fila. Antes de 47 solo se usa $r=a\bmod p$, con $d_r=0$. Desde 47 se ensayan los $p$ residuos. Esto incluye todas las opciones $c\equiv a\bmod S$ del autor, incluso si al recorrer $a+jS$ se rebasa $Sp$.

Para $-733\le h\le733$ considero $I_h=[1,734]\cap[1-h,734-h]$ en enteros. Una cobertura con clases $a+h$ en los módulos anteriores y $r+h$ en el primo nuevo induce por $x\mapsto x+h$ clases en $I_h$. Los primos de $P$ solo pueden cobrar ceros. El primo $p$ cobra a lo sumo $d_r$ aun contando puntos recortados. Cada $q\in Q$ cobra a lo sumo $C_q$, pues la preimagen es una clase de igual módulo restringida a $I_h$. La aplicación $x\mapsto735-x-h$ da el mismo razonamiento para las clases $735-a-h$ y $735-r-h$. En cada caso se aplica **una única orientación y traslación** a todos los primos. Toda cobertura requeriría

$$
\sum_{x\in I_h}w_x\le C+d_r .
$$

Así, solo la desigualdad contraria estricta autoriza el borrado. No se presupone que el ancla sea alcanzable ni que los borrados sean disjuntos. Al levantar todas las continuaciones antes de borrar, por inducción sigue presente el prefijo de cada cobertura posible. En general un superviviente intermedio puede no admitir terminación.

**Bordes.** Con $F(i)=\sum_{1\le x\le i}w_x$ para $0\le i\le734$, el peso retenido es
$F(\min(734,734-h))-F(\max(0,-h))$. Como ambas ventanas tienen longitud 734, para $h<0$ solo se pierde el comienzo y para $h>0$ solo el final. Para que quede más de $C$ basta y hace falta

$$
1-\min\{i:F(i)\ge F(734)-C\}\le h\le 734-\min\{i:F(i)>C\}.
$$

En ese intervalo mi control calcula de nuevo la diferencia de sumas y exige que el margen sobre $C$ supere $d_r$. La primera fila, en el 19, tiene $a=162029$, peso 9942 y coste 9821. Admite exactamente los traslados de $-33$ a $33$. El margen es 2 en ambos extremos y $-4$ a distancia 34. Además $2a-735=323323=19S$. En $h=0$ esta fila elimina la única tupla fija por reflexión.

## 2. Reconstrucción independiente y contraste de los recorridos

Para numerar una tupla uso el dígito $b_f=(a_f-368)\bmod f$ para cada primo $f$. Parto de $k=0$ y en orden creciente reemplazo $k$ por $fk+b_f$. La división con resto recupera todos los dígitos en orden inverso. Esta numeración es biyectiva sobre $[0,S-1]$. Al reflejar, $735-2\cdot368=-1$ lleva $b_f$ a $f-1-b_f$ y el índice a $S-1-k$.

Mantengo el menor de los dos índices de cada órbita. Si $k<(S-1)/2$ los $p$ hijos de $k$ ya son los representantes de todas las extensiones del par de padres. Para $k=(S-1)/2$ quedan los $(p+1)/2$ dígitos de $0$ a $(p-1)/2$. Elijo siempre el menor índice entre el hijo y su reflejo al borrar. Esto conserva la órbita central antes de ensayar las filas. El control coteja las 17 017 tuplas de partida y sus reflejos, abre 8509 órbitas iniciales y 161 662 al añadir el 19. Desde el final de ese nivel no puede reaparecer un punto fijo porque proyectaría a otro fijo.

Para las cargas del primo $q$ separo los 734 pesos en bloques sucesivos de $q$ cifras en base $B=2^{8d}$, con $d\in\{2,4,8\}$ elegido de modo que $B>\sum w_x$. La última fila se completa por ceros. Sumo los bloques como enteros y desempaqueto las $q$ cifras. No hay acarreos porque los pesos son no negativos. Cada cifra suma una columna de sitios congruentes, en orden de residuos $1,\ldots,q-1,0$. Comparo su máximo explícito con el guardado. Se obtuvieron **8 376 892 máximos exactos** sobre 3 364 966 026 sumas de clase. Esta cuenta excluye las cargas $d_r$, sumadas aparte por residuo.

| Cantidad sumada entre niveles | Tuplas con orientación | Órbitas |
|---|---:|---:|
| Padres | 48 055 | 24 028 |
| Hijos abiertos | 3 535 165 | 1 767 583 |
| Borrados efectivos | 3 504 125 | 1 752 063 |
| Supervivientes al final de cada nivel | 31 040 | 15 520 |

La diferencia de una unidad respecto del doble en las tres primeras filas corresponde a la órbita fija inicial, su hijo fijo y su eliminación. Los supervivientes incluyen los que serán padres del nivel siguiente. La suma de niveles no cuenta vectores completos de 127 clases.

| $p$ | Filas | Tuplas restantes | Observación |
|---:|---:|---:|---|
| 19 | 8577 | 3190 | Se elimina el punto fijo. |
| 47 | 784 | 456 | Se empiezan a pagar por separado las clases del nuevo primo. |
| 131 | 467 | 16 | Primera proyección en el 7 igual a $\{1,6\}$ con estos datos. |
| 173 | 53 | 14 | Se confirma el argumento de dos ventanas del autor. |
| 389 | 30 | 2 | Una sola órbita en este nivel. |
| 433 | 1 | 2 | Se puede terminar a mano con el grafo del §3. |
| 563 | 1 | 2 | Los dos prefijos de cien residuos. |

Procesé las 81 793 filas. Los prefijos del [testigo de 734](../../packets/intermedio_siete/734.json) y de su reflejo sobreviven en cada etapa. En la última coinciden como conjunto con todas las tuplas obtenidas. La proyección en el 7 se comprobó directamente sobre los supervivientes. Desde 131 sigue siendo $\{1,6\}$ porque los niveles siguientes solo extienden supervivientes y los dos testigos siguen presentes.

**Programas del autor.** En [Python](../../packets/intermedio_siete/verificar.py), al plegar las cifras por saltos $2^j q$ decrecientes, cada carga parcial suma un subconjunto de una clase de $x-1$ módulo $q$. La cota comprobada $\max w_x\lceil734/\min Q\rceil$ y todos los precios son menores que media base. De ahí que en cada cifra se calcule sin préstamo ni acarreo la mitad de la base más $C_q$ menos la carga. El bit alto detecta que la carga no supera $C_q$. Una cota superior basta para la prueba. El algoritmo ordena las cargas del nuevo primo y se para en la primera que alcanza el margen. La igualdad queda correctamente excluida.

En [C++](../../packets/intermedio_siete/tuplas.cpp) las claves son listas completas de residuos, con $p$ bits encendidos al añadir el primo siguiente. Para cada traslado con imagen no vacía se comprueban las orientaciones directa y reflejada. Se incluye el residuo cero. La cabecera 734–738 da un único tamaño base, 734, pues no entran primos nuevos. Todos los primos a cobrar son menores que 734. El mayor producto de un número de posiciones por una entrada es a lo sumo $734(2^{32}-1)$ y se acumula en 64 bits con signo. El ancla se reduce dígito a dígito, sin convertir el producto de primos a entero de tamaño fijo. Los índices entran en la máscara de 768 bits. El [guion](../../packets/intermedio_siete/tuplas.sh) enlaza el cálculo de las tuplas con la comprobación final de Python. La opción `--tuplas` por sí sola depende del registro aportado. La prueba reproducida usa el registro recién generado por C++.

## 3. Todas las terminaciones y los grados

En la orientación $a_7=6$ recuperé exactamente los 30 sitios libres del §3 del autor. Para los 27 primos de 569 a 733 examiné las **17 401 clases en cada orientación**, incluidas las que no tocan esos sitios. Las únicas que tocan más de uno son las tres siguientes.

| Primo | Sitios en la primera orientación | Sitios en la segunda |
|---:|---|---|
| 571 | 116, 687 | 48, 619 |
| 577 | 154, 731 | 4, 581 |
| 613 | 17, 630 | 105, 718 |

Cada clase toca como máximo dos sitios incluso en todo el intervalo porque $2\cdot569>734$. La suma de las capacidades sobre los huecos es $3\cdot2+24=30$. La igualdad obliga a saturar cada primo y prohíbe solapamientos sobre los huecos. Las tres clases dobles son únicas y disjuntas. En la primera orientación los otros 24 sitios están en $[260,464]$. Todos admiten cada uno de los 24 primos restantes y para cada elección se tiene $x-p<1$ y $x+p>734$. Lo mismo vale en la orientación reflejada, con $[271,475]$. En particular hay una única clase para cada par primo y sitio, distinta para sitios distintos.

Cada biyección entre esos primos etiquetados y sitios da un vector, y todo vector de cobertura se recupera de su biyección. Las dos orientaciones se distinguen en el 7. Así la cuenta es

$$
2\cdot24!=1\,240\,896\,803\,466\,478\,878\,720\,000.
$$

Fijada una orientación quedan forzadas 103 coordenadas, las cien primeras y las tres dobles. El 569, primer primo después de 563, admite cualquiera de los 24 destinos. No hay unicidad del prefijo de 101 clases.

**Segundo control de la cola.** El siguiente argumento propio sirve para contrastar la parte posterior al 433. Es independiente del uso de los precios en los últimos 19 niveles. Con el prefijo de 81 clases hasta 433 hay 68 huecos y 46 primos libres. Trazo una arista entre dos huecos $x<y$ si $y-x$ es uno de esos primos y la etiqueto por ese primo. Como los primos libres superan 367, esto enumera todas las clases dobles posibles. Hay 77 aristas, 44 vértices incidentes y 24 aislados. Los aislados consumen al menos 24 primos distintos sin alcanzar otro hueco. Quedan a lo sumo 22 primos para 44 vértices. Hacen falta los 22 y deben emparejar los 44 vértices sin repetir sitios ni etiquetas.

Un vértice de grado uno obliga a elegir su arista. Retiro los dos extremos y todas las aristas con esa etiqueta, pues solo se acepta una clase por primo. En la orientación $a_7=6$ se pueden usar sucesivamente estos vértices de grado uno.

~~~text
534 581 502 506 547 529 599 549 687 693 154
627 175 630  89 670 572 177 205 206 207 248
~~~

El proceso agota el grafo. Las 22 etiquetas son todos los primos de 439 a 563 y además 571, 577 y 613. Recuperé estos residuos y los de la orientación reflejada. Los 24 aislados son precisamente los destinos permutables. El control genera el grafo sin consultar la cola del testigo y solo la compara al terminar.

**Incidencias.** Una vez fijadas las tres parejas y el prefijo, cada biyección añade exactamente una incidencia en cada uno de los 24 sitios. Es por ello suficiente medir un vector y su reflejo. Los grados $1,2,3,4,21$ tienen frecuencias $649,78,5,1,1$. En 356, o en 379 tras reflejar, inciden todos los primos de 7 a 71 y además 79, 83, 103 y 109. Los totales son 845 incidencias, $78+10+3+20=111$ de exceso y $78+15+6+210=309$ cruces no ordenados con multiplicidad. El centro contribuye 20 al exceso y 210 a los cruces.

## 4. Dos ventanas, comienzos y extremo estricto

Si un mismo vector para los primos de 7 a 733 cubriera $[1,735]$, su primera ventana $[1,734]$ exigiría $a_7\in\{1,6\}$. En la segunda, $[2,735]$, el cambio $y=x-1$ lleva **cada** clase a $a_p-1\bmod p$. La proyección en el 7 cae en el conjunto $\{0,5\}$, disjunto de $\{1,6\}$. Basta la necesidad probada en el árbol, sin suponer que toda tupla superviviente se complete. Una cobertura en 736, 737 o 738 se restringiría a 735 con los mismos primos. En 739 se incorpora un módulo y esta restricción deja de justificar la exclusión.

**Jacobsthal.** Para no desplazar una unidad el comienzo, escribo $s=t+1$ con el $t$ del autor. Por el teorema chino hay un único $s\bmod M_*$ tal que $s\equiv1-a_p\bmod p$ para cada $p$. Recíprocamente $s$ determina todo el vector. El sitio $x$ corresponde al entero $s+x-1$ y

$$
\gcd(s+x-1,M_*)=\prod_{p\in\mathcal P,\ x\equiv a_p\bmod p}p.
$$

Así, las 734 posiciones cubiertas equivalen a un bloque desde $s$ hasta $s+733$ sin coprimos. Al estar excluida la longitud 735, ambos vecinos $s-1$ y $s+734$ son coprimos con $M_*$. Todo tamaño menor o igual que 734 se realiza en alguna parte del bloque. En cambio, cada intervalo de longitud 735 contiene un coprimo con $M_*$. Por la definición del autor, $j(M_*)=735$.

El reflejo lleva $s$ a $-733-s\bmod M_*$. Los comienzos de una orientación son $2\bmod7$ y los de la otra $0\bmod7$. Hay $2\cdot24!$ residuos de comienzo, con independencia de dónde se corte el periodo. Cada residuo da un vector y solo uno. Trasladar todas las clases por $h$ cambia $s$ por $s-h$. No hay un factor adicional por traslaciones, ni se están identificando dos vectores porque uno sea traslación del otro. Si se identificase la reflexión quedarían $24!$ órbitas.

La expresión «bloques máximos» debe leerse **de longitud 734**. La maximalidad por inclusión no basta. Por ejemplo $7$ forma por sí solo un bloque sin coprimos entre los coprimos $6$ y $8$, estrictamente más corto. Otro contraste es el [testigo de B-306 para 733](../../packets/testigos_siete/testigos.json), con $a_7=3$. Las dos subventanas de 733 de cualquier cobertura en 734 tienen residuos del 7 en $\{1,6\}$ o en $\{0,5\}$ tras normalizarlas. Por tanto ese testigo anterior no se prolonga por ninguno de los dos lados sin modificar sus clases. Comprobé también por separado que sus sitios 0 y 734 no reciben ningún acierto.

Formé por el teorema chino los comienzos de 24 asignaciones cíclicas por orientación en 734. Incluyen el testigo y su reflejo y recorren los $24^2$ pares posibles entre primos y sitios. Para esos 48 bloques verifiqué todas las posiciones, los vecinos, la distinción de comienzos y la correspondencia por reflexión. La cuenta factorial procede de la biyección del §3, sin extrapolar esta muestra.

**Cortes óptimos.** Recalculé todos los pesos por residuo para $w_x=\min(x,735-x,244)$. El peso total es $119804$, la suma de máximos para los primos desde 11 vale $120431$ y la suma de mínimos para los módulos $11p$ con $p>11$ vale $4343$. Incluí las clases vacías. La clase del 11 se paga entera. De las demás solo hace falta pagar la parte que cae fuera de ella. La intersección es una clase módulo $11p$ por coprimalidad. Aunque concurran varios primos en un sitio de la clase del 11 se conserva la copia del 11. El peso de la unión queda acotado por $120431-4343=116088$. Faltan 3716 unidades, luego al menos $\lceil3716/244\rceil=16$ sitios. Como contraste, fijando sucesivamente las once clases del 11, anulando sus sitios y maximizando de nuevo cada primo posterior, obtuve una cota superior de 116062 para el peso de la unión. La primera cota ya basta y no requiere que los extremos de todos los primos se alcancen simultáneamente.

Las [siete listas del 5](../../packets/intermedio_siete/cinco.json) abarcan los tramos empezados en 683, 691, 701, 709, 719, 727 y 733. Recalculé los primos y cubrí los 39 788 pares $(n,x)$ con $683\le n\le738$ y $1\le x\le n$. El testigo de 734 desde 7 y la exclusión del 11 dan $L(734)=7$. Las dos ventanas junto con los testigos del 5 dan $L(n)=5$ en 735–738. Para esos cinco tamaños, los exponentes positivos permitidos son exactamente

$$
0<c<\frac{\log L(n)}{\log n}.
$$

Por debajo del extremo se pueden asignar clases arbitrarias a los primos adicionales. En el extremo y por encima los primos disponibles forman un subconjunto de los del siguiente corte primo, ya excluido. La cuenta de vectores solo se refiere a la lista fija de 7 a 733.

**Enlace acumulado.** [B-307](../../packets/tabla_fija/informe.md), [B-309](../../packets/ramas_cortas/informe.md) y [B-312](../../packets/arbol_grande/informe.md) dan $L(n)=5$ para 239–732. [B-306](../../packets/testigos_siete/informe.md) da $L(n)=7$ en 733 y en 739–906. Al insertar B-315 resultan 668 valores consecutivos entre 239 y 906, 498 con el 5 y 170 con el 7. Las entradas de esos otros paquetes son necesarias para la tabla acumulada. La prueba de los cinco tamaños nuevos se sostiene con los datos propios de B-315.

## 5. Fuentes, controles y relevo

Referencia local de la reserva `5a63ec0c40a033a0531fcf13f05549d47b81cca3`, copia y `main` inicial `517b5bd057e5f7f24890f40c9a8e444d45652d68`, rama `r20/lectura_final315`, estado 121, prioridad 14 y catálogo 255. Sin remoto configurado. Leí las instrucciones de la copia, estado, obstáculo, ficha, reserva y relevo de autor, y consulté las partes pertinentes del diario e intentos. Cotejé los siete SHA-256 de las fuentes de la ficha y los nueve del relevo de autor. Frente a la versión integrada de B-315 solo se había agregado el recibo del control breve.

Leí íntegros la prueba, el verificador de Python, el de C++ y los guiones del paquete. Los datos se comprueban con enteros. No repetí la búsqueda, los ensayos limitados por tiempo ni el redondeo del optimizador. Tampoco certifico su historia ni su portabilidad. Para los antecedentes revisé las pruebas escritas de B-306, B-307, B-309 y B-312 y los alcances pertinentes, sin asumir las ampliaciones de otros revisores. La [nota del 27](../../prior_work/parciales-27.md) recoge los antecedentes de Balsa, Beltran y Martini y el criterio de Jacobsthal del informe de julio. La transferencia de precios y la reutilización entre clases proceden del método de `arbol_grande` en B-312. El descuento con el 11 y el antecedente de 733 son de `testigos_siete` en B-306. No volví a consultar los sitios externos. No se necesita un veredicto externo para la clasificación.

Huellas SHA-256 de las fuentes de B-315, relativas a `research/packets/intermedio_siete`, y del control independiente.

~~~text
55e0bd4e2c729097bd3a545f91812e6088e7cf535bf1d2d610a6cea06fb51f31  informe.md
6af57d018794620fc647c1816a00d5496800e492d0e996788ddfa00e27135ac4  verificar.py
835a6008f2507648c1186a1599c73c291407cc1a4a4215e00d562277585a483d  precios.xz
f071166ae7c699a6d531085394bf89e2687fead538b2a0fa90cb935331ed89c4  flujo descomprimido
4fec26d71f062353307df892016dc87f653c942fcedd63622f6de412542f4dd0  734.json
03aaf40130ff820a81d6dd9db7ee5621568f50c15fb431c97619bcb645b45a55  cinco.json
2e14ba2c1ad51ff761a0380541dc40a195f51cffc15fd9735a9652fa80d960cb  tuplas.cpp
ab054a50e03a13e85d87cd93c74adf12bcd1b8590f021f7738afcea074b50856  tuplas.sh
74b5bd5b0d3f0982a7910039bf90a4d0cf8c6e6d8c354deba0f9744f6673ebdc  busqueda/adaptar.py
839d205030a74f2b614baedc61252ae4639aeb52041db20698fa2296be92152f  busqueda/repetir.sh
65cec556cbfbeb2b7d8de01531f3653b15055553d46821a4928e6dc151c5bb59  research/reviews/lectura_final315/control.py
~~~

Usé Python 3.12.14, g++ 14.2.0 y XZ Utils 5.8.1, un solo núcleo y un límite de memoria virtual de 2 GiB. Desde la raíz de la copia se reproducen las ejecuciones con los comandos siguientes.

~~~sh
a=research/packets/intermedio_siete
f=research/reviews/lectura_final315/control.py
python3 "$a/verificar.py" --completo --detalle
python3 -O "$a/verificar.py" --completo --detalle
bash "$a/tuplas.sh"
for p in "$a/verificar.py" "$f"
do
  python3 "$p"
  python3 -O "$p"
  python3 "$p" --self-test
  echo "$?"
  python3 -O "$p" --self-test
  echo "$?"
done
python3 "$f" --completo --detalle
python3 -O "$f" --completo --detalle
python3 experiment.py
python3 research/packets/testigos_siete/verificar.py
python3 research/packets/arbol_grande/verificar.py --completo --historia
python3 tools/verification/packet_gate.py lint-verifier "$f" --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

El verificador completo de Python dio `CONTROL_OK` en los dos modos. Las salidas coincidieron byte por byte. El recorrido del guion de C++ y su contraste final dieron

~~~text
PREFIJO 734..738 81793 filas 8376892 máximos 48055 padres 3535165 extensiones
CONTROL_OK clasificación a partir de las tuplas aportadas 7 en 734, 5 en 683..738, cuenta 1240896803466478878720000
~~~

Mi control de exhaustividad requiere `--completo`. La prueba breve parte de los dos prefijos dados y comprueba sus terminaciones, 48 bloques mediante coprimalidad, el grafo desde 433, los grados, los testigos del 5, el descuento y la primera fila de precios. En ambos modos se cotejan las huellas de los tres datos. La comparación de recuentos se efectúa al terminar el árbol, sin iniciar los conjuntos con los valores esperados. Para cada uno de los 96 niveles se registra «primo filas tuplas» con espacios simples y salto de línea final. El SHA-256 de la lista es `b477cecabf198060c8f5a1c27c1014d71890c5ac9100d274dab97d54ff398071`.

**Falsaciones.** Contrasté directamente los recortes para 405 combinaciones de vectores de longitud cuatro, pesos de 0 a 2 y costes entre cero y el peso total. En el ensayo sintético del 47, con ancla 12345, los pesos son $1+(x\bmod3)$ fuera de las clases anteriores y cero en ellas. El peso total es 780 y se toma coste 757 para ensayar el borrado. De los 68 949 pares de traslado y residuo, 482 cumplen la desigualdad estricta y 84 la igualdad. Se preservan los empates. Esta prueba contrasta la aritmética del recorte, sin afirmar que el coste sintético certifique los primos posteriores.

Con y sin `-O`, los controles negativos del autor rechazan siete cambios y mantienen los dos recortes de igualdad. Mi opción `--self-test` exige el motivo correcto de rechazo en 14 alteraciones, entre ellas la pérdida de un prefijo, el uso de dos copias iguales, un representante booleano, un bloque prolongable, un cambio en el 571, un máximo rebajado y la pérdida del margen estricto. Ambas opciones negativas dan código 10 y salida iniciada por `VIOLATION:`.

Como contraste auxiliar de los anchos de cifra tomé $w_x=(x(1+\lfloor t/3\rfloor)+7)\bmod t$ para $t\in\{31,621,128000000,2^{32}-1\}$ y los 70 mayores primos de $\mathcal P$. Obtuve los mismos máximos por acumulación escalar y por bloques. En los 280 casos detecté una rebaja de una unidad del máximo correspondiente. Este ensayo adicional se hizo por separado del modo breve.

**Antecedentes ejecutados.** En 43 el experimento dio cero huecos con el 3 y capacidad 41 al retirarlo. Su corte entero es estricto. El programa de B-306 dio 37 testigos para 169 tamaños y exclusión del 11 en los 150 inicios. El de B-312 dio `ANTERIORES 7 630 3340 239 682` y `CONTROL_OK completo 102 51840`. Es una reproducción de esos verificadores como apoyo al enlace de §4. El dictamen independiente que aquí se entrega concierne a B-315.

El avance paralelo de `main` hasta `bf8ba755198bfb8b6114054389c7b75e799c3b68`, versiones 125/14/259, conserva la ficha, la reserva, el relevo y las huellas de B-315. Se incorporó en esa referencia el alcance revisado de B-312. Los ficheros de los otros paquetes empleados aquí siguen idénticos. La entrega paralela de B-319 queda fuera de esta revisión.

**Resultados propios.** El modo breve consumió 1,032 s de CPU y 0,751 s con `-O`. La ejecución completa consumió 180,070 s de CPU y 179,487 s con `-O`. El máximo de memoria residente registrado fue 138 296 KiB. Las dos ejecuciones positivas de cada modalidad devolvieron 0 y coincidieron byte por byte. Las salidas relevantes fueron las siguientes.

~~~text
CONTROL_OK solo prefijos dados, para exhaustividad usar --completo sitios del 5 39788 comienzos en esas familias 1240896803466478878720000
ÁRBOL 81793 8376892 3364966026 clases revisadas, órbitas eliminadas 1752063 primera proyección {1,6} 131
CONTROL_OK árbol completo sitios del 5 39788 comienzos en esas familias 1240896803466478878720000
VIOLATION: 14 alteraciones detectadas
~~~

Además del guion, compilé `tuplas.cpp` con `g++ -std=c++17 -O3 -ftrapv -Wextra -Wall -Werror` y le pasé el flujo de `xz -dc precios.xz`. Cotejé los dos vectores finales directamente con los cien residuos y su reflejo. Los 96 recuentos coincidieron con los de ambos controles de Python, con la huella de niveles indicada arriba.

El análisis estático del control terminó sin errores ni avisos. Pasaron `git diff --check` y el control local de archivos públicos. También comprobé los espacios con `git diff --no-index --check` sobre cada archivo nuevo frente a `/dev/null`, sin diagnósticos.

**Límite y siguiente ensayo.** El papel del punto de grado 21 queda demostrado para estas coberturas. Su existencia en un único tamaño no fuerza ese perfil para otros intervalos, ni da una mejora de $1/e$ para el #688. Para contrastar la rigidez en otro cociente de primoriales, el primer paso sería calcular la proyección de las tuplas que sobreviven y comprobar si admite dos ventanas consecutivas. Para una clasificación por parejas conviene después comparar el número de huecos aislados y la capacidad de los primos restantes antes de intentar forzar las aristas.
