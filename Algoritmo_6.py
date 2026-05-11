num1 = int(input("Ingresa el primer número:")) ## Pide al usuario el primer número para comparar, debe ser un numero entero y es obligatorio llenar este campo.
num2 = int(input("Ingresa el segundo número:")) ## Pide al usuario el segundo número para comparar, debe ser un numero entero y es obligatorio llenar este campo.
num3 = int(input("Ingresa el tercer número:")) ## Pide al usuario el tercer número para comparar, debe ser un numero entero y es obligatorio llenar este campo.

if num1 > num2 and num1 > num3: ## Este es el condicional que evalua si el prier numero es mayor a los números 2 y 3.
    print(f"El número {num1} es el mayor") ## Este print muestra el mensaje en consola cuando el primer número es mayor que los otros dos números.
elif num2 > num1 and num2 > num3: ## Evalua si el segundo número es mayor a los números 1 y 3.
    print(f"El número {num2} es el mayor") ## Este print muestra el mensaje en consola cuando el segundo número es mayor que los otros dos números.
elif num3 > num1 and num3 > num2: ## Evalua si el tercer número es mayor a los números 1 y 2.
    print(f"El número {num3} es el mayor") ## Este print muestra el mensaje en consola cuando el tercer número es mayor que los otros dos números.
elif num1 == num2 and num1 > num3: ## Evalua si el primer número es igual al segundo número y ambos son mayores al tercer número.
    print(f"Los números {num1} son los mayores") ## Este print muestra el mensaje en consola cuando el primer número es igual al segundo número y ambos son mayores al tercer número.
elif num1 == num3 and num1 > num2: ## Evalua si el primer número es igual al tercer número y ambos son mayores al segundo número.
    print(f"Los números {num1} son los mayores") ## Este print muestra el mensaje en consola cuando el primer número es igual al tercer número y ambos son mayores al segundo número.      
elif num2 == num3 and num2 > num1: ## Evalua si el segundo número es igual al tercer número y ambos son mayores al primer número.
    print(f"Los números {num2} son los mayores") ## Este print muestra el mensaje en consola cuando el segundo número es igual al tercer número y ambos son mayores al primer número.
elif num1 == num2 and num1 == num3: ## Evalua si el primer número es igual al segundo número y ambos son iguales al tercer número.
    print("Todos los números son iguales") ## Este print muestra el mensaje en consola cuando los tres números son iguales.