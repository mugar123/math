# B-230 · Márgenes adicionales para la primera pareja

Acepto la [propuesta posterior a B-224](../lectura_defecto/compresion.md) con dos precisiones del [dictamen independiente de Opus](dictamen.md). La revisión solicitó Opus 5.6 y el [registro](registro.json) también indica 5.5 y 5. El lector comprobó el razonamiento en las [fuentes indicadas](dictamen.sha256). El orquestador realizó las comprobaciones de cálculo.

## Entradas que se han vuelto a verificar

La demostración usa los **cuatro techos a nueve decimales** y un barrido adicional del perfil B. Son hipótesis numéricas que se certifican con las tablas, más precisas que las cotas impresas en el informe de B-224. Se han recalculado tanto en el [programa de origen](../../packets/defecto_mitad/verificar.py) como por [sumas independientes](../lectura_defecto/control.py).

| Tabla | Techo del saldo antes de la cola, multiplicado por $10^9$ |
|---|---:|
| libre | −153951 |
| masa | −48556397 |
| mas | −6336910 |
| menos | 2321455 |

Para el nuevo barrido se usa `python3 research/reviews/lectura_defecto/control.py --compresion`. Se reprodujeron los 123 673 intervalos y el minorante de $Z_{3/4}(f_B)$ de $0{,}0035877544935$ redondeado hacia abajo. La salida completa de ese comando tiene SHA-256 `5dce6d238bed012d4b09b6ced80c1caea3218f036b8727e9252042c5b5a98edb`, igual con y sin optimización. Se mantiene la cola de §4 de la propuesta. El control de regresiones de revisores incluye ahora esta opción.

Para (11) de [B-224](../../packets/defecto_mitad/informe.md), se elige un único tamaño mínimo a partir del cual hay cobertura fraccionaria completa y una pareja obligada. Ambas propiedades son independientes de $\alpha$. Para cualquier tamaño posterior, **todos** los cortes $\alpha\in(1/2,1]$ satisfacen a la vez la equivalencia entre no necesitar parejas en $(n/2,\alpha n]$ y poder cubrir solo con testigos simples el defecto no atendido por el resto. La equivalencia usa un programa finito. Así se puede aplicar también con $\alpha=a_*+c/\log n$. La uniformidad analítica adicional es la de (12) en B-224.

## Conclusión

El límite $a_*$ de la posición relativa más tardía de la primera pareja fraccionaria satisface
$$
                       0{,}738706<a_*<0{,}740666.
$$
Para $x_n=\log n\,(a_n-a_*)$ se tiene
$$
              0{,}02769<\liminf x_n\le\limsup x_n<0{,}1818.
$$
La convergencia de $x_n$ queda abierta. Las cifras ilustrativas del §7 del dictamen no son umbrales efectivos y para el extremo inferior rige la fracción exacta de (A).

Si quedan $o(n/\log n)$ huecos finales al corte crítico, en todo reparto entero del tipo de [B-222](../../packets/paresfinales/alcance.md) se requieren, para $n$ suficientemente grande, más de $0{,}00001784\,n/\log n$ parejas en $(n/2,0{,}74071n]$ y más de $0{,}00000572\,n/\log n$ en $(n/2,0{,}74068n]$. Son exigencias de localización y pueden solaparse con las otras cuotas. No se ha deducido la existencia ni la imposibilidad de un reparto entero.
