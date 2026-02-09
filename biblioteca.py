import json
from datetime import date
import os
 
# ================== ARCHIVOS ==================
USUARIOS_FILE = "usuarios.json"
LIBROS_FILE = "libros.json"
PRESTAMOS_FILE = "prestamos.json"
 
# ================== UTILIDADES ==================
def cargar_datos(archivo):
    if not os.path.exists(archivo):
        return []
    with open(archivo, "r", encoding="utf-8") as f:
        return json.load(f)
 
def guardar_datos(archivo, datos):
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)
 
usuarios = cargar_datos(USUARIOS_FILE)
libros = cargar_datos(LIBROS_FILE)
prestamos = cargar_datos(PRESTAMOS_FILE)
 
def generar_id(lista):
    return max([e["id"] for e in lista], default=0) + 1
 
# ================== USUARIO ==================
def crear_usuario():
    nombre = input("Nombre: ")
    Cedula = int(input("cedula: "))
    email = input("Email: ")
    usuarios.append({
        "id": generar_id(usuarios),
         "cedula": Cedula,
        "nombre": nombre,
        "email": email
    })
    guardar_datos(USUARIOS_FILE, usuarios)
    print(" Usuario creado\n")
 
def listar_usuarios():
    for u in usuarios:
        print(u)
 
def actualizar_usuario():
    listar_usuarios()
    uid = int(input("ID del usuario a actualizar: "))
    for u in usuarios:
        if u["id"] == uid:
            u["nombre"] = input("Nuevo nombre: ")
            u["email"] = input("Nuevo email: ")
            guardar_datos(USUARIOS_FILE, usuarios)
            print(" Usuario actualizado\n")
            return
    print(" Usuario no encontrado\n")
 
def eliminar_usuario():
    listar_usuarios()
    uid = int(input("ID del usuario a eliminar: "))
    global usuarios
    usuarios = [u for u in usuarios if u["id"] != uid]
    guardar_datos(USUARIOS_FILE, usuarios)
    print(" Usuario eliminado\n")
 
# ================== LIBRO ==================
def crear_libro():
    titulo = input("Título: ")
    autor = input("Autor: ")
    Daño = input("Daño: ")
    libros.append({
        "id": generar_id(libros),
        "titulo": titulo,
        "autor": autor,
        "Daño": Daño
    })
    guardar_datos(LIBROS_FILE, libros)
    print(" Libro creado\n")
 
def buscar_libro():
    texto = input("Buscar título: ").lower()
    for l in libros:
        if texto in l["titulo"].lower():
            print(l)
 
# ================== PRESTAMO ==================
def crear_prestamo():
    listar_usuarios()
    uid = int(input("ID usuario: "))
 
    disponibles = [l for l in libros if l["stock"] > 0]
    if not disponibles:
        print(" No hay libros disponibles\n")
        return
 
    for l in disponibles:
        print(l)
 
    lid = int(input("ID libro: "))
    libro = next(l for l in libros if l["id"] == lid)
 
    prestamos.append({
        "id": generar_id(prestamos),
        "usuario_id": uid,
        "libro_id": lid,
        "fecha_prestamo": str(date.today()),
        "fecha_devolucion": None,
        "devuelto": False
    })
 
    libro["stock"] -= 1
    guardar_datos(PRESTAMOS_FILE, prestamos)
    guardar_datos(LIBROS_FILE, libros)
    print(" Préstamo registrado\n")

 # ================== DEVOLUCION ==================
 
def devolver_prestamo():
    activos = [p for p in prestamos if not p["devuelto"]]
    for p in activos:
        print(p)
 
    pid = int(input("ID del préstamo: "))
    for p in prestamos:
        if p["id"] == pid:
            p["devuelto"] = True
            p["fecha_devolucion"] = str(date.today())
            for l in libros:
                if l["id"] == p["libro_id"]:
                    l["stock"] += 1
            guardar_datos(PRESTAMOS_FILE, prestamos)
            guardar_datos(LIBROS_FILE, libros)
            print(" Préstamo devuelto\n")
            return
 
def eliminar_prestamo():
    global prestamos
    for p in prestamos:
        print(p)
    pid = int(input("ID préstamo a eliminar: "))
    prestamos = [p for p in prestamos if p["id"] != pid]
    guardar_datos(PRESTAMOS_FILE, prestamos)
    print(" Préstamo eliminado\n")
 
def prestamos_activos():
    print("\n PRÉSTAMOS ACTIVOS")
    for p in prestamos:
        if not p["devuelto"]:
            print(p)
    print()
 
def buscar_por_usuario():
    nombre = input("Buscar usuario: ").lower()
    for u in usuarios:
        if nombre in u["nombre"].lower():
            print(u)
 
# ================== MENU ==================
def menu():
    while True:
        print("""
SISTEMA DE BIBLIOTECA
1. Crear usuario
2. Actualizar usuario
3. Eliminar usuario
4. Crear libro
5. Buscar libro por título
6. Crear préstamo
7. Devolver préstamo
8. Eliminar préstamo
9. Buscar usuario
10. Listar préstamos activos
0. Salir
""")
        opcion = input("Opción: ")
 
        if opcion == "1": crear_usuario()
        elif opcion == "2": actualizar_usuario()
        elif opcion == "3": eliminar_usuario()
        elif opcion == "4": crear_libro()
        elif opcion == "5": buscar_libro()
        elif opcion == "6": crear_prestamo()
        elif opcion == "7": devolver_prestamo()
        elif opcion == "8": eliminar_prestamo()
        elif opcion == "9": buscar_por_usuario()
        elif opcion == "10": prestamos_activos()
        elif opcion == "0":
            print(" Saliendo del sistema")
            break
        else:
            print("X Opción inválida")
 
# ================== EJECUCIÓN ==================
menu()
