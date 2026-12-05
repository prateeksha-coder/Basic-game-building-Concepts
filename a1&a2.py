import pygame

pygame.init()

window = pygame.display.set_mode((600, 600))
window.fill((255, 255, 255))
GREEN = (0, 255, 0)
pygame.draw.circle(window, GREEN, (300, 300), 50)
pygame.draw.circle(window, GREEN, (500, 500), 50, 3)
pygame.draw.rect(window, (0, 12, 255), pygame.Rect(50, 80, 60, 60)) 
pygame.display.update()
running = True
while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()
