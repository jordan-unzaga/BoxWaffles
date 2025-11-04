import pygame

from pygame.sprite import Sprite

class Projectile(Sprite):

    def __init__(self, box_waffles):
        super().__init__()
        self.screen = box_waffles.screen
        self.settings = box_waffles.settings
        self.image = self.settings.projectile_image

        self.rect = self.image.get_rect()
        self.rect.midtop = box_waffles.waffle.rect.midtop

        self.y = float(self.rect.y)

    def update(self):
        self.y -= self.settings.projectile_speed_y
        self.rect.y = self.y

    def draw_projectile(self):
        self.screen.blit(self.image,self.rect)