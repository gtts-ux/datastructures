# Zadanie 5: Konwersja temperatur
# Napisz program, który przekonwertuje temperaturę z Celsjusza na Fahrenheita.
# Program powinien zapytać użytkownika o temperaturę w Celsjuszach,
# przekonwertować ją na liczbę zmiennoprzecinkową, obliczyć wynik i wyświetlić go.

# Twoje rozwiązanie:

print("Proszę, wpisz temperaturę w stopniach Celsjusza:")
celsjusz = float(input())
fahrenheit = (celsjusz * 9/5) + 32
print(f'Temperatura w stopniach Fahrenheita wynosi: {fahrenheit}')