# B-257 · Cuánto exceso conserva un desplazamiento

27 de diciembre de 2026 UTC. Tras el [dictamen independiente de Codex](../../reviews/lectura_giros/informe.md) se admite como prueba escrita el [informe de autor](informe.md), §§1–7 en los dominios que especifica. No se promueve el anexo A del revisor. Se han repetido los programas [del autor](verificar.py) y [del revisor](../../reviews/lectura_giros/control.py), con y sin optimización, incluidos los casos de rechazo.

Se fijan $1/e<u<a<3/8$ y $a<v<1/2$. En los primos $n^u<p\le n^v$ elegimos una clase $b_p$ por primo con indicador $X_p$ en $[1,n]$. Ponemos $D=\sum_p X_p$, $s=\sum_p1/p$, $g=(D-1)_+$, $w=\mathbb E g$ y $f=g/s$. Las funciones se prolongan por cero fuera del intervalo. Se considera una lista común de $K$ traslaciones enteras y se permite asignar una de ellas a cada primo de una subfamilia. En $J_h$ agrupamos los primos que reciben $h$, con $t_h=\sum_{p\in J_h}1/p$ y $D_{J_h}=\sum_{p\in J_h}X_p$.

* En (1), si $w\to0$ y $Kw^2\to0$, para un $L\to\infty$ suficientemente lento se tiene
$$
 \sum_h\mathbb E\left|D_{J_h}(x)\min(f(x+h),Lf(x))
                 -t_h f(x)f(x+h)\right|=o(1).
$$
  El recorte es importante. La fórmula (7) necesita además $\max_h t_h\to0$. La puntuación de la **clase entera** en (8) incluye llegadas que parten de sitios simples.
* En $(u,a,v)=(0{,}368,0{,}369,0{,}499)$ consideramos los representantes centrados no nulos, de módulo a lo sumo $(p-1)/2$. Se ofrece $p\mathbb E X_{p,b_p+h} f$ si $h$ es uno de esos representantes de la lista común y su puntuación es al menos $19/20$. Se ofrece además $p\mathbb E X_p(x)\min(f(x),f(x+k))$ para **todos** los representantes centrados no nulos $k$. Se admiten los dos tipos para un mismo desplazamiento. Para $w\to0$ y $Kw^2\to0$, (11c) acota el límite superior de la media con pesos $1/(ps)$ de la suma de las tres mayores entradas por un número estrictamente menor que $2{,}361012$. El ejemplo sin pasos primos llega a tres. La variante de consultas de B-225 tiene las condiciones adicionales del §3.5.
* En (11d) se exige $D(x+h)\le R/w$. Para $R$ fijo, $K=O(w^{-2})$ y $\max_h t_h=o(w)$, se descarta masa fija con un segundo primo de puntuación fija. No se afirma que tal segundo primo exista ni que se pueda quitar el límite de grado.

Falta controlar las contribuciones de orígenes simples o de crecimiento de grado, y hacer intervenir la colocación real de las clases para forzar un coste en la **primera** opción. Ninguno de estos resultados implica por sí solo pérdida lineal.
