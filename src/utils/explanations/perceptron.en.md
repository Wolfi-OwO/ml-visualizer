A perceptron is a single neuron, no hidden layer, nothing else. It weights its inputs, adds a bias and only checks whether the result is above zero:

$$
z = w_1 x_1 + w_2 x_2 + b
$$

$$
\hat{y} = \begin{cases}1 & \text{if } z \ge 0\\0 & \text{otherwise}\end{cases}
$$

It learns strictly from errors. The neuron guesses one example, compares with the right answer and takes the difference. If the prediction is right, everything stays as it is. If it is wrong, the weights move by a learning-rate share in the direction that would have made the error smaller:

$$
w \leftarrow w + \eta \cdot (y - \hat{y}) \cdot x
$$

$$
b \leftarrow b + \eta \cdot (y - \hat{y})
$$

Geometrically $z = 0$ is a straight line, and every update tilts or shifts it. For AND there is a line that separates the single one from the three zeros, which is why it works here. For XOR no such line exists, and the perceptron would keep jerking around forever without finishing.
