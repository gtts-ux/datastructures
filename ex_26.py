# Zadanie 26: Dzielenie stringa
# Napisz program, który zapyta użytkownika o zdanie
# i podzieli je na listę słów.
# Wyświetl listę słów oraz liczbę słów w zdaniu.

# Twoje rozwiązanie:

zdanie = input("Podaj zdanie: ")

slowa = zdanie.split()
print(slowa)
print(len(slowa))