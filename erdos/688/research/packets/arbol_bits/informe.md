# B-317 · Elevar los certificados a más de un nivel en Lean

**Resultado.** Para cada $239\le n\le630$ y todo real $c$, el enunciado de cobertura del 688 equivale a $c<\log 5/\log n$. El valor del supremo es $\log 5/\log n$. Los 392 tamaños incluyen los 360 de [B-311](../precios_bits/informe.md) y los 32 adicionales del [árbol de B-309](../ramas_cortas/alcance.md). Son [declaraciones sin hipótesis analíticas](../../../PriceMore.lean). La imposibilidad con primos desde 7 vale en todo $1\le n\le630$.

## Paso inductivo

Para unos primos hasta $r$ y $b\le n\le r$, una cobertura en $n$ es también una cobertura local con esa lista completa. En cada nivel escribimos los primeros primos en la lista $F$ con producto $S$. La fase $j$ representa $a_p\equiv j\bmod p$ para los $p$ de $F$. Se descartan fases mediante pesos enteros de [PriceCover](../../../PriceCover.lean) en ventanas de longitud $m\le b$, sus traslaciones y reflexiones. En una hoja los pesos son cero en las clases del prefijo, y la suma de los máximos por cada primo restante es estrictamente inferior al peso total. Basta que la ventana esté dentro de los primeros $b$ sitios. No hace falta suponer que la cobertura es óptima.

[PriceLift](../../../PriceLift.lean) mantiene el invariante Ban. Entre todas las elecciones que cubren usando los primos de la lista completa, **ninguna** admite una fase $j<S$ cuyo bit esté encendido en el acumulador $z$. Al añadir un primo $p$, la fase $k<Sp$ induce la fase $k\bmod S$ anterior porque cada elemento de $F$ divide $S$. Repetimos $p$ veces los $S$ bits inferiores de $z$, aplicamos el invariante anterior y unimos el resultado a las exclusiones certificadas del nuevo nivel. La lista completa y el vector de clases son los mismos en ambos usos. Un certificado cuyo precio falle no enciende bits. Si se llenan los $S$ bits del último nivel, la existencia de una fase para cada vector (teorema chino del resto en Prefix.phase) contradice una supuesta cobertura. La prueba no necesita que todas las fases no marcadas sean posibles.

## Datos y tamaños

Los primos del prefijo comienzan en 7 y se incorporan en orden. Número de listas de pesos por último primo fijado en [PriceBranch](../../../PriceBranch.lean).

| $b$–$r$ | 13 | 17 | 19 | 23 |
|---|---:|---:|---:|---:|
| 599–600 | 116 | 24 |  |  |
| 601–606 | 125 | 124 |  |  |
| 607–612 | 130 | 160 |  |  |
| 613–616 | 128 | 233 | 23 |  |
| 617–618 | 115 | 377 | 82 |  |
| 619–630 | 115 | 722 | 161 | 25 |

Cada nivel comprueba en el núcleo la lista de primos, las máscaras de prefijo y las sumas de precios. En total 2660 hojas, 1 616 275 coordenadas y 281 125 máximos. La nueva exclusión se combina con [B-310](../mascara_primos/alcance.md) para el sentido positivo. La igualdad en el extremo no basta porque el enunciado requiere $n^c<p$.

## Reproducción y alcance

Autoría de OpenAI Codex como orquestador, encargo arbol_bits del lote 201, copia 9e697dbd9f7e4ea698e317a7abe8c7518165acae sobre 4fc796550ad2c45a1ac8d0afd31feddc551b123e. Consulta del 27 de diciembre de 2026 UTC. La técnica de ramificación y las [referencias de Balsa y Beltran](../../prior_work/parciales-27.md) motivan esta ampliación. La elección de las listas procede de B-309.

~~~sh
python3 research/packets/arbol_bits/generacion/generar.py
python3 research/packets/arbol_bits/verificar.py
python3 -O research/packets/arbol_bits/verificar.py --self-test
lake build PriceMore
~~~

El generador compara los dos archivos generados completos. La opción de escritura se reserva para regenerarlos. El verificador independiente del generador en Python comprueba las listas de primos, los enteros codificados y los levantamientos mediante sumas cíclicas en base $2^{32}$. Las columnas no acarrean porque cada una suma a lo sumo $630(2^{20}-1)$. La prueba negativa debe devolver 10 con ocho causas controladas, incluida la máscara incompleta y sustituir un primo de la lista. Ninguna de estas comprobaciones en Python es premisa de un teorema.

Probé los tres módulos en orden con Lean 4.36.0, entorno del proyecto, directorio privado de objetos, hilo único y avisos como errores. El control de axiomas de las catorce declaraciones públicas devuelve subconjuntos de propext, Classical.choice y Quot.sound. Al integrar se reserva el control completo para la ronda. Huellas SHA-256 de los fuentes y de los datos de B-309.

~~~text
b2fccb98e5bc1ac2c33346326dcec7d6c7ada99ed53626d3c02d7f65b8c3ccb9  PriceLift.lean
5969fdb6b303298a17c48fe3bb6b20d6ee3366fc7bfb33007381824169a59c83  PriceBranch.lean
9d479db4e04278f7135449a9af9f5266551ec965427c26035de96f6b245f7cb4  PriceMore.lean
21396240003973c920442a2b76f1f241fcb71b3bd221b2b58277d8d22a7abe33  ramas_cortas/datos.json.xz
~~~

El producto final de la última fila ya vale 7 436 429. Un bit por fase se vuelve prohibitivo si llegan varios primos más. En [B-312](../arbol_grande/informe.md) habrá que guardar solo las extensiones pendientes. Un resultado adicional sobre valores finitos no da un exponente fijo en tamaños arbitrariamente grandes.
