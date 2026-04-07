from crud_pedidos import (
    crear_tabla,
    insertar_pedido,
    mostrar_pedidos,
    actualizar_cantidad,
    eliminar_pedido,
)


def menu():
    print("\n=== Gestión de Pedidos - Tienda Online ===")
    print("1. Crear tabla de pedidos")
    print("2. Insertar nuevo pedido")
    print("3. Mostrar todos los pedidos")
    print("4. Actualizar cantidad de un pedido")
    print("5. Eliminar un pedido")
    print("6. Salir")
    return input("Selecciona una opción: ").strip()


def main():
    while True:
        opcion = menu()

        if opcion == "1":
            crear_tabla()

        elif opcion == "2":
            cliente = input("Nombre del cliente: ").strip()
            producto = input("Producto: ").strip()
            try:
                cantidad = int(input("Cantidad: ").strip())
                precio_unitario = float(input("Precio unitario: ").strip())
            except ValueError:
                print("Error: la cantidad debe ser un entero y el precio un número.")
                continue
            insertar_pedido(cliente, producto, cantidad, precio_unitario)

        elif opcion == "3":
            mostrar_pedidos()

        elif opcion == "4":
            try:
                id_pedido = int(input("ID del pedido a actualizar: ").strip())
                nueva_cantidad = int(input("Nueva cantidad: ").strip())
            except ValueError:
                print("Error: introduce valores numéricos válidos.")
                continue
            actualizar_cantidad(id_pedido, nueva_cantidad)

        elif opcion == "5":
            try:
                id_pedido = int(input("ID del pedido a eliminar: ").strip())
            except ValueError:
                print("Error: el ID debe ser un número entero.")
                continue
            eliminar_pedido(id_pedido)

        elif opcion == "6":
            print("Saliendo del programa. ¡Hasta pronto!")
            break

        else:
            print("Opción no válida. Introduce un número del 1 al 6.")


if __name__ == "__main__":
    main()
