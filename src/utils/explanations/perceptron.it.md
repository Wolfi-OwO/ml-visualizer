Un percettrone è un solo neurone, senza strato nascosto, senza altro. Pesa i suoi ingressi, aggiunge un bias e guarda soltanto se il risultato è sopra zero:

$$
z = w_1 x_1 + w_2 x_2 + b
$$

$$
\hat{y} = \begin{cases}1 & \text{se } z \ge 0\\0 & \text{altrimenti}\end{cases}
$$

Impara solo dagli errori. Il neurone indovina un esempio, lo confronta con la risposta giusta e calcola la differenza. Se la previsione è corretta, tutto resta com'è. Se è sbagliata, i pesi si spostano di una quota pari al tasso di apprendimento, nella direzione che avrebbe ridotto l'errore:

$$
w \leftarrow w + \eta \cdot (y - \hat{y}) \cdot x
$$

$$
b \leftarrow b + \eta \cdot (y - \hat{y})
$$

Geometricamente $z = 0$ è una retta, e ogni aggiornamento la inclina o la sposta. Per l'AND esiste una retta che separa l'unico uno dai tre zeri, perciò qui funziona. Per lo XOR una retta così non esiste, e il percettrone continuerebbe a sobbalzare senza mai finire.
