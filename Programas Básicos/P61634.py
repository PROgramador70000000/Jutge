año = input()
if int(año) % 4 == 0 and int(año) % 100 != 0 or int(año) % 400 == 0:
    print("YES")
else:
    print("NO")