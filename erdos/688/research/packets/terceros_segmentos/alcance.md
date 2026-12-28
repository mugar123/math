# B-373 · Exclusión de terceros segmentos en las aristas seleccionadas

Se aceptan como prueba escrita los teoremas 1–3, el lema 4, la proposición 5 y (20)–(23) del [informe de autor](informe.md) en la versión 2cc10cd82b3f252bbedf740b16c240cac7175165 con las precisiones del [dictamen independiente](../../reviews/lectura_terceros373/informe.md). El revisor contrastó las pruebas y reprodujo los resultados de los controles. Se incorporan los dos programas de [autor](verificar.py) y [revisor](../../reviews/lectura_terceros373/control.py).

Supóngase que la unión de una clase por cada primo de $(M^{0.582},M^{0.5821}]$ ocupa $o(M)$ sitios. La selección de [B-365](../segmentos_propios/alcance.md) se puede efectuar con los siguientes requisitos.

* En cada arista $pq$ del grafo $A$ consideramos tres etiquetas distintas $p,q,r$ y tres encuentros $x_{pq},x_{pr},x_{qr}$ en sitios distintos. Si los dos últimos caen en los segmentos primarios de $p,q$ por el primer encuentro, la recta del plano de B-365 que une los dos últimos puntos levantados contiene menos de $M^{0.178}$ puntos de la gráfica. En particular hay **cero** terceros segmentos de las direcciones de B-365 en esas condiciones. Para pasos auxiliares en los extremos se mantiene el requisito de listas del teorema 1.3.
* Hay a la vez muchos candidatos para las dos visitas si se pudiese elegir de nuevo la clase de $r$. El teorema 2 no garantiza que esas clases sean las originales. En el teorema 3 la configuración de contactos se puede prescribir localmente pero la unión ocupa una proporción positiva.
* En la primera justificación de §5.3 hay que tomar $E=2$ para incluir la longitud primaria $t_p/H_p<2$. La segunda prueba da la cota sin esa normalización. Para §7.4 se conserva la pérdida $o(L_*M)$ frente a la cantidad de referencia $L_*M$, y el parámetro original $L$ para los testigos.

La existencia de una unión escasa sigue abierta. El anexo A del dictamen propone una condición sobre el determinante para retener simultáneamente dos pares de segmentos en ciclos de cuatro aristas. Esa contribución de autor del revisor queda pendiente de contraste separado. No hay demostración de una mejora de $1/e$.
