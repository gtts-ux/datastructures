# Zadanie 32: Slicing - wycinki list
# Napisz program, który utworzy listę z liczbami od 0 do 9: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# i wyświetli:
# - pierwsze 3 elementy
# - ostatnie 3 elementy
# - elementy od indeksu 3 do 7
# - co drugi element

# Twoje rozwiązanie:

lista = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(lista[:3])
print(lista[-3:])
print(lista[3:8])
print(lista[::2])