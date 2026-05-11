nota = float(input("Ingrese su nota: ")) ## Pide al usuario la nota , puede ser un número decimal y es un campo que es obligatorio llenar.

if nota < 3 : ## Esta es la condicional que evalua si la nota es menor de 3.
    print("Reprobado") ## Este print muestra el mensaje en consola cuando la nota es menor a 3.
elif nota >= 3 and nota < 4:
    print("Aprobado") ## Este print muestra el mensaje en consola cuando la nota es mayor o igual a 3 y menor a 4.
elif nota >= 4 :
    print("Excelente") ## Este print muestra el mensaje en consola cuando la nota es mayor o igual a 4.
