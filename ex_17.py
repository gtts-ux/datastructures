# Zadanie 17: Krotki (tuple)
# Napisz program, który utworzy krotkę z dniami tygodnia
# (co najmniej 3 dni) i wyświetli:
# - całą krotkę
# - drugi dzień
# - długość krotki
# Spróbuj zmienić pierwszy element krotki - co się stanie?

# Twoje rozwiązanie:

dni = ("poniedziałek", "wtorek", "środa")

print(dni)
print(dni[1])
print(len(dni))

try:
    dni[0] = "niedziela"
except TypeError as e:
    print(e)