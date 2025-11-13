import pygame
import random
import sys

# Inicializar pygame
pygame.init()

# Configuración de la ventana
ANCHO, ALTO = 800, 600
VENTANA = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego del Ahorcado")

# Colores
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
ROJO = (200, 0, 0)
VERDE = (0, 128, 0)

# Fuente
FUENTE = pygame.font.SysFont("arial", 36)

# Palabras
def obtener_palabra_aleatoria():
    palabras = ['python', 'programación', 'desarrollador', 'computadora', 'teclado']
    return random.choice(palabras)

# Dibujar el ahorcado según intentos
def dibujar_ahorcado(intentos):
    if intentos > 0:
        pygame.draw.circle(VENTANA, NEGRO, (150, 150), 30, 3)  # Cabeza
    if intentos > 1:
        pygame.draw.line(VENTANA, NEGRO, (150, 180), (150, 300), 3)  # Cuerpo
    if intentos > 2:
        pygame.draw.line(VENTANA, NEGRO, (150, 200), (100, 250), 3)  # Brazo izq
    if intentos > 3:
        pygame.draw.line(VENTANA, NEGRO, (150, 200), (200, 250), 3)  # Brazo der
    if intentos > 4:
        pygame.draw.line(VENTANA, NEGRO, (150, 300), (100, 380), 3)  # Pierna izq
    if intentos > 5:
        pygame.draw.line(VENTANA, NEGRO, (150, 300), (200, 380), 3)  # Pierna der

# Mostrar palabra con guiones
def mostrar_palabra(palabra, letras_adivinadas):
    estado = ""
    for letra in palabra:
        if letra in letras_adivinadas:
            estado += letra + " "
        else:
            estado += "_ "
    texto = FUENTE.render(estado, True, NEGRO)
    VENTANA.blit(texto, (300, 200))

# Pantalla de inicio
def pantalla_inicio():
    while True:
        VENTANA.fill(BLANCO)
        titulo = FUENTE.render("Bienvenido al Juego del Ahorcado", True, NEGRO)
        instruccion = FUENTE.render("Presiona ESPACIO para comenzar", True, NEGRO)
        VENTANA.blit(titulo, (150, 200))
        VENTANA.blit(instruccion, (180, 300))

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    return  # salir de la pantalla de inicio

        pygame.display.update()

# Juego principal
def jugar_ahorcado():
    palabra = obtener_palabra_aleatoria()
    letras_adivinadas = []
    intentos = 0
    juego_terminado = False

    while True:
        VENTANA.fill(BLANCO)

        # Dibujar horca
        pygame.draw.line(VENTANA, NEGRO, (150, 50), (150, 100), 3)
        pygame.draw.line(VENTANA, NEGRO, (150, 50), (250, 50), 3)
        pygame.draw.line(VENTANA, NEGRO, (250, 50), (250, 100), 3)

        dibujar_ahorcado(intentos)
        mostrar_palabra(palabra, letras_adivinadas)

        # Eventos
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN and not juego_terminado:
                letra = evento.unicode.lower()
                if letra.isalpha() and len(letra) == 1:
                    if letra not in letras_adivinadas:
                        letras_adivinadas.append(letra)
                        if letra not in palabra:
                            intentos += 1
            # Reinicio del juego
            if evento.type == pygame.KEYDOWN and juego_terminado:
                if evento.key == pygame.K_r:  # tecla R para reiniciar
                    return  # salir y reiniciar

        # Verificar victoria
        if all(letra in letras_adivinadas for letra in palabra):
            texto = FUENTE.render("¡Ganaste! 🎉", True, VERDE)
            VENTANA.blit(texto, (300, 300))
            reinicio = FUENTE.render("Presiona R para reiniciar", True, NEGRO)
            VENTANA.blit(reinicio, (250, 400))
            juego_terminado = True

        # Verificar derrota
        if intentos >= 6:
            texto = FUENTE.render(f"Perdiste. Era: {palabra}", True, ROJO)
            VENTANA.blit(texto, (200, 300))
            reinicio = FUENTE.render("Presiona R para reiniciar", True, NEGRO)
            VENTANA.blit(reinicio, (250, 400))
            juego_terminado = True

        pygame.display.update()

# Flujo principal
while True:
    pantalla_inicio()
    jugar_ahorcado()
