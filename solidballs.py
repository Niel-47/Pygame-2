import pygame

pygame.init()
window = pygame.display.set_mode((400, 300))
window.fill((0,0,0))  # RGB values for a grayish color
WHITE = (255, 255, 255) 
pygame.draw.circle(window, WHITE, (200, 150), 50)
pygame.display.update()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()