# Expliquemos que son las listas y como podemos usarlas


# Este sera un sistema de citas  que solo permite que el timpo maximo en la cita sea de 120 minutos
# Este es un ordenamiento con sort()

customers = int(input("Ingrese el numero de clientes: "))




appointments = []

for i in range(customers):


    name = input("Ingrese el nombre del cliente: ")
    time = int(input("Ingrese cuanto tiempo estara en la cita (en minutos): "))

    while time < 1 or time > 120:
        print("El tiempo debe estar entre 1 y 120 minutos.")
        time = int(input("Ingrese cuanto tiempo estara en la cita (en minutos): "))

    appointments.append([name, time])


# # Ordenando las citas por tiempo
# def ordenar_sort(appointments):
#     appointments.sort(key=lambda x: x[1])


# Ahora hare el ordenamiento con bubble sort
# El bubble sort trata de mandar el valor mas grande al final subiendolo como una burbuja
# Paso 1 El 0 con el 1, el 1 con el 2, el 2 con el 3, etc.
# Paso 2 Hacemos esto como elementos tenga la lista
# Paso 3 Si sabemos que en las pasadas el elemento mas grande ya no comparamos hasta el final



def ordenar_bubble(appointments):
    n = len(appointments)
    for i in range(n):
        for j in range(n - i - 1):
            if appointments[j][1] > appointments[j + 1][1]:
                appointments[j][1], appointments[j + 1][1] = appointments[j + 1][1], appointments[j][1]
    print(appointments)


ordenar_bubble(appointments)