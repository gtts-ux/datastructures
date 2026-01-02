# Zadanie 16: Słowniki - operacje
# Napisz program, który utworzy słownik z ocenami: {"matematyka": 5, "polski": 4}
# następnie:
# - doda nowy przedmiot "angielski" z oceną 5
# - zmieni ocenę z polskiego na 5
# - wyświetli wszystkie klucze słownika
# - wyświetli wszystkie wartości

# Twoje rozwiązanie:

oceny = {"matematyka": 5, "polski": 4}

oceny["angielski"] = 5
oceny["polski"] = 5

print(oceny.keys())
print(oceny.values())
