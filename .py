import pygame
pygame.init()

screen = pygame.display.set_mode((400, 300))
clock = pygame.time.Clock()
player_pos = [200, 150]
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (0, 255, 0), (*player_pos, 50, 50))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
