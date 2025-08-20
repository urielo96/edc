# Claificiacion de un alumno aprobatoria o no

calif = int(input("Ingrese la calificacion del alumno: "))

while calif < 0 or calif > 10:
    print("Calificacion no valida")
    calif = int(input("Ingrese la calificacion del alumno: "))


if calif >= 6:
    print("El alumno esta aprobado")
else:
    print("El alumno esta reprobado")

print("La calificacion del alumno es: ", calif)
