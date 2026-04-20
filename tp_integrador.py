# ejercicio 1

print("ejercicio 1")

nombre = input("Nombre del cliente: ")

while nombre == "" or nombre.isalpha() == False:
    print("error, el nombre debe tener letras y no estar vacío.")
    nombre = input("Nombre del cliente: ")

cantidad = input("Cantidad de productos: ")

while cantidad.isdigit() == False or int(cantidad) <= 0:
    print("error, ingrese un número mayor a 0.")
    cantidad = input("Cantidad de productos: ")

cantidad = int(cantidad)

total_sin_descuentos = 0
total_con_descuentos = 0

for i in range(1, cantidad + 1):
    precio = input(f"Producto {i} - Precio: ")

    while precio.isdigit() == False:
        print("error, el precio debe ser un número sin comas.")
        precio = input(f"Producto {i} - Precio: ")

    precio = int(precio)

    descuento = input(f"Producto {i} - ¿con descuento? (S/N): ")

    while descuento.lower() != "s" and descuento.lower() != "n":
        print("Error: ingrese S o N.")
        descuento = input(f"Producto {i} - ¿con descuento? (S/N): ")

    total_sin_descuentos = total_sin_descuentos + precio

    if descuento.lower() == "s":
        precio_final = precio - (precio * 0.10)
    else:
        precio_final = precio

    total_con_descuentos = total_con_descuentos + precio_final

ahorro = total_sin_descuentos - total_con_descuentos
promedio = total_con_descuentos / cantidad

print(f"Total sin descuentos: ${total_sin_descuentos}")
print(f"Total con descuentos: ${total_con_descuentos:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")

# ejercicio 2

print()
print("ejercicio 2")

usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False

while intentos < 3 and acceso == False:
    print(f"Intento {intentos + 1}/3")
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
        print("Acceso concedido.")
    else:
        print("Error: credenciales inválidas.")
        intentos = intentos + 1

if acceso == False:
    print("Cuenta bloqueada.")
else:
    opcion = ""

    while opcion != "4":
        print()
        print("1) Ver estado de inscripción")
        print("2) Cambiar clave")
        print("3) Mostrar mensaje motivacional")
        print("4) Salir")

        opcion = input("Opción: ")

        while opcion.isdigit() == False:
            print("Error: ingrese un número válido.")
            opcion = input("Opción: ")

        while int(opcion) < 1 or int(opcion) > 4:
            print("Error: opción fuera de rango.")
            opcion = input("Opción: ")

            while opcion.isdigit() == False:
                print("Error: ingrese un número válido.")
                opcion = input("Opción: ")

        if opcion == "1":
            print("Estado: Inscripto")

        elif opcion == "2":
            nueva_clave = input("Nueva clave: ")

            while len(nueva_clave) < 6:
                print("Error: mínimo 6 caracteres.")
                nueva_clave = input("Nueva clave: ")

            confirmar = input("Confirmar nueva clave: ")

            if nueva_clave == confirmar:
                clave_correcta = nueva_clave
                print("Clave cambiada correctamente.")
            else:
                print("Error: las claves no coinciden.")

        elif opcion == "3":
            print("Seguí intentando, ya va a salir")

        elif opcion == "4":
            print("Saliendo")

# ejercicio 3

print()
print("ejercicio 3")

operador = input("Nombre del operador: ")

while operador == "" or operador.isalpha() == False:
    print("Error: ingrese solo letras.")
    operador = input("Nombre del operador: ")

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

opcion = ""

while opcion != "5":
    print()
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion = input("Opción: ")

    while opcion.isdigit() == False:
        print("Error: ingrese un número.")
        opcion = input("Opción: ")

    while int(opcion) < 1 or int(opcion) > 5:
        print("Error: opción inválida.")
        opcion = input("Opción: ")

        while opcion.isdigit() == False:
            print("Error: ingrese un número.")
            opcion = input("Opción: ")

    if opcion == "1":
        dia = input("Elegí día (1=Lunes, 2=Martes): ")

        while dia.isdigit() == False:
            print("Error: ingrese un número.")
            dia = input("Elegí día (1=Lunes, 2=Martes): ")

        while int(dia) < 1 or int(dia) > 2:
            print("Error: día inválido.")
            dia = input("Elegí día (1=Lunes, 2=Martes): ")

            while dia.isdigit() == False:
                print("Error: ingrese un número.")
                dia = input("Elegí día (1=Lunes, 2=Martes): ")

        paciente = input("Nombre del paciente: ")

        while paciente == "" or paciente.isalpha() == False:
            print("Error: ingrese solo letras.")
            paciente = input("Nombre del paciente: ")

        if dia == "1":
            if lunes1 == paciente or lunes2 == paciente or lunes3 == paciente or lunes4 == paciente:
                print("Error: ese paciente ya tiene turno en Lunes.")
            else:
                if lunes1 == "":
                    lunes1 = paciente
                    print("Turno reservado el Lunes - Turno 1")
                elif lunes2 == "":
                    lunes2 = paciente
                    print("Turno reservado el Lunes - Turno 2")
                elif lunes3 == "":
                    lunes3 = paciente
                    print("Turno reservado el Lunes - Turno 3")
                elif lunes4 == "":
                    lunes4 = paciente
                    print("Turno reservado el Lunes - Turno 4")
                else:
                    print("No hay lugares el Lunes.")

        elif dia == "2":
            if martes1 == paciente or martes2 == paciente or martes3 == paciente:
                print("Error: ese paciente ya tiene turno en Martes.")
            else:
                if martes1 == "":
                    martes1 = paciente
                    print("Turno reservado el Martes - Turno 1")
                elif martes2 == "":
                    martes2 = paciente
                    print("Turno reservado el Martes - Turno 2")
                elif martes3 == "":
                    martes3 = paciente
                    print("Turno reservado el Martes - Turno 3")
                else:
                    print("No hay lugares el Martes.")

    elif opcion == "2":
        dia = input("Elegí día (1=Lunes, 2=Martes): ")

        while dia.isdigit() == False:
            print("Error: ingrese un número.")
            dia = input("Elegí día (1=Lunes, 2=Martes): ")

        while int(dia) < 1 or int(dia) > 2:
            print("Error: día inválido.")
            dia = input("Elegí día (1=Lunes, 2=Martes): ")

            while dia.isdigit() == False:
                print("Error: ingrese un número.")
                dia = input("Elegí día (1=Lunes, 2=Martes): ")

        paciente = input("Nombre del paciente a cancelar: ")

        while paciente == "" or paciente.isalpha() == False:
            print("Error: ingrese solo letras.")
            paciente = input("Nombre del paciente a cancelar: ")

        encontrado = False

        if dia == "1":
            if lunes1 == paciente:
                lunes1 = ""
                encontrado = True
            elif lunes2 == paciente:
                lunes2 = ""
                encontrado = True
            elif lunes3 == paciente:
                lunes3 = ""
                encontrado = True
            elif lunes4 == paciente:
                lunes4 = ""
                encontrado = True

        elif dia == "2":
            if martes1 == paciente:
                martes1 = ""
                encontrado = True
            elif martes2 == paciente:
                martes2 = ""
                encontrado = True
            elif martes3 == paciente:
                martes3 = ""
                encontrado = True

        if encontrado:
            print("Turno cancelado correctamente.")
        else:
            print("Ese paciente no tenía turno en ese día.")

    elif opcion == "3":
        dia = input("Elegí día (1=Lunes, 2=Martes): ")

        while dia.isdigit() == False:
            print("Error: ingrese un número.")
            dia = input("Elegí día (1=Lunes, 2=Martes): ")

        while int(dia) < 1 or int(dia) > 2:
            print("Error: día inválido.")
            dia = input("Elegí día (1=Lunes, 2=Martes): ")

            while dia.isdigit() == False:
                print("Error: ingrese un número.")
                dia = input("Elegí día (1=Lunes, 2=Martes): ")

        if dia == "1":
            print("Agenda del Lunes")
            if lunes1 == "":
                print("Turno 1: (libre)")
            else:
                print("Turno 1:", lunes1)

            if lunes2 == "":
                print("Turno 2: (libre)")
            else:
                print("Turno 2:", lunes2)

            if lunes3 == "":
                print("Turno 3: (libre)")
            else:
                print("Turno 3:", lunes3)

            if lunes4 == "":
                print("Turno 4: (libre)")
            else:
                print("Turno 4:", lunes4)

        elif dia == "2":
            print("Agenda del Martes")
            if martes1 == "":
                print("Turno 1: (libre)")
            else:
                print("Turno 1:", martes1)

            if martes2 == "":
                print("Turno 2: (libre)")
            else:
                print("Turno 2:", martes2)

            if martes3 == "":
                print("Turno 3: (libre)")
            else:
                print("Turno 3:", martes3)

    elif opcion == "4":
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "":
            ocupados_lunes = ocupados_lunes + 1
        if lunes2 != "":
            ocupados_lunes = ocupados_lunes + 1
        if lunes3 != "":
            ocupados_lunes = ocupados_lunes + 1
        if lunes4 != "":
            ocupados_lunes = ocupados_lunes + 1

        if martes1 != "":
            ocupados_martes = ocupados_martes + 1
        if martes2 != "":
            ocupados_martes = ocupados_martes + 1
        if martes3 != "":
            ocupados_martes = ocupados_martes + 1

        disponibles_lunes = 4 - ocupados_lunes
        disponibles_martes = 3 - ocupados_martes

        print("Lunes - Ocupados:", ocupados_lunes, "- Disponibles:", disponibles_lunes)
        print("Martes - Ocupados:", ocupados_martes, "- Disponibles:", disponibles_martes)

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Día con más turnos: Empate")

    elif opcion == "5":
        print("Cerrando sistema.")

# ejercicio 4

print()
print("ejercicio 4")

agente = input("Nombre del agente: ")

while agente == "" or agente.isalpha() == False:
    print("Error: ingrese solo letras.")
    agente = input("Nombre del agente: ")

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

forzar_seguidas = 0
bloqueado = False

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and bloqueado == False:
    print("Agente:", agente)
    print("Energía:", energia)
    print("Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras_abiertas)
    print("Alarma:", alarma)
    print("Código parcial:", codigo_parcial)

    print("1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    opcion = input("Elegí una opción: ")

    while opcion.isdigit() == False:
        print("Error: ingrese un número.")
        opcion = input("Elegí una opción: ")

    while int(opcion) < 1 or int(opcion) > 3:
        print("Error: opción inválida.")
        opcion = input("Elegí una opción: ")

        while opcion.isdigit() == False:
            print("Error: ingrese un número.")
            opcion = input("Elegí una opción: ")

    if opcion == "1":
        forzar_seguidas = forzar_seguidas + 1

        energia = energia - 20
        tiempo = tiempo - 2

        if forzar_seguidas == 3:
            alarma = True
            print("La cerradura se trabó. Se activó la alarma y no abriste la cerradura.")
        else:
            if energia < 40:
                print("Tenés poca energía. Hay riesgo de alarma.")
                numero = input("Elegí un número del 1 al 3: ")

                while numero.isdigit() == False:
                    print("Error: ingrese un número.")
                    numero = input("Elegí un número del 1 al 3: ")

                while int(numero) < 1 or int(numero) > 3:
                    print("Error: número fuera de rango.")
                    numero = input("Elegí un número del 1 al 3: ")

                    while numero.isdigit() == False:
                        print("Error: ingrese un número.")
                        numero = input("Elegí un número del 1 al 3: ")

                if numero == "3":
                    alarma = True
                    print("Se activó la alarma.")

            if alarma == False:
                cerraduras_abiertas = cerraduras_abiertas + 1
                print("Abriste una cerradura.")
            else:
                print("No pudiste abrir la cerradura por la alarma.")

    elif opcion == "2":
        forzar_seguidas = 0

        energia = energia - 10
        tiempo = tiempo - 3

        print("Hackeando panel...")
        abrio_por_codigo = False

        for paso in range(1, 5):
            codigo_parcial = codigo_parcial + "A"
            print("Paso", paso, "- Código parcial:", codigo_parcial)

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3 and abrio_por_codigo == False:
            cerraduras_abiertas = cerraduras_abiertas + 1
            abrio_por_codigo = True
            print("El hackeo abrió una cerradura automáticamente.")

    elif opcion == "3":
        forzar_seguidas = 0

        tiempo = tiempo - 1
        energia = energia + 15

        if energia > 100:
            energia = 100

        if alarma == True:
            energia = energia - 10
            print("Descansaste, pero la alarma te consumió energía extra.")

        print("Descansaste un poco.")

    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        bloqueado = True

if cerraduras_abiertas == 3:
    print("VICTORIA: abriste la bóveda.")
elif bloqueado == True:
    print("DERROTA: el sistema se bloqueó por la alarma.")
elif energia <= 0 or tiempo <= 0:
    print("DERROTA: te quedaste sin energía o sin tiempo.")

# ejercicio 5

print()
print("ejercicio 5")

nombre = input("Nombre del Gladiador: ")

while nombre == "" or nombre.isalpha() == False:
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_pesado = 15
danio_enemigo = 12
turno_gladiador = True
juego_activo = True

print("=== INICIO DEL COMBATE ===")

while juego_activo == True:
    if turno_gladiador == True:
        print()
        print(nombre + " (HP: " + str(vida_jugador) + ") vs Enemigo (HP: " + str(vida_enemigo) + ") | Pociones: " + str(pociones))
        print("Elige acción:")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")

        opcion = input("Opción: ")

        while opcion.isdigit() == False:
            print("Error: Ingrese un número válido.")
            opcion = input("Opción: ")

        while int(opcion) < 1 or int(opcion) > 3:
            print("Error: Opción inválida.")
            opcion = input("Opción: ")

            while opcion.isdigit() == False:
                print("Error: Ingrese un número válido.")
                opcion = input("Opción: ")

        if opcion == "1":
            if vida_enemigo < 20:
                danio_final = danio_pesado * 1.5
                print("¡Golpe crítico!")
            else:
                danio_final = danio_pesado

            vida_enemigo = vida_enemigo - danio_final
            print(f"¡Atacaste al enemigo por {danio_final} puntos de daño!")

        elif opcion == "2":
            print(">> ¡Inicias una ráfaga de golpes!")
            for i in range(3):
                vida_enemigo = vida_enemigo - 5
                print("> Golpe conectado por 5 de daño")

        elif opcion == "3":
            if pociones > 0:
                vida_jugador = vida_jugador + 30
                pociones = pociones - 1
                print("Te curaste 30 puntos de vida.")
            else:
                print("¡No quedan pociones!")

        turno_gladiador = False

    if vida_enemigo <= 0:
        juego_activo = False
    else:
        if turno_gladiador == False:
            vida_jugador = vida_jugador - danio_enemigo
            print(f">> ¡El enemigo contraataca por {danio_enemigo} puntos!")

            turno_gladiador = True

    if vida_jugador <= 0 or vida_enemigo <= 0:
        juego_activo = False

if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")
