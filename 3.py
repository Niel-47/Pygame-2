import pygame

def main():
    pygame.init()
    screen_width, screen_height = 400, 300
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption('Color changing sprite')

    colors = {
        'red': pygame.Color('red'),
        'yellow': pygame.Color('yellow'),
        'green': pygame.Color('green'),
        'blue': pygame.Color('blue'),
        'white': pygame.Color('white')
    }
    current_color = colors['white']

    x, y = 30, 30
    sprite_width, sprite_height = 50, 50

    clock = pygame.time.Clock()

    done = False
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            x -= 5
        if keys[pygame.K_RIGHT]:
            x += 5
        if keys[pygame.K_UP]:
            y -= 5
        if keys[pygame.K_DOWN]:
            y += 5

        if keys[pygame.K_SPACE]:
            current_color = next(iter(colors.values()))

        y = min(max(y, 0), screen_height - sprite_height)
        x = min(max(x, 0), screen_width - sprite_width)

        if x == 0:
            current_color = colors['red']
        elif x == screen_width - sprite_width:
            current_color = colors['blue']
        elif y == 0:
            current_color = colors['green']
        elif y == screen_height - sprite_height:
            current_color = colors['yellow']

        screen.fill((30, 30, 30))
        pygame.draw.rect(screen, current_color, (x, y, sprite_width, sprite_height))
        pygame.display.flip()

        clock.tick(60)
    
    pygame.quit()

if __name__ == "__main__":
    main()