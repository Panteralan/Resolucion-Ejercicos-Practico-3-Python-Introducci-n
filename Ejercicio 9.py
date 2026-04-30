'''
Pseudocódigo para el ejercicio

1- Creamos una variable de tipo str, llamándola palabra1 y la guardamos.
2- Creamos una segunda variable de tipo str, llamándola palabra2 y la guardamos.
3- Craemos una lista que guarde las letras donde palabra2 y palabra1 hagan match.
4- Creaemos un contador para que guarde cuantas son las letras que coinciden.
4- Creamos un bucle de repetición que recorra ambas palabras,
    si letras de la palabra2 estan en palabra1
        guardamos esas letras en la lista
5- Si el tamaño de la lista nueva es 0
        imprimimos el número 0
    sino
        imprimimos esas letras con el mensaje correspondiente
'''

# Código del ejercicio 9

palabra1 = str(input("Ingrese una palabra de 5 letras: "))
palabra2 = str(input("Ingrese otra palabra de 5 letras: "))
lista_nueva = []
contador = 0
for letra in palabra2:
    if letra in palabra1:
        lista_nueva.append(letra)
        contador += 1
if len(lista_nueva) == 0:
    print("0")
else:
    print(f"La palabra 2 contiene las letras {lista_nueva} que están en la palabra 1, siendo {contador} letras en total")