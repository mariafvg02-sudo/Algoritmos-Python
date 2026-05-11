
numero = int(input("Ingrese un número: "))## Pide el número al usuario, debe ser un numero entero y es obligatorio llenar este campo.
if numero < 0: ## Este es el condicional que evalue si es un número positivo o negativo.
    print("Es un número negativo") ## Este print muestra el mensaje en consola cuando el número es negativo.
elif numero >= 0: ## Evalua si el número es positivo o cero, en este caso se considera positivo.
    print("Es un número positivo") ## Este print muestra el mensaje en consola cuando el número es positivo o cero.