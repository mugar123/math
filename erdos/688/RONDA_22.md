# Ronda 22 · Elegir una traslación que conserve muchas ternas

**26 de diciembre de 2026.** El [problema 688](https://www.erdosproblems.com/688) sigue abierto. La cota universal demostrada en este proyecto es $1/e=0{,}36787944\ldots$. Esta ronda estudia cómo excluir una cobertura que concentra las intersecciones en pocas posiciones. Para hacerlo seguimos dos vías distintas, una por debajo de la raíz y otra por encima.

## 1. Qué hace el nuevo teorema de Lean

En cada entero al que llegan $d$ primos, designamos el menor y le añadimos dos de los demás. Tenemos así $B(d)=\binom{\max(d-1,0)}{2}$ ternas con un primo designado. Por ejemplo, cinco aciertos dan seis ternas. Con primos mayores que $n^{0{,}36}$ una misma terna no puede aparecer en dos enteros distintos de $[1,n]$.

En cada primo se fija una lista de residuos. Trasladamos a la vez todas las clases de la asignación original por un entero $h$ y conservamos los primos cuya nueva clase pertenece a su lista. El teorema [finite_shift](AnchorCriterion.lean) establece que, **bajo una desigualdad de criba, una cota sobre la pérdida original y un margen numérico explícito**, existe un solo $h$ que permite respetar el presupuesto de masa de los primos conservados y superar a la vez un tope prescrito de ternas. El recuento final se hace sobre $[1,n]$.

* [B-175](research/statement_checks/lectura22/contraste.md) prueba la conservación de ternas al trasladar y el coste de los extremos del intervalo.
* [B-177](research/statement_checks/lectura22b/contraste.md) controla la suma de las discrepancias por pareja, elige el traslado y explicita las hipótesis en un [criterio finito](research/packets/promedio/informe.md).

La aplicación escrita en la banda $(n^{0{,}37},n^{0{,}495}]$ daría una contradicción si para cada tamaño suficientemente grande existieran listas con el [tope (13) de B-171](research/packets/ofertas_fijas/alcance.md). El factor 24 bastaría para mejorar $1/e$. El factor 49 bastaría para bajar de $0{,}3599$. La existencia de las listas sigue abierta.

## 2. Qué permite saber lo que ya se eligió

Con listas que cambian según la unión de las clases que se han elegido hasta ese momento, la [estrategia de B-172](research/packets/ofertas_prefijo/alcance.md) alcanza incluso el factor 222. Si para cada $n$ solo hubiese $O(n^{0{,}02})$ familias completas posibles a lo largo de todas sus partidas, bastaría el factor 49 para bajar de $0{,}36$. Falta cumplir las dos condiciones a la vez.

El [ejemplo con $n=500$](research/reviews/muestras/informe.md) muestra la diferencia. Los cuatro primos son $11,13,17,19$ y se excluye un solo residuo por primo. Con listas fijas habrá un entero en que las cuatro clases pueden coincidir. Ese entero ya da tres ternas. Si la lista final excluye el residuo del único posible encuentro de las tres clases anteriores, el recuento en todo el intervalo es a lo sumo dos. La sección 81 del cuaderno comprueba las 60 480 respuestas, contando la opción de omitir cada primo.

## 3. Clases por encima de la raíz

[B-170](research/packets/omisiones2/alcance.md) reduce las posiciones donde hace falta controlar el grado de las clases libres en un modelo de ofertas escasas. Se pide una cota de momento con truncamiento logarítmico únicamente en los huecos inferiores que tocan alguna clase elegida de las ofertas. En la formulación original se admiten todas las clases.

[B-180](research/packets/primer_acierto/alcance.md) permite ahora contar el primer acierto incluso sin condición sobre el grado libre. Se toman dos muestras para estimar la ausencia de incidencias anteriores y una tercera para controlar el error. El estimador intermedio puede cambiar de signo. La cota que se utiliza en la prueba es no negativa en esperanza.

La columna de la derecha limita la suma $s_C=\sum_{p\in C}1/p$ de los primos altos cuya elección se hace en las ofertas. En las tres filas el exponente vale $0{,}36$ y se supone que hay como máximo $n/50000$ huecos. Son implicaciones con probabilidad tendente a uno y uniformes sobre las elecciones.

| Condición sobre las ofertas altas y las clases libres | Límite estricto de $s_C$ |
|---|---:|
| Probabilidad condicional de inclusión $o(n/p^2)$ en cada banda interior, cota anterior de B-163 | $0{,}062107466$ |
| Mismas hipótesis, primer acierto de B-180 | $0{,}021829366$ |
| Con el control adicional de momento de B-170 o la restricción adicional (4) de B-180 | $0{,}021671686$ |

En el problema original se admiten todas las clases. Por eso estas cifras no se pueden usar directamente para cambiar la cota general.

## 4. Donde ya se sabe acotar el recuento de ternas

Los [tres dictámenes sobre B-176](research/packets/listas_intervalo/alcance.md) admiten dos resultados incondicionales para la banda del apartado 1.

* Si las clases elegidas pasan cada una por uno de dos centros enteros de valor absoluto $\le2n$ y la masa es a lo sumo $0{,}3\alpha$, con $\alpha=n^{-1/300}$, se cumple el tope con 49 para ese perfil. El obstáculo aparece con tres grupos distintos.
* Aun permitiendo todas las clases, los enteros con al menos $n^{0{,}246}$ aciertos solo aportan $o(n)$ al total de ternas ancladas. Para masa $\le\alpha$ aportan $o(n\alpha^3)$. Falta el rango de grados menores.

La ecuación (11) de [B-176](research/packets/listas_intervalo/informe.md) proporciona otra forma de avanzar. Tras seleccionar muchos menos primos basta contar posiciones de grado **exactamente tres** con separaciones y límites por pareja y por primo. Cualquier cota uniforme $O(n^{0{,}243})$ en ese problema reducido bastaría para mejorar estrictamente $1/e$. La reducción permite fijar toda una banda donde cada pareja aparezca una sola vez. Todavía no sabemos demostrar esa cota.

## 5. Qué se comprobó

* La [auditoría de Lean](AUDITORIA.md) comprueba 1711 teoremas públicos en 330 módulos. El [control adicional](research/lean/330-serial.log) reprodujo los 330 y revisó aparte los axiomas de 425 declaraciones. La lectura independiente de los dos enunciados de esta ronda se hizo primero a partir de las definiciones y firmas, y después se cotejó con las pruebas.
* La verificación conjunta pasó con 123 paquetes finitos, 52 cotejos de manifiestos, ocho pruebas de coordinación y 27 controles de revisores. Se añadió después el control de recíprocos de B-183. La comprobación de la entrega reproduce los 28 controles y vuelve a cotejar los cuatro paquetes de la ronda.
* Las secciones 80 a 84 del [cuaderno](Erdos688.ipynb) reproducen un traslado, las listas que cambian, los márgenes de los factores 24 y 49, el muestreo y los tres umbrales de las ofertas altas. Se ejecutaron las 84 celdas de código. La aritmética de los ejemplos complementa las pruebas escritas.
* El [estado](docs/STATE.md) es la versión 28, prioridades 6 y catálogo 45. Los cuatro encargos B-181, B-184, B-185 y B-186 siguen en copias separadas. Sus borradores no se usan en esta entrega.

[Ronda anterior](RONDA_21.md) · [Procedimiento de investigación](docs/research/agent-procedure.md) · [Objetivo principal](docs/research/bottleneck-brief.md)
