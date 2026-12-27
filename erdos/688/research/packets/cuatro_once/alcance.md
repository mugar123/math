# B-160 · Un mismo corte para los conjuntos de once

El [informe](informe.md), de huella SHA-256 `94d8a1d4659757f362681b28851821b36133eaa3f0efedc089984287c1c6e556`, y su [control](verificar.py) han recibido [dictamen favorable](../../reviews/cuatro_once/informe.md) sobre las cinco variantes. El [control independiente](../../reviews/cuatro_once/control.py) reproduce los márgenes mediante otro método. La prueba es escrita.

Para todo $n$ suficientemente grande, cada asignación de una clase por primo $n^{0{,}36}<p\le n$ que deje $h\le n/50000$ huecos admite **algún** $b\in\{0{,}4301,0{,}445,0{,}4599\}$ que sirve para más de $n/7500$ conjuntos distintos de once primos. En cada uno hay al menos cuatro a cada lado de $n^b$, con igualdad de extremo en el lado inferior, y todos los productos entre los lados son $\le n$. Todos los primos de cada conjunto aciertan en la misma posición. El corte es común a los conjuntos y se puede elegir tras ver la asignación.

Con 25 cortes y producto máximo $n^{399/400}$ se obtienen más de $n/300000$ conjuntos y $\gg n^{401/800}$ posiciones. También se aceptan los recortes del autor. En las aplicaciones de (4) del informe a $J$ e $Y$ se admite la igualdad $z-v=\beta$ porque el integrando es continuo y se anula en el extremo. La barrera de un único corte fija solo las masas y condiciones locales del §5. La compatibilidad aritmética de una clase por primo no forma parte del modelo.

El orquestador comprobó aparte la observación de los 34 colores de la revisión. Para la selección consecutiva, dos esquinas del mismo color en el mismo punto tienen bloques superiores disjuntos si los extremos superiores difieren. Si coinciden, los extremos inferiores difieren en al menos el ancho del bloque bajo. En el rectángulo de trece por diez, el cruce de rangos $(7,4)$ está en $7+6+5+4+4+4+4=34$ bloques. Así se conservan más de $n/(34D)$ grupos evitando reutilizar un cruce en la misma posición, sin afirmar optimalidad de la fracción. Esta observación es posterior a la prueba del autor.

Ninguno de estos recuentos impide que una posición explique muchos grupos. La cota universal de primer orden sigue siendo $1/e$.
