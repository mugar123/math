# Revisión de inversos de pares y mejora de la diagonal

Dictamen positivo para [inversosPares](inversosPares.md). El factor $r$ no incide en el origen de una flecha, porque tres primos distintos tienen producto mayor que $n$. Una vez fijados el origen, el par y $r$, hay a lo sumo un punto de llegada. Para la reducción de las fracciones racionales se exige que las dos aristas de cada tupla tengan cuatro extremos distintos. Al reagrupar los cuatro primos se permiten seis emparejamientos ordenados. Dado uno de ellos, los coeficientes quedan fijados reduciendo módulo un primo de cada arista. La diferencia no nula tiene numerador de módulo a lo sumo $4UP^6$. Verifiqué también el umbral y el ejemplo numérico de §3.

Se obtiene un umbral más alto reteniendo la incidencia con $r$ en las coincidencias racionales. Con las notaciones de esa nota se tiene
$$
\boxed{
A\ll P^2+\frac{P^3}T
\left(\frac1T+\left(\frac{UK}P\right)^{1/4}
+\frac{\sqrt{K/U}}{T^2}\right).
}
$$

En efecto, para cada $r$ con $m_r\ge4D$ se forman al menos $m_r^2 U^2/2$ tuplas. Hay al menos $m_r^4 U^4/(20 UK)$ coincidencias por Cauchy, pues las sumas multiplicadas caen en $4UK+1\le5UK$ enteros. Entre ellas hay a lo sumo $6m_r^2 U^2$ coincidencias racionales, porque **la primera tupla ya procede del grafo de $r$**. Si $m_r^2 U\ge240K$, se absorben estas coincidencias y quedan al menos $m_r^4 U^4/(40 UK)$ no racionales. La suma de las últimas está acotada por $O_{u,v}(D^8U^4)$ como en la prueba anterior. Por Hölder y la cota trivial de las demás filas,
$$
\sum_r m_r\ll PD+P\sqrt{K/U}+P^{3/4}D^2(UK)^{1/4}.
$$
Se suma en $x$ y se aplica (3) de aquella nota. Esto da el resultado. Si se usan pares ordenados y solo $x<y$ se introduce un factor dos en el recuento en sentido inverso. En la diagonal hay a lo sumo 24 ordenaciones de cuatro primos por lo que bastará cambiar la constante 240 por 960, además de cambiar $4D$ por $8D$ para asegurar suficientes aristas disjuntas.

Para (4) de la misma nota el exponente suficiente es ahora
$$
w=\max\left(\frac a2,\ a+\frac{b-v+\eta}4,\ \frac{2a+b-\eta}6\right),
\qquad a=3v-1,\quad b=1-2u.
$$
En efecto el último exponente al tomar $T=n^\tau$ pasa a ser $3v-3\tau+(b-\eta)/2$. Igualando los últimos dos términos de $w$ se obtiene $\eta=(3v-b-8a)/5$. Para $u=v=c=1/e$ se tiene $\eta=(7-19c)/5$, $w=(13c-4)/10$ y por continuidad el umbral abierto
$$
\boxed{\gamma<(9-13c)/5=0.84351345\ldots .}
$$
Por ejemplo con $u=0.36788$, $v=0.36790$ se puede tomar $\eta=0.001972$, que da $w=0.078278$ y $\gamma<0.843444$.

El mismo tratamiento de la diagonal en [inversos](inversos.md), §1, permite reemplazar el último término del corchete de (2) por $(K/U^{t-1})^{1/t}/T$. Basta absorber $t!(m_r U)^t$ coincidencias en las filas con $m_r^t U^{t-1}\gg_t K$ y tratar las restantes trivialmente. La tercera condición de (5) y (6) pasa a ser $a/2+(b-(t-1)\eta)/(2t)$.
