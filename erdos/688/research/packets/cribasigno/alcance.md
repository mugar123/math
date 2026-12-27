# C-23 · Alcance de la estimación para el centro exterior

En la [prueba escrita](informe.md) se acota el número de huecos por arriba y por abajo, dentro de factores constantes, cuando la distancia inicial $a$ al centro está entre $n^{1+\eta}$ y $n^{40/21-\eta}$, con $\eta>0$ fijado y el intervalo no vacío. La estimación vale para todo conjunto $\mathcal P$ de primos hasta $n$. Se exige la clase del centro solo por encima de $n^\sigma$, con $\sigma>0$ absoluto, salvo excepciones de masa recíproca pequeña respecto de $V=\prod_{p\in\mathcal P}(1-1/p)$. Tanto $V$ como las excepciones pueden depender de $n$. La conclusión $h\asymp_\eta n V$ es para cada asignación. En el régimen general de la fórmula (2), se conserva el factor $\log K/\log n$ en la cota inferior. El umbral para $n$ en esa fórmula depende de $B$ y el umbral en el corolario depende de $\eta$. No hay un valor numérico certificado para $\sigma$.

La [revisión entre familias](../../reviews/exteriorlejano/informe.md) no encontró objeción al argumento con la hipótesis bibliográfica especificada. El orquestador cotejó el enunciado del teorema 2.3 de [Alweiss y Luo](https://arxiv.org/abs/1707.05437v1), p. 8. La demostración del artículo se presenta como esbozo. Su reconstrucción y la comparación con la versión editorial quedan fuera de nuestra verificación.

**Segunda referencia.** Con el teorema 2.2, pp. 7–8 de la misma copia, se puede sustituir en toda la prueba $\theta=21/40$ por $53/100$. En el interior de la franja se obtiene el extremo $100/53$ en lugar de $40/21$, y en la fórmula (1) se sustituye $\theta$ en ambos exponentes. Efectivamente $1/\theta<2$, $\theta>(1-\theta)/2$ y (5) tienen la forma necesaria. Se vuelven a elegir $\epsilon_0,m,\sigma$ según esta referencia. El teorema 2.2 se atribuye al [teorema 1 de Kumchev (2002)](https://doi.org/10.1093/qjmath/53.4.479). Solo se cotejó su formulación en Alweiss y Luo. El editor no dio acceso a la copia original en la consulta del 26 de diciembre.

**Soportes.** Para $\ell\in\{0,1\}$ la cola de la serie usada en los presupuestos tiene expresión exacta
$$
 T_j=2^{-j}\big(2(m+2j+\ell)+4\big).
$$
Se tiene $T_j-T_{j+1}=2^{-j}(m+2j+\ell)$ y $T_j\to0$, de modo que no hace falta extrapolar desde una suma truncada. El [control adicional](../../reviews/exteriorlejano/soporte.py) revisa los coeficientes de esta identidad y las cuatro mutaciones del verificador, con [salida](../../reviews/exteriorlejano/repeticion.log). Se ha reproducido también el [ensayo del revisor](../../reviews/exteriorlejano/cofactores.log) sobre cofactores. Su mínimo observado de 0,601 solo describe esas pruebas.

El dictamen no trata la posterior extensión cuantitativa del modelo, el caso interior ni la posibilidad de asignar libremente todos los residuos de Erdős 688.

