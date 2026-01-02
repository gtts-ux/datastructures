# Zadanie 35: Słownik - liczenie wystąpień
# Napisz program, który utworzy słownik reprezentujący magazyn:
# {"jabłka": 50, "banany": 30, "pomarańcze": 25}
# Zapyta użytkownika o nazwę owocu i wyświetli jego ilość.
# Jeśli owocu nie ma w magazynie, wyświetl komunikat "Brak w magazynie".

# Twoje rozwiązanie:

magazyn = {"jabłka": 50, "banany": 30, "pomarańcze": 25}

owoc = input("Podaj owoc: ")
print(magazyn.get(owoc, "Brak w magazynie"))