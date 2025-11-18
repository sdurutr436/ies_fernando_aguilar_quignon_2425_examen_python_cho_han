from random import randint
from time import sleep

saldo = 5000
dinero_apostado = ""
respuesta = ""
TAX = 0.10

# MIENTRAS SALDO MAYOR DE 0, PUEDE JUGAR Y NO HA DICHO SALIR
print("JUEGO DEL CHO - HAN")
while saldo > 0 or dinero_apostado != "salir":
    print(f'Tienes {saldo:,.2f} euros. ¿Cuanto apuestas? (o SALIR)')
    
    dinero_apostado = input("> ").lower()
    
    # AQUI ROMPE CON SALIR
    if dinero_apostado == "salir":
        break
    
    if saldo <= 0:
        print("¡Te has quedado sin saldo!")
        break
    
    # SI LA CADENA ES DISTINTA A SALIR Y NO ES UN NUMERO QUE SE PUEDA CONVERTIR A FLOAT
    # SE ROMPE YA QUE NO PUEDE CONVERTIR POR EJEMPLO: "hola" A UN FLOAT
    
    # AQUI CAMBIO EL DINERO APOSTADO DE STR A FLOAT
    dinero_apostado = (float(dinero_apostado))
    
    if dinero_apostado > saldo:
        print("¡No puedes apostar más de lo que tienes!")
        sleep(0.5)
        continue
    
    # PINTO EL JUEGO
    print("El cuprier hace girar el cubilete y se oye el traqueteo de los dados.")
    sleep(0.5)
    print(f"El cuprier golpea el cubilete contra el suelo, todavía cubriendo los"
          f"dados y pide tu respuesta.")
    sleep(0.5)
    print(f"CHO (par) or HAN (impar)")
    
    # MIENTRAS NO RESPONDA LO CORRECTO, SIGUE PREGUNTADO
    while respuesta != "HAN" or respuesta != "CHO":
        respuesta = input(" ").upper()
        
        match respuesta:
            case "CHO":
                eleccion_jugador = True #TRUE ES PAR
                break
            case "HAN":
                eleccion_jugador = False #FALSE ES IMPAR
                break
            case _:
                print("Tienes que introducir CHO (par) o HAN (impar)")
                continue
    
    # SE REVELAN LOS DADOS
    sleep(0.5)
    print("El cuprier levanta el cubilete para revelar: ")
    
    # ELIJO EL VALOR DE LOS DADOS
    numero1 = randint(1, 6)
    numero2 = randint(1, 6)

    # NUMEROS JAPONESES PARA EL DADO 1
    match numero1:
        case 1:
            dado1 = "ICHI"
        case 2:
            dado1 = "NI"
        case 3:
            dado1 = "SAN"
        case 4:
            dado1 = "SHI"
        case 5:
            dado1 = "GO"
        case 6:
            dado1 = "ROKU"

    # NUMEROS JAPONESES PARA EL DADO 2        
    match numero2:
        case 1:
            dado2 = "ICHI"
        case 2:
            dado2 = "NI"
        case 3:
            dado2 = "SAN"
        case 4:
            dado2 = "SHI"
        case 5:
            dado2 = "GO"
        case 6:
            dado2 = "ROKU"

    # PINTO LOS DADOS
    
    sleep(0.5)
    print(f' {dado1} - {dado2} ')

    # CALCULO SI ES PAR O IMPAR EL RESULTADO
    
    resultado_dados = numero1 + numero2
    
    if resultado_dados % 2 == 0:
        par_dados = True # ESTO ES PAR
    else:
        par_dados = False # ESTO ES IMPAR
    
    # DETERMINO SI GANA, ASUMO QUE SIEMPRE GANA
    
    ganar = True
    
    if par_dados != eleccion_jugador:
        ganar = False # ESTA CONDICION SOLO SE DA SI EL PAR Y LA ELECCIÓN NO CORRESPONDEN
        
    # CALCULO DE LAS GANANCIAS
    
    if ganar != True:
        # SI PIERDE
        
        saldo -= dinero_apostado
        sleep(0.5)
        print(f'¡Has perdido! Tienes {saldo:,.2f} euros.')
        
    else:
        # COMO NO PIERDE, GANA
        
        banca_tax = TAX * dinero_apostado
        saldo += (dinero_apostado - banca_tax)
        sleep(0.5)
        print(f'¡Has ganado! Tienes {saldo:,.2f} euros.')
        sleep(0.5)
        print(f'La casa se lleva {banca_tax:,.2f} euros en tasas.')
    sleep(0.5)
    
    