temperatura = input()
if int(temperatura) > 30:
    print("it's hot")
elif int(temperatura) < 10:
    print("it's cold")
else:
    print("it's ok")

if int(temperatura) >= 100:
    print("water would boil")
if int(temperatura) <= 0:
    print("water would freeze")