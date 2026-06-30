alumnos = ["Manuel", "Fabio", "Valentina", "Carla", "Jorge", "Sofia", "Lucas", "Mateo", "Malena", "Juan Pablo"]

def mostrar_alumnos(lista):
    for elem in lista:
        print(elem)

def buscar_alumno(nombre, lista):

    for elem in lista:  
        if nombre == elem:
            print(f"{nombre} se encuentra en la lista")
            break

def contar_alumnos(lista):
    i=0
    for elem in lista:
        i+=1
    
    print(f"Hay {i} alumnos")

import os, time

while True:
    
    print("MENU:")
    print("Opcion 1: Mostrar alumnos")
    print("Opcion 2: Buscar alumno")
    print("Opcion 3: Contar alumno")
    print("Opcion 4: Salir")
    print()
    
    opc = int(input("Ingrese opcion: "))
    
    if opc == 1:
        mostrar_alumnos(alumnos)

    elif opc == 2:
        alumno = input("Ingrese nombre del alumno a buscar: ")
        buscar_alumno(alumno, alumnos)

    elif opc == 3:
        contar_alumnos(alumnos)

    elif opc == 4:
        print("Hasta pronto!")
        break
    
    else: 
        print("Opcion incorrecta, ingrese nuevamente")

    time.sleep(2)
    os.system('cls')