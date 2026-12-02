from productos import menu_productos
from stock import menu_stock
from venta import menu_ventas
from reporte import menu_reporte


def opciones(): #Se usa para cargar el menu
    print(r"""
        1. producto
        2. stock
        3. ventas
        4. reporte
        5. salir
    """)


print("""
+----------------------------------+
|           BIENVENIDO             |
+----------------------------------+
""")

while True:
    opciones()

    while True:
        try:
            respuesta = int(input("Ingrese un número: "))
            if 1 <= respuesta <= 5:
                break
            print("Se esperaba un número del 1 al 5.")
        except ValueError:
            print("Se esperaba un número entero.")

    match respuesta:
        case 1:
            # El registro y la busqueda de productos estan en productos.py
            menu_productos()

        case 2:
            # La tabla, el menu y la actualizacion del stock estan en stock.py
            menu_stock()
        case 3:
            # El carrito, el stock y las ventas se manejan en venta.py
            menu_ventas()
        case 4:
            # Los reportes leen ventas.csv y sub_venta.csv desde reporte.py
            menu_reporte()
        case 5:
            print("Hasta luego")
            break
