"""
Programa: Pruebas de los módulos matematicas y validaciones.
Descripción: Pruebas automáticas con pytest que verifican el funcionamiento de todas las funciones. Se ejecutan con el comando: pytest -v
"""

import math

import pytest

import matematicas
import validaciones


# Pruebas de matematicas.py
def test_area_circulo():
    assert matematicas.area_circulo(0) == 0
    assert matematicas.area_circulo(1) == pytest.approx(math.pi)
    assert matematicas.area_circulo(5) == pytest.approx(78.5398, abs=0.001)


def test_area_circulo_radio_negativo():
    with pytest.raises(ValueError):
        matematicas.area_circulo(-1)


def test_perimetro_circulo():
    assert matematicas.perimetro_circulo(0) == 0
    assert matematicas.perimetro_circulo(1) == pytest.approx(2 * math.pi)
    assert matematicas.perimetro_circulo(5) == pytest.approx(31.4159, abs=0.001)


def test_perimetro_circulo_radio_negativo():
    with pytest.raises(ValueError):
        matematicas.perimetro_circulo(-3)


def test_es_primo_verdaderos():
    for numero in [2, 3, 5, 7, 11, 13, 97]:
        assert matematicas.es_primo(numero) is True


def test_es_primo_falsos():
    for numero in [-5, 0, 1, 4, 9, 15, 100]:
        assert matematicas.es_primo(numero) is False


def test_factorial():
    assert matematicas.factorial(0) == 1
    assert matematicas.factorial(1) == 1
    assert matematicas.factorial(5) == 120
    assert matematicas.factorial(10) == 3628800


def test_factorial_negativo():
    with pytest.raises(ValueError):
        matematicas.factorial(-1)


# Pruebas de validaciones.py
def test_puede_votar():
    assert validaciones.puede_votar(18) is True
    assert validaciones.puede_votar(30) is True
    assert validaciones.puede_votar(17) is False
    assert validaciones.puede_votar(0) is False


def test_puede_votar_edad_minima_personalizada():
    assert validaciones.puede_votar(16, edad_minima=16) is True
    assert validaciones.puede_votar(15, edad_minima=16) is False


def test_es_palindromo_verdaderos():
    assert validaciones.es_palindromo("ana") is True
    assert validaciones.es_palindromo("Anita lava la tina") is True
    assert validaciones.es_palindromo("Somos o no somos") is True


def test_es_palindromo_falsos():
    assert validaciones.es_palindromo("python") is False
    assert validaciones.es_palindromo("Hola mundo") is False


def test_es_email_valido_verdaderos():
    assert validaciones.es_email_valido("ana@correo.com") is True
    assert validaciones.es_email_valido("marco.ramirez@mail.edu.mx") is True


def test_es_email_valido_falsos():
    assert validaciones.es_email_valido("anacorreo.com") is False
    assert validaciones.es_email_valido("ana@correo") is False
    assert validaciones.es_email_valido("@correo.com") is False
    assert validaciones.es_email_valido("ana@@correo.com") is False
    assert validaciones.es_email_valido("ana @correo.com") is False
    assert validaciones.es_email_valido("ana@correo.") is False
    assert validaciones.es_email_valido("ana@.com") is False
