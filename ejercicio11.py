'''
Pseudocódigo del ejercicio 11
Parte a)
1 - Armamos dos listas de tipo str, donde el usuario ingresara palabras de 5 letras.
2 - Creamos una lista que guarde estas letras que coinciden en las mismas posiciónes
3 - Creamos un contador de tipo entero.
4 - Creamos un bucle for con rango para hacer lo siguiente:
    si en cada uno de los casilleros de palabra1 y palabra2, tienen la misma letra
        le sumamos 1 al contador
        agregamos esa letra en la lista
    en caso contrario
        no hacemos nada :)
5 - Al final imprimimos el mensaje correspondiente

Parte b)
1 - Armamos dos listas de tipo str, donde el usuario ingresara palabras de 5 letras.
2 - Creamos un contador de tipo entero.
3 - Creamos una lista que guardara estas letras que no estarán en la misma posición
4 - Creamos un bucle for que recorra todas las letras de la palabra 1 y 
    si estas letras estan dentro de la palabra 2 y
        si estas letras no estan dentro de la lista de la parte a)
            le sumamos uno al contador que creamos
            agregamos estas letras a la lista correspondiente
4 - Al final imprimimos el mensaje correspondiente

'''
# Código ejercicio 11
palabra1 = str(input("Ingrese una palabra de 5 letras: "))
palabra2 = str(input("Ingrese otra palabra de 5 letras: "))
contador = 0
letras_en_diferente_posicion = []
letras_en_igual_posicion = []

'''ACA NOS IMPORTA LA POISICION DE LAS LETRAS, POR LO QUE USAMOS EL RANGE Y RECORREMOS 
CADA UNO DE LOS CASILLEROS DE LAS LISTAS'''
for letras in range(5):
    if palabra1[letras] == palabra2[letras]:
        letras_en_igual_posicion.append(palabra1[letras])
# ACA HACEMOS LO MISMO QUE EN EL EJERCICIO ANTERIOR
for letras in palabra1:
    if letras in palabra2:
        if letras not in letras_en_igual_posicion:
            letras_en_diferente_posicion.append(letras)
            contador +=1

print(f"Las letras que se encuentran en la misma posición son {letras_en_igual_posicion}.")
print(f"Tenemos {contador} letras en diferentes posiciones, siendo estas {letras_en_diferente_posicion}.")