usuario = "admin"  ## Variable que almacena el nombre de usuario.
contraseña = "12345"  ## Variable que almacena la contraseña.

usuario_input = input("Ingrese su usuario: ") ## Pide al usuario que ingrese su usuario, es un campo obligatorio llenar.
contraseña_input = input("Ingrese su contraseña: ") ## Pide al usuario que ingrese su contraseña, es un campo obligatorio llenar.
if usuario_input == usuario and contraseña_input == contraseña : ## Este es el condicional que evalua si el usuario y la contraseña ingresados son correctos.
    print("Acceso concedido") ## Este print muestra el mensaje en consola cuando el usuario y la contraseña son correctos.  
elif usuario_input != usuario and contraseña_input != contraseña: ## Evalua si el usuario y la contraseña ingresados son incorrectos.
    print("Acceso denegado") ## Este print muestra el mensaje en consola cuando el usuario y la contraseña son incorrectos.