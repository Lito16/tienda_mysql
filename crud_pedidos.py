from db import get_connection


def crear_tabla():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pedidos (
            id INT AUTO_INCREMENT PRIMARY KEY,
            cliente VARCHAR(100) NOT NULL,
            producto VARCHAR(100) NOT NULL,
            cantidad INT NOT NULL,
            precio_unitario DECIMAL(10, 2) NOT NULL
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()
    print("Tabla 'pedidos' creada correctamente.")


def insertar_pedido(cliente, producto, cantidad, precio_unitario):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO pedidos (cliente, producto, cantidad, precio_unitario) VALUES (%s, %s, %s, %s)",
        (cliente, producto, cantidad, precio_unitario),
    )
    conn.commit()
    print(f"Pedido insertado con ID {cursor.lastrowid}.")
    cursor.close()
    conn.close()


def mostrar_pedidos():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pedidos")
    pedidos = cursor.fetchall()
    cursor.close()
    conn.close()

    if not pedidos:
        print("No hay pedidos registrados.")
        return

    print(f"\n{'ID':<5} {'Cliente':<20} {'Producto':<20} {'Cantidad':<10} {'Precio Unit.':<12}")
    print("-" * 70)
    for pedido in pedidos:
        id_, cliente, producto, cantidad, precio = pedido
        print(f"{id_:<5} {cliente:<20} {producto:<20} {cantidad:<10} {precio:<12.2f}")
    print()


def actualizar_cantidad(id_pedido, nueva_cantidad):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE pedidos SET cantidad = %s WHERE id = %s",
        (nueva_cantidad, id_pedido),
    )
    conn.commit()
    if cursor.rowcount == 0:
        print(f"No se encontró ningún pedido con ID {id_pedido}.")
    else:
        print(f"Cantidad del pedido {id_pedido} actualizada a {nueva_cantidad}.")
    cursor.close()
    conn.close()


def eliminar_pedido(id_pedido):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM pedidos WHERE id = %s", (id_pedido,))
    conn.commit()
    if cursor.rowcount == 0:
        print(f"No se encontró ningún pedido con ID {id_pedido}.")
    else:
        print(f"Pedido con ID {id_pedido} eliminado correctamente.")
    cursor.close()
    conn.close()
