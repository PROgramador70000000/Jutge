dinero = input()
lista = dinero.split(' ')
dinero = lista[0]
print(f"Banknotes of 500 euros: {int(dinero) // 500}")
dinero = int(dinero) % 500
print(f"Banknotes of 200 euros: {int(dinero) // 200}")
dinero = int(dinero) % 200
print(f"Banknotes of 100 euros: {int(dinero) // 100}")
dinero = int(dinero) % 100
print(f"Banknotes of 50 euros: {int(dinero) // 50}")
dinero = int(dinero) % 50
print(f"Banknotes of 20 euros: {int(dinero) // 20}")
dinero = int(dinero) % 20
print(f"Banknotes of 10 euros: {int(dinero) // 10}")
dinero = int(dinero) % 10
print(f"Banknotes of 5 euros: {int(dinero) // 5}")
dinero = int(dinero) % 5
print(f"Coins of 2 euros: {int(dinero) // 2}")
dinero = int(dinero) % 2
print(f"Coins of 1 euro: {int(dinero)}")
print(f"Coins of 50 cents: {int(lista[1]) // 50}")
lista[1] = int(lista[1]) % 50
print(f"Coins of 20 cents: {int(lista[1]) // 20}")
lista[1] = int(lista[1]) % 20
print(f"Coins of 10 cents: {int(lista[1]) // 10}")
lista[1] = int(lista[1]) % 10
print(f"Coins of 5 cents: {int(lista[1]) // 5}")
lista[1] = int(lista[1]) % 5
print(f"Coins of 2 cents: {int(lista[1]) // 2}")
lista[1] = int(lista[1]) % 2
print(f"Coins of 1 cent: {int(lista[1])}")
