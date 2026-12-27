# B-311 · Alcance de los precios en Lean

El [dictamen independiente de lectura_precios311](../../reviews/lectura_precios311/informe.md) es favorable a los tres enunciados del [informe](informe.md) y a las fuentes del orquestador integradas en 22c38a508378dbb23d658967e0c7fbaa88c46dcf. Copia de lectura d11385560730a778877be3c02951ba267724cd6e, revisión integrada en 4cb11060a8fae1908dd138a7b88012e39bcc17f9.

* [PriceExact](../../../PriceExact.lean) excluye una cobertura con primos desde 7 en todo $1\le n\le598$. Al añadir las coberturas de [B-310](../mascara_primos/alcance.md), para todo $239\le n\le598$ y todo real $c$, se cubre en el enunciado original si y solo si $c<\log 5/\log n$. El extremo no se alcanza. Es el resultado de [B-307](../tabla_fija/alcance.md) con ambos sentidos formalizados.
* La revisión reconstruye 680 hojas y 9632 tuplas. Conservo el [control independiente](../../reviews/lectura_precios311/control.py) en la regresión. Detecta 18 alteraciones, incluida una de la lista de primos restantes que escaparía al control ordinario del autor. La lista se comprueba en el núcleo de Lean. La comprobación de la huella o de la generación completa es necesaria si se usa solo el verificador de autor para cotejar el fuente.
* El orquestador compiló los nueve módulos y verificó los axiomas de las declaraciones. El revisor leyó los registros. La compuerta del conjunto se realiza por separado al cierre de ronda.

Este resultado no decide el primer 7 por sí solo ni proporciona una mejora general de $1/e$.
