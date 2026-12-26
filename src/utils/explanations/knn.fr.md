La méthode des k plus proches voisins ne s'entraîne pas. Pas de poids, pas de modèle, rien
entre les données et la prédiction : les points d'entraînement *sont* le modèle. Quand un
nouveau point arrive, on mesure sa distance à tous les points connus, on prend les k plus
proches et on adopte la classe la plus fréquente parmi eux.

Tout dépend donc de k. Avec k = 1, on recopie le voisin le plus proche, ce qui fait de
chaque valeur aberrante une loi. Un k très grand fait la moyenne si loin dans le nuage que
la classe la plus nombreuse finit par gagner, où que soit le nouveau point. Avec un k pair,
des égalités sont possibles, et cette implémentation les tranche sèchement en faveur de la
classe A : une raison de choisir un k impair.

Le prix de l'absence d'entraînement : chaque prédiction recalcule toutes les distances.
Avec dix points cela ne se voit pas, avec dix millions, si.
