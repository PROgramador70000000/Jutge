numeros = input()
lista = numeros.split(" ")
if int(lista[0]) > int(lista[1]):
    if int(lista[0]) > int(lista[2]):
        print(lista[0])
    else:
        print(lista[2])
else:
    if int(lista[1]) > int(lista[2]):
        print(lista[1])
    else:
        print(lista[2])