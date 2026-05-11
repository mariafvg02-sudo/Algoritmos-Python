precio = float(input("Ingrese el precio del producto: ")) ## Pide al usuario el precio del producto, puede ser un número decimal y es un campo que es obligatorio llenar.

if precio >=100000: ## La condicional evalua si el precio del producto es mayor o igual a 100.000, si se cumple esta condición se aplica un descuento del 10% al precio sin descuento.
    descuento = precio * 0.10 ## Aca se establece que si el precio es mayor o igual que 100000 se aplica un descuento del 10%.
elif precio < 100000: ## Establece que si el precio del producto es menor que 100000 no se aplica descuento.
    descuento = 0 ## Descuento igual a cero, es decir no se aplica descuento.

precioTotal = precio - descuento ##Precio total del producto después de aplicar el descuento, se resta el descuento al precio sin descuento para obtener el precio total del producto.
print(f"El precio total del producto es: {precioTotal}") ## Este print muestra el mensaje en consola con el precio total del producto después de aplicar el descuento si se cumple la condición.


