# Zadanie 19: Zbiory - usuwanie duplikatów
# Napisz program, który utworzy listę z powtarzającymi się elementami,
# np. [1, 2, 2, 3, 3, 3, 4, 5, 5]
# Przekonwertuj listę na zbiór, aby usunąć duplikaty,
# a następnie z powrotem na listę.
# Wyświetl oryginalną listę, zbiór i końcową listę bez duplikatów.

# Twoje rozwiązanie:

lista = [1, 2, 2, 3, 3, 3, 4, 5, 5]

zbior = set(lista)
lista_bez_duplikatow = list(zbior)

print(lista)
print(zbior)
print(lista_bez_duplikatow)
