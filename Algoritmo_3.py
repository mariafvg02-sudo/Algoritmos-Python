numero = int(input("Ingrese un número: "))## Pide el número al usuario, debe ser un numero entero y es obligatorio llenar este campo.
if numero %2 == 0: ## Este es el condicional que evalua si el número es par.
    print("Es un número par")
elif numero %2 != 0: ## Evalua si el número es impar, en este caso se considera impar.
    print("Es un número impar") ## Este print muestra el mensaje en consola cuando el número es impar.