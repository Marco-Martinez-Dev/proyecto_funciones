"""
Módulo: validaciones
Descripción: Funciones de validación de datos: edad para votar, palíndromos y formato básico de correo electrónico.
Autor: Marco Antonio Ramirez Martinez
Fecha: 5 de diciembre de 2026
"""

# Constantes
EDAD_MINIMA_VOTO = 18


def puede_votar(edad, edad_minima=EDAD_MINIMA_VOTO):
    """Verifica si una persona tiene la edad para votar.

    Parámetros:
        edad (int): edad de la persona.
        edad_minima (int): edad mínima para votar (por defecto 18).
    Retorna:
        bool: True si edad >= edad_minima, False en caso contrario.
    """
    return edad >= edad_minima


def es_palindromo(texto):
    """Verifica si un texto es palíndromo (ignora espacios y mayúsculas).

    Parámetros:
        texto (str): texto a verificar.
    Retorna:
        bool: True si el texto se lee igual al derecho y al revés.
    """
    limpio = texto.replace(" ", "").lower()
    return limpio == limpio[::-1]


def es_email_valido(email):
    """Verifica que un correo tenga un formato básico válido.

    Reglas: sin espacios, exactamente un '@', texto antes del '@' y un
    dominio con al menos un punto que no esté al inicio ni al final.

    Parámetros:
        email (str): correo electrónico a verificar.
    Retorna:
        bool: True si el formato es válido, False en caso contrario.
    """
    if " " in email or email.count("@") != 1:
        return False
    usuario, dominio = email.split("@")
    if usuario == "" or "." not in dominio:
        return False
    if dominio.startswith(".") or dominio.endswith(".") or ".." in dominio:
        return False
    return True


# Bloque de prueba
if __name__ == "__main__":
    print("=== PRUEBAS DEL MÓDULO VALIDACIONES ===")
    print(f"¿Una persona de 20 años puede votar? {puede_votar(20)}")
    print(f"¿Una persona de 15 años puede votar? {puede_votar(15)}")
    print(f"¿'Anita lava la tina' es palíndromo? {es_palindromo('Anita lava la tina')}")
    print(f"¿'ana@correo.com' es válido? {es_email_valido('ana@correo.com')}")
    print(f"¿'ana@correo' es válido? {es_email_valido('ana@correo')}")
