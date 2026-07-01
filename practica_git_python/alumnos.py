import os, time
alumnos = ["Manuel", "Fabio", "Valentina", "Carla", "Jorge", "Sofia", "Lucas", "Mateo", "Malena", "Juan Pablo"]

def mostrar_alumnos(lista):
    listado = ""
    for elem in lista:
        listado = listado + elem + " - "
    print(listado)

def buscar_alumno(nombre, lista):
    encontrado = False
    for elem in lista:  
        if nombre == elem:
            encontrado = True
            break     

    if encontrado:
        print(f"{nombre} se encuentra en la lista")
    else:
        print(f"{nombre} no encontrado")
          
def contar_alumnos(lista):
    i=0
    for elem in lista:
        i+=1
    
    print(f"Hay {i} alumnos")

def incorporar_alumno(alumno, lista):
    lista.append(alumno)


while True:
    
    print("MENU:")
    print("Opcion 1: Mostrar alumnos")
    print("Opcion 2: Buscar alumno")
    print("Opcion 3: Contar alumno")
    print("Opcion 4: Agregar alumno")
    print("Opcion 5: Salir")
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
        nombre = input("Ingrese un alumno a incorporar: ")
        incorporar_alumno(nombre, alumnos)
        print(f"Se agrego a {nombre} a la lista")

    elif opc == 5:
        print("Hasta pronto!")
        break
    
    else: 
        print("Opcion incorrecta, ingrese nuevamente")

    time.sleep(2)
    os.system('cls')