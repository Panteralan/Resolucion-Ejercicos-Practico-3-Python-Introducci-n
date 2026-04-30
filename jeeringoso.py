# Lista de palabras a convertir
lista_de_palabras = ["gato", "mesa", "perro", "amigo", "computadora"]

# Lista de vocales
vocales = ["a", "e", "i", "o", "u"]

# Creamos una nueva lista para almacenar las palabras en jeringoso
palabras_en_jeringoso = []

for palabra in lista_de_palabras:
    nueva_palabra = ""

    for letra in palabra:
        if letra in vocales:
            nueva_palabra += letra + "p" + letra
        else:
            nueva_palabra += letra

    palabras_en_jeringoso.append(nueva_palabra)

# Mostramos la lista convertida
print(palabras_en_jeringoso)



