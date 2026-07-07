import mysql.connector
def obtener_conexion():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="6315Ar:i",
        database="db_minimarket"
    )
# =====================================================
# 1. MÓDULO: CLIENTES
# =====================================================
def registrar_cliente():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    print("\n--- REGISTRAR CLIENTE ---")
    apellidos = input("Apellidos: ")
    nombres = input("Nombres: ")
    dni = input("DNI: ")
    telefono = input("Telefono: ")
    direccion = input("Direccion: ")

    sql = """
    INSERT INTO cliente (apellidos, nombres, dni, telefono, direccion)
    VALUES (%s, %s, %s, %s, %s)
    """
    valores = (apellidos, nombres, dni, telefono, direccion)

    cursor.execute(sql, valores)
    conexion.commit()
    print("Cliente registrado correctamente.")

    cursor.close()
    conexion.close()

def mostrar_clientes():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    sql = "select* from cliente ORDER BY apellidos, nombres"
    cursor.execute(sql)
    filas = cursor.fetchall()

    print("\n=======================================")
    print("          LISTADO DE CLIENTES          ")
    print("=======================================")
    for fila in filas:
        print(f"Código    : {fila[0]}")
        print(f"Apellidos : {fila[1]}")
        print(f"Nombres   : {fila[2]}")
        print(f"DNI       : {fila[3]}")
        print(f"Teléfono  : {fila[4]}")
        print(f"Dirección : {fila[5]}")
        print("-" * 40)

    cursor.close()
    conexion.close()

# =====================================================
# 2. MÓDULO: CATEGORÍAS
# =====================================================
def registrar_categoria():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    print("\n--- REGISTRAR CATEGORÍA ---")
    nombre = input("Nombre categoria: ")
    descripcion = input("Descripcion: ")

    sql = "INSERT INTO categoria (nombre, descripcion) VALUES (%s, %s)"
    cursor.execute(sql, (nombre, descripcion))
    conexion.commit()
    print("Categoria registrada correctamente.")

    cursor.close()
    conexion.close()

def mostrar_categorias():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    sql = "select * from categoria"
    cursor.execute(sql)
    filas = cursor.fetchall()

    print("\n=======================================")
    print("         LISTADO DE CATEGORIAS         ")
    print("=======================================")
    for fila in filas:
        print(f"Código      : {fila[0]}")
        print(f"Nombre      : {fila[1]}")
        print(f"Descripción : {fila[2]}")
        print("-" * 40)

    cursor.close()
    conexion.close()

# =====================================================
# 3. MÓDULO: PROVEEDORES
# =====================================================
def registrar_proveedor():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    print("\n--- REGISTRAR PROVEEDOR ---")
    razon_social = input("Razon Social: ")
    ruc = input("RUC: ")
    telefono = input("Telefono: ")
    direccion = input("Direccion: ")
    
    sql = """
    INSERT INTO proveedor (razon_social, ruc, telefono, direccion)
    VALUES (%s, %s, %s, %s)
    """
    valores = (razon_social, ruc, telefono, direccion)

    cursor.execute(sql, valores)
    conexion.commit()
    print("Proveedor registrado correctamente.")

    cursor.close()
    conexion.close()

def mostrar_proveedores():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    sql = "select * from proveedor"
    cursor.execute(sql)
    filas = cursor.fetchall()

    print("\n=======================================")
    print("         LISTADO DE PROVEEDORES        ")
    print("=======================================")
    for fila in filas:
        print(f"Código       : {fila[0]}")
        print(f"Razón Social : {fila[1]}")
        print(f"RUC          : {fila[2]}")
        print(f"Teléfono     : {fila[3]}")
        print(f"Dirección    : {fila[4]}")
        print("-" * 50)

    cursor.close()
    conexion.close()

# =====================================================
# 4. MÓDULO: PRODUCTOS (CRUD Completo)
# =====================================================
def registrar_producto():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    print("\n--- REGISTRAR PRODUCTO ---")
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio: "))
    stock = int(input("Stock: "))
    id_categoria = int(input("ID Categoria: "))
    id_proveedor = int(input("ID Proveedor: "))

    sql = """
    INSERT INTO producto (nombre, precio, stock, id_categoria, id_proveedor)
    VALUES (%s, %s, %s, %s, %s)
    """
    valores = (nombre, precio, stock, id_categoria, id_proveedor)

    cursor.execute(sql, valores)
    conexion.commit()
    print("Producto registrado correctamente.")

    cursor.close()
    conexion.close()

def mostrar_productos():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    sql = "select id_producto, nombre, precio, stock from producto"
    cursor.execute(sql)
    filas = cursor.fetchall()

    print("\n=======================================")
    print("          LISTADO DE PRODUCTOS         ")
    print("=======================================")
    if len(filas) == 0:
        print("No existen productos registrados.")
    else:
        for fila in filas:
            print(f"Código : {fila[0]}")
            print(f"Nombre : {fila[1]}")
            print(f"Precio : S/. {fila[2]}")
            print(f"Stock  : {fila[3]}")
            print("-" * 50)

    cursor.close()
    conexion.close()

def consultar_producto():
    print("\n--- CONSULTAR PRODUCTO ---")
    id_producto = input("Codigo del producto: ")

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    sql = "SELECT * FROM producto WHERE id_producto=%s"
    cursor.execute(sql, (id_producto,))
    fila = cursor.fetchone()

    if fila is not None:
        print("-" * 30)
        print("Código :", fila[0])
        print("Nombre :", fila[1])
        print("Precio :", fila[2])
        print("Stock  :", fila[3])
        print("-" * 30)
    else:
        print("Producto no encontrado.")

    cursor.close()
    conexion.close()

def modificar_producto():
    print("\n--- MODIFICAR PRODUCTO ---")
    id_producto = input("Codigo del producto: ")

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    sql_buscar = "SELECT * FROM producto WHERE id_producto=%s"
    cursor.execute(sql_buscar, (id_producto,))
    fila = cursor.fetchone()

    if fila is None:
        print("Producto no encontrado.")
    else:
        print("\n[Datos actuales]")
        print("Nombre :", fila[1])
        print("Precio :", fila[2])
        print("Stock  :", fila[3])
        print("-" * 30)

        nombre = input("Nuevo nombre: ")
        precio = float(input("Nuevo precio: "))
        stock = int(input("Nuevo stock: "))

        sql = """
        UPDATE producto
        SET nombre=%s, precio=%s, stock=%s
        WHERE id_producto=%s
        """
        cursor.execute(sql, (nombre, precio, stock, id_producto))
        conexion.commit()
        print("Producto actualizado con éxito.")

    cursor.close()
    conexion.close()

def eliminar_producto():
    print("\n--- ELIMINAR PRODUCTO ---")
    id_producto = input("Codigo del producto: ")

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    sql = "SELECT * FROM producto WHERE id_producto=%s"
    cursor.execute(sql, (id_producto,))
    fila = cursor.fetchone()

    if fila is None:
        print("Producto no encontrado.")
    else:
        respuesta = input(f"¿Seguro que desea eliminar '{fila[1]}'? (S/N): ")
        if respuesta.upper() == "S":
            sql = "DELETE FROM producto WHERE id_producto=%s"
            cursor.execute(sql, (id_producto,))
            conexion.commit()
            print("Producto eliminado.")
        else:
            print("Operación cancelada.")

    cursor.close()
    conexion.close()

# =====================================================
# 5. MÓDULO: VENTAS Y REPORTES
# =====================================================
def registrar_venta():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    print("\n--- REGISTRAR NUEVA VENTA ---")
    id_cliente = int(input("ID Cliente: "))
    id_usuario = int(input("ID Usuario: "))

    sql = """
    INSERT INTO venta (fecha, total, id_cliente, id_usuario)
    VALUES (NOW(), 0, %s, %s)
    """
    cursor.execute(sql, (id_cliente, id_usuario))
    id_venta = cursor.lastrowid
    total = 0

    while True:
        id_producto = int(input("\nID Producto a vender: "))
        cantidad = int(input("Cantidad: "))

        sql_producto = "select precio from producto WHERE id_producto=%s"
        cursor.execute(sql_producto, (id_producto,))
        producto = cursor.fetchone()

        if producto is None:
            print(" El producto no existe. Intente con otro código.")
            continue

        precio = float(producto[0])
        subtotal = precio * cantidad
        total += subtotal

        sql_detalle = """
        INSERT INTO detalle_venta (id_venta, id_producto, cantidad, precio_unitario, subtotal)
        VALUES (%s, %s, %s, %s, %s)
        """
        valores = (id_venta, id_producto, cantidad, precio, subtotal)
        cursor.execute(sql_detalle, valores)

        sql_stock = "UPDATE producto SET stock = stock - %s WHERE id_producto=%s"
        cursor.execute(sql_stock, (cantidad, id_producto))

        respuesta = input("¿Desea agregar otro producto al carrito? (S/N): ")
        if respuesta.upper() != "S":
            break

    sql_total = "UPDATE venta SET total=%s WHERE id_venta=%s"
    cursor.execute(sql_total, (total, id_venta))
    conexion.commit()

    print(f"\n Venta registrada correctamente. ID Venta: {id_venta}. Total: S/. {total}")
    cursor.close()
    conexion.close()

def reporte_ventas():
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    sql = """
    SELECT v.id_venta, CONCAT(c.nombres, ' ', c.apellidos), v.fecha, v.total
    FROM venta v
    INNER JOIN cliente c ON v.id_cliente = c.id_cliente
    ORDER BY v.id_venta
    """
    cursor.execute(sql)
    filas = cursor.fetchall()

    print("\n=======================================")
    print("           REPORTE DE VENTAS           ")
    print("=======================================")
    for fila in filas:
        print(f"Venta N°  : {fila[0]}")
        print(f"Cliente   : {fila[1]}")
        print(f"Fecha     : {fila[2]}")
        print(f"Total     : S/. {fila[3]}")
        print("-" * 60)

    cursor.close()
    conexion.close()


# =====================================================
# BUCLE PRINCIPAL DEL MENÚ (EJECUCIÓN)
# =====================================================
while True:
    print("\n===================================")
    print("   SISTEMA DE GESTION MINIMARKET   ")
    print("===================================")
    print("1. Registrar Cliente")
    print("2. Mostrar Clientes")
    print("3. Registrar Categoria")
    print("4. Mostrar Categorias")
    print("5. Registrar Proveedor")
    print("6. Mostrar Proveedores")
    print("7. Registrar Producto")
    print("8. Mostrar Productos")
    print("9. Registrar Venta")
    print("10. Reporte de Ventas")
    print("11. Salir")
    print("===================================")

    try:
        op = int(input("Ingrese opcion: "))
    except ValueError:
        print("Por favor, ingrese un número válido del menú.")
        continue

    match op:
        case 1: registrar_cliente()
        case 2: mostrar_clientes()
        case 3: registrar_categoria()
        case 4: mostrar_categorias()
        case 5: registrar_proveedor()
        case 6: mostrar_proveedores()
        case 7: registrar_producto()
        case 8: mostrar_productos()
        case 9: registrar_venta()
        case 10: reporte_ventas()
        case 11:
            print("\nGracias por usar el sistema. ¡Programa finalizado!")
            break
        case _:
            print(" Opcion incorrecta. Intente de nuevo.")
