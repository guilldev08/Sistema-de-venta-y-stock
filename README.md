# Sistema de supermercado

Programa de consola para administrar los productos, el stock, las ventas y los reportes de un supermercado. Los datos se guardan en archivos CSV dentro de la carpeta `datos`.

## Requisitos

- Python 3.10 o superior (el menú usa `match`/`case`).
- No requiere instalar paquetes adicionales.

## Cómo iniciar

1. Abre una terminal en la carpeta del proyecto.
2. Ejecuta:

   ```bash
   python menu.py
   ```

3. Escribe el número de la opción deseada y presiona Enter. En los submenús, elige **Atrás** para regresar y **Salir** para cerrar el programa.

## Opciones principales

### 1. Productos

- Registrar un producto con código, nombre, tipo o pasillo, marca y precio.
- Ver los productos y filtrarlos por marca o tipo.
- Consultar cuál es el producto de menor o mayor precio.
- Seleccionar un producto por su código para editar sus datos o eliminarlo.

El código debe ser único y el nombre no puede quedar vacío. El precio debe ser un número mayor que cero.

### 2. Stock

- Consultar las cantidades disponibles y cuándo se actualizaron.
- Buscar un producto por su código y establecer su cantidad actual. Se acepta cero, pero no cantidades negativas.

Los productos sin una cantidad registrada aparecen con stock `0` y como `sin actualizar`.

### 3. Ventas

- Crear una venta agregando productos por su código y cantidad.
- Quitar productos del carrito antes de pagar.
- Revisar subtotales y total.
- Confirmar el pago para guardar la venta, descontar el stock y mostrar un ticket.

Si la cantidad solicitada supera el stock disponible, el programa permite actualizarlo, continuar dejando el stock en cero al pagar o cancelar la operación.

### 4. Reportes

- Consultar ventas y ganancias por día, mes o año.
- Buscar el detalle de una venta por su número.
- Consultar los productos vendidos, ordenados por cantidad vendida o por nombre.

### 5. Salir

Cierra el programa.

## Archivos de datos

El programa guarda sus archivos en `datos/`:

- `productos.csv`: código, nombre, tipo, marca y precio.
- `stock.csv`: código del producto, cantidad y fecha de actualización.
- `ventas.csv`: número, fecha y total de cada venta.
- `sub_venta.csv`: productos, cantidades, precios y subtotales de cada venta.

Los archivos necesarios se crean con sus encabezados al usar las funciones correspondientes. No borres ni cambies los encabezados de los CSV, porque el sistema los usa para encontrar cada dato.
