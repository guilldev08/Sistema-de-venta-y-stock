import csv
import os

#Define la ubicación de los archivos .csv 
BASE_DIR = os.path.dirname(os.path.abspath(__file__))#busca la carpeta donde esta guardado el sistema
ARCHIVO = os.path.join(BASE_DIR, "datos", "productos.csv")#arma la ruta hacia la carpeta donde va a estar el archivo csv
COLUMNAS = ["codigo", "nombre", "tipo", "marca", "precio"]#define las columnas del archivo


def menu_productos(): #Se encarga de la navegación en el aparto productos
    while True:
        print(r"""
            1. Registrar producto
            2. Buscar productos
            3. Atras
        """)

        while True:
            try:
                opcion = int(input("Ingrese un número: "))
                if opcion in (1, 2, 3):
                    break
                print("Se esperaba un número del 1 al 3.")
            except ValueError:
                print("Se esperaba un número entero.")

        if opcion == 1:
            while True:
                print("Registrar codigo")
                codigo = input()

                print("Ingresar nombre del producto")
                nombre = input()

                print("Ingresar tipo o pasillo del producto")
                tipo = input()

                print("Ingresar marca del producto")
                marca = input()

                while True:
                    try:
                        print("Ingresar el precio del producto")
                        precio = float(input())
                        if precio > 0:
                            break
                        print("El precio debe ser mayor a cero.")
                    except ValueError:
                        print("Se esperaba un precio numérico.")

                if registrar_producto(codigo, nombre, tipo, marca, precio):
                    print("Producto registrado.")
                print("1. Registrar otro")
                print("2. Atras")

                while True:
                    try:
                        opcion = int(input())
                        if opcion in (1, 2):
                            break
                        print("Se esperaba un 1 o un 2.")
                    except ValueError:
                        print("Se esperaba un número entero.")

                if opcion == 2:
                    break

        elif opcion == 2:
            while True:
                listar_productos()
                print(r"""
                    1. Filtrar por marca
                    2. Filtrar por tipo
                    3. Filtrar por precio
                    4. Atras
                    5. Seleccionar producto
                """)

                while True:
                    try:
                        opcion = int(input("Ingrese un número: "))
                        if opcion in (1, 2, 3, 4, 5):
                            break
                        print("Se esperaba un número del 1 al 5.")
                    except ValueError:
                        print("Se esperaba un número entero.")

                if opcion == 1:
                    marcas = mostrar_marcas()
                    if marcas:
                        while True:
                            try:
                                print("Elegir el número de la marca")
                                opcion_marca = int(input())
                                if 1 <= opcion_marca <= len(marcas):
                                    break
                                print("El número no corresponde a una marca.")
                            except ValueError:
                                print("Se esperaba un número entero.")

                        marca = marcas[opcion_marca - 1]
                        filtrar_por_marca(marca)
                    else:
                        print("No hay marcas para mostrar.")
                elif opcion == 2:
                    print("Ingresar tipo buscar")
                    tipo = input()
                    filtrar_por_tipo(tipo)
                elif opcion == 3:
                    print("""
                        1. Precio más bajo
                        2. Precio más alto
                        3. Atras
                    """)
                    while True:
                        try:
                            opcion_precio = int(input("Ingrese un número: "))
                            if opcion_precio in (1, 2, 3):
                                break
                            print("Se esperaba un número del 1 al 3.")
                        except ValueError:
                            print("Se esperaba un número entero.")
                    if opcion_precio in (1, 2):
                        filtrar_por_precio(opcion_precio)
                elif opcion == 4:
                    break
                elif opcion == 5:
                    seleccionar_producto()

        else:
            break


def crear_archivo_si_no_existe():
    # Si el archivo no existe o esta vacio, se crea con el nombre de las columnas.
    if not os.path.exists(ARCHIVO) or os.path.getsize(ARCHIVO) == 0:#comprueba la existencia del archivo 
        with open(ARCHIVO, "w", newline="", encoding="utf-8") as archivo:#crea el arvhivo desde cero 
            escritor = csv.writer(archivo)#selecciona el arhivo a escribir
            escritor.writerow(COLUMNAS)#escribe las columnas en el el arhivo


def leer_productos():#trae del csv los datos y los mete en un diccionario

    crear_archivo_si_no_existe()
    productos = []

    with open(ARCHIVO, "r", newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)#interpreta la primera linea como encabezados

        for producto in lector:
            productos.append(producto)

    return productos


def guardar_productos(productos):
    # Se usa para reescribir el archivo completo (editar o eliminar).
    with open(ARCHIVO, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=COLUMNAS)
        escritor.writeheader()
        escritor.writerows(productos)


def imprimir_tabla(productos): #muestra como tabla todos los productos
    print("-" * 82)
    print(f"{'CODIGO':<10} {'NOMBRE':<22} {'TIPO':<20} {'MARCA':<15} {'PRECIO':>10}")
    print("-" * 82)

    for producto in productos:
        print(
            f"{producto['codigo']:<10} "
            f"{producto['nombre']:<22} "
            f"{producto['tipo']:<20} "
            f"{producto['marca']:<15} "
            f"{producto['precio']:>10}"
        )

    print("-" * 82)


def existe_codigo(codigo): # normaliza el codigo en minúsculas para buscar si existe el codigo
    for producto in leer_productos():
        if producto["codigo"].lower() == codigo.lower():
            return True

    return False


def buscar_por_codigo(codigo): #busca el codigo
    for producto in leer_productos():
        if producto["codigo"].lower() == codigo.lower():
            return producto

    return None


def registrar_producto(codigo, nombre, tipo, marca, precio): #trae las variables dentro del parentesis para escribir un nuevo producto en el csv 
    codigo = codigo.strip()
    nombre = nombre.strip()
    tipo = tipo.strip()
    marca = marca.strip()

    if codigo == "" or nombre == "":
        print("El codigo y el nombre no pueden estar vacios.")
        return False

    if existe_codigo(codigo):
        print("Ya existe un producto con ese codigo.")
        return False

    # Si el precio es entero se guarda sin decimales (1450 en vez de 1450.0).
    precio = float(precio)
    if precio % 1 == 0:
        precio = int(precio)

    with open(ARCHIVO, "a", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow([codigo, nombre, tipo, marca, precio])

    return True


def listar_productos(): #verifica si existen productos 
    productos = leer_productos()

    if not productos:
        print("No hay productos registrados.")
        return

    imprimir_tabla(productos)


def mostrar_marcas(): 
    marcas = set() #guarda elementos sin repetir 

    for producto in leer_productos():
        if producto["marca"].strip() != "":

            marcas.add(producto["marca"])

    marcas_ordenadas = sorted(marcas)

    print("\n--- MARCAS DISPONIBLES ---")

    if not marcas_ordenadas:
        print("No hay marcas para mostrar.")
        return []

    for i in range(len(marcas_ordenadas)):
        print(f"{i + 1}. {marcas_ordenadas[i]}")

    # Devuelve la lista para que menu.py pueda buscar la marca elegida.
    return marcas_ordenadas


def filtrar_por_marca(marca_busqueda): #busca por una marca en especifico y devuelve 
    encontrados = []

    for producto in leer_productos():
        if producto["marca"].lower() == marca_busqueda.lower():
            encontrados.append(producto)

    if encontrados:
        imprimir_tabla(encontrados)
    else:
        print("No se encontraron productos de esa marca.")


def filtrar_por_tipo(tipo_busqueda):
    tipo_busqueda = tipo_busqueda.strip()#quita espacios en blanco 

    if tipo_busqueda == "":
        print("Debe ingresar un tipo para buscar.")
        return

    encontrados = []

    for producto in leer_productos():
        # "in" permite buscar una parte del tipo, por ejemplo "bebida".
        if tipo_busqueda.lower() in producto["tipo"].lower():
            encontrados.append(producto)

    if encontrados:
        imprimir_tabla(encontrados)
    else:
        print("No se encontraron productos de ese tipo.")


def filtrar_por_precio(opcion):
    productos = leer_productos()

    if not productos:
        print("No hay productos registrados.")
        return

    elegido = productos[0]

    for producto in productos:
        if opcion == 1:
            # Opcion 1: precio mas bajo.
            if float(producto["precio"]) < float(elegido["precio"]):
                elegido = producto
        else:
            # Opcion 2: precio mas alto.
            if float(producto["precio"]) > float(elegido["precio"]):
                elegido = producto

    if opcion == 1:
        print("\nProducto de menor precio:")
    else:
        print("\nProducto de mayor precio:")

    imprimir_tabla([elegido])


def pedir_numero(mensaje, minimo, maximo):
    while True:
        try:
            numero = int(input(mensaje))
            if minimo <= numero <= maximo:
                return numero
            print(f"Se esperaba un numero del {minimo} al {maximo}.")
        except ValueError:
            print("Se esperaba un numero entero.")


def pedir_precio():
    while True:
        try:
            precio = float(input("Ingresar el nuevo precio: "))
            if precio <= 0:
                print("El precio debe ser mayor a cero.")
                continue #pertenece a try, hace que salte al siguiente intento
            return precio
        except ValueError:
            print("Se esperaba un precio numerico.")


def editar_producto(codigo):
    productos = leer_productos()
    producto = None

    for p in productos:
        if p["codigo"].lower() == codigo.lower():
            producto = p
            break

    if producto is None:
        print("No existe un producto con ese codigo.")
        return None

    while True:
        print(f"""
            Producto: {producto['codigo']} - {producto['nombre']}
            1. Editar codigo
            2. Editar nombre
            3. Editar tipo
            4. Editar marca
            5. Editar precio
            6. Atras
        """)

        opcion = pedir_numero("Ingrese un numero: ", 1, 6)

        if opcion == 6:
            break

        if opcion == 1:
            print("Ingresar nuevo codigo")
            nuevo_codigo = input().strip()

            if nuevo_codigo == "":
                print("El codigo no puede estar vacio.")
                continue

            # No se permite usar el codigo de otro producto.
            if nuevo_codigo.lower() != producto["codigo"].lower() and existe_codigo(nuevo_codigo):
                print("Ya existe otro producto con ese codigo.")
                continue

            producto["codigo"] = nuevo_codigo

        elif opcion == 2:
            print("Ingresar nuevo nombre")
            nuevo_nombre = input().strip()

            if nuevo_nombre == "":
                print("El nombre no puede estar vacio.")
                continue

            producto["nombre"] = nuevo_nombre

        elif opcion == 3:
            print("Ingresar nuevo tipo o pasillo")
            producto["tipo"] = input().strip()

        elif opcion == 4:
            print("Ingresar nueva marca")
            producto["marca"] = input().strip()

        elif opcion == 5:
            precio = pedir_precio()

            # Si el precio es entero se guarda sin decimales.
            if precio % 1 == 0:
                precio = int(precio)

            producto["precio"] = precio

        # Cada cambio se guarda en el archivo.
        guardar_productos(productos)
        print("Producto actualizado.")

    return producto


def eliminar_producto(codigo):
    productos = leer_productos()
    productos_restantes = []
    eliminado = False

    for producto in productos:
        if producto["codigo"].lower() == codigo.lower():
            eliminado = True
        else:
            productos_restantes.append(producto)

    if not eliminado:
        print("No existe un producto con ese codigo.")
        return False

    guardar_productos(productos_restantes)
    print("Producto eliminado.")
    return True


def seleccionar_producto():
    if not leer_productos():
        print("No hay productos registrados.")
        return

    # Se pide el codigo hasta que exista o hasta que el usuario presione Enter.
    while True:
        print("Ingrese el codigo del producto (Enter para volver)")
        codigo = input().strip()

        if codigo == "":
            return

        producto = buscar_por_codigo(codigo)

        if producto is not None:
            break

        print("No existe un producto con ese codigo.")

    imprimir_tabla([producto])

    while True:
        print("""
            1. Editar
            2. Eliminar
            3. Atras
        """)

        opcion = pedir_numero("Ingrese un numero: ", 1, 3)

        if opcion == 1:
            producto = editar_producto(producto["codigo"])

            if producto is None:
                return

            imprimir_tabla([producto])

        elif opcion == 2:
            print("Seguro que desea eliminar el producto?")
            print("1. Si")
            print("2. No")
            confirmacion = pedir_numero("Ingrese un numero: ", 1, 2)

            if confirmacion == 1:
                eliminar_producto(producto["codigo"])
                return

        else:
            return
