El descenso del gradiente busca el mínimo de una función sin llegar a despejarlo. El
método avanza a tientas: desde un punto inicial $x_0$ mira la pendiente $f'(x)$ y da un
paso en sentido contrario, cuesta abajo. Luego otro, y otro.

$$x_{\text{nuevo}} = x - \eta \cdot f'(x)$$

El tamaño de cada paso depende de la tasa de aprendizaje $\eta$. En nuestra parábola
$f'(x) = x$, así que la iteración es simplemente $x_{\text{nuevo}} = (1 - \eta)\,x$: cada
paso reduce $x$ por el mismo factor. Con una tasa pequeña el punto se arrastra hacia el
mínimo y 20 iteraciones no llegan lejos; cuanto más cerca de 1 esté $\eta$, más directo
llega. El control llega hasta 0,95, por eso aquí el método siempre converge. Pasarse de
largo empezaría con $\eta > 1$, y divergir, alejarse en cada paso, solo con $\eta > 2$.

En el gráfico la curva gris es la función, los puntos turquesa son los pasos ya dados y el
punto naranja es el estado actual. La línea discontinua es la tangente, la pendiente que
sigue el próximo paso. El mínimo está en $x = 0$.
