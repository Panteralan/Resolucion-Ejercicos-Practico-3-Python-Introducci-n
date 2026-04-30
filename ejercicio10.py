'''
Pseudocódigo del ejercicio 10
Parte a)
1 - Armamos dos listas de tipo str, donde el usuario ingresara palabras de 5 letras.
2 - Creamos un contador de tipo entero.
3 - Creamos un bucle for que recorra todas las letras de la palabra 1 y 
    si estas letras estan dentro de la palabra 2
        le sumamos uno al contador que creamos.
4 - Al final imprimimos el mensaje correspondiente

Parte b)
1 - Armamos dos listas de tipo str, donde el usuario ingresara palabras de 5 letras.
2 - Creamos un contador de tipo entero.
3 - Creamos un bucle for con rango para hacer lo siguiente:
    si en cada uno de los casilleros de palabra1 y palabra2, tienen la misma letra
        le sumamos 1 al contador
    en caso contrario
        no hacemos nada :)
4 - Al final imprimimos el mensaje correspondiente
'''
# Código parte c del ejercicio 10
palabra1 = str(input("Ingrese una palabra de 5 letras: "))
palabra2 = str(input("Ingrese otra palabra de 5 letras: "))
contador1 = 0
contador2 = 0
# ACA HACEMOS LO MISMO QUE EN EL EJERCICIO ANTERIOR
for letras in palabra1:
    if letras in palabra2:
        contador1 +=1
'''ACA NOS IMPORTA LA POISICION DE LAS LETRAS, POR LO QUE USAMOS EL RANGE Y RECORREMOS 
CADA UNO DE LOS CASILLEROS DE LAS LISTAS'''
for letras in range(5):
    if palabra1[letras] == palabra2[letras]:
        contador2 +=1
print(f"La cantidad de letras de ambas palabras que no están en la misma posición son: {contador1}.")
print(f"La cantidad de letras de ambas palabras que están en la misma posición son: {contador2}.")