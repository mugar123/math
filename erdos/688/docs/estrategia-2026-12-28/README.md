# Erdős 688 · Una prueba de viabilidad antes de otra ronda

**Propuesta de los cuatro participantes, 28 de diciembre de 2026. Primera sesión autorizada el 28 de diciembre.** Véase la [hoja de trabajo y decisión](../../research/pares/contactos_consecutivos.md). La mejor cota general de primer orden del proyecto sigue siendo $\limsup \varepsilon_n\le 1/e$. No hemos resuelto ninguna de las dos preguntas. Este documento propone el siguiente trabajo. No cambia el enunciado, las prioridades activas ni el manuscrito.

[Fuentes y precedentes](bibliografia.md) · [Balance de las 33 rondas](historial.md) · [Comparación de objetivos](objetivos.md) · [Prueba propuesta y condiciones de parada](ensayo.md)

**Resultado posterior.** La [primera sesión terminó con cuatro revisiones](../../research/packets/contactos_consecutivos/informe.md). A diferencia de lo previsto en el diseño original, cambiar las longitudes elimina la necesidad de probar uniformidad en varios bloques. La estimación local sigue abierta. Se archiva el ensayo de dos visitas consecutivas. Conservamos debajo el plan que se sometió a aprobación.

## Qué proponemos decidir

**Mantener $0{,}36$ como meta cuantitativa y dedicar el próximo ensayo a obtener cualquier mejora estricta en $1/e$.** Buscamos una pérdida que sea una fracción positiva del intervalo y que persista cuando el tamaño crezca. No contamos como éxito mejorar un término que acaba en cero.

Un margen positivo muy pequeño daría un resultado más débil que $0{,}36$. No hay evidencia de que otro objetivo de la misma fuerza sea más fácil, ni de que el margen pequeño se pueda amplificar. Proponemos separar el primer obstáculo de la escala que luego habría que alcanzar. Incluso $0{,}36$ dejaría abiertos el orden de magnitud y la pregunta de si $\varepsilon_n$ tiende a cero.

## La idea en un minuto

Calcular cuántas parejas de progresiones se cruzan apenas distingue unas elecciones de residuos de otras. Si cien progresiones pasan por el mismo entero, generan 4.950 parejas y solo 99 aciertos desperdiciados. Si las 4.950 parejas se cruzan en enteros distintos sin otras coincidencias, se desperdician 4.950. El ejemplo ilustra la contabilidad. No presupone que ambos dibujos se puedan realizar con los mismos primos.

Elegimos tres franjas de primos. En tramos de una longitud intermedia, los cruces de la primera con la segunda se repiten con frecuencia. Marcamos los puntos donde coinciden muchas progresiones de la segunda. Los cruces de la primera con la tercera avanzan a saltos mayores que un tramo. **¿Puede un solo residuo de cada primo de la tercera franja dirigir casi todos esos saltos, una y otra vez, a puntos marcados?**

Solo nos interesan las elecciones que ya desperdician poco en las dos primeras franjas. Si hubiera una cobertura cerca de $1/e$, el [balance global de grados](../../research/packets/maximo_primos/informe.md) obliga a concentrar los cruces. Lo que falta es demostrar que el orden real de los saltos impide esa concentración. La [ficha técnica](ensayo.md) separa las deducciones que habría que revisar de la desigualdad difícil.

## Por qué esta opción

* **Ataca la pérdida que falta.** [Lean ya conecta](../../OverlapLimit.lean) la cobertura cerca de $1/e$ con pérdida relativa tendente a cero. La vía elegida intenta contradecir precisamente eso.
* **Aprovecha la aritmética que se perdía.** Las cuentas de parejas, algunas restricciones de ternas y las leyes sin información sobre el grado admiten ejemplos engañosos. Esta prueba retiene las posiciones, los grados y el mismo residuo antes y después de cada salto.
* **El contraste puede fallar pronto.** Reetiquetar residuos por tramo o cambiar el orden de los tramos permite comprobar si una estimación utiliza la información que se quería añadir.
* **Las alternativas tienen obstáculos identificados.** Los resultados de criba que leímos dejan sin controlar demasiados primos, las cotas de unión no dan la densidad necesaria y la vía constructiva necesita todavía un corte fijo. Las [comparaciones y objeciones](objetivos.md) explican qué justificaría retomarlas.

## Alcance de la autorización

El primer ensayo se limita a los primos de la tercera franja entre $n^{0.4975}$ y $2n^{0.4975}$. Buscamos que una fracción fija de esas visitas falle, con errores menores que la escala $n/\log n$. El [apartado 5 del ensayo](ensayo.md) indica qué daría una respuesta favorable y cómo se intentaría extenderla. El [apartado 5 de la comparación](objetivos.md) recoge los criterios para volver a las dos preguntas de Erdős. El éxito en ese bloque aislado no cambia la cota.

Una sesión de hasta **dos horas de trabajo agregado** entre los cuatro participantes, aproximadamente 30 minutos de reloj si trabajan en paralelo. Es un presupuesto de evaluación. No es una previsión de resolución.

| Trabajo simultáneo | Entrega que debe revisar otro participante |
|---|---|
| Enlace con la cota | Fijar los cuantificadores y comprobar el paso desde pérdida pequeña a visitas consecutivas, con los bordes y las multiplicidades. |
| Estimación aritmética | Buscar una desigualdad con ahorro en las marcas de los dos extremos, conservando el residuo común y el cambio de posición interna. |
| Intento de refutación | Confrontarla con los dos controles de orden, los centros comunes y los ejemplos adversarios anteriores. |
| Revisión y escala | Auditar uniformidad y tamaño de los errores, identificar los módulos reutilizables de Lean y comprobar que el ahorro sobreviviría al sumar. |

Los cuatro comparten una sola pregunta y se comunican directamente. A mitad del presupuesto se intercambian fórmulas y objeciones. El último cuarto se reserva para revisión cruzada. Ningún participante valida su propia conclusión.

**Al cierre, una sola decisión para toda la familia.** Si hay una estimación local revisada con ahorro fijo después de sumar todos los errores y un paso concreto para extenderla a suficientes bloques, se presenta al usuario la propuesta de ampliación. Si el ahorro ya es global, se cuantifica y se propone su formalización. Si el cálculo devuelve el mismo máximo sin estimarlo, solo explica qué pasaría si ya hubiese ahorro o solo usa información compatible con la concentración y no da un ahorro neto, se cierra la vía. No habrá una segunda sesión automática cambiando exponentes, pesos o nombres. Se entregará el dictamen con el obstáculo preciso. El manuscrito queda reservado para la resolución completa.

## Documentación de la revisión

1. **Fuentes consultadas antes del inventario.** [Erdős, Erdős–Ruzsa, resultados sobre el #688 y Green](bibliografia.md) · [Cribas y tuplas](cribas.md) · [Progresiones e incidencias](progresiones.md) · [Lagunas y construcciones](lagunas.md) · [Registro de archivos](fuentes.tsv).
2. **Inventario y revisión por líneas.** [Método, resultados y límites](historial.md) · [Rondas 1–11](rondas01-11.md) · [Rondas 12–22](rondas12-22.md) · [Rondas 23–33](rondas23-33.md) · [Programa de cotejo](inventario.py).
3. **Deliberación.** [Opciones y razones de descarte](objetivos.md) · [Desigualdad propuesta y controles](ensayo.md). El consenso es sobre el siguiente ensayo. No certifica que la hipótesis sea cierta.
