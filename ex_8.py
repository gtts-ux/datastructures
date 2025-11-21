# Zadanie 8: Operacje na liczbach
# Napisz program, który zapyta użytkownika o liczbę zmiennoprzecinkową
# i wyświetli:
# - liczbę zaokrągloną do 2 miejsc po przecinku
# - liczbę zaokrągloną w dół (część całkowitą)
# - liczbę podniesioną do potęgi 2

# Twoje rozwiązanie:

print("Proszę, wpisz liczbę zmiennoprzecinkową:")
liczba = float(input())
zaokraglona = round(liczba, 2)
zaokraglona_w_dol = int(liczba)
potega_2 = liczba ** 2
print(f'Liczba zaokrąglona do 2 miejsc po przecinku: {zaokraglona}')
print(f'Liczba zaokrąglona w dół (część całkowita): {zaokraglona_w_dol}')
print(f'Liczba podniesiona do potęgi 2: {potega_2}')