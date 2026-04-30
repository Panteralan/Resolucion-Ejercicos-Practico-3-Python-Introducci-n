# Pedimos una palabra al usuario
palabra = input("Ingresá una palabrá: ")

# Inicializamos el contador de vocales
contador = 0

# Lista de vocales
vocales = ["a", "e","i","o","u"] # Manera 1
# vocales = "aeiou" # Manera 2

# Recorremos cada letra de la palabra
for letra in palabra:
    if letra.lower() in vocales:
        contador += 1

# Mostramos el resultado
print("La palabra tiene ", contador," vocales.")