import sqlite3
from datetime import datetime


empleados = {
    1001: "Doña Juany",
    1002: "Maria",
    1003: "Roberto",
    1004: "Monica",
    1005: "Alberto",
}


def pedir_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Ingrese un número entero válido.")


def crear_base(conexion):
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY,
            nombre TEXT,
            precio REAL,
            stock INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ventas (
            fecha TEXT,
            empleado TEXT,
            producto TEXT,
            cantidad INTEGER,
            total REAL
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM productos")
    if cursor.fetchone()[0] == 0:
        inventario_inicial = [
            (1, "Sabritas 45g", 18.00, 30),
            (2, "Cheetos 40g", 16.50, 25),
            (3, "Refresco 600ml", 22.00, 40),
            (4, "Agua 500ml", 12.00, 35),
            (5, "Paleta de agua", 5.00, 50),
            (6, "Chicle individual", 3.00, 60),
            (7, "Galleta chocobar", 8.50, 20),
            (8, "Doritos 70g", 21.00, 18),
        ]
        cursor.executemany(
            "INSERT INTO productos (id, nombre, precio, stock) VALUES (?, ?, ?, ?)",
            inventario_inicial
        )

    conexion.commit()


def mostrar_inventario(cursor):
    cursor.execute("SELECT id, nombre, precio, stock FROM productos ORDER BY id")
    productos = cursor.fetchall()

    print("\n--- INVENTARIO ---")
    print(f"{'ID':<4}{'Producto':<18}{'Precio':<10}{'Stock':<6}")
    for id_, nombre, precio, stock in productos:
        print(f"{id_:<4}{nombre:<18}${precio:<10.2f}{stock:<6}")


def registrar_venta(conexion, empleado):
    cursor = conexion.cursor()
    mostrar_inventario(cursor)

    id_producto = pedir_entero("Ingrese el ID del producto vendido (0 para cancelar): ")
    if id_producto == 0:
        print("Venta cancelada.")
        return

    cursor.execute("SELECT nombre, precio, stock FROM productos WHERE id = ?", (id_producto,))
    producto = cursor.fetchone()

    if producto is None:
        print("Producto no encontrado, intente de nuevo.")
        return

    nombre, precio, stock = producto

    if stock == 0:
        print(f"No hay existencias de {nombre}.")
        return

    cantidad = pedir_entero("Ingrese la cantidad vendida: ")

    if cantidad < 0:
        print("La cantidad no puede ser negativa.")
        return
    if cantidad == 0:
        print("Venta cancelada.")
        return
    if cantidad > stock:
        print(f"No hay suficiente stock. Solo quedan {stock} piezas.")
        return

    total = precio * cantidad
    fecha = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("UPDATE productos SET stock = ? WHERE id = ?", (stock - cantidad, id_producto))
    cursor.execute("""
        INSERT INTO ventas (fecha, empleado, producto, cantidad, total)
        VALUES (?, ?, ?, ?, ?)
    """, (fecha, empleado, nombre, cantidad, total))
    conexion.commit()

    print(f"\nVenta registrada: {cantidad} x {nombre}")
    print(f"Total de la venta: ${total:.2f}")
    print("Venta guardada correctamente.")


def reporte_del_dia(conexion):
    """Monitoreo: muestra las ventas de hoy y el total vendido."""
    cursor = conexion.cursor()
    hoy = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("""
        SELECT producto, cantidad, total, empleado FROM ventas
        WHERE fecha = ? ORDER BY rowid
    """, (hoy,))
    ventas = cursor.fetchall()

    print(f"\n--- REPORTE DE VENTAS DEL DÍA ({hoy}) ---")

    if len(ventas) == 0:
        print("Aún no hay ventas registradas hoy.")
        return

    total_dia = 0.0
    for producto, cantidad, total, empleado in ventas:
        print(f"{producto} x{cantidad} = ${total:.2f} (atendió: {empleado})")
        total_dia += total

    print(f"\nTOTAL VENDIDO HOY: ${total_dia:.2f}")

    cursor.execute("SELECT COUNT(*) FROM ventas")
    print(f"Ventas registradas en total (histórico): {cursor.fetchone()[0]}")


def main():
    conexion = sqlite3.connect("tienda.db")

    try:
        crear_base(conexion)
        cursor = conexion.cursor()

        print("=== TIENDA DE DOÑA JUANY ===")
        print("1. Ingresar usuario")
        print("2. Salir")
        opcion = pedir_entero("Seleccione una opción: ")

        if opcion == 2:
            print("Saliendo del programa. ¡Hasta luego!")
            return
        elif opcion != 1:
            print("Opción no válida.")
            return

        while True:
            numero_empleado = pedir_entero("Ingrese el número de empleado: ")
            if numero_empleado in empleados:
                empleado = empleados[numero_empleado]
                print(f"Bienvenido: {empleado}")
                break
            print("Empleado no encontrado, intente de nuevo.")

        while True:
            print("\n1. Registrar venta")
            print("2. Consultar inventario")
            print("3. Reporte de ventas del día")
            print("4. Salir")
            opcion = pedir_entero("Seleccione una opción: ")

            if opcion == 1:
                registrar_venta(conexion, empleado)

            elif opcion == 2:
                mostrar_inventario(cursor)

            elif opcion == 3:
                reporte_del_dia(conexion)

            elif opcion == 4:
                print("Saliendo del programa. ¡Hasta luego!")
                break

            else:
                print("Opción no válida.")

    finally:
        conexion.close()


if __name__ == "__main__":
    main()