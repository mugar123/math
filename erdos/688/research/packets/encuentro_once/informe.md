# B-318 · El peor prefijo puede estar fuera del centro

OpenAI Codex como orquestador, encargo encuentro_once, lote 202 del 27 de diciembre de 2026 UTC. Base 8d1b868d7ea64ca4658874944186c61cd57fceec, copia 5a63ec0c40a033a0531fcf13f05549d47b81cca3, v121/14/255. Prueba escrita de autor con certificados enteros.

## 1. Qué se determina

Se fija el corte inclusivo 11 y **el orden creciente de los primos**. Llamemos profundidad al menor número de primos iniciales cuyas clases hay que fijar para que, para **cada** elección de ellas, una lista de pesos ordinaria pueda refutar la cobertura. Los pesos pueden ser reales no negativos, distintos por elección. Se estudia la suma de máximos de clase del §2, sin descuentos entre los primos libres.

* En 1583 hay exactamente **14** elecciones de las primeras siete clases que resisten cualquier lista de pesos. Se refutan todas las restantes, incluida la elección central. En particular, el peor caso para esta prueba no se puede suponer centrado.
* La profundidad vale **8 de 1583 a 1587** y **7 de 1588 a 1600**. El primer tamaño donde los siete primeros primos no bastan es 1583. Para tamaños menores que 31 se entiende que se fijan todos los disponibles si hay menos de siete. La afirmación para esos tamaños se refiere a enteros positivos.
* En todos los enteros $1291\le n\le1600$ se obtiene $L(n)=7$, donde $L(n)$ es el máximo corte primo admisible. Como supremo, $\varepsilon_n=\log7/\log n$. Desde el 7 hay cobertura, desde el 11 no, y el umbral inferior de $n^c<p\le n$ es estricto. Con las exclusiones previas de B-313 y la existencia en 1871 de B-308, $1601\le N_{11}\le1871$ para el primer tamaño que admite el 11.

El ensayo consistió en trasladar las listas de precios a varios tamaños y localizar las elecciones difíciles. Se intentó refutar la hipótesis del centro mediante mezclas certificadas en los residuos que quedaban. El resultado distingue una limitación del método de una cobertura real. La profundidad no tiene por qué crecer con el tamaño, incluso dentro de un solo hueco entre primos. No se infiere una cota asintótica de la tabla.

## 2. Criterio y todas las elecciones

Seguimos los [resultados señalados por el usuario](../../prior_work/parciales-27.md) de Balsa y Beltran, los árboles de [B-312](../arbol_grande/informe.md) y el argumento fraccionario de [B-313](../once_trece/informe.md). Para un prefijo de primos $P$ con sus clases elegidas, se quitan de $[1,n]$ los puntos ya cubiertos y se llama $U$ al resto. Los primos libres son $Q$. Un certificado es una lista $w_x\ge0$ soportada en $U$ con

$$
 \sum_{x\le n}w_x>\sum_{p\in Q}\max_{a\bmod p}\sum_{x\equiv a\bmod p}w_x.       \tag{1}
$$

Toda cobertura cobraría al menos el miembro izquierdo. Fijar más clases preserva el descarte. Se anulan los pesos en las nuevas clases. La suma izquierda pierde a lo sumo las cotas de esas clases y por lo menos esas cotas desaparecen de la derecha. Si $b\le n$ y no entra otro primo desde $b$, se extienden por cero los pesos de $b$.

Sea $S=\prod_{p\in P}p$. Por el resto chino una elección es un único residuo $a$ módulo $S$. Al añadir $p$ se conservan **todos** los $p$ hijos $a+jS$ módulo $pS$. Al principio $P=(11,13,17)$ y hay 2431 elecciones. En la tabla se comprueba cada tamaño inicial primo $b$ y se aplica la regla anterior hasta el siguiente. Fuera de los tres bloques, [B-313](../once_trece/alcance.md) usaba ventanas con a lo sumo tres primos fijados en 953–1290. En 11–952 su descuento de la primera intersección da (1) tras fijar el 11. En efecto, el peso que se anula en su clase no supera el máximo cobrado al 11 y cada clase de cada otro primo $p$ pierde al menos el mínimo de una clase módulo $11p$. Para $1\le n<11$ no hay primos disponibles.

### Reutilización de una lista de pesos

Cada registro guarda su ancla $a$, longitud $m$ y pesos nulos en las clases $a\bmod p$ del prefijo actual. Para cada primo libre $p$ hasta el final del bloque hay una cota $C_p$ de cualquier suma en una clase. Para un tamaño base $b$ y un desplazamiento entero $t$, la fase $a+t$ se descarta si

$$
 \sum_{1\le i\le m,\ 1\le i+t\le b} w_i>\sum_{p\in Q,\ p\le b}C_p.          \tag{2}
$$

Basta restringir, trasladar y extender por cero. La suma cobrada por cada primo solo puede disminuir. El reflejo respecto de $b+1$ descarta además la fase $b+1-a-t$. La versión rápida representa una fase por su distancia modular a $(b+1)/2$ módulo $S$. Como $S$ es impar y el centro nuevo reduce al antiguo, basta levantar esas distancias e identificar de nuevo los opuestos. El programa de C++ recorre las tuplas de restos sin identificar los reflejos. En estos datos siempre se fija el primo entrante. El campo 47 que activaría el modo de familias es mayor que todos los primos del árbol.

| Tamaños | Bases primas | Último primo fijado | Filas | Máximos |
|---|---:|---:|---:|---:|
| 1291–1458 | 22 | 23 | 770 | 171 611 |
| 1459–1558 | 14 | 31 | 7935 | 1 876 311 |
| 1559–1600 | 6 | 37 | 18 699 | 4 528 039 |
| Total | 42 | | 27 404 | 6 575 961 |

En el tercer bloque, tras el 31 solo quedan en 1583 las fases
$$
 [833,839]\cup[745,751]\pmod {955\,049\,953},
 \qquad 955\,049\,953=11\cdot13\cdot17\cdot19\cdot23\cdot29\cdot31.    \tag{3}
$$
Tras el 37 no queda nada. Usamos siete y ocho clases, respectivamente. Fijando todos los residuos de 31 o menos se habían descartado ya las demás bases primas, incluido 1597.

La [tabla de existencia](siete.json) contiene las 42 listas extraídas de los datos de B-316 en puente_siete/testigos.json, SHA-256 de origen 14f7e655db6eac72c9ae965495b02226d53384a800d7e473b42a3b3e0f8437ee. Es una fuente incorporada a la rama principal después de la reserva. Se comprueban de nuevo aquí los 9555 residuos y todos los sitios, con el mayor primo de cada lista igual al primer tamaño de su tramo.

## 3. Por qué las fases desplazadas no se pueden descartar con pesos

Cada mezcla de [fichas.json](fichas.json) guarda un denominador entero $D$ y triples $(p,b,h)$. A cada primo libre se le dan $D$ fichas. Un triple gasta $h$ de las del primo en la clase $b$ y da $h$ aciertos a cada sitio de $U$ que contiene. Cada sitio debe recibir al menos $D$ aciertos. Si la suma de los déficits positivos es a lo sumo el número de fichas no gastadas, cada déficit se puede atender con cualquier ficha, eligiendo la clase de su sitio. Los aciertos adicionales en otros sitios solo ayudan. Dividiendo por $D$, y completando a uno cualquier masa sobrante con clases arbitrarias, queda una mezcla fraccionaria por primo que cubre $U$. Al multiplicar por cualquier $w\ge0$ y sumar se contradice (1).

| Longitud | Fase | Último fijado | Denominador | Sitios en $U$ | Fichas libres | Déficit | Sobrante |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1585 | 835 | 31 | 100 000 | 1054 | 4 903 498 | 4 903 085 | 413 |
| 1585 | 839 | 31 | 10 000 000 | 1053 | 495 017 687 | 495 011 140 | 6547 |
| 1587 | 838 | 31 | 100 000 | 1054 | 4 963 945 | 4 953 482 | 10 463 |
| 1596 | 843 | 29 | 100 000 | 1100 | 4 868 063 | 4 829 148 | 38 915 |
| 1600 | 800 | 29 | 10 000 | 1103 | 496 282 | 493 342 | 2940 |

Para las tres primeras mezclas se restringe de $m$ a cada ventana de longitud $n$ con $1583\le n\le m$, sin perder ningún primo. Si la ventana empieza en $1+t$, con $0\le t\le m-n$, se obtienen la fase $a-t$ y por reflexión $n+1-a+t$. En la otra dirección, entre 1583 y 1596 solo puede resistir a tamaño $n>1583$ una fase $a$ para la que resistieran $a$ y $a-1$ a tamaño $n-1$, por las dos ventanas extremas. Se comienza por (3). En 1586 se quitan también las fases 836 y 839 y sus reflejos, usando dos certificados de (1) de márgenes enteros 8 y 336. Los conjuntos deducidos en ambas direcciones coinciden. El número de fases es 14, 12, 10, 4 y 2 desde 1583 hasta 1587 y cero hasta 1596. Al entrar el 1597 se usa su propio descarte del §2.

Las dos últimas mezclas se restringen de la misma manera a 1583–1596 y 1597–1600 respectivamente. En esos intervalos nunca bastan seis primos fijados en orden creciente. Esto completa la determinación de la profundidad. La resistencia de una fase solo se refiere a los pesos (1). Una mezcla no elige una clase entera.

## 4. Controles y alcance

En la carpeta de la entrega se han obtenido estos controles. Python 3.12.14 y C++17 usan enteros para las decisiones.

```sh
python3 verificar.py --completo --detalle
g++ -O3 -std=c++17 tuplas.cpp -o /tmp/epa318/tuplas
xz -dc a.xz b.xz c.xz | /tmp/epa318/tuplas
```

El primero comprueba los datos fraccionarios, los márgenes de los dos bordes, los testigos del 7 y todas las cotas y fases del árbol. La salida completa termina con los tres pares de la tabla de §2. El segundo control independiente del buscador verifica solo la exclusión por el árbol y las 14 fases a la salida del 31, con las tuplas de restos completas. Devolvió 27 404 filas, 6 575 961 máximos, 280 663 padres y 6 084 257 extensiones. Las filas son el certificado, sin necesidad de reproducir el algoritmo de elección o sus redondeos. La exploración inicial usó programación lineal y reutilización de listas. Los 27 469 registros preliminares se redujeron a 27 404 para la versión final. La rutina opcional de generación de mezclas usa HiGHS, SciPy y NumPy. Los verificadores no dependen de esos programas.

La comprobación corriente sin opciones es corta. Incluye las huellas SHA-256 de los tres bloques, la muestra de 1291, los testigos, las dos fronteras y las mezclas. Se usa también con optimización y con el modo adverso, que altera los datos de las listas, cotas y fases. El control de todas las longitudes del árbol requiere la primera orden de arriba. No se usó Lean en este paquete. Se conserva como evidencia de autor pendiente de revisión independiente.

**Límite general.** Si los primos libres suman al menos uno en recíprocos, ninguna lista de (1) puede descartar un prefijo. Basta promediar el peso en las $p$ clases de cada primo libre. Para el corte $n^{0.36}$, fijar todos los primos admisibles hasta $n^t$ con $0.36<t<1/e$ deja suma $-\log t+o(1)>1$. Una profundidad fija de esta clase de certificados no puede demostrar el objetivo asintótico. La investigación continúa con el coste de los solapamientos, no ampliando esta tabla.
