# Zadanie 21: Łączenie stringów
# Napisz program, który zapyta użytkownika o imię i nazwisko (dwa oddzielne pytania)
# i połączy je w pełne nazwisko z spacją pomiędzy.
# Następnie wyświetl pełne nazwisko oraz jego długość.

# Twoje rozwiązanie:

imie = input("Podaj imię: ")
nazwisko = input("Podaj nazwisko: ")

pelne_nazwisko = imie + " " + nazwisko

print(pelne_nazwisko)
print(len(pelne_nazwisko))
