k-nearest neighbors non si addestra. Non ci sono pesi, né un modello, né nulla tra dati e
previsione: i punti di addestramento *sono* il modello. Quando arriva un punto nuovo, il
metodo misura la distanza da tutti i punti noti, prende i k più vicini e adotta la classe
più frequente tra loro.

Tutto dipende quindi da k. Un k pari a 1 copia semplicemente il vicino più prossimo, e così
ogni singola anomalia diventa legge. Un k molto grande media così tanto sulla nuvola che
alla fine vince la classe più numerosa, ovunque sia il punto nuovo. Con k pari sono
possibili pareggi, e questa implementazione li risolve senza complimenti a favore della
classe A: un motivo per scegliere k dispari.

Il prezzo dell'assenza di addestramento: ogni previsione ricalcola tutte le distanze. Con
dieci punti non si nota, con dieci milioni sì.
