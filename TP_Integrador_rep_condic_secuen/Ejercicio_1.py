# Ejercicio 1 "Caja del Kiosco"

nombre_cliente = input('Bienvenido, por favor ingrese nombre del cliente: \n')

while not nombre_cliente.isalpha():
    print('Nombre no válido, por favor ingrese solo letras')
    nombre_cliente = input('Bienvenido, por favor ingrese nombre del cliente: \n')

cantidad = input('¿Cuántos productos desea comprar?\n')


while not cantidad.isdigit():
    print('Número no válido, por favor ingrese un número entero')
    cantidad = input('¿Cuántos productos desea comprar?\n')


totalSinDescuento = 0
totalConDescuento = 0


if int(cantidad) > 0:
    for i in range(int(cantidad)):
        precio = input(f'Ingrese el precio del producto {i+1}: \n')
        while not precio.isdigit():
            print('Precio no válido, por favor ingrese un número entero')
            precio = input(f'Ingrese el precio del producto {i+1}: \n')

        precio = int(precio)

        tieneDescuento = input(f'¿El producto {i+1} tiene descuento? (s/n): \n')
        while tieneDescuento != 's' and tieneDescuento != 'n':
            print('Respuesta no válida, por favor ingrese "s" o "n"')
            tieneDescuento = input(f'¿El producto {i+1} tiene descuento? (s/n): \n')
        
        totalSinDescuento += precio

        if tieneDescuento == 's':
            precioFinal = precio * 0.9
        else:
            precioFinal = precio

        totalConDescuento += precioFinal

ahorroTotal = totalSinDescuento - totalConDescuento
promedioPorProducto = totalConDescuento / int(cantidad)

print(f'El total sin descuento es: {totalSinDescuento}')
print(f'El total con descuento es: {totalConDescuento}')
print(f'El ahorro total es: {ahorroTotal}')
print(f'El promedio por producto es: {promedioPorProducto:.2f}')