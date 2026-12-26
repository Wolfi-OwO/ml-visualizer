La descente de gradient trouve le minimum d'une fonction sans jamais le calculer
directement. La méthode avance à tâtons : depuis un point de départ $x_0$, elle regarde la
pente $f'(x)$ et fait un pas dans la direction opposée, vers le bas. Puis encore, et encore.

$$x_{\text{nouv}} = x - \eta \cdot f'(x)$$

La taille d'un pas dépend du taux d'apprentissage $\eta$. Pour notre parabole $f'(x) = x$,
l'itération est donc simplement $x_{\text{nouv}} = (1 - \eta)\,x$ : chaque pas réduit $x$
du même facteur. Avec un petit taux, le point rampe vers le minimum et 20 itérations ne
suffisent pas ; plus $\eta$ est proche de 1, plus il y va directement. Le curseur s'arrête
à 0,95, la méthode converge donc toujours ici. Le dépassement ne commencerait qu'à
$\eta > 1$, et la divergence, s'éloigner à chaque pas, seulement à $\eta > 2$.

Dans le graphique, la courbe grise est la fonction, les points turquoise les pas déjà
faits et le point orange l'état actuel. La ligne pointillée est la tangente, la pente que
suit le pas suivant. Le minimum est en $x = 0$.
