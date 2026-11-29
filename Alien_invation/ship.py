import pygame
from pathlib import Path
class Ship:
    def __init__(self,ai_game):
        self.screen=ai_game.screen
        folder = Path(__file__).resolve().parent
        image_folder = folder / "images"
        image_path = image_folder / "ship.bmp"
        self.image = pygame.image.load(image_path)
        self.rect=self.image.get_rect()
        self.rect.midbottom = self.screen.get_rect().midbottom
        self.moving_right=False
        self.moving_left=False
        self.x=float(self.rect.x)
        self.settings=ai_game.settings
        self.rect.x=self.x
    def blitme(self):
        self.screen.blit(self.image, self.rect)
    def update(self):
        if self.moving_right:
            self.x+=self.settings.ship_speed
        if self.moving_left:
            self.x-=self.settings.ship_speed
        max_x = self.screen.get_rect().width - self.rect.width
        self.x=min(self.x,max_x)
        self.x=max(self.x,0)
        self.rect.x = self.x