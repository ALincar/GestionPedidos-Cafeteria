from enum import Enum
from abc import ABC

class rol(Enum):
    barista = "barista"
    mesero = "mesero"
    gerente = "gerente"

class temp(Enum):
    fria = "fria"
    caliente = "caliente"

class estado_pedido(Enum):
    pendiente = "pendiente"
    preparando = "preparando"
    entregado = "entregado"

class persona(ABC):
    def __init__(self, id_persona, nombre, email):
        self.id_persona = id_persona
        self.nombre = nombre
        self.email = email
    def login(self):
        print(f"el usuario {self.nombre} inicio sesion")
    def actualizar_perfil(self, nuevo_correo):
        self.email = nuevo_correo
        print("se guardo el nuevo correo")

class cliente(persona):
    def __init__(self, id_persona, nombre, email, puntos_fidelidad):
        super().__init__(id_persona, nombre, email)
        self.puntos_fidelidad = puntos_fidelidad
        self.historial_pedidos = []
    def realizar_pedido(self, nuevo_pedido):
        self.historial_pedidos.append(nuevo_pedido)
        print("el pedido se guardo en el historial")
    def consultar_historial(self):
        print(f"el cliente {self.nombre} tiene {len(self.historial_pedidos)} pedidos")
    def canjear_puntos(self):
        if self.puntos_fidelidad >= 50:
            self.puntos_fidelidad -= 50
            print("se descontaron 50 puntos")
            return True
        else:
            print("faltan puntos para el canje")
            return False

class empleado(persona):
    def __init__(self, id_persona, nombre, email, id_empleado, rol_empleado):
        super().__init__(id_persona, nombre, email)
        self.id_empleado = id_empleado
        self.rol = rol_empleado
    def actualizar_inventario(self, inventario_actual, ingrediente, cantidad):
        inventario_actual.ingredientes[ingrediente] = cantidad
        print(f"se agregaron {cantidad} de {ingrediente}")
    def cambiar_estado_pedido(self, ped, nuevo_estado):
        ped.estado = nuevo_estado
        print(f"el pedido {ped.id_pedido} ahora esta {nuevo_estado.value}")

class producto_base:
    def __init__(self, id_producto, nombre, precio_base):
        self.id_producto = id_producto
        self.nombre = nombre
        self.precio_base = precio_base

class bebida(producto_base):
    def __init__(self, id_producto, nombre, precio_base, tamano, temperatura):
        super().__init__(id_producto, nombre, precio_base)
        self.tamano = tamano
        self.temperatura = temperatura
        self.modificadores = []
    def agregar_extra(self, extra):
        self.modificadores.append(extra)
        print(f"se le puso {extra} a la bebida")
    def calcular_precio_final(self):
        cobro_extras = len(self.modificadores) * 8.5
        return self.precio_base + cobro_extras

class postre(producto_base):
    def __init__(self, id_producto, nombre, precio_base, es_vegano, sin_gluten):
        super().__init__(id_producto, nombre, precio_base)
        self.es_vegano = es_vegano
        self.sin_gluten = sin_gluten

class inventario:
    def __init__(self):
        self.ingredientes = {}
    def reducir_stock(self, ingrediente, cantidad):
        if ingrediente in self.ingredientes:
            self.ingredientes[ingrediente] -= cantidad
    def notificar_faltante(self):
        for llave, valor in self.ingredientes.items():
            if valor < 5:
                print(f"cuidado, queda muy poco de {llave}")

class pedido:
    def __init__(self, id_pedido, lista_productos, estado):
        self.id_pedido = id_pedido
        self.productos = lista_productos
        self.estado = estado
        self.total = 0.0
    def calcular_total(self):
        costo = 0
        for prod in self.productos:
            if isinstance(prod, bebida):
                costo += prod.calcular_precio_final()
            else:
                costo += prod.precio_base
        self.total = costo
        return self.total
    def validar_stock(self, inventario_local):
        print("revisando si nos alcanza en bodega...")
        hay_todo = True
        for prod in self.productos:
            if prod.nombre in inventario_local.ingredientes:
                if inventario_local.ingredientes[prod.nombre] <= 0:
                    hay_todo = False
        if hay_todo == False:
            print("falta stock para hacer esto")
            return False
        else:
            return True