# B-184 · Las clases que determinan cuatro parejas

26 de diciembre de 2026. Acepto como argumento escrito los §§1–7 y 9 del [informe](informe.md) y el §8 sobre la familia reforzada delimitada en el [dictamen independiente](../../reviews/estrellas/informe.md). Se cotejaron las 17 huellas del dictamen, el [programa de autor](verificar.py), su recibo y el [control independiente](../../reviews/estrellas/control.py) con y sin optimización, incluidas las falsaciones. No se ha formalizado en Lean.

En la subbanda de exponentes $(0{,}38,0{,}3801]$ se mantiene la implicación para mejorar $1/e$ al pedir la cota $O(n^{0{,}243})$ solo para el máximo $J_*$ de la versión con podas. La constante $A$ que controla el grado mínimo en los primos activos se fija independientemente de $L$ en (5). Después se elige $L$ suficientemente grande en (6). El tope de $J_*$ sigue sin demostración.

En la selección depurada, si se fija un primo, los demás primos de cada terna que lo contiene forman una pareja. Al menos el 99 % de los grupos de cuatro de sus parejas determinan su residuo dados los residuos de sus ocho compañeros. Dos parejas dejan al menos $n^{0{,}09}$ opciones. Se aceptan las dos reducciones de información de §§6–7:

* Con las ternas dadas y sin las posiciones, bastan las clases de un conjunto apropiado de a lo sumo $n^{0{,}062}$ primos activos y la identificación del conjunto.
* Sin las ternas, una muestra de a lo sumo $n^{0{,}118}$ primos activos con sus clases da listas de hasta $n^{0{,}287}$ opciones en todos los primos. La cota sobre el número de perfiles es por soporte activo fijo.

Para los ciclos del §8 se conservan también (10) y (17) sobre las parejas y estrellas de las podas. La cota sobre los vectores centrales es $n^{0{,}05}$ para etiquetas y 28 clases exteriores fijadas. El [ejemplo del revisor](../../reviews/estrellas/informe.md#7-intento-de-falsación-con-cuatro-centros-y-un-exterior-común) exhibe dos vectores con el mismo exterior en $n=10^{32}$ pese a que se cumplen las pruebas de intersección unitaria en las cuatro estrellas centrales. Solo afecta a la inferencia de unicidad a partir de esos datos locales. Los grados de los centros son cinco, los demás grados son uno y el ejemplo no cumple la poda de extremos ni el grado mínimo de las hipótesis asintóticas. No refuta (5) ni dice nada concluyente sobre la magnitud de $J_*$.

La aplicación a la [selección de B-189](../soporte_critico/alcance.md), de densidad y capacidades distintas, necesita otra demostración.
