#bibliotecas
import random
import Jugador
import openpyxl
from password_strength import PasswordPolicy
import matplotlib.pyplot as plt



#Declaracion de variables globales
baraja=["el gallo", "el diablito", "la dama", "el catrin", "el paraguas",
        "la sirena","la escalera","la botella", "el barril", "el arbol",
        "el melon","el valiente", "el gorrito", "la muerte", "la pera",
        "la bandera","el bandolon", "el violocello", "la garza", "el pajaro",
        "la mano", "la bota","la luna", "el cotorro","el borracho","el negrito",
        "el corazon","la sandia", "el tambor", "el camaron", "las jaras", "el musico",
        "la araña","el soldado", "la estrella", "el cazo",
        "el mundo", "el apache", "el nopal", "el alacran", "la rosa", "la calavera",
        "la campana", "el cantarito", "el venado", "el sol", "la corona", "la chalupa",
        "el pino", "el pescado","la palma","la maceta", "el arpa", "la rana"]
jugadores=list()
baraja2=list()
precio_carta=15


#Excel

wb=openpyxl.load_workbook("AyP_datos.xlsx")
wb.active=0
ws_datUsu=wb.active
wb.active=1
ws_estadistica=wb.active
wb.active=2
ws_balace=wb.active
usuarioactivo=""



#DEFINICION DE FUNCIONES----------------------------------------------------------------------
policy = PasswordPolicy.from_names(
    length=8,  #8 mínima longitud
    uppercase=1,  # al menos 1 letra mayúscula
    numbers=1,  # al menos 1 número
    special=1,  # al menos 1 carácter especial
    nonletters=1,  # al menos 1 carácter no alfabético (números, especiales, etc.)
)
def balance():
    global usuarioactivo
    for i in range(1, ws_balace.max_row + 1, 1):
        if usuarioactivo == ws_balace.cell(row=i, column=1).value:
            return ws_balace.cell(row=i, column=2).value


def retirar():
    global usuarioactivo
    b=balance()
    dep = input("cuanto decea retirar?(max: "+str(b)+")")
    if dep.isdigit():
        dep2 = int(dep)
        for i in range(1, ws_balace.max_row + 1, 1):
            if usuarioactivo == ws_balace.cell(row=i, column=1).value:
                if int(input("Se depositaran " + str(dep2*.84) + " despues de impuestos a su cuenta " + str(
                        ws_balace.cell(row=i, column=3).value) + ". Presione 1 para acpetar sino 2")) == 1:
                    if b>=dep2:
                        ws_balace.cell(row=i, column=2).value = ws_balace.cell(row=i, column=2).value - dep2
                        print("deposito realizado con exito")
                        wb.save("AyP_datos.xlsx")
                        print("tu nuevo balance es de "+str(balance()))

def depositar():
    global usuarioactivo
    dep = input("cuanto decea depositar?")
    if dep.isdigit():
        dep2=int(dep)
        for i in range(1, ws_balace.max_row+1, 1):
            if usuarioactivo == ws_balace.cell(row=i, column=1).value:
                if int(input("Se cobraran "+str(dep2)+" de su cuenta "+str(ws_balace.cell(row=i, column=3).value)+" presione 1 para acpetar sino 2"))==1:
                    ws_balace.cell(row=i, column=2).value=ws_balace.cell(row=i, column=2).value+dep2
                    wb.save("AyP_datos.xlsx")
                    print("deposito realizado con exito")


def mostrar_informacion_personal():
    global usuarioactivo
    for i in range(1, ws_datUsu.max_row, 1):
        if usuarioactivo == ws_datUsu.cell(row=i, column=1).value:
            print(f"Información personal para el usuario {usuarioactivo}:")
            print(f"Nombre: {ws_datUsu.cell(row=i, column=3).value} {ws_datUsu.cell(row=i, column=4).value} {ws_datUsu.cell(row=i, column=5).value}")
            print(f"Número Celular: {ws_datUsu.cell(row=i, column=6).value}")
            print(f"Domicilio: {ws_datUsu.cell(row=i, column=7).value}")
            print(f"Correo Electrónico: {ws_datUsu.cell(row=i, column=8).value}")
            print(f"RFC: {ws_datUsu.cell(row=i, column=9).value}")
            print(f"Cuenta Bancaria: {ws_datUsu.cell(row=i, column=10).value}")
            break
    else:
        print("Usuario no encontrado.")

# Función para modificar datos personales
def modificar_datos_personales():
    global usuarioactivo
    for i in range(1, ws_datUsu.max_row, 1):
        if usuarioactivo == ws_datUsu.cell(row=i, column=1).value:
            print(f"Modificar datos personales para el usuario {usuarioactivo}:")
            ws_datUsu.cell(row=i, column=3).value = input("Nuevo Nombre: ")
            ws_datUsu.cell(row=i, column=4).value = input("Nuevo Apellido Paterno: ")
            ws_datUsu.cell(row=i, column=5).value = input("Nuevo Apellido Materno: ")
            ws_datUsu.cell(row=i, column=6).value = int(input("Nuevo Número Celular: "))
            ws_datUsu.cell(row=i, column=7).value = input("Nuevo Domicilio: ")
            ws_datUsu.cell(row=i, column=8).value = input("Nuevo Correo Electrónico: ")
            ws_datUsu.cell(row=i, column=9).value = input("Nuevo RFC: ")
            ws_datUsu.cell(row=i, column=10).value = int(input("Nueva Cuenta Bancaria: "))
            wb.save("AyP_datos.xlsx")
            print("Datos personales modificados con éxito.")
            break
    else:
        print("Usuario no encontrado.")

# Función para cambiar contraseña
def cambiar_contrasena():
    global usuarioactivo
    for i in range(1, ws_datUsu.max_row, 1):
        if usuarioactivo == ws_datUsu.cell(row=i, column=1).value:
            print(f"Cambiar contraseña para el usuario {usuarioactivo}:")
            nueva_contrasena = input("Nueva Contraseña: ")
            ws_datUsu.cell(row=i, column=2).value = nueva_contrasena
            wb.save("AyP_datos.xlsx")
            print("Contraseña cambiada con éxito.")
            break
    else:
        print("Usuario no encontrado.")
def reglas():
    print("----- Reglas de la Lotería Mexicana -----")
    print("1. Cada jugador recibe una tabla con 16 imágenes diferentes y el objetivo es completar toda la carta")
    print("2. Se utiliza un mazo de 54 cartas con imágenes típicas, y un cantor muestra las cartas llamando el nombre de la imagen correspondiente.")
    print("3. Gana el jugador que completa primero que halla marcado las 16 imagenes")
    print("4. Las rondas pueden continuar, y el ganador recibira el 80% del dinero recabado")
    print("5. El juego fomenta la atención y la diversión, ya que los participantes deben estar atentos a las llamadas del cantor para marcar sus tablas correctamente.")
    print("6. Si existe mas de un ganador en la misma ronda el 80% del premio sera repartido entre los ganadores")
    print("7. Mentir o equivocarte en marcar las cartas es motivo para retirar la misma, si el usuario cuenta con mas de una podra seguir jugando")

def avisos_privacidad():
    print("----- Avisos de Privacidad -----")
    print("En este juego, cuidamos de tu información personal.")
    print("Tu información no será compartida con otros jugadores.")


def terminos_condiciones():
    print("----- Términos y Condiciones -----")
    print("1. Al participar en el juego, el jugador acepta cumplir con las reglas establecidas y entender que las decisiones del algoritmo son finales.")
    print("2. La información personal proporcionada durante el registro se utilizará exclusivamente con fines del juego y no se compartirá con terceros.")
    print("3. El organizador se reserva el derecho de modificar las reglas y condiciones en cualquier momento, notificando a los participantes sobre cualquier cambio relevante.")
    print("Al jugar, aceptas los términos y condiciones establecidos.")
def informacion():
    print("Bienvenido a la sección de Información. Seleccione una opción:")
    print("1. Reglas")
    print("2. Avisos de privacidad")
    print("3. Términos y Condiciones")

    opcion = input("Ingrese el número de la opción que desea consultar: ")

    if opcion == "1":
        reglas()
    elif opcion == "2":
        avisos_privacidad()
    elif opcion == "3":
        terminos_condiciones()
    else:
        print("Opción no válida. Inténtelo de nuevo.")
def graficapastel():
    v=0
    d=0
    etiquetas=['victorias','derrotas']
    for i in range(1, ws_estadistica.max_row+1, 1):
        if  usuarioactivo == ws_estadistica.cell(row=i, column=1).value:
            v = ws_estadistica.cell(row=i, column=2).value
            d = ws_estadistica.cell(row=i, column=3).value
    tamaño = [v,d]
    colors = ['lightblue', 'lightgreen']
    plt.pie(tamaño, labels=etiquetas, colors=colors, autopct='%1.1f%%', shadow=True, startangle=140)
    plt.title("Winrate")
    plt.show()

def graficagananciasperdidas():
        g = 0
        p = 0
        for i in range(1, ws_estadistica.max_row + 1, 1):
            if usuarioactivo == ws_estadistica.cell(row=i, column=1).value:
                g = ws_estadistica.cell(row=i, column=4).value
                p = ws_estadistica.cell(row=i, column=5).value
        etiquetas = ['ganancias', 'perdidas']
        tamaño = [g, p]
        plt.bar(etiquetas,tamaño)
        plt.show()

def ganador(p,c,pozo):
    print("jugador "+p.nombre+" ha ganado")
    print("has ganado"+str(pozo*0.8/(c)))
    for i in range(1, ws_estadistica.max_row+1, 1):
        if  p.nombre == ws_estadistica.cell(row=i, column=1).value:
            ws_estadistica.cell(row=i, column=2).value = ws_estadistica.cell(row=i, column=2).value + 1
            ws_estadistica.cell(row=i, column=4).value=ws_estadistica.cell(row=i, column=4).value+pozo*0.8/(c)
            ws_balace.cell(row=i, column=2).value=ws_estadistica.cell(row=i, column=2).value+pozo*0.8/(c)
            wb.save("AyP_datos.xlsx")
def perdedor(p):
    print("jugador " + p.nombre + " ha perdido")
    for i in range(1, ws_estadistica.max_row+1, 1):
        if p.nombre == ws_estadistica.cell(row=i, column=1).value:
            ws_estadistica.cell(row=i, column=3).value = ws_estadistica.cell(row=i, column=3).value + 1
            ws_estadistica.cell(row=i, column=5).value = ws_estadistica.cell(row=i, column=5).value + p.nC*precio_carta
            wb.save("AyP_datos.xlsx")

def iniciodesesion2(cuenta):
    for i in range(1, ws_datUsu.max_row+1, 1):
        if cuenta == ws_datUsu.cell(row=i, column=1).value:
            if ws_datUsu.cell(row=i, column=11).value==1:
                for k in range(0,3,1):
                    contraseña=input("ingrese su contraseña")
                    if contraseña==ws_datUsu.cell(row=i, column=2).value:
                        print("ingreso correcto")
                        return True
                    else:
                        print("contraseña incorrecta agreguela de nuevo")
                print("numero de intentos excedidos cuenta bloqueada")
                ws_datUsu.cell(row=i, column=11).value =0
                wb.save("AyP_datos.xlsx")
                menu()
            else:
                print("cuenta bloqueada")
    print("usuario no encontrado")
    iniciodesesion2(input("ingrese de nuevo el usuario"))

def inicio_sesion(cuenta):
    global usuarioactivo
    for i in range(1, ws_datUsu.max_row+1, 1):
        if cuenta == ws_datUsu.cell(row=i, column=1).value:

            if ws_datUsu.cell(row=i, column=11).value == 1:
                for k in range(0,3,1):
                    contraseña=input("ingrese su contraseña")
                    if contraseña==ws_datUsu.cell(row=i, column=2).value:

                        print("ingreso correcto")
                        usuarioactivo= ws_datUsu.cell(row=i, column=1).value
                        menu()


                    else:
                        print("contraseña incorrecta agreguela de nuevo")

                print("numero de intentos excedidos cuenta bloqueada")
                ws_datUsu.cell(row=i, column=11).value = 0
                wb.save("AyP_datos.xlsx")
            else:
                print("cuenta bloqueada contacte al soporte")
    print("usuario no encontrado")



def registrar():
    b1=False
    while(b1==False):
        Usuario = input("Ingrese usuario: ")
        b1 = True
        for i in range(1,ws_datUsu.max_column+1,1):
            if Usuario==ws_datUsu.cell(row=i,column=1).value:
                print("nombre usuario ya registrado")
                b1=False

    b1 = False
    while (b1 == False):
        contraseña = input("agrege contraeña (8 caracteres, 1 mayucula,2 numeros, 1 caracter especial)")
        if policy.test(contraseña) == []:
            print("contraseña segura")
            b1 = True
        else:
            print("contraseña insegura introduzca una nueva")
    nombre = input("ingresa tus nombres")
    apellidoP = input("ingresa tu apellido paterno")
    apellidoM = input("ingresa tu apellido materno")
    numerocel = int(input("ingresa tu numero celular"))
    domicilio = input("ingresa tu domicilio")
    correo = input("ingresa tu correo electronico")
    rfc = input("ingresa tu rfc")
    cuenta_bancaria = int(input("ingresa tu cuenta bancaria"))
    ws_datUsu.append((Usuario, contraseña, nombre, apellidoP, apellidoM, numerocel, domicilio, correo, rfc, cuenta_bancaria,1))
    ws_estadistica.append((Usuario,0,0,0,0))
    ws_balace.append((Usuario,0,cuenta_bancaria))
    wb.save("AyP_datos.xlsx")
    print("registro guardado con exito")
    menu()

def comprobar_saldo(cuenta,n):
    for i in range(1, ws_balace.max_row+1, 1):
        if cuenta == ws_balace.cell(row=i, column=1).value:
            if n*precio_carta<=ws_balace.cell(row=i,column=2).value:
                ws_balace.cell(row=i, column=2).value=ws_balace.cell(row=i,column=2).value-n*precio_carta
                wb.save("AyP_datos.xlsx")

                return True
            else:
                print("saldo insuficiente deposite o elija otro un diferente numero de cartas")
                return False

def comprobar(pozo):
    b=0
    c=0
    for j in jugadores:
        if j.sj:
            z=j.cartaganadora
            for q in baraja2:
                for m in range(0,16,1):
                    if j.cardSt[0][z][m]==q:
                        b=b+1
            if b==16:
                c=c+1
                print("gano "+j.nombre)
                j.wj=True
            else:
                if len(j.cardSt[0])>1:
                    j.sj=False
                    j.cardSt[0].pop(z)
                    j.cardSt[1].pop(z)
                    print("Jugador "+j.nombre+" se le ha eliminado la carta ya que no habia ganado y dijo que si")
                    comprobar(pozo)
                elif len(j.cardSt[0])==1:
                    j.sj=False
                    print("Jugador " + j.nombre + " se le ha eliminado la carta ya que no habia ganado y dijo que si")
                    jugadores.remove(j)
                    comprobar(pozo)


    if c>0:
        for p in jugadores:
            if p.wj:
                ganador(p,c,pozo)
            else:
                perdedor(p)

        print("el juego a terminado")
        menu()

def juego(pozo):
    random.shuffle(baraja)
    r=0
    while(r<54):
        baraja2.append(baraja[r])
        print(baraja[r])
        for y in range(0, len(jugadores),1):
            jugadores[y].validarcarta(baraja2[r])
        if len(jugadores)!=0:
            for k in jugadores:
                if((k.sj==True)):
                    comprobar(pozo)
                    break
        else:
            print("juego terminado")
            menu()
        r = r + 1

    print("se durmieron juego terminado")
    menu()



#menu principal------------------------------------------------------------------------------------
def menu():
    opc=0
    opc2=0
    while (opc != 6):
        print("1.- Perfil")
        print("2.- Informativo")
        print("3.- Reportes y graficas")
        print("4.- Sala de juego")
        print("5.- Depositos y retiros")
        print("6.- Salir")
        opc = int(input("ingresa la opcion deceada"))

# perfil------------------------------------------------------------------------------------
        if opc == 1:
            print("ingresaste al perfil\n")
            opc2 = 0
            while (opc2 != 4):
                print("1.- Información personal")
                print("2.- Modificar datos personales")
                print("3.- Cambiar contraseña")
                print("4.- Regresar al menu principal")
                opc2 = int(input("Seleccione la opción a la que desea entrar: "))
                if opc2 == 1:
                    mostrar_informacion_personal()
                elif opc2 == 2:
                    modificar_datos_personales()
                elif opc2 == 3:
                    cambiar_contrasena()
                elif opc2 == 4:
                    print("Ir al menú principal")

                else:
                    print("Opción inválida.")

# modulo informativo--------------------------------------------------------------------------------
        elif opc == 2:
            informacion()


# Reportes y graficas----------------------------------------------------------------------------
        elif opc == 3:
            print("entraste a reportes y graficas")
            opc2 = 0
            while (opc2 != 3):
                print("1.- grafica de ganancias y perdidas usuario")
                print("2.- grafica de ganancias y perdidas")
                print("3.- regresar al menu principal")
                opc2 = int(input("ingrese la opcion que dece"))
                if opc2 == 1:
                    print("grafica de inicio de sesion")
                    graficapastel()
                elif opc2 == 2:
                    print("grafica de ganancias y perdidas usuario")
                    graficagananciasperdidas()
                elif opc2 == 3:
                    print("regresando al menu principal")



# sala de juego------------------------------------------------------------------------------------
        elif opc == 4:
            pozo=0
            jugadores.clear()

            for i in range(0, int(input("cuantos jugaores?")), 1):
                print("bienvenido a la sala de juego")
                opc2 = 0
                b1 = True
                while (b1 == True):
                    print("1.- comprar 1 carta")
                    print("2.- comprar 2 cartas")
                    print("3.- comprar 3 cartas")
                    print("4.-regresal al menu")
                    opc2 = int(input())
                    if 1<=opc2<=3:
                        usuario=input("ingresa nombre de usuario para empezar")
                        if iniciodesesion2(usuario):
                            if comprobar_saldo(usuario,opc2):
                                pozo = pozo + opc2 * precio_carta
                                print("compraste " + str(opc2) + " carta/s")
                                jugadores.append(Jugador.Jugador(opc2, usuario))
                                b1 = False
                                print(pozo)

                    elif opc2==4:
                        menu()
                    else:
                        print("ingresa una opcion valida")

            print(pozo)

            juego(pozo)
# depositos y retiros-----------------------------------------------------------------------
        elif opc == 5:
            print("bienvenido a depositos y retiros")
            print("tu balance actual es de: "+str(balance()))
            opc2 = 0
            while opc2 != 3:
                print("1.- Depositar")
                print("2.- Retirar ganancias")
                print("3.- regresal el menu principal")
                opc2 = int(input())
                if opc2 == 1:
                    print("Bienvenido a depositos")
                    depositar()
                elif opc2 == 2:
                    print("Retiro de ganancias")
                    retirar()
                elif opc2 == 3:
                    print("regresando al menu principal")

        elif opc == 6:
            print("gracias por usar el programa vuelva pronto")
            exit()

        else:
            print("opcion invalida")



#programa principal----------------------------------------------------------------------------------
opcI=0
while(opcI!=3):
    print("1.- Iniciar sesion")
    print("2.- registrar cuenta")
    print("3.- salir")
    opcI=(input("ingrese la opcion"))
    if opcI.isdigit():
        opcI=int(opcI)
        if opcI == 1:
            inicio_sesion(input("Ingrese su nombre de usuario: "))
        elif opcI == 2:
            registrar()
        elif opcI == 3:
            wb.close()
        else:
            print("ingrese una opcion valida")


