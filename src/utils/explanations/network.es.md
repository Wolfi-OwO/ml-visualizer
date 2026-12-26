La red tiene dos entradas, dos neuronas ocultas y una salida, todas con activación
sigmoide. Se entrena con la tabla de verdad completa de AND, es decir, con solo cuatro
ejemplos: un conjunto de datos que cabe en una línea.

Cada pasada es igual: los cuatro ejemplos atraviesan la red hacia delante, la entropía
cruzada binaria mide cuánto se desvían las salidas y la retropropagación empuja cada peso
un poco en la dirección que reduce el error. Eso por el número de épocas, y la curva de
error cae.

Lo interesante es que la precisión salta al 100 % mucho antes de que el error se acerque a
cero. En cuanto las cuatro salidas están en el lado correcto de 0,5, la tabla de verdad es
correcta; si la red devuelve 0,51 o 0,99 solo lo nota el error. Por eso se sigue
entrenando aunque todo parezca ya bien.

Se guarda un estado por época, así que puedes retroceder en el historial, y el control de
flujo de la señal muestra qué circula y hacia dónde. Si quieres ver qué ha encontrado el
entrenamiento, fija tú los pesos en modo manual y compara.
