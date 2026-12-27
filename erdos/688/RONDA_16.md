# Decimosexta ronda · Reparar huecos y recortar el intervalo

26 de diciembre de 2026. **Las dos preguntas de Erdős siguen abiertas.** La parte II se puede reformular en términos del número de posiciones sin cubrir. La equivalencia es para las clases de residuos del enunciado original. En un problema auxiliar también se ha cuantificado lo que se puede perder al redondear una solución fraccionaria.

## 1. Una condición equivalente a la parte II

Para $0<a<1$, llamemos $h_n(a)$ al mínimo número de posiciones de $[1,n]$ que quedan sin cubrir cuando se elige una clase por cada primo $n^a<p\le n$. Usamos $Q=n/\log n$. El [argumento escrito de B-119](research/packets/reparar/informe.md), con [revisión independiente](research/reviews/reciclado/informe.md), prueba que
$$
 \varepsilon_n\longrightarrow0
 \quad\Longleftrightarrow\quad
 \forall a\in(0,1),\qquad h_n(a)/Q\longrightarrow+\infty .
$$
Por tanto, si se consiguen a lo sumo $CQ$ huecos para una constante $C$ y un exponente positivo fijo en tamaños arbitrariamente grandes, la respuesta a la parte II será negativa. Si la respuesta es afirmativa, habrá que demostrar que ni siquiera ese grado de aproximación es posible. El ejemplo de redondeo de la sección 3 no construye estas coberturas parciales.

La [versión formal](RepairLimit.lean) permite cuantificar directamente sobre todas las asignaciones. Si se fija de antemano un único $C\ge0$, probar $h_n(a)>CQ$ para todo $a$ fijo y $n$ suficientemente grande en función de $a$ también equivale a la parte II. Véase [fixed_barrier_iff](RecycleThreshold.lean).

### Cuánto se sacrifica en el exponente

Para $0<r<1$, $0<a<1$ fijos y
$$
 C<\Phi(r)=1/r-1+\log r,
$$
una asignación con $h_n(a)\le CQ$ se puede convertir en una cobertura completa al corte $ar$ para todo $n$ suficientemente grande que cumpla la hipótesis. Si $r=1/2$, el umbral suficiente es $1-\log 2=0{,}30685\ldots$. Por ejemplo, **$0{,}30Q$ huecos a $0{,}36$ bastarían para cubrir todo a $0{,}18$**. No hemos encontrado asignaciones con esa garantía para tamaños ilimitados.

La idea es escoger clases para los primos adicionales, de modo que atiendan simultáneamente huecos y obligaciones de primos antiguos. Si un primo antiguo queda libre, se puede dedicar a un punto que aún falta. Una clase de un primo de $(n/(j+1),n/j]$ tiene a lo sumo $j+1$ posiciones. En la escala de $Q$, el saldo que se puede liberar procede de
$$
 \sum_{j\ge1}\frac{(1-r)^{j+1}}{j(j+1)}
   =1-r+r\log r.
$$
El argumento escrito hace la comparación por probabilidades. En Lean se elige en cada paso una clase cuyo saldo es al menos la media. El error por primo nuevo $q$ en el crédito de una clase antigua es a lo sumo $1/q^2$. No se supone que los aciertos en dos posiciones sean independientes.

La [versión con exponentes variables](research/packets/reparar/informe.md#5-exponentes-variables-y-máximo-suavizado) aproxima $\varepsilon_n$ con error relativo $o(1)$ mediante una optimización de coberturas parciales. Sigue dependiendo de esos óptimos y por tanto queda pendiente hallar un orden de magnitud explícito como pide la parte I.

## 2. Qué se comprobó en Lean

Los doce módulos siguientes utilizan [Erdos688Prop y epsilonFunction](RealBridge.lean). La [comprobación de correspondencia](research/statement_checks/parte-II.md) explica el puente con el enunciado discreto.

| Prueba | Archivos |
|---|---|
| Selección por promedios, reserva de los primos mayores que $n/2$ y reasignación de un punto por primo | [RepairGreedy](RepairGreedy.lean) y [RepairReserve](RepairReserve.lean) |
| Uso de Mertens y del teorema de los números primos del proyecto, equivalencia sobre los huecos | [RepairScale](RepairScale.lean) y [RepairLimit](RepairLimit.lean) |
| Coste de una sustitución y existencia de una clase que preserva el saldo | [RecycleStep](RecycleStep.lean) y [RecycleScore](RecycleScore.lean) |
| Inducción en los primos nuevos y cobertura con los primos liberados | [RecyclePlay](RecyclePlay.lean) y [RecycleFinish](RecycleFinish.lean) |
| Truncación en un número finito de intervalos de primos, límite de las sumas y del error | [RecycleBands](RecycleBands.lean) y [RecycleTotals](RecycleTotals.lean) |
| Serie del logaritmo, transferencia con margen estricto, caso $0{,}30$ y consecuencias para el supremo | [RecycleLimit](RecycleLimit.lean) y [RecycleThreshold](RecycleThreshold.lean) |

La estimación explícita de la cantidad de huecos cuando la transferencia aún deja posiciones sin cubrir, el máximo sobre cortes variables y las secciones siguientes son argumentos escritos. La prueba formal de la transferencia suficiente no requiere una hipótesis analítica pendiente.

## 3. Cuánto se puede perder al elegir clases enteras

Para un conjunto **prescrito** $H\subseteq[1,n]$ y un conjunto de primos $P\subset(n/2,n]$, sea $I$ el máximo de posiciones de $H$ cubiertas por una clase de cada primo. Sea $F$ el óptimo permitiendo repartir una unidad de masa por primo, con crédito máximo uno por posición. Cada pareja de una misma clase tiene una diferencia igual al primo. El número de parejas que se pueden usar sin repetir posiciones ni primos determina $I$.

* En [B-114](research/packets/aristascoste/alcance.md) se prueba que si $F-I\ge\eta Q$ para $\eta>0$ fijo, existen al menos $c(\eta)Q$ triples de extremos y primos distintos con $x_i+p_j=y_k$ si y solo si $i=j=k$. La exigencia de que el primo pertenezca a la lista elegida es esencial. [B-115](research/packets/triplesinducidos/alcance.md) cuenta saltos por otros primos y deja sin resolver esa condición. La revisión encontró que las consecuencias de Fourier del texto original omitían la exclusión de cruces. Se usan únicamente con esa hipótesis explícita.
* [B-116](research/packets/ciclosprimos/alcance.md) muestra una pérdida creciente para todos los primos altos y una lista de posiciones de tamaño asintóticamente igual al número de primos altos. Usa ciclos de cuatro vértices y congruencias que impiden contactos entre grupos.
* La [construcción de B-117](research/packets/subgrupos/informe.md) usa un conjunto de primos con dos progresiones de longitud tres que comparten un extremo. La [extensión B-118](research/packets/todosaltos/informe.md) protege estos ciclos al añadir todos los demás primos altos. Hay [revisión independiente](research/reviews/ventanasaltas/informe.md) y [precisiones](research/packets/todosaltos/alcance.md).

Para el último resultado, sean $m=\pi(n)-\pi(n/2)$, $u=1$ si $n$ es primo y cero en otro caso, $g=\lfloor n\exp(-20\sqrt{\log n})\rfloor$. Para cada $n$ suficientemente grande hay un $H$ con
$$
 F=|H|=2m-g-u,\qquad I=2m-2g-u.
$$
La pérdida supera a $n^{1-\delta}$ para cualquier $\delta>0$ fijo a partir de cierto tamaño, aunque en estos ejemplos $g=o(Q)$. Esto deja abierta la pregunta de si la pérdida máxima es $o(Q)$. Tampoco sabemos si las posiciones que se usan aquí pueden surgir como huecos de la criba inferior del #688.

## 4. Condiciones de distribución

[La comparación B-121](research/packets/muestra/alcance.md) parte de una muestra de Bernoulli de densidad fija $\rho>0$. Si con probabilidad al menos $1/2$ se pueden cubrir los puntos de la muestra al corte $a$, se puede cubrir todo al corte $ac_\rho/\sqrt{\log\log n}$ en esos mismos tamaños suficientemente grandes. La constante es positiva y el exponente tiende a cero. No se conoce la validez de la hipótesis en un exponente fijo para tamaños ilimitados.


[La mejora B-122](research/packets/doblereparacion/alcance.md) duplica el umbral suficiente $C<\Phi(r)$ a $C<2\Phi(r)$ bajo una condición adicional. Se exige que las autocorrelaciones de los indicadores de los huecos, tras centrar y restringir a subintervalos fijos, tengan energía pequeña en el sentido de (E). Entonces pueden buscarse parejas cuya diferencia sea un primo que se libera o que solo conserva una obligación. La [revisión](research/reviews/dosporprimo/informe.md) ha motivado dos precisiones sobre la estimación de los errores y el orden de los límites. Se desconoce si las asignaciones óptimas dejan huecos con esa propiedad. La sola cardinalidad no basta para justificar el emparejamiento, como muestra una lista formada solo por enteros pares.


En el [modelo aleatorio de la ronda 15](RONDA_15.md) se estudiaba el umbral $b(d)$ para el corte $d n\log\log n/\log n$. El [resultado de B-123](research/packets/estricta/alcance.md) mejora los dos extremos anteriores de la banda para $b(0)=\lim_{d\downarrow0}b(d)$ y prueba que $b(d)-(1-d)$ es estrictamente decreciente en $[0,1]$. Con $C$ la constante continua y $\gamma$ la constante de Euler,
$$
 C+1+0{,}014 < b(0)<\gamma+1-0{,}1111 .
$$
La comparación usa un límite iterado en cero. No se concluye de aquí el umbral con los primos de cualquier exponente fijo.

## 5. Reproducción

La [comprobación individual](research/lean/293-serial.log) reprodujo los 293 módulos y auditó externamente 210 declaraciones, incluidas las 58 que se incorporan en esta ronda. La [auditoría completa](AUDITORIA.md) comprueba además todos los teoremas públicos. [El cuaderno](Erdos688.ipynb) tiene 118 celdas, 58 de código. Las secciones 56 a 58 comprueban el umbral para $r=1/2$, el error finito en 1024 listas con 105 asignaciones cada una y un ejemplo con dos grupos de cinco primos. Desde la raíz se pueden ejecutar las siguientes órdenes.

~~~sh
bash verificar.sh
python3 research/comprobar.py --kit aristascoste triplesinducidos ciclosprimos subgrupos todosaltos reparar muestra doblereparacion estricta
python3 research/reviews/comprobar.py
~~~

El [mapa de dependencias](research/maps/688_map.md) distingue entre argumentos escritos y pruebas formales. El [cotejo bibliográfico](research/prior_work/reparacion-y-emparejamientos.md) es parcial. El material sobre la comparación entre distintas longitudes queda para la ronda siguiente.
