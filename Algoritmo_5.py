num = int(input("Ingrese un número: ")) ## Pide al usuario un número entero y es un campo que es obligatorio llenar.
if num < 0: ##Este condicional evalua si el número es negativo.
    print(f"El número {num} es negativo") ##  Este print muestra el mensaje en consola cuando el número es negativo. 
elif num > 0: ## Evalua si el número es positivo.
    print(f"El número {num} es positivo") ## Este print muestra el mensaje en consola cuando el número es positivo.
elif num == 0: ## Evalua si el número es igual a cero.
    print("El número es cero") ## Este print muestra el mensaje en consola cuando el número es igual a cero.