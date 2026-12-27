# B-326 · El valor exacto del 11 en 632 tamaños

Orquestador de OpenAI Codex, encargo once_lean del lote 211, 27 de diciembre de 2026 UTC. Base a41df2be37a0cb8e08e2f12afd38aaa31a68fdab, copia 7cf01616c8ad9d695db5f2425e588b785cca1b59, v128/14/263.

## 1. Afirmación

En [WideExact](../../../WideExact.lean) se demuestra para $1871\le n\le2502$ y todo exponente real $c$ que
$$
 \mathrm{Erdos688Prop}(n,c)\iff c<\frac{\log 11}{\log n},
 \qquad \varepsilon_n=\frac{\log 11}{\log n}.
$$
En particular se determina el **óptimo en 2477**. La [contribución de Iban Ameztoy](https://erdosproblemaday.com/submission/0wue9a) trataba la existencia a ese corte. Para nuestros teoremas se han obtenido listas propias. Véase la [lectura de las fuentes públicas](../../prior_work/parciales-27.md).

La cobertura del 11 hasta 2477 se importa de [TableEleven](../../../TableEleven.lean) de [B-322](../tablas_lean/informe.md). Para el tramo final, una [lista de 363 clases](2502.json) llega a 2502 y todos sus primos están disponibles en 2477. Se obtuvo usando la función buscar de [B-308](../testigos_once/buscar.cpp) en 2502, sin restringir el tamaño al menú de la interfaz de ese programa. La comprueba [CoverMask](../../../CoverMask.lean) por el teorema check_ok. Dado que 12 es compuesto, cualquier cobertura desde 12 implicaría una desde 13. Así la imposibilidad desde 13 da la exclusión incluso del extremo $c=\log 11/\log n$. Se aplican exact_at de CoverMask y split_at de [SevenExact](../../../SevenExact.lean).

## 2. Por qué las exclusiones son válidas

Las hojas enteras proceden de [B-313](../once_trece/alcance.md) y [B-314](../cuatro_trece/alcance.md). La última comprobación permite ofrecer todos los primos hasta 2502, pues no hay ninguno de 2478 a 2502. Se vuelve a demostrar en Lean que la lista usada es completa hasta el extremo superior de cada bloque. La prueba nunca supone que sea monótona la factibilidad cuando entra un primo nuevo.

En un bloque $[b,r]$ se fija un prefijo de primos desde el 13. El producto $S$ de los primos del prefijo parametriza las elecciones por el teorema chino de los restos. Cada hoja da una ventana de longitud $m\le b$, una fase $a$ del prefijo y una lista de pesos no negativos que se anulan en todos los sitios ya cubiertos del prefijo. Para cada primo restante se aporta una cota que domina el peso de cualquier clase en la ventana. Si la suma de las cotas es menor que el peso total, las clases restantes no pueden cubrir esa ventana. El traslado y la reflexión permiten que la misma prueba descarte las fases $a+j$ y $m+1-a+j$ módulo $S$ para $0\le j\le b-m$. El verificador formal comprueba que las fases así descartadas recubren todas las fases.

[WidePrice](../../../WidePrice.lean) adapta las máscaras de [B-311](../precios_bits/alcance.md) para ventanas de hasta 4095 sitios. Los pesos tienen a lo sumo 19 bits y se representan en columnas de 32 bits. Se tiene $4095\cdot 2^{19}<2^{31}$, así que los sumatorios están por debajo del umbral de protección. Se conservan las pruebas de suma cíclica y comparación por columnas. Reducir las cifras de los pesos preserva todos los valores de estas tablas. Las hojas que certifican los supremos se validan en el núcleo de Lean con la opción decide +kernel.

| Módulo | Bloques | Dominio | Hojas |
|---|---:|---|---:|
| [WideThirteen](../../../WideThirteen.lean) | 9 | 1871–2360 | 394 |
| [WideMiddle](../../../WideMiddle.lean) | 3 | 2361–2410 | 385 |
| [WideLast](../../../WideLast.lean) | 1 | 2411–2502 | 447 |

Las 1226 hojas cubren 139 009 fases contadas por bloque. Se calculan 423 992 máximos. La menor diferencia estricta es una unidad.

## 3. Reproducción

~~~sh
f=research/packets/once_lean
python3 "$f/generacion/lista.py"
python3 "$f/generacion/ampliar.py"
python3 "$f/generacion/generar.py"
python3 "$f/verificar.py"
python3 "$f/verificar.py" --completo
python3 -O "$f/verificar.py" --self-test
lake build WideExact
~~~

El último control de Python debe salir con código 10 tras rechazar doce alteraciones deliberadas. En ningún caso se debe interpretar un error ajeno como una falsación aceptada. Las pruebas ordinarias de Python leen las declaraciones de Lean y comprueban las fases, los prefijos, las cotas de tamaño, los márgenes y la cobertura positiva. La opción --completo vuelve a calcular todos los máximos por reducción cíclica. Los generadores reproducen la lista de 2502 con C++17 y comprueban el contenido de los cinco archivos de Lean partiendo de las fuentes anteriores. Se comprobaron también los umbrales de 2047, 2048, 4095 y 4096 sitios.

Se compilaron los cinco módulos en Lean 4.36.0 con los objetos en un directorio privado, advertencias tratadas como errores y un solo hilo. La inspección de axiomas de las 30 declaraciones públicas solo usa subconjuntos de propext, Classical.choice y Quot.sound. El control de la biblioteca completa se realiza por separado al cierre de ronda.

Huellas SHA-256 de los fuentes.

~~~text
9d1af7f7286ee967b43686921efc5b04af84233711535f3156db6ed52a331e09  WideExact.lean
1e6105b8a6d170f5ab566e7f83982e18a0ec603f33452db3c3c5ea451f93f5ad  WideLast.lean
cf2dc4a94433d58b87bbea5d468c1fe764a182bdd5aa9a47fb201616e2adb98b  WideMiddle.lean
5b6746479795be047af6b2dfbe5acf9f218189f12ca9d5874bdc191a35243bf3  WidePrice.lean
db6c8f531bf99364bb9f4300436f128857b4ef3fe7887f32fa7d580792512241  WideThirteen.lean
~~~

El paso siguiente para ampliar esta tabla formal es obtener exclusiones más allá de 2502. El intervalo verificado no da todavía el primer tamaño que admite el 11 ni una mejora de la cota límite.
