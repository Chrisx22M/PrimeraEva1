# item1.py
# Programa interactivo para registrar dispositivos de red en una empresa
# Autor: Cristofer Martínez y David Albarran
# Evaluación PrimeraEva1

# Diccionario con los dispositivos y sus cantidades
dispositivos = {
    "Router 1801": 0,
    "Router 2901": 0,
    "Router 2911": 0,
    "Router 4321": 0,
    "Router 4331": 0,
    "Switch 2960": 0,
    "Switch 3550": 0,
    "Switch 3560": 0,
    "Switch 9200": 0,
    "Access Point Serie Catalyst 9100": 0,
    "Access Point Serie Catalyst 9800": 0,
    "Access Point Serie Catalyst 4800": 0,
    "WLS Controladora Wireless Cisco 3504": 0
}

print("=== Registro de Dispositivos de Red ===")
print("Escriba 'Salir', 'S' o 's' para finalizar el programa.\n")

# Ciclo infinito hasta que el usuario escriba salir
while True:
    # Mostrar opciones de dispositivos
    print("\nLista de dispositivos disponibles:")
    for i, disp in enumerate(dispositivos.keys(), 1):
        print(f"{i}. {disp}")

    # Preguntar al usuario
    opcion = input("\nIngrese el número del dispositivo a agregar (o 'Salir' para terminar): ")

    # Comando de salida
    if opcion.lower() in ["s", "salir"]:
        print("\nSaliendo del programa...")
        break

    # Validar que la opción sea un número dentro del rango
    if opcion.isdigit() and 1 <= int(opcion) <= len(dispositivos):
        disp_elegido = list(dispositivos.keys())[int(opcion)-1]
        try:
            cantidad = int(input(f"Ingrese la cantidad de '{disp_elegido}': "))
            dispositivos[disp_elegido] += cantidad
            print(f" Se añadieron {cantidad} {disp_elegido}(s).")
        except ValueError:
            print(" Error: debe ingresar un número válido.")
    else:
        print(" Opción inválida. Intente nuevamente.")

# Mostrar el informe final codigo por Cristofer y David
print("\n=== Informe de dispositivos registrados ===")
for disp, cant in dispositivos.items():
    print(f"{disp}: {cant}")