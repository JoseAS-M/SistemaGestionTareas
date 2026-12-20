# Sistema de Gestión de Tareas

tareas = []

# Funcion para agregar nuevas tareas
def agregar_tarea(nombre):
    tareas.append(nombre)
    print("Tarea agregada correctamente")


# Funcion para mostrar las tareas registradas
def listar_tareas():
    print("Lista de tareas:")

    for tarea in tareas:
        print("- " + tarea)


print("Bienvenido al Sistema de Gestion de Tareas")

agregar_tarea("Estudiar programacion")
agregar_tarea("Realizar deberes")

listar_tareas()