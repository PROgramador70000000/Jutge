hora = input()
lista = hora.split(' ')
lista[2] = str(int(lista[2]) + 1)
if int(lista[2]) == 60:
    lista[2] = '0'
    lista[1] = str(int(lista[1]) + 1)
if int(lista[1]) == 60:
    lista[1] = '0'
    lista[0] = str(int(lista[0]) + 1)
if int(lista[0]) == 24:
    lista[0] = '0'
if len(lista[0]) == 1:
    lista[0] = '0' + lista[0]
if len(lista[1]) == 1:
    lista[1] = '0' + lista[1]
if len(lista[2]) == 1:
    lista[2] = '0' + lista[2]
print(f"{lista[0]}:{lista[1]}:{lista[2]}")