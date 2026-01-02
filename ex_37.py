# Zadanie 37: Zagnieżdżone struktury
# Napisz program, który utworzy listę uczniów, gdzie każdy uczeń to słownik:
# [
#     {"imie": "Anna", "wiek": 15},
#     {"imie": "Bartek", "wiek": 16},
#     {"imie": "Cecylia", "wiek": 15}
# ]
# Wyświetl imię drugiego ucznia oraz wiek pierwszego ucznia.

# Twoje rozwiązanie:
uczniowie = [
    {"imie": "Anna", "wiek": 15},
    {"imie": "Bartek", "wiek": 16},
    {"imie": "Cecylia", "wiek": 15}
]

print(uczniowie[1]["imie"])
print(uczniowie[0]["wiek"])