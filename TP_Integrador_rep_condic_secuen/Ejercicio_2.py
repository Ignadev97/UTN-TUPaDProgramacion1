usuarioCorrecto = 'alumno'
claveCorrecta = 'python123'

usuarioIngresado = input('Ingrese su usuario: ')
claveIngresada = input('Ingrese su clave: ')

intento = 1

for intento in range(3):
    if usuarioIngresado == usuarioCorrecto and claveIngresada == claveCorrecta:
        print('Acceso concedido.')

        opcion =input('Elija una opción: \n 1)Estado 2) Cambiar Clave 3) Mensaje 4) Salir \n\n')

        while not opcion.isdigit():
            print('Opción no válida, ingrese un número válido')
            opcion = input('Elija una opción: \n 1)Estado 2) Cambiar Clave 3) Mensaje 4) Salir \n\n')

        while opcion != '1' and opcion != '2' and opcion != '3' and opcion != '4':
            print('Opción fuera de rango. Ingrese una opción entre 1 y 4')
            opcion = input('Elija una opción: \n 1)Estado 2) Cambiar Clave 3) Mensaje 4) Salir \n\n')

        if opcion == '1':
            print('Inscripto')
            salirPresionado = input('Presione enter para volver al menú principal \n\n')

        elif opcion == '2':
            nuevaClave = input('Ingrese su nueva clave:\n Nota: debe tener al menos 6 caracteres \n\n ')

            if len(nuevaClave) < 6:
                print('La clave debe tener al menos 6 caracteres. Intente nuevamente.')
                continue
            
            confirmacionClave = input('Confirme su nueva clave:\n ')

            if nuevaClave == confirmacionClave:
                claveCorrecta = nuevaClave
                print('Clave cambiada exitosamente.')
                break
            else:
                print('Las claves no coinciden. Intente nuevamente.')
        elif opcion == '3':
            print('Esperamos que los éxitos lleguen pronto!! Spoiler:llegarán!!')
            salirPresionado = input('Presione enter para volver al menú principal \n\n')
        elif opcion == '4':
            print('¡Hasta luego!')
            break

    elif intento < 2:
        print('Atención! Tiene solo 3 intentos para ingresar correctamente sus datos.')
        print('Usuario o clave incorrectos. Intente nuevamente.')
        usuarioIngresado = input('Ingrese su usuario: ')
        claveIngresada = input('Ingrese su clave: ')
    if intento == 2:
        print('Has agotado tus intentos. Acceso bloqueado.')

