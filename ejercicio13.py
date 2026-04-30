secreto = "gatos"
intentos = 0
palabra_que_se_muestra = ["_","_","_","_","_"]
while intentos < 5:
    letras_en_comun = []
    palabra1 = str(input("Adivina la palabra secreta de 5 letras: "))

    contador1 = 0
    for i in range(5):
        if palabra1[i] in secreto:
            if palabra1[i] == secreto[i]:
                contador1+=1
                palabra_que_se_muestra[i] = palabra1[i]
    
    contador2 = 0
    for letra in palabra1:
        if letra in secreto:
            contador2+=1
            letras_en_comun.append(letra)
    
    if palabra1 != secreto:
        print("Las palabras tienen en común sin importar el orden ", contador2," letras en común.")
        print("Estas son: ", letras_en_comun)
        print("Las palabras que están en la misma posición son ", contador1, ".")
        print(palabra_que_se_muestra)
        intentos+=1
    else:
        print("Adivinaste")
        break
