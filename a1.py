import pygame  
  
pygame.init()  
screen = pygame.display.set_mode((400, 300))  
done = False  
  
while not done:  
    for event in pygame.event.get():  
        if event.type == pygame.QUIT:  
            pygame.quit()
    pygame.draw.rect(screen, (0, 12, 255), pygame.Rect(50, 80, 60, 60))    
  
    pygame.display.flip()  

