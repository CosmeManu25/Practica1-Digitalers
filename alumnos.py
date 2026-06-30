alumnos = ["Manuel", "Fabio", "Valentina", "Carla", "Jorge", "Sofia", "Lucas", "Mateo", "Malena", "Juan Pablo"]

def mostrar_alumnos(lista):
    for elem in lista:
        print(elem)

def buscar_alumno(nombre, lista):

    for elem in lista:  
        if nombre == elem:
            print(f"{nombre} se encuentra en la lista")
            break


