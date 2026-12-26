k vecinos más cercanos no entrena. No hay pesos, ni modelo, ni nada entre los datos y la
predicción: los puntos de entrenamiento *son* el modelo. Cuando llega un punto nuevo, el
método mide la distancia a todos los puntos conocidos, toma los k más próximos y adopta la
clase más frecuente entre ellos.

Todo depende, por tanto, de k. Un k de 1 copia sin más al vecino más cercano, lo que
convierte cada valor atípico en ley. Un k muy grande promedia tan lejos en la nube que al
final gana siempre la clase mayor, esté donde esté el punto nuevo. Con k par puede haber
empates, y esta implementación los resuelve sin más a favor de la clase A: una razón para
elegir un k impar.

El precio de no entrenar: cada predicción tiene que calcular de nuevo todas las distancias.
Con diez puntos no se nota, con diez millones sí.
