# Zadanie 36: Słownik - dostęp do elementów
# Napisz program, który utworzy słownik z ocenami uczniów:
# {"Anna": 5, "Bartek": 4, "Cecylia": 5, "Damian": 3}
# Następnie:
# - wyświetli ocenę Anny
# - wyświetli ocenę Bartka
# - sprawdzi, czy w słowniku jest klucz "Ewa"
# - wyświetli liczbę uczniów w słowniku

# Twoje rozwiązanie:
oceny = {"Anna": 5, "Bartek": 4, "Cecylia": 5, "Damian": 3}

print(oceny["Anna"])
print(oceny["Bartek"])
print("Ewa" in oceny)
print(len(oceny))
