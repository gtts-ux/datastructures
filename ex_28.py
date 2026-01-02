# Zadanie 28: Średnia arytmetyczna
# Napisz program, który zapyta użytkownika o 4 liczby
# i obliczy ich średnią arytmetyczną.
# Wyświetl wynik zaokrąglony do 2 miejsc po przecinku.

# Twoje rozwiązanie:

a = float(input("Podaj pierwszą liczbę: "))
b = float(input("Podaj drugą liczbę: "))
c = float(input("Podaj trzecią liczbę: "))
d = float(input("Podaj czwartą liczbę: "))

srednia = (a + b + c + d) / 4
print(round(srednia, 2))