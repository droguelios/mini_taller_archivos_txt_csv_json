from app import crear_archivo_txt, guardar_csv, guardar_json, agregar, mostrar, buscar, eliminar,actualizar
crear_archivo_txt

inventario = []

def menu():
    while True:
        print("inventario")
        print("1. agregar producto")
        print("2. mostrar inventario")
        print("3. buscar producto")
        print("4. eliminar producto")
        print("5. actualizar inventario")
        print("6. guardar en TXT")
        print("7. guardar en CSV")
        print("8. guardar en JSON")
        print("9, cargar inventario.txt")
        print("0. salir")

        try:
            opcion = int(input("Elige una opción: "))
        except ValueError:
            print("ingresa numeros no letras gracias")
            continue   

        if opcion == 1:
            agregar(inventario)

        elif opcion == 2:
            mostrar(inventario)

        elif opcion == 3:
            buscar(inventario)

        elif opcion == 4:
            eliminar(inventario)

        elif opcion == 5:
            actualizar(inventario)

        elif opcion == 6:
            nombre = input("nombre del archivo TXT (ej: inventario.txt): ")
            print(crear_archivo_txt(nombre, inventario))

        elif opcion == 7:
            nombre = input("nombre del archivo CSV (ej: inventario.csv): ")
            guardar_csv(nombre, inventario)
            print("Inventario guardado en CSV")

        elif opcion == 8:
            nombre = input("nombre del archivo JSON (ej: inventario.json): ")
            guardar_json(nombre, inventario)
            print("Inventario guardado en JSON")
        
        elif opcion == 9:
          crear_archivo_txt("cargando inventario.txt",inventario)
          print("inventario cargado")

        elif opcion == 0:
            print("Saliendo")
            break

        else:
            print("opción inválida")
menu()