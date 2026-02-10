numeros = input()
lista = numeros.split(" ")
if int(lista[0]) < int(lista[1]):
    print(lista[1])
else:
    print(lista[0])