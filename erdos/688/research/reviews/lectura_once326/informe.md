# B-326 · Revisión independiente del valor exacto del 11

**Dictamen favorable** al [informe de once_lean](../../packets/once_lean/informe.md) y a los tipos de [WideExact](../../../WideExact.lean). Para cada entero $1871\le n\le2502$ y todo real $c$,

$$
\mathrm{Erdos688Prop}(n,c)\iff c<\log(11)/\log(n),
\qquad \varepsilon_n=\log(11)/\log(n).
$$

Son 632 tamaños. En particular, el 11 es óptimo en 2477. Esta formalización alcanza el intervalo ya obtenido por cálculo en [B-320](../../packets/buscar_trece/alcance.md). El [antecedente de Iban Ameztoy](../../prior_work/parciales-27.md) aportaba existencia en 2477. La estrategia de precios y tramos procede de David Balsa y Juan Beltran. Usé las listas propias del proyecto y la nota local sobre las dos referencias públicas.

Revisión por OpenAI Codex, agente `lectura_once326`, lote 215, 27 de diciembre de 2026 UTC. Autor de B-326, el orquestador como `once_lean`, lote 211. Intenté refutar la conclusión buscando un primo ausente, un testigo que anticipase la entrada de un primo, una cifra truncada, una fase omitida, una llamada con otra tabla o una igualdad admitida en el extremo. El criterio de cierre fue reconstruir ambas implicaciones y comprobar todas las listas y cotas.

## 1. Extremos y testigos

Escribo $C(q,n)$ para [Feasible](../../../CoverMask.lean). Se fija una función de residuos **antes** de exigir para cada $1\le x\le n$ un primo $q\le p\le n$ que cubra $x$. El primo puede variar con $x$. Su clase permanece fija. [RealBridge](../../../RealBridge.lean) sustituye la desigualdad inferior por $n^c<p$.

* En [TableEleven](../../../TableEleven.lean) comprobé las 82 listas de [B-308](../../packets/testigos_once/testigos.json), 26 445 clases, y la unión de los bloques adyacentes hasta 2477. `ending` aporta otras 363 clases idénticas a [2502.json](../../packets/once_lean/2502.json) para 2477–2502. En 2477 la prueba conjunta usa la tabla de B-322. `check_ok` exige primos crecientes hasta el **extremo inferior** $b$, con representantes menores que el primo, y todos los bits de los sitios hasta el superior $r$. El bit cero viene de la lista vacía. Para $u=\min(k,p-2)$ se descartan divisores de 2 a $u+1$ y se exige $2\le p<(u+2)^2$. Eso alcanza la raíz. Restringir los sitios conserva la elección en todo el bloque.
* Rehice los conjuntos de primos por criba y quité de $[1,r]$ las progresiones de cada lista. No quedaron huecos. En la primera lista, el sitio 1217 solo lo cubre el primo 1871. En `ending`, el sitio 2475 depende del 2477 y el 2502 solo lo alcanza el 673. El histograma de grados en 2502 es $2156,326,16,3,1$ para grados $1,2,3,4,63$, respectivamente. Da 429 incidencias excedentes y 2345 pares. La lista de B-320 en el mismo tamaño es distinta.
* `no_thirteen` combina las 13 exclusiones siguientes. Una cobertura desde 12 implicaría una desde 13 porque 12 es compuesto. Si $n^c\ge11$, todos los primos admisibles superan 11, incluso en la igualdad. Si $n^c<11$, sirve $C(11,n)$, también para $c\le0$. Como $n>1$, esto identifica un intervalo abierto por la derecha y el mismo supremo positivo al restringir a $c>0$.
* Cotejé la vía de [CoverCut](../../../CoverCut.lean) y [Seven.split_at](../../../SevenExact.lean). Los exponentes admisibles están acotados por 1. Para cada exponente admisible $c$ existe $d>c$ con $n^d<\lfloor n^c\rfloor+1\le p$ para todos los primos usados. La recíproca general de `admissible_lt_sup` requiere $c\ge0$. `successor_iff` la aplica en $\log_n11>0$. `lower` usa exponentes intermedios y `exact_at` reúne las cotas. En `split_at` la vuelta usa directamente la lista, sin restricción de signo. Las dos especializaciones en 2477 no añaden premisas.

## 2. Reconstrucción de la exclusión

Para $b\le n\le r$ se permiten incluso los primos de $[13,r]$ para cubrir $[1,b]$. [PricePrime](../../../PricePrime.lean) asegura la inclusión de todos ellos por división de prueba. En cada bloque verifiqué además la igualdad de listas. Los primeros primos $F$ dividen $S=\prod_{p\in F}p$. Por el teorema chino de los restos sus clases tienen un representante común $j<S$. Los restantes forman $R$.

En cada hoja de [WidePrice](../../../WidePrice.lean), las cifras de $z$ en base $B=2^{32}$ corresponden en orden ascendente a $x=1,\ldots,m$. La máscara conserva 19 bits por cifra. [PricePack](../../../PricePack.lean) permite reconstruir el resultado con los pesos $w_x$. Su suma $T\le4095\cdot2^{19}<G=2^{31}$ excluye acarreos. Para $p>0$, al reducir módulo $B^p-1$ se agrupan los índices $x-1$ por resto. El entero obtenido es a lo sumo $(G-1)(B^p-1)/(B-1)<B^p-1$. Es el resto exacto de [PriceCyclic](../../../PriceCyclic.lean), igual a $T$ para $p=1$. Dada una cota $t<G$ y una carga $v<G$, se tiene $0<G+t-v<B$. Así la resta de [PriceOrder](../../../PriceOrder.lean) opera sin préstamos y su bit alto queda encendido exactamente si $v\le t$.

Los índices $x-1\equiv a-1\bmod p$ para $p\in F$ deben tener peso cero. [PriceLeaf](../../../PriceLeaf.lean) asocia la cifra baja de las cotas al primer primo de $R$, tanto al probarlas como al sumarlas. Cada clase de un primo libre alcanza a lo sumo una clase de índices bajo $x\mapsto x+h$ o $x\mapsto m+1-x+h$. Para $0\le h\le b-m$ se excluyen por tanto las fases $a+h$ y $m+1-a+h$ módulo $S$. En ambas, cada acierto del prefijo procede de un peso nulo. Una cobertura cobraría todos los pesos positivos al menos una vez, en contradicción con $T\le\sum_{p\in R}t_p<T$.

[PriceWindow](../../../PriceWindow.lean) recupera el desplazamiento del bit $j$ o $S+j$ de la tira. La reflexión suma $S$ antes de restar $a$ en naturales. [PriceCover](../../../PriceCover.lean) permite mantener la función de la supuesta cobertura. La versión de 19 bits da cero a una hoja inválida. Tener los $S$ bits inferiores encendidos garantiza una ventana válida para cada elección. La orientación y el desplazamiento pueden depender de $j$.

## 3. Contraste independiente y falsaciones

[control.py](control.py) lee las declaraciones y sus aplicaciones. Coteja los literales en grupos hexadecimales de ocho cifras con [B-313](../../packets/once_trece/datos.json.xz) y [B-314](../../packets/cuatro_trece/datos.json.xz). La comprobación de fases usa directamente tuplas de residuos módulo cada primo del prefijo. Para cada máximo construí filas consecutivas de $p$ pesos y sumé columnas ordinarias con ceros al final. Las clases vacías aportan cero. El cálculo completo exige igualdad con cada cota, aunque para la prueba basta la desigualdad.

| Módulo | Extremos superiores desde 1871, sin saltos | Hojas |
|---|---|---:|
| [WideThirteen](../../../WideThirteen.lean) | 1970, 2038, 2128, 2190, 2238, 2280, 2310, 2340, 2360 | 394 |
| [WideMiddle](../../../WideMiddle.lean) | 2380, 2398, 2410 | 385 |
| [WideLast](../../../WideLast.lean) | 2502 | 447 |

* Resultaron 2 800 363 pesos, 423 992 máximos de 478 386 764 clases y 139 009 tuplas sumadas por bloque. Los dos primeros periodos son 221, los diez siguientes 4199 y el último 96 577. Los márgenes van de 1 a 531. El mayor peso es 131 072 y la mayor suma, 170 099 071. El recorte deja intactos los datos.
* En 1155 hojas $m\ge2048$. Probé además longitudes 2047, 2048 y 4095 con pesos hasta $2^{19}-1$. El rechazo de 4096 refleja el predicado formal. Incluso $4096(2^{19}-1)<G$, de modo que no demostraría un desbordamiento.
* Si se omite el último desplazamiento se pierden 374 fases entre bloques. En 725 hojas $a>m+1$. Sustituir $m+1+S-a$ por la resta truncada $\max(0,m+1-a)$ deja 56 364 fases sin marcar. Quitar el 2477 de `ending` o cambiar su clase de 2475 a 2476 tampoco funciona.
* El último bloque usa $F=(13,17,19,23)$ y los 358 primos de 29 a 2477. No entra ninguno entre 2478 y 2502. Si se concede ya el 2503, su precio en cada ventana es $\max w$ porque $m<2503$. En las 447 hojas el margen anterior es a lo sumo 75 y $\max w\ge128$. **Ninguna** hoja original paga ese primo sin cambios.

## 4. Ensayo aparte para el primer primo nuevo

En `extension` del control completo probé una modificación de esas mismas hojas. Es un cálculo del revisor, fuera del dictamen de Lean y pendiente de contraste independiente. Aprovecha que $2503-2411=92$. Se añaden 46 ceros por lado y se sustituye $a$ por $a+46$. La ventana crece en 92, por lo que ambos intervalos de fases se trasladan exactamente en 46 y siguen cubriéndolas todas. Al 2503 se le asigna $\max w$.

Recorro los sitios añadidos desde cada extremo antiguo hacia fuera, primero a la izquierda. Si el prefijo no alcanza el sitio $y$, incremento su peso en el mínimo de las holguras
$$
 t_p-\sum_{x\equiv y\bmod p} w_x
$$
sobre todos los primos libres, incluido el 2503. Solo cambian esas cargas. El margen estricto se consigue en 442 hojas. Para los índices $0,1,2,4,5$ de B-314, numerados desde cero, reinicio elevando en 31 las diez primeras cotas libres. Tras ambos bordes recorro asimismo los sitios interiores de izquierda a derecha.

Recalculé las cargas por columna en las 447 hojas resultantes y el margen mínimo frente a las cotas propuestas fue **17**. El siguiente primo es 2521. La segunda [lista de B-320](../../packets/buscar_trece/testigos.json) cubre hasta 2520 con los primos disponibles en 2503. Este ensayo da por separado $L(n)=11$ para $2503\le n\le2520$. Para formalizarlo bastaría emitir estas hojas y la lista y volver a aplicar `exclude19` y `check_ok`. B-326 termina en 2502. El encargo separado B-329 estudia la continuación.

## 5. Trazabilidad

Base `85c3f6550044209900b9fd6ddd0c0ccfaf4ebc17`, copia `139ac6cf03c54b12a934e8dbb07092c6d7fcffd3`, versiones 129/14/266, sin remoto. Cotejé los 20 SHA-256 de la ficha y los 11 del relevo de autor en el [catálogo](../../../docs/research/priority-state.json). Desde la integración `f523f40396085edd8aed83927de9a005fc12b9cd` solo se añadió el recibo al paquete. En `main` hasta `94a2c7d609cce0f14743ebf474c8e22dea0b3c9e`, versiones 130/14/269, se mantienen las fuentes y los datos.

No ejecuté Lean ni repetí la búsqueda. El proyecto fija Lean 4.36.0. [Lake](../../../lakefile.toml) incluye los cinco módulos y [la compuerta](../../lean/compuerta.sh) los 30 nombres públicos. Cotejé la lista de teoremas con el registro del orquestador `wide_audit.log`. Solo aparecen `propext`, `Classical.choice` y `Quot.sound`. Se imprimen además los tipos de `exact_2477`, `exact_eleven`, `cover_1871_2502` y `split_2477`. Leí `split_eleven` directamente en la fuente. `widePrices326.log` estaba vacío. La reproducción formal completa y la promoción quedan a cargo del orquestador. No se determina el primer tamaño que admite el 11 ni el 13, ni se avanza en la cota asintótica de las partes I y II.

Python 3.12.14, biblioteca estándar, una CPU. Los tres modos del control propio dieron resultados idénticos con y sin `-O`. El modo normal cotejó todos los literales y recalculó tres máximos por hoja, 3678 en total. El modo completo recalculó todos y comprobó el ensayo del §4. Ambos imprimieron `CONTROL_OK` y devolvieron 0. `--self-test` rechazó 18 mutaciones por la causa esperada con `VIOLATION:` y salida 10. Los controles aritméticos son independientes del generador y de la ejecución de Lean. También pasaron el control estático, el de espacios de Git y el de archivos públicos. Por separado, los generadores de autor confirmaron los cinco módulos y su verificador aceptó los datos y rechazó doce mutaciones.

~~~sh
p=research/packets/once_lean
python3 "$p/generacion/ampliar.py"
python3 "$p/generacion/generar.py"
python3 "$p/verificar.py"
rc=0
python3 -O "$p/verificar.py" --self-test || rc=$?
test "$rc" -eq 10
f=research/reviews/lectura_once326/control.py
python3 "$f"
rc=0
python3 "$f" --self-test || rc=$?
test "$rc" -eq 10
python3 "$f" --completo
python3 tools/verification/packet_gate.py lint-verifier "$f" --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

Huellas SHA-256 de las fuentes principales, del control y del registro consultado.

~~~text
5b6746479795be047af6b2dfbe5acf9f218189f12ca9d5874bdc191a35243bf3  WidePrice.lean
db6c8f531bf99364bb9f4300436f128857b4ef3fe7887f32fa7d580792512241  WideThirteen.lean
cf2dc4a94433d58b87bbea5d468c1fe764a182bdd5aa9a47fb201616e2adb98b  WideMiddle.lean
1e6105b8a6d170f5ab566e7f83982e18a0ec603f33452db3c3c5ea451f93f5ad  WideLast.lean
9d1af7f7286ee967b43686921efc5b04af84233711535f3156db6ed52a331e09  WideExact.lean
91537581e904f4a1de21cddf15c097bef4efbef80abfbee7e4d748fdfdef3fc5  TableEleven.lean
61cd6b4934c42a2d6a4464ef6186a432e8ce52fd1655e48dc180771f2c486bcc  RealBridge.lean
b562c01fdd17d2ce1b4f3ba743773f74df6313fcb7d722ab0081ac3bfa12af70  buscar_trece/testigos.json
0423fb2e50b94bfa2fc134f3591644de7dc4ab536796193aec6d7cd7dd2c9e0f  wide_audit.log
c3872be0f641b51e3a373b86950898d5ecead84f76cf026cd6bd43216778129b  control.py
~~~
