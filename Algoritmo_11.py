edad = int(input("Ingrese su edad: ")) ## Pide al usuario la edad (Número Entero) y es un campo que es obligatorio llenar.
if edad < 12: ## Condicional que evalua si la edad es menor de 12 años.
    print("Eres un infante") ## Este print muestra el mensaje en consola cuando la edad es menor de 12 años.
elif edad >= 12 and edad <=17: ## Evalua si la edad es mayor o igual a 12 años y menor a 17 años.
    print("Eres un adolescente") ## Este print muestra el mensaje en consola cuando la edad es mayor o igual a 12 años y menor a 17 años.
elif edad >= 18: ## Evalua si la edad es mayor o igual a 18 años.
    print("Eres un adulto") ## Este print muestra el mensaje en consola cuando la edad es mayor o igual a 18 años.