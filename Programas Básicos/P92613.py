numero = input()
import math
if float(numero) >= 0:
    print(math.floor(float(numero)), math.ceil(float(numero)), round(float(numero) + 0.01))
