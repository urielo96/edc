# Programa para calcular los retardos de los empleados
# Empresa que ofrec bono de puntualidad

retardos = 0

nombre_empleado = input("Ingrese el nombre del empleado: ")
retardos = int(input("Ingrese el numero de retardos del empleado: "))

if retardos  == 0:
    print(f"El empleado {nombre_empleado} no tiene retardos, por lo tanto recibe un bono de puntualidad.")
elif retardos == 2:
    print(f"El empleado {nombre_empleado} tiene 2 retardos, por lo tanto se le suspende un dia.")
elif retardos >= 3:
    print(f"El empleado {nombre_empleado} tiene {retardos} retardos, por lo tanto se le da de baja.")
else:
    print("Opcion no valida")

