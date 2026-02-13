intervalos = input()
lista = intervalos.split(' ')
intervalo = []
while '' in lista:
    lista.remove('')
intervalo1 = [lista[0], lista[1]]
intervalo2 = [lista[2], lista[3]]
if int(intervalo1[0]) >= int(intervalo2[0]):
    intervalo.append(intervalo1[0])
elif int(intervalo1[0]) < int(intervalo2[0]) and int(intervalo2[0]) >= int(intervalo1[0]):
    intervalo.append(intervalo2[0])
else:
    intervalo.append(' ')
if int(intervalo1[1]) <= int(intervalo2[1]) and int(intervalo1[1]) >= int(intervalo2[0]):
    intervalo.append(intervalo1[1])
elif int(intervalo1[1]) > int(intervalo2[1]) and int(intervalo2[1]) >= int(intervalo1[0]):
    intervalo.append(intervalo2[1])
else:
    intervalo.append(' ')
if intervalo[0] == ' ' or intervalo[1] == ' ':
    salida2 = '[]'
else:
    salida2 = f'[{intervalo[0]},{intervalo[1]}]'
if int(intervalo1[0]) == int(intervalo2[0]) and int(intervalo1[1]) == int(intervalo2[1]):
    salida1 = '='
elif intervalo1[0] >= intervalo2[0] and intervalo1[1] <= intervalo2[1]:
    salida1 = '1'
elif intervalo2[0] >= intervalo1[0] and intervalo2[1] <= intervalo1[1]:
    salida1 = '2'
else:
    salida1 = '?'
print(f'{salida1} , {salida2}')