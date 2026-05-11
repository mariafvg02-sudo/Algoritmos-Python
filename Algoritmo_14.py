nombre = "maria" ## Variable que almacena el nombre de usuario.
clave = "maria432" ## Variable que almacena la contraseña.

intentos = 0 ## Inicializa la variable intentos en 0 para contar el número de intentos de inicio de sesión.

while intentos < 3: ## Bucle que permite al usuario intentar iniciar sesión hasta un máximo de 3 intentos.
     nombre_input = input("Ingrese su nombre de usuario: ") ## Pide al usuario que ingrese su nombre de usuario, es un campo obligatorio llenar.
     clave_input = input("Ingrese su contraseña: ") ## Pide al usuario que ingrese su contraseña, es un campo obligatorio llenar.
     if nombre_input == nombre and clave_input == clave: ## Este es el condicional que evalua si el nombre de usuario y la contraseña ingresados son correctos.
         print("Bienvenido al sistema") ## Este print muestra el mensaje en consola cuando el nombre de usuario y la contraseña son correctos.
         break ## Sale del bucle si el inicio de sesión es correcto.
     else: ## Evalua si el nombre de usuario o la contraseña ingresados son incorrectos.
         intentos += 1 ## Incrementa el contador de intentos en 1 cada vez que el inicio de sesión es incorrecto.
         print(f"Acceso denegado, pero tiene otros {3 - intentos} intentos") ## Este print muestra el mensaje en consola cuando el nombre de usuario o la contraseña son incorrectos, e informa al usuario cuántos intentos le quedan.
if intentos == 3: ## Evalua si el número de intentos ha alcanzado el máximo permitido (3 intentos).
    print("Lo siento, ha agotado sus intentos. Acceso bloqueado.") ## Este print muestra el mensaje en consola cuando el usuario ha agotado sus intentos de inicio de sesión.