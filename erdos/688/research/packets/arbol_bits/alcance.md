# B-317 · Alcance de los precios en varios niveles en Lean

El [dictamen independiente de lectura_arbol317](../../reviews/lectura_arbol317/informe.md) es favorable al [informe](informe.md) y a los fuentes integrados en 32d52c707f4d97fca254897205f9b505f26e81b0. Copia de lectura 0d086f52bb8aec882aa90512636fcdc38eefd397 sobre 58110239cb32cab4ad254cb4c083f6b8d12f02c4, revisión integrada en e3c15376c80ef15bb8cae2b9edd6457edc8cf3c9.

* [PriceMore](../../../PriceMore.lean) excluye una cobertura con primos desde 7 en todo $1\le n\le630$. Con [B-310](../mascara_primos/alcance.md) y [B-311](../precios_bits/alcance.md), para todo $239\le n\le630$ y todo real $c$, se cubre en el enunciado original si y solo si $c<\log 5/\log n$. El extremo queda fuera. Se formalizan los 32 tamaños adicionales de [B-309](../ramas_cortas/alcance.md).
* La revisión reconstruye 2660 hojas y 281 125 máximos. Se integra en la regresión el [control independiente](../../reviews/lectura_arbol317/control.py). Rechaza 12 alteraciones. El verificador ordinario del autor en Python no distingue trasladar una entrada a otra subtabla conservando la concatenación de los datos. El contraste del dictamen abre 34 fases con ese cambio. La comprobación de la generación completa y la de Lean mantienen las fronteras entre tablas.
* El orquestador compiló los módulos por separado y por Lake, probó el archivo autónomo descomprimido y comprobó los axiomas de las catorce declaraciones. El revisor leyó los registros. La compuerta del conjunto se realiza por separado al cierre de ronda.

La observación adicional del revisor sobre una subfamilia de 2651 hojas no se incorpora al resultado. Tampoco se deduce aquí una afirmación general sobre el exponente límite.
