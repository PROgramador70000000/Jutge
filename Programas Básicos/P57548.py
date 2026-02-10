numeros = input()
lista = numeros.split(" ")
if not len(lista) == 2:
    extra = input()
    lista.append(extra)
suma = int(lista[0]) + int(lista[1])
print(suma)