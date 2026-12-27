# Duodécima ronda · Huecos en el umbral y coste de predicción

**26 de diciembre de 2026.** El resultado más fuerte de esta ronda se refiere al [modelo con centro hasta n/4](CENTRO_CUARTO.md). Las dos preguntas originales de Erdős 688 siguen abiertas en el proyecto. La mejor cota general verificada aquí sigue siendo $\limsup\varepsilon_n\le1/e$.

## 1. Qué cambia en el punto crítico

Para $\rho(u)=1/\log n$ e $y=n^{1/u}$ se elige una clase módulo cada primo $y<p\le n$. Cuando las clases de $n^{1/4}y^{3/4}<p\le n/4$ deben pasar por el mismo entero de $[0,n]$, quedan al menos
$$
 (0{,}16974726\ldots-o(1))\frac{n\log\log n}{\log^2 n}
$$
enteros sin cubrir. Las clases de los dos extremos son libres. Si los huecos tienen ese orden de magnitud, la suma de los recíprocos de los primos del tramo inferior que se separaron del centro es $O(1/\log n)$. Se trata de resultados escritos con revisiones independientes, bajo las estimaciones externas citadas. La [síntesis](CENTRO_CUARTO.md) separa las hipótesis de las cotas para centros interiores y exteriores, la parte formal y la propuesta aún abierta de construcción por debajo del umbral.

El caso crítico exige ir más allá del recuento principal. La diferencia se obtiene restando las posiciones de distancia par, acotando el coste de las parejas posibles y estimando las nuevas obligaciones de cada cambio de clase. Las tres piezas son [C-14](research/packets/frontera_centro/alcance.md), [C-19](research/packets/nivel/alcance.md) y [C-17 con la corrección del rango](research/packets/desplazados/alcance.md). La [variante C-20](research/packets/polimath/informe.md) estudia un exponente fijo superior a un cuarto. Al cierre de esta ronda solo se ha reproducido su control finito.

## 2. Qué añade Lean

Se añadieron 14 módulos, con 84 teoremas públicos.

| Archivos | Garantía |
|---|---|
| [Distancias y clases](ParitySide.lean), [población](ParityPopulation.lean), [capacidad](ParityCapacity.lean) | Para todo centro del intervalo sin cambios de clase hasta un cuarto, el exceso de la lista impar sobre la capacidad de esa paridad da una cota inferior de huecos. |
| [Entropía](ParityEntropy.lean), [estimaciones](ParityMargin.lean), [límite](ParityLimit.lean) | Con hipótesis explícitas sobre los recuentos de lisos y primos, la cuenta básica excluye la cobertura en el punto crítico. La constante formal es más débil y no incluye la geometría ni los cambios de clase. |
| [Pesos](TierWeights.lean), [masa](TierMass.lean), [registro](TierBook.lean) y [condiciones](TierLegal.lean) | Se definen las cuentas para el predictor de B-88 y se verifican sus hipótesis de juego. |
| [Pruebas por clase](TierTests.lean), [coste](TierCharge.lean), [dependencia del pasado](TierPast.lean) y [resultado](TierResult.lean) | Una misma regla sin información inicial cumple simultáneamente todas las desigualdades de los niveles $1\le j\le J$. |

Con masa de errores $E$, redundancia $W$, huecos $h$ y los dos términos de error explícitos $\mathcal E_j$ de `tiered_forecast`, la última conclusión es
$$
 j E\le(j+2)W+(2^{j+1}-j-2)h+\mathcal E_j.
$$
Para los mismos datos iniciales, la respuesta propuesta en el turno $i$ es igual en dos partidas cuyas respuestas reales coincidan antes de $i$. Las opciones del menú y su orden se fijan en los datos. La [prueba escrita](research/packets/precios/alcance.md) contiene el paso a primos, el ejemplo de optimalidad abstracta y la interpretación del 97,88 % en el corte $0,36$ bajo cobertura completa. La afirmación finita en Lean no incorpora esos tres pasos.

## 3. Qué falta en la concentración de solapamientos

Para una mejora general basta demostrar que, en alguna franja fija entre los exponentes $1/e$ y $1/2$, las coberturas siempre desperdician una proporción positiva de sus aciertos. Los [tres objetivos intermedios del mapa](research/maps/688_map.md) siguen pendientes.

* [Centros por bloque](research/packets/centroslibres/informe.md) y [listas de centros para primos bajos](research/packets/ternasbajas/informe.md) dan propuestas sobre familias restringidas. La segunda permitiría hasta $n^{0{,}002}$ centros para casi todas las listas. Las listas excepcionales siguen permitidas en el problema.
* La [tabla de retornos de una posición](research/packets/trasladofila/informe.md) muestra el riesgo de razonar desde una sola raíz. La [propuesta sobre el cuarto vértice](research/packets/paseos/informe.md) compara frecuencia y masa en la misma asignación.
* Las [celdas de cada fila](research/packets/celda/informe.md), [proyecciones según el grado](research/packets/operadores/informe.md) y [distancias entre perfiles](research/packets/distancia/informe.md) buscan condiciones necesarias cuando la pérdida es sublineal. Los controles finitos de esas propuestas se reprodujeron. Sus argumentos asintóticos quedan pendientes de revisión.

## 4. Reproducción

La [auditoría completa](AUDITORIA.md) terminó con código cero y **1327 teoremas públicos en 253 módulos**. El [control serial](research/lean/253-serial.log) reprodujo los módulos y auditó por separado 87 declaraciones seleccionadas. No se ha certificado un puente al enunciado completo. El [cuaderno](Erdos688.ipynb) contiene 46 celdas de código ejecutadas.

El control general reprodujo 62 paquetes finitos y comparó 23 revisiones archivadas. Se añadió después el control de C-20, repetido por separado con el kit. Para reproducir los experimentos y la auditoría se usa `bash verificar.sh` en la carpeta del proyecto. Las [comprobaciones finitas](research/comprobar.py) y el [cotejo de revisiones](research/reviews/comprobar.py) también se pueden ejecutar por separado.
