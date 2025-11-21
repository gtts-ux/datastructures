# Zadanie 7: Analiza trzech liczb
# Napisz program, który zapyta użytkownika o trzy liczby zmiennoprzecinkowe
# i wyświetli:
# - największą liczbę
# - najmniejszą liczbę
# - wartość bezwzględną różnicy największej i najmniejszej liczby

# Twoje rozwiązanie:

print("Proszę, wpisz pierwszą liczbę:")
l1 = float(input())
print("Proszę, wpisz drugą liczbę:")
l2 = float(input())
print("Proszę, wpisz trzecią liczbę:")
l3 = float(input())
print("Proszę, wpisz czwartą liczbę:")
l4 = float(input())
max = max(l1, l2, l3, l4)
min = min(l1, l2, l3, l4)
roz = abs(max - min)
print(f'Największa liczba: {max}')
print(f'Najmniejsza liczba: {min}')
print(f'Wartość bezwzględna różnicy: {roz}')