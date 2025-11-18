# Exámenes de Práctica: Cho-Han

Este repositorio contiene ejercicios realizados como práctica para el examen de Programación de 1º DAW (2024-2025) en el IES Fernando Aguilar Quignon.

## Contexto
- **Autor:** Alumno de 1º DAW, curso 2024-2025.
- **Centro:** IES Fernando Aguilar Quignon.
- **Propósito:** Práctica y preparación para exámenes reales de programación.
- **Nota importante:** El código puede estar roto, no funcionar correctamente o estar desactualizado. Se recomienda revisar y probar antes de usarlo como referencia.

## Descripción de los archivos

- `juego_cho_han.py`: Versión inicial del juego, con toda la lógica en un solo archivo y sin modularización.
- `juego_cho_han_funciones.py`: Versión mejorada, con la lógica separada en funciones para mayor claridad y reutilización.

## ¿Cómo funciona el juego?

El juego simula una apuesta al estilo japonés "Cho-Han":
1. El jugador comienza con un saldo inicial (5000 euros).
2. En cada ronda, puede apostar una cantidad o salir.
3. El crupier lanza dos dados y el jugador debe adivinar si la suma será par (CHO) o impar (HAN).
4. Si acierta, gana la apuesta menos una tasa del 10% para la banca. Si falla, pierde lo apostado.
5. El juego termina si el saldo llega a 0 o el jugador escribe "salir".

## Ejemplo de código funcional (versión modular)

```python
from random import randint
from time import sleep

def numero_para_dado(dado_aleatorio):
    match dado_aleatorio:
        case 1: return "ICHI"
        case 2: return "NI"
        case 3: return "SAN"
        case 4: return "SHI"
        case 5: return "GO"
        case 6: return "ROKU"

def pintar_dados(dado1, dado2):
    return f'{dado1} - {dado2}'

def determinar_resultado_dados(dado1, dado2):
    return dado1 + dado2

def determinar_dados_tipo(resultado_dados):
    return resultado_dados % 2 == 0

def saldo_ganado(saldo, dinero_apostado, banca_tax):
    return saldo + (dinero_apostado - banca_tax)

def saldo_perdido(saldo, dinero_apostado):
    return saldo - dinero_apostado

# Juego principal
if __name__ == "__main__":
    saldo = 5000
    TAX = 0.10
    print("JUEGO DEL CHO - HAN")
    while saldo > 0:
        print(f'Tienes {saldo:,.2f} euros. ¿Cuánto apuestas? (o SALIR)')
        dinero_apostado = input("> ").lower()
        if dinero_apostado == "salir":
            break
        try:
            dinero_apostado = float(dinero_apostado)
        except ValueError:
            print("Introduce una cantidad válida.")
            continue
        if dinero_apostado > saldo:
            print("¡No puedes apostar más de lo que tienes!")
            continue
        print("El crupier hace girar el cubilete...")
        sleep(0.5)
        print("CHO (par) o HAN (impar)?")
        while True:
            respuesta = input(" ").upper()
            if respuesta in ("CHO", "HAN"):
                eleccion_jugador = (respuesta == "CHO")
                break
            print("Tienes que introducir CHO o HAN")
        numero1 = randint(1, 6)
        numero2 = randint(1, 6)
        dado1 = numero_para_dado(numero1)
        dado2 = numero_para_dado(numero2)
        print(pintar_dados(dado1, dado2))
        resultado = determinar_resultado_dados(numero1, numero2)
        es_par = determinar_dados_tipo(resultado)
        if es_par == eleccion_jugador:
            banca_tax = TAX * dinero_apostado
            saldo = saldo_ganado(saldo, dinero_apostado, banca_tax)
            print(f'¡Has ganado! Tienes {saldo:,.2f} euros. La casa se lleva {banca_tax:,.2f} euros en tasas.')
        else:
            saldo = saldo_perdido(saldo, dinero_apostado)
            print(f'¡Has perdido! Tienes {saldo:,.2f} euros.')
```

## Recomendaciones
- Usa la versión modular (`juego_cho_han_funciones.py`) para entender mejor la lógica y practicar buenas prácticas de programación.
- Si encuentras errores, intenta corregirlos como parte del aprendizaje.

---

**IES Fernando Aguilar Quignon · 1º DAW · Curso 2024-2025**
