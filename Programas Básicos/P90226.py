palabras = input()
lista = palabras.split(" ")
lista_orden = sorted(lista, reverse = True)
if lista[0] == lista[1]:
    print(f"{lista[0]} = {lista[1]}")
elif lista_orden.index(lista[0]) == 0:
    print(f"{lista[0]} > {lista[1]}")
else:
    print(f"{lista[0]} < {lista[1]}")