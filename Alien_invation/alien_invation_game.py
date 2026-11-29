import sys
import pygame
from set import Settings
from ship import Ship
class AlienInvation:
    def __init__(self, ):
        self.bg_color=(9,42,248)
        pygame.init()
        pygame.display.set_caption("Alien Invation")
        self.clock=pygame.time.Clock()
        self.settings=Settings()
        self.screen=pygame.display.set_mode((
           self.settings.screen_width,self.settings.screen_height 
        ))
        self.ship=Ship(self)
    def run_game(self, ):
        while True:
            for events in pygame.event.get():
                if events.type==pygame.KEYDOWN:
                    if events.key==pygame.K_RIGHT:
                        self.ship.moving_right=True
                    elif events.key==pygame.K_LEFT:
                        self.ship.moving_left=True
                if events.type==pygame.KEYUP:
                    if events.key==pygame.K_RIGHT:
                        self.ship.moving_right=False
                    elif events.key==pygame.K_LEFT:
                        self.ship.moving_left=False
                if events.type==pygame.QUIT:
                    sys.exit()
            self.ship.update()
            self.screen.fill(self.bg_color)
            self.ship.blitme()
            pygame.display.flip()
            self.clock.tick(400)
if __name__=='__main__':
    ai=AlienInvation()
    ai.run_game()