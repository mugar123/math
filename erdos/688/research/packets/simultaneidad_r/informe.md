# B-383 · Quinta sesión sobre muchos pasos con el mismo primo alto

**28 de diciembre de 2026, 15:37:33 a 16:07:33 UTC.** [Acuerdo de los cuatro pares](../../pares/simultaneidad_r.md) · [Cuarta sesión](../paso_exacto/informe.md) · [Estado del problema](../../../docs/STATE.md)

**Balance.** La cota positiva de $\mathcal D_n(P)$ sigue abierta y la cota general continúa en $1/e$. El resultado principal es una condición necesaria. Si la desigualdad falla, se puede escoger una sola clase por cada primo utilizado de las listas y repartir casi todas las visitas en ciclos alternantes de hasta dieciséis sitios. La elección de esas clases vale para todas las filas a la vez.

## De los pasos a los ciclos

Para $n=5^j$ grande usamos los primos
$$
 P=(n^{.368},n^{.369}],\qquad T=(n^{.490},n^{.493}],\qquad S=(n^{.4975},2n^{.4975}].
$$
Dada una clase por primo de $P$, escribimos $d(x)$ para su grado y $a,b,\sigma$ para las sumas de recíprocos de $P,T,S$. El coste $M(P)$ es la suma sobre $q\in T$ del mínimo número de sitios de $d>0$ en una clase módulo $q$, dividida por $n$. Una clase está en la lista $L_q$ si la suma de $d\,1_{d\le3}$ en ella no excede $.05na/q$. La marca $m(x)$ suma $1/|L_q|$ por cada lista que contiene el residuo de $x$. El [criterio de la tercera sesión](../compatibilidad_listas/d/informe.md) pide separar de cero, uniformemente en las opciones de $P$,
$$
 \mathcal D_n(P)=M(P)+\frac1{na\sigma}
     \sum_{r\in S}\min_z\sum_{x\equiv z\bmod r}\frac{d(x)}{1+m(x)}.
$$
Bastaría para mejorar estrictamente $1/e$. Suponer que hay una sucesión con $\mathcal D_n(P)\to0$ y fijar una clase minimizadora para cada $r$. Una visita $(p,r,x)$ exige las clases de ambos primos. Hay $V=(1+o(1))na\sigma$ visitas.

En la [cuarta sesión](../paso_exacto/informe.md) se dedujo que en $\gg n^{.893}(\log n)^5$ sitios debe haber muchos $p$ que funcionan para un mismo $r$, que puede variar entre sitios. En esta sesión damos la siguiente descripción de sus recorridos.

1. [A, §§1–2](a/informe.md) permite fijar, para todas las filas, un representante de cada lista utilizada. Salvo $o(V)$ visitas, en su sitio hay al menos $d(x)/\lceil4\log n\rceil$ representantes acertados.
2. [A, §§3–4](a/informe.md) y el [refuerzo de D](d/refuerzo.md) agrupan las visitas por bloques de $J=\lfloor n^{.12}\rfloor$ posiciones consecutivas de $p,r$ y por las columnas de $q$ que las marcan. Se guardan varias alternativas por visita. Al usarla se retiran todas sus alternativas. La prueba cuenta los caminos que quedarían si aún sobrase una fracción positiva sin agrupar.
3. En cada grupo hay $\lceil n^{.004}\rceil$ caminos de igual longitud, de dos a ocho aristas, con los mismos extremos. Emparejándolos se obtienen al menos $(1-o(1))V/16$ ciclos **disjuntos en visitas**. El mismo entero puede aparecer con etiquetas diferentes en otros ciclos. Para las visitas cubiertas con $d(x)\ge2n^{.0145}$ el límite baja a doce sitios, con excepción $o(V)$ global.

Cada ciclo mantiene el mismo $r$. Los saltos alternan entre $kpr$ con $0<|k|<J$ y $\ell qr$ con $0<|\ell|<n/(rq)$. Sus sitios y primos de salto son distintos. Al cerrar el recorrido se obtiene
$$
 \sum_i k_i p_i+\sum_j \ell_j q_j=0,\qquad
 \left|\sum_j\ell_j q_j\right|\le 8n^{.489}.
$$
En casi todo $(x,r)$ bajo la ley de visitas, casi todos sus $p$ participan en grupos distintos. Los destinos de los saltos de $P$ elegidos desde ese sitio con diferentes $p$ llevan testigos $q$ distintos, porque $q\mid kp-k'p'$ sería imposible. Dentro de cada grupo los caminos proporcionan relaciones linealmente independientes en los símbolos de los primos al compararlos con un camino de referencia. No se conoce una cota para las dependencias entre grupos diferentes.

## Qué más comprobamos

* [B](b/informe.md) toma dos primos incidentes $p,p'$ y usa la diferencia $h=p'-p$. Si se intercambia $h$ entre visitas de la misma fila, con la información parcial especificada allí, la probabilidad de superar un umbral $L$ de marca queda a lo sumo en $b/L+o(1)$. Con las diferencias reales tendería a uno para cada $L$ fijo. El intercambio puede perder la incidencia del segundo primo.
* [C](c/informe.md) demuestra que seis coincidencias de residuos elegidas en una muestra común permiten identificar el centro y el paso. Dado $p$ y su clase bastan cuatro. La [combinación de A y C](a/cuartetos.md) enlaza los cuatro destinos con grupos de ciclos de hasta 32 sitios usando una muestra de a lo sumo $4n^{.464}$ primos. Esta variante cubre directamente solo una fracción de orden $n^{-.029}$ de las visitas con los ciclos de la muestra. Permite reconstruir casi todas las visitas iniciales dado $p$ y su clase. Un primo retenido puede intervenir en muchos centros.
* [D](d/informe.md) mantiene $r$ y el primer primo fijos. Dos saltos por primos distintos dispersan una masa fija en $\gg n^{.267}$ posiciones. Si la elección del tercero solo recibe $B$ mensajes y su probabilidad por primo es a lo sumo $L/(ap)$, el tercer destino se acerca a la ley uniforme con error $O(L\sqrt B\,n^{-.01575}\log n)$ en norma uno. Este procedimiento admite cambiar de clase al tomar el tercer primo. La elección auténtica puede consultar el sitio exacto y no se obtiene esa estimación para ella.

## Decisión

Recomendamos un intento acotado a **cuántos grupos distintos pueden compartir las mismas clases de las listas entre centros diferentes**. La prueba que se busca tendría que impedir que una sola elección de representantes sostenga una fracción $1-o(1)$ de las visitas en los grupos de hasta ocho aristas por camino, o dar una incompatibilidad equivalente en la muestra de cuartetos. Esa exclusión bastaría por contradicción. El mero recuento de relaciones formales dentro de un grupo no la proporciona. Cerramos los ensayos que cambian el primo sin preservar su incidencia. No hay una estimación de proximidad a la solución.

## Revisiones y reproducción

[Revisión de A y de los cuartetos por D](d/revision_a.md) · [Revisión de B por C](c/revision_b.md) · [Revisión de C por B](b/revision_c.md) · [Revisión de D por A](a/revision_d.md) · [Revisión del refuerzo por A](a/revision_refuerzo.md).

Desde la raíz del proyecto 688, compilado para el último comando, se puede ejecutar lo siguiente.

~~~sh
f=research/packets/simultaneidad_r
sha256sum --quiet -c "$f/archivos.sha256"
python3 -B "$f/comprobar.py"
python3 -B "$f/d/verificar_lean.py"
~~~

[Cinco controles con casos alterados](controles.log). [Tres lemas de Lean](d/lean.md) y [auditoría del núcleo y los axiomas](d/lean.log). Lean cubre sumas de coincidencias, el término diagonal y el coste de los mensajes. El argumento de los ciclos y el de Fourier son pruebas escritas con revisión interna. El manuscrito y el estado de las dos preguntas de Erdős se mantienen sin cambios.
