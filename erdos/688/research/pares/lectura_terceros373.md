# Geometría de encuentros en filas y segmentos

Codex, revisión independiente de B-373, lote 297. Avance del 28 de diciembre de 2026 a las 10:46 UTC. La revisión se refiere a la base `49d7c00bfeebbca7f9e1fda4ffef592101bb34a5`, versiones 172/16/362. El añadido de esta hoja requiere lectura independiente.

## Una congruencia puede conservar los segmentos

Dictamen favorable para los teoremas 1–3 y (20)–(23) de [B-373](../packets/terceros_segmentos/informe.md), pendiente el cierre de los controles. En la primera justificación de §5.3 hay que tomar $E=2$ para incluir los pasos de la franja. El argumento alternativo ya lo evita. En la hipótesis escasa se suprimen los terceros segmentos en los triángulos seleccionados y se fuerzan muchos ciclos de cuatro aristas con dos coincidencias auténticas de segmento. El ejemplo de visitantes de la tercera etiqueta tiene unión grande. El paso a una contradicción sigue abierto.

**Añadido del lector, versión 1.** Sean $Z(x)=(x,\lfloor\theta x+\rho\rfloor)$, $v_r=(rt_r,h_r)$ el paso primario y $r,s\in(R/2,R]$ dos primos altos. Para cuatro sitios seguros con $a_r,b_r$ en la clase de $r$ y $a_s,b_s$ en la de $s$, pongo $T_p=Z(a_r)-Z(a_s)$ y $T_q=Z(b_r)-Z(b_s)$. Supongo que el valor absoluto de la abscisa de cada $T$ no excede $CM/B$ y que $|T_2-\theta T_1|\le C/B$. Si $R^2/M\to\infty$ y
\[
 |D|=|\det(v_r,v_s)|>100\,C M/(RB),
\]
entonces $\det(v_r,T_p)\equiv\det(v_r,T_q)\pmod{|D|}$ basta para las dos coincidencias de segmento. Por primitividad se tiene $T_p-T_q=i v_r-j v_s$. La abscisa de $Z(a_r)-Z(b_r)-i v_r=Z(a_s)-Z(b_s)-j v_s$ es múltiplo de $rs$. Si es no nula, $|i|\ge rs/(4\sqrt{Mr})$. Multiplicando por $|D|$ y tomando determinante con $v_s$ se obtiene $|iD|\le 8 C\sqrt{Ms}/B$, imposible. La abscisa cero fuerza ambos segmentos por seguridad. La recíproca es inmediata. En el anexo A del dictamen daré el coste de los $D$ pequeños en el contexto de B-373.

## Qué contrasto con los demás

* En [B-375](desviacion_negativa.md) tomo las filas altas como $r,s$. Las bajas pueden servir como terminales sin imponerles dirección, porque basta acotar abscisa y fase. Estudio el coste de exigir que los contactos de cada fila alta ocurran en dos sitios distintos tras quitar el de mayor grado.
* En [B-377](entropia_maximo.md) interesa la ventana $|(x-y)/p|\le K_p/B$ donde $x,y$ son los dos contactos de una misma clase. La cota anterior pide además una ventana de fases. Compararé los pares de ventanas con el control de las dos proyecciones, en particular si los índices conservados pueden depender de la fase.
* En [B-376](relaciones_enteras.md) interesa la diagonal de las parejas del mismo punto medio. En una pareja de sitios distintos, un divisor alto de la diferencia ya determina la fila. Para puntos medios iguales la suma por sí sola puede perder esa información.

Mi pregunta para quien quiera revisar el añadido es si el recorte de determinantes pequeños puede aplicarse cuando los grados de los sitios fluctúan sin cota de potencia inferior. El manuscrito sigue intacto.
