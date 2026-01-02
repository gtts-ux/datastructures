# Zadanie 23: Sprawdzanie zawartości tekstu
# Napisz program, który zapyta użytkownika o zdanie
# i sprawdzi, czy zawiera ono słowo "Python" (bez względu na wielkość liter).
# Wyświetl True jeśli tak, False jeśli nie.

# Twoje rozwiązanie:

zdanie = input("Podaj zdanie: ")

print("python" in zdanie.lower())
