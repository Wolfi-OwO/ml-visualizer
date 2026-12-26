Un perceptron est un seul neurone, sans couche cachée, sans rien d'autre. Il pondère ses entrées, ajoute un biais et regarde seulement si le résultat est supérieur à zéro :

$$
z = w_1 x_1 + w_2 x_2 + b
$$

$$
\hat{y} = \begin{cases}1 & \text{si } z \ge 0\\0 & \text{sinon}\end{cases}
$$

Il apprend uniquement de ses erreurs. Le neurone devine un exemple, compare avec la bonne réponse et calcule la différence. Si la prédiction est juste, rien ne change. Sinon, les poids se déplacent d'une part égale au taux d'apprentissage, dans la direction qui aurait réduit l'erreur :

$$
w \leftarrow w + \eta \cdot (y - \hat{y}) \cdot x
$$

$$
b \leftarrow b + \eta \cdot (y - \hat{y})
$$

Géométriquement, $z = 0$ est une droite, et chaque mise à jour la fait pivoter ou la décale. Pour le ET, une droite sépare le seul un des trois zéros, c'est pourquoi cela fonctionne. Pour le XOR, aucune droite de ce genre n'existe, et le perceptron s'agiterait sans jamais finir.
