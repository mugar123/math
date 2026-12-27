# B-215 · Cuánto cuesta comunicar la última elección

Acepto los §§1–5 de [la prueba revisada](prueba.md) con las retiradas expresas del §6 y el [dictamen independiente de Codex](../../reviews/coste_mensaje/informe.md). La propuesta y su corrección se trabajaron con Opus. En el [registro](registro.json) de la producción aparecen 5.6, 5.5 y 5. Se comprobaron las huellas de las entradas y se reprodujeron el [control del orquestador](verificar.py), la [segunda enumeración](../../reviews/coste_mensaje/control.py) y sus falsaciones. El borrador inicial no se usa como prueba.

Se elige una clase **aleatoria uniforme e independiente** por primo en $(n^u,n/L]$ y se congela, con $0<u<1$ fijo y $L=\log n$. Antes se han fijado hasta $2^b$ maneras de elegir una clase para cada primo restante de $(n/L,n]$. Después se escoge la que cubra más huecos distintos del prefijo. A diferencia de [B-212](../prueba_extremo/alcance.md), aquí cada sitio puntúa una sola vez. No hay límite computacional.

Escribiendo $\ell=\log L$, $d=\min(1,\max(u,\log(\max(1,b))/L))$, el máximo esperado sobre todos los libros de ese tamaño es
$$
 \big[d(\ell+\gamma-J(u/d))+o(1)\big]\,n/L ,
$$
con $J$ y la raíz binomial del §1 de la prueba. Para cada libro predeterminado rige la cota superior con alta probabilidad. Para cada presupuesto hay un libro que alcanza asintóticamente la inferior también con alta probabilidad. La probabilidad de fallo puede tomarse uniforme en el libro. No se afirma un suceso común a todos los libros.

Si $b=\lfloor n^{1-a/\ell}\rfloor$ con $a>0$ fijo, la pérdida respecto a conocer todo el prefijo es $(a+o(1))n/\log n$. En $n=31$, con las subfamilias $(5,7)$ y $(11,13)$, los óptimos esperados sin información, con un bit y con las dos clases bajas visibles son respectivamente $144/35$, $24/5$ y $41/7$.

En el #688 se pueden elegir las clases de ambos tramos a la vez. No se ha reducido la cota del exponente. La [extensión del revisor](../../reviews/coste_mensaje/frontera.md) a otros cortes requiere revisión separada.
