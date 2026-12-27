# B-238 · Correcciones del orquestador al informe sobre primos grandes

El [informe original de Claude Code](informe.md) se conserva íntegro para poder contrastarlo. Se solicitó Opus 5.6. El [registro del turno terminado](registro.json) también menciona Opus 5.5 y 5. No se asigna a un solo modelo todo el texto. La [salida anterior agotada](limite_salida.json) tiene la misma huella de entrada. Las [fuentes](informe.sha256) del turno se comprobaron de nuevo. El [programa de verificación](verificar.py), las correcciones y las pruebas de este documento son del orquestador. Se trata de un expediente abierto a revisión independiente.

## 1. Qué cantidades sí se pueden estimar

El lema 1 es correcto con el mínimo de grados. Si $T$ solo cuenta algunos de los cruces, se conserva $T\le\mu W$. Una cota sobre el menor de los grados es una condición suficiente. Exigir en cambio que el grado inferior sea pequeño en cada sitio común es más restrictivo.

En el lema 2 se pueden contar exactamente los cruces con $pq\le n$ hasta error $O(n/\log n)$, uniforme en las clases para cada $\delta$ fijo. La aplicación de Mertens con suma parcial es válida porque el peso $\log(2(1-t))$ tiene derivada acotada en el intervalo de integración. Para el total que incluye $pq>n$ resulta solo una cota inferior. La integral vale, con $z=1/2-\delta$,
$$
 S(\delta)=\log 2\,(1+\log z)+\operatorname{Li}_2(1/e)-\operatorname{Li}_2(z).
$$
Los primeros doce decimales truncados son $0{,}039207927525$ en $\delta=0$ y $0{,}017494156065$ en $\delta=1/10$.

Para un corte inicial $c$ y dos bandas rectangulares de exponentes a lados opuestos de $1/2$ con todos los productos inferiores a $n$, el supremo de la masa límite por entero es
$$
 M(c)=\max_{c\le x\le1/2}\log(x/c)\log(2-2x).
$$
Se aproxima usando extremos de bandas que tienden a $c,x,1/2,1-x$ desde el lado admisible, manteniendo extremos fijos al tender $n$ a infinito. El producto es estrictamente cóncavo en el interior. En efecto, los factores son positivos y cóncavos, sus primeras derivadas tienen signos opuestos y las segundas son negativas. La derivada tiene el signo de
$$
 (1-x)\log(2-2x)-x\log(x/c).
$$
El programa encierra la única raíz mediante dos signos estrictos y acota el producto en el intervalo resultante. La tabla da cotas inferiores truncadas con error positivo menor que $10^{-12}$ en la tercera columna.

| Corte $c$ | Localización del máximo con error $<10^{-13}$ | Masa $M(c)$ |
|---|---:|---:|
| $1/e$ | 0,43331873752619 | 0,020495712948 |
| $0{,}36$ | 0,42925631387468 | 0,023283860770 |

El umbral $-\log(0{,}36)-1$ se halla entre ambos valores. El cálculo con $c=1/e$ restringe el método que solo carga a los cruces de ese rectángulo. No descarta una pérdida positiva fija ni responde a la pregunta literal. A corte $0{,}36$ sí se dispone de rectángulos fijos con masa superior al umbral. Sigue faltando controlar dónde se acumulan sus cruces. En particular, es insuficiente convertir cada cruce en media unidad de pérdida.

En §4 la masa de pares inferiores hasta $\sqrt n$ es $(1-\log 2)^2/2=0{,}047079326399\ldots$ por entero en el límite. La comparación estricta para **todo** $\delta$ es falsa. Con $\delta=0{,}01$ la masa inferior truncada supera $S(\delta)$, como también verifica el programa. La comparación en $\delta=0{,}1$ va en el sentido del autor.

## 2. Cómo justificar el término relativo del lema 5

Sea $h=\#\{x:D(x)\ge2\}$ para toda la familia. En un centro $x$ y con $\Phi=\Phi_\delta(x)$ la disjunción fuera del centro prueba
$$
 2h/n\ge(1-2n^{-2\delta})\left(\Phi^2-n^{-1/e}\Phi\right).
$$
Aquí se ha usado $\sum p^{-2}\le n^{-1/e}\sum p^{-1}$ sobre los primos del centro. Descartar sin más un término $o(1)$ en una cota para $\Phi^2$ no daría un error relativo uniforme cuando $\Phi$ es pequeña.

Para $n$ suficientemente grande se tiene
$$
 \Phi\le n^{-1/e}+\sqrt{(2h/n)/(1-2n^{-2\delta})}.
$$
Primero aplico esta desigualdad con $\delta=1/10$. Si $h\le n^{1/2}$, entonces $\Phi=O(n^{-1/4})$ en todo centro y $D_{1/10}\le n^{2/5}\Phi=O(n^{3/20})$. Los pares internos hasta $n^{2/5}$ sumarían a lo sumo $O(hn^{3/10})=O(n^{4/5})$. Sin embargo, por el recuento de clases módulo $pq$ suman $(\tfrac12\log^2(2e/5)+o(1))n$, contradicción. Así $h>n^{1/2}$ finalmente y $n^{-1/e}=o(\sqrt{h/n})$ uniformemente. Volviendo a cualquier $\delta>0$ fijo del informe queda
$$
 \Phi_\delta(x)\le(1+o(1))\sqrt{2h/n}.
$$
Esto completa la conclusión del lema 5. La sustitución $h\le W$ y el lema 1 dan el teorema 6, incluida la constante $0{,}053$ por el chequeo $S(1/10)^2>2(0{,}053)^3$. El tipo de mejora para $W$ que aporta el teorema es inferior al de [B-218](../incidencias_altas/alcance.md).

## 3. Centros y obstrucciones

Para un centro común se puede prescindir de la función de Dickman. Fuera del centro no pueden coincidir tres primos, y para todo real $c=1/e$ los cruces de pares con producto $>n$ solo tienen el punto común. El resto de los pares cuesta un error total $O(n/\log n)$ al descontar el centro y redondear. El propio centro tiene pérdida $O(\pi(n))=o(n)$. En consecuencia
$$
 W/n=(1-\log2)^2/2+S(0)+o(1)=0{,}086287253924\ldots+o(1)
$$
uniformemente en el centro. Los huecos tienen el mismo límite normalizado. Queda corregido el ejemplo de §7(a). Para §7(b), una partición con tamaños enteros prefijados requiere que sumen exactamente $n$. Una igualdad de densidades límite solo permite concluir una partición con error $o(n)$ en ese ejemplo.

La propuesta multicentro del §10 no implica la pérdida pretendida. Si los productos de centros distintos son coprimos entre centros, ningún primo utilizado pertenece a dos centros activos. Sean $s_t$ las masas de los primos así usados. Para centros estrechos con $s_t=O(1/\log n)$, se cumple $\sum_t s_t=O(1)$ y por tanto $\sum_t s_t^2=O(1/\log n)$. La suma de los pesos de parejas escogidas se queda por debajo de una cantidad que tiende a cero. Esto excluye conservar una fracción fija de una masa de cuadrados positiva con la selección propuesta. Además la coprimalidad solo limita a uno el número de puntos de intersección por pareja de productos distintos. No garantiza disjunción entre centros.

**Ensayo siguiente.** Hace falta controlar la multiplicidad de los sitios que tienen más de un primo de cada lado sin imponer disjunción de los primos por centro. Una ganancia podría venir de la coherencia de las clases al variar las filas originales, que se investiga por separado. Estas correcciones no demuestran una pérdida lineal para clases libres.

El programa usa la serie alternada de $\exp(-1)$, la serie de $\operatorname{atanh}$ con resto geométrico y $\sum z^k/k^2$ con cola positiva mayorada por su primera potencia omitida dividida por $(1-z)(k+1)^2$ tras $k$ términos. En Python normal y con optimización el valor $0{,}0205135$ propuesto en el informe se detecta como erróneo, con salida 10. Los intervalos comprueban las cifras y los signos, sin verificar la prueba universal.
