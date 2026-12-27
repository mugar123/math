# Ronda 24 · Qué pérdida bastaría para bajar de 0,36

**26 de diciembre de 2026. La cota general sigue en $1/e\approx0{,}36787944$.** Se han reducido las familias de elecciones que hay que estudiar. La estimación que decidiría el resultado sigue abierta. No se ha determinado el orden de $\varepsilon_n$ ni se sabe si tiende a cero.

## 1. Qué falta en términos medibles

Si un entero pertenece a $d$ de las clases, contamos $(d-1)_+$ aciertos desperdiciados. La pérdida de una elección es la suma de esos desperdicios dividida por $n$. Una cobertura con corte fijo $c$ tendría pérdida total a lo sumo $\log(1/c)-1+o(1)$ por el número de aciertos disponibles. La pérdida de cualquier parte de las clases es como máximo la total.

Con $c=0{,}36$ el presupuesto límite es
$$
 W=\log(25/9)-1=0{,}021651247531\ldots
$$
Así, bastaría demostrar que hasta la mejor elección en una sola franja por encima del corte desperdicia una proporción estrictamente mayor que $W$, con un margen fijo. Para mejorar $1/e$ en cualquier cantidad, bastaría un margen fijo positivo de pérdida en una franja situada estrictamente por encima de $1/e$.

En la franja de primos $n^{0{,}36}<p\le n^{0{,}48}$ estudiamos familias calculables de elecciones. Llamamos **palabra** a la información que basta para que el algoritmo produzca una elección. Puede incluir muestras de clases e índices auxiliares. Para cada familia denotamos por $R_n$ la pérdida mínima entre todas sus salidas. Las cifras de esta tabla son **hipótesis suficientes pendientes de prueba**.

| Método | Bastaría demostrar $\liminf R_n\ge$ | Ventaja y coste |
|---|---:|---|
| [B-197](research/packets/penalizacion/alcance.md) y [B-198](research/packets/penalizacion_lean/informe.md) | $0{,}033776$ | Factor $39/25$. El logaritmo del número de palabras es $O(n^{0{,}22}\log^{10}n)$. Paso condicional al exponente en Lean. |
| [B-199](research/packets/comun_precio/alcance.md) | $0{,}031542$ | Mismas listas, con otra regla que tiene en cuenta las clases compartidas. Prueba escrita revisada. |
| [B-200](research/packets/sustitucion/alcance.md) | $0{,}021651248$ | Error aditivo que tiende a cero. La familia puede ser mucho mayor. Prueba escrita revisada. |

Cada línea necesita un control para **todas** las salidas de su propia familia a tamaños arbitrariamente grandes en el sentido del límite inferior. El mínimo no es la media sobre las palabras. Un ejemplo que supera la cifra o una simulación sobre una parte de la familia no demuestra la hipótesis. Las reducciones son de interés porque se conserva alguna salida cercana al óptimo libre.

## 2. Qué ha comprobado Lean

El primer grupo de doce módulos, [B-194](research/packets/recupera_lean/informe.md), estudia [B-190](research/packets/recuperacion/alcance.md). A partir de dos muestras y una mezcla de elecciones que cumple condiciones explícitas de consulta y parada, se puede escoger una elección de pérdida controlada. Para la extensión a otros primos se define un déficit no negativo para cada clase. Cuanto más bajo sea ese déficit, más coincide la clase propuesta con las concentraciones predichas por la mezcla.

* [RecoverDeficit](RecoverDeficit.lean) acota el déficit agregado de cualquier subfamilia. La constante que multiplicaba el error de comparación pasa de $16$ a $7/2$.
* [RecoverCriterion](RecoverCriterion.lean) permite escoger el mínimo de cada primo por separado, con una sola salida para todos los perfiles que satisfacen los controles de la palabra. Si la razón $r$ entre la masa recíproca total y la de la franja de entrada tiene límite finito mayor que dos, el argumento escrito da $w_*\le2\gamma_n+o(1)$ y $\gamma_n\le \frac72(2r-1)w_*+o(1)$. Aquí $w_*$ es la pérdida mínima libre y $\gamma_n$ la menor suma de déficits por palabra dividida por $n$. Falta separar esa suma de cero.

El segundo grupo de catorce módulos, [B-198](research/packets/penalizacion_lean/informe.md), incorpora el precio de los aciertos repetidos de [B-197](research/packets/penalizacion/alcance.md). Bajo las condiciones [Sample](PriceQuery.lean) y [Stopped](PriceStop.lean), la pérdida media de la mezcla, expresada en sumas, es a lo sumo
$$
 \frac{39}{25}L(a)+4e+|P|(|P|-1).
$$
Aquí $a$ es cualquier elección que cumple las consultas de la palabra, $L(a)$ su pérdida sin normalizar, $e$ el error y $P$ el conjunto de primos. La [selección de una salida](PriceFamily.lean) puede hacerse antes de saber qué elección se compara. La desigualdad puntual trata grados arbitrariamente grandes.

[PriceTarget](PriceTarget.lean) demuestra que **si** se cumple [Margin](PriceLimit.lean) para $u=9/25$ y $\rho=33776/10^6$, entonces
$$
 \limsup_n\varepsilon_n<0{,}35999999,\qquad
 \#\{\text{huecos al corte }0{,}36\}>34n/10^9
$$
para los huecos a partir de cierto tamaño. La demostración escrita de B-197 proporciona las palabras de muestreo y la parada a los errores requeridos. Lean comprueba la implicación desde esas condiciones. Sigue faltando la cota inferior uniforme de la primera línea de la tabla.

## 3. Qué añaden las pruebas escritas

En [B-199](research/packets/comun_precio/alcance.md) el factor general en esa franja baja de $1{,}56$ a menos de $1{,}55239$. El umbral $0{,}031542$ procede de otra desigualdad, más precisa para elecciones que desperdician poco. La [lectura independiente](research/reviews/precios_comunes/informe.md) corrige el incremento en $d=2,b=1$ sin cambiar la cota. Cumplir ese umbral permitiría obtener $\limsup\varepsilon_n<0{,}35999993$. No se ha formalizado esa mejora.

[B-200](research/packets/sustitucion/alcance.md) sirve también por encima de la raíz y con posiciones de distinto peso. La idea es preguntar cuánto se ganaría cubriendo una fila si se mantuvieran las demás clases. Al sustituir varias de una vez hay que descontar los aciertos repetidos entre ellas. Con una fracción decreciente de las clases se consigue una salida con valor de cobertura a distancia $o(1)$ del óptimo. Recuperar el valor permite cambiar las posiciones cubiertas.

[B-203](research/packets/etapas_potencia/alcance.md) reduce por una potencia de $n$ la cantidad de información necesaria para alcanzar una tolerancia fija en una banda interior. También hay una versión de precisión creciente. Para $0<u<v<1/2$ fijos se dejan libres las clases por encima de $n^v$. Fijadas estas, se pueden sustituir las demás clases de $(n^u,n^v]$ por una salida de la familia de (15), con una diferencia en el número óptimo de huecos de $o(n/\log n)$. Por la [equivalencia de reparación](RepairLimit.lean) eso conserva la pregunta de la parte II. La reducción a esas salidas está revisada por escrito. El tramo alto sigue siendo libre.

El [borrador de B-206](research/packets/precision_alta/informe.md) intenta conservar esa escala hasta mucho más cerca de $n$. Queda en revisión en esta entrega.

[B-192](research/packets/estrellas_criticas/alcance.md) precisa qué tendría que ocurrir en las ternas detectadas por una muestra si la pérdida fuera sublineal. La reconstrucción que parte de ternas conocidas requiere recibir esas ternas. Sin ellas se necesita un paso de predicción adicional.

## 4. La primera clase frente a la cuarta

En [B-196](research/packets/choque_entre_bandas/alcance.md) se fija una elección inferior $A$ y se mide qué parte de cada clase superior cae en la unión de $A$. Concretamente, para un primo $q$ y una clase $z$, el coste es $q$ por la fracción del intervalo que pertenece a ambos conjuntos. En cada $q$ se ordenan los costes. Denotamos por $U_i$ la suma del coste número $i$ de cada primo dividida término a término por $q$.

En las franjas de exponentes $(0{,}368,0{,}390]$ y $(0{,}390,0{,}499]$, [B-201](research/reviews/todos_residuos/alcance.md) y [B-204](research/reviews/entera_cuarta/alcance.md) mejoran las cotas sucesivamente. Para $n$ suficientemente grande resulta $U_4>0{,}00062328$. Si $U_1\to0$, entonces $U_4>0{,}00083104$ eventualmente. Las constantes límite sin truncar son óptimas en un modelo de particiones independientes por parejas.

**Lo que decidiría esta vía es $U_1$.** Se permite elegir una sola clase por primo. Una cota uniforme positiva para su coste mínimo, incluso después de optimizar $A$, mejoraría $1/e$. La aritmética exige que las intersecciones de dos filas se vean en cada tercer primo como una progresión con paso y origen prescritos. Mostrar que eso impide que todas las primeras opciones sean baratas sigue siendo el objetivo.

## 5. Qué ocurre con las ofertas aleatorias

Los resultados [B-193](research/reviews/variacion/alcance.md), [B-195](research/packets/cargos_tardios/alcance.md), [B-202](research/reviews/borde_sufijos/alcance.md) y [B-205](research/reviews/topes_geometricos/alcance.md) conciernen a una banda alta con menús aleatorios escasos. Se permite que las elecciones dependan de los menús ya revelados. Las hipótesis incluyen un tope condicional a la probabilidad de ofrecer cada clase y un orden entre los primos ofrecidos que se utilizan y los libres altos.

En ese dominio se puede hacer desaparecer un término de error si en cada celda hay a lo sumo $k$ grados de repetición de masa positiva por debajo de un umbral explícito. Los que superan o igualan el umbral pueden ser arbitrarios. El número de topes se fija antes de tomar el límite. Las ofertas del problema sin restricciones incumplen el tope de probabilidad.

## 6. Verificación y límites

* La [auditoría desde la fuente](AUDITORIA.md) comprueba **1.915 teoremas públicos en 370 módulos** de Lean 4.36.0, incluidos 126 teoremas nuevos en 26 módulos. La [reproducción serial](research/lean/370-serial.log) cubre los 370 módulos e incluye una segunda comprobación de los axiomas de 629 declaraciones.
* Los [enunciados de B-194](research/statement_checks/lectura24/contraste.md) y los [de B-198](research/statement_checks/lectura24b/contraste.md) se revisaron primero sin las pruebas y después con ellas. La [precisión de B-197](research/reviews/penalizacion/precision.md) corrige el valor de una holgura en el dictamen. Las solicitudes a Claude Code especificaron Opus 5.6. Algunos registros de uso incluyen otras versiones de Opus. No se atribuye toda la ejecución a un único modelo.
* El [anexo de cálculo racional](research/statement_checks/lectura24b/anexo.py) comprueba 9.135.651 triples con 307 igualdades y detecta una perturbación del factor. Es un contraste de la prueba sin límite de grado en Lean.
* En el [cuaderno](Erdos688.ipynb) se ejecutaron las 100 celdas de código. Las secciones 91–100 incluyen la selección por clase, los dos precios, las ternas, el margen y el descuento por parejas.
* La ejecución de `bash verificar.sh` pasó con 135 programas de autor y 40 controles de revisor. Tras ella se añadió y comprobó por separado el programa de B-206. El [estado matemático](docs/STATE.md) registra las decisiones de aceptación. Las exploraciones en las copias de trabajo que siguen abiertas quedan fuera de los resultados aceptados.

[Ronda anterior](RONDA_23.md) · [Procedimiento](docs/research/agent-procedure.md) · [Obstáculo actual](docs/research/bottleneck-brief.md)
