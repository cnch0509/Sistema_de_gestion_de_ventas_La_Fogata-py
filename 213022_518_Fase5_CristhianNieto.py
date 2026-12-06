#Cristhian Camilo Nieto Hernandez
#Codigo de grupo: 213022_518
#Programa: Ingenieria Multimedia
#Código Fuente: autoría propipa

import tkinter as tk
from tkinter import messagebox

#Matriz de productos disponibles en el restaurante
MATRIZ_PRODUCTOS = [
    ["Codigo","Nombre del producto", "Categoría", "Precio base"],
    ["1","Empanadas de carne", "Entrada", 12000],
    ["2","Brochetas Mixtas", "Entrada", 14500],
    ["3","Aritos de cebolla", "Entrada", 13000],
    ["4","Hamburguesa de la casa", "Plato principal", 18000],
    ["5","Pizza de Peperoni", "Plato principal", 22000],
    ["6","Pasta al burro", "Plato principal", 25000],
    ["7","Ensalada César", "Plato principal", 16000],
    ["8","Tacos de pollo", "Plato principal", 21000],
    ["9","Lasaña de carne", "Plato principal", 27000],
    ["10","Tiramisú", "Postre", 10000],
    ["11","Cheesecake de frutos rojos", "Postre", 11000],
    ["12","Brownie con helado", "Postre", 12500],
    ["13","Limonada de hierbabuena", "Bebida", 6000],
    ["14","Cocacola", "Bebida", 5000],
    ["15","Jugo natural", "Bebida", 8000],
    ["16","Té frío", "Bebida", 7000],
    ["17","Café americano", "Bebida", 4500],
    ["18","Malteada de fresa", "Bebida", 9500],
]

pedido_adicional=1

#Funcion de validacion de datos ingresados por el usuario
def solicitar_entero(mensaje, minimo, maximo=None):
    while True:
        try:
            valor = int(input(mensaje).strip())
        except ValueError:
            print("Entrada no válida. Ingrese un número entero.")
            continue

        if valor < minimo or (maximo is not None and valor > maximo):
            if maximo is None:
                print(f"Ingrese un valor igual o mayor que {minimo}.")
            else:
                print(f"Seleccione un valor entre {minimo} y {maximo}.")
            continue
        return valor

messagebox.showinfo("La Fogata Gastro Bar","Sistema de gestion de ventas")

print("Carta disponible para hoy:")
for carta in MATRIZ_PRODUCTOS:
    print(" | ".join(str(dato) for dato in carta))

#Modulo de caldulo de pedidos y descuentos aplicables a los productos
while pedido_adicional==1:
   
    print("Seleccione los productos que desea ordenar:")

    id_producto=solicitar_entero("Ingrese el Codigo del producto: \n",1,len(MATRIZ_PRODUCTOS) - 1)
    cantidad_producto=solicitar_entero("¿Cantidad deseada? \n",1)
    nombre_producto=MATRIZ_PRODUCTOS[id_producto][1]
    Vr_total_producto=cantidad_producto*MATRIZ_PRODUCTOS[id_producto][3]

#Validacion de descuentos aplicables a los productos de la carta
    if MATRIZ_PRODUCTOS[id_producto][2]=="Plato principal" and Vr_total_producto > 50000:
        descuento=Vr_total_producto*0.15
        Vr_total_producto=Vr_total_producto-descuento
        print(f"Tienes un descuento del 15% por su orden de {nombre_producto}\nValor sin descuento es : $ {Vr_total_producto + descuento} \nDescuento es: $ {descuento}\nValor total es : ${Vr_total_producto}")
    else:
        print(f"El valor total de {nombre_producto} es ${Vr_total_producto}")
  
    confirmacion_pedido=solicitar_entero(
        "¿Desea confirmar su pedido? 1 - Sí, 2 - No: \n",1,2)
    if confirmacion_pedido==1:
        print("Pedido confirmado")
    elif confirmacion_pedido==2:
        print("Pedido cancelado")

    pedido_adicional=solicitar_entero(
        "¿Desea agregar otro producto a su pedido? 1 - Sí, 2 - No: \n",1,2)
    if pedido_adicional==1:
        print("Ingrese los datos de su nuevo pedido")
    else:
        messagebox.showinfo("Fin de la compra", "Su pedido ha ingresado a la cocina, \nGracias por elegir La Fogata Gastro Bar\n ¡Bye!")