from gestcaf import *

print("\n---Registro---\n")

c1 = cliente(1, "diego luna", "dluna@gmail.com", 15)
c2 = cliente(2, "sofia navarro", "sofi@hotmail.com", 120)
c3 = cliente(3, "carlos v", "carlos@yahoo.com", 0)
c4 = cliente(4, "andrea g", "andy@gmail.com", 50)
c5 = cliente(5, "memo ochoa", "memo@hotmail.com", 300)
c6 = cliente(6, "javier hernandez", "javi@gmail.com", 10)
c7 = cliente(7, "paulina rubio", "pau@yahoo.com", 80)
c8 = cliente(8, "luis fernando", "luis@gmail.com", 25)
c9 = cliente(9, "ximena s", "xime@hotmail.com", 500)
c10 = cliente(10, "roberto m", "beto@gmail.com", 0)

lista_clientes = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
for c in lista_clientes:
    print(f"cliente {c.id_persona}: {c.nombre}")

print("\n")

e1 = empleado(1, "edgar", "edgar@cafe.com", "e01", rol.gerente)
e2 = empleado(2, "fernando", "fer@cafe.com", "e02", rol.barista)
e3 = empleado(3, "juan", "juan@cafe.com", "e03", rol.mesero)
e4 = empleado(4, "ana", "ana@cafe.com", "e04", rol.mesero)
e5 = empleado(5, "paco", "paco@cafe.com", "e05", rol.barista)
e6 = empleado(6, "luz", "luz@cafe.com", "e06", rol.barista)
e7 = empleado(7, "luis", "luism@cafe.com", "e07", rol.mesero)
e8 = empleado(8, "flor", "flor@cafe.com", "e08", rol.mesero)
e9 = empleado(9, "raul", "raul@cafe.com", "e09", rol.barista)
e10 = empleado(10, "carolina", "caro@cafe.com", "e10", rol.gerente)

lista_empleados = [e1, e2, e3, e4, e5, e6, e7, e8, e9, e10]
for emp in lista_empleados:
    print(f"empleado {emp.id_persona}: {emp.nombre}")

print("\n")

b1 = bebida(1, "te verde", 40.0, "mediano", temp.fria)
b2 = bebida(2, "macchiato", 65.0, "grande", temp.caliente)
b3 = bebida(3, "limonada", 45.0, "chico", temp.fria)
b4 = bebida(4, "cafe de olla", 35.0, "mediano", temp.caliente)
b5 = bebida(5, "frappe oreo", 80.0, "grande", temp.fria)
b6 = bebida(6, "te manzanilla", 25.0, "chico", temp.caliente)
b7 = bebida(7, "jugo verde", 55.0, "mediano", temp.fria)
b8 = bebida(8, "latte", 60.0, "grande", temp.caliente)
b9 = bebida(9, "agua de jamaica", 20.0, "mediano", temp.fria)
b10 = bebida(10, "cold brew", 70.0, "chico", temp.fria)

lista_bebidas = [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10]
for b in lista_bebidas:
    print(f"bebida {b.id_producto}: {b.nombre} a ${b.precio_base}")

print("\n")

p1 = postre(1, "pastel rojo", 65.0, False, False)
p2 = postre(2, "galleta vegana", 30.0, True, False)
p3 = postre(3, "crepa", 50.0, False, False)
p4 = postre(4, "tiramisu", 75.0, False, False)
p5 = postre(5, "pan de elote", 45.0, False, True)
p6 = postre(6, "muffin platano", 35.0, True, False)
p7 = postre(7, "flan", 40.0, False, False)
p8 = postre(8, "macarons", 80.0, False, True)
p9 = postre(9, "churros", 30.0, False, False)
p10 = postre(10, "gelatina", 25.0, False, True)

lista_postres = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10]
for p in lista_postres:
    print(f"postre {p.id_producto}: {p.nombre}")

print("\n")

pe1 = pedido(1, [b1, p2], estado_pedido.entregado)
pe2 = pedido(2, [b3, b4, p1], estado_pedido.pendiente)
pe3 = pedido(3, [b8], estado_pedido.preparando)
pe4 = pedido(4, [b5, p6, p7], estado_pedido.entregado)
pe5 = pedido(5, [b2, b2, p4, p4], estado_pedido.pendiente)
pe6 = pedido(6, [b10], estado_pedido.preparando)
pe7 = pedido(7, [b7, p3], estado_pedido.entregado)
pe8 = pedido(8, [b6, p5], estado_pedido.pendiente)
pe9 = pedido(9, [b9, p9], estado_pedido.entregado)
pe10 = pedido(10, [b1, b10, p8, p10], estado_pedido.pendiente)

lista_pedidos = [pe1, pe2, pe3, pe4, pe5, pe6, pe7, pe8, pe9, pe10]
for ped in lista_pedidos:
    print(f"pedido numero {ped.id_pedido} esta en {ped.estado.value}")

print("\nMetodos\n")
c4.login()
c4.actualizar_perfil("andrea_nueva@gmail.com")

bodega = inventario()
e1.actualizar_inventario(bodega, "leche", 5)
e1.actualizar_inventario(bodega, "cafe tostado", 2)
bodega.notificar_faltante()

b3.agregar_extra("jarabe")
b3.agregar_extra("hielo")
print(f"precio de la limonada con extras: {b3.calcular_precio_final()}")

e2.cambiar_estado_pedido(pe1, estado_pedido.preparando)

print("\nRegistrando pedido...\n")

print(f"atendiendo a: {c2.nombre} (tiene {c2.puntos_fidelidad} puntos)")

orden_actual = pedido(999, [b2, p4], estado_pedido.pendiente)
orden_actual.validar_stock(bodega)

total_pagar = orden_actual.calcular_total()
print(f"la cuenta es de: ${total_pagar}")

respuesta = input("quiere canjear puntos de cliente? (si/no): ")

if respuesta == "si":
    if c2.canjear_puntos():
        total_pagar = total_pagar - 20.0
        print(f"se hizo el descuento. el total bajo a: ${total_pagar}")

c2.realizar_pedido(orden_actual)
e2.cambiar_estado_pedido(orden_actual, estado_pedido.entregado)

print("\nticket de compra:")
print("----------------------------")
print(f"cliente: {c2.nombre}")
print(f"estatus: {orden_actual.estado.value}")
for articulo in orden_actual.productos:
    print(f"- {articulo.nombre}")
print(f"total cobrado: ${total_pagar}")
print("----------------------------\n")