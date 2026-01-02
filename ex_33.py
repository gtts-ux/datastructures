# Zadanie 33: Sprawdzanie występowania w liście
# Napisz program, który utworzy listę z kolorami ["czerwony", "zielony", "niebieski", "żółty"]
# następnie zapyta użytkownika o kolor i sprawdzi, czy ten kolor jest na liście.
# Wyświetl True lub False.

# Twoje rozwiązanie:

kolory = ["czerwony", "zielony", "niebieski", "żółty"]

kolor = input("Podaj kolor: ")
print(kolor in kolory)
