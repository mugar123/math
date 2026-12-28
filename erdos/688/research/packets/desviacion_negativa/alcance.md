# B-375 · Grado de un detector y visitas tras retirar un sitio

El [dictamen independiente de Codex](../../reviews/lectura_desviacion375/informe.md) valida los resultados A, B y (1)–(15) del [informe de autor](informe.md), incorporado en 42269d932d1c336bcd77fe52cc692adca1a73bac. Se reprodujeron el [programa de autor](verificar.py), el [contraste del lector](../../reviews/lectura_desviacion375/control.py) y sus falsaciones. Es una prueba escrita.

Sean $P,Q$ las franjas de primos de exponentes $(0.368,0.369]$ y $(0.633,0.634]$, $N$ el número de primos de $P$, $K_q=n/q$ y $R_q=N/K_q$. Se fija una clase por cada primo de $P$. Una visita de cada primo cuenta por separado incluso si coincide con otras en el mismo sitio.

* En las condiciones de (3), para detectar la cola inferior de las visitas con multiplicidad se requiere en el peor caso grado $R_q^{1/3+o(1)}$. Las perturbaciones de la construcción tienen masa recíproca decreciente. Este límite no se aplica automáticamente a una estimación con cancelaciones sin mayoración puntual.
* Para $t\ge1000$ la cota (5) limita a $O(n^{0.372}/t^4)$ los pares de módulo y clase que conservan más de $t\sqrt{N K_q}$ visitas tras quitar el sitio de mayor grado, incluso para módulos compuestos de la franja. Con la corrección global del §5.1 se obtiene un grado suficiente de potencia $1/4$ salvo una excepción de masa controlada.

El anexo A del lector sobre el grado mínimo en media queda separado. Las fórmulas (14) y (15) no excluyen siquiera una clase vacía por primo alto. Sigue abierta la mejora de $1/e$.
