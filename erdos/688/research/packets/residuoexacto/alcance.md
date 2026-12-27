# B-136 · Alcance de la construcción revisada

26 de diciembre de 2026. La [lectura independiente R136](../../reviews/listaentera/informe.md) terminó sin objeciones a la [demostración escrita](informe.md). El cotejo reproduce los 15 ficheros del manifiesto y la salida del control. El revisor añadió [otro control](../../reviews/listaentera/control_revisor.py). No se ha certificado en Lean la construcción asintótica.

Para cada $n$ suficientemente grande, sea $L=\log n$ y $z_0=\lfloor\exp(L^{7/10})\rfloor$. Existe una elección de una clase por cada primo $z_0<p\le n/2$ cuyo conjunto completo de huecos $H_0$ cumple, usando **todos** los primos de $(n/2,n]$,
$$
 F(H_0)=|H_0|,\qquad
 I(H_0)=|H_0|-\lfloor n\exp(-5\sqrt L)\rfloor .
$$
Se fija una elección concreta de las clases inferiores. Se pierde más que $n^{1-\delta}$ para cada $\delta>0$ fijo en tamaños suficientemente grandes, aunque la pérdida es $o(n/(\log n)^A)$ para todo $A$ fijo. El resultado no implica que al volver a elegir las clases inferiores se conserve esta dificultad. En particular no da una cota superior para $\varepsilon_n$.

## Precisiones tras la revisión

* Las distancias entre $2R$ e $Y$, y entre $2R$ y $P_0=P\cap J$, son como máximo $0{,}32n$. También quedan fuera de las diferencias primas altas.
* Dos etiquetas distintas $U,V$ tienen el mismo cardinal. Por eso las dos diferencias de conjuntos son no vacías. La divisibilidad de cada diferencia cruzada de posiciones requiere un primo en la diferencia de conjuntos del sentido correspondiente.
* Los $a_0$ colores auxiliares acotan la contribución de **todas** las parejas de esos colores, incluidas las accidentales. Los testigos alcanzan esa cota sin conflictos. Así se mantiene $\nu=3g+a_0$ sin exigir unicidad del emparejamiento.
* En las seis pruebas a escala finita el verificador imprime $I=m+3g$ deducido del grafo calculado, con $a_0=0$. No se ejecuta una optimización global sobre las elecciones de las clases inferiores. Las instancias pequeñas tienen otra geometría y sirven para comprobar la lógica de la construcción.

