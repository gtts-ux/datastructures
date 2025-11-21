# Zadanie 10: Systemy liczbowe - hex i oct
# Napisz program, który zapyta użytkownika o liczbę dziesiętną
# i wyświetli jej reprezentację w:
# - systemie szesnastkowym
# - systemie ósemkowym

# Twoje rozwiązanie:

print("Proszę, wpisz liczbę dziesiętną:")
liczba_dziesietna = int(input())
liczba_hex = hex(liczba_dziesietna)[2:]
liczba_oct = oct(liczba_dziesietna)[2:]
print(f'Liczba {liczba_dziesietna} w systemie szesnastkowym to: {liczba_hex}')
print(f'Liczba {liczba_dziesietna} w systemie ósemkowym to: {liczba_oct}')