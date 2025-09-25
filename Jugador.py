import random
import Ventana

class Jugador:
    baraja = ["el gallo", "el diablito", "la dama", "el catrin", "el paraguas",
        "la sirena","la escalera","la botella", "el barril", "el arbol",
        "el melon","el valiente", "el gorrito", "la muerte", "la pera",
        "la bandera","el bandolon", "el violocello", "la garza", "el pajaro",
        "la mano", "la bota","la luna", "el cotorro","el borracho","el negrito",
        "el corazon","la sandia", "el tambor", "el camaron", "las jaras", "el musico",
        "la araña","el soldado", "la estrella", "el cazo",
        "el mundo", "el apache", "el nopal", "el alacran", "la rosa", "la calavera",
        "la campana", "el cantarito", "el venado", "el sol", "la corona", "la chalupa",
        "el pino", "el pescado","la palma","la maceta", "el arpa", "la rana"]

    def __init__(self, n,nombre):
        self.nC = n
        self.cardSt=list()
        self.nombre=nombre
        self.generar_cartas()
        self.sj=False
        self.wj=False
        self.cartaganadora=None

    def imagenes(self):
        c=list()
        for x in self.cardSt[0][0]:
            c.append(x+".jpeg")
        # Reemplaza estas rutas con las rutas reales de tus imágenes de tarjetas de lotería
        print(c)
        return c


    def apuntar(self, n):
        self.cardSt[1][n] = self.cardSt[1][n] + 1
        print(self.cardSt[1][n])
        if self.cardSt[1][n] == 16:
            self.sj=True
            self.cartaganadora=n


    def generar_cartas(self):
        cartas=list()
        Estado=list()
        for i in range(self.nC):
            cartas.append(random.sample(self.baraja, k=16))
            Estado.append(0)
        a=list()
        for y in cartas:
            for x in range(0,16,1):
                a.append(y[x]+".jpeg")
            Ventana.abrir_archivo(a,self.nombre+".png")
        self.cardSt=[cartas,Estado]
    def validarcarta(self, b):
        for i in range(0,len(self.cardSt[0]),1):
            if bool(input(self.nombre + " Presiona cualquier tecla si " + b + " esta en tu carta "+str(i+1)+" sino solo presiona enter" + '\n')):
                self.apuntar(i)




