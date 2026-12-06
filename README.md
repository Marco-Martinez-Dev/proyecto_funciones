# Módulos de Funciones con Documentación

Proyecto en Python con dos módulos propios: `matematicas.py` (funciones matemáticas) y `validaciones.py` (validación de datos). El programa principal `main.py` los importa y los usa desde un menú, y `test_funciones.py` contiene las pruebas automáticas.

## Estructura del proyecto

```
proyecto_funciones/
├── matematicas.py       # Módulo de funciones matemáticas
├── validaciones.py      # Módulo de validaciones
├── main.py              # Programa principal
├── test_funciones.py    # Pruebas automáticas (pytest)
└── README.md            # Documentación
```

## Requisitos

- Python 3.8 o superior.
- `pytest` solo para ejecutar las pruebas: `pip install pytest`.

## Cómo ejecutarlo

Programa principal:

```
python main.py
```

Pruebas automáticas:

```
pytest -v
```

Para probar un módulo por separado:

```
python matematicas.py
python validaciones.py
```

## Módulo `matematicas.py`

| Función | Descripción |
|---------|-------------|
| `area_circulo(radio)` | Devuelve el área de un círculo. Lanza `ValueError` si el radio es negativo. |
| `perimetro_circulo(radio)` | Devuelve el perímetro de un círculo. Lanza `ValueError` si el radio es negativo. |
| `es_primo(n)` | Devuelve `True` si `n` es primo, `False` en caso contrario. |
| `factorial(n)` | Devuelve el factorial de `n`. Lanza `ValueError` si `n` es negativo. |

## Módulo `validaciones.py`

| Función | Descripción |
|---------|-------------|
| `puede_votar(edad, edad_minima=18)` | Devuelve `True` si la edad es mayor o igual a la edad mínima (18 por defecto). |
| `es_palindromo(texto)` | Devuelve `True` si el texto es palíndromo, ignorando espacios y mayúsculas. |
| `es_email_valido(email)` | Devuelve `True` si el correo tiene un formato básico válido. |

## Ejemplos de uso

```python
import matematicas
import validaciones

print(matematicas.area_circulo(5))                      # 78.53981633974483
print(matematicas.es_primo(7))                          # True
print(matematicas.factorial(5))                         # 120
print(validaciones.puede_votar(17))                     # False
print(validaciones.es_palindromo("Anita lava la tina")) # True
print(validaciones.es_email_valido("ana@correo.com"))   # True
```

## Autor

Marco Antonio Ramirez Martinez — Instituto Tecnológico de Aguascalientes
