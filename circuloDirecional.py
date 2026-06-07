import pygame

# pygame ajuste
pygame.init()

screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Círculo em Movimento")

clock = pygame.time.Clock()
running = True
dt = 0

player_pos = pygame.Vector2(
    screen.get_width() / 2,
    screen.get_height() / 2
)

while running:

    # eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # teclas
    keys = pygame.key.get_pressed()

    if keys[pygame.K_w]:
        player_pos.y -= 300 * dt

    if keys[pygame.K_s]:
        player_pos.y += 300 * dt

    if keys[pygame.K_a]:
        player_pos.x -= 300 * dt

    if keys[pygame.K_d]:
        player_pos.x += 300 * dt

    # troca de cor
    screen.fill("purple")

    # desenha círculo
    pygame.draw.circle(screen, "blue", player_pos, 40)

    # atualiza tela
    pygame.display.flip()

    # FPS 60
    dt = clock.tick(60) / 1000

pygame.quit()
