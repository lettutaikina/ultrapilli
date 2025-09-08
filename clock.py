import pygame
import sys
import time
time.sleep(5)
from pelikello import get_time_text, start_clock, pause_clock

pygame.init()
info = pygame.display.Info()
screen = pygame.display.set_mode((info.current_w, info.current_h), pygame.FULLSCREEN)
pygame.display.set_caption("Pi Game Clock")

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
font = pygame.font.SysFont(None, 150)

# Start clock
start_clock()

try:
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    # Pause/resume on spacebar
                    if pause_clock:
                        pause_clock()
                    else:
                        start_clock()

        screen.fill(BLACK)
        timer_text = get_time_text()
        text_surface = font.render(timer_text, True, WHITE)
        text_rect = text_surface.get_rect(center=(info.current_w // 2, info.current_h // 2))
        screen.blit(text_surface, text_rect)
        pygame.display.flip()
        pygame.time.delay(1000)  # update every second

except KeyboardInterrupt:
    pygame.quit()
    sys.exit()
