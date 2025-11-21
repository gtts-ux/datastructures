# Zadanie 6: Konwersja typów
# Napisz program, który:
# 1. Zapyta użytkownika o liczbę całkowitą
# 2. Przekonwertuje ją na liczbę całkowitą
# 3. Przekonwertuje wynik na liczbę zmiennoprzecinkową
# 4. Wyświetli wynik i jego typ

# Twoje rozwiązanie:

print("Proszę, wpisz liczbę całkowitą:")
liczba_calkowita = int(input())
liczba_zmiennoprzecinkowa = float(liczba_calkowita)
print(f'Wynik konwersji to: {liczba_zmiennoprzecinkowa}, a jego typ to: {type(liczba_zmiennoprzecinkowa)}')