intervalos = input()
interseccion = []
lista = intervalos.split(" ")
while "" in lista:
    lista.remove("")
intervalo1 = [lista[0], lista[1]]
intervalo2 = [lista[2], lista[3]]

if intervalo1[0] == intervalo2[0]:
        interseccion.append(intervalo1[0])
elif intervalo1[0] > intervalo2[0]:
        interseccion.append(intervalo1[0])
else:
        interseccion.append("")

if intervalo1[1] == intervalo2[1]:
    interseccion.append(intervalo1[1])
    
elif intervalo1[1] < intervalo2[1]:
    interseccion.append(intervalo1[1])
else:    
    interseccion.append(intervalo2[1])

for i in range(len(interseccion)):
      while " " in interseccion[i]:
            interseccion[i] = interseccion[i].replace(" ", "")

if interseccion[0] == "" or interseccion[1] == "":
    salida = "[]"
else: 
    salida = f"[{interseccion[0]},{interseccion[1]}]"
print(salida)
    