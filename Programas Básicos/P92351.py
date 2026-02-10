numeros = input()
lista = numeros.split(" ")
a = int(lista[0])
b = int(lista[1])
if b > 0:
    print(a // b, a % b)