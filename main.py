
def agregar_producto(nombre, precio, cantidad):
    nombre = input("ingrese el  nombe del producto: ")
    precio = float(input("ingrese el precio del producto:"))
    cantidad = int(input("ingrese la cantidad del producto:"))

    producto = {
    "nombre": nombre,
    "precio": precio,
    "cantidad": cantidad,
}
    return producto
    

