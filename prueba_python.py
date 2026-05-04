# Ejercicio 3
#Benjamin Delgado

'''
Crear una función que reciba una lista de notas (decimales) y genere dos listas: 
una con aprobados (≥ 4.0) y otra con reprobados (< 4.0).
Debe mostrar ambas listas y la cantidad de estudiantes en cada grupo.
'''

def notas(notas):
    aprobados = []
    reprobados = []
    contadorAprobados = 0
    contadorReprobados = 0
    for nota in notas:
        if nota >= 4.0  and nota <= 7.0:
            aprobados.append(nota)
            contadorAprobados += 1
        elif nota <= 3.9 and nota >= 1.0:
            reprobados.append(nota)
            contadorReprobados += 1
        else:
            print("No hay más notas")
        
    print(f"Cantidad de aprobados\n {contadorAprobados}, {aprobados}\nCantidad de reprobados\n{contadorReprobados}, {reprobados}")

def mandarNotas():
    listaNotas = []
    rangoAlumnos = int(input("Cuantos Alumnos quiere Ingresar:\n"))
    for i in range(rangoAlumnos):
        nota = float(input(f"Ingrese la nota del alumno{i+ 1}: "))
        listaNotas.append(nota)
    notas(listaNotas)
    
    


#Ejercicio Jheimy

def desarrollo9(num, palabras):
    palabrasM = []
    palabrasC = 0
    for i in palabras:
        if len(i) > num:
            palabrasC +=1
            palabrasM.append(i)
    return palabrasC, palabrasM

def ejercicio9():
    palabras = []
    palabra = input("Cuantas palabras desea ingresar: ")
    if palabra.isdigit():
        palabra = int(palabra)
        for i in range(palabra):
            txt = input(f"ingresa la palabra Número {i+ 1}: ")
            palabras.append(txt)
        num = int(input("Ingrese un Número: "))
        number, palabrasD= desarrollo9(num, palabras)
        print(f"Las palabras que su longitud es mayor a {num} son {number} \n- { "\n- ".join(palabrasD)}")
    else: print("Ingrese un valor valido.")


#Ejericio teté

#lista de nombres y que muestre una letra
def filtrar_letra(lista, letra):
    resultado = []
    letra = letra.lower()# convertimos la letra a minúscula para que la comparación sea visible 
    
    for nombre in lista:
        # vemos si el nombre empieza con la letra usando lower()
        if nombre.lower().startswith(letra): #startswith es para strings que devuelve True si el texto empieza con el carácter que le pidas.
            resultado.append(nombre)
    return resultado

def mostrar():
    nombres = []
    cantidad = int(input("¿Cuántos nombres quieres ingresar? "))

    for i in range(cantidad):
        nombre = input(f"{i+1}. Ingresa un nombre: ")
        nombres.append(nombre) # Agregamos el nombre a la lista
        print(f"'{nombre}' agregado con éxito.")

    letra_buscada = input("¿Por qué letra quieres filtrar? ")
    nombres_filtrados = filtrar_letra(nombres, letra_buscada)
    print(f"\n--- Resultados (Letra: {letra_buscada}) ---")# muestra le resultados con el conteo
    for nombre in nombres_filtrados:
        print(nombre)
    
    print(f"\nTotal de nombres que cumplen la condición: {len(nombres_filtrados)}")



    
continuar = True

while continuar:
        opcion = input("\n---- Elige una opción: (1-6) (0 para salir) =")

        if opcion == "1":
            print("\nEjecutando ejercicio 1:")
            mandarNotas()
        elif opcion == "2":
            ejercicio9()
            print("\nEjecuando ejercicio 2:")
        elif opcion == "3":
            mostrar()
            print("\nEjecuando ejercicio 3")
        elif opcion == "0":
            print("Saliendo...")
            continuar = False
        else: 
            print("Opción no válida, intente otra vez")