numero = float(input("Ingrese un número: "))## Pide al usuario un número, puede ser un número decimal y es un campo que es obligatorio llenar.
if numero <10: ## Este es el condicional que evalua si el número es menor a 10.
    print(f"El número {numero} es menor a 10 y noo esta dentro del rango estipulado") ## Este print muestra el mensaje en consola cuando el número es menor a 10.
elif numero >=10 and  numero <=50: ## Evalua si el número esta dentro del rango estipulado, es decir, mayor o igual a 10 y menor o igual a 50.
    print(f"El número {numero} esta dentro del rango estipulado") ## Este print muestra el mensaje en consola cuando el número esta dentro del rango estipulado.
elif numero > 50: ## Evalua si el número es mayor a 50.
    print(f"El número {numero} es mayor a 50 y noo esta dentro del rango estipulado") ## Este print muestra el mensaje en consola cuando el número es mayor a 50.