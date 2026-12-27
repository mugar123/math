# Cuántos vectores de residuos pueden violar V y V′

Revisión de la vía de [ventanas](../global/ventanas.md). Tomo su notación. Son resultados parciales por conteo y una condición determinista sobre los vectores excepcionales. El cuantificador universal de V sigue abierto.

## 1. Resultado

Fijemos n grande, u=369/1000, v=370/1000, N=n^v. En intervalos diádicos de primos de la banda elegimos I,J disjuntos, con m=⌈√(PRN/n)⌉ primos cada uno, y T otra franja disjunta. No hace falta que los bloques sean consecutivos ni la hipótesis de diámetro. Los vectores contados son todas las elecciones de una clase por primo de I y J. No se asignan clases a T. Los máximos se toman después de fijar el vector.

Sean 2≤K≤n^(1/20) y C₀ una constante absoluta. Para n suficientemente grande, uniformemente en todas esas elecciones de conjuntos, se tienen las dos cotas siguientes.

1. Salvo una fracción O(n^(−0,869)) de los vectores, V vale con ∑M_q(X)≤C₀K|X|. Se puede fijar K=2.
2. Salvo una fracción ≤K^(−m/8) de los vectores, se pueden retirar menos de m/2 **etiquetas** de I∪J de modo que la unión Z de las filas que no las usan verifica
$$
 |Z|≥|X|/9,\qquad \sum_{q\in T}M_q(Z)≤C₀K|X|.
$$
Si se asume el diámetro de ventanas, puede usarse |X|/3. El conjunto Z es el mismo para todas las consultas.

La cota exponencial del segundo punto se transfiere a una estimación para todos los bloques de dos celdas considerados a la vez, en §5. En particular, si V′ falla para todo C, las clases deben estar entre conjuntos excepcionalmente pequeños de vectores. No hay un supuesto de muestreo en la condición necesaria del §4.

## 2. Consulta y bosque

Para cada q y b módulo q se traza un grafo bipartito en I,J. Hay arista p,r si existe un x en [1,n] que cumple las tres clases de p,r,q. Ese x es único por 3u>1. Distintas aristas pueden dar el mismo x. Por eso el número de aristas **mayora** la carga de posiciones distintas. Para un centro común perteneciente al intervalo se pueden tener todas las aristas con una sola posición. Usar la cota por aristas para demostrar rareza es válido incluso con esa sobrecuenta.

Contamos fracciones de vectores mediante la probabilidad uniforme independiente en cada coordenada. Fijada la clase del padre de una arista, para el hijo hay a lo sumo n/(q·padre)+1 opciones porque el padre y q ya fijan una progresión. Como q·padre≤n^(2v)<n, la fracción permitida de clases del hijo no supera
$$
 γ_q=\frac{2n}{PRq}≤2n^{1-3u}.
$$
Aquí usamos que las celdas están contenidas en la banda. El exponente 1−3u vale <!-- const:gamma -->-107/1000<!-- /const -->. La misma estimación sirve cualquiera que sea el lado del padre. En un bosque con aristas prescritas, incluso si cada arista tiene su propia consulta fijada de antemano, exponer las raíces y luego los hijos da una cota por el producto de los γ_q correspondientes. No se hace esta multiplicación para ciclos que reutilicen un hijo ya asignado.

## 3. Consultas de carga alta

Llamemos testigo a una estrella de d=<!-- const:grado -->32<!-- /const --> hojas en una consulta, o a un emparejamiento de
$$
 h_q=\lceil64 K(N/q+\log n)\rceil
$$
aristas en una consulta. Cuando h_q>m la segunda posibilidad se ignora. Si una consulta no contiene ninguno de los dos, tiene menos de 64h_q aristas. En efecto un emparejamiento maximal de tamaño menor que h_q toca todas las aristas y cada extremo tiene grado <32. Si no queda testigo en ningún grafo, la suma de máximos es a lo sumo
$$
 64\sum_{q\in T}h_q=O(KN)
$$
por Mertens en la franja y π(N)=O(N/log N). Esta conclusión es uniforme y sigue valiendo sobre cualquier subfamilia inducida. El tamaño de X es al menos N/4−o(N). En efecto las m² filas de paso pr miden n/(pr)+O(1), los productos de tres etiquetas superan n y la pérdida por solapamiento es O(m⁴)=o(N) porque m≤2n^0,055. Esto justifica la constante C₀ de §1.

Para una suma ponderada de testigos, multipliquemos la fracción de vectores que admite cada testigo concreto por K elevado a un cuarto de su número de vértices. Hay ≤n^(2v) consultas (q,b). Las estrellas contribuyen en total a lo sumo
$$
 n^{2v}(2m)^{d+1}(2n^{1-3u})^d K^{(d+1)/4}=o(1).
$$
Antes del último factor el exponente es 0,74+33·0,055−32·0,107=−0,869. Aun para el K máximo el exponente es <!-- const:potencia -->-913/2000<!-- /const -->.

Para cada consulta, los emparejamientos de h=h_q aristas son a lo sumo m^(2h)/h!, por ordenar las aristas y dividir por las permutaciones. Como m²γ_q≤8N/q, el coste ponderado es como máximo
$$
 K^{h/2}\left(\frac{8eN}{qh}\right)^h≤(2\sqrt K)^{-h}.
$$
El total sigue siendo o(1) al incluir todas las consultas, ya que h≥128 log n. Por tanto la suma ponderada de todos los testigos tiende a cero uniformemente. La suma sin pesos es O(n^(−0,869)), que prueba el primer resultado por unión. No se impone que las consultas sean independientes.

## 4. Condición determinista y conteo de la excepción

Para un vector concreto, mientras quede un testigo en los vértices aún disponibles, se retiran todos sus vértices. Se detiene al quedar sin testigos o al alcanzar al menos m/2 vértices retirados. En el primer caso, si se retiraron menos de m/2, conservamos al menos m²/2 filas porque cada vértice elimina a lo sumo m. Su unión Z tiene tamaño ≥N/8−o(N) frente a |X|≤N+o(N). En bloques de diámetro O(m log n) los pasos son todos (1+o(1)) veces el menor, pues m log n=o(min(P,R)), y por tanto queda al menos (1/2−o(1))|X|. La suma de máximos sobre Z está controlada por §3.

En consecuencia, **todo vector que falle la conclusión 2 admite una secuencia de testigos disjuntos en etiquetas que abarca al menos m/2 vértices**. Se pueden usar consultas distintas en cada extracción. Esta alternativa determinista también sirve si el vector se elige con pleno conocimiento de los bloques. Es una condición necesaria y no una caracterización, porque los solapamientos de posiciones o el empleo de otras formas de elegir Z pueden salvar una familia rica en testigos.

Para contar esas secuencias sea F la suma ponderada de §3. La intersección de las condiciones de una secuencia fija de longitud j y soportes disjuntos tiene probabilidad igual al producto, por independencia de las coordenadas. Al quitar el peso, si el soporte conjunto tiene tamaño al menos m/2 aparece un factor a lo sumo K^(−m/8). Se suman los productos de pesos sobre todas las secuencias disjuntas, mayorándolos después por F^j sin restricción de disjunción. Como F≤1/2 para n grande, sumar sobre j≥1 cuesta a lo sumo uno. Esto demuestra el segundo resultado incluso si las extracciones originales eran adaptativas.

Un corolario es que, en cualquier familia de vectores de densidad al menos exp(−Bm) entre todas las asignaciones, con B fijo, existe una elección que cumple el segundo resultado con constante dependiente de B. Basta K>exp(8B). No se obtiene que cada miembro de la familia lo cumpla.

## 5. Concentración simultánea en muchos bloques

Sea una pareja fija de celdas con b y c bloques retenidos disjuntos dentro de cada lado, b≤c. Aquí b denota una cuenta de bloques. Se usa el mismo m en ambos lados. Llamemos mala a una pareja si falla la conclusión 2 para sus residuos efectivos. Para cualquier vector con al menos tres cuartas partes de parejas malas, una inyección uniforme de los b bloques a los c produce en esperanza a lo sumo b/4 parejas buenas. Con probabilidad al menos 1/2 habrá al menos b/2 parejas malas por Markov.

En sentido inverso, para cada inyección fija y un vector uniforme en el producto de todas las clases, las b parejas resultantes usan conjuntos disjuntos de coordenadas. La fracción con al menos b/2 de esas parejas malas es ≤2^b K^(−mb/16). Por doble conteo la fracción de **todos los vectores de las dos celdas** con al menos tres cuartas partes de parejas malas es a lo sumo
$$
 2^{b+1}K^{-mb/16}.
$$
El resultado solo requiere disjunción dentro de cada celda para la pareja de celdas considerada. Se permiten elecciones distintas de partición en otras parejas de celdas.

Si se toma la contraposición de la transferencia de ventanas §2, en una sucesión de redundancia o(n) la proporción ponderada de parejas buenas debe ser o(1), para cualquier K fijo. En efecto, cada buena tiene al menos α|X| posiciones en Z y como máximo C₀K|X| incidencias con las clases realmente elegidas en T. Al elegir un corte de grado fijo superior a 2C₀K/α, al menos α|X|/2 de esas posiciones tienen grado inferior al corte. La suma de encuentros de grado inferior a ese corte es o(n) por el cálculo de segundos momentos de ventanas. Cada aparición se cobra a un par A,B distinto. La suma de |X| sobre todas las parejas retenidas es de orden n y dentro de cada pareja de celdas los tamaños son comparables. Por ello, salvo masa o(1) de parejas de celdas, al menos tres cuartas partes de los pares de bloques deben ser malos. Esto localiza una exigencia simultánea en muchas celdas. No se pueden multiplicar las rarezas entre celdas que compartan etiquetas.

## 6. Reproducción

Ejecutar en este directorio con Python 3.10 o posterior los dos procesos por separado.

~~~sh
python3 -O verificar.py --self-test
python3 -O verificar.py
~~~

El primero elimina el factor 2 que absorbe el redondeo en la consulta del §2. Sobre n=920, P=16, R=22, I={17,19}, J={23,29}, q=31, b=0 y clase 1 de 17, la fracción de clases de 23 admisibles es 2/23, superior a 115/1364. Sale con 10 y VIOLATION: en condicional_hijo. Restaurado el factor, el segundo da CONTROL_OK y 0. Este ejemplo pequeño comprueba las condiciones de la consulta n>q·padre y pqr>n, sin exigir simultáneamente la parametrización asintótica de los bloques.

El [programa](verificar.py) comprueba todas las clases en ambas orientaciones y los 434 pares de consulta y bosque no vacío en ese ejemplo. Los conteos de asignaciones completas se calculan uniendo las relaciones de aristas y multiplicando por los tamaños de coordenadas libres. Además se contrasta la desigualdad del emparejamiento maximal en todos los grafos bipartitos con partes del mismo tamaño entre 1 y 4. La prueba general no extrapola de esos ejemplos. La opción --emitir regenera las constantes.
