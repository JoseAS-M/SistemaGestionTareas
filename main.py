# Sistema de Gestión de Tareas

tareas = []

# Funcion para agregar nuevas tareas
def agregar_tarea(nombre):
    tareas.append(nombre)
    print("Tarea agregada correctamente")


print("Bienvenido al Sistema de Gestion de Tareas")

agregar_tarea("Estudiar programacion")