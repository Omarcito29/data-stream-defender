import pygame
import random

pygame.init()

ANCHO = 800
ALTO = 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Data Stream Defender")

clock = pygame.time.Clock()

# --------------------------
# Clase Abstracta
# --------------------------
class Entidad:
    def __init__(self, x, y, velocidad):
        self._x = x
        self._y = y
        self._velocidad = velocidad

    def actualizar(self):
        pass

    def dibujar(self, pantalla):
        pass


# --------------------------
# Jugador
# --------------------------
class Jugador(Entidad):
    def __init__(self):
        super().__init__(400, 500, 5)
        self.__vida = 100
        self.__puntos = 0

    def mover(self, teclas):
        if teclas[pygame.K_LEFT]:
            self._x -= self._velocidad
        if teclas[pygame.K_RIGHT]:
            self._x += self._velocidad

    def dibujar(self, pantalla):
        pygame.draw.rect(pantalla, (0,255,0), (self._x, self._y, 50, 50))

    def recibir_daño(self, daño):
        self.__vida -= daño

    def sumar_puntos(self, puntos):
        self.__puntos += puntos


# --------------------------
# Paquete de Datos
# --------------------------
class PaqueteDatos(Entidad):
    def __init__(self, x, y, velocidad):
        super().__init__(x, y, velocidad)

    def actualizar(self):
        self._y += self._velocidad


# --------------------------
# Malware
# --------------------------
class Malware(PaqueteDatos):
    def __init__(self, x, y):
        super().__init__(x, y, 3)
        self.daño = 10

    def dibujar(self, pantalla):
        pygame.draw.rect(pantalla, (255,0,0), (self._x, self._y, 40, 40))


# --------------------------
# Paquete Seguro
# --------------------------
class SafePacket(PaqueteDatos):
    def __init__(self, x, y):
        super().__init__(x, y, 2)
        self.puntos = 5

    def dibujar(self, pantalla):
        pygame.draw.rect(pantalla, (0,0,255), (self._x, self._y, 40, 40))


jugador = Jugador()
entidades = []

ejecutando = True

while ejecutando:
    clock.tick(60)
    pantalla.fill((20,20,20))

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

    teclas = pygame.key.get_pressed()
    jugador.mover(teclas)

    # Generar paquetes
    if random.random() < 0.03:
        if random.random() < 0.5:
            entidades.append(Malware(random.randint(0,750),0))
        else:
            entidades.append(SafePacket(random.randint(0,750),0))

    # map() función de orden superior
    list(map(lambda e: e.actualizar(), entidades))

    # filter() eliminar fuera de pantalla
    entidades = list(filter(lambda e: e._y < ALTO, entidades))

    # Colisiones
    for e in entidades:
        if abs(e._x - jugador._x) < 40 and abs(e._y - jugador._y) < 40:
            if isinstance(e, Malware):
                jugador.recibir_daño(e.daño)
            else:
                jugador.sumar_puntos(e.puntos)

    jugador.dibujar(pantalla)

    # Polimorfismo
    for e in entidades:
        e.dibujar(pantalla)

    pygame.display.flip()

pygame.quit()
