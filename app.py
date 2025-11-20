import csv
import json

inventario = []


def crear_archivo_txt(nombre_archivo, inventario):
    with open(nombre_archivo, "w", encoding="utf-8") as file:
        for item in inventario:
            file.write(f"{item["nombre"]}, {item["precio"]}, {item["cantidad"]}")
    return f"Archivo {nombre_archivo} creado correctamente"

def cargar_archivto_txt(nombre_archivo,inventario):
    inventario.clear()
    with open (nombre_archivo, "r", ) as file:
        for linea in file:
            nombre,precio,cantidad=linea.strip(",")
            inventario.append({
                "nombre":nombre,
                "precio": precio,
                "cantidad":cantidad,
            })


def guardar_csv(nombre_archivo, inventario):
    with open(nombre_archivo, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["nombre", "precio", "cantidad"])
        for producto in inventario:
            writer.writerow([producto["nombre"], producto["precio"], producto["cantidad"]])
    print("Inventario guardado en CSV")


def guardar_json(nombre_archivo, inventario):
    with open(nombre_archivo, "w", encoding="utf-8") as f:
        json.dump(inventario, f, indent=4, ensure_ascii=False)
    print("Inventario guardado en JSON")


def agregar(inventario):
    nombre = input("Agrega un producto: ").lower().strip()
    precio = float(input("Agrega un precio: "))
    cantidad = int(input("Ingresa una cantidad: "))

    inventario.append({
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    })
    print("Producto agregado correctamente.")


def mostrar(inventario):
    if not inventario:
        print("No hay nada en el inventario.")
        return
    print("Inventario actual:")
    for producto in inventario:
        print(f"nombre: {producto['nombre']}, precio: {producto['precio']}, cantidad: {producto['cantidad']}")


def buscar(inventario):
    if not inventario:
        print("No hay nada")
        return

    nombre_buscar = input("¿Qué producto deseas buscar?: ").lower().strip()

    for producto in inventario:
        if producto["nombre"] == nombre_buscar:
            print(f"Aquí está el producto: {producto['nombre']}, {producto['precio']}, {producto['cantidad']}")
            return

    print("No se encontró el producto.")


def eliminar(inventario):
    if not inventario:
        print("No hay nada para eliminar")
        return
    nombre_a_eliminar = input("Ingresa el nombre del producto a eliminar: ").lower().strip()
    for producto in inventario:
        if producto["nombre"] == nombre_a_eliminar:
            inventario.remove(producto)
            print(f"El producto '{nombre_a_eliminar}' fue eliminado.")
        

    print("El producto no existe.")
def actualizar(inventario):
    if not inventario:
        print("no se encontro nada")
        return
    escribe= input("que producto deseas actualizar: ").lower().strip()
    encontrado=False
    for producto in inventario:
        if producto["nombre"] == escribe:
            print("se encontro el producto")
            nuevo_precio=float(input("escribe el nuevo precio(solo dale enter si no quieres cambiar): "))
            nueva_cantidad=int(input("escribe otra cantidad(solo dale enter si no quieres cambiar): "))
            if nuevo_precio:
                producto["precio"] =float(nuevo_precio)
            if nueva_cantidad:
                producto["cantidad"]=int(nueva_cantidad)
            encontrado = True
            break



