# Sistema de Gestión de Tareas

tareas = []

# Funcion para agregar nuevas tareas
def agregar_tarea(nombre):
    tareas.append({"nombre": nombre, "completada": False})
    print("Tarea agregada correctamente")


# Funcion para mostrar las tareas registradas
def listar_tareas():
    print("Lista de tareas:")

    for tarea in tareas:
        estado = "Completada" if tarea["completada"] else "Pendiente"
        print(tarea["nombre"] + " - " + estado)


# Funcion para completar una tarea
def completar_tarea(numero):
    if 0 <= numero < len(tareas):
        tareas[numero]["completada"] = True
        print("Tarea completada correctamente")
    else:
        print("Numero de tarea no valido")


print("Bienvenido al Sistema de Gestion de Tareas - Login y Reportes")

agregar_tarea("Estudiar programacion")
agregar_tarea("Realizar deberes")

completar_tarea(0)

listar_tareas()