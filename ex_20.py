# Zadanie 20: Mix typów złożonych
# Napisz program, który utworzy słownik z informacjami o filmie:
# - tytuł (string)
# - rok (liczba całkowita)
# - gatunki (lista stringów, np. ["akcja", "sci-fi"])
# - oceny (krotka z 3 ocenami, np. (8, 9, 7))
# Wyświetl:
# - wszystkie informacje o filmie
# - pierwszy gatunek z listy
# - średnią ocen

# Twoje rozwiązanie:

film = {
    "tytul": "IT",
    "rok": 2017,
    "gatunki": ["Horror", "sci-fi"],
    "oceny": (7, 9, 10)
}

print(film)
print(film["gatunki"][0])
print(sum(film["oceny"]) / len(film["oceny"]))