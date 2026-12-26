"""The app's texts in every language.

Short strings live in STRINGS, one tuple per key in the order of LANGS; the
long explanations are Markdown files in explanations/. The language comes from
?lang= in the address, then from the browser, then English.
"""

from pathlib import Path

import streamlit as st

LANGS = {"en": "English", "de": "Deutsch", "fr": "Français", "es": "Español", "it": "Italiano"}
DEFAULT = "en"
EXPLANATIONS = Path(__file__).resolve().parent / "explanations"

# key: (en, de, fr, es, it)
STRINGS = {
    "language": ("Language", "Sprache", "Langue", "Idioma", "Lingua"),
    "nav_home": ("Home", "Startseite", "Accueil", "Inicio", "Home"),
    "nav_gradient": (
        "Gradient Descent",
        "Gradient Descent",
        "Descente de gradient",
        "Descenso del gradiente",
        "Discesa del gradiente",
    ),
    "nav_perceptron": ("Perceptron", "Perceptron", "Perceptron", "Perceptrón", "Percettrone"),
    "nav_knn": ("kNN", "kNN", "kNN", "kNN", "kNN"),
    "nav_network": (
        "Neural network",
        "Neuronales Netz",
        "Réseau de neurones",
        "Red neuronal",
        "Rete neurale",
    ),
    "knn_title": (
        "K-Nearest Neighbors",
        "K-Nearest Neighbors",
        "K plus proches voisins",
        "K vecinos más cercanos",
        "K-Nearest Neighbors",
    ),
    "home_intro": (
        "Four classic methods, each on its own page, all computed live. It usually gets "
        "interesting where the parameters turn unreasonable: learning rate at the limit, "
        "k larger than half the point cloud.",
        "Vier klassische Verfahren, jedes auf einer eigenen Seite, alles live gerechnet. "
        "Interessant wird es meistens dort, wo die Parameter unvernünftig werden: Lernrate "
        "auf Anschlag, k größer als die halbe Punktwolke.",
        "Quatre méthodes classiques, chacune sur sa page, toutes calculées en direct. Cela "
        "devient souvent intéressant quand les paramètres deviennent déraisonnables : taux "
        "d'apprentissage au maximum, k plus grand que la moitié du nuage.",
        "Cuatro métodos clásicos, cada uno en su página, todo calculado en directo. Suele "
        "ponerse interesante cuando los parámetros dejan de ser razonables: tasa de "
        "aprendizaje al máximo, k mayor que media nube de puntos.",
        "Quattro metodi classici, ognuno in una pagina, tutto calcolato dal vivo. Di solito "
        "diventa interessante quando i parametri si fanno irragionevoli: tasso di "
        "apprendimento al massimo, k più grande di mezza nuvola di punti.",
    ),
    "home_gradient": (
        "A ball rolls into a minimum. With the learning rate you decide how fast it gets there.",
        "Eine Kugel rollt in ein Minimum. Über die Lernrate entscheidest du, wie schnell sie "
        "dort ankommt.",
        "Une bille roule vers un minimum. Le taux d'apprentissage décide à quelle vitesse elle "
        "y arrive.",
        "Una bola rueda hasta un mínimo. Con la tasa de aprendizaje decides cuánto tarda en "
        "llegar.",
        "Una pallina rotola verso un minimo. Con il tasso di apprendimento decidi quanto in "
        "fretta ci arriva.",
    ),
    "home_perceptron": (
        "One neuron learns the decision boundary for AND, one training step after another.",
        "Ein Neuron lernt die Trenngerade für die AND-Verknüpfung, ein Trainingsschritt nach "
        "dem anderen.",
        "Un neurone apprend la frontière de décision du ET, un pas d'entraînement après l'autre.",
        "Una neurona aprende la frontera de decisión de AND, paso de entrenamiento a paso.",
        "Un neurone impara il confine di decisione dell'AND, un passo di addestramento alla volta.",
    ),
    "home_knn": (
        "New points get the class of their nearest neighbors. You decide how many count.",
        "Neue Punkte bekommen die Klasse ihrer nächsten Nachbarn. Wie viele zählen, bestimmst du.",
        "Les nouveaux points prennent la classe de leurs plus proches voisins. Vous décidez "
        "combien comptent.",
        "Los puntos nuevos reciben la clase de sus vecinos más cercanos. Tú decides cuántos "
        "cuentan.",
        "I punti nuovi prendono la classe dei vicini più prossimi. Decidi tu quanti contano.",
    ),
    "home_network": (
        "The same AND function once more, this time with a hidden layer and backpropagation.",
        "Dieselbe AND-Funktion noch einmal, diesmal mit Hidden Layer und Backpropagation.",
        "La même fonction ET, cette fois avec une couche cachée et la rétropropagation.",
        "La misma función AND, esta vez con capa oculta y retropropagación.",
        "La stessa funzione AND, stavolta con strato nascosto e retropropagazione.",
    ),
    "open": (
        "Open {title}",
        "{title} öffnen",
        "Ouvrir : {title}",
        "Abrir: {title}",
        "Apri: {title}",
    ),
    "settings": ("Settings", "Einstellungen", "Réglages", "Ajustes", "Impostazioni"),
    "start_value": (
        "Start value x₀",
        "Startwert x₀",
        "Valeur initiale x₀",
        "Valor inicial x₀",
        "Valore iniziale x₀",
    ),
    "learning_rate_eta": (
        "Learning rate η",
        "Lernrate η",
        "Taux d'apprentissage η",
        "Tasa de aprendizaje η",
        "Tasso di apprendimento η",
    ),
    "learning_rate": (
        "Learning rate",
        "Lernrate",
        "Taux d'apprentissage",
        "Tasa de aprendizaje",
        "Tasso di apprendimento",
    ),
    "iterations": ("Iterations", "Iterationen", "Itérations", "Iteraciones", "Iterazioni"),
    "step": ("Step", "Schritt", "Étape", "Paso", "Passo"),
    "step_of": (
        "Step {step} / {total}",
        "Schritt {step} / {total}",
        "Étape {step} / {total}",
        "Paso {step} / {total}",
        "Passo {step} / {total}",
    ),
    "start": ("Start", "Start", "Lancer", "Iniciar", "Avvia"),
    "stop": ("Stop", "Stop", "Arrêter", "Parar", "Ferma"),
    "step_history": (
        "History of the steps",
        "Verlauf der Schritte",
        "Historique des pas",
        "Historial de pasos",
        "Cronologia dei passi",
    ),
    "explain_gradient": (
        "About gradient descent",
        "Erklärung zum Gradient Descent",
        "À propos de la descente de gradient",
        "Sobre el descenso del gradiente",
        "Sulla discesa del gradiente",
    ),
    "explanation": ("Explanation", "Erklärung", "Explication", "Explicación", "Spiegazione"),
    "explain_knn": ("About kNN", "Erklärung zum KNN", "À propos de kNN", "Sobre kNN", "Su kNN"),
    "explain_training": (
        "How the training works",
        "Wie das Training funktioniert",
        "Comment fonctionne l'entraînement",
        "Cómo funciona el entrenamiento",
        "Come funziona l'addestramento",
    ),
    "perceptron_intro": (
        "A single neuron: two inputs, one output, trained on the AND truth table.",
        "Ein einzelnes Neuron: zwei Eingänge, ein Ausgang – trainiert auf die AND-Wahrheitstabelle.",
        "Un seul neurone : deux entrées, une sortie, entraîné sur la table de vérité du ET.",
        "Una sola neurona: dos entradas y una salida, entrenada con la tabla de verdad de AND.",
        "Un solo neurone: due ingressi e un'uscita, addestrato sulla tavola di verità dell'AND.",
    ),
    "set_inputs": (
        "Set inputs",
        "Inputs setzen",
        "Fixer les entrées",
        "Fijar entradas",
        "Imposta gli ingressi",
    ),
    "apply_weights": (
        "Apply weights: z = w·x + b",
        "Gewichte anwenden: z = w·x + b",
        "Appliquer les poids : z = w·x + b",
        "Aplicar pesos: z = w·x + b",
        "Applica i pesi: z = w·x + b",
    ),
    "threshold": (
        "Threshold: ŷ = 1 if z ≥ 0",
        "Schwellwert: ŷ = 1 falls z ≥ 0",
        "Seuil : ŷ = 1 si z ≥ 0",
        "Umbral: ŷ = 1 si z ≥ 0",
        "Soglia: ŷ = 1 se z ≥ 0",
    ),
    "inputs": ("Inputs", "Eingaben", "Entrées", "Entradas", "Ingressi"),
    "input_n": ("Input {n}", "Eingang {n}", "Entrée {n}", "Entrada {n}", "Ingresso {n}"),
    "signal_flow": (
        "Signal flow",
        "Signalfluss",
        "Flux du signal",
        "Flujo de la señal",
        "Flusso del segnale",
    ),
    "training": ("Training", "Training", "Entraînement", "Entrenamiento", "Addestramento"),
    "epochs": ("Epochs", "Epochen", "Époques", "Épocas", "Epoche"),
    "epoch": ("Epoch", "Epoche", "Époque", "Época", "Epoca"),
    "epoch_n": ("Epoch {n}", "Epoche {n}", "Époque {n}", "Época {n}", "Epoca {n}"),
    "seed": ("Seed", "Seed", "Graine", "Semilla", "Seed"),
    "animate_training": (
        "Animate training",
        "Training animieren",
        "Animer l'entraînement",
        "Animar el entrenamiento",
        "Anima l'addestramento",
    ),
    "start_training": (
        "Start training",
        "Training starten",
        "Lancer l'entraînement",
        "Iniciar entrenamiento",
        "Avvia l'addestramento",
    ),
    "the_neuron": ("The neuron", "Das Neuron", "Le neurone", "La neurona", "Il neurone"),
    "training_step_of": (
        "Training step {step} / {total}",
        "Trainingsschritt {step} / {total}",
        "Pas d'entraînement {step} / {total}",
        "Paso de entrenamiento {step} / {total}",
        "Passo di addestramento {step} / {total}",
    ),
    "training_step": (
        "Training step",
        "Trainingsschritt",
        "Pas d'entraînement",
        "Paso de entrenamiento",
        "Passo di addestramento",
    ),
    "stop_animation": (
        "Stop animation",
        "Animation stoppen",
        "Arrêter l'animation",
        "Parar la animación",
        "Ferma l'animazione",
    ),
    "bias": ("Bias", "Bias", "Biais", "Sesgo", "Bias"),
    "accuracy": ("Accuracy", "Accuracy", "Précision", "Precisión", "Accuratezza"),
    "loss": ("Loss", "Loss", "Erreur", "Error", "Errore"),
    "expected_and": (
        "Expected (AND)",
        "Erwartet (AND)",
        "Attendu (ET)",
        "Esperado (AND)",
        "Atteso (AND)",
    ),
    "expected": ("Expected", "Erwartet", "Attendu", "Esperado", "Atteso"),
    "expected_short": ("Target", "Soll", "Cible", "Objetivo", "Atteso"),
    "predicted": ("Predicted", "Vorhergesagt", "Prédit", "Predicho", "Previsto"),
    "network_short": ("Network", "Netz", "Réseau", "Red", "Rete"),
    "training_history": (
        "Training history",
        "Trainingsverlauf",
        "Historique d'entraînement",
        "Historial de entrenamiento",
        "Andamento dell'addestramento",
    ),
    "truth_table": (
        "Truth table",
        "Wahrheitstabelle",
        "Table de vérité",
        "Tabla de verdad",
        "Tavola di verità",
    ),
    "knn_intro": (
        "Add points, choose k, classify. Each open point gets the class that is in the "
        "majority among its k nearest neighbors.",
        "Punkte hinzufügen, k wählen, klassifizieren lassen. Die offenen Punkte bekommen die "
        "Klasse, die unter ihren k nächsten Nachbarn in der Mehrheit ist.",
        "Ajoutez des points, choisissez k, classez. Chaque point ouvert reçoit la classe "
        "majoritaire parmi ses k plus proches voisins.",
        "Añade puntos, elige k y clasifica. Cada punto abierto recibe la clase mayoritaria "
        "entre sus k vecinos más cercanos.",
        "Aggiungi punti, scegli k, classifica. Ogni punto aperto riceve la classe in "
        "maggioranza tra i suoi k vicini più prossimi.",
    ),
    "class_x": (
        "Class {label}",
        "Klasse {label}",
        "Classe {label}",
        "Clase {label}",
        "Classe {label}",
    ),
    "class": ("Class", "Klasse", "Classe", "Clase", "Classe"),
    "unclassified": (
        "Unclassified",
        "Unklassifiziert",
        "Non classé",
        "Sin clasificar",
        "Non classificato",
    ),
    "neighbor_x": (
        "Neighbor {label}",
        "Nachbar {label}",
        "Voisin {label}",
        "Vecino {label}",
        "Vicino {label}",
    ),
    "current_point": (
        "Current point",
        "Aktueller Punkt",
        "Point actuel",
        "Punto actual",
        "Punto attuale",
    ),
    "k_neighbors": (
        "Number of neighbors k",
        "Anzahl der Nachbarn k",
        "Nombre de voisins k",
        "Número de vecinos k",
        "Numero di vicini k",
    ),
    "animate_classification": (
        "Animate classification",
        "Klassifikation animieren",
        "Animer le classement",
        "Animar la clasificación",
        "Anima la classificazione",
    ),
    "start_classification": (
        "Classify",
        "Klassifikation starten",
        "Classer",
        "Clasificar",
        "Classifica",
    ),
    "reset_points": (
        "Reset all points",
        "Alle Punkte zurücksetzen",
        "Réinitialiser les points",
        "Restablecer los puntos",
        "Ripristina i punti",
    ),
    "add_point": (
        "Add point",
        "Punkt hinzufügen",
        "Ajouter un point",
        "Añadir punto",
        "Aggiungi punto",
    ),
    "x_coordinate": (
        "X coordinate",
        "X-Koordinate",
        "Coordonnée X",
        "Coordenada X",
        "Coordinata X",
    ),
    "y_coordinate": (
        "Y coordinate",
        "Y-Koordinate",
        "Coordonnée Y",
        "Coordenada Y",
        "Coordinata Y",
    ),
    "open_point": ("Open", "Offen", "Ouvert", "Abierto", "Aperto"),
    "point_exists": (
        "This point already exists.",
        "Dieser Punkt existiert bereits.",
        "Ce point existe déjà.",
        "Este punto ya existe.",
        "Questo punto esiste già.",
    ),
    "point_pending": (
        "Point ({x:.2f}, {y:.2f}) is waiting to be classified.",
        "Punkt ({x:.2f}, {y:.2f}) wartet auf Klassifikation.",
        "Le point ({x:.2f}, {y:.2f}) attend d'être classé.",
        "El punto ({x:.2f}, {y:.2f}) espera clasificación.",
        "Il punto ({x:.2f}, {y:.2f}) è in attesa di classificazione.",
    ),
    "point_saved": (
        "Point ({x:.2f}, {y:.2f}) was saved as class {label}.",
        "Punkt ({x:.2f}, {y:.2f}) wurde als Klasse {label} gespeichert.",
        "Le point ({x:.2f}, {y:.2f}) a été enregistré en classe {label}.",
        "El punto ({x:.2f}, {y:.2f}) se guardó como clase {label}.",
        "Il punto ({x:.2f}, {y:.2f}) è stato salvato come classe {label}.",
    ),
    "no_new_points": (
        "There are no new points to classify.",
        "Keine neuen Punkte zum Klassifizieren vorhanden.",
        "Aucun nouveau point à classer.",
        "No hay puntos nuevos que clasificar.",
        "Non ci sono nuovi punti da classificare.",
    ),
    "too_few_points": (
        "Not enough classified points for kNN (needed: {k}, available: {count}).",
        "Nicht genügend klassifizierte Punkte für KNN (benötigt: {k}, vorhanden: {count}).",
        "Pas assez de points classés pour kNN (nécessaires : {k}, disponibles : {count}).",
        "No hay suficientes puntos clasificados para kNN (necesarios: {k}, disponibles: {count}).",
        "Punti classificati insufficienti per kNN (necessari: {k}, disponibili: {count}).",
    ),
    "point_result": (
        "Point ({x:.2f}, {y:.2f}) -> class {label}",
        "Punkt ({x:.2f}, {y:.2f}) -> Klasse {label}",
        "Point ({x:.2f}, {y:.2f}) -> classe {label}",
        "Punto ({x:.2f}, {y:.2f}) -> clase {label}",
        "Punto ({x:.2f}, {y:.2f}) -> classe {label}",
    ),
    "knn_legend": (
        "Orange = class A, teal = class B, grey = open, {highlight} = current neighbors",
        "Orange = Klasse A, Türkis = Klasse B, Grau = offen, {highlight} = aktuelle Nachbarn",
        "Orange = classe A, turquoise = classe B, gris = ouvert, {highlight} = voisins actuels",
        "Naranja = clase A, turquesa = clase B, gris = abierto, {highlight} = vecinos actuales",
        "Arancione = classe A, turchese = classe B, grigio = aperto, {highlight} = vicini attuali",
    ),
    "blue": ("blue", "Blau", "bleu", "azul", "blu"),
    "yellow": ("yellow", "Gelb", "jaune", "amarillo", "giallo"),
    "class_a": ("Class A", "Klasse A", "Classe A", "Clase A", "Classe A"),
    "class_b": ("Class B", "Klasse B", "Classe B", "Clase B", "Classe B"),
    "open_points": (
        "Open points",
        "Offene Punkte",
        "Points ouverts",
        "Puntos abiertos",
        "Punti aperti",
    ),
    "knn_running": (
        "Animation running. The nearest neighbors appear one at a time, step by step.",
        "Animation läuft. Die nächsten Nachbarn erscheinen einzeln, Schritt für Schritt.",
        "Animation en cours. Les plus proches voisins apparaissent un à un.",
        "Animación en curso. Los vecinos más cercanos aparecen uno a uno.",
        "Animazione in corso. I vicini più prossimi compaiono uno alla volta.",
    ),
    "points_waiting": (
        "Points waiting to be classified: {count}",
        "{count} Punkt(e) warten auf Klassifikation.",
        "Points en attente de classement : {count}",
        "Puntos pendientes de clasificar: {count}",
        "Punti in attesa di classificazione: {count}",
    ),
    "last_results": (
        "Latest classifications",
        "Letzte Klassifikationen",
        "Derniers classements",
        "Últimas clasificaciones",
        "Ultime classificazioni",
    ),
    "network_title": (
        "Neural network: binary AND",
        "Neuronales Netz – Binäres AND",
        "Réseau de neurones : ET binaire",
        "Red neuronal: AND binario",
        "Rete neurale: AND binario",
    ),
    "network_intro": (
        "A 2-2-1 network learns the AND function. Train it, load earlier snapshots or set "
        "single weights by hand.",
        "Ein 2-2-1-Netz lernt die AND-Funktion. Trainieren, frühere Snapshots laden oder "
        "einzelne Gewichte von Hand setzen.",
        "Un réseau 2-2-1 apprend la fonction ET. Entraînez-le, chargez d'anciens états ou "
        "réglez des poids à la main.",
        "Una red 2-2-1 aprende la función AND. Entrénala, carga estados anteriores o fija "
        "pesos a mano.",
        "Una rete 2-2-1 impara la funzione AND. Addestrala, carica stati precedenti o imposta "
        "singoli pesi a mano.",
    ),
    "and_rule": (
        "It learns AND: the output is 1 only when both inputs are 1.",
        "Gelernt wird AND: Der Ausgang ist nur dann 1, wenn beide Eingänge 1 sind.",
        "Il apprend le ET : la sortie ne vaut 1 que si les deux entrées valent 1.",
        "Aprende AND: la salida es 1 solo cuando las dos entradas son 1.",
        "Impara l'AND: l'uscita è 1 solo se entrambi gli ingressi sono 1.",
    ),
    "train_network": (
        "Train network",
        "Netz trainieren",
        "Entraîner le réseau",
        "Entrenar la red",
        "Addestra la rete",
    ),
    "reinitialise": (
        "Reinitialise",
        "Neu initialisieren",
        "Réinitialiser",
        "Reinicializar",
        "Reinizializza",
    ),
    "from_current": (
        "Training always starts from the current weights.",
        "Das Training startet immer mit den aktuellen Gewichten.",
        "L'entraînement part toujours des poids actuels.",
        "El entrenamiento parte siempre de los pesos actuales.",
        "L'addestramento parte sempre dai pesi attuali.",
    ),
    "snapshot_slider": (
        "Training snapshot",
        "Trainings-Snapshot",
        "État d'entraînement",
        "Estado del entrenamiento",
        "Stato dell'addestramento",
    ),
    "no_snapshots": (
        "No training history yet. Train the network to see snapshots.",
        "Noch kein Trainingsverlauf vorhanden. Trainiere das Netz, um Snapshots zu sehen.",
        "Pas encore d'historique. Entraînez le réseau pour voir les états.",
        "Aún no hay historial. Entrena la red para ver los estados.",
        "Ancora nessuno storico. Addestra la rete per vedere gli stati.",
    ),
    "manual_weights": (
        "Adjust weights by hand",
        "Gewichte manuell anpassen",
        "Régler les poids à la main",
        "Ajustar pesos a mano",
        "Regola i pesi a mano",
    ),
    "weights": ("Weights", "Gewichte", "Poids", "Pesos", "Pesi"),
    "apply": (
        "Apply weights",
        "Gewichte anwenden",
        "Appliquer les poids",
        "Aplicar pesos",
        "Applica i pesi",
    ),
    "layer_input": ("Input", "Input", "Entrée", "Entrada", "Ingresso"),
    "layer_hidden": ("Hidden", "Hidden", "Cachée", "Oculta", "Nascosto"),
    "layer_output": ("Output", "Output", "Sortie", "Salida", "Uscita"),
    "flow_weights": (
        "Input → hidden: weights and contributions",
        "Input → Hidden: Gewichte und Beiträge",
        "Entrée → cachée : poids et contributions",
        "Entrada → oculta: pesos y contribuciones",
        "Ingresso → nascosto: pesi e contributi",
    ),
    "flow_hidden": (
        "Hidden layer activates",
        "Hidden Layer aktiviert sich",
        "La couche cachée s'active",
        "La capa oculta se activa",
        "Lo strato nascosto si attiva",
    ),
    "flow_sum": (
        "Hidden → output: contributions are summed",
        "Hidden → Output: Beiträge werden aufsummiert",
        "Cachée → sortie : les contributions s'additionnent",
        "Oculta → salida: se suman las contribuciones",
        "Nascosto → uscita: i contributi si sommano",
    ),
    "flow_output": (
        "Output and final prediction",
        "Output und finale Vorhersage",
        "Sortie et prédiction finale",
        "Salida y predicción final",
        "Uscita e previsione finale",
    ),
    "manual": (
        "Manual weights",
        "Manuelle Gewichte",
        "Poids manuels",
        "Pesos manuales",
        "Pesi manuali",
    ),
    "the_network": ("The network", "Das Netz", "Le réseau", "La red", "La rete"),
    "network_legend": (
        "Teal edges are positive weights, red ones negative, and the thicker the edge, the "
        "larger the value. The colour of a node shows how strongly it fires.",
        "Türkise Kanten sind positive Gewichte, rote negative, und je dicker die Kante, desto "
        "größer der Betrag. Die Farbe eines Knotens zeigt, wie stark er feuert.",
        "Les arêtes turquoise sont des poids positifs, les rouges négatifs, et plus l'arête "
        "est épaisse, plus la valeur est grande. La couleur d'un nœud montre son activation.",
        "Las aristas turquesa son pesos positivos y las rojas negativos; cuanto más gruesa, "
        "mayor el valor. El color de un nodo muestra cuánto se activa.",
        "Gli archi turchesi sono pesi positivi, quelli rossi negativi, e più l'arco è spesso, "
        "maggiore è il valore. Il colore di un nodo mostra quanto si attiva.",
    ),
    "current_run": (
        "Current pass",
        "Aktueller Durchlauf",
        "Passage actuel",
        "Pasada actual",
        "Passaggio attuale",
    ),
    "layers": ("Layers", "Schichten", "Couches", "Capas", "Strati"),
    "neuron": ("Neuron", "Neuron", "Neurone", "Neurona", "Neurone"),
    "activation": ("Activation", "Aktivierung", "Activation", "Activación", "Attivazione"),
    "hidden_layer": (
        "Hidden layer",
        "Hidden Layer",
        "Couche cachée",
        "Capa oculta",
        "Strato nascosto",
    ),
    "output_layer": (
        "Output layer",
        "Output Layer",
        "Couche de sortie",
        "Capa de salida",
        "Strato di uscita",
    ),
    "model": ("model", "Modell", "modèle", "modelo", "modello"),
    "no_curve": (
        "No history yet. Train the network to see loss and accuracy.",
        "Noch kein Verlauf. Trainiere das Netz, um Loss und Accuracy zu sehen.",
        "Pas encore d'historique. Entraînez le réseau pour voir l'erreur et la précision.",
        "Aún no hay historial. Entrena la red para ver el error y la precisión.",
        "Ancora nessuno storico. Addestra la rete per vedere errore e accuratezza.",
    ),
    "network_says": (
        "What the network outputs",
        "Was das Netz ausgibt",
        "Ce que le réseau produit",
        "Lo que devuelve la red",
        "Cosa produce la rete",
    ),
    "should_be": (
        "What should come out",
        "Was herauskommen sollte",
        "Ce qu'il faudrait obtenir",
        "Lo que debería salir",
        "Cosa dovrebbe uscire",
    ),
}


def current() -> str:
    """Picks the language for this run and remembers it for the session."""
    wanted = st.query_params.get("lang")
    if wanted in LANGS:
        st.session_state.lang = wanted
    elif "lang" not in st.session_state:
        locale = (getattr(st.context, "locale", None) or "")[:2]
        st.session_state.lang = locale if locale in LANGS else DEFAULT
    return st.session_state.lang


def t(key: str, **values: object) -> str:
    text = STRINGS[key][list(LANGS).index(st.session_state.get("lang", DEFAULT))]
    return text.format(**values) if values else text


def explanation(name: str) -> str:
    lang = st.session_state.get("lang", DEFAULT)
    return (EXPLANATIONS / f"{name}.{lang}.md").read_text(encoding="utf-8")


def _switch() -> None:
    st.session_state.lang = st.session_state.lang_choice
    st.query_params["lang"] = st.session_state.lang_choice


def switcher() -> None:
    """The language menu; also keeps ?lang= in the address across pages."""
    lang = current()
    if st.query_params.get("lang") != lang:
        st.query_params["lang"] = lang
    st.session_state.lang_choice = lang
    with st.container(key="lang_switch"):
        st.selectbox(
            t("language"),
            list(LANGS),
            format_func=LANGS.get,
            key="lang_choice",
            on_change=_switch,
            label_visibility="collapsed",
            width=130,
        )
