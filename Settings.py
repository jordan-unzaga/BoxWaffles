import pygame
from pygame import mixer
class Settings:

    def __init__(self):

        # screen settings
        self.screen_width = 900
        self.screen_height = 600
        self.screen_size = self.screen_size_x,self.screen_size_y = self.screen_width,self.screen_height
        self.screen_center = self.center_x,self.center_y = self.screen_width/2, self.screen_height/2
        self.background_color = (70,140,200)

        # waffle settings
        self.waffle_limit = 3

        # projectile settings
        self.projectile_speed_y = 7
        self.projectile_width = 16
        self.projectile_height = 16
        self.projectile_image = pygame.image.load('images/projectile.png')
        self.projectile_limit = 5

        # box settings
        self.shipment_drop_speed = 10
        self.shipment_direction = 1

        # game settings
        self.game_font = pygame.font.Font('fonts/font.ttf', 24)
        self.game_icon = pygame.image.load('images/box.png')

        self.speedup_scale = 1.7
        self.score_scale = 1.5

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        self.waffle_speed = 3
        self.projectile_speed_y = 4
        self.box_speed = 3
        self.box_points = 30

        self.score = 0

        self.shipment_direction = 1

    def increase_speed(self):
        print("Before increase_speed:", self.waffle_speed, self.projectile_speed_y, self.box_speed)

        self.waffle_speed *= self.speedup_scale
        self.projectile_speed_y *= self.speedup_scale
        self.box_speed *= self.speedup_scale

        self.box_points = int(self.box_points * self.score_scale) 

        print("After increase_speed:", self.waffle_speed, self.projectile_speed_y, self.box_speed)
        print(self.box_points)



        