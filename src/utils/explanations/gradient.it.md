La discesa del gradiente trova il minimo di una funzione senza mai calcolarlo
direttamente. Il metodo procede a tentoni: da un punto di partenza $x_0$ guarda la
pendenza $f'(x)$ e fa un passo nella direzione opposta, in discesa. Poi ancora, e ancora.

$$x_{\text{nuovo}} = x - \eta \cdot f'(x)$$

Quanto è grande un passo dipende dal tasso di apprendimento $\eta$. Per la nostra parabola
$f'(x) = x$, quindi l'iterazione è semplicemente $x_{\text{nuovo}} = (1 - \eta)\,x$: ogni
passo riduce $x$ dello stesso fattore. Con un tasso piccolo il punto striscia verso il
minimo e 20 iterazioni non bastano; più $\eta$ è vicino a 1, più ci arriva direttamente.
Il cursore si ferma a 0,95, perciò qui il metodo converge sempre. Lo scavalcamento
comincerebbe con $\eta > 1$, e la divergenza, allontanarsi a ogni passo, solo con
$\eta > 2$.

Nel grafico la curva grigia è la funzione, i punti turchesi sono i passi già fatti e il
punto arancione è lo stato attuale. La linea tratteggiata è la tangente, la pendenza che
il passo successivo segue. Il minimo è in $x = 0$.
