import pygame
import sys
import random

pygame.init()

ANCHO, ALTO = 640, 480
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Pin Ball")

fuente_texto = pygame.font.Font(None, 36)
fuente_menu = pygame.font.Font(None, 48)

def menu_inicial():
    clock = pygame.time.Clock()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_i]:
            return True
        if keys[pygame.K_s]:
            pygame.quit()
            sys.exit()

        ventana.fill((0, 0, 50))
        titulo = fuente_menu.render("PIN BALL", True, (255,255,0))
        iniciar = fuente_texto.render("Presiona I para Iniciar", True, (255,255,255))
        salir = fuente_texto.render("Presiona S para Salir", True, (255,255,255))

        ventana.blit(titulo, (ANCHO//2 - titulo.get_width()//2, ALTO//2 - 100))
        ventana.blit(iniciar, (ANCHO//2 - iniciar.get_width()//2, ALTO//2))
        ventana.blit(salir, (ANCHO//2 - salir.get_width()//2, ALTO//2 + 50))

        pygame.display.flip()
        clock.tick(30)

def juego():
    # Pelota
    ball = pygame.image.load("assets/ball.png")
    img_scale = pygame.transform.scale(ball,(50,50))
    ballrect = img_scale.get_rect(center=(ANCHO//2, ALTO//2))
    speed = [4,4]

    # Bate
    hbate = 10
    positiony = ALTO - hbate
    bateline = pygame.Rect(240, positiony, ANCHO*0.15, hbate)

    puntos = 0
    clock = pygame.time.Clock()
    jugando = True

    # Lista de partículas de confeti
    confeti = []

    while jugando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            bateline = bateline.move(-5,0)
        if keys[pygame.K_RIGHT]:
            bateline = bateline.move(5,0)

        # --- Evitar que el bate se salga de los límites ---
        if bateline.left < 0:
            bateline.left = 0
        if bateline.right > ANCHO:
            bateline.right = ANCHO

        # Rebote con el bate
        if bateline.colliderect(ballrect):
            speed[1] = -speed[1]
            puntos += 1
            # Generar confeti en la posición del choque
            for _ in range(20):
                confeti.append({
                    "pos": [ballrect.centerx, ballrect.centery],
                    "vel": [random.uniform(-2,2), random.uniform(-5,-1)],
                    "color": (random.randint(0,255), random.randint(0,255), random.randint(0,255)),
                    "size": random.randint(2,4)
                })

        # Movimiento de la bola
        ballrect = ballrect.move(speed)
        if ballrect.left < 0 or ballrect.right > ANCHO:
            speed[0] = -speed[0]
        if ballrect.top < 0:
            speed[1] = -speed[1]

        if ballrect.bottom >= ALTO:
            return puntos

        # Actualizar confeti
        for particle in confeti:
            particle["pos"][0] += particle["vel"][0]
            particle["pos"][1] += particle["vel"][1]
            particle["vel"][1] += 0.1  # gravedad

        confeti = [p for p in confeti if p["pos"][1] < ALTO]

        # Dibujos
        ventana.fill((252, 243, 207))
        ventana.blit(img_scale, ballrect)
        pygame.draw.rect(ventana, (255,0,0), bateline)

        for particle in confeti:
            pygame.draw.circle(ventana, particle["color"], (int(particle["pos"][0]), int(particle["pos"][1])), particle["size"])

        marcador = fuente_texto.render(f"Puntos: {puntos}", True, (0,0,0))
        ventana.blit(marcador, (10, 10))

        pygame.display.flip()
        clock.tick(60)

def game_over(puntos):
    clock = pygame.time.Clock()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_r]:
            return True
        if keys[pygame.K_s]:
            pygame.quit()
            sys.exit()

        ventana.fill((0,0,0))
        texto = fuente_menu.render("GAME OVER", True, (255,255,255))
        score = fuente_texto.render(f"Puntos: {puntos}", True, (255,255,0))
        reiniciar = fuente_texto.render("Presiona R para Reiniciar", True, (200,200,200))
        salir = fuente_texto.render("Presiona S para Salir", True, (200,200,200))

        ventana.blit(texto, (ANCHO//2 - texto.get_width()//2, ALTO//2 - 80))
        ventana.blit(score, (ANCHO//2 - score.get_width()//2, ALTO//2 - 20))
        ventana.blit(reiniciar, (ANCHO//2 - reiniciar.get_width()//2, ALTO//2 + 40))
        ventana.blit(salir, (ANCHO//2 - salir.get_width()//2, ALTO//2 + 80))

        pygame.display.flip()
        clock.tick(30)

# --- Flujo principal ---
menu_inicial()
while True:
    puntos = juego()
    reiniciar = game_over(puntos)
    if not reiniciar:
        break
