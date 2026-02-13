intervalos = input()
lista = intervalos.split(' ')
while '' in lista:
    lista.remove('')
intervalo1 = [lista[0], lista[1]]
intervalo2 = [lista[2], lista[3]]
if int(intervalo1[0]) == int(intervalo2[0]) and int(intervalo1[1]) == int(intervalo2[1]):
    print('=')
elif intervalo1[0] >= intervalo2[0] and intervalo1[1] <= intervalo2[1]:
    print('1')
elif intervalo2[0] >= intervalo1[0] and intervalo2[1] <= intervalo1[1]:
    print('2')
else:
    print('?')