# Zadanie 9: Systemy liczbowe - binarne
# Napisz program, który zapyta użytkownika o liczbę dziesiętną
# i przekonwertuje ją na system binarny.
# Wyświetl wynik.

# Twoje rozwiązanie:

print("Proszę, wpisz liczbę dziesiętną:")
liczba_dziesietna = int(input())
liczba_binarna = bin(liczba_dziesietna)[2:]
print(f'Liczba {liczba_dziesietna} w systemie binarnym to: {liczba_binarna}')