lista_de_numeros = [2,3,4,5,1] # Números fijos en el dentro del código
print("Tenemos la siguiente lista de números: ", lista_de_numeros)
resultado = 0 # Resultado guardara la suma de dichos números
# recorremos la lista con un for desde su primera posicion hata la última

# con un bucle for
for i in range(5):
    resultado = resultado + lista_de_numeros[i]
print("El resultado de sumar todos los números de la lista es: ")
print(resultado)

# con un bucle while
posicion = 0 # Definimos la primera posicion de la lista de números
suma = 0 # Definimos la variable entera suma, que guardara los resultados
while posicion < 5:
    suma = suma + lista_de_numeros[posicion]
    posicion+=1

print("El resultado de sumar todos los números de la lista es: ")
print(suma)

