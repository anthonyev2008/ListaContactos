lista_contactos = {}
def ver_menu():
    print("\n--- SISTEMA DE GESTIÓN DE CONTACTOS ---")
    print("1. Agregar contacto")
    print("2. Mostrar todos los contactos")
    print("3. Buscar un contacto")
    print("4. Eliminar un contacto")
    print("5. Salir")
while True: 
    ver_menu()
    opcion= input("Selecciona una opcion (1-5): ")
    if opcion == "1":
        print()
        nombre = input("Introduce el nombre del contacto: ").capitalize()
        telefono = input("Introduce el numero de telefono: ")
        lista_contactos[nombre] = telefono
        print(f"\nContacto {nombre} se ha guardado correctamente")
    elif opcion == "2":
        if not lista_contactos:
            print("\n--- No existen contactos ---")
        else:
         print("\n--- CONTACTOS ---")
         for nombre, telefono in lista_contactos.items():
            print(f"Nombre: {nombre} | Teléfono: {telefono}")   
    elif opcion == "3":
        nombre= input("Nombre del Contacto: ").capitalize()
        if nombre in lista_contactos:
            print(f"\nEl teléfono de {nombre} es: {lista_contactos[nombre]}")
        else:
            print("\nContacto no encontrado")
    elif opcion == "4":
        nombre= input("Contacto a eliminar: ").capitalize()
        if nombre in lista_contactos:
            del lista_contactos[nombre]
            print(f"\nContacto {nombre} eliminado.")
        else:
            print("\nContacto no encontrado")
            
    elif opcion == "5":
        print("\nGracias por usar")
        break
else:
    print("Opcion no valida, intente de nuevo")
