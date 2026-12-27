# Redondeo con todos los primos altos · Alcance de B-133

La [revisión matemática](../../reviews/listascompletas/informe.md) del [argumento congelado](informe.md) terminó sin objeciones al teorema ni a las dos equivalencias. Se trata de una revisión escrita y se usa [B-114](../aristascoste/alcance.md), que tuvo [su propia revisión](../../reviews/truncacion/informe.md) después de la redacción de la prueba de autor.

## Una corrección al comentario 2 de la revisión

La observación de que la cota inferior de Behrend desmentiría todo ahorro por potencias del logaritmo es falsa. Para cualesquiera $A,C>0$ fijos,
$$
 \frac{\exp(-C\sqrt{\log N})}{(\log N)^{-A}}
 =\exp(A\log\log N-C\sqrt{\log N})\longrightarrow0.
$$
Por tanto el tamaño de las familias de Behrend **es compatible** con una cota superior $O_A(N/(\log N)^A)$ para todos los $A$ fijos. El dictamen archivado se conserva íntegro para que se pueda identificar la discrepancia. Esta corrección no cambia ninguna de las implicaciones de la demostración.

En cambio, para $\alpha>1/2$ las cotas superiores de la forma $N\exp(-b(\log N)^\alpha)$ con $b>0$ sí se contradicen con Behrend, tanto para $M$ como para $G$ por la transferencia. El intervalo de interés de esa comparación es $0<\alpha\le1/2$.

## Otras precisiones

* El corolario 1.7 de Green y Tao, aplicado al enunciado 1.4 de aquel artículo, cuenta directamente los patrones primos. La cuenta de potencias propias del §2 del informe explica una reducción ya contemplada en la referencia. La [nota sobre las fuentes](../../prior_work/listas-y-primos.md) queda disponible aquí. La revisión de la aplicación se hizo contra el artículo original.
* Los dos óptimos del ejemplo de 11 520 000 posiciones se deducen del argumento del §6 una vez verificadas las hipótesis finitas por la [enumeración](verificar.py). El programa no resuelve un problema de optimización general de ese tamaño.
* En el ejemplo hay un único residuo de los cinco centros. El recuento enmascara por residuos y revisa las diferencias prohibidas. Los dos índices no necesitan poda efectiva y se da una etiqueta propia a cada representante. La existencia de etiquetas suficientes para muchas representaciones se demuestra de forma analítica.
* Los dictámenes sobre B-114, B-133 y la bibliografía se archivan separadamente. El paquete de revisión de B-133 no contenía las actas de las otras revisiones. No se afirma que la transferencia sea inédita.

Estas comparaciones tratan el peor caso sobre listas prescritas. La pregunta de si la pérdida es $o(n/\log n)$ continúa abierta en este proyecto. La parte II de Erdős 688 tampoco se decide por esta comparación.
