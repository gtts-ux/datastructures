# Zadanie 14: Listy - operacje
# Napisz program, który utworzy listę z liczbami [10, 20, 30]
# następnie:
# - doda nową liczbę 40 na koniec
# - wstawi liczbę 15 na pozycję 1
# - usunie liczbę 20
# - wyświetli końcową listę i jej długość

# Twoje rozwiązanie:

liczby = [10, 20, 30]

liczby.append(40)
liczby.insert(1, 15)
liczby.remove(20)

print(liczby)
print(len(liczby))
