clientes = ["Manuel", "Canavaro", "Valentina", "Carla", "Jorge", "Sofia", "Lucas", "Mateo", "Malena", "Juan Pablo"]

def mostrar_clientes(lista):
    listado = ""
    for elem in lista:
        listado = listado + elem + " - "
    print(listado)

def buscar_cliente(nombre, lista):
    encontrado = False
    for elem in lista:  
        if nombre == elem:
            encontrado = True
            break     

    if encontrado:
        print(f"{nombre} se encuentra en la lista")
    else:
        print(f"{nombre} no encontrado")


while True:
    
    print("MENU:")
    print("Opcion 1: Mostrar clientes")
    print("Opcion 2: Buscar cliente")
    print("Opcion 3: Salir")
    print()
    
    opc = int(input("Ingrese opcion: "))
    
    if opc == 1:
        mostrar_clientes(clientes)

    elif opc == 2:
        cliente = input("Ingrese nombre del cliente a buscar: ")
        buscar_cliente(cliente, clientes)
        
    elif opc == 3:
        print("Hasta pronto!")
        break
    else: 
        print("Opcion incorrecta, ingrese nuevamente")
