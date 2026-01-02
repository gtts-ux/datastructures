# Zadanie 27: Wartość bezwzględna i potęgowanie
# Napisz program, który zapyta użytkownika o liczbę (może być ujemna).
# Wyświetl:
# - wartość bezwzględną tej liczby
# - liczbę podniesioną do potęgi 3
# - pierwiastek kwadratowy z wartości bezwzględnej

# Twoje rozwiązanie:

import math

liczba = float(input("Podaj liczbę: "))

print(abs(liczba))
print(liczba ** 3)
print(math.sqrt(abs(liczba)))
