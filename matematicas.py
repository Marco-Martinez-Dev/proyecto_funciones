"""
Módulo: matematicas
Descripción: Funciones matemáticas para calcular el área y el perímetro de un círculo, verificar si un número es primo y calcular el factorial.
Autor: Marco Antonio Ramirez Martinez
Fecha: 5 de diciembre de 2026
"""

import math

# Constantes
PI = math.pi


def area_circulo(radio):
    """Calcula el área de un círculo.

    Parámetros:
        radio (float): radio del círculo (debe ser mayor o igual a 0).
    Retorna:
        float: área del círculo (PI * radio ** 2).
    Lanza:
        ValueError: si el radio es negativo.
    """
    if radio < 0:
        raise ValueError("El radio no puede ser negativo")
    return PI * radio ** 2


def perimetro_circulo(radio):
    """Calcula el perímetro de un círculo.

    Parámetros:
        radio (float): radio del círculo (debe ser mayor o igual a 0).
    Retorna:
        float: perímetro del círculo (2 * PI * radio).
    Lanza:
        ValueError: si el radio es negativo.
    """
    if radio < 0:
        raise ValueError("El radio no puede ser negativo")
    return 2 * PI * radio


def es_primo(n):
    """Verifica si un número entero es primo.

    Parámetros:
        n (int): número a verificar.
    Retorna:
        bool: True si n es primo, False en caso contrario.
    """
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def factorial(n):
    """Calcula el factorial de un número entero no negativo.

    Parámetros:
        n (int): número entero mayor o igual a 0.
    Retorna:
        int: factorial de n (n!).
    Lanza:
        ValueError: si n es negativo.
    """
    if n < 0:
        raise ValueError("No existe el factorial de un número negativo")
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


# Bloque de prueba
if __name__ == "__main__":
    print("=== PRUEBAS DEL MÓDULO MATEMÁTICAS ===")
    print(f"Área de un círculo de radio 5: {area_circulo(5):.2f}")
    print(f"Perímetro de un círculo de radio 5: {perimetro_circulo(5):.2f}")
    print(f"¿7 es primo? {es_primo(7)}")
    print(f"¿10 es primo? {es_primo(10)}")
    print(f"Factorial de 5: {factorial(5)}")
