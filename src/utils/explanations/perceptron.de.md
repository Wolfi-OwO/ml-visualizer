Ein Perceptron ist ein einzelnes Neuron, ohne Hidden Layer, ohne alles. Es gewichtet
seine Eingänge, addiert einen Bias dazu und schaut nur noch nach, ob das Ergebnis
über null liegt:

$$
z = w_1 x_1 + w_2 x_2 + b
$$

$$
\hat{y} = \begin{cases}1 & \text{wenn } z \ge 0\\0 & \text{sonst}\end{cases}
$$

Gelernt wird stur nach Fehler. Das Neuron rät ein Beispiel, vergleicht mit der
richtigen Antwort und rechnet die Differenz aus. Stimmt die Vorhersage, bleibt alles,
wie es ist. Liegt sie daneben, wandern die Gewichte um einen Lernraten-Anteil in die
Richtung, die den Fehler kleiner gemacht hätte:

$$
w \leftarrow w + \eta \cdot (y - \hat{y}) \cdot x
$$

$$
b \leftarrow b + \eta \cdot (y - \hat{y})
$$

Geometrisch ist $z = 0$ eine Gerade, und jedes Update kippt oder verschiebt sie.
Bei AND lässt sich eine Gerade finden, die die einzige Eins von den drei Nullen
trennt, deshalb funktioniert das hier. Bei XOR gäbe es keine solche Gerade, und
das Perceptron würde ewig weiterruckeln, ohne je fertig zu werden.
