Das Netz hat zwei Eingänge, zwei versteckte Neuronen und einen Ausgang, alle mit
Sigmoid-Aktivierung. Trainiert wird auf der kompletten AND-Wahrheitstabelle, also
auf ganzen vier Beispielen; ein Datensatz, der in eine Zeile passt.

Ein Durchgang läuft immer gleich: Die vier Beispiele werden vorwärts durchs Netz
geschickt, Binary Cross Entropy misst, wie weit die Ausgaben danebenliegen, und
Backpropagation schiebt jedes Gewicht ein Stück in die Richtung, die den Fehler
verkleinert. Das Ganze mal Epochen, und die Fehlerkurve fällt.

Interessant ist, dass die Accuracy dabei viel früher auf 100 % springt als der Loss
gegen null geht. Sobald alle vier Ausgaben auf der richtigen Seite von 0,5 liegen,
ist die Wahrheitstabelle korrekt – ob das Netz dabei 0,51 oder 0,99 ausgibt, merkt
nur noch der Loss. Genau deshalb trainiert man weiter, obwohl scheinbar schon alles
stimmt.

Ein Snapshot wird pro Epoche mitgeschrieben, du kannst also im Verlauf zurückspringen,
und der Signalfluss-Regler blendet einzeln ein, was gerade wohin fließt. Wer sehen will,
was das Training eigentlich gefunden hat, setzt die Gewichte im manuellen Modus selbst
und vergleicht.
