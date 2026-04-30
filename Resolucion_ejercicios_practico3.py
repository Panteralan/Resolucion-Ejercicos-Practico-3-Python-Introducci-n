# Ejercicio 1
lado = int(input("Ingrese el lado del rectángulo: "))
ancho = int(input("Ingreese el ancho del rectángulo: "))
area = lado*ancho
print("El área del rectángulo dado los datos ingresados por el usaurio es: ", area)

# Ejercicio 2
numero = int(input("Ingrese un número entero: "))
if numero > 10:
    print("El número ingresado por el usuario es mayor a 10.")
elif numero == 10:
    print("El número ingresado es igual a 10.")
else:
    print("El número ingresado por el usuario es menor a 10.")

# Ejercicio 3
numero = int(input("Ingrese un número entero: "))
if numero >= 0:
    print("El número ingresado por el usuario es positivo.")
    # Recordar que los números positivos comienzan a partir del 0
else:
    print("El númeero ingresado por el usuario en negativo.")

# Ejercicio 4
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

# Ejercicio 5
numero = int(input("Ingrese un número entero: "))
if (numero % 2) == 0:
    print("El número ingresado por el usuario es par.")
else:
    print("El número ingresado por el usuario es impar.")

# Ejercicio 6
lista_de_numeros = []
for i in range(5):
    numero = int(input(f"Ingresa numero {i} de la lista_de_numeros: "))
    lista_de_numeros.append(numero)
print("La lista de números ingresada por el usuario fue: ",lista_de_numeros)
print("El promedio de estos 5 elementos es: ",sum(lista_de_numeros)/len(lista_de_numeros))
# sum calcula la suma directa de cada uno de los elementos de una lista en especifico.

# Ejercicio 7
edad = int(input("Ingrese la su edad: "))
if edad >= 18:
    print("Eres mayor de edad.")
else:
    print("Eres menor de edad.")

# Ejercicio 8
frase = str(input("Ingrese una oración o una cadena de caracteres: "))
palabra_no_valida = " "
contador = 0
for caracteres in frase:
    if caracteres not in palabra_no_valida:
        contador +=1
print("La frase ingresada por el usuario contiene ",contador, " caracteres.")
