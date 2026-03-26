nombre = input('Ingrese su nombre \n')

while not nombre.isalpha():
    print('El nombre no es válido, por favor ingrese solo letras')
    nombre = input('Ingrese su nombre')

#declaro variables para dias

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""
martes4 = ""

while True:
    opcion = input('Menú de opciones: \n 1. Reservar turno \n 2. Cancelar turno (por nombre) \n 3. Ver agenda del día \n 4. Ver resumen general \n 5.Cerrar sistema \n\n' )

    while not opcion.isdigit():
            print('Opción no válida, ingrese un número válido')
            opcion = input('Menú de opciones: \n 1. Reservar turno \n 2. Cancelar turno (por nombre) \n 3. Ver agenda del día \n 4. Ver resumen general \n 5.Cerrar sistema\n\n' )

    while opcion != '1' and opcion != '2' and opcion != '3' and opcion != '4' and opcion != '5':
            print('Opción fuera de rango. Ingrese una opción entre 1 y 5')
            opcion = input('Menú de opciones: \n 1. Reservar turno \n 2. Cancelar turno (por nombre) \n 3. Ver agenda del día \n 4. Ver resumen general \n 5.Cerrar sistema\n\n' )

    #opcion 1: reservar turno
    if opcion == '1':
        dia = input('Qué día desea reservar? \n 1. lunes \n 2. martes \n\n')

        nombrePaciente = input('Ingrese el nombre del paciente \n\n')
        while not nombrePaciente.isalpha():
            print('El nombre no es válido, por favor ingrese solo letras \n\n')
            nombrePaciente = input('Ingrese el nombre del paciente \n\n')

        if dia == '1':
            if lunes1 == "":
                lunes1 = nombrePaciente
                print(f'Turno reservado para {nombrePaciente} el lunes a las 8:00\n\n')
                input('Presione Enter para continuar')
            elif lunes2 == "":
                lunes2 = nombrePaciente
                print(f'Turno reservado para {nombrePaciente} el lunes a las 9:00\n\n')
                input('Presione Enter para continuar')
            elif lunes3 == "":
                lunes3 = nombrePaciente
                print(f'Turno reservado para {nombrePaciente} el lunes a las 10:00\n\n')
                input('Presione Enter para continuar')
            elif lunes4 == "":
                lunes4 = nombrePaciente
                print(f'Turno reservado para {nombrePaciente} el lunes a las 11:00\n\n')
                input('Presione Enter para continuar')
            else:
                print('No hay turnos disponibles para el lunes')
        elif dia == '2':
            if martes1 == "":
                martes1 = nombrePaciente
                print(f'Turno reservado para {nombrePaciente} el martes a las 8:00\n\n')
                input('Presione Enter para continuar')
            elif martes2 == "":
                martes2 = nombrePaciente
                print(f'Turno reservado para {nombrePaciente} el martes a las 9:00\n\n')
                input('Presione Enter para continuar')
            elif martes3 == "":
                martes3 = nombrePaciente
                print(f'Turno reservado para {nombrePaciente} el martes a las 10:00\n\n')
                input('Presione Enter para continuar')
            elif martes4 == "":
                martes4 = nombrePaciente
                print(f'Turno reservado para {nombrePaciente} el martes a las 11:00\n\n')
                input('Presione Enter para continuar')
            else:
                print('No hay turnos disponibles para el martes')

    #opcion 2: cancelar turno
    if opcion == '2':
        dia = input('Qué día desea reservar? \n 1. lunes \n 2. martes \n\n')

        nombrePaciente = input('Ingrese el nombre del paciente \n\n')
        while not nombrePaciente.isalpha():
            print('El nombre no es válido, por favor ingrese solo letras \n\n')
            nombrePaciente = input('Ingrese el nombre del paciente \n\n')

        if dia == '1':
            if lunes1 == nombrePaciente:
                lunes1 = ""
                print(f'Turno cancelado para {nombrePaciente} el lunes a las 8:00\n\n')
            elif lunes2 == nombrePaciente:
                lunes2 = ""
                print(f'Turno cancelado para {nombrePaciente} el lunes a las 9:00\n\n')
            elif lunes3 == nombrePaciente:
                lunes3 = ""
                print(f'Turno cancelado para {nombrePaciente} el lunes a las 10:00\n\n')
            elif lunes4 == nombrePaciente:
                lunes4 = ""
                print(f'Turno cancelado para {nombrePaciente} el lunes a las 11:00\n\n')
            else:
                print('No se encontró un turno reservado para ese paciente el lunes')
        elif dia == '2':
            if martes1 == nombrePaciente:
                martes1 = ""
                print(f'Turno cancelado para {nombrePaciente} el martes a las 8:00\n\n')
            elif martes2 == nombrePaciente:
                martes2 = ""
                print(f'Turno cancelado para {nombrePaciente} el martes a las 9:00\n\n')
            elif martes3 == nombrePaciente:
                martes3 = ""
                print(f'Turno cancelado para {nombrePaciente} el martes a las 10:00\n\n')
            elif martes4 == nombrePaciente:
                martes4 = ""
                print(f'Turno cancelado para {nombrePaciente} el martes a las 11:00\n\n')
            else:
                print('No se encontró un turno reservado para ese paciente el martes')

    #opcion 3: ver agenda del día
    if opcion == '3':
        dia = input('Qué día desea ver? \n 1. lunes \n 2. martes \n\n')

        if dia == '1':
            print('Agenda del lunes:')
            print(f'Turno 1 - {lunes1 if lunes1 != "" else "(libre)"}')
            print(f'Turno 2 - {lunes2 if lunes2 != "" else "(libre)"}')
            print(f'Turno 3 - {lunes3 if lunes3 != "" else "(libre)"}')
            print(f'Turno 4 - {lunes4 if lunes4 != "" else "(libre)"}')
        elif dia == '2':
            print('Agenda del martes:')
            print(f'Turno 1 - {martes1 if martes1 != "" else "(libre)"}')
            print(f'Turno 2 - {martes2 if martes2 != "" else "(libre)"}')
            print(f'Turno 3 - {martes3 if martes3 != "" else "(libre)"}')
            print(f'Turno 4 - {martes4 if martes4 != "" else "(libre)"}')

    #opcion 4: ver resumen general
    if opcion == '4':
        ocupados_lunes = 0
        if lunes1 != "":
            ocupados_lunes += 1
        if lunes2 != "":
            ocupados_lunes += 1
        if lunes3 != "":
            ocupados_lunes += 1
        if lunes4 != "":
            ocupados_lunes += 1

        libres_lunes = 4 - ocupados_lunes

    
        ocupados_martes = 0
        if martes1 != "":
            ocupados_martes += 1
        if martes2 != "":
            ocupados_martes += 1
        if martes3 != "":
            ocupados_martes += 1
        if martes4 != "":
            ocupados_martes += 1

        libres_martes = 4 - ocupados_martes

        if ocupados_lunes > ocupados_martes:
            dia_mayor = "Lunes"
        elif ocupados_martes > ocupados_lunes:
            dia_mayor = "Martes"
        else:
            dia_mayor = "Empate"

        print("Resumen general de turnos:")
        print(f"Lunes -> Ocupados: {ocupados_lunes}, Libres: {libres_lunes}")
        print(f"Martes -> Ocupados: {ocupados_martes}, Libres: {libres_martes}")
        print(f"Día con más turnos: {dia_mayor}")

    #opcion 5: cerrar sistema
    if opcion == '5':
        print('Gracias! Hasta luego!')
        break
