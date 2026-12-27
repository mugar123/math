# B-141 · Procedencia y alcance del dictamen

El [informe](informe.md) corresponde a la revisión independiente encargada a Claude Code en la rama `r18/opus_altura`. El orquestador solicitó el modelo `claude-opus-5-6` sin herramientas ni persistencia de sesión. El informe no fue elaborado por el autor del expediente. El registro de uso del cliente contiene las etiquetas `claude-opus-5-6`, `claude-opus-5-5` y `claude-opus-5`, de modo que no se atribuye el resultado en exclusiva a una sola versión.

El primer intento no produjo un dictamen utilizable. El cliente devolvió un error de tokens al cabo de cuatro turnos internos. El segundo conservó el modelo solicitado y todas las fuentes matemáticas, acotó la extensión del dictamen y concluyó en un turno. La salida completa de esa revisión matemática queda fijada por SHA-256 `1bb296b1b78909d2e0e70c1e724d972bc14e00af57e713df914c320c2339b510`. La revisión parcial histórica de otra sesión queda separada.

El revisor reconstruyó la implicación condicionada a la transferencia y leyó el certificado. El orquestador comprobó el manifiesto `492b090136f6c46755e70635e64b452a5f92aa50bf7e1266e032e2a4b8ff83d4` del [expediente congelado](congelado.zip), realizó una ejecución separada del programa para producir el [recibo](recibo_revisor.json) y el [control negativo](negativo.txt), y cotejó el expediente con los ficheros incorporados. `python3 research/reviews/comprobar.py` verifica el contenido y `python3 research/comprobar.py --kit alturaoptima` reproduce la salida normal y la falsación.

Para las colas pares, cada uso de la suma geométrica tiene $0\le t\le0{,}694$, $k\ge4$. Así $1-t^2/((k+1)(k+2))\ge1-0{,}694^2/30>0$. No se utiliza la rutina fuera de ese dominio. El control de alteración del umbral no se usa como prueba de las demás afirmaciones del programa.

La [decisión matemática](../../packets/alturaoptima/alcance.md) precisa las conclusiones retenidas y los límites del modelo de intervalos.
