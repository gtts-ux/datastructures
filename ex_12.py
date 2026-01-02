# Zadanie 12: Operatory porównania i logiczne
# Napisz program, który zapyta użytkownika o dwie liczby całkowite
# i sprawdzi:
# - czy pierwsza liczba jest większa od drugiej
# - czy liczby są równe
# - czy pierwsza liczba jest parzysta ORAZ druga jest nieparzysta
# - czy którakolwiek z liczb jest większa niż 100

# Twoje rozwiązanie:

a = int(input("Podaj pierwszą liczbę całkowitą: "))
b = int(input("Podaj drugą liczbę całkowitą: "))

print(a > b)
print(a == b)
print(a % 2 == 0 and b % 2 != 0)
print(a > 100 or b > 100)