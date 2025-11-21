# Zadanie 11: Operatory arytmetyczne
# Napisz program, który zapyta użytkownika o dwie liczby
# i wyświetli wyniki następujących operacji:
# - dodawanie
# - odejmowanie
# - mnożenie
# - dzielenie
# - dzielenie całkowite
# - reszta z dzielenia

# Twoje rozwiązanie:

print("Proszę, wpisz pierwszą liczbę:")
liczba1 = float(input())
print("Proszę, wpisz drugą liczbę:")
liczba2 = float(input())
dodawanie = liczba1 + liczba2
odejmowanie = liczba1 - liczba2
mnozenie = liczba1 * liczba2
dzielenie = liczba1 / liczba2
dzielenie_calkowite = liczba1 // liczba2
reszta_z_dzielenia = liczba1 % liczba2
print(f'Dodawanie: {dodawanie}')
print(f'Odejmowanie: {odejmowanie}')
print(f'Mnożenie: {mnozenie}')
print(f'Dzielenie: {dzielenie}')
print(f'Dzielenie całkowite: {dzielenie_calkowite}')
print(f'Reszta z dzielenia: {reszta_z_dzielenia}')