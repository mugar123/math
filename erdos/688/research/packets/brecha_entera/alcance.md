# B-228 · Una pérdida por elegir una sola clase por primo

Acepto la [prueba escrita](informe.md) para el problema con todos los primos y para todos los enteros suficientemente grandes, con el alcance del [dictamen independiente de Codex](../../reviews/lectura_exponentes/informe.md). Los cálculos del [autor](verificar.py) y del [revisor](../../reviews/lectura_exponentes/control.py) se han reproducido por separado. La cadena analítica de la prueba sigue sin formalizar en Lean.

## Resultado

En el problema original se toma, por cada primo $n^c<p\le n$, una sola clase. En el modelo fraccionario se reparte una unidad entre sus clases, exigiendo que cada entero de $[1,n]$ reciba al menos una unidad. Sean $\varepsilon_n$ y $\varepsilon_n^*$ los respectivos supremos de $c$ y
$$
 \alpha=1/e,\quad \delta=(3\alpha-1)/2,\quad
 \sigma_n=\frac{n^{-\delta}}{\sqrt{\log n}},\qquad R_n=n\sigma_n.
$$
Para todo $n$ suficientemente grande,
$$
 \boxed{\quad\varepsilon_n^*-\varepsilon_n>0{,}09520\,\sigma_n.\quad}
$$
La prueba da además las siguientes garantías para cualquier elección entera.

| Corte mínimo admitido | Huecos que quedan como mínimo |
|---|---:|
| $\varepsilon_n^*-0{,}04\sigma_n$ | $0{,}0909 R_n$ |
| $\varepsilon_n^*-0{,}09\sigma_n$ | $0{,}0085 R_n$ |

En $n=23$, los supremos son exactamente $\log 2/\log 23$ y $\log 3/\log 23$. El ejemplo comprueba la convención del corte estricto. No se aplica a 23 la desigualdad asintótica.

## Qué hace posible la comparación

En el corte fraccionario exacto se ha excluido el primo del extremo. Se utiliza allí un peso de las posiciones cuyo precio total es menor que uno. Promediar traslaciones truncadas conserva los límites de cada clase antigua y permite contar las que entran al bajar el corte. Las repeticiones de las clases enteras cuestan una cantidad adicional que se mide en ese mismo peso.

El argumento de [B-218](../incidencias_altas/alcance.md) se aplica tras dividir las parejas por el tamaño del producto. La menor anchura de las celdas compensa la reducción de grado del determinante. El cambio de pesos en (12a) y el recuento de diferencias entre dos conjuntos de nivel en (22b) dan la constante mayor. La conversión de escalas utiliza el [corolario 1.3 de Guth y Maynard](https://arxiv.org/abs/2405.20552v2). En §7 quedan dos versiones con menos dependencias.

## Consecuencia en el corte $1/e$

La prueba de (12) establece la hipótesis (21) del [§8 de B-229](../brecha_parejas/informe.md). Para las ventanas de ese trabajo, $0\le f_i\le1$, los incrementos están acotados por $1/\lfloor n^{0{,}9}\rfloor$ y la media cuadrática es a lo sumo la raíz de la media. Si la media tiende a cero basta la no negatividad. La aplicación hasta la raíz requiere exceso sin peso $o(n)$ como en B-229. El [dictamen](../../reviews/lectura_exponentes/informe.md) verifica también las consecuencias numéricas.

* Con los primos de $(n^{1/e},n/2]$, el mínimo número de huecos enteros supera en más de $0{,}25421R_n$ al mínimo defecto fraccionario de esos mismos primos.
* Con cualquier selección adicional de los primos de $(n/2,n]$, la diferencia supera $0{,}07475R_n$ **si el defecto fraccionario sigue siendo positivo**. En particular esa conclusión no se aplica al corte $1/e$ con todos los primos, donde la cobertura fraccionaria es posible.
* Con todos los primos y $V$ huecos finales, se asigna un solo testigo a cada posición que las clases altas cubren por primera vez. Si $a_n$ es el máximo fraccionario de la primera diferencia relativa, el número de parejas enteras de diferencia $\le a_n n$, más $V$, supera $0{,}21467R_n$. Si $V=o(R_n)$, más de $0{,}00006 R_n$ parejas aparecen antes de $(a_n-0{,}2146R_n\log n/n)n$. No se afirma que exista tal elección entera.

## Límite

La distancia mínima demostrada entre los exponentes es positiva para cada tamaño suficientemente grande. Es menor en escala que cualquier potencia fija de $1/\log n$. No se sabe si la **diferencia real** tiende a cero. La cota de primer orden sigue siendo $1/e$. La segunda pregunta, si $\varepsilon_n\to0$, sigue abierta.
