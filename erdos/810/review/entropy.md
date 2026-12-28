# Revisión independiente de los argumentos de información en el cubo

28 de diciembre de 2026. Revisión matemática y computacional por un subagente de Codex sin participación en la redacción de las notas.

## Dictamen

**Acepto los tres argumentos en sus versiones identificadas al final.** La [nota del vecino](../team/810/orquestador/entropia_vecino.md) demuestra la cota de probabilidad (2), su consecuencia de entropía, la estimación finita (6a) y la aplicación (7) a tablas propias. La [nota de las listas](../team/810/orquestador/listas_mascara.md) controla la reconstrucción común, incluida la variante en media. La [nota del bosque](../team/810/orquestador/bosque_mascaras.md) permite usar la fila para decodificar y controla también la suma de dos informaciones mutuas. Los controles computacionales concuerdan con la argumentación. No quedan objeciones pendientes.

**Estos resultados son parciales para el 810.** Obligan a pagar información por ciertas reconstrucciones. Falta deducir de la densidad de una tabla la existencia de mensajes que incumplan dichas cotas, o construir una familia densa para todos los órdenes grandes. No se ha hecho una búsqueda de prioridad, una verificación en Lean ni un arbitraje humano.

## Versiones y objeciones resueltas

Revisé el [primer texto del vecino](versions/entropia-vecino-input.md) y el [primer texto de listas](versions/listas-mascara-input.md). Comprobé los cambios de ambos y volví a leer el pasaje del ejemplo numérico tras la última precisión.

1. La estimación finita requiere $h\ge0$. Para $h=-2$ no se conserva ninguna realización, pero la cota escrita sin restricción sería negativa. Se añadió el dominio del parámetro.
2. La conclusión (7) hereda el requisito de $n$ suficientemente grande en función de $\delta,K$. Sin ese requisito, con $n=1$, la única celda ocupada, $\delta=K=1$, $C_0=A$ y $D_0$ constante, la entropía residual es cero. Se corrigió el cuantificador y se explicitaron los alfabetos finitos de los mensajes en ambas notas.
3. En el ejemplo de cuatro desplazamientos, el dominio visible del segundo mensaje cambia con la fila. Si se adjunta ese dominio, el mensaje distingue las cuatro filas de cada color y las tres cantidades afectadas pasan a $\log_2 7$. El programa rellena con ceros las posiciones que se omiten, sin adjuntar los índices. La última versión explicita esta convención y así se obtienen las cifras publicadas en la nota.

## Alcance del enunciado formal

Contrasté la [ficha del 810](https://erdosproblemaday.com/problem/810) y [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean). Se pide una constante $\epsilon>0$ válida para todos los órdenes suficientemente grandes. El grafo es simple, el color de una arista es simétrico y hay a lo sumo $n$ colores. Los cuatro vértices del ciclo son distintos y se permiten cuerdas. La coloración puede repetir colores en aristas adyacentes fuera de esos ciclos.

Para justificar la aplicación a tablas propias, considérese un grafo admisible con al menos $\epsilon n^2$ aristas. Algún corte conserva $m\ge\epsilon n^2/2$ aristas. En el grafo de conflictos sobre esas $m$ aristas, dos son adyacentes si tienen un extremo y el color en común. Hay a lo sumo $\binom n2$ conflictos. En efecto, cada par de extremos no comunes permite un solo centro de tal camino de longitud dos. Dos centros distintos producirían un ciclo de cuatro vértices con repetición de color. En un orden aleatorio de los $m$ vértices, conservar cada vértice anterior a todos sus vecinos produce un conjunto independiente. Por Cauchy, su tamaño esperado es
$$
 \sum_e(1+\deg e)^{-1}
 \ \ge\ \frac{m^2}{m+2|E_{\rm conflictos}|}
 \ \ge\ \frac{\epsilon^2 n^2}{6}.
$$
Se usan $m\le n^2/2$ y $2|E_{\rm conflictos}|\le n^2$. Rellenar ambas partes con vértices aislados da una tabla propia de lado $n$ con a lo sumo $n$ colores, sin perder la condición de ciclos. En sentido inverso, para el orden $N$ basta una tabla de lado $\lfloor N/2\rfloor$ con igual cota de colores y añadir, si procede, un vértice aislado. Esta equivalencia conserva densidad positiva con cambio de constante.

En la tabla, sean $S_i$ el dominio del emparejamiento $p_i$ de color $i$, $y=p_i x$ y $E_{ix}=\{u\in S_i:(x,p_i u)\text{ está ocupada}\}$. Para $x\ne u$ en $S_i$, las columnas son distintas. Las condiciones $u\in E_{ix}$ y $x\in E_{iu}$ juntas producirían el rectángulo prohibido. Por ello $N(y)\cap E_{ix}=\{x\}$. Recíprocamente, con coloración propia, cualquier repetición de color en un rectángulo completo tiene que ocupar una diagonal. El argumento admite que falten ambos cruces.

## Vecino del cubo

Todos los logaritmos siguientes son binarios. La única entrada combinatoria externa aquí es el lema ordinario de eliminación de triángulos. Especifico la normalización porque las medidas de las tres partes pueden tener átomos muy desiguales.

**Cocientes y truncamiento.** Dada una de las palabras $A,B$, conocer la otra equivale a conocer $X$. Para la ley de $A,X,C$ frente a la que conserva $A$ y hace independientes $X,C$ condicionalmente, la divergencia es $I(B;C\mid A)$ y el cociente real es $p_{w,x}(c)/p_w(c)$. Al cambiar $A$ por $B$ el numerador sigue siendo el mismo porque $(v,x)$ determina $(w,x)$. Lo mismo vale para $D$. La primera divergencia de (1) controla la ley de $A,C,D$ frente a su producto condicional. No se ha supuesto que las divergencias estén acotadas para cada palabra.

Para $F=\{P>LQ\}$ se tiene $Q(F)\le 1/L$ y $D(P\Vert Q)\ge P(F)\log L-1$ por la partición $F,F^c$. Para $\{P<Q/L\}$ basta sumar directamente bajo $P$. Se puede elegir $L$ con $5(K+1)/\log L+4/L<\epsilon/2$. El levantamiento de los cinco sucesos a la ley completa no cambia sus masas. Si falla (2), la masa conservada es al menos $\epsilon/2$. Si $f$ es la fracción de palabras con masa condicional conservada de al menos $\epsilon/4$, se tiene $\epsilon/2\le f+(1-f)\epsilon/4$, luego $f\ge\epsilon/4$.

**Borrado ponderado.** Para cada palabra de esa fracción, sea $\nu$ la submedida de las ternas conservadas, sin renormalizar. Cada proyección de $\nu$ está dominada por $L$ veces el producto de las marginales especificadas en la nota. Toda familia de parejas que rompa todos los triángulos cubre las ternas conservadas. Al sumar sobre las tres proyecciones, su coste producto es por tanto al menos $\alpha=\epsilon/(4L)$. Renormalizar $\nu$ tras el recorte cambiaría la constante.

Para masas racionales, descartar átomos de peso cero y usar un denominador común $M$ da tres partes de $M$ réplicas cada una. Se reemplaza cada arista por un bipartito completo entre las réplicas correspondientes. La medida producto de los triángulos es el número de triángulos dividido por $M^3$. El mínimo coste de borrado coincide exactamente con el mínimo número de aristas borradas en el grafo ampliado dividido por $M^2$. Una dirección sale levantando un borrado. Para la otra, elegir independientemente una réplica por vértice y borrar la pareja original cuando se haya borrado la pareja seleccionada da siempre un grafo libre de triángulos. Se requiere una sola selección por vértice, compartida por sus aristas. El coste esperado es el del borrado ampliado dividido por $M^2$. El tamaño total es $3M$, por lo que, por ejemplo, el umbral ordinario $\alpha/36$ implica un coste proyectado de a lo sumo $\alpha/4$, inferior a $\alpha/2$. Se puede aumentar $M$ por múltiplos si la formulación exige orden grande.

Para masas reales en alfabetos finitos, mantener las proyecciones y aproximar las tres medidas por racionales cambia el coste de cualquier borrado en a lo sumo dos veces la suma de las tres distancias en variación total. El cambio en la medida de triángulos es a lo sumo la suma de esas distancias. Primero se usa el umbral $\alpha/2$ y después se hace el error menor que la mitad de la constante de triángulos así obtenida. Hay por tanto una cota positiva independiente de los tamaños de las partes.

**Triángulos nuevos y poda.** De una pareja $c,d$ proyectada se deduce (5) para la palabra $w$ aunque el triángulo con primera coordenada $u$ no se haya conservado. Del testigo de la pareja $u,c$ se obtiene $p_w(c)\le Lp_{w,u}(c)\le L^2q_v(c)$ para $v=w\oplus e_u$. El testigo de $u,d$ puede ser distinto y da el mismo $v$. Esto prueba (6), incluidos los soportes positivos de ambos extremos.

El peso total de aristas del grafo auxiliar es $n$ veces la media de la medida producto de los triángulos. Es al menos $an$ para $a=\epsilon\gamma/4$. Al borrar sucesivamente vértices de grado actual menor que $\rho n$, se cuenta cada arista eliminada una sola vez. Las dos sumas de pesos de vértices valen a lo sumo uno. Por (6), al extremo derecho se le puede cobrar a lo sumo $L^4$ veces su peso por arista. Con $\rho=a/(2(1+L^4))$ queda peso positivo.

Al fijar $c,d$ se conserva el grado de cada vértice del componente elegido. En una arista cualquiera, cortar por su dirección deja dos partes no vacías y quita a cada vértice a lo sumo un vecino. La inducción desde grado mínimo uno da $2^{k-1}$ vértices izquierdos para grado mínimo entero $k\ge1$. Es crucial contar palabras distintas en la parte izquierda. Pueden existir dos copias de una palabra si se mezclan las partes. La masa posterior de $A$ dado ese mismo $c,d$ admite a lo sumo $2^{\eta n}$ palabras que satisfagan (5). Con $k=\lceil\rho n\rceil$, $\eta=\rho/2$ y $n>2/\rho$ hay contradicción.

Para (6a), con $h\ge0$, el grado mínimo $\lfloor h\rfloor+2$ exigiría más de $2^h$ palabras. El proceso de borrado hasta agotar el grafo solo necesita pagar $\lfloor h\rfloor+1$ aristas por vértice, con los mismos factores de peso. Al dividir por $n$ sale exactamente la cota. No se usa la proyección dominada de $c,d$ en esta estimación superior.

**Entropía en la tabla.** Tomando $\epsilon=1/2$ en (2), la esperanza de la información propia condicional es al menos $\eta n/2$. Añadir $X$ al condicionamiento cuesta a lo sumo $\log n$. Para la aplicación (7) la celda se determina por cualquiera de los tres pares de etiquetas, de modo que cada par tiene entropía $\log |\mathcal E|$ y su información mutua está acotada por $\log(1/\delta)$. Tanto $A$ como $B$ son independientes de la terna de etiquetas por separado. Con $C=(Y,C_0)$ y $D=(I,D_0)$, la regla de la cadena da, por ejemplo,
$$
\begin{aligned}
 I(B;C\mid A)&=I(X;Y)+I(X;C_0\mid A,Y),\\
 I(C;D\mid A)&=I(Y;I)+I(Y;D_0\mid A,I)+I(C_0;I,D_0\mid A,Y).
\end{aligned}
$$
Valen así las cinco cotas con $\log(1/\delta)+2K$, incluso si los mensajes comparten aleatoriedad.

Si una fila no se usa, se omite de las realizaciones y se conserva como vértice aislado de masa $1/n$ en el grafo tripartito. Para las demás, $\Pr(X=x)\le1/(\delta n)$. Los cocientes conservan su forma por la independencia indicada y la dominación de las proyecciones pasa a $L/\delta$ frente al producto con la uniforme en las filas. El factor $n$ del peso de aristas permanece intacto. Además $X$ ya está determinado por $Y,I$. Todo ello justifica (7).

**Pruebas de necesidad y fuente.** Para la proposición abstracta, cada una de las cinco hipótesis es necesaria por separado si no se añade ninguna otra. Al omitir $I(C;D\mid A)$ se puede elegir $C$ uniforme en el cubo independiente de $A,X$ y $D=A\oplus C$. Los otros cuatro términos se anulan y $A$ se recupera. Al omitir $I(B;C\mid A)$ basta $C=B$ y $D$ constante, con entropía residual $\log n$. Para $I(A;C\mid B)$ basta $C=A$ y $D$ constante, con residual cero. Intercambiar $C,D$ cubre las otras dos posibilidades.

Por expansión en entropías conjuntas, los dos lados de la identidad final de la nota son
$$
 H(A)+H(B)-H(AB)+H(CD)+H(ABC)+H(ABD)
 -H(AC)-H(BC)-H(AD)-H(BD).
$$
En [Csirmaz, §5, definición 1, afirmación 6 y corolario 7](https://arxiv.org/abs/2612.21228v1), $X$ es el índice del emparejamiento inducido, los dos extremos se incorporan a los mensajes y $A$ tiene $m$ bits. Los cuatro términos entre palabra y mensaje condicionados a la otra palabra son $\log(m/r)$. Dado $A$, los mensajes determinan sus extremos y quedan determinados por ellos, por lo que también $I(C;D\mid A)=\log(m/r)$. La entropía residual es uno y la identidad da $\log m-3\log(m/r)-1$. Como $r=o(m)$ en ese marco, ninguna cota fija $K$ cubre la familia. En una tabla arcoíris general, el segundo perfil depende también de $X$. Reemplazarlo por el dominio entero del color no preserva necesariamente la intersección privada.

## Reconstrucción común y listas

El indicador $J$ selecciona una palabra $T$ que discrepa de $R$ en la fila $X$. Fuera de $E_{IX}$ los errores con $W,V$ coinciden. Al fijar $I,T,J,D$, todas las filas candidatas pertenecen al mismo conjunto de discrepancias $S$. En cualquier subconjunto de $k$ candidatas, cada pareja exige al menos una discrepancia contada en los costes de sus miembros. Por ello $\sum b_x\ge\binom{k}{2}$ en ese subconjunto. Con tope uniforme $s$, el tamaño de la lista es a lo sumo $2s+1$.

Al ordenar por coste, el elemento de lugar $j$ satisface $j-1\le 2b_x$. El rango menos uno tiene la misma entropía que la fila bajo la ley posterior de las candidatas y media a lo sumo $2\bar b$. Por divergencia no negativa frente a una geométrica del mismo promedio, la entropía de cualquier entero no negativo de media $u$ está acotada por
$$
 g(u)=(1+u)\log(1+u)-u\log u\le\log(1+u)+\log e.
$$
Para $u=0$ la variable es constante. La concavidad da tras promediar la cota de la nota, sin comunicar el coste realizado.

Dado $I,X$, la pareja $T,J$ determina $W$, luego $H(T,J\mid I,X)\ge n$ aunque el codificador utilice azar. Como $H(T,J\mid I)\le n+1$, se pierde a lo sumo un bit sobre la fila. Al condicionar las dos entropías de los mensajes a $J$, se retiene el término de $W$ con $J=1$ y el de $V$ con $J=0$, con sus probabilidades. La suma resultante es $H(D\mid I,T,J)$, que domina $I(X;D\mid I,T,J)$. Esto da (1) en ambas variantes. Usar una única predicción independiente de la fila una vez dados $I,D$ es esencial para que $S$ sea común.

## Bosques y predicción con la fila conocida

**Compresión.** Para el eje comprimido $j$, una arista existente conserva sus dos extremos y su coste, ya que $j\in E_j$ si se utiliza esa dirección. Para $x\ne j$ se fijan las otras coordenadas. Las dos fibras de pertenencia de los extremos y el conjunto de bits de $j$ admisibles para el coste forman tres subconjuntos de $\{0,1\}$. El tercero está bien definido porque el coste es independiente del bit $x$. El paso conserva los tamaños de los tres y los vuelve segmentos iniciales. El nuevo tamaño de la intersección es el menor de esos tamaños. Con ello aumenta o se conserva el recuento en cada dirección para cada umbral. La representación de un peso decreciente como suma de indicadores de umbral con coeficientes no negativos cubre también $t^b$.

Tras una pasada, todas las predicciones son cero. Si $U$ era no vacío se obtiene el vértice cero, pues tras cada paso existe algún vértice nulo en todos los ejes ya tratados. Cargando al extremo con un uno en $x$, los costes $b_x=|T\setminus E_x|$ cumplen la misma suma por parejas que en las listas para todo subconjunto de $S\cap T$. Cada vértice recibe a lo sumo $2s+1$ aristas de coste $\le s$ y el cero no recibe ninguna. Para $s=0$ esto descarta un ciclo usando como $U$ su conjunto de vértices antes de la compresión.

Para $m\ge1$ entero, tomar exactamente las direcciones con $b_x<m$ da
$$
 \sum_x(m-b_x)_+\le \max_{k\ge0,\ k\ {\rm entero}}\{km-\tbinom{k}{2}\}
 =\tbinom{m+1}{2}.
$$
El máximo se alcanza en $k=m,m+1$. La identidad de series se comprueba desplazando el índice $m$ por $b_x$ y usando $\sum_{\ell\ge1}\ell t^{\ell-1}=(1-t)^{-2}$. La serie de los máximos es $(1-t)^{-3}$. El factor $(1-t)^2$ deja $(1-t)^{-1}$, como se pide, incluido $t=0$ con la convención de la nota.

**Paso a los pesos.** La copia izquierda de paridad par y la derecha de paridad impar dan un cubo. Las paridades intercambiadas dan el otro. Se ignoran en cada uno las direcciones no usadas y el coste coincide al intercambiar los extremos. Para $i,d$ fijos se aplica el lema a los dos conjuntos de nivel de $m_w(d),n_v(d)$ conjuntamente. La integral de los indicadores de que ambos extremos pasan el umbral es su mínimo. Sumando en $d$ e integrando, cada lado contribuye $2^n$ vértices en total ponderado. Sale el factor $2K$ de (5). Los valores de $r(i,x,d)$ para pares imposibles pueden completarse arbitrariamente.

**Entropías.** Omitido $i$, en un átomo real escribo $h=h_{wx}(d)$, $m=m_w(d)$, $q=n_v(d)$ y $a=a(w,x,d)$. Los cuatro valores son positivos sobre la ley real si $0<t<1$ en el caso de media. Además $h=\Pr(D=d\mid V=v,X=x)$ por la biyección entre las dos palabras dado $x$. Con $mq\le\min(m,q)$ y la ley $2^{-n}p_x h$, Jensen da
$$
 \mathbb E\log\frac{a m q}{p_Xh}
 =\mathbb E\log a-H(D\mid W)-H(D\mid V)+H(X)+H(D\mid W,X)
 \le 1+\log K.
$$
Esta es exactamente (3) con penalización $\log K-\mathbb E\log a$. Al sustituir $mq$ por el mínimo, la misma cuenta da
$$
 \mathbb E\max\{\log(h/m),\log(h/q)\}
 \ge H(X)-1-\log K+\mathbb E\log a .
$$
Para la otra mitad de la suma se necesita una cota inferior incluso cuando un cociente sea muy pequeño. En efecto
$$
 \mathbb E\frac{\max(m,q)}{h}
 =2^{-n}\sum_{w,x}p_x\sum_{d:\,h>0}\max(m_w(d),n_{w\oplus e_x}(d))
 \le 2.
$$
Por Jensen aplicado a $-\log$, la esperanza del menor logaritmo es al menos $-1$. Sumar produce (4) porque la suma de las dos esperanzas de logaritmos es exactamente la suma de informaciones mutuas. No hay paso que presuponga un codificador determinista.

Con error uniforme $a=1$ sobre la ley real y $K=2s+1$. Con media global acotada por $s>0$ se debe usar el mismo parámetro $t$ para las etiquetas antes de promediar. Entonces $\mathbb E\log a\ge s\log t$. Tomar $t=s/(1+s)$ da $g(s)$ y el caso de media cero cae en el de tope cero.

**Límite de las aplicaciones.** Para una celda uniforme entre al menos $\delta n^2$ posiciones propias y a lo sumo $Cn$ colores se tiene $H(X,I)\ge\log(\delta n^2)$ y $H(I)\le\log(Cn)$. Las penalizaciones de ambas notas son a lo sumo $\log(s+1)+O(1)$. Así las cotas divergen si $s=o(n)$. El mensaje literal fuera de $E_{IX}$ se calcula con $I,X,W$ y también con $I,X,V$. Cada entropía de ese mensaje dada la etiqueta y una palabra es a lo sumo $H(X\mid I)$. De hecho ambas coinciden para esa codificación, porque la palabra utilizada es uniforme en los dos casos y el bit cambiado se oculta. La dependencia logarítmica es compatible con el problema. Si se permite un segundo mensaje dependiente de la palabra, fijar solo $i,x,d$ ya no fija la predicción. El lema de compresión no se puede invocar así para dos mensajes.

## Comprobaciones y reproducción

Usé CPython 3.12.14. Ejecuté los programas originales del [vecino](../team/810/orquestador/verifica_entropia_vecino.py) y del [bosque](../team/810/orquestador/verifica_bosque.py) con las aserciones habilitadas. Sus salidas coinciden byte a byte con las archivadas. La siguiente secuencia en Bash permite repetir el cotejo desde la raíz del proyecto.

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1
for name in verifica_entropia_vecino verifica_bosque
do
    python3 -B "team/810/orquestador/$name.py" | cmp - "team/810/orquestador/$name.out"
done
python3 -B review/entropy-check.py | cmp - outputs/entropy-review.txt
```

El primer programa usa 40 leyes aleatorias con varios umbrales, 800 combinaciones en total, además de las cuatro leyes de tablas. En las comparaciones de cocientes y pesos emplea enteros y fracciones. Los decimales y la comprobación de la identidad original usan logaritmos en coma flotante. En la tabla completa de orden cinco se está probando la distribución abstracta. Ese ejemplo no cumple la condición arcoíris. El segundo programa recorre 131 072 casos en dimensión tres y 750 muestras en dimensiones cuatro a ocho. Comprueba los recuentos totales por umbral y tres valores de $t$. No trata la parte informativa.

En la [tabla de orden siete](../notes/operator.md), $i=y-2x$, $z=y-x$ y por tanto $x=z-i$, $y=2z-i$. Para $z\in\{0,1,2,4\}$ y color cero, las cuatro máscaras privadas en el orden indicado son $\{0,1,2,4\},\{1,4\},\{1,2\},\{2,4\}$. Los demás colores equivalen a traslaciones. Con el dominio completo, sus intersecciones con $N(y)$ tienen tamaños $1,3,3,3$, dando media $5/2$. En la versión privada solo se oculta en común el bit de $x$. Fijando el color y recorriendo las $128$ palabras, las clases de filas que producen el mismo mensaje rellenado tienen tamaños $1,2,3,4$ con multiplicidades totales $288,48,32,8$. Así
$$
 H(D_0\mid I,A)
 =2-\frac{48\cdot2+32\cdot3\log 3+8\cdot4\cdot2}{512}
 =\frac{27-3\log 3}{16}.
$$
Esta cantidad se añade a $\log(7/4)$ en los términos primero, tercero y quinto de (1). Dan $\log 7-(5+3\log 3)/16$, aproximadamente $2.197674$. En particular, el ensayo con cuatro desplazamientos no proporciona una sucesión asintótica.

El [verificador independiente](entropy-check.py) no importa los programas originales. Usa solo la biblioteca estándar, semilla 81027 y aritmética exacta. La [salida](../outputs/entropy-review.txt) se reprodujo asimismo con `PYTHONHASHSEED=90`.

- Para una ley de masa entera $N$, si $P(S)=\prod_s n_s^{n_s}$ para las multiplicidades de una proyección $S$, entonces $2^{N H(U\mid S)}=P(S)/P(S,U)$. Esto comprueba sin redondeo las identidades, los cinco ejemplos de necesidad y tres distribuciones cíclicas. Para la penalización geométrica con $B$ errores sumados con multiplicidad se usa $2^{N g(B/N)}=(N+B)^{N+B}/(N^N B^B)$.
- Para los 256 soportes sobre tres partes binarias se compararon el coste mínimo ponderado con masas $1/3,2/3$ en distintos órdenes y el borrado mínimo irrestricto en la expansión de nueve vértices. Se fija cada posible conjunto conservado entre las dos primeras partes y se minimiza para cada vértice de la tercera por separado. En 90 soportes surgen triángulos adicionales.
- En 289 ensayos, incluidas direcciones de masa cero, distribuciones no uniformes y valores $2^h\in\{3,7\}$, se verificaron las proyecciones y (6a) con recuentos por niveles del peso izquierdo en vez de ejecutar la poda original. Se encontraron 1108 triángulos adicionales contando las repeticiones entre ensayos. En uno de ellos la medida era positiva y la cota estrictamente menor que uno.
- En dimensión cuatro, los $2^6$ torneos con $2^6$ predicciones relevantes cada uno se verificaron por componentes conexas para el coste cero. Completar una orientación parcial solo puede añadir aristas de coste cero, conservando las predicciones. Se comprobaron también 90 familias en dimensiones cuatro a nueve con subconjuntos de direcciones, 18 337 comparaciones de compresión por dirección y umbral, y las sumas de $(m-b)_+$ para $1\le m\le n$ en cada familia.
- Se usaron 16 canales con predicciones comunes o dependientes de la fila, uno o dos valores de la etiqueta, aleatoriedad privada y variantes con y sin errores. Se verificaron (3), (4), los pesos de (5), la cota del cociente máximo y, cuando procedía, las listas y el paso por $T,J$. De las 32 cotas inferiores de (4) para tope y media, 21 eran estrictamente positivas.

Son comprobaciones finitas. Las conclusiones uniformes en los alfabetos y en la dimensión descansan en los argumentos matemáticos.

## Versiones examinadas

Huellas SHA-256 desde la raíz del proyecto. Las fuentes externas se identifican por las copias consultadas localmente y por los enlaces anteriores.

```text
406dec920204ccc89dd0427867dcebfc35273025790d2e7eb02e2bb5413a3a2a  review/versions/entropia-vecino-input.md
1db22a23d63bf21a9518280540672b9effbda02f2883af5b1975b6890c7e0746  review/versions/listas-mascara-input.md
02ccc7629a59356e312e6ed8239cee4a92ffd9ce0863fc6bd352fec97aa06f8f  team/810/orquestador/entropia_vecino.md
646a5464291af30652f0d64dceb9892f948bec95aba46db824ec77e47da8862d  team/810/orquestador/listas_mascara.md
658ec09c08568e0d07bdeaeed4867f4fffbbfc2e9855bf80ce10077d210a204d  team/810/orquestador/bosque_mascaras.md
5f8041acd3505f72c623a9f4d327c977e58ffee9523fe32eb133736ca4dfdbca  team/810/orquestador/verifica_entropia_vecino.py
908f93cc1c52969046e019c199ea09e601eb4d673ccbd5968f89424aae7ea16e  team/810/orquestador/verifica_entropia_vecino.out
91aca42749a1be739f213bbbe1e06fe27facb3572ba6ace98698131e1e10379b  team/810/orquestador/verifica_bosque.py
8ab4da99852a27d6211267ad729607565f353835b46eecc3743906e934f186f2  team/810/orquestador/verifica_bosque.out
42c6784760e3dcff2eaf781d4a7d4443781bc6aa0f01b9705706a7d236520ca3  sources/810.html
f0803034df52bc8747584f4182abcda02ab71a280a862cfb99c97ed8f70d9aa5  sources/2612.21228.txt
68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
f8b68c659a790355c526f2a660281ccecfbb3900e138baf0e869a14a72dda86e  notes/operator.md
e88f1a6fbf1e590233a9ad0a6dc8dcecb0a8201b7d39458b6c1eb27de85e140d  review/entropy-check.py
bde950baea645f31eac9681c82365d55fc314fa42b5ed446391591dad3b104bd  outputs/entropy-review.txt
```
