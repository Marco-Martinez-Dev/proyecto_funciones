"""
Programa: Programa principal del proyecto de funciones.
Descripción: Importa los módulos matematicas y validaciones y ofrece un menú para usar sus funciones: círculo, números primos, factorial, edad para votar, palíndromos y correos electrónicos.
"""

import matematicas
import validaciones # type: ignore


if __name__ == "__main__":
    opcion = ""
    while opcion != "0":
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Área y perímetro de un círculo")
        print("2. Verificar si un número es primo")
        print("3. Calcular el factorial de un número")
        print("4. Verificar si una persona puede votar")
        print("5. Verificar si un texto es palíndromo")
        print("6. Verificar si un correo es válido")
        print("0. Salir")
        opcion = input("Elige una opción: ").strip()

        try:
            if opcion == "1":
                # Entrada de datos
                radio = float(input("Radio del círculo: "))
                # Proceso
                area = matematicas.area_circulo(radio=radio)
                perimetro = matematicas.perimetro_circulo(radio=radio)
                # Salida
                print(f"\n--- Resultados ---")
                print(f"Área: {area:.2f}")
                print(f"Perímetro: {perimetro:.2f}")

            elif opcion == "2":
                # Entrada de datos
                numero = int(input("Número entero: "))
                # Proceso
                primo = matematicas.es_primo(numero)
                # Salida
                if primo:
                    print(f"\nEl número {numero} es primo.")
                else:
                    print(f"\nEl número {numero} no es primo.")

            elif opcion == "3":
                # Entrada de datos
                numero = int(input("Número entero (mayor o igual a 0): "))
                # Proceso
                resultado = matematicas.factorial(numero)
                # Salida
                print(f"\nEl factorial de {numero} es: {resultado:,}")

            elif opcion == "4":
                # Entrada de datos
                edad = int(input("Edad: "))
                # Proceso
                puede = validaciones.puede_votar(edad)
                # Salida
                if puede:
                    print(f"\nCon {edad} años, la persona puede votar.")
                else:
                    print(f"\nCon {edad} años, la persona no puede votar.")

            elif opcion == "5":
                # Entrada de datos
                texto = input("Texto: ")
                # Proceso
                palindromo = validaciones.es_palindromo(texto)
                # Salida
                if palindromo:
                    print(f"\n'{texto}' es un palíndromo.")
                else:
                    print(f"\n'{texto}' no es un palíndromo.")

            elif opcion == "6":
                # Entrada de datos
                email = input("Correo electrónico: ")
                # Proceso
                valido = validaciones.es_email_valido(email)
                # Salida
                if valido:
                    print(f"\nEl correo '{email}' tiene un formato válido.")
                else:
                    print(f"\nEl correo '{email}' no tiene un formato válido.")

            elif opcion == "0":
                print("\n¡Hasta luego!")

            else:
                print("Opción no válida.")

        except ValueError:
            print("\nDato no válido. Escribe un número y verifica que no sea negativo.")
