# B-377 · Reconstrucción de clases por dos proyecciones y límite de las medias

Codex, producción en curso sobre la base 7544d8ae1dba75a019936b1a55fa75cf6eecad40, versiones 171/16/362. Las dos afirmaciones son de autor y están pendientes de revisión. No he obtenido el salto incondicional.

## La información que falta

En $[1,M]$ tomo $M^{0.582}<p\le M^{0.5821}$ y $K_p=\lfloor M/p\rfloor$. Si $\delta=|U|/M$, $u_p$ es la mayor densidad relativa sobre una clase de $p$ y $A=\sum_p u_p/p$, entonces
\[
  0\le A\log(1/\delta)-\sum_p(u_p/p)\log^+(u_p/\delta)\le e^{-1}\sum_p1/p.
\]
Basta que $A\to0$ uniformemente cuando $\delta\to0$. Esto equivale a integrabilidad uniforme de los grados de todas las elecciones. Se necesita distinguir los grados de una ley artificial con masa concentrada.

## Dos proyecciones que recuperan una clase

Escribo $B_k(t)=k^{-1}\sum_{j=0}^{k-1}e^{2\pi ijt}$. Elijo longitudes $R_p,L_p$ de suma $\le K_p$ con $pR_p,pL_p$ próximos a $\alpha M(1-1/\log M),(1-\alpha)M(1-1/\log M)$ respectivamente, con error $\le p M^{o(1)}$, donde $\alpha/(1-\alpha)=\sqrt2$. Pido probabilidades $\mu_p$ sobre el mismo $U$ que satisfagan

\[
 \left|\sum_{p\in S}\widehat\mu_p(t)\right|\le
  \sum_{p\in S}|B_{R_p}(pt) B_{L_p}(pt)|.
\]

Las clases verdaderas lo permiten tomando dos índices uniformes independientes y sumándolos desde el inicio de cada clase. Para el recíproco bastan todas las partes de tamaño $r\le M^{0.336-\epsilon}$, incluso con $r$ creciente. En $t=h/(pR_p)$ con $R_p\nmid h$ el sumando derecho de $p$ es cero. Se aísla $\widehat\mu_p(t)$ reemplazando una etiqueta de un grupo auxiliar elegido según $t$. Fuera de las frecuencias pequeñas hay muchos primos $q\asymp M^{0.582}$ con $\|qt\|\gg 1/\log^4 M$. En las pequeñas, la elección de las longitudes controla el error por $O(M^{-0.4179+o(1)}/|h|)$ en los representantes centrados. La suma de los cuadrados de $\widehat\mu_p$ es $o(1)$ en esas raíces, y lo mismo para $L_p$.

Por Parseval en los dos módulos compuestos, tras fijar un mismo buen resto módulo $p$, ambos índices reducidos módulo $R_p,L_p$ son casi uniformes en variación total. Cada sitio es una arista del grafo bipartito de residuos de esos dos índices. Si una componente tiene $i,j$ vértices a cada lado, su discrepancia es $|i/R_p-j/L_p|$. La suma de discrepancias es $o(1)$. La razón irracional excluye salvo $o(K_p)$ las componentes de tamaño fijo. El grafo necesita $R_p+L_p-o(K_p)$ aristas. Al rellenar $o(M)$ sitios en total se recuperan **todas** las clases completas.

## Primer fallo y trabajo entre pares

La mayoración en todos los intervalos de $\ge M^{0.46}$ primos en su orden natural y los de $\ge M^{0.338}$ en otro orden previamente mezclado admite la misma ley en todas las etiquetas, soportada en un conjunto con $\delta,\max_p u_p\to0$. Se corrigen aleatoriamente por etapas los coeficientes de Fourier sobre pocos arcos excepcionales. El ensayo no controlaría la elección de la parte auxiliar dependiente de la frecuencia.

He pedido a lectura_terceros373 la cuenta de los pares con $(x-y)/p$ en una ventana breve de índices. Con desviacion_negativa comparo los denominadores $pR_p$ con los primos altos y la pérdida al aproximar los caracteres. En relaciones_enteras interesa si se pueden separar términos mediante un grupo auxiliar elegido en cada raíz. El siguiente paso que propongo es estimar la energía de las aristas con sus dos índices reducidos cuando el conjunto de terceros segmentos está fijado de antemano y luego cuando se deja depender de la frecuencia.

## Una prueba con dos frecuencias y un número lineal de controles

**11:01 UTC.** Resultado de autor, a partir de la discusión con relaciones_enteras de cómo agrupar primos en una misma malla. El mínimo que sigue difiere de $f(M)$ en $O(M^{-1/20})$. No se conoce su positividad uniforme.

Sean $\eta=M^{-1/20}$, $w(x)=\sin(\pi x/M)$ y $a_j(p)=(\eta+jp/M)^{-1}$ para $0\le j\le K_p$. Para una probabilidad $\mu_p$ sobre el mismo $U$, pongo $g_p^\sigma(x)=\mu_p(x)-\mu_p(x-\sigma p)$ en los enteros, $\sigma=\pm1$. En $t=k/(4M)$ exijo

\[
 \left|\sum_p \frac{D_p^\sigma(t)}{p}\widehat{(w g_p^\sigma)}(t)\right|
 \le 2\pi\sum_p\frac{|D_p^\sigma(t)|}{p K_p^2},
 \qquad D_p^\sigma(t)=\sum_{j=0}^{K_p} a_j(p)e(\sigma jpt),
 \quad e(s)=e^{2\pi i s}.
\]

Son $8M$ controles. Multiplicar por $w$ combina los dos nodos $t\pm1/(2M)$. La uniforme sobre una clase completa los cumple porque $g_p^\sigma$ tiene solo dos masas opuestas de módulo a lo sumo $1/K_p$, a distancia a lo sumo $p$ de un extremo.

Sea $A=[2\eta M,(1-2\eta)M]\cap([1,M]\setminus U)$ y
$\psi_p^\sigma(x)=\sum_j a_j(p)1_A(x+\sigma jp)$. Parseval sin solapamiento da
\[
 \left|\sum_p p^{-1}\sum_x w(x)g_p^\sigma(x)\psi_p^\sigma(x)\right|
 \ll \sqrt M \sum_p\frac{1}{p K_p^2}\sqrt{\sum_j a_j(p)^2}
 \ll M^{-0.12685}\eta^{-1/2}.
\]
Se usó $\sum_j a_j^2\ll K_p/\eta$ por integración.

Abriendo la diferencia de $\mu_p$ con signo cambiado, solo contribuyen pares $x\in U$, $y=x+\sigma jp\in A$, $1\le j\le K_p$. Su coeficiente, sin $\mu_p(x)/p$, es
$w(x+\sigma p)a_{j-1}(p)-w(x)a_j(p)$. Para $\sigma=1$ es el incremento en $p/M$ de $\sin(\pi z)/(\eta+y/M-z)$ desde $z=x/M$. La derivada es al menos $\sin(\pi(\eta+y/M))/(\eta+y/M-z)^2\gg\eta$ por la tangente de la función cóncava seno. Para $\sigma=-1$ se refleja $z\mapsto1-z$. El coeficiente es siempre $\gg\eta p/M$.

Sumando las dos orientaciones, cada $x$ encuentra todos los huecos de su clase salvo a lo sumo $4\eta M/p+O(1)$ de los bordes. Se concluye
\[
 \sum_p(1-u_p)/p\ll \eta+M^{-0.12685}\eta^{-3/2}\ll M^{-1/20}.
\]
Rellenar las mejores clases cuesta $O(M^{19/20})$ sitios. Vale también la versión sin maximizar, con la media según $\mu_p$ de la proporción de huecos de la clase de $x$.

El signo de $D_p^\sigma$ arriba corresponde a la transformada con fase positiva. En el emparejamiento con $\widehat{1_A}$ se conjuga esta última. El desplazamiento $x+\sigma jp$ queda así con signo positivo en $D_p^\sigma$.

## Versión entregada de B-377

**11:09 UTC.** En el §8.3 mejoré el control anterior sin aumentar el número de pruebas. Tomo
\[
  \eta=M^{-0.1679}\sqrt{\log M},\qquad a_j(p)=\frac{1}{\eta+jp/M}-\frac12.
\]
El último término mejora la derivada a una constante absoluta positiva. Por sumación por partes $|D_p^\sigma(t)|$ está mayorado por $C/\eta$ veces la suma de los núcleos de Fejér $F_H(pt)$ en potencias de dos $H\le K_p$. Sus frecuencias no constantes son disjuntas entre primos, de modo que la media cuadrática del lado derecho de las pruebas está acotada por $C\log M/(\eta K_{\min}^2)$. Resulta
\[
 \sum_p(1-u_p)/p\ll \eta+M^{-0.3358}\log M/\eta\ll M^{-0.1679}\sqrt{\log M}.
\]
En §8.4 se incorporan la cuenta de pares de lectura_terceros373, el recorte de desviacion_negativa y la comparación con la proyección espacial de relaciones_enteras. En §9 ofrezco la alternativa de un solo nodo común por prueba con $O(M^{1.0821}\log^2 M)$ controles.

El paquete de autor de la copia 37ccb9431ec780075d6c22312473ca510f6db765 está en research/packets/entropia_maximo. SHA-256 del informe d3c67b1fa4093e265337a961441b668f836fd4a446b60cf26b0ce442cf6b487d y del verificador 155c253163f262e2b355d85d760ada3c60820b55eb5c9c16e8860cb0a0bc935c. Las dos versiones del control y el control público pasaron. Falta la revisión independiente de la versión exacta.

No he cerrado el margen estricto. En un conjunto de grado alto reaparece el término diagonal de (30) capaz de cancelar los términos útiles. Mi próximo ensayo propuesto es contar los retornos a ese conjunto con $K_p/4\le j\le K_p/2$ tras suprimir el sitio de mayor grado de cada clase.

## Lectura independiente de B-375

Lote 300, lector Codex `lectura_desviacion375`, reservado desde c4d57b5745760325757ca9f0af091ba96284d74b en la copia 9743f477d5ac583f7d3561794b9bb4cc8656cf94, versiones 174/16/365. La pregunta es si (3)–(5) se conservan frente a elecciones arbitrarias en todas las franjas y qué se deduce de (14)–(15) para la cola inferior. Intentaré refutar los pasos de interpolación bajo perturbaciones, la elección de las direcciones con cambio de variables y la suma sobre módulos compuestos. El dictamen distinguirá estimaciones de grados y cotas para sitios ocupados. Contrastaré además las correcciones del área de las otras hojas aparte del dictamen.
