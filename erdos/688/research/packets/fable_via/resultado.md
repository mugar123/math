# B-254 · Encargo a Fable 5.2 y contraste del fragmento anterior

Orquestador, 27 de diciembre de 2026 UTC. Base de reserva 6c33dde6abd1a31785e422d3082ba26153ccff69, copia a7fbcd440defa03789e7654ef8a4010891b066fd, versiones 82/13/142. **Encargo suspendido. No hay un informe producido por Fable 5.2.** El experimento de la segunda parte es una comprobación local del orquestador sobre una propuesta anterior de Fable 5.1.

## 1. Qué modelo produjo cada salida

Las tres ejecuciones de Claude Code 2.1.355 pidieron expresamente el modelo pedido por el usuario. La huella del encargo, de 111.830 bytes, fue siempre `11921c20de35980b9c6dc665106d222d4c025ece0d9cd5eebf07e47a407766f4`. Se conservan las [huellas de las fuentes de la copia](informe.sha256).

| Registro | Resultado |
|---|---|
| [Primer intento](limite_salida.json) | Selección inicial de Fable 5.2. El registro menciona también 5.1. El cliente agotó su longitud de salida. |
| [Segundo intento](registro_fragmento.json) | Con esfuerzo medio y la misma entrada, el cliente atribuye cero tokens de salida a 5.2 y la generación a 5.1. El texto final conservado empieza en mitad de una fórmula anterior al §5. |
| [Solo 5.2](registro_exclusivo.json) | Con selección exclusiva de 5.2, el cliente informa `stop_reason=refusal`, cero tokens de salida y la categoría `cryptanalysis`. No identifica qué parte del texto lo provocó. |

No hay base para atribuir al rechazo un motivo más preciso ni para afirmar que causó los cambios de modelo de las dos primeras ejecuciones. La ficha se suspende después de la respuesta explícita de 5.2. No se encarga el mismo trabajo a otro modelo. El [fragmento conservado](fragmento.md) se deja íntegro como registro de la ejecución anterior. No se reconstruyen las secciones ausentes.

## 2. Qué permite estudiar el ensayo finito

En el §7 del fragmento se propone tomar, para cada longitud $N$, todos los primos $N^{3/5}<q\le N^{17/20}$ y elegir una sola clase por primo para **minimizar** la unión dentro de $1,\ldots,N$. Esta variante concreta ilustra el problema de la unión en una fila, estudiado ya en [ronda 2](../../../concentracion/ronda2/union/obstrucciones/RESULTADOS.md) y, con exigencias simultáneas distintas, en [B-208](../una_opcion/alcance.md).

Para ver por qué una **cota inferior** $\delta N$ con $\delta>0$ fija para toda elección y todo $N$ grande sería útil, fijemos $p$ entre $n^{0{,}368}$ y $n^{0{,}374}$. Su única clase seleccionada tiene $N_p=n/p+O(1)$ posiciones en orden creciente. Una clase de otro primo $q$ se convierte en una clase de los índices $1,\ldots,N_p$ porque el paso $p$ es una unidad módulo $q$. En la banda del ensayo con $N=N_p$, se tiene $q>n^{0{,}374}$ para $n$ grande, pues $(1-0{,}374)3/5>0{,}374$. También $q<n$. Por ello cada posición tocada tanto por alguno de estos $p$ como por algún $q$ usado en su fila tiene al menos un primo fuera del primer grupo. Si allí se cuentan $k$ filas del primer grupo con cruce, el exceso es al menos $k$. Se deduciría
$$
 W/n\ge\delta\log(0{,}374/0{,}368)+o(1).
$$
Este argumento elemental no utiliza proposiciones ausentes del fragmento. El valor observado para una asignación concreta en una fila da una cota **superior** para su mínimo. La implicación pide una cota en la otra dirección.

## 3. Búsqueda y verificación independiente del recuento

La [búsqueda en C++17](ensayo.cpp) hizo nueve arranques por tamaño. Usó uno, dos y tres centros, un desplazamiento proporcional al primo, una condición cúbica de la propuesta con centro auxiliar donde no se aplica y cuatro inicios pseudoaleatorios reproducibles. En cada barrido se mezcla el orden de los primos, se retira la clase de uno de ellos y se minimiza cuántos sitios vacíos cubriría la clase nueva. Se mantiene la clase anterior en un empate con el mínimo. Solo se cambia si desciende estrictamente el tamaño de la unión y se termina al realizar una pasada sin descenso.

Los extremos de las franjas se contrastaron usando potencias enteras. Para $N=1000$ la búsqueda compara todos los costes con un segundo bucle directo en cada barrido. El [recuento separado en Python](comprobar_ensayo.py) reconstruye las incidencias, grados y parejas de los 45 testigos sin reutilizar las multiplicidades de C++. Comprueba todas las alternativas de un solo cambio en los nueve testigos de 1000 y las de cuatro primos en cada mejor testigo de tamaño mayor. Son 226.338 alternativas en el control externo. No se dispone del §2 del fragmento para comparar con su ejemplo concreto de 1000.

| $N$ | Primos | Mejor unión encontrada | Densidad | Incidencias | Parejas con multiplicidad | Mayor grado |
|---:|---:|---:|---:|---:|---:|---:|
| 1.000 | 53 | 174 | 17,4000 % | 316 | 187 | 4 |
| 10.000 | 314 | 1.876 | 18,7600 % | 3.341 | 2.298 | 18 |
| 30.000 | 741 | 5.916 | 19,7200 % | 10.242 | 5.810 | 6 |
| 100.000 | 1.871 | 20.520 | 20,5200 % | 34.360 | 18.704 | 8 |
| 300.000 | 4.398 | 63.373 | 21,1243 % | 103.403 | 69.011 | 179 |

En los [perfiles completos](perfiles.tsv), cada fila registra $N$, semilla, número de primos, unión inicial y final, número de pasadas, incidencias, parejas, histograma de grados desde cero y residuos en orden creciente de primos. SHA-256 del archivo `003caf83d9fbcc8f681447408e7f55c58fd300b3dde79add591dd88df5a95160`.

```sh
f=research/packets/fable_via
g++ -std=c++17 -O3 -march=native -Wall -Wextra -Werror "$f/ensayo.cpp" -o /tmp/ensayo688b254
/tmp/ensayo688b254 | cmp - "$f/perfiles.tsv"
python3 "$f/comprobar_ensayo.py"
python3 -O "$f/comprobar_ensayo.py"
python3 -O "$f/comprobar_ensayo.py" --self-test
```

Las dos comprobaciones positivas devolvieron 0. Al cambiar una clase del primer testigo, los dos modos detectaron el histograma incorrecto y devolvieron 10. El recuento no certifica el óptimo global.

## 4. Precauciones matemáticas

* Si $t$ es el grado, $I=\sum t$ y $P=\sum\binom t2$, Cauchy da $I^2\le |\{t>0\}|(I+2P)$. Una pequeña unión exige muchas parejas. El recíproco falla para un solo centro con muchas parejas. Tampoco se deduce que todo índice cubierto tenga grado alto.
* La distribución aproximadamente uniforme de cada clase en submódulos no implica esa misma distribución para la unión si la multiplicidad varía. El paso de los recuentos con peso al soporte necesita una estimación adicional. No se aceptan como pruebas ni la propagación del §5 ni la afirmación de equidistribución del §6.
* Ni un aumento ni un descenso en cuatro tamaños de una búsqueda local decide el comportamiento asintótico. Se descarta la regla de decisión fuerte del §7. Una demostración de la cota inferior uniforme de §2 sigue abierta. El ensayo no rompe $1/e$ y no confirma una vía más rápida.
