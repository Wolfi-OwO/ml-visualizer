Le réseau a deux entrées, deux neurones cachés et une sortie, tous avec une activation
sigmoïde. Il s'entraîne sur la table de vérité complète du ET, soit quatre exemples en tout :
un jeu de données qui tient sur une ligne.

Une passe se déroule toujours pareil : les quatre exemples traversent le réseau vers
l'avant, l'entropie croisée binaire mesure l'écart des sorties, et la rétropropagation
pousse chaque poids un peu dans la direction qui réduit l'erreur. Le tout répété sur les
époques, et la courbe d'erreur descend.

Le plus intéressant : la précision atteint 100 % bien avant que l'erreur n'approche zéro.
Dès que les quatre sorties sont du bon côté de 0,5, la table de vérité est juste ; que le
réseau sorte 0,51 ou 0,99, seule l'erreur le voit. C'est pourquoi on continue
l'entraînement alors que tout semble déjà correct.

Un état est enregistré à chaque époque : vous pouvez revenir en arrière, et le curseur du
flux du signal montre ce qui circule et où. Pour voir ce que l'entraînement a trouvé, réglez
vous-même les poids en mode manuel et comparez.
