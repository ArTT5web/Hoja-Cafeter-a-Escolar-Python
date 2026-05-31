import tkinter as tk


class Producto:

    def __init__(self, nombre, precio, cantidad):

        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad


    def mostrar_info(self):

        return (
            "Producto: " + self.nombre +
            "\nPrecio: $" + str(self.precio) +
            "\nCantidad: " + str(self.cantidad)
        )


    def vender(self, cantidad_vendida):

        if cantidad_vendida <= self.cantidad:

            self.cantidad = self.cantidad - cantidad_vendida
            return True

        else:
            return False


    def reabastecer(self, cantidad_agregada):

        self.cantidad = self.cantidad + cantidad_agregada


lista_productos = []


def registrar_producto():

    nombre = entrada_nombre.get()
    precio = float(entrada_precio.get())
    cantidad = int(entrada_cantidad.get())

    producto = Producto(nombre, precio, cantidad)

    lista_productos.append(producto)

    resultado.config(
        text="Producto registrado"
    )


def vender_producto():

    cantidad_vendida = int(entrada_vender.get())

    for producto in lista_productos:

        if producto.vender(cantidad_vendida):

            total = cantidad_vendida * producto.precio

            texto = (
                producto.mostrar_info() +
                "\nTotal de venta: $" + str(total)
            )

            resultado.config(text=texto)

        else:

            resultado.config(
                text="No hay suficiente inventario"
            )


def reabastecer_producto():

    cantidad_agregada = int(entrada_vender.get())

    for producto in lista_productos:

        producto.reabastecer(cantidad_agregada)

        resultado.config(
            text="Inventario actualizado"
        )


ventana = tk.Tk()

ventana.title("Cafeteria Escolar")


etiqueta_nombre = tk.Label(
    ventana,
    text="Nombre del producto"
)

etiqueta_nombre.pack()


entrada_nombre = tk.Entry(ventana)

entrada_nombre.pack()


etiqueta_precio = tk.Label(
    ventana,
    text="Precio"
)

etiqueta_precio.pack()


entrada_precio = tk.Entry(ventana)

entrada_precio.pack()


etiqueta_cantidad = tk.Label(
    ventana,
    text="Cantidad disponible"
)

etiqueta_cantidad.pack()


entrada_cantidad = tk.Entry(ventana)

entrada_cantidad.pack()


etiqueta_vender = tk.Label(
    ventana,
    text="Cantidad a vender o agregar"
)

etiqueta_vender.pack()


entrada_vender = tk.Entry(ventana)

entrada_vender.pack()


boton_registrar = tk.Button(
    ventana,
    text="Registrar Producto",
    command=registrar_producto
)

boton_registrar.pack()


boton_vender = tk.Button(
    ventana,
    text="Vender",
    command=vender_producto
)

boton_vender.pack()


boton_reabastecer = tk.Button(
    ventana,
    text="Reabastecer",
    command=reabastecer_producto
)

boton_reabastecer.pack()


resultado = tk.Label(
    ventana,
    text=""
)

resultado.pack()


ventana.mainloop()
