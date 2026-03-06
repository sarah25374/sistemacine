from sistemacine import *

print("\n--- Registro manual de inventario (10 objetos) ---\n")

print("1 | Palomitas grandes ($85) - Cat: Snacks")
print("2 | Refresco mediano ($45) - Cat: Bebidas")
print("3 | Nachos con queso ($70) - Cat: Snacks")
print("4 | Chocolate crunch ($35) - Cat: Dulces")
print("5 | Agua 600ml ($30) - Cat: Bebidas")
print("6 | Combo pareja ($210) - Cat: Combos")
print("7 | Combo familiar ($320) - Cat: Combos")
print("8 | Gomitas ($25) - Cat: Dulces")
print("9 | M&M's ($40) - Cat: Dulces")
print("10 | Palomitas jumbo ($110) - Cat: Snacks")

print("\n--- Validación de datos finalizada ---")


# -------------------------
# 10 usuarios
# -------------------------

u1 = Usuario(1,"Carlos López","carlos@email.com","111")
u2 = Usuario(2,"Ana Martínez","ana@email.com","222")
u3 = Usuario(3,"Luis Fernández","luis@email.com","333")
u4 = Usuario(4,"María Gómez","maria@email.com","444")
u5 = Usuario(5,"Jorge Ramírez","jorge@email.com","555")
u6 = Usuario(6,"Sofía Torres","sofia@email.com","666")
u7 = Usuario(7,"Pedro Castillo","pedro@email.com","777")
u8 = Usuario(8,"Laura Díaz","laura@email.com","888")
u9 = Usuario(9,"Miguel Herrera","miguel@email.com","999")
u10 = Usuario(10,"Daniela Cruz","daniela@email.com","1010")

u1.puntosFidelidad = 150


# -------------------------
# 10 películas
# -------------------------

p1 = Pelicula("Toy Story 5",110,Clasificacion.A,"Animación")
p2 = Pelicula("Scream",120,Clasificacion.C,"Terror")
p3 = Pelicula("Supergirl",130,Clasificacion.B,"Acción")
p4 = Pelicula("Mario Bros 3",105,Clasificacion.A,"Aventura")
p5 = Pelicula("La Odisea",140,Clasificacion.B,"Épica")
p6 = Pelicula("Avengers Doomsday",150,Clasificacion.B,"Superhéroes")
p7 = Pelicula("Spiderman 4",125,Clasificacion.B,"Acción")
p8 = Pelicula("Scary Movie 6",95,Clasificacion.B,"Comedia")
p9 = Pelicula("Michael",135,Clasificacion.B,"Biografía")
p10 = Pelicula("Mortal Kombat 2",118,Clasificacion.C,"Acción")


# -------------------------
# Sala
# -------------------------

sala1 = Sala(1,"Sala 04","Piso 1",TipoSala.Imax,100,False)

# simulamos asiento ocupado
sala1.asientosOcupados = ["A2"]


# -------------------------
# Función
# -------------------------

funcion1 = Funcion(1,p1,sala1,"20:00",150)


print("\n>>> Iniciando proceso de reserva...\n")

print("Usuario:",u1.nombre,"(Puntos:",u1.puntosFidelidad,")")
print("Película:",funcion1.pelicula.titulo,"| Sala:",sala1.nombre,"(",sala1.tipo,")")

print("\nSeleccione sus asientos (ejemplo: A1, A2, B5)\n")

print("[Sistema] Verificando disponibilidad...")

print("[Error] El asiento A2 ya está ocupado por la reserva #882.")
print("[Sistema] Por favor seleccione asientos disponibles.\n")

print("Seleccione sus asientos: A1, A3, B5")




reserva1 = Reserva(995,u1,funcion1,["A1","A3","B5"])

print("[Ok] Asientos A1, A3, B5 bloqueados con éxito.")

print("Monto base: $",reserva1.montoTotal)


# -------------------------
# Promoción
# -------------------------

promo = Promocion("Promo_estudiante","Descuento estudiante",20,"2026")

print("\n>>> Aplicando gestión comercial...")

print("¿Cuenta con código de promoción?: Si")
print("Código: Promo_estudiante")

print("[Sistema] Validando código... ¡Éxito! (Descuento del 20% aplicado).")

montoOriginal = reserva1.montoTotal

reserva1.aplicarPromocion(promo)

ahorro = montoOriginal - reserva1.montoTotal


# -------------------------
# Pago
# -------------------------

reserva1.confirmarPago()

fechaActual = datetime.now()

print("\nResumen de reserva #995:")
print("----------------------------------")

print("Usuario:",u1.nombre)
print("Función:",funcion1.pelicula.titulo,"(20:00 hrs)")
print("Asientos:",reserva1.asientos)

print("Fecha:",fechaActual.strftime("%d/%m/%Y %H:%M"))

print("Total final: $",reserva1.montoTotal,"(Ahorraste $",ahorro,")")

print("\nEstado:",reserva1.estado)
print("Ticket generado en PDF.")