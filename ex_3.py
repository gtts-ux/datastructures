# Zadanie 3: Kalkulator prostokąta
# Napisz program, który obliczy pole i obwód prostokąta.
# Program powinien zapytać użytkownika o długość i szerokość (liczby typu float).

# Twoje rozwiązanie:

print("Proszę, wpisz długość prostokąta:")
dlugosc = float(input())
print("Proszę, wpisz szerokość prostokąta:")
szerokosc = float(input())
pole = dlugosc * szerokosc
obwod = 2 * (dlugosc + szerokosc)
print(f'Pole prostokąta wynosi: {pole}')
print(f'Obwód prostokąta wynosi: {obwod}')