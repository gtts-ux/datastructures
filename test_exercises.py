"""
Testy dla zadań z Pythona - Struktury Danych
Uruchom: pytest test_exercises.py -v
"""

import pytest
from io import StringIO
from unittest.mock import patch


# Test dla ex_1.py
def test_ex_1():
    """Test zadania 1: Przywitanie"""
    with patch('builtins.input', return_value='Anna'):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_1.py').read())
            output = fake_out.getvalue()
            assert 'Anna' in output


# Test dla ex_2.py
def test_ex_2():
    """Test zadania 2: Liczenie długości tekstu"""
    with patch('builtins.input', return_value='Testowe zdanie'):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_2.py').read())
            output = fake_out.getvalue()
            assert '15' in output or 'piętnaście' in output.lower()


# Test dla ex_3.py
def test_ex_3():
    """Test zadania 3: Kalkulator prostokąta"""
    inputs = iter(['5.0', '3.0'])
    with patch('builtins.input', lambda _: next(inputs)):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_3.py').read())
            output = fake_out.getvalue()
            # Pole = 15.0, Obwód = 16.0
            assert '15' in output and '16' in output


# Test dla ex_4.py
def test_ex_4():
    """Test zadania 4: Sprawdzanie pełnoletności"""
    # Test dla pełnoletniej osoby
    with patch('builtins.input', return_value='20'):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_4.py').read())
            output = fake_out.getvalue()
            assert 'True' in output or 'true' in output.lower()


# Test dla ex_5.py
def test_ex_5():
    """Test zadania 5: Konwersja temperatur"""
    with patch('builtins.input', return_value='0'):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_5.py').read())
            output = fake_out.getvalue()
            # 0°C = 32°F
            assert '32' in output


# Test dla ex_6.py
def test_ex_6():
    """Test zadania 6: Konwersja typów"""
    with patch('builtins.input', return_value='42'):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_6.py').read())
            output = fake_out.getvalue()
            assert 'float' in output.lower()


# Test dla ex_7.py
def test_ex_7():
    """Test zadania 7: Analiza trzech liczb"""
    inputs = iter(['10.5', '5.2', '8.7'])
    with patch('builtins.input', lambda _: next(inputs)):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_7.py').read())
            output = fake_out.getvalue()
            # Max = 10.5, Min = 5.2, różnica = 5.3
            assert '10.5' in output and '5.2' in output


# Test dla ex_8.py
def test_ex_8():
    """Test zadania 8: Operacje na liczbach"""
    with patch('builtins.input', return_value='3.456'):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_8.py').read())
            output = fake_out.getvalue()
            # Zaokrąglone: 3.46, całkowite: 3, potęga: ~11.93
            assert '3.46' in output or '3,46' in output


# Test dla ex_9.py
def test_ex_9():
    """Test zadania 9: Systemy liczbowe - binarne"""
    with patch('builtins.input', return_value='10'):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_9.py').read())
            output = fake_out.getvalue()
            # 10 = 0b1010
            assert '1010' in output


# Test dla ex_10.py
def test_ex_10():
    """Test zadania 10: Systemy liczbowe - hex i oct"""
    with patch('builtins.input', return_value='16'):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_10.py').read())
            output = fake_out.getvalue()
            # 16 = 0x10, 0o20
            assert ('10' in output or 'x10' in output) and ('20' in output or 'o20' in output)


# Test dla ex_11.py
def test_ex_11():
    """Test zadania 11: Operatory arytmetyczne"""
    inputs = iter(['10', '3'])
    with patch('builtins.input', lambda _: next(inputs)):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_11.py').read())
            output = fake_out.getvalue()
            # Wyniki: 13, 7, 30, 3.333..., 3, 1
            assert '13' in output and '30' in output


# Test dla ex_12.py
def test_ex_12():
    """Test zadania 12: Operatory porównania i logiczne"""
    inputs = iter(['10', '5'])
    with patch('builtins.input', lambda _: next(inputs)):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_12.py').read())
            output = fake_out.getvalue()
            # 10 > 5 = True
            assert 'True' in output or 'true' in output.lower()


# Test dla ex_13.py
def test_ex_13():
    """Test zadania 13: Listy - podstawy"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_13.py').read())
        output = fake_out.getvalue()
        # Sprawdź czy są 5 owoców
        assert '5' in output


# Test dla ex_14.py
def test_ex_14():
    """Test zadania 14: Listy - operacje"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_14.py').read())
        output = fake_out.getvalue()
        # Końcowa lista powinna mieć: [10, 15, 30, 40]
        assert '15' in output and '40' in output


# Test dla ex_15.py
def test_ex_15():
    """Test zadania 15: Słowniki - podstawy"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_15.py').read())
        output = fake_out.getvalue()
        # Powinno zawierać informacje o uczniu
        assert len(output) > 0


# Test dla ex_16.py
def test_ex_16():
    """Test zadania 16: Słowniki - operacje"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_16.py').read())
        output = fake_out.getvalue()
        # Powinno zawierać klucze i wartości
        assert 'matematyka' in output or 'polski' in output or 'angielski' in output


# Test dla ex_17.py
def test_ex_17():
    """Test zadania 17: Krotki"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_17.py').read())
        output = fake_out.getvalue()
        # Powinno zawierać długość i drugi dzień
        assert '3' in output or 'trzy' in output.lower()


# Test dla ex_18.py
def test_ex_18():
    """Test zadania 18: Zbiory"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_18.py').read())
        output = fake_out.getvalue()
        # Suma {1,2,3,4,5,6,7,8}, przecięcie {4,5}, różnica {1,2,3}
        assert '4' in output and '5' in output


# Test dla ex_19.py
def test_ex_19():
    """Test zadania 19: Zbiory - usuwanie duplikatów"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_19.py').read())
        output = fake_out.getvalue()
        # Powinno pokazać duplikaty usunięte
        assert len(output) > 0


# Test dla ex_20.py
def test_ex_20():
    """Test zadania 20: Mix typów złożonych"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_20.py').read())
        output = fake_out.getvalue()
        # Średnia ocen (8, 9, 7) = 8.0
        assert '8' in output


# Test dla ex_21.py
def test_ex_21():
    """Test zadania 21: Łączenie stringów"""
    inputs = iter(['Jan', 'Kowalski'])
    with patch('builtins.input', lambda _: next(inputs)):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_21.py').read())
            output = fake_out.getvalue()
            assert 'Jan' in output and 'Kowalski' in output


# Test dla ex_22.py
def test_ex_22():
    """Test zadania 22: Wielkie i małe litery"""
    with patch('builtins.input', return_value='Python'):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_22.py').read())
            output = fake_out.getvalue()
            assert 'PYTHON' in output and 'python' in output


# Test dla ex_23.py
def test_ex_23():
    """Test zadania 23: Sprawdzanie zawartości tekstu"""
    with patch('builtins.input', return_value='I love Python'):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_23.py').read())
            output = fake_out.getvalue()
            assert 'True' in output or 'true' in output.lower()


# Test dla ex_24.py
def test_ex_24():
    """Test zadania 24: Liczenie wystąpień"""
    inputs = iter(['hello world', 'l'])
    with patch('builtins.input', lambda _: next(inputs)):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_24.py').read())
            output = fake_out.getvalue()
            assert '3' in output


# Test dla ex_25.py
def test_ex_25():
    """Test zadania 25: Zamiana w tekście"""
    with patch('builtins.input', return_value='To jest zły dzień'):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_25.py').read())
            output = fake_out.getvalue()
            assert 'dobry' in output


# Test dla ex_26.py
def test_ex_26():
    """Test zadania 26: Dzielenie stringa"""
    with patch('builtins.input', return_value='Ala ma kota'):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_26.py').read())
            output = fake_out.getvalue()
            assert '3' in output  # 3 słowa


# Test dla ex_27.py
def test_ex_27():
    """Test zadania 27: Wartość bezwzględna i potęgowanie"""
    with patch('builtins.input', return_value='-8'):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_27.py').read())
            output = fake_out.getvalue()
            # Abs: 8, potęga 3: -512, pierwiastek z 8: ~2.83
            assert '8' in output


# Test dla ex_28.py
def test_ex_28():
    """Test zadania 28: Średnia arytmetyczna"""
    inputs = iter(['10', '20', '30', '40'])
    with patch('builtins.input', lambda _: next(inputs)):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_28.py').read())
            output = fake_out.getvalue()
            # Średnia = 25.0
            assert '25' in output


# Test dla ex_29.py
def test_ex_29():
    """Test zadania 29: Sortowanie listy"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_29.py').read())
        output = fake_out.getvalue()
        # Sprawdzamy czy są posortowane listy
        assert len(output) > 0


# Test dla ex_30.py
def test_ex_30():
    """Test zadania 30: Suma listy"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_30.py').read())
        output = fake_out.getvalue()
        # Suma [2,4,6,8,10] = 30, liczba elementów = 5, średnia = 6.0
        assert '30' in output and '5' in output and '6' in output


# Test dla ex_31.py
def test_ex_31():
    """Test zadania 31: Odwracanie listy"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_31.py').read())
        output = fake_out.getvalue()
        # Odwrócona lista powinna zawierać 'e' na początku
        assert 'e' in output


# Test dla ex_32.py
def test_ex_32():
    """Test zadania 32: Slicing - wycinki list"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_32.py').read())
        output = fake_out.getvalue()
        # Pierwsze 3: [0,1,2], ostatnie 3: [7,8,9]
        assert '0' in output and '9' in output


# Test dla ex_33.py
def test_ex_33():
    """Test zadania 33: Sprawdzanie występowania w liście"""
    with patch('builtins.input', return_value='czerwony'):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_33.py').read())
            output = fake_out.getvalue()
            assert 'True' in output or 'true' in output.lower()


# Test dla ex_34.py
def test_ex_34():
    """Test zadania 34: Łączenie list"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_34.py').read())
        output = fake_out.getvalue()
        # Połączona lista [1,2,3,4,5,6]
        assert '1' in output and '6' in output


# Test dla ex_35.py
def test_ex_35():
    """Test zadania 35: Słownik - liczenie wystąpień"""
    with patch('builtins.input', return_value='jabłka'):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            exec(open('ex_35.py').read())
            output = fake_out.getvalue()
            assert '50' in output


# Test dla ex_36.py
def test_ex_36():
    """Test zadania 36: Słownik - dostęp do elementów"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_36.py').read())
        output = fake_out.getvalue()
        # Powinno zawierać ocenę Anny (5), Bartka (4), liczbę uczniów (4), False dla Ewy
        assert '5' in output and '4' in output


# Test dla ex_37.py
def test_ex_37():
    """Test zadania 37: Zagnieżdżone struktury"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_37.py').read())
        output = fake_out.getvalue()
        # Drugi uczeń: Bartek, wiek pierwszego: 15
        assert 'Bartek' in output or '15' in output


# Test dla ex_38.py
def test_ex_38():
    """Test zadania 38: Operacje na zbiorach - sprawdzanie podzbioru"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_38.py').read())
        output = fake_out.getvalue()
        # B jest podzbiorem A
        assert 'True' in output or 'true' in output.lower()


# Test dla ex_39.py
def test_ex_39():
    """Test zadania 39: Dodawanie do zbioru"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_39.py').read())
        output = fake_out.getvalue()
        # Zbiór powinien mieć 4 elementy: {10, 20, 30, 40}
        assert '4' in output


# Test dla ex_40.py
def test_ex_40():
    """Test zadania 40: Krotki - rozpakowywanie"""
    with patch('sys.stdout', new=StringIO()) as fake_out:
        exec(open('ex_40.py').read())
        output = fake_out.getvalue()
        # x=10, y=20, z=30, suma=60
        assert '10' in output and '60' in output


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
