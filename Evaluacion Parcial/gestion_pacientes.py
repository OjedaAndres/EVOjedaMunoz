pacientes = []
def menu_principal():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar paciente")
    print("2. Buscar paciente")
    print("3. Eliminar paciente")
    print("4. Actualizar estado")
    print("5. Mostrar pacientes")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    try:
        opcion = int(input("Elija una opcion (1-6): "))
        return opcion
    except ValueError:
        return 0 
    
def validar_nombre(nombre):
    return bool(nombre and nombre.strip())

def validar_edad(edad_str):
    try:
        edad = int(edad_str)
        return edad > 0
    except ValueError:
        return False

def validar_temperatura(temp_str):
    try:
        temp = float(temp_str)
        return 35.0 <= temp <= 42.0
    except ValueError:
        return False
    
def agregar_paciente(lista_pacientes):
    print("\n- Registrar Nuevo Paciente -")
    nom = input("Ingrese nombre completo: ")
    ed_str = input("Ingrese edad: ")
    temp_str = input("Ingrese temperatura corporal: ")

    if not validar_nombre(nom):
        print("Error: El nombre no puede estar vacio ni contener solo espacios")
        return
    if not validar_edad(ed_str):
        print("Error: La edad debe ser un numero entero mayor que cero.")
        return
    if not validar_temperatura(temp_str):
        print("Error: La temperatura debe ser un numero decimal entre 35.0 y 42.0.")
        return
    nuevo_paciente = {
            "nombre": nom.strip(),
            "edad": int(ed_str),
            "temperatura": float(temp_str),
            "atendido": False
        }
    lista_pacientes.append(nuevo_paciente)
    print(f"Paciente '{nuevo_paciente['nombre']}' registrado exitosamente")

def buscar_paciente(lista_pacientes, nombre_buscar):
    for i in range(len(lista_pacientes)):
        if lista_pacientes[i]["nombre"].lower() == nombre_buscar.lower():
            return i
    return -1

def actualizar_estado(lista_pacientes):
    for paciente in lista_pacientes:
        if paciente["temperatura"] <= 37.0:
            paciente["atendido"] = True
        else:
            paciente["atendido"] = False

def mostrar_pacientes(lista_pacientes):
    print("\n=== LISTA DE PACIENTES ===")
    if not lista_pacientes:
        print("No hay pacientes registrados en el sistema.")
        return
    actualizar_estado(lista_pacientes)
    for paciente in lista_pacientes:
        estado_texto = "ATENDIDO" if paciente["atendido"] else "REQUIERE ATENCION"
        print(f"Nombre: {paciente['nombre']}")
        print(f"Edad: {paciente['edad']}")
        print(f"Temperatura: {paciente['temperatura']}")
        print(f"Estado: {estado_texto}")
        print("********************************************")


def programa_principal():
    while True:
        menu_principal()
        opcion = leer_opcion()
        if opcion == 1:
            agregar_paciente(pacientes)
        elif opcion == 2:
            print("\n--- Buscar Paciente ---")
            nom_buscar = input("Ingrese el nombre exacto a buscar: ").strip()
            pos = buscar_paciente(pacientes, nom_buscar)
            if pos != -1:
                p = pacientes[pos]
                estado_texto = "ATENDIDO" if p["atendido"] else "REQUIERE ATENCION"
                print(f"\n[Paciente encontrado en la posición {pos}]")
                print(f"Nombre: {p['nombre']} | Edad: {p['edad']} | Temperatura: {p['temperatura']} | Estado: {estado_texto}")
            else:
                print("Paciente no encontrado.")
        elif opcion == 3:
            print("\n--- Eliminar Paciente ---")
            nom_eliminar = input("Ingrese el nombre del paciente a eliminar: ").strip()
            pos = buscar_paciente(pacientes, nom_eliminar)
            if pos != -1:
                eliminado = pacientes.pop(pos)
                print(f"El paciente '{eliminado['nombre']}' fue eliminado correctamente.")
            else:
                print(f"El paciente '{nom_eliminar}' no se encuentra registrado.")
        elif opcion == 4:
            actualizar_estado(pacientes)
            print("\nEstados de pacientes actualizados con éxito de forma interna.")
        elif opcion == 5:
            mostrar_pacientes(pacientes)
        elif opcion == 6:
            print("\nGracias por usar el sistema. Vuelva Pronto")
            break
        else:
            print("\n¡Opcion invalida! Seleccione un numero del 1 al 6.")
if __name__ == "__main__":
    programa_principal()