numero = input()
import math
if float(numero) >= 0:
    previo = f'{math.floor(float(numero))} {math.ceil(float(numero))}'
decimal = float(numero) - math.floor(float(numero))
if decimal == 0.5:
    redondeo = int(float(numero) + 0.5)
else:
    redondeo = int(round(float(numero)))
print(f'{previo} {redondeo}')
