# Erdős 688 · Una prueba con muestras de sumas

[Seguimiento](https://github.com/mugar123/math/issues/2) · [Estado del problema](../../erdos/688/docs/STATE.md) · [Criterio matemático](d/informe.md)

**28 de diciembre de 2026. Revisión de estrategia.** Se mantiene la cota superior $`1/e`$ para el límite superior de $`\varepsilon_n`$. D11 queda en pausa. Los cuatro informes proponen ensayos. La autorización posterior para continuar de forma autónoma permite empezar por D con el contraste de B. No hay un resultado publicable sobre el exponente.

## Decisión

Marcamos los enteros aún libres tras elegir todas las clases de primos mayores que $`n^{.369}`$. Cada entero se representa como una suma $`x+y+1`$. Si hubiera una cobertura crítica, los primos restantes dividirían casi exactamente la zona libre de esta matriz en grandes rectángulos. La media de las excepciones podría tender a cero sin ninguna velocidad conocida.

Elegimos $`k=\lceil 2000\log n\rceil`$ valores de cada lado, con reemplazo. Cada una de las $`k^2`$ sumas ya cubiertas cuesta una unidad. Se permite penalizar también una parte muy pequeña de las posiciones libres, con la misma regla en todas las apariciones del entero. Medimos la media de la exponencial del coste con signo negativo.

- En una cobertura crítica, incluso la mejor penalización deja la media al menos en $`n^{-(.740+o(1))k}`$.
- Bastaría demostrar que siempre hay una penalización que la reduce a $`n^{-.760k}`$ o menos cuando la pérdida alta es sublineal. **Queda abierto.** Los dos decimales pertenecen al test. No son valores de $`\varepsilon_n`$.
- [D2](d/informe.md) basta incluso si se descarta un 2 % de los pasos. Usa solo las distribuciones generadas por las filas anteriores. La gran criba da la escala suficiente cuando ninguna posición recibe más de cuatro visitas de la subfranja $`(n^{.50},n^{.54}]`$. Se puede comprobar directamente en [D3–D5](d/informe.md) por qué falla el mismo argumento para grados libres.

La motivación es que una sola progresión excepcional ocupa muy pocas sumas y puede penalizarse. Las filas que sobrevivan a un precio común tendrán que explicar una parte repartida de la matriz. Decidir si esa ventaja basta es el objetivo de la prueba de viabilidad. El estudio anterior de [rango de Hankel](../../erdos/688/concentracion/ronda8/rango.md) y [B-295](../../erdos/688/research/packets/rango_producto/corregido.md) no respondía a esta pregunta.

## Las cuatro propuestas

| Informe | Qué aportaría | Riesgo decisivo |
|---|---|---|
| [A · Divisores de primos desplazados](a/informe.md) | Convierte una estimación unilateral de criba en una densidad fija en el problema de la unión. | Bombieri–Vinogradov controla el divisor marcado al promediar las traslaciones. Falta excluir conjuntos de primos elegidos después de conocer las clases. |
| [B · Información común](b/informe.md) | Una cobertura crítica daría coste de información a lo sumo $`(.73688+o(1))\log n`$. La independencia condicional exacta exige al menos $`(1-o(1))\log n`$. | El coste con independencia aproximada puede ser menor. El presupuesto de precios debe servir simultáneamente para muchos productos. |
| [C · Ajuste con borrados](c/informe.md) | Mantiene los mismos errores y las mismas ecuaciones de residuos sobre distintos cuerpos. | El rango sin restricciones sobre las posiciones pierde condiciones. Los testigos lineales de soporte corto tampoco bastan. |
| [D · Muestras de sumas](d/informe.md) | Dispone de un criterio suficiente sobre historias reales, una potencia de margen y un caso de control. | Una fracción muy pequeña de las posiciones puede absorber la masa de una distribución condicionada. |

**Próximo paso.** Poner a prueba a la vez la ley de las historias, la penalización óptima, las obstrucciones en el intervalo y el paso desde los recuentos con multiplicidad. Cambiar de vía si el promedio vuelve a requerir una estimación para conjuntos arbitrarios sin aprovechar su origen, o si solo se obtiene de nuevo la cota para el grado sin recortar.

## Qué se ha contrastado

1. **Fuentes primarias.** D volvió a leer los facsímiles de [Erdős, 1979, p. 79](https://users.renyi.hu/~p_erdos/1979-23.pdf#page=9) y [1980, p. 106, (1′)](https://users.renyi.hu/~p_erdos/1980-03.pdf#page=18). Se usa el supremo del enunciado moderno para $`n^c\lt p\le n`$ en $`[1,n]`$. [Erdős y Ruzsa, p. 386, problema 2](https://users.renyi.hu/~p_erdos/1980-29.pdf#page=2) distinguen la divisibilidad de los residuos libres. [Green, 43 y 46](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=22) separa las uniones de progresiones y el corte superior en Jacobsthal. Los antecedentes de criba y de lagunas permanecen recogidos en el [registro de fuentes](../../erdos/688/docs/estrategia-2026-12-28/bibliografia.md). Cada participante especifica qué usa de las demás referencias en su informe.
2. **Estado.** A fecha de la revisión, el [registro de Tao](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) y [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/688.lean) mantenían el problema abierto. [Açıkgöz](https://github.com/acikgozibrahim032-hub/erdos688-lean4-proof) registra las dos cotas conocidas. [Martini, v0.2.0](https://github.com/rolottr/erdos-688-covering-records) da ejemplos finitos, entre ellos dos con primo mínimo 37. Las consultas literales sobre el 688 en arXiv, OpenAlex y DataCite no aportaron otra solución. D recibió HTTP 403 en las páginas directas de Erdős Problems y de Erdős Problem a Day. Se conserva la [lectura anterior](../../erdos/688/docs/propuesta-dos-franjas/revision.md). No se afirma exhaustividad.
3. **Trabajo propio.** Se siguieron el [inventario de 33 rondas](../../erdos/688/docs/estrategia-2026-12-28/historial.md), las [siete sesiones](../../erdos/688/docs/propuesta-dos-franjas/revision.md), [las dos franjas](../erdos-688-dos-franjas/README.md), [los retornos](../erdos-688-dos-franjas/retornos/README.md), [el criterio de pesos](../erdos-688-estrategia-global/README.md), [D11](../erdos-688-estrategia-global/sesion1/README.md) y [su caso polinómico](../erdos-688-estrategia-global/sesion2/README.md). La revisión siguió los índices y las dependencias decisivas de cada propuesta. No se repitieron todas las pruebas históricas.
4. **Control.** Inicio a las 21:53 UTC, base `8ece701`, `main` en `d5b9ddf`, política idéntica en ambas ramas. La incidencia 2 conserva la reconciliación, la PR de infraestructura 1 y el relevo. Cuatro participantes de IA. B comprobó la inducción de D2, C el margen con descartes y A el obstáculo de una ventana corta. Los informes quedaron escritos antes de interrumpirse las revisiones por disponibilidad de agentes. La redacción de D3–D5 y la síntesis se terminaron tras el relevo de las 23:49 UTC. Los ensayos se presentan como investigación en curso. Sin formalización nueva en esta comparación.
