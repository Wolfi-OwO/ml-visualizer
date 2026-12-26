Un perceptrón es una sola neurona, sin capa oculta, sin nada más. Pondera sus entradas, suma un sesgo y solo mira si el resultado está por encima de cero:

$$
z = w_1 x_1 + w_2 x_2 + b
$$

$$
\hat{y} = \begin{cases}1 & \text{si } z \ge 0\\0 & \text{si no}\end{cases}
$$

Aprende únicamente de los errores. La neurona adivina un ejemplo, lo compara con la respuesta correcta y calcula la diferencia. Si la predicción acierta, todo queda igual. Si falla, los pesos se mueven en proporción a la tasa de aprendizaje, en la dirección que habría reducido el error:

$$
w \leftarrow w + \eta \cdot (y - \hat{y}) \cdot x
$$

$$
b \leftarrow b + \eta \cdot (y - \hat{y})
$$

Geométricamente, $z = 0$ es una recta, y cada actualización la inclina o la desplaza. Para AND existe una recta que separa el único uno de los tres ceros, por eso aquí funciona. Para XOR no hay ninguna recta así, y el perceptrón seguiría dando tumbos sin terminar nunca.
