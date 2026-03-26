vidaDeGladiador = 100
vidaDelEnemigo = 100
pocionesDeVida = 3
ataquePesado = 15
dañoEnemigo = 12
turnoDelGladiador = True

nombreGladiador = input("¡Bienvenido al Coliseo! ¿Cuál es el nombre de tu gladiador?\n")

while not nombreGladiador.isalpha():
    print("El nombre no es válido, por favor ingresa solo letras (sin espacios ni números).")
    nombreGladiador = input("¿Cuál es el nombre de tu gladiador?\n")

print(f"\n¡Gladiador {nombreGladiador.upper()}, prepárate para la batalla!")



while vidaDeGladiador > 0 and vidaDelEnemigo > 0:
    if turnoDelGladiador:
        print(f"\nTu vida: {vidaDeGladiador} | Vida del enemigo: {vidaDelEnemigo} | Pociones de vida: {pocionesDeVida}")
        print("¿Qué acción deseas realizar?")
        print("1. Ataque pesado")
        print("2. Ataque Ráfaga Veloz")
        print("3. Usar poción de vida (recupera 20 de vida)")

        opcion = input("Ingresa el número de tu acción: ")

        while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
            print("Opción no válida. Por favor ingresa 1, 2 o 3.")
            opcion = input("Ingresa el número de tu acción: ")

        if opcion == '1':
            if vidaDelEnemigo <= 20:
                #golpe crítico
                golpeCritico = float(ataquePesado * 1.5)

                vidaDelEnemigo -= golpeCritico
                print(f"\n --¡Atacaste al enemigo por {golpeCritico} puntos de daño!")
            else:
                vidaDelEnemigo -= ataquePesado
                print(f'\n --Has atacado! El enemigo recibe {ataquePesado} puntos de daño')

        elif opcion == '2':
            for i in range (3):
                golpeRafaga = 5
                vidaDelEnemigo -= golpeRafaga
                print('\n> Golpe conectado por 5 de daño')
            
            print(f'\n-- has generado {golpeRafaga * 3} puntos de daño en total con el golpe ráfaga! tu enemigo tiene {vidaDelEnemigo} puntos de vida ')
        elif opcion == '3':
            if pocionesDeVida > 0:
                vidaDeGladiador += 30
                pocionesDeVida -= 1
                if vidaDeGladiador > 100:
                    vidaDeGladiador = 100
                print("\n --Usas una poción de vida y recuperas 20 puntos de vida.")
            else:
                print("\n --No te quedan pociones de vida. Pierdes tu turno.")

    else:
        vidaDeGladiador -= dañoEnemigo
        print("\n --El enemigo ataca y te causa 12 puntos de daño.")

    turnoDelGladiador = not turnoDelGladiador

    if vidaDelEnemigo <= 0:
        print(f"\n¡Felicidades! gladiador {nombreGladiador}  Has derrotado al enemigo.")
    elif vidaDeGladiador <= 0:
        print("\nHas sido derrotado por el enemigo. ¡Inténtalo de nuevo!")  