lado1 = float(input("Ingrese el primer lado del triángulo: ")) ## Pide al usuario el primer lado, puede ser un número decimal y es un campo que es obligatorio llenar.
lado2 = float(input("Ingrese el segundo lado del triángulo: ")) ## Pide al usuario el segundo lado, puede ser un número decimal y es un campo que es obligatorio llenar.
lado3 = float(input("Ingrese el tercer lado del triángulo: ")) ## Pide al usuario el tercer lado, puede ser un número decimal y es un campo que es obligatorio llenar.

if lado1 + lado2 > lado3 and lado1 + lado3 > lado2 and lado2 + lado3 > lado1: ## Este es el condicional que evalua si los lados ingresados pueden formar un triángulo, es decir, la suma de dos lados debe ser mayor al tercer lado.
    print("Los lados ingresados pueden formar un triángulo") ## Este print muestra el mensaje en consola cuando los lados ingresados pueden formar un triángulo.
else: ## Evalua si los lados ingresados no pueden formar un triángulo.
    print("Los lados ingresados no pueden formar un triángulo") ## Este print muestra el mensaje en consola cuando los lados ingresados no pueden formar un triángulo.3
    