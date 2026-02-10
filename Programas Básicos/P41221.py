numeros = input()
lista = numeros.split(" ")
while "" in lista:
    lista.remove("")
while len(lista) < 3:
    extra = input()
    lista.append(extra)
    while "" in lista:
        lista.remove("")
suma = int(lista[0]) + int(lista[1]) + int(lista[2])
print(suma)