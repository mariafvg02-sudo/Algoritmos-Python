nombreEmpleado = input("Ingrese el nombre del empleado: ") ## Pide al usuario el nombre del empleado y es un campo que es obligatorio llenar.
valorHora=float(input("Ingrese el valor de la hora: ")) ## Pide al usuario el valor de la hora
horasTrabajadas=float(input("Ingrese las horas trabajadas: ")) ## Pide al usuario las horas trabajadas, puede ser un número decimal y es un campo que es obligatorio llenar.
if horasTrabajadas <= 40: ## Este es el condicional que evalua si las horas trabajadas son menores o iguales a 40.
    salario = horasTrabajadas * valorHora ## Si las horas trabajadas son menores o iguales a 40, el salario se calcula multiplicando las horas trabajadas por el valor de la hora.
    print(f"El salario de {nombreEmpleado} es: {salario}") ## Este print muestra el mensaje en consola con el salario calculado cuando las horas trabajadas son menores o iguales a 40.
elif horasTrabajadas > 40: ## Evalua si las horas trabajadas son mayores a 40.
    horasExtra = horasTrabajadas - 40 ## Si las horas trabajadas son mayores a 40, se calcula las horas extra restando 40 a las horas trabajadas.
    salario = (40 * valorHora) + (horasExtra * valorHora * 2) ## El salario se calcula multiplicando las primeras 40 horas por el valor de la hora y sumando el resultado de multiplicar las horas extra por el valor de la hora y por 2 (que es el pago extra por hora).
    print(f"El salario de {nombreEmpleado} es: {salario}") ## Este print muestra el mensaje en consola con el salario calculado cuando las horas trabajadas son mayores a 40.

