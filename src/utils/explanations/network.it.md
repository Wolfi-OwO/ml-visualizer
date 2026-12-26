La rete ha due ingressi, due neuroni nascosti e un'uscita, tutti con attivazione sigmoide.
Si addestra sull'intera tavola di verità dell'AND, cioè su quattro esempi in tutto: un
insieme di dati che sta in una riga.

Ogni passata si svolge allo stesso modo: i quattro esempi attraversano la rete in avanti,
l'entropia incrociata binaria misura quanto le uscite sbagliano e la retropropagazione
spinge ogni peso un po' nella direzione che riduce l'errore. Il tutto per il numero di
epoche, e la curva dell'errore scende.

La cosa interessante è che l'accuratezza salta al 100 % molto prima che l'errore si avvicini
a zero. Appena le quattro uscite sono dalla parte giusta di 0,5 la tavola di verità è
corretta; che la rete produca 0,51 o 0,99 lo nota solo l'errore. Per questo si continua ad
addestrare anche quando tutto sembra già a posto.

A ogni epoca si salva uno stato, così puoi tornare indietro, e il cursore del flusso del
segnale mostra che cosa scorre e dove. Se vuoi vedere che cosa ha trovato davvero
l'addestramento, imposta tu i pesi in modalità manuale e confronta.
