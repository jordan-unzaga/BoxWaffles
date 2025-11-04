import pygame
from pygame.sprite import Sprite

class Waffle(Sprite):


    def __init__(self, box_waffles):
        super().__init__()
        self.screen = box_waffles.screen
        self.screen_rect = box_waffles.screen.get_rect()
        self.settings = box_waffles.settings

        self.image = pygame.image.load('images/waffle.png')
        self.rect = self.image.get_rect()

        self.rect.midbottom = self.screen_rect.midbottom

        self.x = float(self.rect.x)

        self.moving_right = False
        self.moving_left = False

    def center_waffle(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)

    def update(self):
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.waffle_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.waffle_speed
        
        self.rect.x = self.x


    def blitme(self):
        self.screen.blit(self.image,self.rect)