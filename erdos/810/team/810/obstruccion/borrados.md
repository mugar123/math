# Ampliaciones booleanas y borrados adaptativos

27 de diciembre de 2026. Extensión del último lema de [amplificacion.md](../orquestador/amplificacion.md) a la pérdida de $o(N^2)$ celdas, bajo una condición rectangular que se puede imponer al empezar una reducción por contradicción en 810.

## Condición rectangular

Sea $A_n$ una matriz binaria de orden $n$. Supongamos que existe $p<1/2$ tal que, para todo $\delta>0$, hay un entero $K(\delta)$ con

$$
 e_A(S,T)\le p|S||T|
 \quad\text{si }|S|\ge\delta n,\ |T|\ge K(\delta)
 \tag{1}
$$

para todo $n$ suficientemente grande en función de $\delta$. Basta pedirlo en esta dirección. La condición es más fuerte que la cota sólo en los rectángulos con ambos lados lineales.

Un hipotético ejemplo inicial de 810 de densidad al menos $d>0$ puede satisfacer (1) a costa de un factor constante en densidad. Después de la reducción bipartita, reténganse independientemente sus aristas con probabilidad $\theta$ fija con $0<\theta<p$. Para cada rectángulo el riesgo de exceder $p|S||T|$ es a lo sumo $\exp(-2(p-\theta)^2|S||T|)$ por Hoeffding, contando los ceros iniciales como variables constantes. La unión sobre $4^n$ rectángulos permite tomar

$$
 K(\delta)=\left\lceil\frac{\log 4+2}{2(p-\theta)^2\delta}\right\rceil .
$$

Se pueden tratar simultáneamente $\delta=1/j$ para $1\le j\le n$ con probabilidad de fallo a lo sumo $n e^{-2n}$ y ajustar $K$ al pasar a otros parámetros. La densidad retenida supera $\theta d/2$ con probabilidad tendiendo a uno y borrar celdas conserva la prohibición original.

## Proposición

Fijemos $k,C$ y una familia $\mathcal F\subseteq 2^{[k]}$. Sobre filas y columnas de $[n]^k$, con $N=n^k$, consideremos el soporte $G$ de las celdas $(u,v)$ tales que

$$
 L(u,v)=\{j:A_n(u_j,v_j)=1\}\in\mathcal F.
$$

Se borra **cualquier** conjunto $D\subseteq G$ de $o(N^2)$ celdas. Si las restantes se dividen en a lo sumo $CN$ emparejamientos sin dos cruces ocupados en $G\setminus D$, hay $o(N^2)$ celdas restantes de patrones $L\ne[k]$.

### Prueba

Si quedaran al menos $\alpha N^2$ celdas de un patrón $L\ne[k]$ para algún $\alpha>0$, fijemos $i\notin L$. Agrupemos esas celdas por emparejamiento y por los valores de $u$ distintos de $u_i$. Hay a lo sumo $CN^2/n$ grupos. Dentro de uno de tamaño $t$ los valores $u_i$ son todos distintos, luego $t\le n$. Al menos $\alpha N^2/2$ celdas están en grupos de tamaño $t\ge\delta n$ para $\delta=\alpha/(2C)$.

Para uno de estos grupos grandes sea $S$ el conjunto de sus $t$ valores de $u_i$. Sea $d_b$ el número de celdas del grupo con $v_i=b$ y sea $d_{\max}$ el mayor de esos valores. Los cruces de dos celdas del grupo conservan todos los bits de $L$ salvo, a lo sumo, el de índice $i$. Si en ambos cruces el bit $i$ es cero, los dos tenían el patrón $L$ y por ello al menos uno fue borrado. Cada cruce se atribuye a una sola pareja dentro del grupo por la propiedad de emparejamiento.

Pongamos $K=K(\delta)$ y escojamos una constante $\xi>0$ con $K\xi<(1/2-p)/2$.

* Si $d_{\max}\ge\xi t$, las parejas con ese valor común de $v_i$ dan al menos $\binom{d_{\max}}2=\Omega_{\xi}(t^2)$ borrados. En efecto, ambos cruces tienen el bit cero porque cada una de las dos diagonales lo tenía.
* Si $d_{\max}<\xi t$, por suma de niveles y por (1) el número de cruces dirigidos cuyo bit $i$ vale uno es a lo sumo

$$
 \sum_{a\in S,b}d_b A_n(a,b)
 =\sum_{\ell=1}^{d_{\max}}e_A(S,\{b:d_b\ge\ell\})
 \le p t^2+tK d_{\max}
 <(p+K\xi)t^2.
$$

En cada nivel de tamaño menor que $K$ se ha usado la cota trivial $tK$. Entre las $\binom t2$ parejas no ordenadas, al menos $\binom t2-(p+K\xi)t^2=\Omega_{p,K,\xi}(t^2)$ requieren un borrado.

Por tanto, el total de borrados contados con multiplicidad entre grupos es $\Omega(nN^2)$, pues $\sum_{\mathrm{grandes}} t^2\ge\delta n\alpha N^2/2$. Un borrado fijo $(u,v)$ puede aparecer en a lo sumo $n$ grupos. En efecto, la celda del emparejamiento con columna $v$ que se usó para ese cruce debe tener la fila igual a $u$ salvo en la coordenada $i$. Hay a lo sumo $n$ posibilidades y cada una indica el emparejamiento y el grupo. El número de borrados distintos es por tanto $\Omega(N^2)$, una contradicción. $\square$

Si $A_n$ conserva densidad positiva y (1), cada patrón fijo tiene $\Omega(N^2)$ apariciones en la potencia completa. En ese caso la proposición sólo permite familias contenidas en $\{[k]\}$. En particular, el intentar corregir por pocas supresiones las coincidencias de coordenadas no salva una ampliación booleana general que deba funcionar también después del adelgazamiento. El argumento no excluye supresiones de proporción positiva ni prueba (1) para todas las matrices originales sin adelgazamiento.
