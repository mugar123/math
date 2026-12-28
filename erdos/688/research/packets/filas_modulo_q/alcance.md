# B-371 · Cuatro vecinos y proyección de las visitas

El [dictamen independiente](../../reviews/lectura_filas371/informe.md) valida como prueba escrita los §§1–6 del [informe](informe.md), incluido el control de todos los desplazamientos no nulos, y en §7 la implicación desde (30). La entrega de autor quedó incorporada en 99f14d5756481c67da0cacdb722a902ca23f186f. Se cotejaron el [programa de autor](verificar.py), el [contraste del lector](../../reviews/lectura_filas371/control.py) y sus pruebas de falsación.

* Cuando se conoce la lista de parejas, en los dos dominios respectivos de [B-362](../rango_sin_segmentos/alcance.md) bastan cuatro vecinos por paso. En la selección por arco se mantiene el recorte de B-362 (11). El ejemplo con tres vecinos se refiere a consultas locales con encuentros interiores. No resuelve la cuestión para otros modelos de información.
* Para la cota lineal de (13a) se filtran todos los divisores del índice, incluidos los compuestos. El límite sobre la familia disponible del §3 sigue siendo necesario para aplicar ese argumento.
* El conjunto de consultas de (23) depende del valor fijado de $A$. En (29) se toma el exponente $0.01$ y un máximo de visitantes mayor que en §1.1. En ambos ejemplos la masa recíproca de las consultas tiende a cero.

La desigualdad general (30) no está establecida. Tampoco se sabe extender esos ejemplos a una masa recíproca fija. La cota general del #688 sigue siendo $1/e$.
