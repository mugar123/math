# B-368 · Una sola traslación para muchos cocientes

**Prueba escrita con revisión independiente.** Se aceptan los §§1–9, (1)–(20), del [informe de autor](informe.md) con los dominios del [dictamen](../../reviews/lectura_cocientes368/informe.md). Los cálculos de [autor](verificar.py) y [lector](../../reviews/lectura_cocientes368/control.py) contrastan los pasos finitos y los márgenes.

Se agrupan los enteros $z+x$ con $1\le x\le M$ por la parte exacta $d$ formada por factores primos hasta $M$. Cada lista de cocientes $(z+x)/d$ es una tupla admisible. El coeficiente $C_s$ del §1 exige una cota inferior común sobre la densidad de esas listas para todo $d$ fijo y para casi todos los $d\le M^s$ en tres medias. El mismo $z$ sirve para todas. La versión $\widehat C_s$ del §8 añade divisores de factores pequeños hasta $M/(\log M)^2$.

* Si se alcanzara $1/e$ para el límite superior del #688, se tendría $\widehat C_{3/20}>1.16125$.
* Bastaría demostrar $\widehat C_{1/80}\le1.009$ para bajar a $0.35998$. Con $\widehat C_{1/80}\le1$ se bajaría a $0.35895$.
* Al tender $s$ a cero, $C_s$ y $\widehat C_s$ tienden a la constante $K_*$, que coincide con $C_*$ de [B-366](../cola_logaritmica/alcance.md).

La familia de §7.2, construida bajo la hipótesis del [corolario 3 de Granville](https://arxiv.org/abs/2010.01211v1), tiene coeficiente dos en el primer recuento y una media armónica que tiende a cero. Esto distingue esa familia del fenómeno simultáneo, pero deja abierta la posibilidad de que otros intervalos cumplan todas las exigencias.

No se ha demostrado una cota superior suficiente para ninguno de los coeficientes. El paso siguiente es explotar la relación entre los recuentos en $d$ y $rd$, sin permitir traslaciones distintas.
