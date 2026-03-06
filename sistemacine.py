from enum import Enum

# =========================
# ENUMS
# =========================

class EstadoReserva(Enum):
    ACTIVA = "Activa"
    PAGADA = "Pagada"
    CANCELADA = "Cancelada"


class TipoSala(Enum):
    DOS_D = "2D"
    TRES_D = "3D"
    IMAX = "IMAX"
    VIP = "VIP"


class Clasificacion(Enum):
    AA = "AA"
    A = "A"
    B = "B"
    B15 = "B15"
    C = "C"


# =========================
# CLASE PERSONA
# =========================

class Persona:
    def _init_(self, idPersona, nombre, email, telefono):
        self.idPersona = idPersona
        self.nombre = nombre
        self.email = email
        self.telefono = telefono

    def login(self):
        print(f"{self.nombre} inició sesión")

    def logout(self):
        print(f"{self.nombre} cerró sesión")


# =========================
# CLASE USUARIO (HERENCIA)
# =========================

class Usuario(Persona):
    def _init_(self, idPersona, nombre, email, telefono):
        super()._init_(idPersona, nombre, email, telefono)
        self.reservas = []

    def crearReserva(self, reserva):
        self.reservas.append(reserva)
        print(f"Reserva creada para {self.nombre}")

    def cancelarReserva(self, reserva):
        reserva.estado = EstadoReserva.CANCELADA
        print(f"Reserva cancelada por {self.nombre}")


# =========================
# CLASE PELICULA
# =========================

class Pelicula:
    def _init_(self, titulo, duracion, clasificacion, genero):
        self.titulo = titulo
        self.duracion = duracion
        self.clasificacion = Clasificacion(clasificacion)
        self.genero = genero


# =========================
# CLASE SALA
# =========================

class Sala:
    def _init_(self, idSala, nombre, ubicacion, tipo, capacidad, tieneVip):
        self.idSala = idSala
        self.nombre = nombre
        self.ubicacion = ubicacion
        self.tipo = TipoSala(tipo)
        self.capacidad = capacidad
        self.tieneVip = tieneVip


# =========================
# CLASE FUNCION
# =========================

class Funcion:
    def _init_(self, idFuncion, pelicula, sala, horario, precio):
        self.idFuncion = idFuncion
        self.pelicula = pelicula
        self.sala = sala
        self.horario = horario
        self.precio = precio

    def obtenerDetallesFuncion(self):
        print("Función:", self.idFuncion)
        print("Película:", self.pelicula.titulo)
        print("Sala:", self.sala.nombre)
        print("Tipo:", self.sala.tipo.value)
        print("Horario:", self.horario)
        print("Precio:", self.precio)
        print("--------------------------")


# =========================
# CLASE RESERVA
# =========================

class Reserva:
    def _init_(self, idReserva, usuario, funcion, asientos):
        self.idReserva = idReserva
        self.usuario = usuario
        self.funcion = funcion
        self.asientos = asientos
        self.estado = EstadoReserva.ACTIVA
        self.montoTotal = len(asientos) * funcion.precio

    def confirmarPago(self):
        self.estado = EstadoReserva.PAGADA
        print(f"Pago confirmado para {self.usuario.nombre}")

    def aplicarPromocion(self, promocion):
        descuento = self.montoTotal * (promocion.descuento / 100)
        self.montoTotal -= descuento
        print("Promoción aplicada")

    def generarTicket(self):
        print("===== TICKET =====")
        print("Cliente:", self.usuario.nombre)
        print("Película:", self.funcion.pelicula.titulo)
        print("Sala:", self.funcion.sala.nombre)
        print("Asientos:", self.asientos)
        print("Total:", self.montoTotal)
        print("Estado:", self.estado.value)
        print("==================")


# =========================
# CLASE PROMOCION
# =========================

class Promocion:
    def _init_(self, codigo, descripcion, descuento, fechaVencimiento):
        self.codigo = codigo
        self.descripcion = descripcion
        self.descuento = descuento
        self.fechaVencimiento = fechaVencimiento
        