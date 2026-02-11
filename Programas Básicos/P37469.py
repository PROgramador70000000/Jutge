seconds = input()
horas = int(seconds) // 3600
minutos = (int(seconds) % 3600) // 60
segundos = int(seconds) % 60
print(horas, minutos, segundos)