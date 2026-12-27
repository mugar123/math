# B-197 · Aclaración sobre una igualdad de la tabla

26 de diciembre de 2026. Durante B-199, Codex señaló una incoherencia interna en el §2 del [dictamen](dictamen.md). La afirmación inicial de que las siete filas de la tabla son casos de igualdad es correcta. El último valor $0{,}17$ atribuido allí a $(d,b,c)=(1,2,1)$ es erróneo.

En esa fila el término de la pendiente es cero. El término de cambio es $(2-1)h_2-(1-1)h_3=1/2$ y la diferencia de parejas dividida por dos vale $(2-1-0)/2=1/2$. La pérdida candidata es uno y la verdadera cero. Por tanto la holgura es exactamente cero. En general para $d=c=1$ es $(b-1)(h_b-1/2)$.

La corrección concuerda con el [argumento general](../../packets/penalizacion/informe.md), la [comprobación racional](../../packets/penalizacion/verificar.py), el §6 de la lectura y la [prueba del caso de grado uno en Lean](../../../PricePoint.lean). La constante y el umbral permanecen iguales. Se conserva literalmente la observación original para que pueda cotejarse.
