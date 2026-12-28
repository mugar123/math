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
