# B-109 · Alcance de la cobertura de conjuntos aleatorios

La [revisión entre familias](../../reviews/azarfinal/informe.md) del [informe](informe.md) terminó sin objeción de fondo. Todos los enunciados asintóticos son argumentos escritos. El tiempo del trabajador que consta en Orca fue de 429 segundos. Se añaden las precisiones siguientes.

**Definición.** Hay cobertura fraccionaria de $H$ por los primos de $P$ si existe para cada $p\in P$ una distribución $\mu_p$ sobre sus clases que cumpla $\sum_{p\in P}\mu_p(m\bmod p)\ge1$ para cada $m\in H$. La cobertura entera impone que cada distribución concentre su masa en una única clase.

**Dos escalas.** Con $L=\log n,\ \ell=\log L,\ Q=n/L$ se distinguen los siguientes regímenes.

* Con $\delta=\ell/(10L)$ el número de huecos que se considera en el §2 es del orden de $Q\ell$. Para $\xi=0$ y cobertura se requieren más de $0{,}57Q$ inicios de progresiones de tres puntos del tipo especificado, para todo $n$ suficientemente grande. La proporción de conjuntos uniformes de cada tamaño admisible que pueden cubrirse con las clases superiores es menor que $\exp(-0{,}825Q\ell)$ para todo $n$ suficientemente grande. Con $\xi$ distinto de cero se aplican los coeficientes del texto, con $3e\xi$ añadido en la cuenta de ternas y $e\xi$ en el exponente de rareza.
* Con $\delta$ fijo y $0<b<B_\delta$ fijo, un conjunto aleatorio independiente con probabilidad $b/L$ admite con alta probabilidad cobertura entera por los primos de $(\delta n,n]$. Para $b>B_\delta$ fijo no tiene, con alta probabilidad, ni cobertura fraccionaria. El redondeo del §3 usa rango acotado y no se traslada directamente al caso anterior. No hay conclusión en $b=B_\delta$. Los huecos de una asignación de clases inferiores no se han modelado como independientes.

**Corrección de los controles.** En el programa original, la comprobación de residuos no llega a ejercitar el módulo 3 y usa una desigualdad más débil cuando $c_p<k-1$. El [programa del revisor](../../reviews/azarfinal/comprobaciones_revisor.py) corrige ambos detalles, calcula de nuevo la carga mínima para el ejemplo de 81 y añade una comparación de las desigualdades del redondeo en 25 ejemplos. La [repetición](../../reviews/azarfinal/repeticion.log) confirma la diferencia entre cobertura entera y fraccionaria en el ejemplo. No certifica el límite asintótico.

