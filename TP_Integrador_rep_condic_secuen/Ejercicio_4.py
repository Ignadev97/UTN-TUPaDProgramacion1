energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

veces_forzadas_seguidas = 0


nombreAgente = input("¡Bienvenido/a! Por favor ingrese el nombre del agente:\n")
while not nombreAgente.isalpha():
    print("El nombre no es válido, por favor ingrese solo letras (sin espacios ni números).")
    nombreAgente = input("Ingrese el nombre del agente:\n")


bloqueado = False

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not bloqueado:
    
    if alarma == True and tiempo <= 3:
        bloqueado = True
        break

    print("\n" + "-" * 50)
    print(f"ESTADO DEL AGENTE {nombreAgente.upper()}")
    print(f"Energía: {energia}/100 | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3 | Alarma: {alarma}")
    print("-" * 50)

    print("¿Qué desea hacer?")
    print("1. Forzar cerradura (costo: -20 energía, -2 tiempo)")
    print("2. Hackear panel (costo: -10 energía, -3 tiempo)")
    print("3. Descansar (costo: +15 energía, -1 tiempo)")
    opcion = input("\nIngrese una opción (1-3): ")

    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Opción no válida, por favor ingrese un número del 1 al 3.")
        opcion = input("Ingrese una opción (1-3): ")

    #OPCIÓN 1: FORZAR CERRADURA
    if opcion == '1':
        if energia >= 20 and tiempo >= 2:
            energia -= 20
            tiempo -= 2
            veces_forzadas_seguidas += 1
            
            print("\nIntentando forzar la cerradura...")
            if veces_forzadas_seguidas >= 3:
                print("¡CLANK! ¡Demasiados intentos bruscos seguidos! La cerradura se trabó.")
                alarma = True
            else:
                if energia < 40:
                    print("¡Atención! Tu energía es muy baja y el pulso te falla. Hay riesgo de alarma.")
                    numeroElegido = input("Rápido, ingresá un número del 1 al 3 para estabilizar el sistema: ")
                    
                    while not numeroElegido.isdigit() or int(numeroElegido) < 1 or int(numeroElegido) > 3:
                        print("Opción no válida. Debes ingresar 1, 2 o 3.")
                        numeroElegido = input("Ingresá un número del 1 al 3: ")
                    
                    if numeroElegido == '3':
                        alarma = True
                        print("BZZZT! Cortaste el cable equivocado. Alarma activada!")
                    else:
                        print("Uf! Has logrado evitar la alarma por un pelo.")

                    
                if not alarma:
                    cerraduras_abiertas += 1 
                    print(f"¡CRACK! Has abierto una cerradura exitosamente.")
                elif alarma and veces_forzadas_seguidas < 3:
                    print("La alarma está sonando, el mecanismo de fuerza bruta se ha bloqueado.")
        else:
            print("\nNo tienes suficiente energía o tiempo para forzar la cerradura.")
            
    #OPCIÓN 2: HACKEAR PANEL
    elif opcion == '2':
        veces_forzadas_seguidas = 0 
        
        if energia >= 10 and tiempo >= 3:
            energia -= 10
            tiempo -= 3
            print("\nIniciando secuencia de hackeo...")
            
            for paso in range(4):
                print(f"Hackeando... {(paso + 1) * 25}% completado.")
                codigo_parcial += "A"
            
            print(f"Hackeo terminado. Código parcial actual: {codigo_parcial}")

            if len(codigo_parcial) >= 8: 
                if cerraduras_abiertas < 3:
                    print("¡BIP! El código es válido. ¡Se ha abierto 1 cerradura automáticamente!")
                    cerraduras_abiertas += 1
                    codigo_parcial = "" 
                else:
                    print("El panel está listo, pero ya abriste todas las cerraduras.")
        else:
             print("\nNo tienes suficiente energía o tiempo para hackear el panel.")

    #OPCIÓN 3: DESCANSAR
    elif opcion == '3':
        veces_forzadas_seguidas = 0 
        
        if tiempo >= 1:
            tiempo -= 1
            energia += 15
            
            if energia > 100:
                energia = 100
            
            print("\nTe tomas un respiro y recuperas 15 de energía.")
            
            if alarma:
                energia -= 10
                print("Pero el ruido ensordecedor de la alarma te estresa... pierdes 10 de energía extra.")
        else:
            print("\n¡No te queda tiempo para descansar!")

# CONDICIONES DE FIN DE JUEGO


if cerraduras_abiertas == 3:
    print(f"¡VICTORIA! ¡Felicidades, agente {nombreAgente}! Has abierto las 3 cerraduras y escapado a tiempo.")
elif bloqueado:
    print(f"¡DERROTA! El sistema se ha bloqueado definitivamente por la alarma y la falta de tiempo, agente {nombreAgente}.")
elif energia <= 0 or tiempo <= 0:
    print(f"¡DERROTA! Lo siento, agente {nombreAgente}. Te has quedado sin energía o sin tiempo. ¡Misión fallida!")
