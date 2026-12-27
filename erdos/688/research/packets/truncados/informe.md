# B-93 · Bosques de siete pares en una posición

Codex, truncados, 26 de diciembre de 2026. Argumento escrito sin revisión independiente ni Lean.

**Estado.** Queda abierta W. Obtengo una condición necesaria para que falle
\[
 W\gg n^{0.947}/(\log n)^2 .
\]
Esta cota, si se probase, ganaría 0,0005 en el exponente para el extremo inferior 0,369. La condición se refiere exclusivamente a subconjuntos de primos y congruencias multiplicativas cortas. Una familia excepcional de subconjuntos, de densidad \(O(n^{-0.001+o(1)})\) aun condicionando *cualquier pareja* de etiquetas, tendría que recibir probabilidad tendente a uno al muestrear desde aciertos reales. Demuestro la necesidad, la estimación de densidad y el descarte de grandes contribuciones individuales de primos exteriores. Construyo también una obstrucción a quitar ese descarte, con grados de posiciones controlados en toda la banda.

## 1. Prueba que se aplica a un conjunto de etiquetas

Pongo \(P=n^{0.369}\), \(K=\lfloor n/P^2\rfloor\), \(t=\lfloor n^{0.053}\rfloor\), \(B=n^{0.097}\). Uso los primos \(I=(P,2P]\), incluidos para n grande en la banda pedida. Su número \(s\asymp P/\log n\) se obtiene del teorema de los números primos. Todas las potencias siguientes son de n. En particular \(2K<P\) para n grande.

Dado cualquier subconjunto S de t etiquetas de I, para \(r\in I\setminus S\) y \(b\in\mathbb F_r^*\) defino el grafo simple
\[
 G_{r,b}(S)=\{\{p,q\}\subset S:\ j p q\equiv b\pmod r,\quad 0<|j|\le K\}.
\]
Hay como máximo un j por arista. Sean m su número de aristas y F el número de listas ordenadas de siete aristas distintas cuya unión es un bosque. Pongo
\[
 U(S)=\sum_{r,b}1_{m\le B}F(G_{r,b}(S)),\qquad
 \mathcal B=\{S:U(S)> n^{0.732}\}.
\]
No intervienen los residuos elegidos. El umbral para B mide aristas, no la altura de una posición.

**Lema.** Si \(S\notin\mathcal B\), uniformemente para cualquier elección de un b no nulo por r,
\[
 \sum_r m(G_{r,b_r}(S))=o(Kt^3). \tag{1}
\]
En efecto, después de i aristas acíclicas, las parejas prohibidas dentro de las componentes suman a lo sumo \(\binom{i+1}2\), por convexidad. Así \(F\ge(m/2)^7\) para \(m\ge42\). Por Hölder las filas de hasta B aristas aportan
\[
 O(P+P^{6/7}U(S)^{1/7})=O(n^{0.421-0.001/7})=o(Kt^3).
\]

Para las filas mayores incluyo la prueba de eliminación por sumas de inversos. Es la parte de la cuenta que adapta el método de propagación a esta escala. Si \(m>B\), hay \(\gg m^3\) ternas ordenadas de aristas disjuntas, pues cada vértice elimina a lo sumo t aristas y \(B/t\to\infty\). Para una terna formo
\[
 Z=1/(p_1q_1)+1/(p_2q_2)+1/(p_3q_3).
\]
Módulo r, \(b_rZ\) tiene representante de módulo a lo sumo \(3K\). Cauchy da \(\gg m^6/K\) coincidencias entre ternas. Las coincidencias racionales exactas cuestan \(O(m^3)\) porque los seis primos forman el denominador reducido, como se ve reduciendo el numerador por cada primo. Sólo quedan las reordenaciones y emparejamientos de esos seis. Se absorben por \(B^3/K\to\infty\). Cada diferencia racional no nula tiene numerador de tamaño \(n^{O(1)}\), divisible por sólo \(O(1)\) de los r. Hay a lo sumo \(t^{12}\) elecciones de las dos ternas. En consecuencia
\[
 \sum_{m>B}m\ll Kt^{12}/B^5\le n^{0.413}=o(n^{0.421}).
\]
Esto vale también eligiendo el máximo por separado en cada r. Concluye (1).

## 2. Transferencia desde los residuos, sin hipótesis de azar

Escribo \(S_x\) para los primos de I que aciertan en x, \(d_x=|S_x|\) y \(X_e\) para las posiciones de acierto de una pareja e en \([1,n]\). Por el resto chino \(|X_e|\asymp K\) uniformemente y \(A=\sum_x\binom{d_x}2\asymp n/(\log n)^2\).

Supongamos en una subsucesión \(W=o(n^{0.947}/(\log n)^2)\) para la banda entera. Llamo buenas las posiciones con \(d_x\ge t+3\). Las demás aportan a A a lo sumo \((t+2)W/2=o(A)\). Sorteo x con peso \(\binom{d_x}2/A\), condicionado a ser buena, y luego un subconjunto S uniforme de tamaño t de \(S_x\). Afirmo
\[
 \Pr(S\in\mathcal B)=1-o(1). \tag{2}
\]

En efecto, si ahora se elige e uniforme de S entre sus parejas, su ley dado x es uniforme entre las parejas de \(S_x\). Se elige y uniforme de \(X_e\). Sin condicionar la bondad de x, este paso desde x usando una pareja uniforme de \(S_x\) conserva la ley inicial, porque cada pareja tiene peso \(|X_e|/A\). Por tanto, tras condicionar, la probabilidad de y mala es aún \(o(1)\), y \(y=x\) cuesta \(O(1/K)\). Por Markov para casi todo (x,S) al menos la mitad de los sorteos de (e,y) dan y buena distinta de x. Hay así \(\gg Kt^2\) pares (e,y) adecuados.

Cada y aporta al menos t primos r ajenos a e. Ninguno pertenece a \(S_x\), pues tres primos de I tienen producto mayor que n. Se escribe \(y-x=jpq\) para \(e=\{p,q\}\) y se usa \(b_r=a_r-x\ne0\pmod r\). Para e y r dados hay a lo sumo una y por el mismo argumento del producto triple. Así \(\sum m\gg Kt^3\), con una sola elección de b por r. Los r de \(S_x\setminus S\) se pueden omitir o asignar arbitrariamente. Esto contradice (1) si S no es excepcional, demostrando (2).

En particular bastaría que, uniformemente en las asignaciones con masa de buenas \(\ge A/2\), una fracción positiva fija de las muestras diese \(U(S)\le n^{0.732}\). El argumento por subsucesiones daría la mejora de exponente indicada. No he probado esa afirmación.

## 3. Cuán excepcional es el test en el espacio de subconjuntos

Sea ahora S uniforme de tamaño t en I, incluso con dos etiquetas específicas prescritas. Vale uniformemente
\[
 \mathbb E U(S)\ll P^2 t^{14}(K/P)^7(\log n)^7
 =n^{0.731+o(1)}. \tag{3}
\]
Esto se refiere al sorteo de etiquetas. No se sortea ninguna clase. Por Markov se obtiene la densidad anunciada.

Para la prueba, numerar S mediante una inyección aleatoria de t índices, poniendo los dos valores prescritos en los dos primeros índices. Hay como máximo \(t^{14}\) listas de aristas de índices a considerar. En cada bosque, si las dos etiquetas prescritas no están unidas, enraizar cada árbol en su índice prescrito si lo tiene y en cualquier otro si no. Para r y b dados, exponer descendientes a partir de las raíces. Con padre p conocido, el hijo q satisface \(q\equiv b/(jp)\pmod r\), a lo sumo \(2K\) opciones en I, por longitud menor que r. Se descartan valores iguales a r. Hay al menos \(s-14-2\) opciones antes de imponer la congruencia, contando sólo las exposiciones relevantes. Esto cuesta \(O(K/s)\) por arista y hay \(O(P^2)\) pares (r,b). Se puede ignorar que r no aparezca en los índices no expuestos.

Si los prescritos u y v están conectados, primero exponer su camino de longitud l. Para cada vector de l índices j con signo, sean A' y C' los productos de los j impares y pares, respectivamente. Iterar la fórmula del hijo da
\[
 uv A'\equiv b C'\pmod r\quad(l\text{ impar}),\qquad
 u A'\equiv v C'\pmod r\quad(l\text{ par}).
\]
En el primer caso hay a lo sumo un b por r. En el segundo, \(uA'-vC'\ne0\) pues u no divide ningún j ni a v. Tiene tamaño polinómico y sólo \(O(1)\) divisores r posibles, con \(O(P)\) valores de b por cada uno. En ambos casos hay en total \(O(P(2K)^l)\) opciones de (r,b,vector). Cada una fija los \(l-1\) valores internos de forma única si existen. Su probabilidad es \(O(s^{1-l})\). Exponiendo hacia fuera las ramas restantes, la contribución es
\[
 O(PK^l s^{1-l}(K/s)^{7-l})\ll P^2(K/s)^7 .
\]
Esto prueba (3) incluso antes del recorte de m. Sin prescripciones se puede promediar el resultado condicionado.

La diferencia entre (2) y (3) se localiza así. Se puede empezar sorteando una pareja con peso \(|X_e|/A\), luego x en ella, condicionando a bondad, y completando S al azar **dentro de** \(S_x\) con la pareja obligatoria. Produce exactamente la ley de (2), por simetría. Completar en I daría (3) para esa misma pareja. El resto chino identifica la ley de la pareja pero no controla la probabilidad de este test al completar entre los aciertos comunes. La mera escasez de subconjuntos no basta, pues las listas de aciertos están soportadas en a lo sumo n posiciones.

## 4. Contraejemplo para el séptimo momento sin recorte de aristas

Una alternativa tentadora sería demostrar (1) usando una cota uniforme de orden \(o(n^{0.733})\) para la suma de F sin recorte, incluso limitándola al b verdadero y a destinos buenos. Es falsa aunque se retiren las posiciones de grados extremos y se usen clases genuinas.

Tómese un primo r de I, \(x=1\) y \(h=\lfloor\sqrt{(n-1)/(4P^2)}\rfloor\). Promediando en \(\lambda\in\mathbb F_r^*\) hay algún valor para el que al menos \((s-1)h/(r-1)\gg n^{0.131}/\log n\) primos p distintos de r cumplen
\[
 i_p=\lambda/p\bmod r\in[1,h].
\]
Elíjanse \(t+3\) de esos primos con residuo 1, y para r el residuo \(1+\lambda^2\). Cada pareja tiene ahora un destino
\[
 y_{pq}=1+i_p i_q p q\in[2,n],\qquad y_{pq}\equiv 1+\lambda^2\pmod r.
\]
Son distintos, pues dos parejas diferentes comunes a 1 y a un destino darían al menos tres divisores primos grandes de su diferencia. Cada subconjunto S de t etiquetas de la raíz da un grafo completo en r y aporta ya \(\gg t^{14}\asymp n^{0.742}\) bosques por los emparejamientos de siete aristas. Ese solo r aporta \(O(t^2)=o(Kt^3)\) a (1), de modo que la potencia séptima amplifica una contribución descartable.

Para asegurar destinos buenos se dan t primos auxiliares distintos a cada destino con su residuo allí, sin reutilizar primos. Hacen falta \(O(t^3)=o(s)\). Ninguno acierta en 1, pues el factor \(i_p i_q\le K<P\). En consecuencia el grado en I de la raíz es al menos \(t+3\) y el de cada destino también.

Se puede incluso completar la banda con grado máximo \(t+O(\log n)\). Para verlo elegir los auxiliares al azar sin reemplazo de los primos libres de I. Para una posición z, ignorar las t plazas destinadas a z si las tiene. Cada plaza restante exige un divisor primo de una diferencia no nula de tamaño menor que n, con a lo sumo dos candidatos. La probabilidad de al menos cinco aciertos extra en algún z es \(O(n(t^3/s)^5)=n^{-0.050+o(1)}\), por unión sobre posiciones y quíntuplas. Fuera de 1 aciertan a lo sumo dos etiquetas iniciales de la raíz. Para las clases aún libres de toda la banda elegir residuos independientes uniformes. En cada z el número añadido tiene media acotada por Mertens y la probabilidad de al menos l aciertos es a lo sumo \(C^l/l!\), expandiendo el momento binomial. Con \(l=\lceil\log n\rceil\) se puede excluir simultáneamente este exceso en todas las posiciones. Si se desea que en 1 no haya etiquetas adicionales, la probabilidad de ninguna está separada de cero por el producto de \(1-1/p\). Así existe una elección con la raíz exacta y la cota global. El azar aquí sólo demuestra existencia de una asignación adversaria.

El ejemplo invalida la estimación puntual sin recorte, no (1) ni una posible estimación promediada en x. La masa de la raíz plantada es despreciable. El caso pendiente es la acumulación en muchos r de contribuciones intermedias, con \(m\le n^{0.097}\), para subconjuntos de aciertos reales. No hay conclusión de pérdida lineal, ni mejora incondicional del exponente, ni resolución del problema original.

## 5. Control reproducible

Desde este directorio, ejecutar `python3 verificar.py` y `python3 verificar.py --self-test`. El primero dio `CONTROL_OK` y código 0. El segundo dio `VIOLATION:` y código 10 al imponer una cota nula al número de bosques de la misma construcción. La ejecución normal mediante packet_gate quedó en `gate0_receipt.json`.

El testigo finito usa \(n=10^{24}\), \(r=758577571\), \(\lambda=14\) y ocho etiquetas elegidas por el programa. Se comprueba la pertenencia a la banda original con potencias enteras. Hay 28 destinos distintos y el cofactor del laplaciano da 1 321 205 760 árboles con aristas ordenadas, contando todos los bosques de siete aristas en ocho vértices. Cinco auxiliares por destino dejan los 29 grados marcados en ocho para esta asignación parcial. Este tamaño ilustra la identidad modular, no la elección asintótica de t. Se contrastan además 550 160 prefijos de caminos y 23 400 grafos pequeños, junto con los márgenes de exponentes en enteros. Son controles finitos, sin comprobación formal de las pruebas.
