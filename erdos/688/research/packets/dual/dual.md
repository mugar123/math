# Cota superior del centro medio hasta un sexto

Para cualquier constante positiva κ, sean L = log n, u = ρ⁻¹(κ/L) y y = n^(1/u), con ρ la función de Dickman. Se elige una clase por primo en (y,n], obligatoriamente la de b = ⌈n/2⌉ para los que no superan n/6. Si estas clases cubren [1,n] para tamaños arbitrariamente grandes, entonces

**κ ≤ <!-- const:cota -->466005491733/409090877500<!-- /const --> < <!-- const:objetivo -->71195289/62500000<!-- /const --> = 1,139124624.**

Esto mejora el valor 1,139202 de [coste](../../../concentracion/ronda3/coste.md) para el mismo régimen. Para la parte asintótica bastan el teorema de los números primos y el recuento clásico de lisos. Ni el redondeo por hipergrafos ni la uniformidad de Gowers forman parte de esta cota.

## Reducción a pesos

Sean w₁,w₂,w₃,w₆ funciones continuas no negativas en [0,1/2]. La distancia con signo m−b recibe peso w_g(|m−b|/n) con g = mcd(m−b,6). Las distancias no nulas y-lisas y las distancias ±q, ±2q con q primo mayor que n/6, en el intervalo permitido, son disjuntas y quedan pendientes tras los primos obligatorios. La discrepancia del borde simétrico afecta a lo sumo a un punto. En unidades de n/L estas demandas tienen peso total κA+B+o(1), donde

$$
 A=\tfrac13\sum_{r=0}^5\int_0^{1/2} w_{\gcd(r,6)}(s)\,ds,\qquad
 B=2\int_{1/6}^{1/2} w_1(s)\,ds+\int_{1/3}^{1/2} w_2(s)\,ds .
$$

En efecto, para cada c>0 fijo y x=cn, el teorema de Hildebrand (J. Number Theory 22, 1986, 289–307, [enunciado reproducido por Harper, p. 12](https://arxiv.org/pdf/1408.1662v1#page=12)) da Ψ(x,y) = xρ(log x/log y)(1+o(1)). Se cumple log y ≫ (log log x)² porque u ∼ log L/log log L. El cambio del argumento de ρ es O(u/L), y vρ′(v)=−ρ(v−1) implica que el cambio de valor es o(1/L). Así Ψ(cn,y) ∼ cnκ/L. Para e divisor de 6 los lisos múltiplos de e hasta sn se cuentan por Ψ(sn/e,y). La inclusión y exclusión da las frecuencias del máximo común divisor y la aproximación por escalones permite estos pesos. El término B resulta del teorema de los números primos con la sustitución s=2q/n en las distancias dobles.

Para t en (1/6,1] sea M(t) el máximo, sobre 1≤k≤6, r módulo 6 y −1/2≤x≤1/2−(k−1)t, de

$$\sum_{i=0}^{k-1} w_{\gcd(r+i,6)}(|x+it|).$$

Para t=p/n, la clase de p tiene peso a lo sumo M(t), al multiplicar sus distancias enteras por el inverso de p módulo 6 para leer sus residuos. Si el primer sitio considerado es negativo, se usa igualmente su residuo con signo. La función M es acotada y continua por tramos, pues para cada k permitido se parametriza el intervalo de x por su fracción de longitud. Por el teorema de los números primos se exige κA+B ≤ ∫M, donde se integra de 1/6 a 1. La misma desigualdad de coste limita el ínfimo variacional módulo 60, ya que el divisor con 60 determina el divisor con 6.

## Cálculo continuo exacto

El [archivo de pesos](dual-6-300-6.json) es copia íntegra del candidato de la búsqueda de pesos. Se toma cada entero como valor en j/N, N=300, con interpolación afín. Se ignoran las alturas de capacidad y el estado del optimizador de la propuesta. El [verificador](verificar.py) calcula

* A = <!-- const:A -->1799999861/1800<!-- /const --> y B = <!-- const:B -->703264339/600<!-- /const --> por trapecios exactos.
* ∫M ≤ <!-- const:M -->1155615883507/500000<!-- /const --> por integración exacta seguida de redondeo hacia arriba a una millonésima del peso entero.

Usamos X=Nx y T=Nt. En N/K < T < N/(K−1) se admiten hasta K términos. Para T fijo la suma es afín a trozos en X. Tanto los extremos admisibles como los cambios de pendiente tienen alguna posición en un nudo entero j del intervalo [−N/2,N/2]. Basta anclar en j≥0, pues la reflexión con inversión del orden cambia r por −r−k+1. Por no negatividad podemos extender a ambos lados hasta el borde manteniendo la fase del ancla.

Cortamos cada franja en los T con hT entero para algún 1≤h<K. En un tramo abierto los índices de la progresión extendida y los tramos de interpolación se mantienen fijos para cada ancla. En efecto el primer índice ausente en cada extremo está a distancia ≤K del ancla. La distancia K es siempre imposible en el interior porque KT>N. Así la prueba solo requiere h<K. Para el ancla se eligen los índices en el punto medio y se evalúan las mismas posiciones hasta los extremos por continuidad lateral. Un salto de M en un punto aislado carece de efecto.

En coordenadas 60T, cada tramo tiene extremos enteros a,b. El algoritmo obtiene todos los pares de alturas laterales de 60 veces cada suma afín, para las seis fases de cada ancla. Busca por pendientes los cambios de recta dominante y comprueba directamente en cada subtramo que la misma recta da el máximo de **todos** los pares en ambos extremos. Por afinidad esto certifica su dominio en todo el subtramo. La integral por trapecios de las alturas en la coordenada local z=(60T−a)/(b−a) se multiplica por (b−a)/(3600N). Los <!-- const:tramos -->540<!-- /const --> registros de [tramos.json](tramos.json) contienen a,b,K y la lista decreciente de pares (z,altura) de la envolvente, con racionales en texto. Se imprime su SHA-256 al reproducirlos.

## Reproducción

Ejecutar en este directorio con Python 3.10 o posterior y biblioteca estándar.

~~~sh
python3 -O verificar.py --self-test
python3 -O verificar.py
~~~

El primer proceso exige la cota estricta 1,139124623 para el mismo candidato, imprime VIOLATION: en objetivo_estricto y sale con 10. El segundo restaura el umbral, imprime CONTROL_OK y sale con 0. La primera prueba detecta la insuficiencia de este certificado para la meta reducida. No determina el óptimo entre todos los pesos. Con --emitir en la ejecución normal se regeneran tramos.json y constants.json.

Además se contrasta el cálculo para N=60, un peso determinista y doce pasos concretos con la enumeración de todos los orígenes en una malla de paso 1/60 en X. Se ensayan cinco envolventes elementales. El control de residuos sirve para el argumento constructivo separado, sin intervenir en la cota. Los decimales impresos por el programa son solo informativos.
