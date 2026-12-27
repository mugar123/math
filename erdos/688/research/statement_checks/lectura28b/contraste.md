# B-252 · Qué afirma la separación formalizada

El orquestador contrastó el [informe de producción](../../packets/potencia_limite/informe.md), la [lectura sin indicación del objetivo](lectura.md) de Codex y la [revisión posterior](revision.md) de las demostraciones. La huella de la primera lectura previa a la consulta del informe fue `8f3b18ac78ff7037a450026a8212f6497950306868f73861255965b33e3f057e`. Los recortes fueron regenerados en la base integrada. Se verificaron los [documentos entregados](lectura.sha256) y el [manifiesto](revision.sha256) con las fuentes, que incluye los 128 módulos locales alcanzables desde EdgeTrim. La revisión describe su alcance parcial en las dependencias auxiliares y externas.

Si $F$ denota el exponente fraccionario, $E$ el entero y $V=10^{-20}n^{-(3/e-1)}$, se obtiene para todo $n$ suficientemente grande
$$
 F-E>V,\qquad
 \forall c\ge F-3V/2,\ \forall a,\quad g(c,a)>40nV .
$$
El [testigo de Lean](../../../EdgeResult.lean) sirve simultáneamente para cada corte en $[F-V,F)$. Permite repartir el peso de cada primo entre clases y muestra que cada elección de una única clase por primo deja huecos. El conjunto de enteros perdidos puede depender de la elección. Los huecos se cuentan en todo $[1,n]$ y los primos en $(n^c,n]$. El corte $F$ queda fuera de la afirmación de cobertura fraccionaria. El umbral de tamaño existe sin valor efectivo en el tipo.

El [coeficiente variable](../../../EdgeCoeff.lean) respeta el extremo superior abierto del informe. La [extensión por ternas](../../../EdgeTrim.lean) requiere un recuento uniforme en la elección de las clases, incluso tras trasladarlas. La prueba escrita de B-253 se registra aparte y no es una premisa de la primera conclusión. Tampoco se incorporan a esta conclusión las propuestas del §6 del lector.

El [programa de reproducción](anexo.py) del orquestador recorrió 125654 elecciones y 747386 incorporaciones de un primo, en Python normal y con optimización. Se reprodujeron los ejemplos del §5. En $n=100$ y umbral auxiliar $43$ se pasa de cero a 120 ternas al sumar una unidad. La mutación que excluye la igualdad en el recorte pierde las 120 y produce la salida 10. Estos ejemplos aíslan ambigüedades del enunciado. La prueba universal se encuentra en los archivos de Lean.
