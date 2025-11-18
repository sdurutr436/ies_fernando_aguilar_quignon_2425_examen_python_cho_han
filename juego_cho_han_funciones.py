from random import randint
from time import sleep

saldo = 5000
dinero_apostado = ""
respuesta = ""
TAX = 0.10

# FUNCIONES:

# DETERMINA EL TIPO DE DADO QUE ES Y DA COMO RESULTADO EL NOMBRE EN JAPONES
def numero_para_dado(dado_aleatorio):
    match dado_aleatorio:
        case 1:
            dado_japones = "ICHI"
        case 2:
            dado_japones = "NI"
        case 3:
            dado_japones = "SAN"
        case 4:
            dado_japones = "SHI"
        case 5:
            dado_japones = "GO"
        case 6:
            dado_japones = "ROKU"
    return dado_japones

# PINTA LOS DADOS
def pintar_dados(dado1, dado2):
    return f'{dado1} - {dado2}'

# DETERMINO LA SUMA DE LOS DADOS
def determinar_resultado_dados(dado1, dado2):
    resultado_dados = dado1 + dado2
    return resultado_dados

# DETERMINO SI ES PAR O IMPAR EL RESULTADO DE LA SUMA DE LA FUNCIÓN ANTERIOR
def determinar_dados_tipo(resultado_dados):
    par_dados = ""
    if resultado_dados % 2 == 0:
        par_dados = True # ESTO ES PAR
    else:
        par_dados = False # ESTO ES IMPAR
    return par_dados

# DETERMINO SI EL JUGADOR GANA EN FUNCIÓN DE SI CORRESPONDE CON LOS DADOS 
def determinar_resultado(resultado_dados, eleccion_jugador):
    ganar = False
    if resultado_dados == eleccion_jugador:
        ganar = True
    return ganar

# DETERMINO EN EL CASO DE QUE GANE CUANTO SUMA EL JUGADOR
def saldo_ganado(saldo, dinero_apostado, banca_tax):
    saldo += (dinero_apostado - banca_tax)
    return saldo

def tax_de_la_banca(dinero_apostado, TAX):
    banca_tax = TAX * dinero_apostado
    return banca_tax

# SI GANA USO ESTA FUNCIÓN
def ganador():
    pass

# DETERMINO EN EL CASO DE QUE PIERDA CUANTO RESTA AL JUGADOR   
def saldo_perdido(saldo, dinero_apostado):
    saldo -= dinero_apostado
    return saldo

# SI PIERDE USO ESTA FUNCIÓN
def perdedor():
    pass

# INICIO DEL PROGRAMA
if __name__ == "__main__":
    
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

        # NUMEROS JAPONESES PARA EL DADO 1 Y 2
        dado1 = numero_para_dado(numero1)
        dado2 = numero_para_dado(numero2)


        # PINTO LOS DADOS
        print(pintar_dados(dado1, dado2))

        # CALCULO SI ES PAR O IMPAR EL RESULTADO
        resultado_tipo_dado = determinar_resultado_dados(dado1, dado2) # total de los dados
        tipo_dado_total = determinar_dados_tipo(resultado_tipo_dado) # si es par o impar
        
        # DETERMINO SI GANA
        
        gana = determinar_resultado(tipo_dado_total, eleccion_jugador)
        
        # CALCULO DE LAS GANANCIAS
        
        if not gana:
            # SI PIERDE
            
            saldo = saldo_perdido(saldo, dinero_apostado)
            sleep(0.5)
            print(f'¡Has perdido! Tienes {saldo:,.2f} euros.')
            
        else:
            # COMO NO PIERDE, GANA
            
            banca_tax = tax_de_la_banca(TAX, dinero_apostado)
            saldo = saldo_ganado(saldo, dinero_apostado, banca_tax)
            sleep(0.5)
            print(f'¡Has ganado! Tienes {saldo:,.2f} euros.')
            sleep(0.5)
            print(f'La casa se lleva {banca_tax:,.2f} euros en tasas.')
        sleep(0.5)
    
    