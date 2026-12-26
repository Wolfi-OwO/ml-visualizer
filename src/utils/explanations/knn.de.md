K-Nearest Neighbors trainiert nicht. Es gibt keine Gewichte, kein Modell, nichts, was
zwischen Daten und Vorhersage stünde: Die Trainingspunkte *sind* das Modell. Kommt ein
neuer Punkt dazu, misst das Verfahren die Distanz zu allen bekannten Punkten, nimmt die
k nächsten und übernimmt die Klasse, die unter ihnen am häufigsten vorkommt.

Damit hängt alles an k. Ein k von 1 kopiert einfach den nächstgelegenen Nachbarn, was
jeden einzelnen Ausreißer zum Gesetz erhebt. Ein sehr großes k mittelt so weit über die
Punktwolke hinweg, dass am Ende immer die größere Klasse gewinnt, egal wo der neue Punkt
liegt. Bei geraden k sind Gleichstände möglich, und die löst diese Implementierung stumpf
zugunsten von Klasse A auf – ein Grund, k ungerade zu wählen.

Der Preis für das fehlende Training: Jede einzelne Vorhersage muss alle Distanzen neu
ausrechnen. Bei zehn Punkten fällt das nicht auf, bei zehn Millionen schon.
