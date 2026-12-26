Gradientenabstieg sucht das Minimum einer Funktion, ohne es je auszurechnen. Statt
die Lösung zu bestimmen, tastet sich das Verfahren hin: Von einem Startpunkt $x_0$
aus schaut es sich die Steigung $f'(x)$ an und geht ein Stück in die Gegenrichtung,
also bergab. Dann noch einmal, und noch einmal.

$$x_{\text{neu}} = x - \eta \cdot f'(x)$$

Wie groß so ein Schritt ausfällt, hängt an der Lernrate $\eta$. Für unsere Parabel
ist $f'(x) = x$, die Iteration also schlicht $x_{\text{neu}} = (1 - \eta)\,x$: Jeder
Schritt schrumpft $x$ um denselben Faktor. Mit kleiner Lernrate kriecht der Punkt
dem Minimum entgegen und 20 Iterationen reichen nicht weit; je näher $\eta$ an 1
liegt, desto direkter ist er da. Der Regler geht bis 0,95, deshalb konvergiert das
Verfahren hier immer. Überschießen würde erst ab $\eta > 1$ passieren, und
divergieren, also mit jedem Schritt weiter wegfliegen, erst ab $\eta > 2$.

Im Diagramm ist die graue Kurve die Funktion selbst, die türkisen Punkte sind die
Schritte, die schon gelaufen sind, und der orange Punkt ist der aktuelle Stand.
Die gestrichelte Linie ist die Tangente, also die Steigung, der der nächste Schritt folgt.
Das Minimum liegt bei $x = 0$.
