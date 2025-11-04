import pygame

from pygame.sprite import Sprite

class Box(Sprite):

    def __init__(self,box_waffles):
        super().__init__()
        self.screen = box_waffles.screen
        self.settings = box_waffles.settings

        self.image = pygame.image.load('images/box.png')
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        self.x = float(self.rect.x)

    def update(self):
        self.x += self.settings.box_speed * self.settings.shipment_direction
        self.rect.x = self.x

    def check_edges(self):
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)