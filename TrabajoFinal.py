estudiantes = []
control = 0
menu = """
======= SISTEMA DE GESTION ESTUDIANTIL =======

1. Registrar estudiante
2. Listar todos los estudiantes
3. salir

"""

def validacion(parametro, valor):
    if parametro == "edad":
        if valor <= 0:
            resultado = True
            print("Edad invalidad debe ser mayor a 0")
        else:
            resultado = False
    if parametro == "nota":
        if 0 < valor <= 5.0:
            resultado = False
        else:
            resultado = True
            print("La nota debe ser mayor a 0 y menor a 5.0")
    return resultado

def notas(contador):
    validador = True
    
    while validador == True:
        nota = float(input(f"Ingrese la nota {contador} del estudiante: "))
        validador=validacion("nota", nota)
    return(nota)

def promedio(nota1,nota2,nota3):
    estado = ""
    promedio = (nota1 + nota2 + nota3)/3
    if promedio >= 4.0:
        estado = "aprobado"
    elif promedio >= 3.0:
        estado = "En recuperacion"
    else:
        estado = 'reprobado'
    
    return(promedio, estado)


def registrar_estudiante():
    validador=True
    nombre = input("Ingrese el nombre del estudiante: ")
    
    while validador == True:
        edad = int(input("Ingrese la edad del estudiante: "))
        validador=validacion("edad", edad)
    
    nota1 = notas(1)
    nota2 = notas(2)
    nota3 = notas(3)
    promedioEstudiante, estado = promedio(nota1,nota2,nota3)

    estudiante = {"nombre": nombre,
                  "edad": edad, 
                  "nota1": nota1,
                  "nota2": nota2,
                  "nota3": nota3,
                  "promedio": promedioEstudiante,
                  "estadoAcademico": estado}
    estudiantes.append(estudiante)

    print("======= ESTUDIANTE REGISTRADO ========")
    print(f"Nombre: {nombre}\n Edad: {edad}\n Nota 1: {nota1}\n Nota 2: {nota2}\n Nota 3: {nota3}\n Promedio: {promedioEstudiante:.2f}\n Estado académico: {estado}\n")

    
def mostrarEstudiantes(estudiantes):
    n=1
    for estudiante in estudiantes:
        print(f"{n}. Nombre del estudiante: {estudiante['nombre']} - Edad: {estudiante['edad']} - Promedio: {estudiante['promedio']} - Estado: {estudiante['estadoAcademico']} \n")

while control != 3:
    print(menu)
    control = int(input("Seleccione una opción del menú: "))

    if control == 1:
        print("======= REGISTRAR ESTUDIANTE ========")
        registrar_estudiante()

    elif control == 2:
        print("======= LISTAR ESTUDIANTES ========")
        mostrarEstudiantes(estudiantes)
    elif control == 3:
        print("Saliendo del sistema")
    else:
        print("opcion invalida elige una opción del menú")