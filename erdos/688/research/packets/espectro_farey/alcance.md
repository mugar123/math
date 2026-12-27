# B-259 · Qué se puede saber del primo que pasa por un cruce

27 de diciembre de 2026 UTC. Tras el [dictamen independiente de Codex](../../reviews/lectura_farey/informe.md) se admiten las fórmulas (1)–(4) del [informe de autor](informe.md) con la corrección del §5 que figura aquí. No se incorpora el anexo A del revisor. Se han contrastado los [controles del autor](verificar.py) y del [revisor](../../reviews/lectura_farey/control.py), incluidos sus casos negativos en Python normal y con optimización. Es una prueba escrita.

Fijamos $1/3<u<v<1/2$ y una clase por primo $n^u<p\le n^v$. En $I=\{1,\ldots,n\}$ escribimos $D$ para el número de aciertos, $s=\sum 1/p$, $H=\{D\ge2\}$, $w=\mathbb E(D-1)_+$ y $\rho=n^{2v-1}+n^{-u}$. A cada primo se le asigna una partición de $I$ en $k_p$ intervalos consecutivos, con $\lambda=\max_p k_pp^2/n$. Tanto las particiones como un subconjunto cualquiera $F\subseteq I$ pueden depender de todas las clases.

Consideremos un sitio de $H$ tomado con probabilidad proporcional a $D(x)^2$. En un experimento elegimos al azar uno de los primos que aciertan en él. En otro, sorteamos el primo de forma independiente con probabilidades $1/(ps)$. En ambos se revela el primo, el intervalo de su partición que contiene al sitio y si el sitio pertenece a $F$. Si $w,\lambda\to0$, la distancia en variación total entre esas dos observaciones tiende a cero. La marca es la misma para todos los primos. No se revela el sitio exacto.

**Corrección en la normalización.** La masa, antes de dividir para obtener una probabilidad, es
$$
 Z=\mathbb E 1_H D^2=s^2+w+\mathbb E 1_H+O(\rho).
$$
En cada sitio $1_HD^2=D(D-1)+(D-1)_++1_H$. El segundo momento factorial vale $s^2+O(\rho)$ por el recuento en parejas. La expresión del §5 con $2w-\mathbb E1_H$ falla incluso con todas las clases cero. En ese caso $D\le2$ y $w=\mathbb E1_H\to s_\infty^2/2>0$, donde $s_\infty=\log(v/u)$. En el régimen estudiado $w\to0$ sí se tiene $Z\to s_\infty^2$, de modo que (4) sigue dando la comparación de probabilidades.

La prueba controla los solapamientos entre armónicos de primos distintos después de promediar todas las réplicas de una clase. Se excluye la frecuencia central del segundo primo en (1). En (2) se mantiene el término central conjunto. La cota (3) para bandas ordenadas y la de (4) sobre la banda superior son $O(\sqrt{w}+\lambda^{1/3}+1/\sqrt{\log n})$, con constantes que dependen de las bandas fijas. Para (4) en toda la banda se admite el límite cualitativo tras retirar una franja inferior arbitrariamente estrecha.

Para romper $1/e$ bastaría que, con $1/e<u<v<1/2$, en toda hipotética sucesión con $w\to0$ se pudiera escoger una marca común y particiones admisibles con $\lambda\to0$ que distinguiesen los experimentos con ventaja fija a lo largo de una subsucesión. El [§7 del dictamen](../../reviews/lectura_farey/informe.md) propone medir los mayores huecos de los aciertos marcados en cada fila. No se ha demostrado tal ventaja.
